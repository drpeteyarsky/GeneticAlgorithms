"""M4.1 hardening tests: seed states and E9 (technical spec 7.1, F-0004, F-0013, F-0023), atomic writes
(7.2), warnings printed once on the Python path and the command line (F-0027), worker errors, strict JSON
(F-0039), the loading-validity checkers, file-specific messages, the one PBPR limit (F-0028) and the git
dirty flag.  Run from the repo root:  python3 -m pytest -q tests/gatool"""
import json
import os
import subprocess
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import cli, compare, fom, genomes, loop, runner  # noqa: E402
from gatool.settings import ConfigError, load_toml, seed_state  # noqa: E402
from ssga import cpga as C  # noqa: E402
from ssga import reference_ga as R  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
SHORT_ARGS = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]


def short(out, variant="ref", seeds=(0, 1), workers=1, **ga):
    """A short user configuration writing into folder out."""
    extra = {"spe": {"debuts": [2]}} if "spe" in variant else {}
    return gatool.config(variant=variant, seeds=list(seeds), ga=dict(SHORT, **ga),
                         run={"workers": workers, "out": str(out)}, **extra)


def strict(text):
    """json.loads that refuses NaN, Infinity and -Infinity (RFC 8259 JSON only)."""
    def bad(token):
        raise ValueError(f"not strict JSON: {token}")
    return json.loads(text, parse_constant=bad)


def listing(d):
    """{file name: bytes} of a folder."""
    return {fn: (d / fn).read_bytes() for fn in sorted(os.listdir(d))}


def without_time(path):
    """A run file's JSON without its run time and output folder (they differ between two runs)."""
    d = json.loads(path.read_text())
    d.pop("time_s")
    d["config"]["run"].pop("out")
    return d


@pytest.fixture(scope="module")
def done(tmp_path_factory):
    """Folder of a complete short ref run, seeds 0 and 1."""
    out = tmp_path_factory.mktemp("done") / "run"
    gatool.run(short(out))
    return out


# seed states and E9 ----------------------------------------------------------------------------------
def test_seed_states(tmp_path, done):
    """seed_state gives each state of technical 7.1, including F-0023's own JSON without its text file."""
    rec = json.loads((done / "run_seed0.json").read_text())
    h, mv = rec["config_hash"], rec["model_version"]
    d = tmp_path
    assert seed_state(d, 0, h, mv) == "absent"
    for e in ("json", "txt"):
        (d / f"run_seed0.{e}").write_bytes((done / f"run_seed0.{e}").read_bytes())
    assert seed_state(d, 0, h, mv) == "complete"
    (d / "run_seed0.txt").unlink()
    assert seed_state(d, 0, h, mv) == "partial"                      # own JSON, text file missing
    assert seed_state(d, 0, "0" * 16, mv) == "foreign"                # other hash
    assert seed_state(d, 0, h, "bwr-toy-9.9.9+data.000000000000") == "foreign"   # other model
    (d / "run_seed0.json").write_text('{"config_hash"')
    assert seed_state(d, 0, h, mv) == "unreadable"
    (d / "run_seed0.json").write_text("[1, 2]")
    assert seed_state(d, 0, h, mv) == "unreadable"                    # JSON, but not a run record
    for fn in ("run_seed1.txt", "run_seed2.json.tmp", "run_seed3.error.txt"):
        (d / fn).write_text("x")
    assert [seed_state(d, k, h, mv) for k in (1, 2, 3, 4)] == ["partial", "partial", "partial", "absent"]


@pytest.mark.parametrize("plant", ["hash", "model", "unreadable"])
def test_e9_refuses_and_never_deletes(tmp_path, done, plant):
    """E9 refuses a folder holding a foreign (other hash, other model identifier) or unreadable
    run_seed*.json, for a seed of this run and for a seed outside it; the folder is left byte for byte.
    The folder name holds glob metacharacters, so E9 must escape it (F-0046)."""
    out = tmp_path / "run[1]"
    out.mkdir()
    rec = json.loads((done / "run_seed0.json").read_text())
    if plant == "hash":
        rec["config_hash"] = "0" * 16
    elif plant == "model":
        rec["model_version"] = "bwr-toy-9.9.9+data.000000000000"
    text = '{"config_hash"' if plant == "unreadable" else json.dumps(rec)
    (out / "run_seed0.json").write_text(text)
    (out / "run_seed7.json").write_text(text)
    (out / "run_seed7.txt").write_text("x")
    before = listing(out)
    with pytest.raises(ConfigError) as e:
        gatool.run(short(out))
    assert [c for c, _ in e.value.errors] == ["E9"]
    assert "run_seed0.json" in e.value.errors[0][1] and "run_seed7.json" in e.value.errors[0][1]
    assert listing(out) == before


def test_e9_accepts_own_folder_after_frozen_design(tmp_path):
    """F-0013 (port of the M3.3 fix): with a library whose first type is not A, a second seed added to the
    folder of the same configuration passes E9, because the hash is taken after spe.frozen_design is final."""
    d = json.load(open(core_data_path(240)))
    d["fuel_types"] = {"C": d["fuel_types"]["A"], "D": d["fuel_types"]["B"]}
    names = {"A": "C", "B": "D"}

    def fix(x):
        """Rename the fuel types in every 'type' field."""
        if isinstance(x, dict):
            return {k: (names.get(v, v) if k == "type" and isinstance(v, str) else fix(v)) for k, v in x.items()}
        return [fix(i) for i in x] if isinstance(x, list) else x
    data = tmp_path / "cd.json"
    data.write_text(json.dumps(fix(d)))
    out = tmp_path / "run"
    for s in (0, 1):
        user = short(out, seeds=[s])
        user["run"]["data"] = str(data)
        gatool.run(user)
    assert json.loads((out / "summary.json").read_text())["seeds"] == [0, 1]
    assert json.loads((out / "run_seed0.json").read_text())["config"]["spe"]["frozen_design"] == "C"


def test_partial_seeds_rerun(tmp_path, done):
    """Partial seeds (own JSON without its text file; a text file and a temporary file only) are cleaned
    and run again; the folder then equals the complete run's apart from the run time."""
    out = tmp_path / "run"
    out.mkdir()
    (out / "run_seed0.json").write_bytes((done / "run_seed0.json").read_bytes())    # text file missing
    (out / "run_seed1.txt").write_text("partial")
    (out / "run_seed1.json.tmp").write_text('{"config_hash"')
    gatool.run(short(out))
    assert sorted(os.listdir(out)) == sorted(os.listdir(done))
    for s in (0, 1):
        assert without_time(out / f"run_seed{s}.json") == without_time(done / f"run_seed{s}.json")


# atomic writes -------------------------------------------------------------------------------------
def test_atomic_write_order_and_no_leftovers(tmp_path, monkeypatch):
    """Every file goes through <name>.tmp and os.replace, the text file before the JSON file (seed and
    summary); no temporary file is left."""
    moves = []
    real = os.replace

    def spy(a, b):
        moves.append((os.path.basename(a), os.path.basename(b)))
        real(a, b)
    monkeypatch.setattr(runner.os, "replace", spy)
    out = tmp_path / "run"
    gatool.run(short(out, seeds=[0]))
    assert moves == [("run_seed0.txt.tmp", "run_seed0.txt"), ("run_seed0.json.tmp", "run_seed0.json"),
                     ("summary.txt.tmp", "summary.txt"), ("summary.json.tmp", "summary.json")]
    assert not [fn for fn in os.listdir(out) if fn.endswith(".tmp")]


def test_atomic_write_failure_keeps_old_file(tmp_path):
    """A write that fails part-way leaves the old file under the real name and no temporary file."""
    p = tmp_path / "run_seed0.json"
    p.write_text("old")
    with pytest.raises(TypeError):
        runner._write_atomic(str(p), 12345)          # not text: fails inside the write
    assert p.read_text() == "old" and os.listdir(tmp_path) == ["run_seed0.json"]


# warnings printed once -----------------------------------------------------------------------------
def test_warnings_once_python(tmp_path, capsys):
    """gatool.run prints each warning once (F-0027); the run file stores them."""
    gatool.run(short(tmp_path / "run", variant="cp+ss+spe", seeds=[0]))
    printed = capsys.readouterr()
    text = printed.out + printed.err
    codes = [c for c, _ in json.loads((tmp_path / "run" / "run_seed0.json").read_text())["warnings"]]
    assert {"W1", "W4"} <= set(codes)
    for c in codes:
        assert text.count(f"warning {c}:") == 1, text


def test_warnings_once_cli(tmp_path):
    """gatool run on the command line prints each warning once."""
    out = tmp_path / "run"
    p = subprocess.run([sys.executable, "-m", "gatool", "run", "--variant", "cp+ss+spe", "--seeds", "0",
                        "--set", "spe.debuts=[2]", "--out", str(out)] + SHORT_ARGS,
                       cwd=SRC, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    codes = [c for c, _ in json.loads((out / "run_seed0.json").read_text())["warnings"]]
    assert {"W1", "W4"} <= set(codes)
    for c in codes:
        assert (p.stdout + p.stderr).count(f"warning {c}:") == 1, p.stdout + p.stderr


# worker errors -------------------------------------------------------------------------------------
def test_worker_error(tmp_path, monkeypatch, capsys):
    """A seed made to raise writes run_seed<k>.error.txt; the other seeds complete (two pool workers); the
    summary covers them; the command line ends with exit code 1; the same command again completes the seed
    and removes the error file.  The failure is planted by patching ``loop.run_seed`` in this process, which
    only a forked worker sees, so the test forces the fork path (``gatool._NUMPY_FIRST = False``; technical
    Section 3.6, test 13): this module imports numpy before gatool."""
    monkeypatch.setattr(gatool, "_NUMPY_FIRST", False)
    real = loop.run_seed

    def boom(cfg, model, seed, verbose=False, model0=None):
        if seed == 1:
            raise RuntimeError("planted failure")
        return real(cfg, model, seed, verbose, model0=model0)
    monkeypatch.setattr(loop, "run_seed", boom)
    out = tmp_path / "run"
    argv = ["run", "--variant", "ref", "--seeds", "0-2", "--workers", "2", "--out", str(out)] + SHORT_ARGS
    assert cli.main(argv) == 1
    assert "planted failure" in (out / "run_seed1.error.txt").read_text()
    assert not (out / "run_seed1.json").exists()
    assert json.loads((out / "summary.json").read_text())["seeds"] == [0, 2]
    assert "seeds [1] failed" in capsys.readouterr().err
    monkeypatch.setattr(loop, "run_seed", real)
    assert cli.main(argv) == 0
    assert not (out / "run_seed1.error.txt").exists()
    assert json.loads((out / "summary.json").read_text())["seeds"] == [0, 1, 2]


# strict JSON ---------------------------------------------------------------------------------------
@pytest.mark.parametrize("variant", ["ref", "cp"])
def test_strict_json(tmp_path, variant):
    """Short-run run files and summaries are strict JSON; the CP residual, which has no value with 2
    cycles, is null (F-0039)."""
    out = tmp_path / "run"
    gatool.run(short(out, variant=variant))
    for fn in os.listdir(out):
        if fn.endswith(".json"):
            strict((out / fn).read_text())
    rep = strict((out / "run_seed0.json").read_text())["reported"]
    if variant == "cp":
        assert rep["resid_max"] is None and rep["resid_mean"] is None
    else:
        assert isinstance(rep["resid_max"], float)


# loading-validity checkers -------------------------------------------------------------------------
@pytest.fixture(scope="module")
def m240():
    """The 240-bundle model."""
    return ToyBWR()


def test_check_ref(m240):
    """check_ref passes random reference-genome designs and names each broken rule."""
    lay = R.Layout(m240)
    rng = np.random.default_rng(5)
    res = R.evaluate_population(lay, [R.random_genome(lay, rng) for _ in range(6)], 3, keep_loadings=True)
    for r in res:
        assert genomes.check_ref(lay, r["loadings"]) == []
    lds = res[0]["loadings"]

    def broken(change):
        """Reasons for a copy of the loadings changed by change(list of loadings)."""
        x = [{k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in ld.items()} for ld in lds]
        change(x)
        return " | ".join(genomes.check_ref(lay, x))
    j0, j1 = np.flatnonzero(lds[1]["batch"] == 1)[:2]
    i_fresh = int(np.flatnonzero(lds[0]["batch"] == 0)[0])
    assert "loaded twice" in broken(lambda x: x[1]["id"].__setitem__(j1, x[1]["id"][j0]))
    assert "supply" in broken(lambda x: x[1]["id"].__setitem__(j0, 10 ** 6))
    assert "fresh type" in broken(lambda x: x[0]["type"].__setitem__(i_fresh, 99))
    fixed = int(np.flatnonzero(lay.fixed == 2)[0])
    assert "fixed region" in broken(lambda x: x[0]["batch"].__setitem__(fixed, 1))


def test_check_cp(m240):
    """check_cp passes random CP designs and names each broken rule."""
    cl = C.CLayout(m240)
    rng = np.random.default_rng(5)
    gs = [C.express(cl, C.random_genome(cl, rng)) for _ in range(6)]
    res = C.evaluate_population(cl, gs, 4, keep_loadings=True)
    for g, r in zip(gs, res):
        assert genomes.check_cp(cl, g.dec, r["loadings"]) == []
    g, lds = gs[0], res[0]["loadings"]

    def broken(change, dec=None):
        """Reasons for a copy of the loadings changed by change(list of loadings)."""
        x = [{k: (v.copy() if isinstance(v, np.ndarray) else v) for k, v in ld.items()} for ld in lds]
        change(x)
        return " | ".join(genomes.check_cp(cl, dec or g.dec, x))
    burned = int(np.flatnonzero(~lds[1]["fresh"])[0])
    fresh = int(np.flatnonzero(lds[1]["fresh"])[0])
    assert "previous cycle" in broken(lambda x: x[1]["E0"].__setitem__(burned, x[1]["E0"][burned] + 1.0))
    assert "fresh bundle" in broken(lambda x: x[1]["type"].__setitem__(fresh, 99))
    assert "age outside" in broken(lambda x: x[1]["age"].__setitem__(burned, 4))
    dec = dict(g.dec, dest=g.dec["dest"].copy())
    a, b = np.flatnonzero(dec["dest"] >= 0)[:2]
    dec["dest"][b] = dec["dest"][a]
    assert "two bundles to one location" in broken(lambda x: None, dec)


# file-specific messages, PBPR limit, version and git flag ------------------------------------------
def test_toml_error_names_file_line_column(tmp_path):
    """A TOML syntax error names the file, line and column (load_toml and the command line, exit 2)."""
    p = tmp_path / "bad.toml"
    p.write_text("[ga]\npop_size = 10 10\n")
    with pytest.raises(ValueError, match=r"bad\.toml.*line 2, column"):
        load_toml(str(p))
    r = subprocess.run([sys.executable, "-m", "gatool", "check", str(p)], cwd=SRC, capture_output=True, text=True)
    assert r.returncode == 2 and str(p) in r.stderr and "line 2" in r.stderr, r.stderr
    with pytest.raises(ValueError, match=r"missing\.toml cannot be read"):
        load_toml(str(tmp_path / "missing.toml"))


def test_compare_names_unreadable_file(tmp_path, done):
    """compare names the run file it cannot read and the reason."""
    d = tmp_path / "x"
    d.mkdir()
    for fn in os.listdir(done):
        (d / fn).write_bytes((done / fn).read_bytes())
    (d / "run_seed1.json").write_text('{"reported": ')
    with pytest.raises(compare.CompareError, match=r"run_seed1\.json is not valid JSON"):
        compare.compare([str(d)])
    (d / "run_seed1.json").write_text('{"reported": {}}')
    with pytest.raises(compare.CompareError, match=r"run_seed1\.json .*missing or bad field 'F_ref'"):
        compare.compare([str(d)])


def test_summary_and_compare_in_bracket_folder(tmp_path, done):
    """write_summary and compare read every run file of a folder whose name holds glob metacharacters
    ('[', ']'), because both escape the folder before the glob (F-0046)."""
    d = tmp_path / "results [old]"
    d.mkdir()
    for fn in ("run_seed0.json", "run_seed0.txt", "run_seed1.json", "run_seed1.txt"):
        (d / fn).write_bytes((done / fn).read_bytes())
    summ = runner.write_summary(str(d))
    assert summ is not None and summ["seeds"] == [0, 1]
    assert strict((d / "summary.json").read_text())["seeds"] == [0, 1]
    assert "(2 seeds)" in compare.compare([str(d)])


def test_one_pbpr_limit():
    """The runner and compare use fom.PBPR_LIMIT (F-0028), which is 1 because PBPR is already relative to
    the data file's bundle power limit."""
    assert runner.PBPR_LIMIT is fom.PBPR_LIMIT is compare.PBPR_LIMIT and fom.PBPR_LIMIT == 1.0


def test_version_and_git_flag():
    """Version 1.0.0.dev0; git_commit carries -dirty exactly when gatool/, ssga/ or toybwr/ has uncommitted
    changes."""
    assert gatool.__version__ == "1.0.0.dev0"
    head = subprocess.run(["git", "-C", SRC, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not head:
        pytest.skip("not a git checkout")
    dirty = subprocess.run(["git", "-C", SRC, "status", "--porcelain", "--", "gatool", "ssga", "toybwr"],
                           capture_output=True, text=True).stdout.strip()
    assert runner.git_commit() == head + ("-dirty" if dirty else "")


def test_git_flag_covers_toybwr(tmp_path, monkeypatch):
    """A change under toybwr/ sets -dirty, as one under gatool/ or ssga/ does; a change elsewhere does not
    (F-0047, F-0049).  The check runs in a temporary git repository with the same top-level folders, so
    the real working tree is never changed: git_commit finds the repository from runner's __file__."""
    def git(*args):
        """Run git in the temporary repository (test identity, no signing); return its stdout."""
        return subprocess.run(["git", "-C", str(tmp_path), "-c", "user.name=test", "-c",
                               "user.email=test@example.invalid", "-c", "commit.gpgsign=false", *args],
                              capture_output=True, text=True, check=True).stdout
    try:
        git("init", "-q")
    except (OSError, subprocess.CalledProcessError):
        pytest.skip("git not available")
    for folder in ("gatool", "ssga", "toybwr", "docs"):
        (tmp_path / folder).mkdir()
        (tmp_path / folder / "__init__.py").write_text("# v1\n")
    git("add", "-A")
    git("commit", "-q", "-m", "init")
    head = git("rev-parse", "HEAD").strip()
    monkeypatch.setattr(runner, "__file__", str(tmp_path / "gatool" / "runner.py"))
    assert runner.git_commit() == head
    (tmp_path / "docs" / "__init__.py").write_text("# v2\n")              # outside the three folders
    assert runner.git_commit() == head
    for folder in ("toybwr", "ssga", "gatool"):
        git("checkout", "-q", "--", ".")
        assert runner.git_commit() == head
        (tmp_path / folder / "__init__.py").write_text("# changed\n")
        assert runner.git_commit() == head + "-dirty", folder
