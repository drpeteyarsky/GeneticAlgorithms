"""Tests of the reference GA (ssga/reference_ga.py) and the per-position entry point of the toy model.

Run from the src/ folder:   python3 -m pytest -q tests/test_reference_ga.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import bwr_toy as b  # noqa: E402
from ssga import reference_ga as R  # noqa: E402


@pytest.fixture(scope="module")
def lay():
    """Layout of the 240-bundle core."""
    return R.Layout(b.ToyBWR())


# ------------------------------------------------------------------------------------------------
# Toy model entry point
# ------------------------------------------------------------------------------------------------
def test_evaluate_loading_matches_evaluate_patterns_and_interpolates_target(lay):
    """evaluate_loading on the candidates' types and exposures gives what evaluate_patterns gives,
    and E_target is the linear interpolation of the state exposures at the target exposure."""
    m = lay.m
    pat = m.decode(np.random.default_rng(5).random((6, m.n_cand)))
    r1 = m.evaluate_patterns(pat)
    r2 = m.evaluate_loading(m.cand_type[pat], m.cand_E0[pat], fresh=m.cand_fresh[pat])
    for k in ("keff", "keff_rod", "L_efpd", "pbpr", "sdm", "cost", "n_fresh", "rpf_states"):
        assert np.array_equal(r1[k], r2[k]), k
    j = int(m.target_E // m.dE)
    w = (m.target_E - j * m.dE) / m.dE
    assert j == 6 and 0 < w < 1
    E = r2["E_states"]
    assert np.allclose(r2["E_target"], (1 - w) * E[:, j] + w * E[:, j + 1])
    # core-average exposure gain at the target equals the target exposure
    assert np.allclose(r2["E_target"].mean(axis=1) - m.cand_E0[pat].mean(axis=1), m.target_E)


# ------------------------------------------------------------------------------------------------
# S1 decoder
# ------------------------------------------------------------------------------------------------
def test_layout_regions(lay):
    """12 peripheral Region 2, 8 + 8 centre checkerboard, 32 Region 3, padded lengths 52."""
    assert list(lay.n_r) == [8, 8, 12, 32]
    c = (lay.m.nodes < 4).all(axis=1)
    assert set(lay.region[c]) == {0, 1} and not np.any(c & (lay.region == 3))
    i, j = lay.m.nodes.T
    assert np.all(lay.region[c] == np.where((i[c] + j[c]) % 2 == 1, 0, 1))   # checkerboard
    assert lay.Lf == lay.L1 == lay.L2 == 52


def _g(lay, batch3):
    """Genome with the given Region 3 batch genes, type-A fresh genes and identity permutations."""
    return R.Genome(np.asarray(batch3), np.zeros(lay.Lf), np.arange(lay.L1), np.arange(lay.L2))


def test_hand_worked_fixed_map_cases(lay):
    """Fixed batch map, worked by hand (counts are fresh / once / twice; Regions 0-2 give 8 / 8 / 12).

    a) All Region 3 fresh (40/8/12, the Checker's edge genome): twice > once, no Region 3 twice, so
       the last 4 Region 3 fresh positions become once -> 36/12/12.
    b) All Region 3 once (8/40/12): once > fresh, so the last 16 Region 3 positions become fresh
       -> 24/24/12.
    c) First 16 fresh, last 16 twice (24/8/28): twice > once, the last 10 Region 3 twice positions
       become once -> 24/18/18.
    d) All Region 3 twice (8/8/44): 18 twice -> once moves give 8/26/26 ([2]*14 + [1]*18); then
       each round of once -> fresh, twice -> once, once -> fresh gives +2 / -1 / -1, six rounds
       -> 20/20/20 with Region 3 = [2]*8 + [1]*12 + [0]*12 and 36 changes.
    e) A map that already meets the rules (the reference pattern, 24/24/12) is unchanged.
    """
    cases = [([0] * 32, [0] * 28 + [1] * 4, (36, 12, 12), 4),
             ([1] * 32, [1] * 16 + [0] * 16, (24, 24, 12), 16),
             ([0] * 16 + [2] * 16, [0] * 16 + [2] * 6 + [1] * 10, (24, 18, 18), 10),
             ([2] * 32, [2] * 8 + [1] * 12 + [0] * 12, (20, 20, 20), 36)]
    for b3, want, counts, nch in cases:
        bm, ch = R.fixed_batch_map(lay, _g(lay, b3))
        assert list(bm[lay.r3]) == want and tuple(np.bincount(bm, minlength=3)) == counts and ch == nch
        assert np.array_equal(bm[lay.region < 3], lay.fixed[lay.region < 3])
    g = R.reference_genome(lay)
    bm, ch = R.fixed_batch_map(lay, g)
    assert ch == 0 and np.array_equal(bm, R.nominal_batch(lay, g))


def test_fixed_map_rules_for_every_count_mix(lay):
    """For every mix of Region 3 batch counts (561 mixes, 3 random arrangements each) the map has
    once <= fresh, twice <= once, at least 12 once-burned, Regions 0-2 unchanged, and only Region 3
    positions changed.  Such a map never needs more than 24 once- or twice-burned bundles, so cycle 1
    fits the 24/24 inventory with no adjustment."""
    rng = np.random.default_rng(21)
    for x0 in range(33):
        for x1 in range(33 - x0):
            for _ in range(3):
                b3 = rng.permutation([0] * x0 + [1] * x1 + [2] * (32 - x0 - x1))
                bm, _ = R.fixed_batch_map(lay, _g(lay, b3))
                n = np.bincount(bm, minlength=3)
                assert n[2] <= n[1] <= n[0] and n[1] >= 12 and n[1] <= 24 and n[2] <= 24
                assert np.array_equal(bm[lay.region < 3], lay.fixed[lay.region < 3])


def test_hand_worked_padded_labels_are_skipped(lay):
    """Reversed padded permutation 51..0 with the 24/24 inventory: labels 51..24 are skipped, so the
    once-burned positions in scan order get supply labels 23, 22, ... (candidate ids 53, 52, ...)."""
    b3 = np.array([0, 1] * 16)                  # 24 / 24 / 12: already a valid fixed map
    g = R.Genome(b3, np.arange(lay.Lf) % 2, np.arange(lay.L1)[::-1], np.arange(lay.L2)[::-1])
    ld = R.decode_cycle(lay, g, lay.once0, lay.twice0)
    assert ld["n_repair"] == 0
    pos1 = np.flatnonzero(ld["batch"] == 1)
    assert len(pos1) == 8 + 16
    assert list(ld["label"][pos1]) == list(range(23, -1, -1))
    assert list(ld["id"][pos1]) == list(range(53, 29, -1))
    pos2 = np.flatnonzero(ld["batch"] == 2)
    assert list(ld["id"][pos2]) == list(range(77, 77 - 12, -1))
    pos0 = np.flatnonzero(ld["batch"] == 0)
    assert list(ld["type"][pos0]) == list(np.arange(len(pos0)) % 2) and np.all(ld["E0"][pos0] == 0)
    # labels above a short supply are skipped: with a once-burned supply of 30 (labels 0..29) the
    # reversed permutation loads labels 29..6
    once = {k: np.concatenate([v, v[:6]]) for k, v in lay.once0.items()}
    ld = R.decode_cycle(lay, g, once, lay.twice0)
    assert list(ld["label"][pos1]) == list(range(29, 5, -1))


def test_decoder_refuses_a_map_above_the_supply(lay):
    """The supply check guards the rule: a supply smaller than the map's need raises an error."""
    g = _g(lay, [0, 1] * 16)
    with pytest.raises(RuntimeError):
        R.decode_cycle(lay, g, {k: v[:20] for k, v in lay.once0.items()}, lay.twice0)


def _check_decoded_cycles(lay, g, r):
    """Assert every decoder rule on one genome's decoded cycles (helper for the tests below)."""
    loads = r["loadings"]
    assert len(loads) == R.N_CYCLES
    bmap, _ = R.fixed_batch_map(lay, g)
    prev = None
    retired = set()
    sup1, sup2 = len(lay.once0["id"]), len(lay.twice0["id"])
    for ld in loads:
        bt = ld["batch"]
        assert np.array_equal(bt, bmap)                          # same map in every cycle, cycle 1 too
        n = np.bincount(bt, minlength=3)
        assert n[1] >= 12 and n[1] <= n[0] and n[2] <= n[1]
        assert bt.shape == (60,) and len(np.unique(ld["id"])) == 60
        assert np.array_equal(bt[lay.region < 3], lay.fixed[lay.region < 3])
        assert n[1] <= sup1 and n[2] <= sup2
        assert np.all(ld["label"][bt == 1] < sup1) and np.all(ld["label"][bt == 2] < sup2)
        assert not (set(ld["id"]) & retired)
        if prev is not None:
            where = {int(i): k for k, i in enumerate(prev["id"])}
            for k in np.flatnonzero(bt > 0):
                kp = where[int(ld["id"][k])]
                assert prev["batch"][kp] == bt[k] - 1
                assert ld["E0"][k] == prev["E_eoc"][kp] and ld["type"][k] == prev["type"][kp]
        retired |= set(ld["id"][bt == 2].tolist())
        sup1, sup2 = int((bt == 0).sum()), int((bt == 1).sum())
        prev = ld
    assert r["n_fresh"] + r["n_once"] + r["n_twice"] == 60


def test_random_genomes_decode_validly_over_all_cycles(lay):
    """For random genomes over 8 cycles (and some that ask for few once-burned or many twice-burned
    positions): every cycle uses the same fixed map, Regions 0-2 hold their batch, at least 12
    once-burned, once <= fresh, twice <= once, no bundle loaded twice, counts within supply,
    padded labels skipped, twice-burned bundles never return, burned bundles were one batch younger
    in the cycle before and carry that cycle's EOC exposure at the target."""
    rng = np.random.default_rng(11)
    gs = [R.random_genome(lay, rng) for _ in range(30)]
    for choices in ([0, 2], [0, 2], [2], [1, 2], [0]):
        g = R.random_genome(lay, rng)
        g.batch3 = rng.choice(choices, 32)
        gs.append(g)
    res = R.evaluate_population(lay, gs, keep_loadings=True)
    for g, r in zip(gs, res):
        _check_decoded_cycles(lay, g, r)


def test_all_fresh_region3_edge_genome(lay):
    """The Checker's round-1 edge genome (all 32 Region 3 genes fresh) keeps Region 2 twice-burned in
    every cycle: its fixed map is 36 / 12 / 12."""
    g = R.random_genome(lay, np.random.default_rng(8))
    g.batch3[:] = 0
    r = R.evaluate_population(lay, [g], keep_loadings=True)[0]
    _check_decoded_cycles(lay, g, r)
    assert (r["n_fresh"], r["n_once"], r["n_twice"], r["n_repair"]) == (36, 12, 12, 4)


# ------------------------------------------------------------------------------------------------
# S2 equilibrium evaluation and fitness
# ------------------------------------------------------------------------------------------------
def test_reference_genome_cycle1_is_the_reference_pattern(lay):
    """The reference genome's cycle 1 loads exactly the data file's reference pattern."""
    m = lay.m
    g = R.reference_genome(lay)
    ld = R.decode_cycle(lay, g, lay.once0, lay.twice0)
    ref = m.reference_pattern
    burned = ld["batch"] > 0
    assert np.array_equal(ld["id"][burned], ref[burned])
    assert np.array_equal(ld["type"], m.cand_type[ref]) and np.array_equal(ld["E0"], m.cand_E0[ref])
    r1 = R.evaluate_population(lay, [g], n_cycles=1)[0]
    rp = m.evaluate_patterns(ref[None])
    assert r1["L_efpd"] == rp["L_efpd"][0] and r1["pbpr"] == rp["pbpr"][0] and r1["sdm"] == rp["sdm"][0]


def test_fitness_recomputed_independently(lay):
    """One genome: rerun its last cycle through the toy model and recompute every fitness term by
    hand from the toy-model outputs; they match the GA's values."""
    m = lay.m
    g = R.random_genome(lay, np.random.default_rng(3))
    res = R.evaluate_population(lay, [g], keep_loadings=True)[0]
    last = res["loadings"][-1]
    r = m.evaluate_loading(last["type"][None], last["E0"][None], fresh=(last["batch"] == 0)[None])
    nl = r["n_lim"]
    assert nl == 8   # states 0..7: the last one (17.5 GWd/t) is the first past the target (15.84)
    f_k = sum(abs(1.0 - r["keff_rod"][0, s]) for s in range(nl)) / nl
    pb = [r["rpf_states"][0, s].max() * 4.6 / 9.0 for s in range(nl)]
    f_pbpr = sum(max(0.0, p / 1.0 - 1.0) for p in pb) / nl
    f_sdm = max(0.0, 0.01 - r["sdm"][0]) / 0.01
    f_eoc = r["L_efpd"][0] / 620.0
    cost = sum({0: 1.3, 1: 1.1}[int(t)] for t, bb in zip(last["type"], last["batch"]) if bb == 0)
    f_cost = cost / 28.8
    F = -100 * f_k - 160 * f_pbpr - 160 * f_sdm + 1 * f_eoc - 0.2 * f_cost + R.F0
    for name, v in (("f_k", f_k), ("f_pbpr", f_pbpr), ("f_sdm", f_sdm), ("f_eoc", f_eoc), ("f_cost", f_cost), ("F", F)):
        assert res[name] == pytest.approx(v, rel=1e-12, abs=1e-12), name
    assert res["cost"] == pytest.approx(cost)
    assert max(pb) == pytest.approx(res["pbpr"])
    boc7, boc8 = res["loadings"][-2]["E0"], last["E0"]
    assert res["resid_max"] == pytest.approx(np.abs(boc8 - boc7).max())


def test_fitness_floor():
    """F_sel is F, floored at a small positive value."""
    assert R.F_FLOOR > 0 and R.F_FLOOR < 0.01


# ------------------------------------------------------------------------------------------------
# S2b exposure under-relaxation option
# ------------------------------------------------------------------------------------------------
def test_relaxation_off_by_default_and_off_equals_default(lay):
    """The option is off by default (module, evaluation and GA run), and relax=False gives exactly
    the default results."""
    import inspect
    assert R.RELAX is False
    assert inspect.signature(R.evaluate_population).parameters["relax"].default is False
    assert inspect.signature(R.run).parameters["relax"].default is False
    gs = [R.random_genome(lay, np.random.default_rng(s)) for s in (31, 32)]
    r0 = R.evaluate_population(lay, gs)
    r1 = R.evaluate_population(lay, gs, relax=False)
    for a, c in zip(r0, r1):
        assert a == c and a["relax"] is False


def test_relaxation_carries_labelwise_average_of_cycles_2_to_n(lay):
    """With relax on, the BOC exposure of each burned bundle in cycle n+1 equals the average over
    cycles 2..n of the EOC exposure (at the target) of the bundle with the same supply label, i.e.
    the j-th fresh (once) position in raster order for the once- (twice-) burned supply; the carry
    out of cycle 1 is cycle 1's own.  Recomputed here from the stored EOC exposures."""
    g = R.random_genome(lay, np.random.default_rng(41))
    r = R.evaluate_population(lay, [g], keep_loadings=True, relax=True)[0]
    off = R.evaluate_population(lay, [g], keep_loadings=True, relax=False)[0]
    L = r["loadings"]
    for n in range(1, R.N_CYCLES):                     # loads[n] is cycle n+1
        ld = L[n]
        cycles = [0] if n == 1 else list(range(1, n))  # 0-based: cycle 1, or cycles 2..n
        for c in (1, 2):
            src = np.flatnonzero(L[0]["batch"] == c - 1)      # same positions every cycle (fixed map)
            avg = np.mean([L[k]["E_eoc"][src] for k in cycles], axis=0)
            pos = np.flatnonzero(ld["batch"] == c)
            assert np.allclose(ld["E0"][pos], avg[ld["label"][pos]], rtol=0, atol=1e-12)
    # cycles 1-3 are the same as without relaxation (the averages over cycle 2 alone are cycle 2's
    # own); from cycle 4 on the BOC exposures differ
    for n in range(3):
        assert np.array_equal(L[n]["E0"], off["loadings"][n]["E0"])
    assert not np.array_equal(L[3]["E0"], off["loadings"][3]["E0"])
    assert r["relax"] is True


# ------------------------------------------------------------------------------------------------
# S3 operators
# ------------------------------------------------------------------------------------------------
def test_pv_roundtrip(lay):
    """Genome -> position view -> genome is the identity."""
    rng = np.random.default_rng(1)
    for _ in range(50):
        g = R.random_genome(lay, rng)
        assert R.from_pv(lay, *R.to_pv(lay, g)).key() == g.key()


def test_region_crossover_valid_and_takes_partner_cell(lay):
    """Children are valid; in the chosen cell the child has the partner's batch and gene; outside
    the cell every position keeps the first parent's batch; Regions 0-2 keep their batch."""
    rng = np.random.default_rng(2)
    for _ in range(300):
        ga, gb = R.random_genome(lay, rng), R.random_genome(lay, rng)
        cell = int(rng.integers(lay.m.n_cells))
        c = R.region_crossover(lay, ga, gb, cell)
        assert R.is_valid(lay, c)
        bc, vc, _ = R.to_pv(lay, c)
        ba, _, _ = R.to_pv(lay, ga)
        bb, vb, _ = R.to_pv(lay, gb)
        inc = lay.cells == cell
        assert np.array_equal(bc[inc], bb[inc]) and np.array_equal(vc[inc], vb[inc])
        assert np.array_equal(bc[~inc], ba[~inc])
        assert np.array_equal(R.nominal_batch(lay, c)[lay.region < 3], lay.fixed[lay.region < 3])
        c1, c2 = R.crossover(lay, rng, ga, gb)
        assert R.is_valid(lay, c1) and R.is_valid(lay, c2)


def test_two_point_crossover():
    """Two-point crossover swaps one contiguous segment."""
    rng = np.random.default_rng(0)
    x, y = np.zeros(20, int), np.ones(20, int)
    for _ in range(50):
        cx, cy = R.two_point_crossover(rng, x, y)
        d = np.flatnonzero(cx != x)
        assert np.array_equal(cx + cy, x + y)
        if len(d):
            assert np.array_equal(d, np.arange(d[0], d[-1] + 1))


def test_mutation_moves(lay):
    """Each of the six moves does what the proposal says and keeps the genome valid."""
    rng = np.random.default_rng(4)
    for _ in range(100):
        g = R.random_genome(lay, rng)
        b0 = R.nominal_batch(lay, g)
        nf = int((b0 == 0).sum())
        # 0: one fresh type changes, at an active (loaded) fresh place
        h, _ = R.mutate(lay, rng, g, 0)
        d = np.flatnonzero(h.ftype != g.ftype)
        assert len(d) == 1 and d[0] < nf and h.key()[0] == g.key()[0]
        # 1 / 2: two shuffle genes swap, one of them at a loaded place
        for mv, name in ((1, "perm1"), (2, "perm2")):
            h, _ = R.mutate(lay, rng, g, mv)
            p, q = getattr(g, name), getattr(h, name)
            d = np.flatnonzero(p != q)
            assert len(d) == 2 and p[d[0]] == q[d[1]] and p[d[1]] == q[d[0]]
            assert d[0] < int((b0 == mv).sum())
            assert np.array_equal(h.batch3, g.batch3)
        # 3-5: one more position of the batch; every other position keeps batch and gene
        for mv in (3, 4, 5):
            c = mv - 3
            h, _ = R.mutate(lay, rng, g, mv)
            assert R.is_valid(lay, h)
            bh, vh, _ = R.to_pv(lay, h)
            bg, vg, _ = R.to_pv(lay, g)
            ch = np.flatnonzero(bh != bg)
            if np.all(g.batch3 == c):
                assert len(ch) == 0
                continue
            assert len(ch) == 1 and bh[ch[0]] == c and lay.region[ch[0]] == 3
            same = np.ones(60, bool)
            same[ch] = False
            assert np.array_equal(vh[same], vg[same])
            assert (bh == c).sum() == (bg == c).sum() + 1


# ------------------------------------------------------------------------------------------------
# S4 GA run (small and short here; the full 75 x 75 run is in the run script)
# ------------------------------------------------------------------------------------------------
def test_ga_reproducible_elitist_with_hall_of_fame():
    """A fixed seed gives the same run; the best fitness never decreases; hall of fame of 5."""
    kw = dict(pop_size=10, n_gen=4, n_cycles=3)
    a = R.run(seed=7, **kw)
    c = R.run(seed=7, **kw)
    assert [h["best_F"] for h in a["history"]] == [h["best_F"] for h in c["history"]]
    assert a["best"][0].key() == c["best"][0].key()
    best = [h["best_F"] for h in a["history"]]
    assert len(best) == 5 and all(y >= x for x, y in zip(best, best[1:]))
    hof = a["hof"]
    assert len(hof) == 5 and len({g.key() for g, _ in hof}) == 5
    assert all(hof[i][1]["F"] >= hof[i + 1][1]["F"] for i in range(4))
    assert hof[0][1]["F"] == best[-1]
    r = R.run(seed=7, relax=True, **kw)
    assert len(r["history"]) == 5 and r["relax"] is True and r["best"][1]["relax"] is True
