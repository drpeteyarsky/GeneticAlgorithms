"""toybwr 2.2.0 interface (technical spec Section 9, test 18; M4.1d): the touchpoints of technical [B7]
that the tool relies on, checked on the repository's own toybwr.

* ``fuel_loadings()`` gives both ``LOADING_KEYS`` for every type of each released data file, with and
  without a selection, equal to the records' values (R5); ``fuel.LOADING_KEYS`` equals toybwr's.
* The evaluate result has ``L_extrapolated`` and ``L_extrap_efpd``; ``loading_basis`` is as [B7] (b).
* No cap: the 560 and 764 reference patterns' ``L_efpd`` lie above toybwr 2.1.0's old cap,
  ``(n_steps + 2) * dE * efpd_per_gwdt``.
* F-0066: a 2.1.0-format data file under 2.2.0 gives no loadings, and ``ref`` and ``cp`` on the old gene
  run the short configuration; ``cp`` with the loading gene stops with E12 (a) without a table and runs
  with a full ``[fuel.<type>]`` loading table (F-0095, M4.2b).
* The default problem's ``cpga`` seed 0 equals the stored run in every compared number (slow).

The module is skipped on a toybwr before 2.2.0 (no ``toybwr.checks.LOADING_KEYS``).
Run from the repository root:  python3 -m pytest -q tests/gatool/test_toybwr220.py
(with GATOOL_SLOW=1 for the cpga case, about 2 minutes).
"""
import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import fuel as FUEL  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
import toybwr.checks as TC  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

if not hasattr(TC, "LOADING_KEYS"):
    pytest.skip("toybwr before 2.2.0: no assembly loadings or extrapolation flags", allow_module_level=True)

CORES = (240, 560, 764)
SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
RESULTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "results")


def old_cap_efpd(m):
    """toybwr 2.1.0's cap on the cycle length of model m, EFPD: two steps past the window (technical 1, fact 3)."""
    return (m.n_steps + 2) * m.dE * m.efpd_per_gwdt


def test_loading_keys_equal_toybwr():
    """[B7] T1: the tool's loading keys are toybwr's."""
    assert FUEL.LOADING_KEYS == tuple(TC.LOADING_KEYS)


@pytest.mark.parametrize("core", CORES)
def test_fuel_loadings_every_type(core):
    """[B7] (c), T2, R5: fuel_loadings() gives both keys for all 42 types, names sorted, equal to the
    records' values, also on a model built with a selection; library ranges and A, B as [B7] (d)."""
    m = ToyBWR(core_data_path(core))
    ft = m.data["fuel_types"]
    want = {t: {k: ft[t][k] for k in FUEL.LOADING_KEYS} for t in ft}
    got = m.fuel_loadings()
    assert list(got) == sorted(ft) and len(got) == 42
    assert got == want
    assert ToyBWR(core_data_path(core), fresh_types=["E45G4"]).fuel_loadings() == want
    u = [v["u235_kg_per_m"] for v in got.values()]
    g = [v["gd2o3_kg_per_m"] for v in got.values()]
    assert (min(u), max(u), min(g), max(g)) == (1.700787, 2.314961, 0.0, 0.607922)
    assert got["A"] == {"u235_kg_per_m": 1.984252, "gd2o3_kg_per_m": 0.245299}
    assert got["B"] == {"u235_kg_per_m": 1.700787, "gd2o3_kg_per_m": 0.11349}


@pytest.mark.parametrize("core", CORES)
def test_loadings_recorded_from_data_file(core):
    """R5, R11: the run's fuel record holds the records' loadings for every type, source "data"."""
    cfg, info = resolve({"run": {"core": core}})
    errors, _, _ = validate(cfg, info)
    assert not errors, errors
    m = ToyBWR(core_data_path(core))
    assert cfg["fuel"]["loadings"] == m.fuel_loadings()
    assert all(v == "data" for s in cfg["fuel"]["source"]["loadings"].values() for v in s.values())


def test_loading_basis():
    """[B7] (b), T3: the basis block, and the uranium mass per assembly from the cycle block."""
    m = ToyBWR()
    assert m.data["loading_basis"] == {"active_height_m": 3.81, "n_fuel_rods": 92}
    assert m.data["cycle"]["assembly_mass_tHM"] == 0.18


@pytest.mark.parametrize("core", CORES)
def test_extrapolation_keys_and_no_cap(core):
    """[B7] (f), (g), T9, T10, T13: the reference pattern's result has L_extrapolated (bool, (P,)), set
    exactly when the last hot k-eff is at or above k_target, and L_extrap_efpd = L_efpd - window there;
    the 560 and 764 reference patterns lie above the old cap (no cap), the 240 one below it."""
    m = ToyBWR(core_data_path(core))
    r = m.evaluate_patterns(m.reference_pattern)
    window = m.n_steps * m.dE * m.efpd_per_gwdt
    assert r["L_extrapolated"].dtype == bool and r["L_extrapolated"].shape == (1,)
    assert np.array_equal(r["L_extrapolated"], r["keff"][:, -1] >= m.k_target)
    assert r["L_extrapolated"][0]
    assert abs(r["L_extrap_efpd"][0] - (r["L_efpd"][0] - window)) < 1e-6
    want = {240: 717.42, 560: 1081.68, 764: 1146.28}[core]
    assert round(float(r["L_efpd"][0]), 2) == want
    assert (r["L_efpd"][0] > old_cap_efpd(m)) == (core != 240)


def test_210_format_file_has_no_loadings(file_210):
    """F-0066, T4: a 2.1.0-format data file loads under 2.2.0 with a ``.local`` identifier; fuel_loadings
    raises on it (toybwr's E-E14), and the tool records no loadings, catching nothing (R5, R15)."""
    path = file_210(240)
    m = ToyBWR(path)
    assert m.version.endswith(".local")
    with pytest.raises(ValueError):
        m.fuel_loadings()
    cfg, info = resolve({"run": {"data": path}})
    errors, _, _ = validate(cfg, info)
    assert not errors, errors
    assert all(v == {k: None for k in FUEL.LOADING_KEYS} for v in cfg["fuel"]["loadings"].values())
    assert all(v == "missing" for s in cfg["fuel"]["source"]["loadings"].values() for v in s.values())


@pytest.mark.parametrize("variant", ["ref", "cp"])
def test_210_format_file_runs(file_210, tmp_path, variant):
    """F-0066: ``ref`` and ``cp`` on the old gene (``cp.fresh_gene = "enrichment_gd"``, F-0095) run the short
    configuration on a 2.1.0-format data file under 2.2.0, every design valid, with no loadings recorded."""
    out = tmp_path / "o"
    cp = {"cp": {"fresh_gene": "enrichment_gd"}} if variant == "cp" else {}
    gatool.run(gatool.config(variant=variant, seeds=[0], ga=SHORT,
                             run={"workers": 1, "out": str(out), "data": file_210(240)}, **cp))
    rec = json.loads((out / "run_seed0.json").read_text())
    assert rec["model_version"].endswith(".local")
    assert rec["reported"]["valid"] and rec["fittest"]["valid"]
    assert all(v["u235_kg_per_m"] is None for v in rec["config"]["fuel"]["loadings"].values())


def test_210_format_file_loading_gene_needs_full_table(file_210, tmp_path):
    """F-0066, F-0095: on a 2.1.0-format data file under 2.2.0, ``cp`` with the loading gene (the default)
    stops with E12 (a) naming every type of the data file; with a full ``[fuel.<type>]`` loading table (here
    the released file's loadings) it runs the short configuration, every design valid, with the table's
    loadings recorded (source "table") and no W7."""
    path = file_210(240)
    cfg, info = resolve({"run": {"data": path, "variant": "cp"}})
    errors, _, _ = validate(cfg, info)
    assert [c for c, _ in errors] == ["E12"] and "(a)" in errors[0][1] and "E49G8" in errors[0][1]
    with open(core_data_path(240)) as f:
        ft = json.load(f)["fuel_types"]
    table = {t: {k: r[k] for k in FUEL.LOADING_KEYS} for t, r in ft.items()}
    out = tmp_path / "o"
    gatool.run(gatool.config(variant="cp", seeds=[0], ga=SHORT, fuel=table,
                             run={"workers": 1, "out": str(out), "data": path}))
    rec = json.loads((out / "run_seed0.json").read_text())
    assert rec["reported"]["valid"] and rec["fittest"]["valid"] and "W7" not in [c for c, _ in rec["warnings"]]
    assert rec["config"]["fuel"]["gene"]["kind"] == "loading" and rec["config"]["fuel"]["loadings"] == table
    assert all(v == "table" for s in rec["config"]["fuel"]["source"]["loadings"].values() for v in s.values())


@pytest.mark.slow
def test_cpga_seed0_equals_stored(tmp_path):
    """The default problem's cpga seed 0 on toybwr 2.2.0 equals the stored run (results/cpga) in every
    compared number: every shared key of the reported design, F_ref, the GA's best F, n_eval, the map,
    the genome, the history's best and mean F, and the hall of fame."""
    gatool.run(gatool.config(preset="cpga", seeds=[0], run={"workers": 1, "out": str(tmp_path)}))
    new = json.loads((tmp_path / "run_seed0.json").read_text())
    with open(os.path.join(RESULTS, "cpga", "run_seed0.json")) as f:
        st = json.load(f)
    r, b = new["reported"], st["best"]
    assert [k for k in b if k in r and k != "F" and b[k] != r[k]] == []
    assert r["F_ref"] == b["F"] and r["F_at_selection"] == st["ga_best_F"] and new["n_eval"] == st["n_eval"]
    assert all(r["map"][k] == st["best_map"][k] for k in ("dest", "design", "age"))
    old = dict(r["genome"], u=r["genome"]["fresh"]["enrichment_wt_pct"], d=r["genome"]["fresh"]["n_gd_rods"])
    assert all(old[k] == v for k, v in st["best_genome"].items())        # R12: u and d read from fresh
    assert all([h[k] for h in st["history"]] == [h[k] for h in new["history"]] for k in ("best_F", "mean_F"))
    assert [h["F"] for h in st["hof"]] == [h["F"] for h in new["hof"]]
