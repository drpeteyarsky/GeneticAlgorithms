"""The one generation loop of gatool, with the mating and schedule plug-ins (spec Sections 3 and 4).

``run_seed(cfg, model, seed)`` runs one seed of a resolved, validated configuration.  The loop is the
reference GA's (elitism, roulette parents, crossover with p_cross, mutation with p_mut, hall of fame)
with four plug-ins: the genome (genomes.RefGenome / CPGenome), the fitness (fom.make_fitness), the
mating (roulette, or the SSGA's sexual selection) and the schedule (one stage, or SPE stages with
debuts).  Random numbers are drawn in the same order as the existing modules draw them, so each
preset can reproduce its module's runs.
"""
import time

import numpy as np

from ssga import ssga_bwr as SS

from .settings import parse_variant
from .fom import make_fitness
from .genomes import ALL_GROUPS, CPGenome, RefGenome


def roulette_pick(rng, P, w):
    """Two roulette parents, as reference_ga.run draws them.  Returns (a, b, elite_pair=False)."""
    a, b = rng.choice(P, 2, p=w / w.sum())
    return int(a), int(b), False


def ss_pick(rng, P, w, A, elite, ss):
    """Parents by the SSGA's mate choice (ssga_bwr.run): with probability p_elite the fitness elite
    and the most appealing of k_mate roulette candidates; else a roulette parent and a second parent
    that is the most appealing of rest_k roulette candidates (plain roulette if rest_k = 1).
    Returns (a, b, elite_pair)."""
    if rng.random() < ss["p_elite"]:
        return elite, SS.choose_mate(rng, w, A, ss["k_mate"], exclude=elite), True
    a = int(rng.choice(P, p=w / w.sum()))
    b = SS.choose_mate(rng, w, A, ss["rest_k"]) if ss["rest_k"] > 1 else int(rng.choice(P, p=w / w.sum()))
    return a, b, False


def run_seed(cfg, model, seed, verbose=False, model0=None):
    """Run one seed.  Returns a dict: reported (genome, result), fittest (genome, result), hof list,
    history, n_eval, time_s, the genome component (for reports) and the stage schedule.

    model: the model of the problem; model0: the default model (regions and per-core normalizations
    under a fresh-type selection, ``fuel.build_models``), None meaning ``model`` itself."""
    t0 = time.perf_counter()
    tokens = parse_variant(cfg["run"]["variant"])      # validate() names the run by the fom table
    cp, ss, spe = "cp" in tokens, "ss" in tokens, "spe" in tokens
    ga = cfg["ga"]
    P, n_gen, pc, pm, n_elite, n_hof = ga["pop_size"], ga["n_gen"], ga["p_cross"], ga["p_mut"], ga["n_elite"], ga["n_hof"]
    f_floor = cfg["fom"]["f_floor"]
    fitness = make_fitness(cfg["fom"], model, model0)
    gen_c = (CPGenome(model, cfg, fitness, cfg["spe"] if spe else None) if cp     # cp has no selection (E17)
             else RefGenome(model, cfg, fitness, model0))
    if spe:
        stages = [tuple(s) for s in cfg["spe"]["stages"]]
        debuts = list(cfg["spe"]["debuts"])
    else:
        stages, debuts = [gen_c.open_groups(cfg)], []
    stage_of = np.searchsorted(np.asarray(debuts, int), np.arange(n_gen + 1), side="right")
    rng = np.random.default_rng(seed)
    pop = gen_c.init_population(rng, P, stages[0])
    res = gen_c.evaluate(pop)
    hof, history = {}, []
    debut_draws = []
    ssc = cfg["ss"]

    def scores(res):
        """Selection fitness, roulette weights and appeal arrays of one generation."""
        F = np.array([r["F"] for r in res])
        return F, np.maximum(F, f_floor), np.array([r["appeal"] for r in res])

    def update(pop, res, gen, n_ep=0):
        """Hall of fame by selection fitness (as the existing modules keep it) and the history."""
        for g, r in zip(pop, res):
            hof[gen_c.key(g)] = (g, r)
        for k in sorted(hof, key=lambda k: -hof[k][1]["F"])[n_hof:]:
            del hof[k]
        F, _, A = scores(res)
        i = int(np.argmax(F))
        b = res[i]
        # shortcut: n_feasible uses the prototype's criterion f_pbpr = 0, f_sdm = 0 and f_k < 1e-3; the Delta-10 criterion
        # (both Table 4 limits only) waits for the customer's check-in 1 and is built in M4.3
        h = dict(gen=gen, best_F=float(F[i]), mean_F=float(F.mean()), best_F_ref=float(max(r["F_ref"] for r in res)),
                 F_ref_of_best=b["F_ref"], n_feasible=int(sum(r["f_pbpr"] == 0 and r["f_sdm"] == 0 and r["f_k"] < 1e-3
                                                               for r in res)),
                 pbpr=b["pbpr"], sdm=b["sdm"], L_efpd=b["L_efpd"], cost=b["cost"], n_fresh=b["n_fresh"],
                 n_eval=gen_c.n_eval)
        if spe:
            h.update(stage=int(stage_of[gen]), debut=bool(gen in debuts))
        if ss:
            j = SS.appeal_pick(F, A, ssc["top_k_elite"])
            h.update(n_elite_pairs=n_ep, best_appeal=float(A.max()), app_F=res[j]["F"], app_F_ref=res[j]["F_ref"],
                     app_appeal=res[j]["appeal"])
        history.append(h)
        if verbose:
            print(f"seed {seed} gen {gen:3d}  best F {h['best_F']:9.4f}  F_ref of best {h['F_ref_of_best']:9.4f}  "
                  f"EFPD {h['L_efpd']:6.1f}", flush=True)

    update(pop, res, 0)
    for gen in range(1, n_gen + 1):
        open_ = stages[stage_of[gen]]
        F, w, A = scores(res)
        elites = [int(i) for i in np.argsort(-F, kind="stable")[:n_elite]]
        elite = elites[0]
        new = [pop[i] for i in elites]
        if ss:
            sexy = SS.appeal_pick(F, A, ssc["top_k_elite"])
            if sexy not in elites:
                new.append(pop[sexy])
        else:
            sexy = elite
        n_ep = 0
        if spe and gen in debuts:
            taken = set()
            parents = [elite]
            if ss and cfg["spe"]["debut_parent"] == "both":
                parents = [elite, sexy]
            n_new = P - len(new)
            for k in range(n_new):
                # shortcut: with debut_parent = both, the first half (rounded up) comes from the fitness elite; the spec
                # says "half" and an odd count needs a rule; the user guide states it (M4.6)
                par = parents[0] if len(parents) == 1 or k < (n_new + 1) // 2 else parents[1]
                g, nd = gen_c.debut(rng, pop[par], open_, taken, cfg["spe"]["debut_mode"])
                taken.add(gen_c.key(g))
                debut_draws.append(nd)
                new.append(g)
        else:
            while len(new) < P:
                if ss:
                    a, b, ep = ss_pick(rng, P, w, A, elite, ssc)
                    n_ep += ep
                else:
                    a, b, ep = roulette_pick(rng, P, w)
                crossed = rng.random() < pc
                kids = gen_c.crossover(rng, pop[a], pop[b], open_) if crossed else (gen_c.copy(pop[a]), gen_c.copy(pop[b]))
                for kid in kids:
                    if rng.random() < pm:
                        kid, _ = gen_c.mutate(rng, kid, open_)
                    if len(new) < P:
                        new.append(kid)
        pop = new
        res = gen_c.evaluate(pop)
        update(pop, res, gen, n_ep)
    hof_list = sorted(hof.values(), key=lambda gr: -gr[1]["F"])
    fittest = hof_list[0]
    if ss:
        F, _, A = scores(res)
        f = SS.appeal_pick(F, A, ssc["top_k_final"])
        reported = (pop[f], res[f])
    else:
        reported = fittest
    return dict(reported=reported, fittest=fittest, hof=hof_list, history=history, n_eval=gen_c.n_eval,
                time_s=time.perf_counter() - t0, component=gen_c, stages=[list(s) for s in stages], debuts=debuts,
                debut_draws=debut_draws, tokens=tokens)
