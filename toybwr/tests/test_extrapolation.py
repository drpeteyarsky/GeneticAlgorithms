"""The uncapped cycle-length extrapolation (release 2.2.0; SPEC-COMP-MC02-EXTRAP).

Test hooks X-3 to X-9 of SPEC-COMP-MC02-EXTRAP section 10, model side (B-14.7, B-1.5): the two-segment
rule of ``ToyBWR._cycle_length`` on synthetic k-eff rows, its floor at the old cap, its continuity, and
the result keys ``L_extrapolated`` and ``L_extrap_efpd``; the unchanged ``shortfall``. X-10 is T-12b and
T-23 in ``test_fuel_library.py``. X-2 was checked once (proof 2 of T-MC02-3, CALC-021). X-1, X-11 and
X-12 are the permanent test of SPEC-COMP-MC02-EXTRAP 6.4 at the end of this file: ``_2.2.0`` against
``_2.1.0``, case by case, and the CLI texts line by line.

The loading sets: on each core, ``fresh_types=["A", "B"]`` with 60 random key vectors
(``default_rng(3300 + core)``), where most loadings reach the old cap. The 300-loading sets of the spec
are evaluated in CALC-021 (``build/calcs/CALC-021-cycle-extrapolation.ipynb``); the suite uses fewer
to keep its run time.

Assumptions: one BLAS thread (``conftest.py``); the shipped data files (k_target 1.0, dE 2.5 GWd/t, 7
steps, LRM slope 0.008 per GWd/t).
"""
import numpy as np
import pytest

import toybwr

CORES = (240, 560, 764)
_MODELS, _SETS = {}, {}


def _model(n, sel=None):
    """A cached model of core ``n`` (``sel``: None or a tuple of fresh types); tests do not change it."""
    if (n, sel) not in _MODELS:
        _MODELS[(n, sel)] = toybwr.ToyBWR(toybwr.core_data_path(n), fresh_types=None if sel is None else list(sel))
    return _MODELS[(n, sel)]


def _set(n):
    """The ``["A", "B"]`` loading set of core ``n``: (model, result of 60 random key vectors)."""
    if n not in _SETS:
        m = _model(n, ("A", "B"))
        keys = np.random.default_rng(3300 + n).random((60, m.n_cand))
        _SETS[n] = (m, m.evaluate_patterns(m.decode(keys)))
    return _SETS[n]


def _capped(m, keff):
    """The capped set of SPEC-COMP-MC02-EXTRAP 3.3: the rows where 2.1.0 returned the old cap."""
    last = keff[:, -1]
    slope = np.minimum((last - keff[:, -2]) / m.dE, -1e-4)
    return (last >= m.k_target) & ((last - m.k_target) / -slope >= 2 * m.dE)


def _old_L(m, keff, L):
    """The 2.1.0 cycle length (GWd/t): the "end" rows by the 2.1.0 lines, every other row as ``L``."""
    old = L.copy()
    end = keff[:, -1] >= m.k_target
    slope = np.minimum((keff[end, -1] - keff[end, -2]) / m.dE, -1e-4)
    old[end] = (keff.shape[1] - 1) * m.dE + np.minimum((keff[end, -1] - m.k_target) / -slope, 2 * m.dE)
    return old


def _rows(m, pairs, n_states=8, fill=1.1):
    """Synthetic hot ARO k-eff rows (P, n_states): ``fill`` everywhere, then (k_prev, k_last) per row."""
    k = np.full((len(pairs), n_states), fill)
    k[:, -2], k[:, -1] = np.array(pairs, float).T
    return k


# ================================================================ X-3, X-5: the rule on synthetic rows

def test_x3_two_segment_rule():
    """X-3 (B-14.7): a last-step decline a >= the LRM slope gives Ex[-1] + d (exactly, on binary-exact
    values); a < LRM slope gives Ex[-1] + 2 dE + (k_cap - k_target) / LRM slope; an excess of zero at
    the cap gives the old cap exactly on both branches; a rising last step gives a finite value."""
    m = _model(240)
    assert (m.dE, m.k_target, m.lin_slope, m.n_steps) == (2.5, 1.0, 0.008, 7)
    ex, cap = 7 * 2.5, 9 * 2.5
    a_steep, a_flat = 0.0625, 2.0 ** -10                     # 0.0625 > 0.008 > 0.0009765625
    k = _rows(m, [(1.5 + 2.5 * a_steep, 1.5),                # a >= lin: d = 0.5 / 0.0625 = 8 steps of GWd/t
                  (1.02 + 0.0025, 1.02),                     # a = 0.001 < lin
                  (1.0 + 5 * a_steep + 2.5 * a_steep, 1.0 + 5 * a_steep),   # k_cap = k_target, a >= lin
                  (1.0 + 5 * a_flat + 2.5 * a_flat, 1.0 + 5 * a_flat),      # k_cap = k_target, a < lin
                  (1.04, 1.05)])                             # rising last step: slope floored at -1e-4
    L = m._cycle_length(k)
    assert L[0] == ex + 0.5 / a_steep
    k_cap = 1.02 - 2 * m.dE * 0.001
    assert np.isclose(L[1], ex + 2 * m.dE + (k_cap - 1.0) / m.lin_slope, rtol=1e-12, atol=0)
    assert L[2] == cap and L[3] == cap
    assert np.isfinite(L[4]) and np.isclose(L[4], cap + (1.05 - 2 * m.dE * 1e-4 - 1.0) / m.lin_slope, rtol=1e-12)


def test_x3_below_the_cap_is_the_2_1_0_line():
    """X-3 / X-1 (B-14.7): an "end" row whose 2.1.0 distance is below 2 dE gets the 2.1.0 value bit for
    bit; "mid" rows are untouched."""
    m = _model(240)
    k = _rows(m, [(1.03, 1.01), (1.002, 1.001), (1.01, 1.0)])
    k = np.vstack([k, np.linspace(1.1, 0.95, 8)[None, :]])   # a "mid" row
    L = m._cycle_length(k)
    assert L.tobytes() == _old_L(m, k, L).tobytes()
    assert not _capped(m, k).any()


def test_x5_continuity():
    """X-5 (B-14.7): continuous in the slope at a = LRM slope and at the cap; L grows with k_last at a
    fixed slope."""
    m = _model(240)
    lin, dE = m.lin_slope, m.dE
    for k_last in (1.03, 1.08):
        k = _rows(m, [(k_last + lin * dE * (1 + e), k_last) for e in (-1e-9, 0.0, 1e-9)])
        L = m._cycle_length(k)
        assert np.ptp(L) < 1e-6, k_last                       # GWd/t
    a = 0.001
    k = _rows(m, [(1.0 + 2 * dE * a * (1 + e) + dE * a, 1.0 + 2 * dE * a * (1 + e)) for e in (-1e-9, 0.0, 1e-9)])
    assert np.ptp(m._cycle_length(k)) < 1e-6                  # across the cap
    for a in (0.001, 0.008, 0.02):
        k_last = np.linspace(1.0, 1.2, 41)
        L = m._cycle_length(_rows(m, [(x + a * dE, x) for x in k_last]))
        assert np.all(np.diff(L) > 0), a


# ================================================================ X-4, X-6 to X-9: the result keys

@pytest.mark.parametrize("n", CORES)
def test_x4_never_below_the_old_cap(n):
    """X-4 (B-14.7): on the ``["A", "B"]`` set, every capped row is finite and at least the old cap; no
    row is tied at it unless its excess at the cap is zero."""
    m, r = _set(n)
    cap = _capped(m, r["keff"])
    old_cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
    assert cap.sum() >= 10
    L = r["L_efpd"][cap]
    assert np.all(np.isfinite(L)) and np.all(L >= old_cap * (1 - 1e-15))
    assert len(np.unique(L)) == len(L)


@pytest.mark.parametrize("n", CORES)
def test_x6_x7_flag_and_distance(n):
    """X-6, X-7 (B-1.5, B-14.7): ``L_extrapolated`` is True exactly where k-eff at the last state is at or
    above ``k_target``; ``L_extrap_efpd`` is ``L_efpd`` minus the last state's exposure in EFPD there
    (to 1e-9 EFPD) and 0.0 elsewhere; never negative."""
    for sel in (None, ("A", "B")):
        m = _model(n, sel)
        r = m.evaluate_patterns(m.decode(np.random.default_rng(3600 + n).random((12, m.n_cand))))
        ext = r["keff"][:, -1] >= m.k_target
        assert np.array_equal(r["L_extrapolated"], ext)
        d = r["L_efpd"] - m.n_steps * m.dE * m.efpd_per_gwdt
        assert np.allclose(r["L_extrap_efpd"][ext], d[ext], rtol=0, atol=1e-9)
        assert np.all(r["L_extrap_efpd"][~ext] == 0.0) and np.all(r["L_extrap_efpd"] >= 0.0)
    m, r = _set(n)
    assert r["L_extrapolated"].any() and np.array_equal(r["L_extrapolated"], r["keff"][:, -1] >= m.k_target)


def test_x8_dtype_and_shape():
    """X-8 (B-1.5): bool (P,) and float64 (P,), for P = 1 and P > 1, through both entry points."""
    m = _model(240, ("A", "B"))
    pats = m.decode(np.random.default_rng(38).random((3, m.n_cand)))
    t, E0, fr = m.cand_type[pats[0]], m.cand_E0[pats[0]], m.cand_fresh[pats[0]]
    for r, P in ((m.evaluate_patterns(pats), 3), (m.evaluate_patterns(pats[0]), 1),
                 (m.evaluate_loading(t, E0, fr), 1), (m.evaluate_loading(np.stack([t, t]), np.stack([E0, E0])), 2)):
        assert r["L_extrapolated"].dtype == np.bool_ and r["L_extrapolated"].shape == (P,)
        assert r["L_extrap_efpd"].dtype == np.float64 and r["L_extrap_efpd"].shape == (P,)


@pytest.mark.parametrize("n", CORES)
def test_x9_shortfall_and_other_rows_unchanged(n):
    """X-9, X-1 (B-14.7): ``shortfall`` equals the 2.1.0 value on every row; ``L_efpd`` equals it on
    every row outside the capped set, bit for bit."""
    m, r = _set(n)
    k = r["keff"]
    L_new = m._cycle_length(k)                                 # GWd/t, as _cycle computes it
    assert (L_new * m.efpd_per_gwdt).tobytes() == r["L_efpd"].tobytes()
    old_efpd = _old_L(m, k, L_new) * m.efpd_per_gwdt
    target = m.target_E * m.efpd_per_gwdt
    assert r["shortfall"].tobytes() == np.maximum(0.0, target - old_efpd).tobytes()
    cap = _capped(m, k)
    assert r["L_efpd"][~cap].tobytes() == old_efpd[~cap].tobytes()
    assert np.all(r["L_efpd"][cap] >= old_efpd[cap])


# ================================================================ X-1, X-11, X-12: the permanent test (6.4)

def _baseline(tag):
    """(arrays, metadata) of the baseline pair ``tag`` in ``toybwr/tests/data/``."""
    import json
    import os
    stem = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", f"bwr_toy_regression_baseline_{tag}")
    with open(stem + ".json", encoding="utf-8") as f:
        return np.load(stem + ".npz"), json.load(f)


def _rule(keff, dE, kt, lin):
    """L (GWd/t) of SPEC-COMP-MC02-EXTRAP 3.2 written out from the spec, independent of the model code."""
    P, n = keff.shape
    Ex = np.arange(n) * dE
    above = keff >= kt
    last = np.where(above.any(axis=1), n - 1 - np.argmax(above[:, ::-1], axis=1), -1)
    L = np.full(P, np.nan)
    r = np.flatnonzero(last == n - 1)
    slope = np.minimum((keff[r, -1] - keff[r, -2]) / dE, -1e-4)
    d = (keff[r, -1] - kt) / -slope
    past = 2 * dE + np.maximum(keff[r, -1] - kt + 2 * dE * slope, 0.0) / np.maximum(-slope, lin)
    L[r] = Ex[-1] + np.where(d >= 2 * dE, past, d)
    return L


def test_x12_2_2_0_against_2_1_0():
    """X-12, X-1 (B-14.7, B-14.8; SPEC-COMP-MC02-EXTRAP 6.4): for every result case, every array of
    ``_2.1.0`` other than ``L_efpd`` is byte-identical in ``_2.2.0``; ``L_efpd`` is byte-identical outside
    the capped set (3.3, from ``_2.1.0``'s ``keff``) and equals the rule on it; ``L_extrapolated`` and
    ``L_extrap_efpd`` are in ``_2.2.0`` only and equal their definitions; every other array (solve_core,
    problems, inputs) is byte-identical. This replaces the byte-identity of 2.1.0 against 2.0.0 as the
    lock's link to the version before."""
    (a, ma), (b, mb) = _baseline("2.1.0"), _baseline("2.2.0")
    m = _model(240)
    dE, kt, lin, epg = m.dE, m.k_target, m.lin_slope, m.efpd_per_gwdt
    new = {k for k in b.files if k.endswith(("/L_extrapolated", "/L_extrap_efpd"))}
    assert set(b.files) == set(a.files) | new and not new & set(a.files)
    moved = {}
    for k in a.files:
        if not k.endswith("/L_efpd"):
            assert a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and a[k].tobytes() == b[k].tobytes(), k
    for c, info in ma["cases"].items():
        if info["kind"] != "result":
            continue
        keff, old, now = a[c + "/keff"], a[c + "/L_efpd"], b[c + "/L_efpd"]
        S = keff.shape[1] - 1
        cap = _capped(m, keff)
        assert old[~cap].tobytes() == now[~cap].tobytes(), c
        assert (_rule(keff, dE, kt, lin)[cap] * epg).tobytes() == now[cap].tobytes(), c
        assert np.all(now[cap] >= old[cap]), c
        ext = keff[:, -1] >= kt
        assert np.array_equal(b[c + "/L_extrapolated"], ext) and b[c + "/L_extrapolated"].dtype == np.bool_, c
        assert np.allclose(b[c + "/L_extrap_efpd"], np.where(ext, now - S * dE * epg, 0.0), rtol=0, atol=1e-9), c
        assert np.all(b[c + "/L_extrap_efpd"][~ext] == 0.0), c
        moved[c] = list(np.flatnonzero(cap))
    # the stored capped set of the lock (F-0780 triage): the 560 reference loading, the 764 reference
    # loading and the 764 core's first random loading
    assert {c: v for c, v in moved.items() if v} == {"c560_base": [0], "c764_base": [0, 1]}


def test_x11_cli_text_moves_only_in_capped_lengths():
    """X-11 (B-14.7): the ``_2.2.0`` CLI texts differ from ``_2.1.0`` only on row 4 of the 764 table (a
    loading at the old cap), and only in the ``L_EFPD`` column: 880.4 there, larger now."""
    (_, ma), (_, mb) = _baseline("2.1.0"), _baseline("2.2.0")
    m = _model(240)
    cap = f"{(m.n_steps + 2) * m.dE * m.efpd_per_gwdt:.1f}"
    diff = set()
    for core in ma["cli"]:
        x, y = ma["cli"][core]["stdout"].splitlines(), mb["cli"][core]["stdout"].splitlines()
        assert len(x) == len(y) and ma["cli"][core]["argv"] == mb["cli"][core]["argv"]
        for i, (u, v) in enumerate(zip(x, y)):
            if u != v:
                cols = [j for j, (p, q) in enumerate(zip(u.split(), v.split())) if p != q]
                assert cols == [1] and u.split()[1] == cap and float(v.split()[1]) > float(cap), (core, u, v)
                diff.add((core, i - 1))
    assert diff == {("c764", 4)}
