"""Output tests (technical spec Section 9; M4.3a): the reported design (test 7), the options not tried at
length (test 12), compare (test 15, with the extrapolation counts and marks of M4.3b), the per-type fresh counts
of run files and summaries (spec rev 3 Delta 8.1, B-4.2, B-4.3) and the history's feasibility count
(Delta 10, B-4.8).
Run from the repository root:  python3 -m pytest -q tests/gatool/test_outputs.py
"""
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import compare  # noqa: E402
from gatool.genomes import RefGenome  # noqa: E402
from gatool.loop import run_seed  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
from toybwr import ToyBWR  # noqa: E402

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
RESULTS = os.path.join(SRC, "results")
SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}


def short(out, variant="ref", seeds=(0, 1), **sections):
    """The short configuration (S§8.3: population 10, 3 generations, 2 cycles, SPE debut at 2)."""
    sections.setdefault("ga", {})
    sections["ga"] = dict(SHORT, **sections["ga"])
    if "spe" in variant:
        sections["spe"] = dict({"debuts": [2]}, **sections.get("spe", {}))
    return gatool.config(variant=variant, seeds=list(seeds), run={"workers": 1, "out": str(out)}, **sections)


def rec(out, seed=0):
    """The JSON run file of one seed."""
    return json.loads((out / f"run_seed{seed}.json").read_text())


@pytest.fixture(scope="module")
def m240():
    """The 240-bundle model."""
    return ToyBWR()


@pytest.fixture(scope="module")
def ref_run(tmp_path_factory):
    """Folder of a short ref run, seeds 0 and 1 (default problem, toybwr in the repo)."""
    out = tmp_path_factory.mktemp("ref") / "run"
    gatool.run(short(out))
    return out


# test 7: the reported design -----------------------------------------------------------------------
@pytest.mark.parametrize("variant", ["ref", "cp", "af", "cp+spe"])
def test_reported_is_fittest_without_ss(tmp_path, variant):
    """Without ss the reported design is the fittest: the hall-of-fame best, whose selection fitness is the
    best of every generation."""
    out = tmp_path / "run"
    gatool.run(short(out, variant, seeds=[1]))
    r = rec(out, 1)
    assert r["reported"] == r["fittest"]
    assert r["fittest"]["F_at_selection"] == max(h["best_F"] for h in r["history"]) == r["hof"][0]["F"]


@pytest.mark.parametrize("variant", ["ss", "cp+ss", "cp+ss+spe"])
def test_reported_with_ss(tmp_path, variant):
    """With ss the reported design is the most appealing of the top_k_final fittest of the final
    generation (with top_k_final = top_k_elite, the history's appeal pick of the last generation); the
    fittest design is still the hall-of-fame best."""
    out = tmp_path / "run"
    gatool.run(short(out, variant, seeds=[1], ss={"top_k_elite": 4, "top_k_final": 4}))
    r = rec(out, 1)
    last = r["history"][-1]
    assert r["reported"]["F_at_selection"] == last["app_F"]
    # the reported figures come from the design evaluated alone, up to about 1e-5 from the batch value
    assert r["reported"]["appeal"] == pytest.approx(last["app_appeal"], abs=1e-4)
    assert r["fittest"]["F_at_selection"] == max(h["best_F"] for h in r["history"]) == r["hof"][0]["F"]
    assert "appeal" in r["reported"] and "appeal" in r["fittest"]


# test 12: options not run at length ----------------------------------------------------------------
@pytest.mark.parametrize("variant,sections", [
    ("ref", {"ga": {"n_elite": 3}}),
    ("cp", {"ga": {"n_elite": 3}}),
    ("cp+ss+spe", {"spe": {"debut_parent": "both"}}),
    ("cp+spe", {"spe": {"debut_mode": "random"}}),
    ("cp", {"cp": {"mutation": "gaussian"}}),
])
def test_untried_options_run(tmp_path, variant, sections):
    """n_elite = 3, debut_parent = both, debut_mode = random and cp.mutation = gaussian each run the short
    configuration to the end: run files and summary written, every reported and fittest design valid,
    the option recorded in the run file."""
    out = tmp_path / "run"
    rows = gatool.run(short(out, variant, **sections))
    assert not any("error" in r for r in rows)
    summ = json.loads((out / "summary.json").read_text())
    assert summ["seeds"] == [0, 1] and summ["all_valid"]
    sec, kv = [(k, v) for k, v in sections.items() if k != "ga" or "n_elite" in v][0]
    for k, v in kv.items():
        assert rec(out)["config"][sec][k] == v


def test_n_elite_keeps_three(m240, monkeypatch):
    """With n_elite = 3 the three fittest designs of each generation lead the next one, in rank order."""
    cfg, info = resolve({"run": {"variant": "ref"}, "ga": dict(SHORT, n_elite=3, n_gen=4)})
    assert not validate(cfg, info, m240)[0]
    seen = []
    real = RefGenome.evaluate

    def spy(self, pop):
        """Record each generation's design keys and selection fitness."""
        res = real(self, pop)
        seen.append(([self.key(g) for g in pop], [r["F"] for r in res]))
        return res
    monkeypatch.setattr(RefGenome, "evaluate", spy)
    run_seed(cfg, m240, 0)
    assert len(seen) == 5
    for (keys, F), (nxt, _) in zip(seen, seen[1:]):
        assert nxt[:3] == [keys[i] for i in np.argsort(-np.asarray(F), kind="stable")[:3]]


# per-type counts and the feasibility count ---------------------------------------------------------
def test_per_type_counts_in_run_files_and_summary(ref_run):
    """Each design's n_fresh_by_type has one count per fresh type of the problem in data-file order, zeros
    included, summing to n_fresh; the summary gives n_fresh_<type> statistics for each type and prints
    them."""
    for s in (0, 1):
        r = rec(ref_run, s)
        for d in (r["reported"], r["fittest"]):
            assert list(d["n_fresh_by_type"]) == r["config"]["fuel"]["fresh"] == ["A", "B"]
            assert sum(d["n_fresh_by_type"].values()) == d["n_fresh"]
    summ = json.loads((ref_run / "summary.json").read_text())
    text = (ref_run / "summary.txt").read_text()
    for t in ("A", "B"):
        v = [row["n_fresh_by_type"][t] for row in summ["rows"]]
        assert summ["stats"][f"n_fresh_{t}"]["mean"] == pytest.approx(np.mean(v))
        assert f"n_fresh_{t}" in text


def test_per_type_counts_with_zeros_under_selection(tmp_path):
    """Under a selection, types the reported design does not load still get a count of 0, and burned-only
    types (A and B) are not listed."""
    out = tmp_path / "run"
    gatool.run(short(out, seeds=[0], fuel={"fresh_types": ["E45G4", "E46G6", "E47G8"]}))
    r = rec(out)
    for d in (r["reported"], r["fittest"]):
        assert list(d["n_fresh_by_type"]) == ["E45G4", "E46G6", "E47G8"]
        assert sum(d["n_fresh_by_type"].values()) == d["n_fresh"]


@pytest.mark.parametrize("variant", ["ref", "cp"])
def test_feasibility_count(m240, variant, monkeypatch):
    """The history's n_feasible counts the designs within both limits of Table 4 (Delta 10): no PBPR excess
    in any state up to the target and SDM >= SDM_min; the criticality term of the prototype is gone."""
    from gatool import genomes
    cls = genomes.CPGenome if variant == "cp" else genomes.RefGenome
    cfg, info = resolve({"run": {"variant": variant}, "ga": dict(SHORT, n_gen=4)})
    assert not validate(cfg, info, m240)[0]
    seen = []
    real = cls.evaluate

    def spy(self, pop):
        """Record each generation's results."""
        res = real(self, pop)
        seen.append(res)
        return res
    monkeypatch.setattr(cls, "evaluate", spy)
    out = run_seed(cfg, m240, 0)
    sdm_min = m240.lim["SDM_min"]
    assert len(seen) == len(out["history"])
    for h, res in zip(out["history"], seen):
        assert h["n_feasible"] == sum(r["f_pbpr"] == 0 and r["sdm"] >= sdm_min for r in res)


# test 15: compare -----------------------------------------------------------------------------------
def stored_folder(path, rows):
    """A stored-module-style folder: multiseed_summary.json with these rows (no run files)."""
    path.mkdir()
    (path / "multiseed_summary.json").write_text(json.dumps(rows))
    return path


def stored_row(seed, model, n_fresh=20, **counts):
    """One stored row with the fields compare reads, plus the given count keys."""
    return dict(seed=seed, F=799.0 + seed / 10, L_efpd=500.0, cost=25.0, pbpr=0.99, sdm=0.04, n_fresh=n_fresh,
                f_k=0.01, f_pbpr=0.0, model_version=model, **counts)


def test_compare_stored_a_b_reader():
    """The stored A and B results compare as before: n_A and n_B become per-type columns, and the table of
    the stored CPGA, SPECPGA and reference runs gives the stored comparison's generation columns plus 70."""
    c = compare.load(os.path.join(RESULTS, "cpga"))
    stored = {r["seed"]: r for r in json.load(open(os.path.join(RESULTS, "cpga", "multiseed_summary.json")))}
    for x in c["rows"]:
        assert x["by_type"] == {"A": stored[x["seed"]]["n_A"], "B": stored[x["seed"]]["n_B"]}
    text = compare.compare([f"R={os.path.join(RESULTS, 'ssga-bwr', 'reference-ga')}",
                            f"S={os.path.join(RESULTS, 'specpga')}"])
    head = [x for x in text.splitlines() if x.startswith("Mean best F_ref by generation")][0]
    assert [int(g) for g in head.split()[5:]] == [0, 10, 20, 24, 25, 26, 30, 40, 50, 60, 70, 75]
    assert "n_A" in text and "n_B" in text


def test_compare_per_type_columns_union_in_order(tmp_path, ref_run):
    """One column per fresh type over every type of any listed configuration, in order of first
    appearance, 0 where a configuration lacks it; stored rows may carry n_fresh_by_type or n_<Name> keys."""
    model = rec(ref_run)["model_version"]
    a = stored_folder(tmp_path / "a", [stored_row(s, model, n_fresh_by_type={"E45G4": 12, "A": 8}) for s in (0, 1)])
    b = stored_folder(tmp_path / "b", [stored_row(s, model, n_C=5, n_A=15) for s in (0, 1)])
    text = compare.compare([f"G={ref_run}", f"X={a}", f"Y={b}"])
    head = [x for x in text.splitlines() if x.startswith("GA ")][0].split()
    assert head[1:-2] == ["F_ref", "L_efpd", "cost", "pbpr", "sdm", "n_fresh", "n_A", "n_B", "n_E45G4", "n_C"]
    means = re.findall(r"(-?[\d.]+)\+-", [x for x in text.splitlines() if x.startswith("X ")][0])
    assert means[6:10] == ["8.000", "0.000", "12.000", "0.000"]           # n_A, n_B, n_E45G4, n_C
    means = re.findall(r"(-?[\d.]+)\+-", [x for x in text.splitlines() if x.startswith("Y ")][0])
    assert means[6:10] == ["15.000", "0.000", "0.000", "5.000"]


@pytest.mark.parametrize("counts", [dict(n_A=10, n_B=9), dict(n_A=10, n_B=10, n_X=1), dict(n_fresh_by_type={"A": 3})])
def test_compare_refuses_bad_sums(tmp_path, counts):
    """A stored row whose per-type counts do not sum to n_fresh stops compare with exit code 2, naming the
    folder and the seed (a capitalised n_ key that is not a type is caught the same way)."""
    d = stored_folder(tmp_path / "bad", [stored_row(0, "bwr-toy-2.0.0+data.4b40e548443b", **counts)])
    with pytest.raises(compare.CompareError, match=r"bad.*seed 0"):
        compare.compare([str(d)])
    p = subprocess.run([sys.executable, "-m", "gatool", "compare", str(d)], cwd=SRC, capture_output=True, text=True)
    assert p.returncode == 2 and str(d) in p.stderr and "seed 0" in p.stderr, p.stderr


def test_compare_refuses_mixed_identifiers(ref_run):
    """compare refuses a gatool run and the stored runs, which have different toy model identifiers, with
    exit code 2 naming both."""
    model = rec(ref_run)["model_version"]
    if model == "bwr-toy-2.0.0+data.4b40e548443b":
        pytest.skip("the repo's toybwr is 2.0.0: the identifiers do not differ")
    with pytest.raises(compare.CompareError, match="different toy model identifiers"):
        compare.compare([str(ref_run), os.path.join(RESULTS, "cpga")])
    p = subprocess.run([sys.executable, "-m", "gatool", "compare", f"G={ref_run}", f"C={RESULTS}/cpga"], cwd=SRC,
                       capture_output=True, text=True)
    assert p.returncode == 2 and model in p.stderr and "bwr-toy-2.0.0" in p.stderr, p.stderr


def test_compare_generation_columns_follow_runs(tmp_path):
    """The generation columns follow the runs: every 10th generation, the last one, and each SPE debut
    minus one, the debut and plus one (a short cp+spe run, 12 generations, debut at 5)."""
    assert compare.generation_columns(76, {25}) == [0, 10, 20, 24, 25, 26, 30, 40, 50, 60, 70, 75]
    assert compare.generation_columns(4, set()) == [0, 3]
    assert compare.generation_columns(0, {2}) == []
    out = tmp_path / "run"
    gatool.run(short(out, "cp+spe", seeds=[0], ga={"n_gen": 12}, spe={"debuts": [5]}))
    text = compare.compare([str(out)])
    head = [x for x in text.splitlines() if x.startswith("Mean best F_ref by generation")][0]
    assert [int(g) for g in head.split()[5:]] == [0, 4, 5, 6, 10, 12]


def test_compare_writes_table_and_figure(tmp_path, ref_run):
    """compare --out writes comparison.txt and, when matplotlib imports, fitness_vs_generation.png."""
    out = tmp_path / "cmp"
    p = subprocess.run([sys.executable, "-m", "gatool", "compare", f"G={ref_run}", "--out", str(out)], cwd=SRC,
                       capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    assert "G " in (out / "comparison.txt").read_text()
    try:
        import matplotlib  # noqa: F401
    except ImportError:
        pytest.skip("matplotlib is not installed: the figure is not written (B-4.4)")
    assert (out / "fitness_vs_generation.png").read_bytes()[:8] == b"\x89PNG\r\n\x1a\n"


def test_compare_extrapolation_counts_and_marks(tmp_path, ref_run):
    """Per configuration, the count of reported designs with ``efpd_extrapolated`` (M4.3b, Delta 9.4), and an
    [x] mark on each such seed in the per-seed lines; a stored module run carries no flag, so its count is
    "n/a".  The second configuration is a copy of a short ref run with seed 1's reported design flagged."""
    model = rec(ref_run)["model_version"]
    x = tmp_path / "x"
    shutil.copytree(ref_run, x)
    r1 = rec(x, 1)
    assert r1["reported"]["efpd_extrapolated"] is False and rec(x, 0)["reported"]["efpd_extrapolated"] is False
    r1["reported"]["efpd_extrapolated"] = True
    (x / "run_seed1.json").write_text(json.dumps(r1))
    s = stored_folder(tmp_path / "s", [stored_row(k, model, n_A=10, n_B=10) for k in (0, 1)])
    lines = compare.compare([f"G={ref_run}", f"X={x}", f"S={s}"]).splitlines()
    i = lines.index([y for y in lines if y.startswith("Reported designs with a cycle length extrapolated")][0])
    assert lines[i + 1].split() == ["G", "*", "0", "of", "2"]            # "*": the short runs carry W3
    assert lines[i + 2].split() == ["X", "*", "1", "of", "2"]
    assert lines[i + 3].split()[:6] == ["S", "n/a:", "2", "of", "2", "seeds"]
    seed = {k: [y for y in lines if y.startswith(f"  seed {k}:")][0].split(" | ") for k in (0, 1)}
    assert [p.endswith("[x]") for p in seed[0]] == [False, False, False]
    assert [p.endswith("[x]") for p in seed[1]] == [False, True, False]
