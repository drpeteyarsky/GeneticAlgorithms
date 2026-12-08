"""Wiring tests (success-test S4) and determinism (S8): each parameter reaches the component it names.
Run from bundle/src:  python3 -m pytest -q gatool_tests"""
import copy
import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool.fom import make_fitness  # noqa: E402
from gatool.genomes import CPGenome, RefGenome  # noqa: E402
from gatool.loop import run_seed  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
from ssga import afga as AF  # noqa: E402
from ssga import cpga as C  # noqa: E402
from ssga import reference_ga as R  # noqa: E402
from ssga import specpga as SP  # noqa: E402
from ssga import ssga_bwr as SS  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}


@pytest.fixture(scope="module")
def models():
    """The three released cores."""
    return {n: ToyBWR(core_data_path(n)) for n in (240, 560, 764)}


def resolved(user, model):
    """Resolved and validated configuration (asserts no error)."""
    cfg, info = resolve(user)
    errors, _, _ = validate(cfg, info, model)
    assert not errors, errors
    return cfg


@pytest.fixture(scope="module")
def raw(models):
    """One evaluate_loading result of 8 random reference genomes on the 240 core (last of 2 cycles)."""
    m = models[240]
    lay = R.Layout(m)
    rng = np.random.default_rng(3)
    cap = {}

    def grab(mm, r):
        cap["r"] = r
        return R.fitness_terms(mm, r)
    R.evaluate_population(lay, [R.random_genome(lay, rng) for _ in range(8)], 2, fitness=grab)
    return m, cap["r"]


def fit(model, r, user):
    """Fitness arrays of a raw result under a user configuration."""
    cfg = resolved(user, model)
    return make_fitness(cfg["fom"], model)(model, r)


# (a) figures of merit ------------------------------------------------------------------------------
def test_fom_default_is_reference_fitness(raw):
    """With the defaults, F and F_ref equal the reference GA's fitness exactly (240 core)."""
    m, r = raw
    f = fit(m, r, {})
    ref = R.fitness_terms(m, r)
    assert np.array_equal(f["F"], ref["F"]) and np.array_equal(f["F_ref"], ref["F"])


def test_fom_af_matches_afga(raw):
    """The af token gives the AFGA's fitness (to rounding)."""
    m, r = raw
    f = fit(m, r, {"run": {"variant": "af"}})
    assert np.allclose(f["F"], AF.fitness_terms(m, r)["F"], atol=1e-9)


def test_fom_ss_matches_ssga(raw):
    """The ss token gives the SSGA's F_ss and cost-per-energy appeal (to rounding)."""
    m, r = raw
    f = fit(m, r, {"run": {"variant": "ss"}})
    ref = R.fitness_terms(m, r)
    res = [dict(F=ref["F"][i], f_cost=ref["f_cost"][i], f_eoc=ref["f_eoc"][i]) for i in range(len(f["F"]))]
    Fss, A = SS.scores(res, "cost_per_efpd")
    assert np.allclose(f["F"], Fss, atol=1e-9) and np.allclose(f["appeal"], A, atol=1e-12)


@pytest.mark.parametrize("user", [
    {"fom": {"k": {"w": 50.0}}},
    {"fom": {"eoc": {"w": 3.0}}},
    {"fom": {"cost": {"role": "off"}}},
    {"fom": {"pbpr": {"form": "asym"}}},
    {"fom": {"sdm": {"form": "asym"}}},
    {"run": {"variant": "af"}, "fom": {"sdm": {"w_plus": 0.9}}},
    {"run": {"variant": "af"}, "fom": {"pbpr": {"x_c": 0.8}}},
    {"fom": {"f0": 900.0}},
])
def test_fom_change_moves_F_not_F_ref(raw, user):
    """A weight, role or form change changes the selection fitness and leaves F_ref unchanged."""
    m, r = raw
    base = fit(m, r, {"run": {"variant": user.get("run", {}).get("variant", "ref")}})
    f = fit(m, r, user)
    assert not np.allclose(f["F"], base["F"]), user
    assert np.array_equal(f["F_ref"], base["F_ref"])


def test_fom_role_moves_term_to_appeal(raw):
    """Moving pbpr to the appeal (with ss) removes its term from F and adds it to the appeal."""
    m, r = raw
    base = fit(m, r, {"run": {"variant": "ss"}})
    f = fit(m, r, {"run": {"variant": "ss"}, "fom": {"pbpr": {"role": "appeal"}}})
    assert np.allclose(f["F"], base["F"] - base["t_pbpr"], atol=1e-9)
    assert np.allclose(f["appeal"], base["appeal"] + base["t_pbpr"], atol=1e-12)
    assert np.array_equal(f["F_ref"], base["F_ref"])
    assert np.any(base["t_pbpr"] != 0)


def test_fom_worst_state(raw):
    """states = worst takes the worst state's PBPR penalty instead of the mean."""
    m, r = raw
    f = fit(m, r, {"fom": {"pbpr": {"states": "worst"}}})
    ps = r["rpf_states"].max(axis=2)[:, :r["n_lim"]] * m.p_assy / m.lim["bundle_power_limit_MWt"]
    assert np.allclose(f["t_pbpr"], -160 * np.maximum(0, ps - 1).max(axis=1))


# (b) heuristics --------------------------------------------------------------------------------------
@pytest.mark.parametrize("core", [240, 560, 764])
@pytest.mark.parametrize("switch", ["checkerboard", "twice_burned_periphery", "no_adjacent_once"])
@pytest.mark.parametrize("variant", ["ref", "cp"])
def test_heuristic_switch(models, core, switch, variant):
    """Each heuristic switched off changes the region map (or, for no_adjacent_once, the adjacency zone)
    only where it names, and a short run gives valid loadings in every equilibrium cycle."""
    if variant == "ref" and switch == "no_adjacent_once":
        pytest.skip("no_adjacent_once is a CP-genome rule")
    m = models[core]
    on = resolved({"run": {"variant": variant, "core": core}, "ga": SHORT}, m)
    off = resolved({"run": {"variant": variant, "core": core}, "ga": SHORT, "heuristics": {switch: False}}, m)
    fa, fb = make_fitness(on["fom"], m), make_fitness(off["fom"], m)
    A = (CPGenome if variant == "cp" else RefGenome)(m, on, fa)
    B = (CPGenome if variant == "cp" else RefGenome)(m, off, fb)
    lay_a = A.cl.lay if variant == "cp" else A.lay
    lay_b = B.cl.lay if variant == "cp" else B.lay
    changed = lay_a.region != lay_b.region
    if switch == "checkerboard":
        assert set(np.flatnonzero(changed)) == set(np.flatnonzero(lay_a.region < 2))
        assert np.all(lay_b.region[changed] == 3)
    elif switch == "twice_burned_periphery":
        assert set(np.flatnonzero(changed)) == set(np.flatnonzero(lay_a.region == 2))
        assert np.all(lay_b.region[changed] == 3)
    else:
        assert not changed.any() and A.cl.adj_zone.any() and not B.cl.adj_zone.any()
    out = run_seed(off, m, 0)
    for g, _ in (out["reported"], out["fittest"]):
        rep = out["component"].report(g)[0]
        assert rep["valid"], rep["invalid_reasons"]


# (c) SPE with the fresh slice first -----------------------------------------------------------------
@pytest.mark.parametrize("frozen_move", ["shared", "zero"])
def test_spe_fresh_first(models, frozen_move):
    """An SPE schedule with the fresh slice first runs; in the slice every individual keeps one map."""
    m = models[240]
    cfg = resolved({"run": {"variant": "cp+spe"}, "ga": {"pop_size": 8, "n_gen": 4, "n_cycles": 2},
                    "spe": {"stages": [["fresh"], ["move", "fresh", "dmax"]], "debuts": [3],
                            "frozen_move": frozen_move}}, m)
    comp = CPGenome(m, cfg, make_fitness(cfg["fom"], m), cfg["spe"])
    pop = comp.init_population(np.random.default_rng(0), 8, ("fresh",))
    assert len({g.dec["dest"].tobytes() for g in pop}) == 1
    assert len({g.dec["design"].tobytes() for g in pop}) > 1
    out = run_seed(cfg, m, 0)
    assert [h["stage"] for h in out["history"]] == [0, 0, 0, 1, 1]
    assert out["component"].report(out["reported"][0])[0]["valid"]


# (d) ss.top_k_elite and ss.top_k_final act separately ---------------------------------------------
def test_top_k_separate(models):
    """top_k_elite = 1 makes the appeal elite the fitness elite in every generation without changing how
    the final design is picked; top_k_final = 1 reports the fittest design of the final generation."""
    m = models[240]
    base = {"run": {"variant": "ss"}, "ga": {"pop_size": 12, "n_gen": 4, "n_cycles": 2}}
    a = run_seed(resolved(dict(base, ss={"top_k_elite": 1, "top_k_final": 10}), m), m, 1)
    assert all(h["app_F"] == h["best_F"] for h in a["history"])
    b = run_seed(resolved(dict(base, ss={"top_k_elite": 10, "top_k_final": 1}), m), m, 1)
    assert any(h["app_F"] != h["best_F"] for h in b["history"])
    assert b["reported"][1]["F"] == b["history"][-1]["best_F"]
    c = run_seed(resolved(dict(base, ss={"top_k_elite": 10, "top_k_final": 10}), m), m, 1)
    assert [h["best_F"] for h in b["history"]] == [h["best_F"] for h in c["history"]]   # same loop
    assert c["reported"][1]["appeal"] >= b["reported"][1]["appeal"]


# (e) default seeds ----------------------------------------------------------------------------------
def test_default_seeds():
    """The default seed list is 10 seeds, 0 to 9."""
    cfg, _ = resolve({})
    assert cfg["run"]["seeds"] == list(range(10))


# presets reproduce the modules' runs exactly (short configuration) ----------------------------------
def test_presets_reproduce_modules(models):
    """Each preset draws the same random numbers as its module, so short runs give the same designs."""
    m = models[240]
    kw = dict(pop_size=10, n_gen=5, n_cycles=3)
    g = lambda u: run_seed(resolved(dict(u, ga=kw), m), m, 2)   # noqa: E731
    o, x = R.run(2, model=m, **kw), g({"preset": "reference"})
    assert o["best"][1]["F"] == x["reported"][1]["F_ref"]
    o, x = C.run(2, model=m, **kw), g({"preset": "cpga"})
    assert o["best"][1]["F"] == x["reported"][1]["F_ref"]
    o, x = AF.run(2, model=m, **kw), g({"preset": "afga"})
    assert o["best"][1]["F_ref"] == x["reported"][1]["F_ref"]
    o, x = SS.run(2, model=m, **kw), g({"preset": "ssga"})
    assert o["final"][1]["F"] == x["reported"][1]["F_ref"]
    o = SP.run(2, model=m, debuts=(2,), **kw)
    x = run_seed(resolved({"preset": "specpga", "ga": kw, "spe": {"debuts": [2]}}, m), m, 2)
    assert o["best"][1]["F"] == x["reported"][1]["F_ref"]


# determinism: 1 and 4 workers ------------------------------------------------------------------------
def test_workers_same_result(tmp_path):
    """The same seed gives the same run file with 1 and 4 workers (S8)."""
    recs = {}
    for w in (1, 4):
        out = tmp_path / f"w{w}"
        gatool.run(gatool.config(variant="cp+ss+spe", seeds=[0, 1, 2, 3], ga=dict(SHORT, n_gen=4),
                                 spe={"debuts": [2]}, run={"workers": w, "out": str(out)}))
        recs[w] = {}
        for s in range(4):
            d = json.loads((out / f"run_seed{s}.json").read_text())
            d.pop("time_s")
            d["config"]["run"].pop("workers")     # differ by construction
            d["config"]["run"].pop("out")
            recs[w][s] = d
    assert recs[1] == recs[4]
