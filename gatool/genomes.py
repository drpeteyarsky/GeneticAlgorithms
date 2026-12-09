"""Genome components of gatool: the reference genome and the CP genome, as plug-ins for the loop.

Each component wraps the existing module's code (``ssga.reference_ga``, ``ssga.cpga``,
``ssga.specpga``) and offers the same small interface to the generation loop:

    init_population(rng, pop_size, open_)  first generation for the open gene groups of stage 0
    crossover(rng, ga, gb, open_)          two children (open_ is ignored by the reference genome)
    mutate(rng, g, open_)                  (mutated child, move label)
    debut(rng, parent, open_, taken)       one SPE newcomer (CP only)
    key(g)                                 hall-of-fame / cache key
    evaluate(pop)                          result dicts (cached)
    report(g)                              (genome dict, last-cycle loading map and a validity check,
                                           the design's result evaluated alone)

``check_ref`` and ``check_cp`` are the loading-validity checkers (technical spec Section 3.4): they
check every equilibrium cycle of a design against the decoder's rules and return the reasons it
breaks them (an empty list for a valid design).
"""
import numpy as np

from ssga import cpga as C
from ssga import reference_ga as R
from ssga import specpga as S

from .fuel import fresh_types_in_file_order, pickable

ALL_GROUPS = ("move", "fresh", "dmax")


class RefGenome:
    """The reference GA's four-part genome (spec Table 7), with the heuristic switches."""

    name = "ref"

    def __init__(self, model, cfg, fitness, model0=None):
        """Build the layout and the cached evaluator.

        Args:
            model: the model of the problem (every evaluation).
            cfg: the validated configuration (heuristic switches, ga.n_cycles, ref.relax).
            fitness: the fitness callable (``fom.make_fitness``).
            model0: the default model, whose reference pattern gives the regions (needed under a
                fresh-type selection); None means ``model``.

        The fresh-type genes range over the fresh types of the problem in data-file order
        (``fuel.fresh_types_in_file_order``; technical Section 3.9), recorded in ``self.fresh``.
        Raises ValueError from ``reference_ga.Layout`` (validate reports these as E8 first)."""
        h = cfg["heuristics"]
        self.fresh = fresh_types_in_file_order(model)
        self.lay = R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]), region_model=model0,
                            fresh_types=self.fresh)
        self.n_cycles = cfg["ga"]["n_cycles"]
        self.relax = bool(cfg["ref"]["relax"])
        self.fitness = fitness
        self.ev = R.Evaluator(self.lay, self.n_cycles, self.relax, fitness)

    def open_groups(self, cfg):
        """The reference genome has no gene groups; every gene is always open."""
        return ()

    def init_population(self, rng, pop_size, open_):
        """pop_size random genomes, drawn as reference_ga.run draws them."""
        return [R.random_genome(self.lay, rng) for _ in range(pop_size)]

    def crossover(self, rng, ga, gb, open_):
        """Region crossover plus two-point crossover of the fresh types (reference_ga.crossover)."""
        return R.crossover(self.lay, rng, ga, gb)

    def mutate(self, rng, g, open_):
        """One of the six mutation moves (reference_ga.mutate)."""
        return R.mutate(self.lay, rng, g)

    def copy(self, g):
        """Independent copy."""
        return g.copy()

    def key(self, g):
        """Genome key."""
        return g.key()

    def evaluate(self, pop):
        """Cached evaluation of a population."""
        return self.ev(pop)

    @property
    def n_eval(self):
        """Distinct genomes evaluated so far."""
        return self.ev.n_eval

    def report(self, g):
        """(Genome, last-cycle loading map and validity of every equilibrium cycle of genome g; g's result
        evaluated alone, as the module run scripts report their best design)."""
        res = R.evaluate_population(self.lay, [g], self.n_cycles, keep_loadings=True, relax=self.relax,
                                    fitness=self.fitness)[0]
        why = check_ref(self.lay, res["loadings"])
        ok = not why
        last = res["loadings"][-1]
        return dict(genome=g.as_dict(), loading=dict(batch=last["batch"].tolist(), type=last["type"].tolist(),
                                                      E0=np.round(last["E0"], 4).tolist()),
                    region=self.lay.region.tolist(), valid=ok, invalid_reasons=why), res


class CPGenome:
    """The CPGA's correlated phenotype genome (spec Table 8), with the heuristic switches, the CP fresh
    gene of ``fuel.gene`` (the loading gene or the old gene, technical Section 3.2) and the SPE gene-group
    slicing (spec Table 10)."""

    name = "cp"

    def __init__(self, model, cfg, fitness, spe=None, model0=None):
        """Build the CP layout and the cached evaluator.

        Args:
            model: the model of the problem (every evaluation).
            cfg: the validated configuration: heuristic switches, operator settings, ga.n_cycles, and the
                derived ``fuel.fresh`` and ``fuel.gene`` (``fuel.resolve_fuel``, written by validate).
            fitness: the fitness callable (``fom.make_fitness``).
            spe: the resolved [spe] section when the schedule is SPE, else None.
            model0: the default model, whose reference pattern gives the regions and the cycle-1
                reference state (needed under a fresh-type selection); None means ``model``.

        The fresh gene's design over the fresh types of the problem, its bounds, the one-pickable rule
        (R9) and, for the loading gene only, the pickable types of the even first draw (R13) go to
        ``cpga.CLayout`` (technical Section 3.10).  Raises ValueError from ``CLayout`` (validate reports
        the data-file faults first) and KeyError if cfg has no ``fuel.gene`` (validate not run, or E12 (a))."""
        h, cp, fuel = cfg["heuristics"], cfg["cp"], cfg["fuel"]
        gene = fuel["gene"]
        self.fresh = list(fuel["fresh"])
        pick = pickable(fuel)
        self.gene = gene
        self.cl = C.CLayout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]),
                            bool(h["no_adjacent_once"]), design={t: tuple(v) for t, v in gene["design"].items()},
                            bounds=gene["bounds"], fresh_types=self.fresh, one_pickable=len(pick) == 1,
                            pickable=pick if gene["kind"] == "loading" else None, ref_model=model0,
                            **{k: cp[k] for k in ("sig_dr", "sig_dth", "sig_fresh", "sig_dmax", "mut_draws",
                                                  "mut_parts", "dr_init")})
        self.n_cycles = cfg["ga"]["n_cycles"]
        self.mutation = cp["mutation"]
        self.dmax = float(cp["dmax"])
        self.freeze = bool(cp["freeze_dmax"])
        self.spe = spe
        self.fitness = fitness
        self.ev = C.Evaluator(self.cl, self.n_cycles, fitness)
        self.shared = None            # the shared frozen shuffle (dr, dth), drawn once per seed

    def open_groups(self, cfg):
        """Gene groups open in a single-stage run: move and fresh, plus dmax unless it is frozen."""
        return ("move", "fresh") + (() if self.freeze else ("dmax",))

    def _frozen_design(self):
        """(u, d) of the frozen fresh design."""
        return self.cl.design_ud[self.cl.fresh_types.index(self.spe["frozen_design"])]

    def init_population(self, rng, pop_size, open_):
        """First generation.  Without SPE, the CPGA's random genomes (cpga.run's draws).  With SPE, the
        open groups are drawn as the CPGA draws them and the closed ones are frozen: fresh genes at the
        frozen design, D_max at cp.dmax, move genes at a shared random shuffle (one draw per seed) or
        at zero (spe.frozen_move).  With the move slice first this is specpga.default_genome's draw."""
        cl, n = self.cl, self.cl.n
        if self.spe is None:
            return [C.express(cl, C.random_genome(cl, rng, self.dmax, self.freeze)) for _ in range(pop_size)]
        if "move" not in open_:
            if self.spe["frozen_move"] == "shared":
                self.shared = (rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n))
            else:
                self.shared = (np.zeros(n), np.zeros(n))
        u0, d0 = self._frozen_design()
        pop = []
        for _ in range(pop_size):
            if "move" in open_:
                dr, dth = rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n)
            else:
                dr, dth = self.shared
            if "fresh" in open_:
                u, d = C.fresh_draw(cl, rng, n)     # the old gene's uniform draw, or the loading gene's even draw
            else:
                u, d = np.full(n, u0), np.full(n, d0)
            dm = rng.uniform(*C.DMAX_B) if "dmax" in open_ else self.dmax
            pop.append(C.express(cl, C.Genome(dr, dth, u, d, dm)))
        return pop

    def crossover(self, rng, ga, gb, open_):
        """Blend crossover on the open groups (specpga.blend_open; with every group open, or with a
        frozen D_max shared by all, it gives cpga.blend's children), each child expressed."""
        c1, c2, _ = S.blend_open(rng, ga, gb, open_)
        return C.express(self.cl, c1), C.express(self.cl, c2)

    def mutate(self, rng, g, open_):
        """Never-silent mutation on the open groups (specpga.mutate_open = cpga.mutate_never_silent's
        draws), or the revision-2 Gaussian step (cpga.mutate) with cp.mutation = gaussian."""
        if self.mutation == "gaussian":
            h, mv = C.mutate(self.cl, rng, g, freeze="dmax" not in open_)
            return C.express(self.cl, h), mv
        return S.mutate_open(self.cl, rng, g, open_)

    def debut(self, rng, parent, open_, taken, mode):
        """One SPE newcomer built from ``parent`` (specpga.debut_genome).  Returns (genome, draws)."""
        return S.debut_genome(self.cl, rng, parent, open_, mode, taken)

    def copy(self, g):
        """Independent copy (shares the decoded map)."""
        return g.copy()

    def key(self, g):
        """Phenotype key (decoded map and fresh designs)."""
        return g.dec["key"]

    def evaluate(self, pop):
        """Cached evaluation of a population."""
        return self.ev(pop)

    @property
    def n_eval(self):
        """Distinct phenotypes evaluated so far."""
        return self.ev.n_eval

    def genome_record(self, g):
        """Run-file record of CP genome g (R12): ``dr``, ``dth``, ``dmax`` as ``cpga.Genome.as_dict`` gives
        them, and the fresh part as ``fresh`` = {first gene name: u values, second gene name: d values}
        (``fuel.gene["names"]``) in place of the module's ``u`` and ``d``."""
        d = g.as_dict()
        u, v = d.pop("u"), d.pop("d")
        a, b = self.gene["names"]
        return dict(dr=d["dr"], dth=d["dth"], fresh={a: u, b: v}, dmax=d["dmax"])

    def report(self, g):
        """(Genome, decoded map, last-cycle loading and validity of every equilibrium cycle of genome g;
        g's result evaluated alone)."""
        cl = self.cl
        res = C.evaluate_population(cl, [g], self.n_cycles, keep_loadings=True, fitness=self.fitness)[0]
        dec = g.dec
        why = check_cp(cl, dec, res["loadings"])
        ok = not why
        last = res["loadings"][-1]
        return dict(genome=self.genome_record(g),
                    loading=dict(age=last["age"].tolist(), type=last["type"].tolist(),
                                 fresh=last["fresh"].tolist(), E0=np.round(last["E0"], 4).tolist()),
                    map=dict(dest=dec["dest"].tolist(), reason=[C.REASONS[x] for x in dec["reason"]],
                             design=dec["design"].tolist(),
                             design_type=[self.fresh[j] if j >= 0 else None for j in dec["design"]],
                             age=dec["age"].tolist()),
                    region=cl.lay.region.tolist(), valid=ok, invalid_reasons=why,
                    repairs=repair_counts(dec), express_converged=bool(dec["converged"])), res


def _fresh_type_ids(m):
    """Indices in m.types of the fresh types of the problem (toybwr 2.0.0 has no m.fresh_types: every
    type of its data file may be loaded fresh)."""
    return [m.types.index(t) for t in getattr(m, "fresh_types", m.types)]


def check_ref(lay, loadings):
    """Reasons why the reference-genome loadings of one design (``loadings``: one dict per cycle, from
    ``reference_ga.evaluate_population(..., keep_loadings=True)``) break the decoder's rules; empty if
    none.  Checked in every cycle: batch counts twice <= once <= fresh; the fixed regions keep their
    batch; each bundle is loaded once; once- and twice-burned bundles come from the right supply (cycle
    1: the data file's inventory, lay.once0 / lay.twice0; later cycles: the previous cycle's fresh and
    once-burned bundles); fresh bundles are of a fresh type of the problem.  Raises nothing."""
    why = []
    fixed = lay.fixed >= 0
    fresh_ok = _fresh_type_ids(lay.m)
    supply = (set(lay.once0["id"].tolist()), set(lay.twice0["id"].tolist()))
    for c, ld in enumerate(loadings):
        b, ids = ld["batch"], ld["id"]
        n = np.bincount(b, minlength=3)
        if not (n[2] <= n[1] <= n[0]):
            why.append(f"cycle {c + 1}: counts fresh/once/twice {n.tolist()}")
        if np.any(b[fixed] != lay.fixed[fixed]):
            why.append(f"cycle {c + 1}: a fixed region changed batch")
        if len(set(ids.tolist())) != len(ids) or (ids < 0).any():
            why.append(f"cycle {c + 1}: a bundle is missing or loaded twice")
        for k, name in ((1, "once"), (2, "twice")):
            if not set(ids[b == k].tolist()) <= supply[k - 1]:
                why.append(f"cycle {c + 1}: a {name}-burned bundle does not come from its supply")
        if not np.isin(ld["type"][b == 0], fresh_ok).all():
            why.append(f"cycle {c + 1}: a fresh bundle is not of a fresh type of the problem")
        supply = (set(ids[b == 0].tolist()), set(ids[b == 1].tolist()))
    return why


def check_cp(cl, dec, loadings):
    """Reasons why one CP design (decoded map ``dec`` and ``loadings``: one dict per cycle 2..N, from
    ``cpga.evaluate_population(..., keep_loadings=True)``) breaks the decoder's rules; empty if none.

    Checked on the map: each bundle goes to one location at most (each bundle loaded once); Region 0
    locations are fresh and Region 2 locations hold third-cycle bundles when those heuristics are on.
    Checked in every cycle: bundle ages 1 to 3; each burned bundle is the previous cycle's bundle of its
    source location (cycle 1: the reference state), one cycle older, of the same type and with that
    cycle's end-of-cycle exposure; fresh bundles have age 1, zero exposure and a fresh type of the
    problem.  Raises nothing.

    The no-adjacent-once-burned rule is a placement preference of the decoder (it yields when no other
    location is free, and exact moves and repairs do not apply it), so it is not a validity condition;
    the run record counts such pairs in n_adj_once (finding F-0042)."""
    why = []
    dest, pred = dec["dest"], dec["pred"]
    moved = dest[dest >= 0]
    if len(np.unique(moved)) != len(moved):
        why.append("the map sends two bundles to one location")
    if cl.lay.checkerboard and np.any(~dec["fresh"][cl.region0]):
        why.append("a Region 0 location holds burned fuel")
    if cl.lay.twice_burned_periphery and np.any(dec["age"][cl.region2] != 3):
        why.append("a Region 2 location holds no third-cycle bundle")
    fresh_ok = _fresh_type_ids(cl.m)
    age0, type0, E0 = cl.ref_age, cl.ref_type, cl.ref_E_eoc
    for c, ld in enumerate(loadings):
        age, typ, e0, fr = ld["age"], ld["type"], ld["E0"], ld["fresh"]
        if age.min() < 1 or age.max() > 3:
            why.append(f"cycle {c + 2}: bundle age outside 1..3")
        if np.any(pred[~fr] < 0):
            why.append(f"cycle {c + 2}: a burned bundle at a location with no source in the map")
        else:
            src = pred[~fr]
            if (np.any(age[~fr] != age0[src] + 1) or np.any(typ[~fr] != type0[src])
                    or np.any(e0[~fr] != E0[src])):
                why.append(f"cycle {c + 2}: a burned bundle is not its source location's bundle of the previous cycle")
        if np.any(age[fr] != 1) or np.any(e0[fr] != 0.0) or not np.isin(typ[fr], fresh_ok).all():
            why.append(f"cycle {c + 2}: a fresh bundle has an age, exposure or type it cannot have")
        age0, type0, E0 = age, typ, ld["E_eoc"]
    return why


def repair_counts(dec):
    """Decoder repair counts of one decoded CP map (spec Section 5.7 and S9)."""
    r = dec["reason"]
    return dict(n_poor=int((r == C.POOR).sum()), n_offcore=int((r == C.OFFCORE).sum()),
                n_rep_chain=int(dec["n_rep_chain"]), n_rep_loop=int(dec["n_rep_loop"]),
                n_rep_once=int(dec["n_rep_once"]), n_rep_r2=int(dec["n_rep_r2"]), n_r2_fill=int(dec["n_r2_fill"]),
                n_fallback=int(dec["n_fallback"]),
                total=int(dec["n_rep_chain"] + dec["n_rep_loop"] + dec["n_rep_once"] + dec["n_rep_r2"]))
