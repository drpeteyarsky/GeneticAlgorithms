"""Tests of the correlated phenotype GA (ssga/cpga.py) and the parent-child logger (ssga/pairlog.py).

Run from the src/ folder:   python3 -m pytest -q tests/test_cpga.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import bwr_toy as b  # noqa: E402
from ssga import cpga as C  # noqa: E402
from ssga import pairlog  # noqa: E402
from ssga import reference_ga as R  # noqa: E402


@pytest.fixture(scope="module")
def cl():
    """CPGA layout of the 240-bundle core."""
    return C.CLayout(b.ToyBWR())


def sample(cl, n=300, seed=1):
    """Expressed genomes: initial draws, wide draws (dr over the full bound) and blended children."""
    rng = np.random.default_rng(seed)
    out = []
    for i in range(n):
        g = C.random_genome(cl, rng)
        if i % 3 == 1:
            g.dr = rng.uniform(*C.DR_B, cl.n)
        if i % 3 == 2:
            g.dmax = rng.uniform(*C.DMAX_B)
        out.append(C.express(cl, g))
    for i in range(0, n - 1, 2):
        c1, c2, _ = C.blend(rng, out[i], out[i + 1], freeze=False)
        out += [C.express(cl, c1), C.express(cl, c2)]
    return out


def test_fold_examples():
    """Mirror folding: -10 -> 10, 100 -> 80, 190 -> 10, negative r -> |r| with the same angle."""
    assert C.fold(2.0, -10.0) == (2.0, 10.0)
    assert C.fold(2.0, 100.0) == (2.0, 80.0)
    assert C.fold(2.0, 190.0)[1] == pytest.approx(10.0)
    assert C.fold(-3.0, 30.0) == (3.0, 30.0)


def test_reference_state_and_order(cl):
    """Reference ages 1/2/3 come from the reference pattern (24/24/12), the snap order is by EOC k-inf
    (highest first), and the 8 Region 0 locations are reference fresh."""
    assert np.bincount(cl.ref_age)[1:].tolist() == [24, 24, 12]
    assert np.all(np.diff(cl.ref_kinf[cl.order]) <= 0)
    assert cl.region0.sum() == 8 and np.all(cl.ref_age[cl.region0] == 1)


def test_decoder_rules(cl):
    """S1: one bundle per location, chains of at most 3, no loops, Region 0 always fresh, fresh only
    A or B, forced discharge of the 12 reference twice-burned bundles, poor-match only for age 2."""
    for g in sample(cl):
        d = g.dec
        dest = d["dest"]
        moved = dest[dest >= 0]
        assert len(np.unique(moved)) == len(moved)                      # no location taken twice
        assert d["fresh"].sum() + len(moved) == cl.n                    # every location filled once
        assert not np.any(cl.region0[moved]) and np.all(d["fresh"][cl.region0])
        assert set(np.unique(d["design"][d["fresh"]])) <= {0, 1}
        assert np.all(d["design"][~d["fresh"]] == -1)
        assert 1 <= d["age"].min() and d["age"].max() <= 3             # chains <= 3, every location on a chain
        assert np.all(d["reason"][cl.ref_age == 3] == C.FORCED)
        assert np.all(dest[cl.ref_age == 3] == -1)
        assert np.all(cl.ref_age[d["reason"] == C.POOR] == 2)
        placed = np.isin(d["reason"], (C.MOVED, C.R2_FILL, C.REP_MOVE))
        assert np.all(placed[dest >= 0])
        ok = d["reason"] == C.MOVED
        assert np.all(d["snap_dist"][ok & (cl.ref_age == 2)] <= g.dmax)  # age-2 bundles placed within D_max
        assert np.all(d["age"][cl.region2] == 3)                        # twice-burned periphery
        assert np.all(dest[d["age"] == 1] >= 0)                         # no once-burned discharge


@pytest.mark.parametrize("data", ["bwr_toy_data_560.json", "bwr_toy_data_764.json"])
def test_region2_and_supply_larger_cores(data):
    """Revision 2 on the larger cores: Region 2 always holds third-cycle bundles in equilibrium, no
    first-cycle bundle is discharged, Region 0 stays fresh, and the map is a decode fixed point."""
    m = b.ToyBWR(os.path.join(os.path.dirname(b.__file__), "data", data))
    c = C.CLayout(m)
    rng = np.random.default_rng(5)
    for i in range(20):
        g = C.random_genome(c, rng, freeze=bool(i % 2))
        if i % 3 == 1:
            g.dr = rng.uniform(*C.DR_B, c.n)
        h = C.express(c, g)
        d = h.dec
        assert np.all(d["age"][c.region2] == 3) and np.all(d["fresh"][c.region0])
        assert np.all(d["dest"][d["age"] == 1] >= 0) and d["age"].max() <= 3 and d["age"].min() >= 1
        assert C.decode(c, h)["key"] == d["key"]


def test_write_back_values_and_redecode(cl):
    """S1 write-back: moved bundles' (dr, dth) are the exact canonical displacement, fresh (u, d) are
    design A's or B's values, unexpressed parts are unchanged, and re-decoding gives the same map."""
    rng = np.random.default_rng(7)
    n_conv = 0
    for _ in range(200):
        g = C.random_genome(cl, rng)
        g.dr = rng.uniform(*C.DR_B, cl.n) if rng.random() < 0.5 else g.dr
        h = C.express(cl, g)
        d = h.dec
        d2 = C.decode(cl, h)
        for k in ("dest", "design", "fresh", "age", "reason"):
            assert np.array_equal(d2[k], d[k]), k       # the phenotype is always the genes' own decode
        n_conv += d["converged"]
        if not d["converged"]:                           # capped (rare): genes not yet at a fixed point
            continue
        mv = d["dest"] >= 0
        assert np.allclose(h.dr[mv], cl.r[d["dest"][mv]] - cl.r[mv])
        assert np.allclose(h.dth[mv], cl.th[d["dest"][mv]] - cl.th[mv])
        assert np.all(np.isin(h.u[d["fresh"]], [3.6, 4.2])) and np.all(np.isin(h.d[d["fresh"]], [5.0, 8.0]))
        if d["n_pass"] == 1:          # after a repair pass, an unexpressed move may hold an earlier write-back
            assert np.array_equal(h.dr[~mv], g.dr[~mv]) and np.array_equal(h.dth[~mv], g.dth[~mv])
            assert np.array_equal(h.u[~d["fresh"]], g.u[~d["fresh"]])
        assert h.dmax == g.dmax
        assert np.all(d2["snap_dist"][mv] < 1e-9)
    assert n_conv >= 190                                 # at least 95% reach the fixed point


def test_snap_design_scaled_and_tie(cl):
    """Fresh design snap: nearest in the scaled (u, d) plane; the exact midpoint goes to the cheaper B."""
    assert C.snap_design(cl, 4.2, 8) == 0 and C.snap_design(cl, 3.6, 5) == 1
    assert C.snap_design(cl, 4.1, 5.2) == 1 and C.snap_design(cl, 3.7, 7.3) == 1 and C.snap_design(cl, 3.7, 7.9) == 0   # scaled sum < 1 -> B, > 1 -> A
    assert C.snap_design(cl, 4.0, 7.0) == 0
    assert C.snap_design(cl, 4.2, 5.0) == 1 and C.snap_design(cl, 3.6, 8.0) == 1   # exact ties


def test_shared_settings_are_the_reference_ga_s():
    """S2: GA sizes, probabilities, hall of fame, cycles, F0 and the floor are the reference GA's."""
    assert (C.POP_SIZE, C.N_GEN, C.P_CROSS, C.P_MUT, C.N_HOF, C.N_CYCLES) == (75, 75, 0.8, 0.2, 5, 8)
    assert (C.POP_SIZE, C.N_GEN, C.P_CROSS, C.P_MUT, C.N_HOF, C.N_CYCLES) == (
        R.POP_SIZE, R.N_GEN, R.P_CROSS, R.P_MUT, R.N_HOF, R.N_CYCLES)
    assert C.F0 == R.F0 == 800.0 and C.F_FLOOR == R.F_FLOOR
    assert C.R.fitness_terms is R.fitness_terms


def test_mutation_touches_only_expressed_parts(cl):
    """S2: mutation never changes a force-discharged bundle's move or a burned location's fresh
    design, and never D_max when frozen; it changes exactly one part."""
    rng = np.random.default_rng(3)
    for g in sample(cl, 60, seed=5):
        g = C.express(cl, C.Genome(g.dr, g.dth, g.u, g.d, 2.0))
        for _ in range(5):
            h, (kind, k) = C.mutate(cl, rng, g, freeze=True)
            d = g.dec
            forced = d["reason"] == C.FORCED
            assert np.array_equal(h.dr[forced], g.dr[forced]) and np.array_equal(h.dth[forced], g.dth[forced])
            assert np.array_equal(h.u[~d["fresh"]], g.u[~d["fresh"]]) and np.array_equal(h.d[~d["fresh"]], g.d[~d["fresh"]])
            assert h.dmax == 2.0 and kind in ("move", "fresh")
            ch = (h.dr != g.dr) | (h.dth != g.dth) | (h.u != g.u) | (h.d != g.d)
            assert np.flatnonzero(ch).tolist() in ([k], [])
            if kind == "move":
                assert not forced[k]
            else:
                assert d["fresh"][k]


def test_never_silent_mutation_changes_loading(cl):
    """Spec 5.2 (revision 3): a never-silent mutation changes the decoded loading, touches only
    expressed parts of one gene, and a fresh mutation switches the design of exactly that location."""
    rng = np.random.default_rng(11)
    n_silent = 0
    for g in sample(cl, 30, seed=6):
        g = C.express(cl, C.Genome(g.dr, g.dth, g.u, g.d, 2.0))
        for _ in range(4):
            e, (kind, k, draws) = C.mutate_never_silent(cl, rng, g, freeze=True)
            n_silent += e.dec["key"] == g.dec["key"]
            assert e.dmax == 2.0 and kind in ("move", "fresh") and draws >= 1
            assert e.dec["key"] == C.decode(cl, e)["key"]
            if kind == "fresh":
                assert g.dec["fresh"][k] and e.dec["fresh"][k] and e.dec["design"][k] != g.dec["design"][k]
            else:
                assert g.dec["reason"][k] != C.FORCED
    assert n_silent == 0


def test_blend_keeps_frozen_dmax_and_bounds(cl):
    """Blend crossover: children are w a + (1 - w) b and (1 - w) a + w b; frozen D_max stays 2."""
    rng = np.random.default_rng(4)
    a, bb = sample(cl, 2, seed=9)[:2]
    a.dmax = bb.dmax = 2.0
    c1, c2, w = C.blend(rng, a, bb, freeze=True)
    assert np.allclose(c1.dr, w * a.dr + (1 - w) * bb.dr) and np.allclose(c2.u, (1 - w) * a.u + w * bb.u)
    assert c1.dmax == c2.dmax == 2.0


def test_equilibrium_map_fixed_and_three_cycle_limit(cl):
    """S1: no bundle stays more than 3 cycles in any cycle, the loading of cycles 4..8 follows the same
    map (ages equal the map's ages), and the last cycle's fresh count equals the map's."""
    gs = sample(cl, 12, seed=11)[:12]
    res = C.evaluate_population(cl, gs, keep_loadings=True)
    for g, r in zip(gs, res):
        for cyc, ld in enumerate(r["loadings"]):
            assert ld["age"].max() <= 3
            if cyc >= 2:                                    # cycle 4 onward (cycle 1 = reference)
                assert np.array_equal(ld["age"], g.dec["age"])
                assert np.array_equal(ld["fresh"], g.dec["fresh"])
                assert np.array_equal(ld["type"][g.dec["fresh"]], g.dec["design"][g.dec["fresh"]])
                assert np.all(ld["age"][cl.region2] == 3)   # twice-burned periphery in every equilibrium cycle
        assert r["map_age_match"] and r["n_fresh"] == g.dec["fresh"].sum()


def test_fitness_is_reference_fitness_of_last_cycle(cl):
    """S2: F equals the reference GA's fitness_terms on the last cycle's loading evaluated alone."""
    g = sample(cl, 1, seed=12)[0]
    r = C.evaluate_population(cl, [g], keep_loadings=True)[0]
    ld = r["loadings"][-1]
    rr = cl.m.evaluate_loading(ld["type"][None], ld["E0"][None], fresh=ld["fresh"][None])
    assert R.fitness_terms(cl.m, rr)["F"][0] == pytest.approx(r["F"], abs=1e-9)


def test_hooks_leave_results_unchanged(cl):
    """The parent-child logger changes neither GA's results (short runs)."""
    m = cl.m
    lay = R.Layout(m)
    a = R.run(seed=2, pop_size=8, n_gen=2, model=m)
    hk = pairlog.PairLogger(lambda g: pairlog.ref_phenotype(lay, g), lambda g: g.key())
    b2 = R.run(seed=2, pop_size=8, n_gen=2, model=m, hook=hk)
    assert a["history"] == b2["history"] and len(hk.rows) == 2 * 7
    c = C.run(seed=2, pop_size=8, n_gen=2, cl=cl)
    hk2 = pairlog.PairLogger(lambda g: C.phenotype(cl, g), lambda g: g.dec["key"], lambda g: g.dec["fresh"])
    d = C.run(seed=2, pop_size=8, n_gen=2, cl=cl, hook=hk2)
    assert c["history"] == d["history"] and len(hk2.rows) == 2 * 7


def test_ref_phenotype_matches_decoded_last_cycle(cl):
    """The reference GA phenotype used for the locality measure matches the decoded last cycle:
    batch per location, fresh types, and burned bundles coming from the named source locations."""
    lay = R.Layout(cl.m)
    rng = np.random.default_rng(0)
    gs = [R.random_genome(lay, rng) for _ in range(4)]
    res = R.evaluate_population(lay, gs, keep_loadings=True)
    for g, r in zip(gs, res):
        bt, ex = pairlog.ref_phenotype(lay, g)
        prev, last = r["loadings"][-2], r["loadings"][-1]
        assert np.array_equal(bt, last["batch"])
        f = bt == 0
        assert np.array_equal(ex[f], last["type"][f])
        for k in np.flatnonzero(~f):
            assert last["id"][k] == prev["id"][ex[k]]
