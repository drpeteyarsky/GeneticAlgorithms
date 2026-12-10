"""Validation tests: one per error E1 to E12 and warning W1 to W5 (spec Section 7), plus the CLI's exit
code 2 with every error listed.  Run from bundle/src:  python3 -m pytest -q gatool_tests"""
import json
import os
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from gatool.settings import VERIFIED_240, VERIFIED_240_IDS, resolve, validate, verified_240  # noqa: E402
from toybwr import ToyBWR  # noqa: E402

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


@pytest.fixture(scope="module")
def m240():
    """The 240-bundle model."""
    return ToyBWR()


def check(user, model=None):
    """(error codes, warning codes) of a user configuration."""
    cfg, info = resolve(user)
    e, w, _ = validate(cfg, info, model)
    return [c for c, _ in e], [c for c, _ in w]


def test_defaults_clean(m240):
    """Every preset at its defaults validates with no error (10 seeds, 240 core).  Its only warning is W1,
    exactly when VERIFIED_240_IDS does not list the preset's combination under the 240 default problem's
    identifier (technical Section 8, item 4; F-0020): before the M4.4 freeze every preset warned W1 there."""
    combos = VERIFIED_240_IDS.get(m240.version, ())
    for p, name in (("reference", "ref"), ("cpga", "cp"), ("afga", "af"), ("ssga", "ss"), ("specpga", "cp+spe")):
        assert check({"preset": p}, m240) == ([], [] if name in combos else ["W1"]), (p, m240.version)


def test_selection_identifier_never_verified():
    """An identifier with a selection part (.types.<12 hex>) is never verified, even on a verified data
    hash and a stored-result combination (technical Section 8, item 4)."""
    for vid, combos in VERIFIED_240_IDS.items():
        assert combos <= set(VERIFIED_240) and all(verified_240(n, vid) for n in combos)
        sel = vid + ".types.0123456789ab"
        assert not any(verified_240(n, sel) for n in VERIFIED_240), sel
    assert not verified_240("cp", "bwr-toy-2.0.0+data.4b40e548443b.types.0123456789ab")


@pytest.mark.parametrize("user,code", [
    ({"run": {"variant": "spe"}}, "E1"),
    ({"run": {"variant": "af+ss+spe"}}, "E1"),
    ({"run": {"variant": "cp"}, "ref": {"relax": True}}, "E2"),
    ({"run": {"variant": "cp+spe"}, "cp": {"mutation": "gaussian"}}, "E3"),
    ({"run": {"variant": "cp+spe"}, "spe": {"debuts": [25, 50]}}, "E4"),
    ({"run": {"variant": "cp+spe"}, "spe": {"stages": [["dmax"], ["move", "fresh", "dmax"]]}}, "E4"),
    ({"run": {"variant": "cp+spe"}, "spe": {"debuts": [80]}}, "E4"),
    ({"run": {"variant": "cp+spe"}, "spe": {"stages": [["move"], ["move", "fresh"]]}}, "E4"),
    ({"run": {"variant": "cp+spe"}, "cp": {"freeze_dmax": True}}, "E5"),
    ({"run": {"variant": "ref"}, "ss": {"p_elite": 0.3}}, "E6"),
    ({"run": {"variant": "ref"}, "fom": {"cost": {"role": "appeal"}}}, "E6"),
    ({"run": {"variant": "ref"}, "ga": {"popsize": 10}}, "E6"),
    ({"run": {"variant": "ref"}, "fom": {"sdm": {"w_plus": 0.5}}}, "E6"),
    ({"ga": {"pop_size": 2}}, "E7"),
    ({"ga": {"p_mut": 1.5}}, "E7"),
    ({"run": {"variant": "ss"}, "ss": {"top_k_final": 100}}, "E7"),
    ({"run": {"variant": "ss"}, "ss": {"k_mate": 75}}, "E7"),
    ({"run": {"variant": "ss"}, "fom": {"cost_per_efpd": {"role": "off"}}}, "E10"),
    ({"run": {"variant": "ref"}, "fom": {"k": {"form": "asym"}}}, "E11"),
    ({"run": {"variant": "cp+spe"}, "spe": {"frozen_design": "Z"}}, "E12"),
])
def test_errors(m240, user, code):
    """Each error condition is reported with its code."""
    errors, _ = check(user, m240)
    assert code in errors, errors


def test_e8_no_reference_pattern(tmp_path):
    """E8: a data file with no reference pattern."""
    with open(os.path.join(SRC, "toybwr", "data", "bwr_toy_data.json")) as f:
        d = json.load(f)
    d.pop("reference_pattern")
    p = tmp_path / "noref.json"
    p.write_text(json.dumps(d))
    errors, _ = check({"run": {"data": str(p)}})
    assert "E8" in errors


def test_e8_no_checkerboard(tmp_path):
    """E8: a reference pattern with no central fresh/once checkerboard while the heuristic is on; the
    same file passes with heuristics.checkerboard = false."""
    with open(os.path.join(SRC, "toybwr", "data", "bwr_toy_data.json")) as f:
        d = json.load(f)
    m = ToyBWR()
    ref = list(d["reference_pattern"])
    # swap the first central fresh candidate with a fresh one outside the centre block: no change.
    # Instead put a twice-burned candidate at the first central location (and the central one there).
    cen = [k for k in range(m.n_pos) if m.nodes[k, 0] < 4 and m.nodes[k, 1] < 4][0]
    tw = [k for k in range(m.n_pos) if m.cand_batch[ref[k]] == "twice"][0]
    ref[cen], ref[tw] = ref[tw], ref[cen]
    d["reference_pattern"] = ref
    p = tmp_path / "nocb.json"
    p.write_text(json.dumps(d))
    errors, _ = check({"run": {"data": str(p)}})
    assert "E8" in errors
    errors, _ = check({"run": {"data": str(p)}, "heuristics": {"checkerboard": False,
                                                                "twice_burned_periphery": False}})
    assert "E8" not in errors


def test_e9_out_folder(tmp_path, m240):
    """E9: an output folder that holds results of another configuration."""
    (tmp_path / "run_seed0.json").write_text(json.dumps({"config_hash": "something-else"}))
    errors, _ = check({"run": {"out": str(tmp_path)}}, m240)
    assert "E9" in errors


def test_e12_missing_descriptors():
    """E12 (a): with the loading gene, a data file whose types carry no loadings (the synthetic three-type
    file, in toybwr 2.0.0's format) is refused, naming every type; with the old gene the fresh types of its
    default problem (A, B; C has no fresh candidates) have both values; without cp nothing is needed; a full
    loading table lets the loading gene run (technical R6, R7, R15)."""
    # shortcut: synthetic type C, for tests of generality only (spec Section 6); the released library cases are
    # test 4's (test_cores.py::test_fuel_library); replace if toybwr ships a multi-type test file
    p = os.path.join(DATA, "bwr_toy_data_3types.json")
    cfg, info = resolve({"run": {"variant": "cp", "data": p}})
    e, _, _ = validate(cfg, info)
    assert [c for c, _ in e] == ["E12"] and "(a)" in e[0][1] and "['A', 'B', 'C']" in e[0][1]
    errors, _ = check({"run": {"variant": "ref", "data": p}})
    assert "E12" not in errors
    errors, _ = check({"run": {"variant": "cp", "data": p}, "cp": {"fresh_gene": "enrichment_gd"}})
    assert "E12" not in errors
    table = {t: {"u235_kg_per_m": 1.7 + 0.1 * i, "gd2o3_kg_per_m": 0.1 * i} for i, t in enumerate("ABC")}
    errors, _ = check({"run": {"variant": "cp", "data": p}, "fuel": table})
    assert "E12" not in errors


@pytest.mark.parametrize("user,code", [
    ({"run": {"variant": "cp+ss"}}, "W1"),
    ({"run": {"variant": "ref", "core": 560}}, "W1"),
    ({"run": {"variant": "ss"}, "fom": {"cost": {"role": "both"}}}, "W2"),
    ({"preset": "ssga", "ss": {"top_k_elite": 5}}, "W3"),
    ({"run": {"variant": "ref"}, "fom": {"pbpr": {"states": "worst"}}}, "W3"),
    ({"run": {"variant": "ref"}, "heuristics": {"checkerboard": False}}, "W3"),
    ({"run": {"seeds": [0, 1]}}, "W4"),
    ({"run": {"variant": "af"}, "fom": {"pbpr": {"form": "linear"}, "sdm": {"form": "linear"}}}, "W5"),
    ({"run": {"variant": "ref"}, "fom": {"sdm": {"form": "asym"}}}, "W5"),
])
def test_warnings(m240, user, code):
    """Each warning condition is reported with its code (and no error)."""
    errors, warns = check(user, None if "core" in user.get("run", {}) else m240)
    assert not errors, errors
    assert code in warns, warns


def test_w5_names_run_by_table(m240):
    """W5: the run is named by the figures-of-merit table, not by the token."""
    cfg, info = resolve({"run": {"variant": "ref"}, "fom": {"sdm": {"form": "asym"}}})
    validate(cfg, info, m240)
    assert cfg["run"]["variant"] == "af"


def test_cli_lists_all_errors_exit_2(tmp_path):
    """The CLI stops before any run with exit code 2 and lists every error at once."""
    out = tmp_path / "o"
    p = subprocess.run([sys.executable, "-m", "gatool", "run", "--variant", "ss+spe", "--out", str(out),
                        "--set", "ga.p_mut=2", "--set", "ss.k_mate=0", "--set", "fom.k.form=asym"],
                       cwd=SRC, capture_output=True, text=True)
    assert p.returncode == 2
    for code in ("E1", "E7", "E11"):
        assert f"error {code}" in p.stderr, p.stderr
    assert not out.exists()


def test_list_old_gene_rows():
    """F-0139: ``gatool list`` says that the stored 240 results of ``cp`` and ``cp+spe`` are the ``cpga`` and
    ``specpga`` presets' (old gene) and that the default loading gene is new; the other verified rows keep
    their status."""
    p = subprocess.run([sys.executable, "-m", "gatool", "list"], cwd=SRC, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    rows = {ln.split()[1]: ln.split(None, 2)[2] for ln in p.stdout.splitlines() if ln[:4].strip().isdigit()}
    assert rows["cp"] == ("verified on 240 as the cpga preset (old gene, 10 seeds); "
                          "new with the default loading gene")
    assert rows["cp+spe"] == ("verified on 240 as the specpga preset (old gene, 10 seeds); "
                              "new with the default loading gene")
    assert rows["ref"] == "verified on 240 (10 seeds)" and rows["af"] == "verified on 240 (5 seeds)"
    assert len(rows) == 16


def test_warnings_stored_in_run_file(tmp_path):
    """Warnings are printed and stored in the run file."""
    out = tmp_path / "o"
    p = subprocess.run([sys.executable, "-m", "gatool", "run", "--variant", "cp+ss", "--seeds", "0", "--out", str(out),
                        "--set", "ga.pop_size=6", "--set", "ga.n_gen=1", "--set", "ga.n_cycles=2",
                        "--set", "ss.top_k_elite=3", "--set", "ss.top_k_final=3"],
                       cwd=SRC, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    rec = json.loads((out / "run_seed0.json").read_text())
    codes = [c for c, _ in rec["warnings"]]
    assert {"W1", "W3", "W4"} <= set(codes)
    assert "warning W1" in p.stdout


# W1 and verified (technical Section 8, item 4; F-0020, F-0048; M4.3a) ------------------------------
def run_meta(monkeypatch, tmp_path, user):
    """(warning codes, run-file fields common to every seed) of ``gatool.run(user)``, with the seed itself
    replaced by a stub, so a full-length preset is checked in no time (nothing is written but the folder)."""
    import gatool
    from gatool import runner
    seen = {}

    def stub(cfg, seed, warns, meta, verbose):
        """Record the run's warnings and common fields instead of running the seed."""
        seen.update(meta=meta, warns=[c for c, _ in warns])
        return dict(seed=seed)
    monkeypatch.setattr(runner, "_seed", stub)
    gatool.run(dict(user, run=dict(user.get("run", {}), out=str(tmp_path / "o"))))
    return seen["warns"], seen["meta"]


def test_w1_and_verified_by_identifier(monkeypatch, tmp_path, m240):
    """A preset on an identifier in VERIFIED_240_IDS has no W1 and is verified; the same preset on an
    identifier not in it (the repo's toybwr before the freeze, or the 560 core) warns W1 and is not
    verified.  The 240 identifier is added to VERIFIED_240_IDS in this test process only."""
    from gatool import settings
    user = {"preset": "ssga", "run": {"seeds": list(range(5))}}
    if "ss" not in VERIFIED_240_IDS.get(m240.version, ()):
        warns, meta = run_meta(monkeypatch, tmp_path / "a", user)
        assert warns == ["W1"] and meta["verified"] is False
    monkeypatch.setattr(settings, "VERIFIED_240_IDS", {**VERIFIED_240_IDS, m240.version: frozenset(VERIFIED_240)})
    warns, meta = run_meta(monkeypatch, tmp_path / "b", user)
    assert warns == [] and meta["verified"] is True and meta["model_version"] == m240.version
    warns, meta = run_meta(monkeypatch, tmp_path / "c", dict(user, run=dict(user["run"], core=560)))
    assert warns == ["W1"] and meta["verified"] is False


def test_w3_alone_gives_no_w1_and_not_verified(monkeypatch, tmp_path, m240):
    """F-0048: on a verified identifier, a stored-result preset with one changed parameter warns W3 only
    (no W1), and its run files say verified false."""
    from gatool import settings
    monkeypatch.setattr(settings, "VERIFIED_240_IDS", {**VERIFIED_240_IDS, m240.version: frozenset(VERIFIED_240)})
    warns, meta = run_meta(monkeypatch, tmp_path, {"preset": "ssga", "run": {"seeds": list(range(5))},
                                                   "ss": {"top_k_elite": 5}})
    assert warns == ["W3"] and meta["verified"] is False


def test_w1_without_stored_results(monkeypatch, tmp_path, m240):
    """A combination with no stored results warns W1 even on a verified identifier."""
    from gatool import settings
    monkeypatch.setattr(settings, "VERIFIED_240_IDS", {**VERIFIED_240_IDS, m240.version: frozenset(VERIFIED_240)})
    warns, meta = run_meta(monkeypatch, tmp_path, {"run": {"variant": "cp+ss", "seeds": list(range(5))}})
    assert warns == ["W1"] and meta["verified"] is False


# Test 1, M4.4 part (T1.d): VERIFIED_240_IDS as the freeze commit sets it (technical Section 8, item 4) ------
#: the frozen toybwr's 240 identifier and its combinations, as the freeze record states
#: (.devteam/gatool/build/notes/M4.4-freeze.md; cp+spe only after the specpga S§9.1 pass, decision #16)
FROZEN_240_ID = "bwr-toy-2.2.0+data.ad4809074f80"
FROZEN_240_COMBOS = frozenset({"ref", "cp", "af", "ss", "cp+spe"})
PRESET_COMBO = {"reference": "ref", "cpga": "cp", "afga": "af", "ssga": "ss", "specpga": "cp+spe"}


def test_freeze_entry(m240):
    """The freeze commit adds the frozen 240 identifier with the combinations of the freeze record, keeps
    2.0.0's entry with all five, and adds no identifier with a selection part; the repo's toybwr is the
    frozen one."""
    assert m240.version == FROZEN_240_ID
    assert VERIFIED_240_IDS[FROZEN_240_ID] == FROZEN_240_COMBOS
    assert VERIFIED_240_IDS["bwr-toy-2.0.0+data.4b40e548443b"] == frozenset(VERIFIED_240)
    assert not any(".types." in vid or vid.startswith("bwr-toy-2.1.0") for vid in VERIFIED_240_IDS)


@pytest.mark.parametrize("preset", list(PRESET_COMBO))
def test_presets_on_frozen_identifier(monkeypatch, tmp_path, m240, preset):
    """T1.d: on the frozen identifier reference, cpga, afga and ssga warn no W1 and are verified; specpga
    does the same if the freeze added cp+spe, and otherwise warns W1 and is not verified."""
    warns, meta = run_meta(monkeypatch, tmp_path, {"preset": preset})
    listed = PRESET_COMBO[preset] in FROZEN_240_COMBOS
    assert meta["model_version"] == FROZEN_240_ID
    assert (warns, meta["verified"]) == (([], True) if listed else (["W1"], False)), preset


def test_specpga_without_cp_spe_entry(monkeypatch, tmp_path, m240):
    """T1.d, the other branch of decision #16: with cp+spe left out of the frozen entry, specpga warns W1
    and is not verified, and cpga is still verified (the entry is per combination)."""
    from gatool import settings
    monkeypatch.setattr(settings, "VERIFIED_240_IDS",
                        {**VERIFIED_240_IDS, FROZEN_240_ID: FROZEN_240_COMBOS - {"cp+spe"}})
    warns, meta = run_meta(monkeypatch, tmp_path / "s", {"preset": "specpga"})
    assert warns == ["W1"] and meta["verified"] is False
    warns, meta = run_meta(monkeypatch, tmp_path / "c", {"preset": "cpga"})
    assert warns == [] and meta["verified"] is True


def test_loading_gene_never_verified(monkeypatch, tmp_path, m240):
    """T1.d: --preset cpga --set cp.fresh_gene=loading warns W3 and W1 on the frozen identifier; cp with the
    loading gene has no stored results on any identifier of VERIFIED_240_IDS."""
    warns, meta = run_meta(monkeypatch, tmp_path, {"preset": "cpga", "cp": {"fresh_gene": "loading"}})
    assert sorted(warns) == ["W1", "W3"] and meta["verified"] is False
    warns, meta = run_meta(monkeypatch, tmp_path / "v", {"run": {"variant": "cp"}})
    assert warns == ["W1"] and meta["verified"] is False
    for vid in list(VERIFIED_240_IDS) + [m240.version]:
        assert not verified_240("cp", vid, "loading") and not verified_240("cp+spe", vid, "loading"), vid


@pytest.mark.parametrize("user,code", [
    ({"run": {"variant": "cp+spe"}, "spe": {"debut_mode": "sometimes"}}, "E7"),
    ({"run": {"variant": "cp+ss+spe"}, "spe": {"debut_parent": "appeal"}}, "E7"),
    ({"run": {"variant": "cp"}, "cp": {"dmax": 9.0}}, "E7"),
    ({"run": {"seeds": []}}, "E7"),
    ({"run": {"seeds": [-1]}}, "E7"),
    ({"run": {"core": 300}}, "E7"),
    ({"ga": {"n_elite": 75}}, "E7"),
    ({"run": {"variant": "ss"}, "ga": {"n_elite": 74}}, "E7"),
    ({"run": {"variant": "ref"}, "cp": {"dmax": 2.5}}, "E6"),
    ({"run": {"variant": "ref"}, "spe": {"debuts": [10]}}, "E6"),
    ({"run": {"variant": "ss"}, "fom": {"cost_per_efpd": {"role": "fitness"}}}, "E10"),
    ({"run": {"variant": "cp"}, "fom": {"cost": {"form": "asym"}}}, "E11"),
])
def test_more_errors(m240, user, code):
    """Further cases of the errors built so far (spec Table 14): ranges of the options not run at length,
    the seed list, the core, the elite count, parameters of a concept that is off, the appeal and the asym
    form."""
    errors, _ = check(user, None if "core" in user.get("run", {}) else m240)
    assert code in errors, errors
