"""Tests of the sexual-selection GA on the toy BWR (ssga/ssga_bwr.py).

Run from the repository root:   python3 -m pytest -q tests/test_ssga_bwr.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import bwr_toy as b  # noqa: E402
from ssga import reference_ga as R  # noqa: E402
from ssga import ssga_bwr as S  # noqa: E402


@pytest.fixture(scope="module")
def lay():
    """Layout of the 240-bundle core."""
    return R.Layout(b.ToyBWR())


def test_fitness_drops_only_the_cost_term_and_appeal_is_minus_cost(lay):
    """F_ss = reference F + 0.2 f_cost; appeal = -f_cost (cost) or -f_cost / f_eoc (default), for random genomes and the reference genome."""
    rng = np.random.default_rng(1)
    gs = [R.random_genome(lay, rng) for _ in range(4)] + [R.reference_genome(lay)]
    res = S.annotate(R.evaluate_population(lay, gs, n_cycles=2), "cost")
    res2 = S.annotate(R.evaluate_population(lay, gs, n_cycles=2))       # default: cost per energy
    assert S.APPEAL == "cost_per_efpd"
    for r in res2:
        assert r["appeal"] == pytest.approx(-(r["cost"] / R.COST_REF) / (r["L_efpd"] / R.TARGET_EFPD))
    for r in res:
        assert r["F_ss"] == pytest.approx(r["F"] + R.W_COST * r["f_cost"])
        assert r["F_ss"] == pytest.approx(R.F0 - R.W_K * r["f_k"] - R.W_PBPR * r["f_pbpr"] - R.W_SDM * r["f_sdm"]
                                          + R.W_EOC * r["f_eoc"])
        assert r["appeal"] == pytest.approx(-r["cost"] / R.COST_REF)


def test_appeal_pick_takes_most_appealing_of_top_k():
    """The pick is restricted to the top-k by fitness; ties in appeal go to the fitter design."""
    F = np.array([10.0, 9.0, 8.0, 7.0, 1.0])
    A = np.array([-5.0, -3.0, -3.0, -4.0, 0.0])      # design 4 is the most appealing but not fit
    assert S.appeal_pick(F, A, top_k=4) == 1
    assert S.appeal_pick(F, A, top_k=5) == 4
    assert S.appeal_pick(F, A, top_k=1) == 0


def test_choose_mate_prefers_appeal_and_excludes_elite():
    """With k equal to many draws, the mate is nearly always the most appealing non-elite design."""
    rng = np.random.default_rng(0)
    w = np.ones(6)
    A = np.array([9.0, 1.0, 2.0, 5.0, 3.0, 0.0])     # index 0 (the elite) is most appealing
    picks = [S.choose_mate(rng, w, A, 20, exclude=0) for _ in range(200)]
    assert 0 not in picks
    assert np.mean(np.array(picks) == 3) > 0.95
    picks1 = [S.choose_mate(rng, w, A, 1, exclude=0) for _ in range(600)]
    assert 0.1 < np.mean(np.array(picks1) == 3) < 0.3   # k = 1 is plain roulette


def test_pareto_front():
    """Designs beaten in both scores are not on the front; ties in both stay."""
    F = np.array([3.0, 2.0, 1.0, 1.0, 3.0])
    A = np.array([1.0, 2.0, 3.0, 2.0, 1.0])
    assert S.pareto_front(F, A) == [0, 1, 2, 4]


def test_short_run_keeps_both_elites_and_is_reproducible():
    """A short run is reproducible by seed; each generation's fitness elite survives into the next
    generation, and so does the appeal elite; the final design is the appeal pick of the last one."""
    m = b.ToyBWR()
    kept = []

    def hook(gen, parents, pres, kids, kres, lineage):
        Fss, A = S.scores(pres)
        e, s = int(np.argmax(Fss)), S.appeal_pick(Fss, A)
        keys = [g.key() for g in kids]
        kept.append(parents[e].key() in keys and parents[s].key() in keys)

    o1 = S.run(seed=3, pop_size=12, n_gen=3, n_cycles=2, model=m, hook=hook)
    o2 = S.run(seed=3, pop_size=12, n_gen=3, n_cycles=2, model=m)
    assert all(kept) and len(kept) == 3
    assert o1["final"][0].key() == o2["final"][0].key()
    assert [h["best_F_ss"] for h in o1["history"]] == [h["best_F_ss"] for h in o2["history"]]
    # fitness never drops (the elite survives) and the final design is the appeal pick
    best = [h["best_F_ss"] for h in o1["history"]]
    assert all(y >= x - 1e-12 for x, y in zip(best, best[1:]))
    res = [r for _, r in o1["population"]]
    Fss, A = S.scores(res)
    assert o1["final"][1] is res[S.appeal_pick(Fss, A)]


def test_checkerboard_and_twice_burned_periphery_are_kept():
    """Every design of a short SSGA run loads, in every cycle, fresh fuel in Region 0, once-burned
    fuel in Region 1 (the central checkerboard) and twice-burned fuel in Region 2 (the periphery)."""
    m = b.ToyBWR()
    o = S.run(seed=5, pop_size=12, n_gen=2, n_cycles=2, model=m)
    lay = o["layout"]
    assert (lay.region == 2).sum() == 12 and (lay.region < 2).sum() == 16
    gs = [g for g, _ in o["population"]]
    for r in R.evaluate_population(lay, gs, n_cycles=3, keep_loadings=True):
        for ld in r["loadings"]:
            fixed = lay.fixed >= 0
            assert np.array_equal(ld["batch"][fixed], lay.fixed[fixed])
