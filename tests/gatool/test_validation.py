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
    exactly when the 240 default problem's identifier is not in VERIFIED_240_IDS (technical Section 8,
    item 4; F-0020): on toybwr 2.1.0 before the M4.4 freeze every preset warns W1."""
    expected = [] if m240.version in VERIFIED_240_IDS else ["W1"]
    for p in ("reference", "cpga", "afga", "ssga", "specpga"):
        assert check({"preset": p}, m240) == ([], expected), (p, m240.version)


def test_selection_identifier_never_verified():
    """An identifier with a selection part (.types.<12 hex>) is never verified, even on a verified data
    hash and a stored-result combination (technical Section 8, item 4)."""
    for vid in VERIFIED_240_IDS:
        assert all(verified_240(n, vid) for n in VERIFIED_240)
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
    """E12: a fuel type in the data file with no descriptors (with cp); none without cp."""
    p = os.path.join(DATA, "bwr_toy_data_3types.json")
    errors, _ = check({"run": {"variant": "cp", "data": p}})
    assert "E12" in errors
    errors, _ = check({"run": {"variant": "ref", "data": p}})
    assert "E12" not in errors
    errors, _ = check({"run": {"variant": "cp", "data": p}, "fuel": {"C": {"enrichment_wt_pct": 3.9, "n_gd_rods": 6}}})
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
