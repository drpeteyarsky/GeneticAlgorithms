"""Tests of the asymmetric fitness GA (ssga/afga.py, docs/afga/spec.md).

Run from the repository root:   python3 -m pytest -q tests/test_afga.py
"""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import afga as A  # noqa: E402
from ssga import bwr_toy as b  # noqa: E402
from ssga import reference_ga as R  # noqa: E402


@pytest.fixture(scope="module")
def lay():
    """Layout of the 240-bundle core."""
    return R.Layout(b.ToyBWR())


def contrib_pbpr(p):
    """AFGA PBPR contribution to F with every state at PBPR p."""
    d = A.safety_parts(np.full((1, 7), p), np.array([0.01]), 0.01)
    return float(-A.W_MINUS * d["p_pbpr"][0] + A.W_PLUS_PBPR * d["r_pbpr"][0])


def contrib_sdm(s):
    """AFGA SDM contribution to F at BOC SDM s (SDM_min 0.01)."""
    d = A.safety_parts(np.full((1, 7), 1.0), np.array([s]), 0.01)
    return float(-A.W_MINUS * d["p_sdm"][0] + A.W_PLUS_SDM * d["r_sdm"][0])


def test_settings_are_the_approved_ones():
    """Weights and cutoff as approved (spec Section 4.1, Pete 2026-12-08)."""
    assert (A.W_MINUS, A.W_PLUS_PBPR, A.W_PLUS_SDM, A.X_C) == (160.0, 1.0, 0.2, 0.5)


def test_lam_hand_values_and_smooth_at_cutoff():
    """lam is ln above X_C, the tangent line below, and defined at x <= 0."""
    assert A.lam(1.0) == 0.0
    assert A.lam(2.0) == pytest.approx(math.log(2))
    assert A.lam(0.5) == pytest.approx(math.log(0.5))
    assert A.lam(0.25) == pytest.approx(math.log(0.5) - 0.5)
    assert A.lam(0.0) == pytest.approx(math.log(0.5) - 1.0)
    assert A.lam(-1.63) == pytest.approx(math.log(0.5) + (-1.63 - 0.5) / 0.5)
    h = 1e-7
    left = (A.lam(0.5) - A.lam(0.5 - h)) / h
    right = (A.lam(0.5 + h) - A.lam(0.5)) / h
    assert left == pytest.approx(2.0, rel=1e-6) and right == pytest.approx(2.0, rel=1e-5)


@pytest.mark.parametrize("p,want", [(0.80, 0.182), (0.90, 0.095), (0.95, 0.049), (0.99, 0.010), (1.00, 0.0),
                                    (1.01, -1.608), (1.05, -8.207), (1.10, -16.858), (1.30, -57.068),
                                    (1.50, -110.904)])
def test_spec_table_pbpr(p, want):
    """Table 1 of the spec, PBPR column."""
    assert contrib_pbpr(p) == pytest.approx(want, abs=6e-4)


@pytest.mark.parametrize("s,want", [(0.03, 0.220), (0.02, 0.139), (0.015, 0.081), (0.011, 0.019), (0.01, 0.0),
                                    (0.009, -16.858), (0.0075, -46.029), (0.005, -110.904), (0.0, -270.904),
                                    (-0.0163, -792.50)])
def test_spec_table_sdm(s, want):
    """Table 1 of the spec, SDM column (includes zero and negative SDM)."""
    assert contrib_sdm(s) == pytest.approx(want, abs=6e-3)


def test_first_order_match_with_reference_penalty():
    """Just over the limit, the AFGA penalty equals the reference penalty to first order."""
    for v in (1e-4, 1e-3):
        assert -contrib_pbpr(1 + v) == pytest.approx(160 * v, rel=2 * v)
        assert -contrib_sdm(0.01 * (1 - v)) == pytest.approx(160 * v, rel=2 * v)


def test_no_pbpr_reward_when_any_state_violates():
    """The PBPR reward uses the worst state: one state over the limit removes the reward."""
    ps = np.array([[0.8, 0.8, 0.8, 1.001, 0.8]])
    d = A.safety_parts(ps, np.array([0.02]), 0.01)
    assert d["r_pbpr"][0] == 0.0
    assert d["p_pbpr"][0] == pytest.approx(-math.log(0.999) / 5)
    ok = A.safety_parts(np.array([[0.8, 0.9, 0.95]]), np.array([0.02]), 0.01)
    assert ok["r_pbpr"][0] == pytest.approx(math.log(1.05)) and ok["p_pbpr"][0] == 0.0


def test_fitness_on_the_model_keeps_reference_fitness(lay):
    """On random genomes, F_ref equals the reference GA's F exactly, the reference terms are
    unchanged, F is F_AF recomputed by hand, and score_result reproduces it from the stored result."""
    rng = np.random.default_rng(3)
    gs = [R.random_genome(lay, rng) for _ in range(8)]
    ref = R.evaluate_population(lay, gs, 3)
    af = R.evaluate_population(lay, gs, 3, fitness=A.fitness_terms)
    m = lay.m
    for r0, r1 in zip(ref, af):
        assert r1["F_ref"] == r0["F"]
        for k in ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "pbpr", "sdm", "L_efpd"):
            assert r1[k] == r0[k], k
        n_lim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
        xp = 2 - np.array(r1["pbpr_states"][:n_lim])
        xs = r1["sdm"] / m.lim["SDM_min"]
        L = lambda x: math.log(x) if x >= 0.5 else math.log(0.5) + (x - 0.5) / 0.5
        lp = [L(x) for x in xp]
        F = (-100 * r1["f_k"] - 160 * np.mean([max(0, -v) for v in lp]) - 160 * max(0, -L(xs))
             + max(0, min(lp)) + 0.2 * max(0, L(xs)) + r1["f_eoc"] - 0.2 * r1["f_cost"] + 800)
        assert r1["F"] == pytest.approx(F, abs=1e-9)
        assert r1["dF"] == pytest.approx(r1["F"] - r1["F_ref"], abs=1e-12)
        assert r1["F_sel"] == max(r1["F"], R.F_FLOOR)
        assert A.score_result(m, r0)["F_AF"] == pytest.approx(r1["F"], abs=1e-9)
        assert max(r1["pbpr_states"][:n_lim]) == pytest.approx(r1["pbpr"], abs=1e-12)


def test_same_generation_zero_and_reproducible():
    """Same seed: generation 0 is identical in the AFGA and the reference GA (same best F_ref), the
    AFGA run is reproducible, and its hall of fame is ranked by F_AF."""
    kw = dict(pop_size=8, n_gen=2, n_cycles=3)
    r = R.run(seed=11, **kw)
    a = A.run(seed=11, **kw)
    a2 = A.run(seed=11, **kw)
    assert a["history"][0]["best_F_ref"] == r["history"][0]["best_F"]
    assert [h["best_F"] for h in a["history"]] == [h["best_F"] for h in a2["history"]]
    Fs = [res["F"] for _, res in a["hof"]]
    assert Fs == sorted(Fs, reverse=True)
    assert all("F_ref" in res for _, res in a["hof"])
    assert all(h["best_F"] >= hp["best_F"] - 1e-12 for hp, h in zip(a["history"], a["history"][1:]))
