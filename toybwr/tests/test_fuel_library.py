"""The fuel-type library and the per-problem choice of fresh types (release 2.1.0).

Test hooks T-1 to T-17, T-19, T-20, T-22, T-23, T-25 and T-26 of SPEC-COMP-MC01-FUELLIB section 7
(v1.4), model side (B-13.1 to B-13.9, B-3.9, B-9.12; decision #26, rule (a)). T-21 and T-24 are slow
checks of the Test Engineer, not in the suite. T-11's grammar lives in ``test_version.py`` (``IDENTIFIER_RE``) and T-17 in
``test_isolation.py``; the GA-side halves of T-1, T-6 and T-16 are in the repository's ``tests/``.

Literals: the A and B values are those of SPEC-TECH-001 3.5; ``FUEL_TYPES_SHA256`` is the
``fuel_types_sha256`` printed by CALC-020 (``build/calcs/CALC-020-assembly-loadings.ipynb``, version 1;
from 2.2.0 the records also carry the assembly loadings, SPEC-COMP-MC02-LOADINGS 3.6);
``INVENTORY_2_0_0`` holds the canonical hashes (SPEC-TECH-001 5.3 rule) of the ``inventory`` and
``reference_pattern`` sections of the 2.0.0 data files (commit dbd6484), so the default problem is
held to 2.0.0 without git.

Assumptions: one BLAS thread (``conftest.py``); the shipped data files are those of 2.2.0 (the 2.1.0
library plus the assembly loadings; the loadings themselves are tested in ``test_loadings.py``).
"""
import copy
import hashlib
import json
import os

import numpy as np
import pytest

import toybwr
import toybwr.cli

HERE = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
FILES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
#: The 40 library names of SPEC-COMP-MC01-FUELLIB 3.2, in sorted order.
LIB_NAMES = [f"E{ee}G{g}" for ee in range(42, 50) for g in (0, 2, 4, 6, 8)]
#: A and B, SPEC-TECH-001 3.5 (2.0.0 values).
AB_2_0_0 = {"A": dict(label="4.2 wt% U-235, 8 Gd rods", k0=1.04, E_bo=12.0, k_peak=1.21, b=0.009, cold_swing0=0.03,
                      cold_swing_slope=0.0003, cost_Musd=1.3),
            "B": dict(label="3.6 wt% U-235, 5 Gd rods", k0=1.07, E_bo=9.0, k_peak=1.17, b=0.0095, cold_swing0=0.03,
                      cold_swing_slope=0.0003, cost_Musd=1.1)}
#: Record keys of every fuel type in the shipped files, in file order (3.2; from 2.2.0 with the two
#: loadings after ``n_gd_rods``, SPEC-COMP-MC02-LOADINGS 3.1).
KEYS = ["label", "library", "enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods", "u235_kg_per_m", "gd2o3_kg_per_m",
        "k0", "E_bo", "k_peak", "b", "cold_swing0", "cold_swing_slope", "cost_Musd"]
#: CALC-020 version 1, ``fuel_types_sha256`` (T-10; CALC-017's 2.1.0 value was c077752f...).
FUEL_TYPES_SHA256 = "7f6392b7750bb2bd9acb9463cad8e5f5760ddcdb0be84141b62fff41ca3ee5cc"
#: Canonical hashes of the 2.0.0 ``inventory`` and ``reference_pattern`` and the fresh count F (T-5, T-9).
INVENTORY_2_0_0 = {
    240: ("d8503d0175ec8c84af4e4de755ffdce11ddd4394d64ee36da058d2fa6ba2ef2a",
          "2170b7ab5628fead6fda3c2b5a619d1df396c2206b160f7ec744680806e39d58", 30, 78),
    560: ("f3bd4a2825b96686d8f752f087ed089c285ff9a6b8f512fda4d1959ef4542a7f",
          "8fb4ae6db28fbd4c429ef7f142f2600065f34c511f2986526b09fe2e55ac3daf", 70, 182),
    764: ("d1a7c3f9fd20afebd093549330d3b2c3579cc3a607cfcce03578e21c8dded880",
          "85197c328de8d041d9d9319e7b45970fbe729e18e101a8cb5b55845578fa3af9", 95, 247),
}
#: The canonical data hash of the 240 file at 2.0.0 (the 2.0.0 RELEASED_DATA_SHA256 value).
DATA_2_0_0_240 = "4b40e548443b20a02fc84f534c582cc62347b86913117f5581af29a10bedfd74"


def _canon_sha(x):
    """SHA-256 of the canonical JSON of ``x`` (the SPEC-TECH-001 5.3 serialisation)."""
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=True,
                                     allow_nan=False).encode("utf-8")).hexdigest()


def _load(n):
    """The parsed shipped data file of core ``n``."""
    with open(os.path.join(DATA_DIR, FILES[n]), encoding="utf-8") as f:
        return json.load(f)


def _write(tmp_path, data, name="bwr_toy_data.json"):
    """Write ``data`` to ``tmp_path/name`` and return the path."""
    p = os.path.join(str(tmp_path), name)
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=1)
    return p


def _edited(tmp_path, edit, n=240):
    """Path of a copy of core ``n``'s file with ``edit(data)`` applied."""
    d = copy.deepcopy(_load(n))
    edit(d)
    return _write(tmp_path, d, FILES[n])


_MODELS = {}


def _model(n, sel=None):
    """A cached model of core ``n`` with selection ``sel`` (a tuple, "all" or None); tests do not change it."""
    key = (n, sel)
    if key not in _MODELS:
        _MODELS[key] = toybwr.ToyBWR(toybwr.core_data_path(n),
                                     fresh_types=list(sel) if isinstance(sel, tuple) else sel)
    return _MODELS[key]


def _sel_part(names):
    """The selection part of the identifier for sorted ``names`` (3.6 rule)."""
    return ".types." + hashlib.sha256(",".join(names).encode("utf-8")).hexdigest()[:12]


# ================================================================ T-1 to T-4, T-10: the data files

@pytest.mark.parametrize("n", sorted(FILES))
def test_t1_files_define_42_types(n):
    """T-1 (B-13.1): A, B and the 40 library names, exactly; library true for the 40, false for A and B."""
    ft = _load(n)["fuel_types"]
    assert list(ft) == ["A", "B"] + LIB_NAMES
    assert [t for t, r in ft.items() if r["library"] is True] == LIB_NAMES
    assert ft["A"]["library"] is False and ft["B"]["library"] is False


@pytest.mark.parametrize("n", sorted(FILES))
def test_t2_keys_descriptors_and_labels(n):
    """T-2 (B-13.2): every record has the 3.2 keys in order; descriptors match the name; labels follow
    the rule; A and B labels unchanged and their Gd2O3 content 5.0 and 3.75 wt% (from 2.2.0, decision
    #32; null at 2.1.0)."""
    ft = _load(n)["fuel_types"]
    for t, r in ft.items():
        assert list(r) == KEYS, t
    for t in LIB_NAMES:
        e, g = int(t[1:3]) / 10, int(t[4])
        r = ft[t]
        assert (r["enrichment_wt_pct"], r["gd2o3_wt_pct"], r["n_gd_rods"]) == (e, g, 12 if g else 0), t
        want = f"{e:.1f} wt% U-235, " + (f"12 Gd rods at {g} wt% Gd2O3" if g else "no Gd")
        assert r["label"] == want
    assert (ft["A"]["enrichment_wt_pct"], ft["A"]["n_gd_rods"]) == (4.2, 8)
    assert (ft["B"]["enrichment_wt_pct"], ft["B"]["n_gd_rods"]) == (3.6, 5)
    assert (ft["A"]["gd2o3_wt_pct"], ft["B"]["gd2o3_wt_pct"]) == (5.0, 3.75)
    for t in "AB":
        assert ft[t]["label"] == AB_2_0_0[t]["label"]


@pytest.mark.parametrize("n", sorted(FILES))
def test_t3_a_and_b_unchanged(n):
    """T-3 (B-13.2): the A and B physics values equal the 2.0.0 literals of SPEC-TECH-001 3.5."""
    ft = _load(n)["fuel_types"]
    for t, want in AB_2_0_0.items():
        assert {k: ft[t][k] for k in want} == want


@pytest.mark.parametrize("n", sorted(FILES))
def test_t4_single_mode_rule(n):
    """T-4 (B-13.3): Gd-free types have E_bo 0 and k_peak == k0; Gd types have E_bo > 0."""
    ft = _load(n)["fuel_types"]
    for t in LIB_NAMES:
        r = ft[t]
        if r["n_gd_rods"] == 0:
            assert r["E_bo"] == 0 and r["k_peak"] == r["k0"], t
        else:
            assert r["E_bo"] > 0, t


@pytest.mark.parametrize("n", sorted(FILES))
def test_t10_fuel_types_hash(n):
    """T-10 (B-13.1): the canonical hash of each file's fuel_types equals CALC-020's literal."""
    assert _canon_sha(_load(n)["fuel_types"]) == FUEL_TYPES_SHA256


# ================================================================ T-5, T-6: the default problem

@pytest.mark.parametrize("n", sorted(FILES))
def test_t5_default_problem_unchanged(n):
    """T-5 (B-13.4, B-13.9): types and fresh types A and B, the 2.0.0 inventory and reference pattern,
    and no selection part in the identifier."""
    d, m = _load(n), _model(n)
    inv_sha, ref_sha, _, n_cand = INVENTORY_2_0_0[n]
    assert _canon_sha(d["inventory"]) == inv_sha and _canon_sha(d["reference_pattern"]) == ref_sha
    assert m.types == ["A", "B"] and m.fresh_types == ["A", "B"] and m.n_cand == n_cand
    inv = d["inventory"]
    assert np.array_equal(m.cand_type, [["A", "B"].index(a["type"]) for a in inv])
    assert np.array_equal(m.cand_E0, np.array([a["exposure"] for a in inv], float))
    assert np.array_equal(m.cand_batch, [a["batch"] for a in inv])
    assert np.array_equal(m.reference_pattern, d["reference_pattern"])
    assert ".types." not in m.version


def test_t6_identity_of_the_2_1_0_baseline():
    """T-6, SPEC-COMP-MC01-FUELLIB 3.7 item 5: ``_2.1.0`` and ``_2.0.0`` hold byte-identical arrays, and
    ``_2.1.0``'s data hashes equal ``RELEASED_DATA_SHA256`` while the running version is 2.1.0."""
    base = os.path.join(HERE, "data", "bwr_toy_regression_baseline_{}.{}")
    new, old = np.load(base.format("2.1.0", "npz")), np.load(base.format("2.0.0", "npz"))
    assert sorted(new.files) == sorted(old.files)
    for k in new.files:
        a, b = new[k], old[k]
        assert a.shape == b.shape and a.dtype == b.dtype and a.tobytes() == b.tobytes(), k
    if toybwr.MODEL_VERSION != "2.1.0":
        pytest.skip("the hash half of T-6 holds while the running version is 2.1.0")
    with open(base.format("2.1.0", "json"), encoding="utf-8") as f:
        meta = json.load(f)
    assert {k: v["sha256_canonical"] for k, v in meta["data_files"].items()} == toybwr.RELEASED_DATA_SHA256


# ================================================================ T-7 to T-9, T-11, T-12: a selection

def test_t7_all_and_lists():
    """T-7 (B-13.5): "all" gives the 42 types; a list gives exactly its names, sorted; the order of the
    list, and "all" against the full list, give the same types, inventory and identifier."""
    m_all = _model(240, "all")
    assert m_all.fresh_types == ["A", "B"] + LIB_NAMES
    m1, m2 = _model(240, ("E46G4", "E45G4")), _model(240, ("E45G4", "E46G4"))
    assert m1.fresh_types == ["E45G4", "E46G4"]
    full = _model(240, tuple(reversed(["A", "B"] + LIB_NAMES)))
    for x, y in ((m1, m2), (m_all, full)):
        assert x.types == y.types and x.version == y.version
        for k in ("cand_type", "cand_E0", "cand_batch"):
            assert np.array_equal(getattr(x, k), getattr(y, k)), k


@pytest.mark.parametrize("n", sorted(FILES))
def test_t8_types_under_a_selection(n):
    """T-8 (B-13.5): ``types`` is sorted(selection ∪ {A, B}); A at 0, B at 1; the per-type tables
    follow ``types`` and hold the file's values."""
    ft = _load(n)["fuel_types"]
    for sel in (("E45G4",), ("E49G8", "E42G0"), "all"):
        m = _model(n, sel)
        names = ["A", "B"] + LIB_NAMES if sel == "all" else list(sel)
        assert m.types == sorted(set(names) | {"A", "B"})
        assert m.types[0] == "A" and m.types[1] == "B"
        for k, v in m.tp.items():
            assert len(v) == len(m.types)
            assert np.array_equal(v, [ft[t][k] for t in m.types]), k


@pytest.mark.parametrize("n", sorted(FILES))
def test_t9_problem_inventory(n):
    """T-9 (B-13.6): F fresh candidates per selected type at 0 GWd/t, fresh first in sorted type order,
    then the file's non-fresh entries in file order; n_cand formula; no reference pattern."""
    _, _, F, _ = INVENTORY_2_0_0[n]
    burned = [a for a in _load(n)["inventory"] if a["batch"] != "fresh"]
    for sel in (("E45G4",), ("E46G4", "A"), "all"):
        m = _model(n, sel)
        k = len(m.fresh_types)
        assert m.n_cand == len(burned) + F * k
        fresh_types = [m.types[i] for i in m.cand_type[:F * k]]
        assert fresh_types == [t for t in m.fresh_types for _ in range(F)]
        assert np.all(m.cand_E0[:F * k] == 0.0) and np.all(m.cand_batch[:F * k] == "fresh")
        assert np.all(m.cand_fresh[:F * k]) and not np.any(m.cand_fresh[F * k:])
        assert [m.types[i] for i in m.cand_type[F * k:]] == [a["type"] for a in burned]
        assert np.array_equal(m.cand_E0[F * k:], [a["exposure"] for a in burned])
        assert np.array_equal(m.cand_batch[F * k:], [a["batch"] for a in burned])
        assert m.reference_pattern is None
        with pytest.raises(ValueError):
            m.reference_keys()
    assert _model(240, ("E45G4",)).n_cand == 78 and _model(240, ("A", "B")).n_cand == 108
    assert _model(240, "all").n_cand == 48 + 42 * 30


#: F-0486: the reference_keys() message on a problem with a choice of fresh types.
MSG_REFERENCE_UNDER_SELECTION = ("this model was built with fresh_types and has no reference_pattern; "
                                 "the reference loading belongs to the default problem")


@pytest.mark.parametrize("sel", [("E45G4",), "all", ("A", "B")])
def test_reference_keys_under_a_selection(sel):
    """F-0486 (SPEC-COMP-MC01-FUELLIB 3.3): on a model built with fresh_types, a library selection or
    ``["A", "B"]`` given explicitly (``_model`` passes the tuple as a list), ``reference_keys()`` raises
    ``ToyBWRInputError`` (a ``ValueError``) that names the selection as the cause, not the data file."""
    m = _model(240, sel)
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        m.reference_keys()
    assert isinstance(e.value, ValueError) and str(e.value) == MSG_REFERENCE_UNDER_SELECTION


def test_t11_identifier_selection_part(tmp_path):
    """T-11 (B-13.7): a selected model's ``version`` and ``model_version`` carry ``.types.<12 hex>`` by the
    3.6 rule, accepted by ``IDENTIFIER_RE``; ``.local`` and ``.modified`` still follow it."""
    from toybwr.tests.test_version import IDENTIFIER_RE
    m0, m = _model(240), _model(240, ("E46G4", "E45G4"))
    assert m.version == m0.version + _sel_part(["E45G4", "E46G4"])
    assert IDENTIFIER_RE.match(m.version)
    # any value changed makes the file unreleased
    loc = toybwr.ToyBWR(_edited(tmp_path, lambda d: d["limits"].__setitem__("SDM_min", 0.0101)), fresh_types=["E45G4"])
    assert loc.version.endswith(_sel_part(["E45G4"]) + ".local") and IDENTIFIER_RE.match(loc.version)
    m2 = toybwr.ToyBWR(fresh_types=["E45G4"])
    m2.ctl["search_tol_dk"] = m2.ctl["search_tol_dk"] * 2
    r = m2.evaluate_patterns(m2.decode(np.random.default_rng(0).random((1, m2.n_cand))))
    assert r["model_version"] == m2.version + ".modified" and IDENTIFIER_RE.match(r["model_version"])


def _compare(r0, r1):
    """Assert two result dicts are bit-identical, apart from ``model_version``."""
    assert set(r0) == set(r1)
    for k in r0:
        if k == "model_version":
            continue
        a, b = r0[k], r1[k]
        if a is None or b is None:
            assert a is None and b is None, k
            continue
        a, b = np.asarray(a), np.asarray(b)
        assert a.shape == b.shape and a.dtype == b.dtype and a.tobytes() == b.tobytes(), k


def _reference_on(n, sel):
    """The default model's result and ``sel``'s result for core ``n``'s reference loading, given by type
    name and exposure (type indices mapped by name)."""
    m0, m1 = _model(n), _model(n, sel)
    ref = m0.reference_pattern
    t0, E0, fr = m0.cand_type[ref], m0.cand_E0[ref], m0.cand_fresh[ref]
    t1 = np.array([m1.types.index(m0.types[i]) for i in t0])
    return m0, m0.evaluate_loading(t0, E0, fr), m1.evaluate_loading(t1, E0, fr)


_STATE_KEYS = ("keff", "keff_rod", "rod_x", "rpf_states", "E_states")
_CAP_STEPS = 13           # LIBRARY_N_STEPS + 2: the 2.1.0 cap; from 2.2.0 where the LRM fallback starts
#: Result keys new in 2.2.0 (SPEC-COMP-MC02-EXTRAP 3.5); their values follow L_efpd's case.
_EXTRAP_KEYS = ("L_extrapolated", "L_extrap_efpd")


def _capped(m, keff):
    """The capped set of SPEC-COMP-MC02-EXTRAP 3.3, from ``keff`` by the 2.1.0 expressions."""
    last = keff[:, -1]
    slope = np.minimum((last - keff[:, -2]) / m.dE, -1e-4)
    return (last >= m.k_target) & ((last - m.k_target) / -slope >= 2 * m.dE)


@pytest.mark.parametrize("n", sorted(FILES))
def test_t12a_physics_unchanged_on_a_choice_without_library_type(n):
    """T-12a (B-13.5; v1.4): the reference loading by type name and exposure, evaluated on
    ``fresh_types=["A", "B"]`` (N = 7), gives the default model's results bit for bit (apart from
    ``model_version``)."""
    _, r0, r1 = _reference_on(n, ("A", "B"))
    _compare(r0, r1)


@pytest.mark.parametrize("n", sorted(FILES))
def test_t12b_physics_on_all_with_the_longer_window(n):
    """T-12b (B-13.5; v1.4, decision #26): on ``fresh_types="all"`` (N = 11) every output but the five
    state arrays, ``L_efpd`` and ``shortfall`` is bit-identical to the default model; states 0 to 7 of
    the state arrays are bit-identical; ``L_efpd`` and ``shortfall`` are bit-identical when the default
    cycle ended inside states 0 to 6, otherwise ``L_efpd`` is finite and at least state 7's exposure
    (F-0635: the spec's lower bound, the default ``L_efpd``, does not hold). T-12b' (2.2.0,
    SPEC-COMP-MC02-EXTRAP 7): no upper limit; a row flagged ``L_extrapolated`` on ``"all"`` reaches at
    least state 11's exposure (1076.09 EFPD), and at least the old cap (S + 2) dE when capped by 3.3."""
    m0, r0, r1 = _reference_on(n, "all")
    assert set(r0) == set(r1)
    s0 = m0.n_steps + 1
    for k in r0:
        if k == "model_version":
            continue
        a, b = r0[k], r1[k]
        if a is None or b is None:
            assert a is None and b is None, k
            continue
        a, b = np.asarray(a), np.asarray(b)
        if k in _STATE_KEYS or k == "search_converged":
            assert b.shape[1] == toybwr.model.LIBRARY_N_STEPS + 1, k
            b = b[:, :s0]
        elif k in ("L_efpd", "shortfall") + _EXTRAP_KEYS:
            continue
        assert a.shape == b.shape and a.dtype == b.dtype and a.tobytes() == b.tobytes(), k
    above = r0["keff"] >= m0.k_target
    for p in range(len(r0["L_efpd"])):
        last = s0 - 1 - np.argmax(above[p, ::-1]) if above[p].any() else -1
        if last < s0 - 1:
            for k in ("L_efpd", "shortfall") + _EXTRAP_KEYS:
                assert np.asarray(r0[k])[p].tobytes() == np.asarray(r1[k])[p].tobytes(), k
        else:
            # the default cycle reached state 7 above k_target, so the longer window's cycle ends at or
            # past state 7. It can end before the default's two-step extrapolation (F-0635), so the lower
            # bound is state 7's exposure, not the default L_efpd. From 2.2.0 there is no upper bound.
            assert np.isfinite(r1["L_efpd"][p]) and (s0 - 1) * m0.dE * m0.efpd_per_gwdt <= r1["L_efpd"][p]
    m1 = _model(n, "all")
    ext, cap = r1["L_extrapolated"], _capped(m1, r1["keff"])
    epg = m1.dE * m1.efpd_per_gwdt
    assert np.all(r1["L_efpd"][ext] >= m1.n_steps * epg)
    assert np.all(r1["L_efpd"][cap] >= _CAP_STEPS * epg * (1 - 1e-15))


# ================================================================ T-19 to T-25: the depletion window (v1.4)

_N7 = [None, ("A", "B"), ("A",), ("B",)]
_N11 = [("E45G4",), ("A", "E45G4"), ("E45G4", "E46G4"), "all"]


@pytest.mark.parametrize("n", sorted(FILES))
def test_t19_window_rule(n):
    """T-19 (B-13.6; decision #26 rule (a)): ``LIBRARY_N_STEPS`` is 11; ``n_steps`` is 7 without a
    library type in the choice and 11 with one; the file's ``cycle.n_steps`` stays 7."""
    assert toybwr.model.LIBRARY_N_STEPS == 11
    for sel in _N7 + _N11:
        m = _model(n, sel)
        assert m.n_steps == (11 if sel in _N11 else 7), sel
        assert m.data["cycle"]["n_steps"] == 7, sel


def test_t19_window_follows_the_library_marker(tmp_path):
    """T-19: a copied 240 file with ``"library": false`` on E45G4 gives ``n_steps`` 7 for ``["E45G4"]``."""
    def edit(d):
        d["fuel_types"]["E45G4"]["library"] = False
    m = toybwr.ToyBWR(_edited(tmp_path, edit), fresh_types=["E45G4"])
    assert m.n_steps == 7


@pytest.mark.parametrize("n", sorted(FILES))
def test_t20_window_7_problem_unchanged(n):
    """T-20 (B-13.4, B-13.6): on ``["A", "B"]``, 20 random key vectors give a result dict bit-identical
    to the same model with ``n_steps`` forced to the file's value. (The ``_2.1.0`` lock half of T-20 is
    T-6 and ``test_regression.py``, unchanged.)"""
    m = _model(n, ("A", "B"))
    keys = np.random.default_rng(20).random((20, m.n_cand))
    r = m.evaluate_patterns(m.decode(keys))
    m2 = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=["A", "B"])
    m2.n_steps = m2.data["cycle"]["n_steps"]
    _compare(r, m2.evaluate_patterns(m2.decode(keys)))


@pytest.mark.parametrize("n", sorted(FILES))
def test_t22_output_lengths(n):
    """T-22 (B-13.6): on ``["E45G4"]`` the state arrays have 12 states and ``n_lim`` is 8; on
    ``["A", "B"]`` they have 8 states."""
    for sel, states in ((("E45G4",), 12), (("A", "B"), 8)):
        m = _model(n, sel)
        r = m.evaluate_patterns(m.decode(np.random.default_rng(22).random((3, m.n_cand))))
        for k in ("keff", "keff_rod", "rod_x"):
            assert r[k].shape == (3, states), (sel, k)
        for k in ("rpf_states", "E_states"):
            assert r[k].shape == (3, states, m.n_pos), (sel, k)
        assert (np.asarray(r["n_lim"]) == 8).all(), sel


def test_t23_cap_value():
    """T-23' (B-13.6, B-14.7; SPEC-COMP-MC02-EXTRAP 7): on the 240 core, ``"all"``, 100 random key
    vectors: every ``L_efpd`` is finite, at least the old cap 13 * dE * EFPD per GWd/t = 1271.74 EFPD,
    flagged ``L_extrapolated`` with ``L_extrap_efpd`` > 0, and they are not all equal (at least 90
    distinct values); the default problem's old cap is 880.43 EFPD."""
    m = _model(240, "all")
    r = m.evaluate_patterns(m.decode(np.random.default_rng(23).random((100, m.n_cand))))
    cap = _CAP_STEPS * m.dE * m.efpd_per_gwdt
    assert np.all(np.isfinite(r["L_efpd"])) and np.all(r["L_efpd"] >= cap * (1 - 1e-15))
    assert r["L_extrapolated"].all() and np.all(r["L_extrap_efpd"] > 0)
    assert len(np.unique(r["L_efpd"])) >= 90
    assert round(cap, 2) == 1271.74
    m0 = _model(240)
    assert round((m0.n_steps + 2) * m0.dE * m0.efpd_per_gwdt, 2) == 880.43


@pytest.mark.parametrize("n", sorted(FILES))
def test_t25_e_l15_at_window_11(n):
    """T-25 (B-13.6, E-L15): ``"all"`` builds at N = 11 with the lowest end-of-range hot k-inf above 0.1."""
    m = _model(n, "all")
    assert m.n_steps == 11
    assert m.kinf_hot(m.cand_type, m.cand_E0 + 3 * m.n_steps * m.dE).min() > 0.1


def test_t25_e_l15_stops_window_13(monkeypatch):
    """T-25: with ``LIBRARY_N_STEPS`` set to 13, building ``"all"`` on the 240 core fails E-L15 (why N stops
    at 11)."""
    monkeypatch.setattr(toybwr.model, "LIBRARY_N_STEPS", 13)
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(fresh_types="all")
    assert str(e.value).endswith("k-inf curves go non-positive within the exposure range of a cycle")


# ================================================================ T-13 to T-15: errors

_CTX = "ToyBWR(fresh_types) [bwr_toy_data.json]: "
_DEFINED = ", ".join(["A", "B"] + LIB_NAMES)
E_L18_CASES = [
    ("wrong kind", 3, "fresh_types must be None, 'all' or a list of fuel-type names; got 3"),
    ("str not all", "E45G4",
     "fresh_types must be None, 'all' or a list of fuel-type names; got 'E45G4' (put one name in a list: ['E45G4'])"),
    ("element not str", ["E45G4", "E46G4", 7], "fresh_types[2] must be a fuel-type name (str); got 7"),
    ("empty list", [], "fresh_types must name at least one fuel type; got []"),
    ("name twice", ["E45G4", "E45G4"], "fresh_types names 'E45G4' twice"),
    ("unknown name", ["E45G4", "E45G9"],
     f"fresh_types[1] 'E45G9' is not a fuel type of this data file (defined: {_DEFINED})"),
    # T-26 (v1.4, F-0564)
    ("str ALL", "ALL", "fresh_types must be None, 'all' or a list of fuel-type names; got 'ALL' (did you mean 'all'?)"),
    ("str All", "All", "fresh_types must be None, 'all' or a list of fuel-type names; got 'All' (did you mean 'all'?)"),
    ("list ALL", ["ALL"], "fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?"),
    ("list all", ["all"],
     "fresh_types[0] 'all' is not a fuel type of this data file; give 'all' on its own, not in a list"),
    ("ALL in a longer list", ["E45G4", "ALL"],
     f"fresh_types[1] 'ALL' is not a fuel type of this data file (defined: {_DEFINED})"),
]


@pytest.mark.parametrize("case, sel, msg", E_L18_CASES, ids=[c[0] for c in E_L18_CASES])
def test_t13_e_l18(case, sel, msg):
    """T-13 (B-13.8, B-9.12): each row of the 3.3 table raises ``ToyBWRInputError`` (a ``ValueError``)
    with its message."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(fresh_types=sel)
    assert isinstance(e.value, ValueError) and str(e.value) == _CTX + msg


def test_t26_defined_type_named_all(tmp_path):
    """T-26 (F-0564): the hint is given only for an undefined name, so a file that defines ``All`` can
    choose it."""
    def edit(d):
        d["fuel_types"]["All"] = copy.deepcopy(d["fuel_types"]["A"])
    m = toybwr.ToyBWR(_edited(tmp_path, edit), fresh_types=["All"])
    assert m.fresh_types == ["All"]


def test_t13_e_l18_no_fresh_entry(tmp_path):
    """T-13: a file whose inventory has no fresh entry cannot take a selection (3.3 last row)."""
    def edit(d):
        for a in d["inventory"]:
            if a["batch"] == "fresh":
                a["batch"] = "new"
    p = _edited(tmp_path, edit)
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(p, fresh_types=["A"])
    assert str(e.value) == _CTX + ("fresh_types needs at least one fresh entry in the inventory to set the number "
                                   "of fresh candidates per type; this data file has none")


def test_t14_e_e12(tmp_path):
    """T-14 (B-13.8): on a selection without A, a position marked fresh with type A is refused; the call
    without ``fresh`` passes; on a default problem the rule does not run."""
    m = _model(240, ("E45G4",))
    t = np.full(m.n_pos, m.types.index("E45G4"))
    t[5] = m.types.index("A")
    E0 = np.zeros(m.n_pos)
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        m.evaluate_loading(t, E0, np.ones(m.n_pos, bool))
    assert str(e.value) == ("ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: loading 0, position 5 is marked "
                            "fresh with type A, which is not a fresh type of this problem (fresh types: E45G4)")
    assert m.evaluate_loading(t, E0)["L_efpd"].shape == (1,)
    # default problem of a file whose fresh entries are all A: B marked fresh is not checked
    p = _edited(tmp_path, lambda d: [a.__setitem__("type", "A") for a in d["inventory"] if a["batch"] == "fresh"])
    m0 = toybwr.ToyBWR(p)
    assert m0.fresh_types == ["A"]
    tb = np.full(m0.n_pos, m0.types.index("B"))
    assert m0.evaluate_loading(tb, E0, np.ones(m0.n_pos, bool))["n_fresh"][0] == m0.n_pos


def _k0(t):
    """``k0`` of type ``t`` in the 240 file."""
    return _load(240)["fuel_types"][t]["k0"]


E_L16_CASES = [
    ("E-L16 (a)", lambda d: d["fuel_types"]["E45G4"].pop("n_gd_rods"), "missing key 'fuel_types.E45G4.n_gd_rods'"),
    ("E-L16 (b)", lambda d: d["fuel_types"]["E45G4"].__setitem__("library", 1),
     "fuel_types.E45G4.library must be true or false; got 1"),
    ("E-L16 (c)", lambda d: d["fuel_types"]["E45G4"].__setitem__("enrichment_wt_pct", 45),
     "fuel_types.E45G4.enrichment_wt_pct must be a number in (0, 20]; got 45"),
    ("E-L16 (d)", lambda d: d["fuel_types"]["E45G4"].__setitem__("n_gd_rods", 12.5),
     "fuel_types.E45G4.n_gd_rods must be an integer >= 0; got 12.5"),
    ("E-L16 (e)", lambda d: d["fuel_types"]["E45G0"].__setitem__("gd2o3_wt_pct", None),
     "fuel_types.E45G0.gd2o3_wt_pct must be a number in [0, 20] (null only for a type with Gd rods); got null"),
    ("E-L16 (f1)", lambda d: d["fuel_types"]["E45G4"].__setitem__("n_gd_rods", 0),
     "fuel_types.E45G4 has n_gd_rods 0 but gd2o3_wt_pct 4; a type without Gd rods has gd2o3_wt_pct 0"),
    ("E-L16 (g1)", lambda d: d["fuel_types"]["E45G0"].__setitem__("E_bo", 6.0),
     "fuel_types.E45G0 has no Gd rods but E_bo 6.0; a type without Gd has E_bo 0"),
    # v1.2 (F-0433): the reverse directions of (f) and (g); (F-0440): (g3), a type with Gd has a rise
    ("E-L16 (f2)", lambda d: d["fuel_types"]["E45G4"].__setitem__("gd2o3_wt_pct", 0),
     "fuel_types.E45G4 has n_gd_rods 12 but gd2o3_wt_pct 0; a type with Gd rods has gd2o3_wt_pct > 0 "
     "(or null when not stated)"),
    ("E-L16 (g2)", lambda d: d["fuel_types"]["E45G4"].__setitem__("E_bo", 0),
     "fuel_types.E45G4 has 12 Gd rods but E_bo 0; a type with Gd has E_bo > 0 (a two-mode curve)"),
    ("E-L16 (g3)", lambda d: d["fuel_types"]["E45G4"].update(k0=1.03, k_peak=1.02),
     "fuel_types.E45G4 has 12 Gd rods but k_peak 1.02 is not above k0 1.03; a type with Gd has a "
     "burnable-absorber rise (k_peak > k0)"),
    ("E-L16 (g3) A with k_peak = k0", lambda d: d["fuel_types"]["A"].__setitem__("k_peak", 1.04),
     "fuel_types.A has 8 Gd rods but k_peak 1.04 is not above k0 1.04; a type with Gd has a "
     "burnable-absorber rise (k_peak > k0)"),
    ("E-L16 (g3) B with k_peak = k0", lambda d: d["fuel_types"]["B"].__setitem__("k_peak", 1.07),
     "fuel_types.B has 5 Gd rods but k_peak 1.07 is not above k0 1.07; a type with Gd has a "
     "burnable-absorber rise (k_peak > k0)"),
    ("E-L16 (h)", lambda d: d["fuel_types"]["E45G4"].__setitem__("cost_Musd", 0),
     "fuel_types.E45G4.cost_Musd must be > 0; got 0"),
    ("E-L17", lambda d: d["fuel_types"]["E45G0"].__setitem__("k_peak", 1.3),
     f"fuel_types.E45G0 has E_bo 0, so k_peak must equal k0 (a single-mode curve); got k0 {_k0('E45G0')!r}, "
     f"k_peak 1.3"),
    ("E-L12 library type", lambda d: d["inventory"][17].__setitem__("type", "E45G4"),
     "inventory[17].type 'E45G4' is a library type; the data file's inventory uses non-library types only"),
]


@pytest.mark.parametrize("case, edit, msg", E_L16_CASES, ids=[c[0] for c in E_L16_CASES])
def test_t15_load_time_rules(tmp_path, case, edit, msg):
    """T-15 (B-13.8, B-9.12): a copied file with one broken value gives the 3.8 message."""
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        toybwr.ToyBWR(_edited(tmp_path, edit))
    assert str(e.value) == "bwr_toy_data.json: " + msg


def test_t15_2_0_0_file_still_loads(tmp_path):
    """T-15 (B-9.11, B-13.9): the 2.0.0 content (no library, no descriptor keys) still loads; it is the
    2.0.0 data hash, not released at 2.1.0, so its identifier ends ``.local``. From 2.2.0 the edit also
    drops ``loading_basis`` and the two loadings (SPEC-COMP-MC02-LOADINGS 3.6, LD-7)."""
    def to_2_0_0(d):
        del d["loading_basis"]
        d["fuel_types"] = {t: {k: v for k, v in d["fuel_types"][t].items()
                               if k not in ("library", "enrichment_wt_pct", "gd2o3_wt_pct", "n_gd_rods",
                                            "u235_kg_per_m", "gd2o3_kg_per_m")}
                           for t in ("A", "B")}
    m = toybwr.ToyBWR(_edited(tmp_path, to_2_0_0))
    assert m.data_sha256 == DATA_2_0_0_240
    assert m.types == ["A", "B"] and m.version.endswith(".local") and ".types." not in m.version


# ================================================================ T-16: the command line

def _run(capsys, argv):
    """Run ``toybwr.cli.main(argv)``; return (exit code, stdout, stderr)."""
    code = toybwr.cli.main(argv)
    out = capsys.readouterr()
    return code, out.out, out.err


def test_t16_cli_selection_table(capsys):
    """T-16 (B-3.9): ``--fresh-types E45G4 --random 2`` prints the table (9 columns) and a ``model:`` line
    with the selection part; exit 0."""
    code, out, err = _run(capsys, ["--fresh-types", "E45G4", "--random", "2"])
    assert code == 0
    lines = out.splitlines()
    assert len(lines) == 3 and all(len(ln.split()) == 9 for ln in lines)
    assert err.strip() == "model: " + _model(240, ("E45G4",)).version


def test_t16_cli_version(capsys):
    """T-16: ``--fresh-types all --version`` prints the selected identifier; exit 0."""
    code, out, _ = _run(capsys, ["--fresh-types", "all", "--version"])
    assert code == 0 and out.strip() == _model(240, "all").version


@pytest.mark.parametrize("argv, msg", [
    (["--reference", "--fresh-types", "all"],
     "--reference evaluates the data file's own inventory; it cannot be combined with --fresh-types"),
    (["--fresh-types", "E45G4,,E46G4", "--random", "1"],
     "--fresh-types has an empty name; give 'all' or names separated by commas"),
    (["--fresh-types", "", "--random", "1"],
     "--fresh-types has an empty name; give 'all' or names separated by commas"),
    (["--fresh-types", "E45G9", "--random", "1"],
     _CTX + f"fresh_types[0] 'E45G9' is not a fuel type of this data file (defined: {_DEFINED})"),
    (["--fresh-types", "ALL", "--random", "1"],
     _CTX + "fresh_types[0] 'ALL' is not a fuel type of this data file; did you mean 'all'?"),
], ids=["with --reference", "empty item", "empty spec", "unknown name", "T-26 ALL"])
def test_t16_cli_errors(capsys, argv, msg):
    """T-16: the 3.5 errors and an unknown name print one ``error: ToyBWRInputError:`` line; exit 2."""
    code, out, err = _run(capsys, argv)
    assert code == 2 and out == "" and err == f"error: ToyBWRInputError: {msg}\n"


def test_t16_cli_without_option_matches_baseline(capsys):
    """T-16: without the option, standard output equals the CLI text of the running version's baseline
    (SPEC-TECH-001 7.6, as ``test_cli.py`` reads it; ``_2.1.0`` at 2.1.0, ``_2.2.0`` from 2.2.0,
    SPEC-COMP-MC02-EXTRAP 7). A version with no baseline of its own fails here with the rule-5 message."""
    from toybwr.tests.test_cli import _baseline
    tag, want = _baseline()
    for name, text in want.items():
        code, out, _ = _run(capsys, ["--random", "5", "--seed", "0", "--data", os.path.join(DATA_DIR, name)])
        assert code == 0 and out == text, f"{name} differs from the _{tag} baseline text"
