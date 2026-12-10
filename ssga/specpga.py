"""Slicing with punctuated equilibrium on the correlated phenotype GA (SPECPGA), toy BWR model.

The SPECPGA is the CPGA (ssga/cpga.py, spec revision 3, never-silent mutation) run in stages, after
the genome slicing of Yarsky (2021), Mathematics and Computers in Simulation 185, 687-695, Section 2.7.

* Slice stage (generations 0 .. debut - 1): only the shuffle genes (dr, dth) of each location may
  change.  The loading genes (u, d) of every location and D_max are frozen at default values: every
  fresh location takes the default design and D_max is DMAX_FROZEN.  Crossover blends only (dr, dth);
  mutation picks only move parts.  Selection therefore acts only on the slice.
* Debut (generation ``debut``): the full genome is restored, which starts a new species.  The elite
  (the highest-fitness individual of the last slice generation, which elitism makes the best seen so
  far) enters the debut generation unchanged, with its default loading genes.  Every other individual
  of the debut generation is the elite with every gene mutated (one CPGA mutation step on each gene),
  and the mutation is never silent: a draw whose loading equals the elite's, or another newcomer's,
  is redrawn.  Crossover and mutation then act on the full genome.  (Option: debut_mode "random"
  draws the newcomers completely at random instead.)
* Several debuts are possible: ``stages`` lists the gene groups open in each stage and ``debuts``
  the generations at which each later stage starts.

Everything else (decoder, write-back, evaluation, roulette selection, one elite, hall of fame, GA
sizes) is the CPGA's own code, imported.  The total generation budget is ``n_gen``, slice included.
"""
import time

import numpy as np

from . import cpga as C
from .bwr_toy import ToyBWR

GROUPS = ("move", "fresh", "dmax")        # gene groups: (dr, dth); (u, d); D_max
STAGES = (("move",), ("move", "fresh", "dmax"))
DEBUTS = (25,)
DEFAULT_DESIGN = "A"                      # fresh design the frozen (u, d) genes point at
DEBUT_MODES = ("mutated", "random")


def check_schedule(stages, debuts, n_gen):
    """Raise ValueError unless the stage schedule is usable: one debut per later stage, debut
    generations increasing in 1 .. n_gen, every stage includes the previous one, the last stage
    opens every group and the first opens the move genes."""
    if len(stages) != len(debuts) + 1:
        raise ValueError("need one debut generation per stage after the first")
    if any(g not in GROUPS for s in stages for g in s):
        raise ValueError(f"gene groups must be from {GROUPS}")
    if "move" not in stages[0]:
        raise ValueError("the first stage must open the move genes")
    if set(stages[-1]) != set(GROUPS):
        raise ValueError("the last stage must open every gene group")
    for a, b in zip(stages, stages[1:]):
        if not set(a) < set(b):
            raise ValueError("each stage must add genes to the previous one")
    d = list(debuts)
    if d != sorted(set(d)) or (d and (d[0] < 1 or d[-1] > n_gen)):
        raise ValueError("debut generations must increase and lie in 1 .. n_gen")


def default_genome(cl, rng, design=DEFAULT_DESIGN, dmax=C.DMAX_FROZEN):
    """Initial slice genome: (dr, dth) drawn as in the CPGA; (u, d) at the default design's values
    at every location; D_max at its frozen value.  Not yet decoded."""
    n = cl.n
    u, d = cl.design_ud[cl.fresh_types.index(design)]
    return C.Genome(rng.uniform(-cl.dr_init, cl.dr_init, n), rng.uniform(*C.DTH_B, n), np.full(n, u), np.full(n, d),
                    dmax)


def blend_open(rng, ga, gb, open_):
    """Blend crossover (CPGA Section 5.1) on the open gene groups only; closed groups are copied from
    each child's first parent (all individuals share them within a slice).  Returns (c1, c2, w)."""
    w = rng.random()
    kids = []
    # child 1 = w a + (1 - w) b keeps a's closed genes; child 2 = (1 - w) a + w b keeps b's
    for p, q, x in ((w, 1 - w, ga), (1 - w, w, gb)):
        def mix(s, t, p=p, q=q):
            return p * s + q * t
        dr = mix(ga.dr, gb.dr) if "move" in open_ else x.dr
        dth = mix(ga.dth, gb.dth) if "move" in open_ else x.dth
        u = mix(ga.u, gb.u) if "fresh" in open_ else x.u
        d = mix(ga.d, gb.d) if "fresh" in open_ else x.d
        dm = mix(ga.dmax, gb.dmax) if "dmax" in open_ else x.dmax
        kids.append(C.Genome(dr, dth, u, d, dm))
    return kids[0], kids[1], w


def open_parts(cl, g, open_):
    """Expressed parts of decoded genome g that mutation may change in a stage with open groups open_."""
    parts = []
    if "move" in open_:
        parts += [("move", int(k)) for k in np.flatnonzero(g.dec["reason"] != C.FORCED)]
    if "fresh" in open_ and not cl.one_pickable:     # gatool R9: one pickable fresh type, nothing to change
        parts += [("fresh", int(k)) for k in np.flatnonzero(g.dec["fresh"])]
    if "dmax" in open_:
        parts.append(("dmax", -1))
    return parts


def mutate_open(cl, rng, g, open_):
    """CPGA never-silent mutation (Section 5.2, revision 3) restricted to the open groups.  Returns
    (expressed Genome, (kind, location))."""
    parts = open_parts(cl, g, open_)
    order = rng.permutation(len(parts))[:cl.mut_parts]
    e, kind, k = g, None, None
    for i in order:
        kind, k = parts[int(i)]
        for _ in range(1 if kind == "fresh" else cl.mut_draws):
            e = C.express(cl, C._step(cl, rng, g, kind, k))
            if e.dec["key"] != g.dec["key"]:
                return e, (kind, k)
    return e, (kind, k)


def debut_genome(cl, rng, elite, open_, mode="mutated", taken=None):
    """One non-elite individual of a debut generation, expressed.

    mode "mutated" (the default, Pete's rule of 2026-12-08, after the 2021 paper): every gene of the
    elite gets one CPGA mutation step (dr, dth, u, d Gaussian with the CPGA's standard deviations;
    D_max too if its group is open), and the mutation is never silent: the whole draw is repeated, up
    to C.MUT_DRAWS times, until the decoded loading differs from the elite's and from every loading in
    ``taken`` (keys of the debut individuals made so far).  mode "random": every gene drawn at random,
    the CPGA's initial draw (D_max drawn in [0.5, 4] if open, else kept frozen; the fresh genes by
    ``cpga.fresh_draw``, so gatool's loading gene takes its even draw there).  With one pickable fresh
    type (gatool R9) the mutated debut still draws the fresh genes' steps, so the random stream is that
    of a problem with more types; the values snap to the one type.
    Returns (expressed Genome, number of draws)."""
    n = cl.n
    taken = set() if taken is None else taken
    if mode == "random":
        return C.express(cl, C.random_genome(cl, rng, elite.dmax, freeze="dmax" not in open_)), 1
    su, sd = cl.sig_fresh * (cl.u_b[1] - cl.u_b[0]), cl.sig_fresh * (cl.d_b[1] - cl.d_b[0])
    for draw in range(1, cl.mut_draws + 1):
        h = C.Genome(np.clip(elite.dr + rng.normal(0, cl.sig_dr, n), *C.DR_B),
                     np.clip(elite.dth + rng.normal(0, cl.sig_dth, n), *C.DTH_B),
                     np.clip(elite.u + rng.normal(0, su, n), *cl.u_b),
                     np.clip(elite.d + rng.normal(0, sd, n), *cl.d_b),
                     float(np.clip(elite.dmax + rng.normal(0, cl.sig_dmax), *C.DMAX_B)) if "dmax" in open_ else elite.dmax)
        e = C.express(cl, h)
        if e.dec["key"] != elite.dec["key"] and e.dec["key"] not in taken:
            break
    return e, draw


def run(seed=0, pop_size=C.POP_SIZE, n_gen=C.N_GEN, p_cross=C.P_CROSS, p_mut=C.P_MUT, n_hof=C.N_HOF,
        n_cycles=C.N_CYCLES, model=None, verbose=False, stages=STAGES, debuts=DEBUTS, design=DEFAULT_DESIGN,
        dmax=C.DMAX_FROZEN, debut_mode="mutated", hook=None, cl=None):
    """Run the SPECPGA.  Returns a dict with best (genome, result), hof, history, n_eval, time_s and
    the schedule.  The generation loop is the CPGA's (one elite, roulette on max(F, F_FLOOR), blend
    crossover with p_cross, never-silent mutation with p_mut), restricted to the open genes of the
    current stage.  At each debut generation the elite is kept and the other pop_size - 1 individuals
    are drawn by debut_genome; no crossover or mutation happens in that generation.  history entries
    are the CPGA's plus ``stage`` (0-based) and ``debut`` (True in a debut generation)."""
    check_schedule(stages, debuts, n_gen)
    if design not in C.DESIGN_UD:
        raise ValueError(f"design must be one of {tuple(C.DESIGN_UD)}")
    if debut_mode not in DEBUT_MODES:
        raise ValueError(f"debut_mode must be one of {DEBUT_MODES}")
    t0 = time.perf_counter()
    if cl is None:
        cl = C.CLayout(model if model is not None else ToyBWR())
    rng = np.random.default_rng(seed)
    ev = C.Evaluator(cl, n_cycles)
    stage_of = np.searchsorted(np.asarray(debuts), np.arange(n_gen + 1), side="right")
    pop = [C.express(cl, default_genome(cl, rng, design, dmax)) for _ in range(pop_size)]
    res = ev(pop)
    hof, history = {}, []
    n_debut_draws = []

    def update(pop, res, gen):
        """Update the hall of fame and the history with one generation."""
        for g, r in zip(pop, res):
            hof[g.dec["key"]] = (g, r)
        for k in sorted(hof, key=lambda k: -hof[k][1]["F"])[n_hof:]:
            del hof[k]
        F = np.array([r["F"] for r in res])
        i = int(np.argmax(F))
        b = res[i]
        history.append(dict(
            best_F=float(F[i]), mean_F=float(F.mean()), median_F=float(np.median(F)),
            n_feasible=int(sum(r["f_pbpr"] == 0 and r["f_sdm"] == 0 and r["f_k"] < 1e-3 for r in res)),
            pbpr=b["pbpr"], sdm=b["sdm"], L_efpd=b["L_efpd"], cost=b["cost"], n_fresh=b["n_fresh"],
            n_A=b["n_A"], n_B=b["n_B"], mean_n_fresh=float(np.mean([r["n_fresh"] for r in res])), n_eval=ev.n_eval,
            mean_dmax=float(np.mean([g.dmax for g in pop])), best_dmax=float(pop[i].dmax),
            stage=int(stage_of[gen]), debut=bool(gen in debuts)))
        if verbose:
            h = history[-1]
            print(f"gen {gen:3d}  stage {h['stage']}  best F {h['best_F']:9.4f}  mean F {h['mean_F']:9.3f}  "
                  f"EFPD {h['L_efpd']:6.1f}  fresh {h['n_fresh']} (A {h['n_A']})", flush=True)

    update(pop, res, 0)
    for gen in range(1, n_gen + 1):
        open_ = stages[stage_of[gen]]
        F = np.array([r["F"] for r in res])
        w = np.array([r["F_sel"] for r in res])
        elite = int(np.argmax(F))
        new = [pop[elite]]
        lineage = [(elite, None, False, None)]
        if gen in debuts:
            taken = set()
            while len(new) < pop_size:
                g, nd = debut_genome(cl, rng, pop[elite], open_, debut_mode, taken)
                taken.add(g.dec["key"])
                n_debut_draws.append(nd)
                new.append(g)
                lineage.append((elite, None, False, ("debut", -1)))
        else:
            while len(new) < pop_size:
                a, b = rng.choice(pop_size, 2, p=w / w.sum())
                crossed = rng.random() < p_cross
                if crossed:
                    c1, c2, _ = blend_open(rng, pop[a], pop[b], open_)
                    kids = (C.express(cl, c1), C.express(cl, c2))
                else:
                    kids = (pop[a].copy(), pop[b].copy())
                for kid, (pa, pb) in zip(kids, ((a, b), (b, a))):
                    mv = None
                    if rng.random() < p_mut:
                        kid, mv = mutate_open(cl, rng, kid, open_)
                    if len(new) < pop_size:
                        new.append(kid)
                        lineage.append((int(pa), int(pb) if crossed else None, bool(crossed), mv))
        old_pop, old_res = pop, res
        pop = new
        res = ev(pop)
        update(pop, res, gen)
        if hook is not None:
            hook(gen, old_pop, old_res, pop, res, lineage)
    hof_list = sorted(hof.values(), key=lambda gr: -gr[1]["F"])
    return dict(best=hof_list[0], hof=hof_list, history=history, n_eval=ev.n_eval,
                time_s=time.perf_counter() - t0, clayout=cl, seed=seed, stages=[list(s) for s in stages],
                debuts=list(debuts), design=design, dmax=dmax, debut_mode=debut_mode,
                debut_draws=n_debut_draws)
