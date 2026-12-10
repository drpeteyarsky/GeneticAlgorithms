"""Tests of the SPECPGA (ssga/specpga.py): slicing with punctuated equilibrium on the CPGA.

Run from the repository root:   python3 -m pytest -q tests/test_specpga.py
"""
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import bwr_toy as b  # noqa: E402
from ssga import cpga as C  # noqa: E402
from ssga import specpga as S  # noqa: E402


@pytest.fixture(scope="module")
def cl():
    """CPGA layout of the 240-bundle core."""
    return C.CLayout(b.ToyBWR())


def test_schedule_checks():
    S.check_schedule(S.STAGES, S.DEBUTS, 75)
    S.check_schedule((("move",), ("move", "fresh"), ("move", "fresh", "dmax")), (25, 50), 75)
    for stages, debuts in [(S.STAGES, ()), (S.STAGES, (0,)), (S.STAGES, (76,)),
                           ((("fresh",), ("move", "fresh", "dmax")), (10,)),
                           ((("move",), ("move", "fresh")), (10,)),
                           ((("move",), ("move", "fresh"), ("move", "fresh", "dmax")), (30, 20))]:
        with pytest.raises(ValueError):
            S.check_schedule(stages, debuts, 75)


def test_default_genome_all_default_design(cl):
    g = C.express(cl, S.default_genome(cl, np.random.default_rng(0), "A"))
    f = g.dec["fresh"]
    assert f.any() and np.all(g.dec["design"][f] == cl.m.types.index("A"))
    assert np.all(g.u == C.DESIGN_UD["A"][0]) and np.all(g.d == C.DESIGN_UD["A"][1])   # write-back leaves them
    assert g.dmax == C.DMAX_FROZEN


def test_slice_operators_touch_only_shuffle_genes(cl):
    rng = np.random.default_rng(3)
    pop = [C.express(cl, S.default_genome(cl, rng)) for _ in range(12)]
    open_ = ("move",)
    for i in range(0, 12, 2):
        for kid in S.blend_open(rng, pop[i], pop[i + 1], open_)[:2]:
            e = C.express(cl, kid)
            assert np.all(e.u == pop[0].u) and np.all(e.d == pop[0].d) and e.dmax == C.DMAX_FROZEN
        e, (kind, _) = S.mutate_open(cl, rng, pop[i], open_)
        assert kind == "move"
        assert np.all(e.u == pop[0].u) and e.dmax == C.DMAX_FROZEN
        assert e.dec["key"] != pop[i].dec["key"]          # never-silent


def test_blend_open_full_matches_cpga_blend(cl):
    rng = np.random.default_rng(5)
    a, c = C.random_genome(cl, rng, freeze=False), C.random_genome(cl, rng, freeze=False)
    k1, k2, w = S.blend_open(np.random.default_rng(9), a, c, S.GROUPS)
    j1, j2, v = C.blend(np.random.default_rng(9), a, c, freeze=False)
    assert w == v
    for x, y in ((k1, j1), (k2, j2)):
        assert np.allclose(x.dr, y.dr) and np.allclose(x.u, y.u) and np.isclose(x.dmax, y.dmax)


def test_run_debut_keeps_elite_and_randomizes_rest(cl):
    seen = {}

    def hook(gen, old_pop, old_res, pop, res, lineage):
        if gen == 3:
            F = [r["F"] for r in old_res]
            seen["elite"] = old_pop[int(np.argmax(F))]
            seen["pop"] = pop
            seen["lineage"] = lineage

    out = S.run(seed=1, pop_size=10, n_gen=5, debuts=(3,), cl=cl, hook=hook, debut_mode="random")
    h = out["history"]
    assert [x["stage"] for x in h] == [0, 0, 0, 1, 1, 1]
    assert [x["debut"] for x in h] == [False, False, False, True, False, False]
    assert seen["pop"][0] is seen["elite"]
    assert all(lin[3] == ("debut", -1) for lin in seen["lineage"][1:])
    # newcomers carry random loading genes and a free D_max, unlike the slice's defaults
    others = seen["pop"][1:]
    assert all(not np.all(g.u == C.DESIGN_UD["A"][0]) for g in others)
    assert len({g.dmax for g in others}) > 1
    # elitism: best F never falls
    bf = [x["best_F"] for x in h]
    assert all(y >= x - 1e-12 for x, y in zip(bf, bf[1:]))
    # in the slice every individual has only design-A fresh bundles
    assert h[2]["n_B"] == 0


def test_run_is_reproducible(cl):
    a = S.run(seed=4, pop_size=6, n_gen=3, debuts=(2,), cl=cl)
    c = S.run(seed=4, pop_size=6, n_gen=3, debuts=(2,), cl=cl)
    assert [x["best_F"] for x in a["history"]] == [x["best_F"] for x in c["history"]]


def test_mutated_debut_is_never_silent_and_moves_every_gene(cl):
    rng = np.random.default_rng(7)
    elite = C.express(cl, S.default_genome(cl, rng))
    taken = set()
    for _ in range(20):
        g, nd = S.debut_genome(cl, rng, elite, S.GROUPS, "mutated", taken)
        assert g.dec["key"] != elite.dec["key"] and g.dec["key"] not in taken
        taken.add(g.dec["key"])
        # every gene got a step: nearly all unexpressed genes (which write-back does not overwrite,
        # except where an earlier express pass wrote a move that a repair then dropped) differ from
        # the elite's, and so does D_max
        mv = g.dec["dest"] < 0
        assert np.mean(g.dr[mv] != elite.dr[mv]) > 0.8 and g.dmax != elite.dmax
    out = S.run(seed=2, pop_size=8, n_gen=3, debuts=(2,), cl=cl)
    assert out["debut_mode"] == "mutated" and len(out["debut_draws"]) == 7
    assert out["history"][2]["debut"]
