"""Selection tests for the reference genome (technical spec Section 9, test 8a; M4.2a).

What is checked, on toybwr 2.1.0 (skipped with a message on a toybwr without a fresh-type selection):
* ``ref``, ``af``, ``ss`` and ``af+ss`` run the short configuration under a Gd-only and a mixed selection
  on each core: the regions equal the default model's, every fresh bundle of every cycle is of a selected
  type, the design is valid, the counts are per fresh type of the problem, and the identifier has the
  selection part;
* an explicit ``["A", "B"]`` is a selection (selection part, the data file's full fresh count, 7 steps);
* the depletion window follows the selection: 11 steps (1076.09 EFPD) on a library selection, 7 steps
  (684.78 EFPD) on the default problem and on ``["A", "B"]`` (``fom.window``);
* the one-type rule (R9): every fresh-type gene is 0, and a drawn move 0 is drawn again among moves 1 to 5;
* the default problem's draws are unchanged by the new Layout arguments.
Run from the repository root:  python3 -m pytest -q tests/gatool/test_selection.py
"""
import inspect
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from gatool import fom  # noqa: E402
from gatool.fuel import build_models, fresh_types_in_file_order  # noqa: E402
from gatool.genomes import check_ref  # noqa: E402
from gatool.loop import run_seed  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
from ssga import reference_ga as R  # noqa: E402
from toybwr import ToyBWR  # noqa: E402

if "fresh_types" not in inspect.signature(ToyBWR.__init__).parameters:
    pytest.skip("this toybwr has no fresh-type selection (toybwr 2.1.0 or later needed)", allow_module_level=True)

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
GD_ONLY = ["E45G4", "E46G6", "E47G8"]              # library types with Gd rods only
MIXED = ["A", "E44G0", "E48G4"]                    # a default type, a library type without Gd, one with Gd


def resolved(user):
    """Resolved and validated configuration (asserts no error) and the models (m, m0)."""
    cfg, info = resolve(user)
    errors, _, m = validate(cfg, info)
    assert not errors, errors
    return cfg, build_models(cfg)


@pytest.mark.parametrize("core", [240, 560, 764])
@pytest.mark.parametrize("sel", [GD_ONLY, MIXED], ids=["gd_only", "mixed"])
def test_reference_genome_under_selection(core, sel):
    """ref, af, ss and af+ss under a selection: regions from the default model, fresh fuel of selected types
    only, valid designs, counts per fresh type, identifier with the selection part, 11-step window."""
    want = [t for t in ToyBWR().data["fuel_types"] if t in sel]            # data-file order
    for variant in ("ref", "af", "ss", "af+ss"):
        user = {"run": {"variant": variant, "core": core}, "ga": SHORT, "fuel": {"fresh_types": sel}}
        if "ss" in variant:
            user["ss"] = {"top_k_elite": 3, "top_k_final": 3}
        cfg, (m, m0) = resolved(user)
        assert m is not m0 and ".types." in m.version and ".types." not in m0.version
        assert cfg["fuel"]["fresh"] == want
        assert m.n_steps == 11 and fom.window(m) == pytest.approx(1076.087, abs=1e-3)
        out = run_seed(cfg, m, 0, model0=m0)
        comp = out["component"]
        assert np.array_equal(comp.lay.region, R.Layout(m0).region)          # regions of the default model
        assert comp.fresh == want and [m.types[i] for i in comp.lay.fresh_idx] == want
        for g, r in (out["reported"], out["fittest"]):
            rep, res = comp.report(g)
            assert rep["valid"] and not check_ref(comp.lay, res["loadings"]), rep["invalid_reasons"]
            for ld in res["loadings"]:
                assert {m.types[t] for t in ld["type"][ld["batch"] == 0]} <= set(sel)
            assert len(r["n_fresh_by_type"]) == len(want) and sum(r["n_fresh_by_type"]) == r["n_fresh"]


def test_explicit_a_b_is_a_selection():
    """An explicit ["A", "B"] is a selection: selection part in the identifier, the data file's full fresh
    count of each type (twice the default problem's), and the data file's 7-step window."""
    cfg, (m, m0) = resolved({"fuel": {"fresh_types": ["A", "B"]}})
    assert m.version != m0.version and ".types." in m.version
    assert (m.cand_batch == "fresh").sum() == 2 * (m0.cand_batch == "fresh").sum()
    assert m.n_steps == m0.n_steps == 7
    assert fom.window(m) == fom.window(m0) == pytest.approx(684.783, abs=1e-3)
    assert cfg["fuel"]["fresh"] == ["A", "B"]


def test_one_type_rule():
    """R9, reference genome: with one fresh type every fresh-type gene is 0 and kept by crossover; a drawn
    move 0 is replaced by one more draw among moves 1 to 5 (and with two types the draw is not changed)."""
    m = ToyBWR(fresh_types=["E46G4"])
    m0 = ToyBWR()
    lay = R.Layout(m, region_model=m0, fresh_types=fresh_types_in_file_order(m))
    assert lay.n_types == 1
    rng = np.random.default_rng(0)
    pop = [R.random_genome(lay, rng) for _ in range(6)]
    assert all((g.ftype == 0).all() for g in pop)
    kids = R.crossover(lay, rng, pop[0], pop[1])
    assert all((k.ftype == 0).all() for k in kids)
    seen = set()
    for seed in range(200):
        g, move = R.mutate(lay, np.random.default_rng(seed), pop[0])
        ref = np.random.default_rng(seed)          # the same stream, drawn by hand
        first = int(ref.integers(6))
        assert move == (1 + int(ref.integers(5)) if first == 0 else first)
        assert move != 0 and (g.ftype == 0).all()
        seen.add((first == 0, move))
    assert {mv for redrawn, mv in seen if redrawn} and {mv for _, mv in seen} == {1, 2, 3, 4, 5}


def test_default_problem_draws_unchanged():
    """The default problem: the fresh types of the problem are m.types in the same order, so a Layout built
    with them and with the default model as region model draws and evaluates exactly as the plain Layout."""
    m = ToyBWR()
    assert fresh_types_in_file_order(m) == m.types == ["A", "B"]
    a, b = R.Layout(m), R.Layout(m, region_model=m, fresh_types=fresh_types_in_file_order(m))
    ra, rb = np.random.default_rng(5), np.random.default_rng(5)
    ga = [R.random_genome(a, ra) for _ in range(4)]
    gb = [R.random_genome(b, rb) for _ in range(4)]
    for _ in range(20):
        ga.append(R.mutate(a, ra, ga[-1])[0])
        gb.append(R.mutate(b, rb, gb[-1])[0])
    assert [g.key() for g in ga] == [g.key() for g in gb]
    assert R.evaluate_population(a, ga[-4:], 2) == R.evaluate_population(b, gb[-4:], 2)
