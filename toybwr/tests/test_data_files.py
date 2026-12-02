"""Shipped data files of the model (SPEC-TECH-001 10.1 ``test_data_files.py``; B-1.1, B-4.1, B-4.3;
test plan M4 TP-06, TP-24, TP-25).

M4.10 part: every shipped file in ``toybwr/data/`` has a ``label`` for every fuel type (3.5, 3.10), and
every shipped file loads (with the load rules of v0). The 1.0.0 parts (``core_data_path`` at M4.3, the
load rules of section 4.2 through ``toybwr.checks.check_data`` and the hot worth of TP-41 at 2.0.0-dev.1) are checked when the model has
them and skipped, naming the milestone, until then.

Load-rule part (T-M4.3-6, SPEC-COMP-M4.3-CHECKS 7): ``test_shipped_file_meets_every_load_rule`` checks
the values of each shipped file against the rules E-L03 to E-L15 of 4.2 by itself, without the model's
code, so it runs today. ``test_check_data_accepts_shipped_file`` runs the model's own ``check_data`` on
each file once ``toybwr.checks`` exists (M4.3).

Assumption: the shipped files are the three of 9.2 (240, 560 and 764 assemblies).
"""
import json
import math
import os

import numpy as np
import pytest

import toybwr

DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}


def _load(name):
    """The parsed JSON of one shipped file."""
    with open(os.path.join(DATA_DIR, name), encoding="utf-8") as f:
        return json.load(f)


def test_data_folder_holds_the_shipped_files():
    """9.2: ``toybwr/data/`` holds the three shipped files, and ``toybwr.DATA_PATH`` names the 240 file."""
    assert set(FILES.values()) <= set(os.listdir(DATA_DIR))
    assert os.path.basename(toybwr.DATA_PATH) == FILES[240] and os.path.isfile(toybwr.DATA_PATH)


@pytest.mark.parametrize("name", sorted(FILES.values()))
def test_every_fuel_type_has_a_label(name):
    """SPEC-TECH-001 3.5, 3.10 (labels part of 10.1): every fuel type of the file has a non-empty
    string ``label``."""
    ft = _load(name)["fuel_types"]
    assert ft, "no fuel types"
    for t, rec in sorted(ft.items()):
        assert isinstance(rec.get("label"), str) and rec["label"].strip(), f"{name}: fuel type {t} has no label"


def test_labels_agree_between_files():
    """3.5, 3.10: a fuel type has the same label in every shipped file (one inventory of types)."""
    labels = {n: {t: r["label"] for t, r in _load(n)["fuel_types"].items()} for n in FILES.values()}
    first = labels[FILES[240]]
    for n, lab in labels.items():
        for t in set(first) & set(lab):
            assert lab[t] == first[t], f"{n}: label of {t} differs"


@pytest.mark.parametrize("size, name", sorted(FILES.items()))
def test_every_shipped_file_loads(size, name):
    """B-4.1, B-4.3, TP-06, TP-24: ``ToyBWR(path)`` loads each shipped file and gives the core size
    the file is named for (4 x n_pos assemblies)."""
    m = toybwr.ToyBWR(os.path.join(DATA_DIR, name))
    assert 4 * m.n_pos == size


@pytest.mark.parametrize("size", sorted(FILES))
def test_core_data_path(size):
    """B-4.2, TP-25 (from M4.3): ``core_data_path(size)`` gives the shipped file in ``toybwr/data/``."""
    if not hasattr(toybwr, "core_data_path"):
        pytest.skip("core_data_path arrives at M4.3 (SPEC-TECH-001 9.3 item 3)")
    assert os.path.samefile(toybwr.core_data_path(size), os.path.join(DATA_DIR, FILES[size]))


# ------------------------------------------------------------ load rules of 4.2 (T-M4.3-6)

def _num(v, integer=False):
    """E-L05: ``v`` is an int or float, not a bool, finite, and whole when ``integer``."""
    ok = isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)
    return ok and (not integer or isinstance(v, int))


def _rule_faults(d):
    """Check one parsed data file against E-L03 to E-L15 of SPEC-TECH-001 4.2, written from the spec
    alone. Returns the list of faults found (empty when the file meets every rule)."""
    bad = []

    def need(ok, what):
        if not ok:
            bad.append(what)

    for sec in ("geometry", "diffusion", "fuel_types", "cycle", "limits", "control"):         # E-L03
        need(isinstance(d.get(sec), dict), f"section {sec}")
    need(isinstance(d.get("inventory"), list) and d["inventory"], "inventory")
    if bad:
        return bad
    g = d["geometry"]                                                                          # E-L06
    rows = g.get("quarter_row_lengths")
    need(isinstance(rows, list) and rows and all(_num(r, True) and r >= 1 for r in rows)
         and all(a >= b for a, b in zip(rows, rows[1:])), "geometry.quarter_row_lengths")
    if not bad:
        n = len(rows)
        mask = np.array([[j < rows[i] for j in range(max(n, rows[0]))] for i in range(max(n, rows[0]))])
        need(np.array_equal(mask, mask.T), "outline symmetric about the diagonal")
    need(_num(g.get("node_width_cm")) and g["node_width_cm"] > 0, "geometry.node_width_cm")
    need(_num(g.get("control_cell"), True) and g["control_cell"] >= 1, "geometry.control_cell")
    for state in ("hot", "cold"):                                                              # E-L07
        p = d["diffusion"].get(state, {})
        need(_num(p.get("D_cm")) and p["D_cm"] > 0, f"diffusion.{state}.D_cm")
        need(_num(p.get("sigma_a_per_cm")) and p["sigma_a_per_cm"] > 0, f"diffusion.{state}.sigma_a_per_cm")
        need(_num(p.get("albedo")) and 0 <= p["albedo"] <= 1, f"diffusion.{state}.albedo")
    ft = d["fuel_types"]                                                                       # E-L08
    need(len(ft) > 0, "fuel_types non-empty")
    for t, r in ft.items():
        for k, lo, strict in (("k0", 0, True), ("k_peak", 0, True), ("E_bo", 0, False), ("b", 0, False),
                              ("cost_Musd", 0, False), ("cold_swing0", None, False),
                              ("cold_swing_slope", None, False)):
            v = r.get(k)
            need(_num(v) and (lo is None or (v > lo if strict else v >= lo)), f"fuel_types.{t}.{k}")
        need("label" not in r or isinstance(r["label"], str), f"fuel_types.{t}.label")
    c = d["cycle"]                                                                             # E-L09
    for k in ("assembly_power_MWt", "assembly_mass_tHM", "dE_step_GWd_t", "k_target", "target_EFPD",
              "linear_slope_dk_per_GWd_t"):
        need(_num(c.get(k)) and c[k] > 0, f"cycle.{k}")
    need(_num(c.get("n_steps"), True) and c["n_steps"] >= 1, "cycle.n_steps")
    lim = d["limits"]                                                                          # E-L10
    need(all(_num(v) for v in lim.values()), "limits finite")
    for k, strict in (("bundle_power_limit_MWt", True), ("SDM_min", True), ("rod_worth_dk_inf", False)):
        v = lim.get(k)
        need(_num(v) and (v > 0 if strict else v >= 0), f"limits.{k}")
    ctl = d["control"]                                                                         # E-L11
    need(ctl.get("mode") in ("sequence", "ceiling"), "control.mode")
    need(ctl.get("rank_by", "haling") in ("haling", "kinf", "power"), "control.rank_by")
    for k in ("k_crit", "rod_worth_hot_dk_inf", "search_tol_dk", "x_guess"):
        need(_num(ctl.get(k)) and ctl[k] >= 0, f"control.{k}")
    need(_num(ctl.get("max_iter"), True) and ctl["max_iter"] >= 1, "control.max_iter")
    need(isinstance(ctl.get("enabled"), bool) and isinstance(ctl.get("pc"), bool), "control.enabled/pc")
    if ctl.get("mode") == "ceiling":
        need(_num(ctl.get("ceiling_width")) and ctl["ceiling_width"] > 0, "control.ceiling_width")
    inv = d["inventory"]                                                                       # E-L12
    for i, e in enumerate(inv):
        need(isinstance(e, dict) and e.get("type") in ft, f"inventory[{i}].type")
        need(isinstance(e.get("batch"), str) and e["batch"] != "", f"inventory[{i}].batch")
        need(_num(e.get("exposure")) and 0 <= e["exposure"] <= 70, f"inventory[{i}].exposure")
        need(e.get("id") == i and not isinstance(e.get("id"), bool), f"inventory[{i}].id")
    n_pos = sum(rows) if rows else 0                                                           # E-L13
    need(len(inv) >= n_pos, "n_cand >= n_pos")
    ref = d.get("reference_pattern")                                                           # E-L14
    if ref is not None:
        need(len(ref) == n_pos and len(set(ref)) == n_pos and all(0 <= r < len(inv) for r in ref),
             "reference_pattern")
    span = c["dE_step_GWd_t"] * c["n_steps"]                                                   # E-L15
    for e in inv:
        r = ft[e["type"]]
        for E in np.linspace(e["exposure"], e["exposure"] + span, 50):
            k = r["k_peak"] - r["b"] * (E - r["E_bo"]) if E >= r["E_bo"] else \
                r["k0"] + (r["k_peak"] - r["k0"]) * E / r["E_bo"]
            if k <= 0:
                bad.append(f"k-inf of candidate {e['id']} non-positive at {E:.1f} GWd/t")
                break
    return bad


@pytest.mark.parametrize("name", sorted(FILES.values()))
def test_shipped_file_meets_every_load_rule(name):
    """4.2, 9.2 (RRG row of 4.7: "shipped files pass every rule; the Test Engineer confirms with a
    test"), TP-37: each shipped file meets E-L03 to E-L15, checked here from the spec without the model.

    Assumption: the k-inf curve for E-L15 is the piecewise-linear one of SPEC-TECH-001 3.5 (rise from
    ``k0`` to ``k_peak`` at ``E_bo``, then fall with slope ``b``); the check samples 50 exposures over
    one cycle from each candidate's BOC exposure.
    """
    assert _rule_faults(_load(name)) == []


def test_independent_rule_check_finds_a_fault():
    """Self-check of ``_rule_faults``: an albedo of 1.2 and a missing section are both found."""
    d = _load(FILES[240])
    d["diffusion"]["hot"]["albedo"] = 1.2
    assert _rule_faults(d) == ["diffusion.hot.albedo"]
    del d["limits"]
    assert _rule_faults(d) == ["section limits"]


@pytest.mark.parametrize("name", sorted(FILES.values()))
def test_check_data_accepts_shipped_file(name):
    """SPEC-COMP-M4.3-CHECKS 3 item 4, 7: the model's own ``toybwr.checks.check_data`` accepts each shipped
    file without raising, and does not change the dict it checks."""
    try:
        from toybwr import checks
    except ImportError:
        pytest.skip("toybwr.checks.check_data arrives at M4.3 (SPEC-TECH-001 4.2, 9.3 item 3)")
    d = _load(name)
    before = json.dumps(d, sort_keys=True)
    checks.check_data(d, name)
    assert json.dumps(d, sort_keys=True) == before
