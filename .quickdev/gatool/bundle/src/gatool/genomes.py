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
"""
import numpy as np

from ssga import cpga as C
from ssga import reference_ga as R
from ssga import specpga as S

ALL_GROUPS = ("move", "fresh", "dmax")


class RefGenome:
    """The reference GA's four-part genome (spec Table 7), with the heuristic switches."""

    name = "ref"

    def __init__(self, model, cfg, fitness):
        """Build the layout (heuristic switches from cfg) and the cached evaluator with ``fitness``."""
        h = cfg["heuristics"]
        self.lay = R.Layout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]))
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
        ok, why = True, []
        for c, ld in enumerate(res["loadings"]):
            n = np.bincount(ld["batch"], minlength=3)
            if not (n[2] <= n[1] <= n[0]):
                ok = False
                why.append(f"cycle {c + 1}: counts fresh/once/twice {n.tolist()}")
            ids = ld["id"]
            if len(set(ids.tolist())) != len(ids) or (ids < 0).any():
                ok = False
                why.append(f"cycle {c + 1}: a bundle is missing or loaded twice")
            fixed = self.lay.fixed >= 0
            if np.any(ld["batch"][fixed] != self.lay.fixed[fixed]):
                ok = False
                why.append(f"cycle {c + 1}: a fixed region changed batch")
        last = res["loadings"][-1]
        return dict(genome=g.as_dict(), loading=dict(batch=last["batch"].tolist(), type=last["type"].tolist(),
                                                      E0=np.round(last["E0"], 4).tolist()),
                    region=self.lay.region.tolist(), valid=ok, invalid_reasons=why), res


class CPGenome:
    """The CPGA's correlated phenotype genome (spec Table 8), with the heuristic switches, the fuel
    descriptor table and the SPE gene-group slicing (spec Table 10)."""

    name = "cp"

    def __init__(self, model, cfg, fitness, spe=None):
        """Build the CP layout (heuristics, descriptors and operator settings from cfg) and the cached
        evaluator.  spe: the resolved [spe] section when the schedule is SPE, else None."""
        h, cp = cfg["heuristics"], cfg["cp"]
        ud = {t: (float(cfg["fuel"][t]["u235_wt"]), float(cfg["fuel"][t]["n_gd"])) for t in model.types}
        self.cl = C.CLayout(model, bool(h["checkerboard"]), bool(h["twice_burned_periphery"]),
                            bool(h["no_adjacent_once"]), design_ud=ud,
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
        return self.cl.design_ud[self.cl.m.types.index(self.spe["frozen_design"])]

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
                u, d = rng.uniform(*cl.u_b, n), rng.uniform(*cl.d_b, n)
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

    def report(self, g):
        """(Genome, decoded map, last-cycle loading and validity of every equilibrium cycle of genome g;
        g's result evaluated alone)."""
        cl = self.cl
        res = C.evaluate_population(cl, [g], self.n_cycles, keep_loadings=True, fitness=self.fitness)[0]
        dec = g.dec
        ok, why = True, []
        for c, ld in enumerate(res["loadings"]):
            if ld["age"].min() < 1 or ld["age"].max() > 3:
                ok = False
                why.append(f"cycle {c + 2}: bundle age outside 1..3")
        if cl.lay.checkerboard and np.any(~dec["fresh"][cl.region0]):
            ok = False
            why.append("a Region 0 location holds burned fuel")
        if cl.lay.twice_burned_periphery and np.any(dec["age"][cl.region2] != 3):
            ok = False
            why.append("a Region 2 location holds no third-cycle bundle")
        # shortcut: validity checks the age range and the Region 0 / Region 2 rules only, not every decoder rule
        last = res["loadings"][-1]
        return dict(genome=g.as_dict(), loading=dict(age=last["age"].tolist(), type=last["type"].tolist(),
                                                      fresh=last["fresh"].tolist(), E0=np.round(last["E0"], 4).tolist()),
                    map=dict(dest=dec["dest"].tolist(), reason=[C.REASONS[x] for x in dec["reason"]],
                             design=dec["design"].tolist(), age=dec["age"].tolist()),
                    region=cl.lay.region.tolist(), valid=ok, invalid_reasons=why,
                    repairs=repair_counts(dec), express_converged=bool(dec["converged"])), res


def repair_counts(dec):
    """Decoder repair counts of one decoded CP map (spec Section 5.7 and S9)."""
    r = dec["reason"]
    return dict(n_poor=int((r == C.POOR).sum()), n_offcore=int((r == C.OFFCORE).sum()),
                n_rep_chain=int(dec["n_rep_chain"]), n_rep_loop=int(dec["n_rep_loop"]),
                n_rep_once=int(dec["n_rep_once"]), n_rep_r2=int(dec["n_rep_r2"]), n_r2_fill=int(dec["n_r2_fill"]),
                n_fallback=int(dec["n_fallback"]),
                total=int(dec["n_rep_chain"] + dec["n_rep_loop"] + dec["n_rep_once"] + dec["n_rep_r2"]))
