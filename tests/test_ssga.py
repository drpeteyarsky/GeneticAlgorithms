import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from ssga import ALGORITHMS, PROBLEMS, run  # noqa: E402
from ssga.algorithms import _fronts  # noqa: E402
from ssga.metrics import hypervolume_2d  # noqa: E402
from ssga.operators import binary_tournament, lex_rank, polynomial_mutation, sbx  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "benchmarks"))
from analyze import a12, holm  # noqa: E402


def test_welded_beam_known_optimum():
    c, s, cv = PROBLEMS["T4"].evaluate(np.array([0.205730, 3.470489, 9.036624, 0.205730]))
    assert c[0] == pytest.approx(1.724852, rel=1e-5)
    assert cv[0] < 1e-4  # active constraints sit on the boundary to rounding


def test_t3_best_acceptable_point():
    x = np.zeros(30)
    x[0] = 0.95 ** 2
    c, s, cv = PROBLEMS["T3"].evaluate(x)
    assert c[0] == pytest.approx(0.05)
    assert s[0] == pytest.approx(PROBLEMS["T3"].s_best_acceptable)


def test_t2_ridge_and_target():
    x = np.zeros(10)
    x[0] = 3.0
    c, s, _ = PROBLEMS["T2"].evaluate(x)
    assert c[0] == pytest.approx(0) and s[0] == pytest.approx(0)
    y = np.zeros(10)
    y[1] = 3.0  # another point on the ridge: equally fit, less attractive
    c2, s2, _ = PROBLEMS["T2"].evaluate(y)
    assert c2[0] == pytest.approx(0) and s2[0] > 1


def test_operators_respect_bounds():
    rng = np.random.default_rng(0)
    lo, hi = np.zeros(5), np.ones(5)
    P = rng.random((50, 5))
    kids = polynomial_mutation(sbx(P[:25], P[25:], lo, hi, rng), lo, hi, rng, pm=1.0)
    assert kids.shape == (50, 5)
    assert np.all(kids >= lo) and np.all(kids <= hi)


def test_lex_rank_and_tournament():
    r = lex_rank(np.array([1, 0, 0]), np.array([0.0, 5.0, 1.0]))
    assert list(r) == [2, 1, 0]
    rng = np.random.default_rng(1)
    picks = binary_tournament(np.array([0, 1, 2, 3]), 4000, rng)
    counts = np.bincount(picks, minlength=4)
    assert counts[0] > counts[1] > counts[2] > counts[3]


def test_ssga_with_k1_is_the_ga():
    """With a pool of one candidate, mate choice by attractiveness reduces to the GA exactly."""
    for p in ("T1", "T4"):
        a, _, (Xa, *_) = run(PROBLEMS[p], "GA", seed=3, gens=20)
        b, _, (Xb, *_) = run(PROBLEMS[p], "SSGA", seed=3, gens=20, k=1)
        assert np.array_equal(Xa, Xb)


def test_all_algorithms_run_and_are_deterministic():
    for alg in ALGORITHMS:
        a, tr, _ = run(PROBLEMS["T2"], alg, seed=5, pop=20, gens=5)
        b, _, _ = run(PROBLEMS["T2"], alg, seed=5, pop=20, gens=5)
        assert a == b
        assert len(tr) == 2  # generation 0 and the final population


def test_elites_keep_best_fitness():
    """The best critical value never gets worse from one generation to the next."""
    _, tr, _ = run(PROBLEMS["T1"], "SSGA", seed=2, gens=60, k=8, trace_every=1)
    best = [t[1] for t in tr]
    assert all(b2 <= b1 + 1e-12 for b1, b2 in zip(best, best[1:]))


def test_ssga_improves_nice_to_have_on_t2():
    """Smoke test of the main effect: SSGA finds a more attractive point on the ridge than the GA."""
    ga = np.median([run(PROBLEMS["T2"], "GA", seed=s, gens=100)[0]["s_rel"] for s in range(5)])
    ss = np.median([run(PROBLEMS["T2"], "SSGA", seed=s, gens=100, k=4)[0]["s_rel"] for s in range(5)])
    assert ss < ga


def test_nondominated_fronts():
    c = np.array([1.0, 2.0, 3.0, 2.0, 1.0])
    s = np.array([3.0, 2.0, 1.0, 3.0, 4.0])
    cv = np.array([0, 0, 0, 0, 1.0])
    assert list(_fronts(c, s, cv)) == [0, 0, 0, 1, 2]


def test_hypervolume():
    assert hypervolume_2d([0.0], [0.0], (0, 0), (1, 1)) == pytest.approx(1.0)
    assert hypervolume_2d([0.5, 0.0], [0.0, 0.5], (0, 0), (1, 1)) == pytest.approx(0.75)
    assert hypervolume_2d([2.0], [2.0], (0, 0), (1, 1)) == 0.0


def test_stats_helpers():
    assert a12([1, 2, 3], [4, 5, 6]) == 1.0
    assert a12([1, 2], [1, 2]) == 0.5
    assert list(holm([0.01, 0.04, 0.03])) == pytest.approx([0.03, 0.06, 0.06])
