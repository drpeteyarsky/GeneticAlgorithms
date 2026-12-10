"""Fresh-gene tests (technical spec Section 9, test 9b, M4.2b), with the M4.2b part of the validation test
(test 1: E12 (a), E4 with one pickable type, W6, W1 for the loading gene; E17, W7 and E12 (b) are in
test_fuel.py) and the CP-genome selection test (test 8b).

Rules checked (Section 3.2): R7 the gene in use and the pinned old gene; R9 one pickable fresh type (no fresh
mutation, the debut keeps its draws, E4); R10 the snap and the never-silent step with the tie rule; R11 and
R12 the gene record and the genome's ``fresh`` record in the run file; R13 the bounds and the even
first-generation draw in its random-number form (decision #17, F-0086); R14 identical gene values (W6, the
pickable frozen-design default, F-0065).  The tests run on the repo's toybwr; those that need a fresh-type
selection or the released files' loadings skip with a message on an older toybwr.
Run from the repository root:  python3 -m pytest -q tests/gatool/test_genes.py
"""
import inspect
import json
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
import gatool  # noqa: E402
from gatool import fuel as FUEL  # noqa: E402
from gatool import settings as K  # noqa: E402
from gatool.fom import make_fitness  # noqa: E402
from gatool.fuel import build_models  # noqa: E402
from gatool.genomes import CPGenome  # noqa: E402
from gatool.loop import run_seed  # noqa: E402
from gatool.settings import resolve, validate  # noqa: E402
from ssga import cpga as C  # noqa: E402
from ssga import specpga as S  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SHORT = {"pop_size": 10, "n_gen": 3, "n_cycles": 2}
HAS_SELECTION = "fresh_types" in inspect.signature(ToyBWR.__init__).parameters
HAS_LOADINGS = all(k in r for r in json.load(open(core_data_path(240)))["fuel_types"].values()
                   for k in FUEL.LOADING_KEYS)
needs_220 = pytest.mark.skipif(not (HAS_SELECTION and HAS_LOADINGS),
                               reason="needs a toybwr whose released files carry loadings (2.2.0 or later)")
GD_ONLY = ["E45G4", "E46G6", "E47G8"]              # the selections of test 8a
MIXED = ["A", "E44G0", "E48G4"]
CP_COMBOS = [n for n, ok, _ in K.all_combinations() if ok and "cp" in n.split("+")]


def resolved(user, model=None):
    """(cfg, warnings) of a user configuration after validate (asserts no error)."""
    cfg, info = resolve(user)
    errors, warns, _ = validate(cfg, info, model)
    assert not errors, errors
    return cfg, warns


def component(cfg, spe=None):
    """The CPGenome of a validated configuration, on its models (m, m0)."""
    m, m0 = build_models(cfg)
    return CPGenome(m, cfg, make_fitness(cfg["fom"], m, m0), spe, m0)


def short(variant, **sections):
    """A short-configuration user dict (SPE debut at generation 2)."""
    user = {"run": {"variant": variant}, "ga": dict(SHORT)}
    if "spe" in variant:
        user["spe"] = {"debuts": [2]}
    for k, v in sections.items():
        user.setdefault(k, {}).update(v)
    return user


# R7, R11, R13: the gene in use, its record and its bounds -----------------------------------------------
@needs_220
def test_loading_gene_record_and_library_bounds():
    """R7, R11, R13: the default cp gene is the loading gene, recorded with kind, names, design, bounds and
    unpickable only (no third gene value, no draw key, F-0086 item 4); its bounds are the data file's
    minimum and maximum over every type, the same under two different selections and on the default
    problem."""
    ft = json.load(open(core_data_path(240)))["fuel_types"]
    want = [[min(r[k] for r in ft.values()), max(r[k] for r in ft.values())] for k in FUEL.LOADING_KEYS]
    bounds = []
    for sel in (None, GD_ONLY, MIXED):
        cfg, _ = resolved(short("cp", fuel={"fresh_types": sel} if sel else {}))
        gene = cfg["fuel"]["gene"]
        assert set(gene) == {"kind", "names", "design", "bounds", "unpickable"}
        assert gene["kind"] == "loading" and gene["names"] == list(FUEL.LOADING_KEYS)
        assert gene["design"] == {t: [ft[t][k] for k in FUEL.LOADING_KEYS] for t in cfg["fuel"]["fresh"]}
        bounds.append(gene["bounds"])
    assert bounds == [want] * 3
    cfg, info = resolve(short("cp", cp={"fresh_gene": "loading_even"}))
    assert [c for c, _ in validate(cfg, info)[0]] == ["E7"]


def test_old_gene_pinned_on_file_with_gd2o3():
    """R7, R13 (F-0054): the old gene reads exactly (enrichment_wt_pct, n_gd_rods), with revision 2's
    values and bounds, whatever else the records carry (toybwr 2.2.0 gives A and B a gd2o3_wt_pct); the
    cpga preset uses it and its layout draws uniformly (no even draw)."""
    ft = json.load(open(core_data_path(240)))["fuel_types"]
    cfg, _ = resolved({"preset": "cpga", "ga": SHORT})
    gene = cfg["fuel"]["gene"]
    assert gene["kind"] == "enrichment_gd" and tuple(gene["names"]) == FUEL.OLD_GENE
    assert gene["design"] == {"A": [4.2, 8.0], "B": [3.6, 5.0]} and gene["bounds"] == [[3.6, 4.2], [5.0, 8.0]]
    assert gene["unpickable"] == {}
    if HAS_LOADINGS:
        assert ft["A"]["gd2o3_wt_pct"] == 5.0 and ft["B"]["gd2o3_wt_pct"] == 3.75
    cl = component(cfg).cl
    assert cl.draw_idx is None and cl.u_b == C.U_B and cl.d_b == C.D_B
    assert np.array_equal(cl.design_ud, np.array([C.DESIGN_UD["A"], C.DESIGN_UD["B"]]))


# R13 [D17]: the even first-generation draw ------------------------------------------------------------
@needs_220
def test_even_draw_counts_and_values():
    """R13 items 2 (F-0086): over many drawn genes each pickable fresh type is drawn about equally often
    (within 4 standard deviations of the binomial count), every gene starts exactly on its type's loadings,
    and a W6-unpickable type is never drawn."""
    sel = ["E45G4", "E46G4", "E46G6", "E47G8"]
    same = {k: json.load(open(core_data_path(240)))["fuel_types"]["E45G4"][k] for k in FUEL.LOADING_KEYS}
    cfg, warns = resolved(short("cp", fuel={"fresh_types": sel, "E46G4": same}))
    assert "W6" in [c for c, _ in warns] and cfg["fuel"]["gene"]["unpickable"] == {"E46G4": "E45G4"}
    cl = component(cfg).cl
    n = 30000
    u, d = C.fresh_draw(cl, np.random.default_rng(1), n)
    pairs = {tuple(v): t for t, v in cfg["fuel"]["gene"]["design"].items() if t != "E46G4"}
    got = [pairs[(a, b)] for a, b in zip(u, d)]          # KeyError if a gene is not on a pickable type's values
    counts = {t: got.count(t) for t in ("E45G4", "E46G6", "E47G8")}
    sd = np.sqrt(n * (1 / 3) * (2 / 3))
    assert all(abs(c - n / 3) < 4 * sd for c in counts.values()), counts
    assert sum(counts.values()) == n


@needs_220
@pytest.mark.parametrize("sel", [None, GD_ONLY, ["E46G6"]], ids=["default", "selection", "one_type"])
def test_even_draw_keeps_the_random_stream(sel):
    """R13 item 3 (F-0086): the even draw takes the same random numbers as revision 2's two uniform draws,
    so a generator's next numbers are the same after either, on the default problem, a selection and a
    one-pickable problem (M3.5b's Cell 3 check)."""
    cfg, _ = resolved(short("cp", fuel={"fresh_types": sel} if sel else {}))
    cl = component(cfg).cl
    assert cl.draw_idx is not None
    a, b = np.random.default_rng(9), np.random.default_rng(9)
    C.fresh_draw(cl, a, cl.n)
    b.uniform(*cl.u_b, cl.n), b.uniform(*cl.d_b, cl.n)
    assert np.array_equal(a.random(50), b.random(50))


@needs_220
def test_even_draw_where_it_applies(monkeypatch):
    """R13 item 1 (F-0086): the even draw gives generation 0 without spe, generation 0 of an SPE schedule
    whose first stage opens fresh, and the random debut's newcomers; the mutated debut and closed fresh
    genes draw nothing from it.  Every drawn gene holds a pickable type's two loadings."""
    calls = []
    real = C.fresh_draw

    def spy(cl, rng, n):
        calls.append(n)
        return real(cl, rng, n)
    monkeypatch.setattr(C, "fresh_draw", spy)
    rng = np.random.default_rng(0)
    cfg, _ = resolved(short("cp"))
    comp = component(cfg)
    designs = {tuple(v) for v in cfg["fuel"]["gene"]["design"].values()}
    pop = comp.init_population(rng, 6, ("move", "fresh"))
    assert len(calls) == 6 and all((a, b) in designs for g in pop for a, b in zip(g.u, g.d))
    cfg, _ = resolved(short("cp+spe", spe={"stages": [["fresh"], ["move", "fresh", "dmax"]]}))
    comp = component(cfg, cfg["spe"])
    calls.clear()
    pop = comp.init_population(rng, 4, ("fresh",))
    assert len(calls) == 4 and all((a, b) in designs for g in pop for a, b in zip(g.u, g.d))
    calls.clear()
    g, _ = comp.debut(rng, pop[0], ("move", "fresh", "dmax"), set(), "random")
    assert len(calls) == 1 and all((a, b) in designs for a, b in zip(g.u, g.d))
    calls.clear()
    comp.debut(rng, pop[0], ("move", "fresh", "dmax"), set(), "mutated")
    cfg, _ = resolved(short("cp+spe"))                   # first stage opens move only: fresh genes closed
    comp = component(cfg, cfg["spe"])
    comp.init_population(rng, 4, ("move",))
    assert calls == []


def test_old_gene_draws_uniformly():
    """R13: the old gene keeps revision 2's two uniform draws (the module's random_genome on the same
    stream)."""
    cfg, _ = resolved({"preset": "cpga", "ga": SHORT})
    cl = component(cfg).cl
    g1 = C.random_genome(cl, np.random.default_rng(4))
    r = np.random.default_rng(4)
    r.uniform(-cl.dr_init, cl.dr_init, cl.n), r.uniform(*C.DTH_B, cl.n)
    assert np.array_equal(g1.u, r.uniform(*C.U_B, cl.n)) and np.array_equal(g1.d, r.uniform(*C.D_B, cl.n))


# R10: snap and never-silent step, three-type ties --------------------------------------------------------
@pytest.fixture(scope="module")
def tri():
    """Models of the selection [A, B, E42G2] (costs 1.3, 1.1, 1.3 M$) and the default model."""
    if not HAS_SELECTION:
        pytest.skip("this toybwr has no fresh-type selection")
    return ToyBWR(fresh_types=["A", "B", "E42G2"]), ToyBWR()


def layout(tri, design):
    """A CLayout over [A, B, E42G2] with the given design and bounds [0, 4] in both values (so scaled values
    are exact binary fractions and ties are exact)."""
    m, m0 = tri
    return C.CLayout(m, design=design, bounds=((0.0, 4.0), (0.0, 4.0)), fresh_types=["A", "B", "E42G2"],
                     ref_model=m0)


def test_snap_ties(tri):
    """R10: the snap picks the smallest (squared scaled distance, cost, data-file index), exactly: a tie goes
    to the cheaper type even if later in the file, an equal-cost tie to the earlier; a point off the tie
    by 1e-12 goes to the nearer type; each type's own values snap to it."""
    cl = layout(tri, {"A": (0.0, 0.0), "B": (2.0, 0.0), "E42G2": (4.0, 0.0)})
    assert C.snap_design(cl, 1.0, 0.0) == 1                    # A against B: B is cheaper
    assert C.snap_design(cl, 3.0, 0.0) == 1                    # B against E42G2: B is cheaper
    assert C.snap_design(cl, 1.0 - 1e-12, 0.0) == 0
    cl = layout(tri, {"A": (0.0, 0.0), "E42G2": (2.0, 0.0), "B": (4.0, 0.0)})
    assert C.snap_design(cl, 1.0, 0.0) == 0                    # A against E42G2, equal cost: A is earlier
    assert C.snap_design(cl, 1.0 + 1e-12, 0.0) == 2
    assert [int(C.snap_design(cl, *cl.design_ud[j])) for j in range(3)] == [0, 1, 2]
    assert list(C.snap_design(cl, np.array([1.0, 3.5]), np.array([0.0, 0.0]))) == [0, 1]


def step(cl, cur):
    """The never-silent step's choice for a fresh location of type index ``cur`` (fresh_types order)."""
    g = C.Genome(np.zeros(cl.n), np.zeros(cl.n), np.full(cl.n, cl.design_ud[cur, 0]), np.full(cl.n, cl.design_ud[cur, 1]),
                 2.0)
    g.dec = {"design": np.full(cl.n, cur)}
    h = C._step(cl, np.random.default_rng(0), g, "fresh", 0)
    return int(C.snap_design(cl, h.u[0], h.d[0])), (h.u[0], h.d[0])


def test_step_ties_and_same_values(tri):
    """R10: the step goes to the nearest other type whose values differ from the current type's, with the
    snap's tie rule; a type with the current type's values is never its target."""
    cl = layout(tri, {"A": (0.0, 0.0), "B": (4.0, 0.0), "E42G2": (2.0, 0.0)})
    assert step(cl, 2)[0] == 1                                 # from E42G2: A and B tie, B is cheaper
    cl = layout(tri, {"A": (0.0, 0.0), "E42G2": (4.0, 0.0), "B": (2.0, 0.0)})
    assert step(cl, 1)[0] == 0                                 # from B: A and E42G2 tie at equal cost, A earlier
    cl = layout(tri, {"A": (0.0, 0.0), "B": (0.0, 0.0), "E42G2": (4.0, 4.0)})
    assert step(cl, 0)[1] == (4.0, 4.0)                        # B has A's values: the step skips it


# R9, R14: one pickable type, identical values, the frozen design ------------------------------------------
@needs_220
def test_one_type_keeps_genes_and_skips_fresh_mutation():
    """R9: with one fresh type the genes are drawn, crossed and recorded, the fresh parts leave mutation
    (never-silent and Gaussian, and the SPE stage's open parts), and a short run completes with every fresh
    location of that type; an SPE first stage that opens only fresh is E4."""
    cfg, _ = resolved(short("cp", fuel={"fresh_types": ["E46G6"]}))
    comp = component(cfg)
    assert comp.cl.one_pickable
    g = comp.init_population(np.random.default_rng(0), 1, ("move", "fresh"))[0]
    assert all(k == "move" for k, _ in C.mutable_parts(comp.cl, g))
    assert all(k == "move" for k, _ in S.open_parts(comp.cl, g, ("move", "fresh", "dmax")) if k != "dmax")
    out = run_seed(cfg, *build_models(cfg)[:1], 0, model0=build_models(cfg)[1])
    rep = out["component"].report(out["reported"][0])[0]
    assert rep["valid"] and set(rep["map"]["design_type"]) <= {"E46G6", None}
    assert set(rep["genome"]["fresh"]) == set(FUEL.LOADING_KEYS)
    cfg, info = resolve(short("cp+spe", fuel={"fresh_types": ["E46G6"]},
                              spe={"stages": [["fresh"], ["move", "fresh", "dmax"]]}))
    e, _, _ = validate(cfg, info)
    assert [c for c, _ in e] == ["E4"] and "one pickable" in e[0][1]


@needs_220
def test_mutated_debut_keeps_its_draws_with_one_type():
    """R9 (F-0065 item 1): with one pickable type the mutated debut still draws the fresh genes' steps, so
    one debut draw takes the same random numbers as on a problem with two pickable types."""
    nxt = []
    for sel in (["E46G6"], ["E45G4", "E46G6"]):
        cfg, _ = resolved(short("cp+spe", fuel={"fresh_types": sel}))
        comp = component(cfg, cfg["spe"])
        comp.cl.mut_draws = 1                       # one draw, whatever the loading
        elite = comp.init_population(np.random.default_rng(0), 1, ("move",))[0]
        rng = np.random.default_rng(3)
        S.debut_genome(comp.cl, rng, elite, ("move", "fresh", "dmax"), "mutated")
        nxt.append(rng.random(5))
    assert np.array_equal(*nxt)


@needs_220
def test_w6_identical_values_and_frozen_design():
    """R14 (F-0065 item 2): two fresh types with the same loadings give one W6 that names the unpickable
    type and the pick; the run completes and never loads the unpickable type; the default frozen design is
    the first pickable type; a named unpickable frozen design is named in W6."""
    ft = json.load(open(core_data_path(240)))["fuel_types"]
    sel = ["E45G4", "E46G6", "E47G8"]
    same = {k: ft["E46G6"][k] for k in FUEL.LOADING_KEYS}           # E45G4 gets E46G6's loadings
    pick = min(("E45G4", "E46G6"), key=lambda t: (ft[t]["cost_Musd"], list(ft).index(t)))
    hidden = "E46G6" if pick == "E45G4" else "E45G4"
    cfg, warns = resolved(short("cp+spe", fuel={"fresh_types": sel, "E45G4": same}))
    w6 = [m for c, m in warns if c == "W6"]
    assert len(w6) == 1 and f"['{hidden}']" in w6[0] and pick in w6[0] and "frozen" not in w6[0]
    assert cfg["fuel"]["gene"]["unpickable"] == {hidden: pick}
    assert cfg["spe"]["frozen_design"] == FUEL.pickable(cfg["fuel"])[0] != hidden
    m, m0 = build_models(cfg)
    out = run_seed(cfg, m, 0, model0=m0)
    rep = out["component"].report(out["reported"][0])[0]
    assert rep["valid"] and hidden not in rep["map"]["design_type"]
    cfg, warns = resolved(short("cp+spe", fuel={"fresh_types": sel, "E45G4": same}, spe={"frozen_design": hidden}))
    w6 = [m for c, m in warns if c == "W6"]
    assert len(w6) == 1 and f"spe.frozen_design = '{hidden}'" in w6[0] and f"load {pick} instead" in w6[0]


# Test 1, M4.2b part: E12 (a) and W1 for the loading gene -----------------------------------------------
def test_e12a_old_gene_missing_value():
    """E12 (a), old gene: a fresh type of the problem without its two values is refused, naming the type;
    the table fills it.  The data file is the synthetic three-type file in toybwr 2.0.0's format (no
    descriptors in its records), with the table's default A row removed."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bwr_toy_data_3types.json")
    cfg, info = resolve({"run": {"data": p, "variant": "cp"}, "cp": {"fresh_gene": "enrichment_gd"}})
    del cfg["fuel"]["A"]                                # the table's default row would fill A
    e, _, _ = validate(cfg, info)
    assert [c for c, _ in e] == ["E12"] and "(a)" in e[0][1] and "['A']" in e[0][1]
    resolved({"run": {"data": p, "variant": "cp"}, "cp": {"fresh_gene": "enrichment_gd"}})


def test_w1_and_verified_follow_the_gene(monkeypatch):
    """Technical Section 8, item 4 [D17]: on an identifier in VERIFIED_240_IDS, the cpga preset has stored
    results (no W1); a cp run with the loading gene has none (W1); the preset with the loading gene warns
    W3 and W1; verified_240 says the same."""
    m = ToyBWR()
    monkeypatch.setattr(K, "VERIFIED_240_IDS", {m.version: frozenset(K.VERIFIED_240)})
    codes = lambda u: [c for c, _ in validate(*resolve(u), m)[1]]    # noqa: E731
    assert codes({"preset": "cpga"}) == [] and codes({"preset": "specpga"}) == []
    assert codes({"run": {"variant": "cp"}}) == ["W1"]
    assert codes({"preset": "cpga", "cp": {"fresh_gene": "loading"}}) == ["W1", "W3"]
    assert codes({"run": {"variant": "cp"}, "cp": {"fresh_gene": "enrichment_gd"}}) == ["W3"]
    assert K.verified_240("cp", m.version, "enrichment_gd") and not K.verified_240("cp", m.version, "loading")
    assert K.verified_240("ref", m.version, "loading")


# R12: the run file -------------------------------------------------------------------------------------
def test_genome_record_in_run_file(tmp_path):
    """R11, R12: a cp run file records fuel.gene and writes the genome's fresh part as ``fresh`` under the
    gene's two names (no ``u``, ``d``) in the reported and fittest designs and in every hall-of-fame member
    (F-0125), and the map names each fresh location's type."""
    out = tmp_path / "o"
    gatool.run(gatool.config(variant="cp", seeds=[0], ga=SHORT, run={"out": str(out)}))
    rec = json.loads((out / "run_seed0.json").read_text())
    gene = rec["config"]["fuel"]["gene"]
    for d in (rec["reported"], rec["fittest"]):
        g = d["genome"]
        assert set(g) == {"dr", "dth", "fresh", "dmax"} and list(g["fresh"]) == gene["names"]
        assert all(len(v) == len(g["dr"]) for v in g["fresh"].values())
        fresh = rec["config"]["fuel"]["fresh"]
        assert [fresh[j] if j >= 0 else None for j in d["map"]["design"]] == d["map"]["design_type"]
        assert sum(t is not None for t in d["map"]["design_type"]) == d["n_fresh"]
    assert rec["hof"] and rec["hof"][0]["genome"] == rec["fittest"]["genome"]
    for h in rec["hof"]:
        g = h["genome"]
        assert set(g) == {"dr", "dth", "fresh", "dmax"} and list(g["fresh"]) == gene["names"]
        assert all(len(v) == len(g["dr"]) for v in g["fresh"].values())


# Test 8b: the CP genome under a selection ---------------------------------------------------------------
@needs_220
@pytest.mark.parametrize("core", [240, 560, 764])
@pytest.mark.parametrize("sel", [GD_ONLY, MIXED], ids=["gd_only", "mixed"])
def test_cp_genome_under_selection(core, sel):
    """Test 8b: every valid cp combination runs the short configuration under a selection with the loading
    gene; the reference state equals the default model's; every fresh bundle of every cycle is of a
    selected type; the counts are per fresh type; cycle 1 depletes on the default model (8 states) and
    later cycles on the selection's model (12 states)."""
    ref = None
    for variant in CP_COMBOS:
        cfg, _ = resolved(dict(short(variant, fuel={"fresh_types": sel}), run={"variant": variant, "core": core}))
        m, m0 = build_models(cfg)
        assert m0.n_steps + 1 == 8 and m.n_steps + 1 == 12 and cfg["fuel"]["gene"]["kind"] == "loading"
        out = run_seed(cfg, m, 0, model0=m0)
        comp = out["component"]
        ref = ref or C.CLayout(m0)                       # the default model's reference state
        assert np.array_equal(comp.cl.ref_E_eoc, ref.ref_E_eoc) and np.array_equal(comp.cl.ref_age, ref.ref_age)
        assert [m.types[i] for i in comp.cl.ref_type] == [m0.types[i] for i in ref.ref_type]
        for g, _ in (out["reported"], out["fittest"]):
            rep, res = comp.report(g)
            assert rep["valid"], (variant, rep["invalid_reasons"])
            assert {m.types[t] for ld in res["loadings"] for t in ld["type"][ld["fresh"]]} <= set(sel)
            assert len(res["n_fresh_by_type"]) == len(sel) and sum(res["n_fresh_by_type"]) == res["n_fresh"]
