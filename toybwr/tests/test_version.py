"""Version stamp of the model (SPEC-TECH-001 5.1 to 5.4, 7.6; AC-10) and the lock's baseline selection.

Traces to B-11.1 to B-11.8, B-5.6; test plan M4 TP-30 to TP-34; component note SPEC-COMP-M4.4-STAMP
sections 3, 3.1 to 3.5 and 7.1.

What it checks
    - The identifier grammar of 5.1 (v4), with the two patterns of SPEC-COMP-M4.4-STAMP 3.5. The
      patterns are first checked against the spec's own examples and against strings they must
      refuse, so a wrong pattern cannot make the stamp tests pass.
    - ``MODEL_VERSION``, ``__version__`` (the same object), ``RELEASED_DATA_SHA256`` (the 3.1 table at
      1.x) and ``data_sha256`` (the 5.3 rule, written here independently; ``about`` ignored; the
      argument not changed).
    - The model attributes ``data_path``, ``data_sha256``, ``data_is_released`` and ``version`` for
      each shipped file, for a copy in another folder, and for an edited copy (``.local``).
    - The result key ``model_version``: equal to ``version``, a ``str``, and ``.modified`` exactly when
      ``ctl`` or ``lim`` differ from the loaded file (5.4).
    - The command line: ``--version``, ``--reference`` and the ``model:`` line on standard error (3.6,
      4.4; SPEC-COMP-M4.4-STAMP 3.4).
    - The baseline rule of 7.6 (SPEC-COMP-M4.4-STAMP 7.1) in the model-side reader
      ``toybwr/tests/test_regression.py`` (``_baseline_tag``), and the chosen baseline's metadata. The
      GA-side reader's copy is checked in ``tests/test_bwr_toy_adapter.py``, because these tests block the
      GA package (10.1).

When these tests run
    The stamp arrives at M4.4 (commit 1: ``toybwr/version.py``, the attributes, the result key and the
    command-line options; commit 4: ``_baseline_tag``). Until a name exists, each test that needs it
    skips and names M4.4. The grammar self-checks and the independent hash of the shipped files run
    today.

Assumptions
    Run as ``python -m pytest toybwr/tests``. The 3.1 table holds at MAJOR version 1 only; at
    ``2.0.0-dev.1`` the dict is replaced (SPEC-COMP-M4.4-STAMP 3.1), so the table test skips there.
"""
import copy
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys

import numpy as np
import pytest

import toybwr
import toybwr.cli

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
#: SPEC-COMP-M4.4-STAMP 3.5, verbatim.
VERSION_RE = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-dev\.[1-9]\d*)?$")
#: From 2.1.0 the optional selection part ``.types.<12 hex>`` follows the data part
#: (SPEC-COMP-MC01-FUELLIB 3.6, T-11).
IDENTIFIER_RE = re.compile(r"^bwr-toy-(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-dev\.[1-9]\d*)?"
                           r"\+data\.[0-9a-f]{12}(\.types\.[0-9a-f]{12})?(\.local)?(\.modified)?$")
#: SPEC-COMP-M4.4-STAMP 3.1: the data hashes (5.3) of the three files at B0 (2de313f9), the 1.0.0 values.
RELEASED_1_0_0 = {
    "bwr_toy_data.json": "45cbb63666ac2dfa8dfaa213f3720783686c09723f1056d770aa7106314cc8b1",
    "bwr_toy_data_560.json": "fc2c1902f102b3c06c391e7c22d27df68888094b851a74d5061b5bf921f139b4",
    "bwr_toy_data_764.json": "4aca1f6e37756e1b3192c86b124504c732fdbb8af2e9223db6c219c99ab2dfc7",
}
B0_COMMIT = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"
M44 = "the version stamp ({}) arrives at M4.4 (SPEC-TECH-001 5, 9.3 item 3; SPEC-COMP-M4.4-STAMP 8, commit {})"


def _need_stamp():
    """Skip (naming M4.4) while ``toybwr.MODEL_VERSION`` does not exist."""
    if not hasattr(toybwr, "MODEL_VERSION"):
        pytest.skip(M44.format("toybwr/version.py", 1))


def _hash(d):
    """The data hash of SPEC-TECH-001 5.3, written here from the spec: SHA-256 of the canonical JSON
    of ``d`` without its top-level ``about`` key."""
    d = {k: v for k, v in d.items() if k != "about"}
    text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _load(path):
    """Parsed JSON of a file."""
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _major(v):
    """The MAJOR part of a version string."""
    return int(v.split(".")[0])


# =============================================================== 5.1 grammar (runs today)

GOOD_IDS = ["bwr-toy-1.0.0+data.0123456789ab", "bwr-toy-1.0.0+data.89abcdef0123.local",
            "bwr-toy-2.0.0-dev.1+data.0123456789ab", "bwr-toy-2.0.0-dev.1+data.0123456789ab.local.modified",
            "bwr-toy-2.0.0+data.0123456789ab", "bwr-toy-1.0.0+data.0123456789ab.modified",
            "bwr-toy-2.1.0+data.0123456789ab.types.89abcdef0123",
            "bwr-toy-2.1.0+data.0123456789ab.types.89abcdef0123.local.modified"]
BAD_IDS = ["bwr-toy-1.0.0+data.0123456789ab+modified",       # v3 form, two '+'
           "bwr-toy-1.0.0+data.0123456789AB",                # upper-case hex
           "bwr-toy-1.0.0+data.0123456789a",                 # 11 hex
           "bwr-toy-1.0.0+data.0123456789ab.modified.local",  # suffixes in the wrong order
           "bwr-toy-01.0.0+data.0123456789ab",               # leading zero
           "bwr-toy-2.0.0-dev.0+data.0123456789ab",          # dev.0
           "toybwr-1.0.0+data.0123456789ab",                 # package name, not model name
           "bwr-toy-1.0+data.0123456789ab",
           "bwr-toy-2.1.0+data.0123456789ab.local.types.0123456789ab",   # selection part after .local
           "bwr-toy-2.1.0+data.0123456789ab.types.0123456789a"]           # 11 hex in the selection part


@pytest.mark.parametrize("s", GOOD_IDS)
def test_grammar_accepts_spec_examples(s):
    """5.1 (v4): the spec's examples (with 12 hex digits put in for ``<h>``) parse."""
    assert IDENTIFIER_RE.match(s)


@pytest.mark.parametrize("s", BAD_IDS)
def test_grammar_refuses_invalid_forms(s):
    """5.1 (v4): forms the grammar excludes do not parse (self-check of the pattern)."""
    assert not IDENTIFIER_RE.match(s)


@pytest.mark.parametrize("v, ok", [("1.0.0", True), ("2.0.0-dev.1", True), ("10.20.30", True),
                                   ("1.0", False), ("1.0.0-dev.0", False), ("1.0.0-rc.1", False),
                                   ("v1.0.0", False), ("1.0.0+x", False)])
def test_version_grammar_self_check(v, ok):
    """5.1: the MODEL_VERSION pattern accepts semantic versions with an optional ``-dev.N`` only."""
    assert bool(VERSION_RE.match(v)) is ok


@pytest.mark.parametrize("name", sorted(RELEASED_1_0_0))
def test_shipped_file_hashes_equal_table(name):
    """5.3, SPEC-COMP-M4.4-STAMP 3.1, B-5.6: the independent 5.3 hash of each shipped file equals the
    3.1 table and the B0 baseline metadata, while the model is at MAJOR version 1 (runs today)."""
    if _major(getattr(toybwr, "MODEL_VERSION", "1.0.0")) != 1:
        pytest.skip("applies to model version 1 only; the data files changed in version 2")
    assert _hash(_load(os.path.join(DATA_DIR, name))) == RELEASED_1_0_0[name]
    meta = _load(os.path.join(os.path.dirname(__file__), "data", "bwr_toy_regression_baseline_v0.json"))
    assert meta["data_files"][name]["sha256_canonical"] == RELEASED_1_0_0[name]


# =============================================================== module names (5.2)

def test_model_version_and_dunder_version():
    """5.1, 5.2, TP-30: ``MODEL_VERSION`` matches the grammar, ``__version__ is MODEL_VERSION``, and
    both are listed in ``toybwr.__all__`` with ``RELEASED_DATA_SHA256`` and ``data_sha256``."""
    _need_stamp()
    assert isinstance(toybwr.MODEL_VERSION, str) and VERSION_RE.match(toybwr.MODEL_VERSION)
    assert toybwr.__version__ is toybwr.MODEL_VERSION
    from toybwr import version
    assert version.MODEL_VERSION is toybwr.MODEL_VERSION
    for n in ("MODEL_VERSION", "__version__", "RELEASED_DATA_SHA256", "data_sha256"):
        assert n in toybwr.__all__, n


def test_released_table():
    """SPEC-COMP-M4.4-STAMP 3.1: at 1.x, ``RELEASED_DATA_SHA256`` equals the 3.1 table exactly (three
    base names, 64 lower-case hex each)."""
    _need_stamp()
    if _major(toybwr.MODEL_VERSION) != 1:
        pytest.skip("applies to model version 1 only; version 2 has its own data-file hashes")
    assert toybwr.RELEASED_DATA_SHA256 == RELEASED_1_0_0


def test_released_table_matches_running_files():
    """7.6: ``RELEASED_DATA_SHA256`` always holds the files of the running version: every shipped file's
    hash is in it (any version)."""
    _need_stamp()
    assert set(toybwr.RELEASED_DATA_SHA256) == set(FILES.values())
    for name in FILES.values():
        assert toybwr.RELEASED_DATA_SHA256[name] == _hash(_load(os.path.join(DATA_DIR, name))), name


def test_import_reads_no_data_file():
    """9.3, SPEC-COMP-M4.4-STAMP 3: ``RELEASED_DATA_SHA256`` is a literal; ``import toybwr`` opens no
    ``.json`` file (checked in a fresh process with an audit hook on ``open``)."""
    _need_stamp()
    code = ("import sys; seen=[]\n"
            "sys.addaudithook(lambda ev, a: seen.append(str(a[0])) if ev == 'open' else None)\n"
            "import toybwr\n"
            "print([p for p in seen if p.endswith('.json')])")
    parent = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    out = subprocess.run([sys.executable, "-c", code], cwd=parent, capture_output=True, text=True, timeout=60)
    assert out.returncode == 0, out.stderr
    assert out.stdout.strip() == "[]", out.stdout


def test_data_sha256_rule():
    """5.3, TP-31: ``data_sha256`` equals the independent 5.3 hash; ``about`` does not change it; any
    other value does; the argument is not changed."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    before = copy.deepcopy(d)
    h = toybwr.data_sha256(d)
    assert d == before and "about" in d
    assert h == _hash(d)
    assert re.fullmatch(r"[0-9a-f]{64}", h)
    d2 = copy.deepcopy(d)
    d2["about"] = "another description"
    assert toybwr.data_sha256(d2) == h
    del d2["about"]
    assert toybwr.data_sha256(d2) == h
    d2["cycle"]["k_target"] = 1.001
    assert toybwr.data_sha256(d2) != h
    d3 = copy.deepcopy(d)
    d3["limits"] = dict(reversed(list(d3["limits"].items())))   # key order does not count
    assert toybwr.data_sha256(d3) == h


# =============================================================== model attributes (5.2, 3.2)

@pytest.mark.parametrize("size", sorted(FILES))
def test_model_attributes_for_shipped_files(size):
    """5.2, SPEC-COMP-M4.4-STAMP 3.2, TP-30: for each shipped file, ``data_path`` is its absolute path,
    ``data_sha256`` its 5.3 hash, ``data_is_released`` True, and ``version`` is
    ``bwr-toy-<MODEL_VERSION>+data.<12 hex>`` with no suffix."""
    _need_stamp()
    path = os.path.join(DATA_DIR, FILES[size])
    m = toybwr.ToyBWR(path)
    h = _hash(_load(path))
    assert os.path.isabs(m.data_path) and os.path.samefile(m.data_path, path)
    assert m.data_sha256 == h and m.data_is_released is True
    assert m.version == f"bwr-toy-{toybwr.MODEL_VERSION}+data.{h[:12]}"
    assert IDENTIFIER_RE.match(m.version)


def test_default_model_identifier_at_1_0_0():
    """SPEC-COMP-M4.4-STAMP 3.1: the 240-core identifier of 1.0.0 is ``bwr-toy-1.0.0+data.45cbb63666ac``."""
    _need_stamp()
    if toybwr.MODEL_VERSION != "1.0.0":
        pytest.skip("checks the identifier of model version 1.0.0 only")
    assert toybwr.ToyBWR().version == "bwr-toy-1.0.0+data.45cbb63666ac"


def test_copy_in_another_folder_is_released(tmp_path):
    """5.2: released-ness depends on the hash, not on the file's name or folder: a byte copy under
    another name is released, with the same identifier and a different ``data_path``."""
    _need_stamp()
    p = os.path.join(str(tmp_path), "renamed.json")
    shutil.copyfile(toybwr.DATA_PATH, p)
    m, m0 = toybwr.ToyBWR(p), toybwr.ToyBWR()
    assert m.data_is_released and m.version == m0.version and m.data_sha256 == m0.data_sha256
    assert m.data_path != m0.data_path


def test_about_edit_stays_released(tmp_path):
    """5.3: a copy with a different ``about`` text has the same hash, so it stays released."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    d["about"] = "my notes"
    p = os.path.join(str(tmp_path), "bwr_toy_data.json")
    with open(p, "w") as f:
        json.dump(d, f, indent=1)
    m = toybwr.ToyBWR(p)
    assert m.data_is_released and not m.version.endswith(".local")


def test_edited_copy_gives_local(tmp_path):
    """5.1, 5.2, B-11.3, TP-32: a copy with one value changed is not released; ``version`` ends with
    ``.local``, its hash part is the first 12 hex of the new hash, and results carry the same string."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    d["cycle"]["target_EFPD"] = 600.0
    p = os.path.join(str(tmp_path), "bwr_toy_data.json")
    with open(p, "w") as f:
        json.dump(d, f)
    m = toybwr.ToyBWR(p)
    h = _hash(d)
    assert m.data_sha256 == h and m.data_is_released is False
    assert m.version == f"bwr-toy-{toybwr.MODEL_VERSION}+data.{h[:12]}.local"
    assert IDENTIFIER_RE.match(m.version)
    r = m.evaluate_patterns(m.reference_pattern[None])
    assert r["model_version"] == m.version


def test_data_sha256_attribute_is_the_hash_at_load():
    """SPEC-COMP-M4.4-STAMP 3.2: ``m.data_sha256`` is the hash at load; a later change to ``m.lim``
    (the same object as ``m.data["limits"]``) does not change the attribute or ``m.version``."""
    _need_stamp()
    m = toybwr.ToyBWR()
    h, v = m.data_sha256, m.version
    m.lim["SDM_min"] = 0.02
    assert m.data_sha256 == h and m.version == v


# =============================================================== result key model_version (3.3, 5.4)

@pytest.fixture(scope="module")
def ref240():
    """(model, reference pattern as a batch of one) for the 240 core."""
    m = toybwr.ToyBWR()
    return m, m.reference_pattern[None]


def test_result_key_model_version(ref240):
    """3.3, 5.2, TP-33: ``evaluate_patterns`` and ``evaluate_loading`` return ``model_version``, one
    ``str`` per call, equal to ``m.version`` when the settings are as loaded."""
    _need_stamp()
    m, pat = ref240
    r = m.evaluate_patterns(pat)
    assert type(r["model_version"]) is str and r["model_version"] == m.version
    r2 = m.evaluate_loading(m.cand_type[pat], m.cand_E0[pat], fresh=m.cand_fresh[pat])
    assert r2["model_version"] == m.version


@pytest.mark.parametrize("where, key, value", [("ctl", "k_crit", 1.001), ("ctl", "mode", "sequence"),
                                               ("ctl", "enabled", False), ("lim", "SDM_min", 0.02),
                                               ("lim", "bundle_power_limit_MWt", 8.5)])
def test_modified_suffix(where, key, value):
    """5.4, B-11.4, TP-34: a change to ``ctl`` or ``lim`` after load gives ``model_version`` =
    ``version + ".modified"``; putting the value back removes the suffix; ``m.version`` never changes."""
    _need_stamp()
    m = toybwr.ToyBWR()
    pat = m.reference_pattern[None]
    d = getattr(m, where)
    old = d[key]
    d[key] = value
    r = m.evaluate_patterns(pat)
    assert r["model_version"] == m.version + ".modified" and IDENTIFIER_RE.match(r["model_version"])
    d[key] = old
    assert m.evaluate_patterns(pat)["model_version"] == m.version


def test_local_and_modified_together(tmp_path):
    """5.1: an edited file with changed settings gives ``...local.modified`` (in that order)."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    d["cycle"]["target_EFPD"] = 600.0
    p = os.path.join(str(tmp_path), "x.json")
    with open(p, "w") as f:
        json.dump(d, f)
    m = toybwr.ToyBWR(p)
    m.ctl["k_crit"] = 1.001
    mv = m.evaluate_patterns(m.reference_pattern[None])["model_version"]
    assert mv.endswith(".local.modified") and IDENTIFIER_RE.match(mv)


def test_stamp_changes_no_number(ref240):
    """3.3, 5.2: adding the key changes no other key (the lock checks every array; here a quick
    check that the result's arrays do not depend on the stamp: two evaluations agree bit for bit and
    ``model_version`` is the only ``str`` value; every other value is an array, except ``n_lim``, a
    Python int (3.4), and ``p_haling``, None when ``rank_by`` is not "haling")."""
    _need_stamp()
    m, pat = ref240
    r1, r2 = m.evaluate_patterns(pat), m.evaluate_patterns(pat)
    assert [k for k, v in r1.items() if isinstance(v, str)] == ["model_version"]
    for k, v in r1.items():
        if k == "model_version":
            continue
        assert isinstance(v, np.ndarray) or (k == "n_lim" and type(v) is int) or (k == "p_haling" and v is None), k
        assert np.asarray(v).tobytes() == np.asarray(r2[k]).tobytes(), k


# =============================================================== command line (3.6, 4.4)

def _cli(argv, capsys):
    """Run ``toybwr.cli.main(argv)``; return (exit code, standard output, standard error)."""
    try:
        rc = toybwr.cli.main(argv)
    except SystemExit as e:
        rc = e.code
    out, err = capsys.readouterr()
    return rc, out, err


@pytest.mark.parametrize("size", sorted(FILES))
def test_cli_version(size, capsys):
    """3.6, 5.2, SPEC-COMP-M4.4-STAMP 3.4: ``--version`` prints ``m.version`` alone on standard output
    and exits with 0; other options apart from ``--data`` are ignored."""
    _need_stamp()
    path = os.path.join(DATA_DIR, FILES[size])
    rc, out, err = _cli(["--version", "--data", path], capsys)
    assert rc == 0 and out == toybwr.ToyBWR(path).version + "\n"
    rc2, out2, _ = _cli(["--version", "--data", path, "--random", "3", "--seed", "1"], capsys)
    assert rc2 == 0 and out2 == out


def test_cli_version_local(tmp_path, capsys):
    """5.1: ``--version`` on an edited file prints the ``.local`` identifier."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    d["cycle"]["target_EFPD"] = 600.0
    p = os.path.join(str(tmp_path), "x.json")
    with open(p, "w") as f:
        json.dump(d, f)
    rc, out, _ = _cli(["--version", "--data", p], capsys)
    assert rc == 0 and out.strip().endswith(".local")


def test_cli_version_bad_file(tmp_path, capsys):
    """SPEC-COMP-M4.4-STAMP 3.4: a data file that fails to load gives the usual ``error:`` line and 2."""
    _need_stamp()
    rc, out, err = _cli(["--version", "--data", os.path.join(str(tmp_path), "missing.json")], capsys)
    assert rc == 2 and out == "" and err.startswith("error: FileNotFoundError:")


def test_cli_model_line_on_standard_error(capsys):
    """3.6, 5.2: a table run prints ``model: <model_version>`` on standard error; standard output is
    the table alone (its bytes are checked against B0 by the lock)."""
    _need_stamp()
    rc, out, err = _cli(["--random", "5", "--seed", "0"], capsys)
    assert rc == 0
    assert err.splitlines() == [f"model: {toybwr.ToyBWR().version}"]
    assert out.splitlines()[0].startswith("pattern") and "model:" not in out


def test_cli_reference(capsys):
    """B-3.1, 3.6: ``--reference`` evaluates the reference pattern: one table row whose numbers equal
    ``evaluate_patterns`` of the reference pattern, and the ``model:`` line."""
    _need_stamp()
    rc, out, err = _cli(["--reference"], capsys)
    assert rc == 0
    lines = out.splitlines()
    assert lines[0].startswith("pattern") and len(lines) == 2
    assert lines[1].split()[0] == "0"                    # K5 3: a batch of one row, labelled 0
    m = toybwr.ToyBWR()
    r = m.evaluate_patterns(m.reference_pattern[None])
    assert f"{r['L_efpd'][0]:.1f}" in lines[1]
    assert err.splitlines() == [f"model: {r['model_version']}"] and r["model_version"] == m.version


@pytest.mark.parametrize("other", [["--keys", "k.csv"], ["--random", "3"]])
def test_cli_reference_is_exclusive(other, capsys):
    """SPEC-COMP-M4.4-STAMP 3.4: ``--reference`` with ``--keys`` or ``--random`` is an argparse error
    (exit code 2, nothing on standard output)."""
    _need_stamp()
    rc, out, _ = _cli(["--reference"] + other, capsys)
    assert rc == 2 and out == ""


def test_cli_reference_without_pattern(tmp_path, capsys):
    """SPEC-COMP-M4.4-STAMP 3.4: a data file with no reference pattern gives
    ``error: ToyBWRInputError: <file> has no reference_pattern`` and exit code 2."""
    _need_stamp()
    d = _load(toybwr.DATA_PATH)
    del d["reference_pattern"]
    p = os.path.join(str(tmp_path), "noref.json")
    with open(p, "w") as f:
        json.dump(d, f)
    rc, out, err = _cli(["--reference", "--data", p], capsys)
    assert rc == 2 and out == ""
    line = [ln for ln in err.splitlines() if ln.startswith("error:")]
    assert len(line) == 1 and line[0].startswith("error: ToyBWRInputError: ")
    assert line[0].endswith("has no reference_pattern") and "noref.json" in line[0]


# =============================================================== baseline selection (7.6, STAMP 7.1)

def _reader():
    """The model-side lock reader, or skip (naming M4.4 commit 4) while it has no ``_baseline_tag``."""
    from toybwr.tests import test_regression
    if not hasattr(test_regression, "_baseline_tag"):
        pytest.skip(M44.format("_baseline_tag in the lock readers", 4))
    return test_regression


def _fake_baseline(folder, v):
    """Create empty ``bwr_toy_regression_baseline_<v>.npz`` and ``.json`` in ``folder``."""
    for ext in (".npz", ".json"):
        open(os.path.join(str(folder), f"bwr_toy_regression_baseline_{v}{ext}"), "w").close()


@pytest.mark.parametrize("v, files, tag", [(None, [], "v0"), ("1.0.0", [], "v0"), ("1.3.0", [], "v0"),
                                           ("1.0.0", ["1.0.0"], "1.0.0"),
                                           ("2.0.0-dev.1", ["2.0.0-dev.1"], "2.0.0-dev.1"),
                                           ("2.0.0", ["2.0.0-dev.1", "2.0.0"], "2.0.0")])
def test_baseline_tag(tmp_path, v, files, tag):
    """7.6, SPEC-COMP-M4.4-STAMP 7.1 steps 1 to 4: no version gives ``v0``; a version with its own
    pair of files gives that version; a 1.x without one gives ``v0``."""
    rd = _reader()
    for f in files:
        _fake_baseline(tmp_path, f)
    assert rd._baseline_tag(v, str(tmp_path)) == tag


@pytest.mark.parametrize("v, files", [("2.5.0", []), ("2.0.0", ["2.0.0-dev.1"]), ("3.0.0", [])])
def test_baseline_tag_fails_without_file(tmp_path, v, files):
    """SPEC-COMP-M4.4-STAMP 7.1 step 5: a version of MAJOR 2 or more without its own baseline fails
    with the exact message; it never falls back to ``v0``."""
    rd = _reader()
    for f in files:
        _fake_baseline(tmp_path, f)
    with pytest.raises(LookupError) as e:              # the built reader raises LookupError (d1c39b0)
        rd._baseline_tag(v, str(tmp_path))
    assert (f"no regression baseline for model version {v}: toybwr/tests/data/ has no "
            f"bwr_toy_regression_baseline_{v}.npz and .json; the full repository, with the GA code, makes "
            f"them with its baseline generator") in str(e.value)


def test_baseline_tag_one_file_of_the_pair_is_not_enough(tmp_path):
    """SPEC-COMP-M4.4-STAMP 7.1 step 3 needs both ``.npz`` and ``.json``: with only the ``.npz`` of
    ``2.0.0-dev.1`` the reader fails (step 5)."""
    rd = _reader()
    open(os.path.join(str(tmp_path), "bwr_toy_regression_baseline_2.0.0-dev.1.npz"), "w").close()
    with pytest.raises(LookupError):
        rd._baseline_tag("2.0.0-dev.1", str(tmp_path))


#: Metadata cases of 7.6 (SPEC-COMP-M4.4-STAMP 7.1; F-0289 item 2): (tag, metadata, running version,
#: the values the message must name, or None when the metadata belongs to the running version).
OTHER_COMMIT = "0123456789abcdef0123456789abcdef01234567"
METADATA_CASES = [
    ("v0", {"commit": B0_COMMIT}, "1.0.0", None),
    ("v0", {"commit": OTHER_COMMIT}, "1.0.0", (OTHER_COMMIT, B0_COMMIT)),
    ("v0", {}, "1.0.0", ("None", B0_COMMIT)),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.1+data.0123456789ab", "model_version": "2.0.0-dev.1"},
     "2.0.0-dev.1", None),
    ("2.0.0-dev.1", {"model_version": "2.0.0-dev.1"}, "2.0.0-dev.1", None),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.1+data.0123456789ab"}, "2.0.0-dev.1", None),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.2+data.0123456789ab", "model_version": "2.0.0-dev.2"},
     "2.0.0-dev.1", ("bwr-toy-2.0.0-dev.2+data.0123456789ab", "2.0.0-dev.1")),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.10+data.0123456789ab", "model_version": "2.0.0-dev.10"},
     "2.0.0-dev.1", ("2.0.0-dev.10", "2.0.0-dev.1")),
    ("2.0.0", {"identifier": "bwr-toy-2.0.0-dev.3+data.0123456789ab", "model_version": "2.0.0-dev.3"},
     "2.0.0", ("2.0.0-dev.3", "2.0.0")),
]


@pytest.mark.parametrize("tag, meta, v, names", METADATA_CASES)
def test_metadata_check_names_both(tag, meta, v, names):
    """7.6, SPEC-COMP-M4.4-STAMP 7.1 (F-0289 item 2), model-side reader: ``_metadata_mismatch`` returns
    None when the chosen baseline belongs to the running version (``v0``: the B0 commit; any other tag:
    the full identifier under ``identifier`` or the bare version under ``model_version``, as the
    generator writes them), and otherwise a message that names both the baseline's value and the
    running one: a ``_v0`` with another commit (or none), and a step baseline of another version
    (``2.0.0-dev.10`` is not ``2.0.0-dev.1``; a step's baseline is not the final version's)."""
    rd = _reader()
    msg = rd._metadata_mismatch(tag, meta, v)
    if names is None:
        assert msg is None, msg
    else:
        assert isinstance(msg, str) and msg
        for s in names:
            assert s in msg, (s, msg)


def test_running_version_selects_a_baseline_with_matching_metadata():
    """7.6, SPEC-COMP-M4.4-STAMP 7.1: the running version selects a baseline in ``toybwr/tests/data/``;
    for ``v0`` its metadata names commit 2de313f9; for any other tag its ``identifier`` (the key the
    generator writes, ``tests/make_bwr_regression_baseline.py``) has the running MODEL_VERSION as its
    version part. At 1.0.0 the tag is ``v0``."""
    rd = _reader()
    _need_stamp()
    data = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    tag = rd._baseline_tag(toybwr.MODEL_VERSION, data)
    meta = _load(os.path.join(data, f"bwr_toy_regression_baseline_{tag}.json"))
    if tag == "v0":
        assert meta["commit"] == B0_COMMIT
    else:
        assert meta["identifier"].startswith(f"bwr-toy-{toybwr.MODEL_VERSION}+data.")
    if toybwr.MODEL_VERSION == "1.0.0":
        assert tag == "v0"
