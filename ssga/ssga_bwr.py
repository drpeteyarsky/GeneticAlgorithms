"""Sexual-selection GA (SSGA) on the toy BWR equilibrium-cycle problem.

The SSGA is the reference GA (``ssga/reference_ga.py``) with the economic term moved out of the
fitness and into a separate score, the sexual appeal, that steers mate choice:

* Fitness (survival and roulette selection), the reference GA's fitness without the cost term:
      F_ss = -100 f_k - 160 f_pbpr - 160 f_sdm + 1 f_eoc + F0
* Appeal (mate choice only), by default A = -f_cost / f_eoc, minus the fresh-fuel cost per unit of
  cycle energy (each normalized as in the reference GA), so a design that buys more energy per
  dollar is more appealing; with appeal="cost", A = -f_cost = -(fresh-fuel cost / 28.8 M$).
* Every design still carries the reference GA's fitness ``F`` (= F_ss - 0.2 f_cost), so that the
  SSGA's designs can be scored on the reference GA's own scale.

One generation (docs/ssga-bwr/spec.md, Section 3):
  1. The fitness elite (highest F_ss) is copied unchanged.
  2. The appeal elite, the most appealing design among the ``TOP_K`` fittest (ties broken by F_ss),
     is also copied unchanged (if it is the fitness elite, only one copy is kept).
  3. Each remaining pair of children has the fitness elite as one parent with probability
     ``P_ELITE``; its mate is the most appealing of ``K_MATE`` candidates drawn by fitness roulette
     (the elite itself excluded).  Other pairs use two roulette-selected parents, as in the
     reference GA, unless ``rest_k`` > 1, in which case the second parent is also the most appealing
     of ``rest_k`` roulette candidates.
  4. Crossover, mutation, the genome, the decoder and the equilibrium evaluation are the reference
     GA's, unchanged.
The final design is picked from the final generation by the same rule as the appeal elite: the
most appealing of the ``TOP_K`` fittest designs.
"""
import time

import numpy as np

from . import reference_ga as R
from .bwr_toy import ToyBWR

TOP_K = 10          # pool of fittest designs from which the appeal elite and the final design come
P_ELITE = 0.2       # share of child pairs fathered by the fitness elite
K_MATE = 3          # roulette candidates the elite chooses its mate from (most appealing wins)
REST_K = 1          # candidates for the second parent of other pairs (1 = plain roulette)
APPEAL = "cost_per_efpd"   # Pete, 2026-12-08.  "cost_per_efpd": A = -(cost/28.8 M$) / (EFPD/620);
                           # "cost": A = -cost/28.8 M$


def scores(res, appeal=None):
    """SSGA fitness F_ss and appeal A from the reference GA result dicts.

    appeal: "cost" (A = -f_cost) or "cost_per_efpd" (A = -f_cost / f_eoc, the fresh-fuel cost per
    unit of cycle energy, both normalized as in the reference GA); None uses the value stored by
    ``annotate`` in each result, or APPEAL.
    Returns (F_ss (P,), A (P,)), both larger-is-better.
    """
    F = np.array([r["F"] for r in res])
    fc = np.array([r["f_cost"] for r in res])
    if appeal is None and all("appeal" in r for r in res):
        return F + R.W_COST * fc, np.array([r["appeal"] for r in res])
    appeal = APPEAL if appeal is None else appeal
    if appeal == "cost":
        A = -fc
    elif appeal == "cost_per_efpd":
        A = -fc / np.maximum(np.array([r["f_eoc"] for r in res]), 1e-6)
    else:
        raise ValueError(f"unknown appeal measure {appeal!r}")
    return F + R.W_COST * fc, A


def annotate(res, appeal=APPEAL):
    """Add F_ss, F_ss_sel (floored for roulette) and appeal to each result dict, in place."""
    Fss, A = scores(res, appeal)
    for r, f, a in zip(res, Fss, A):
        r["F_ss"] = float(f)
        r["F_ss_sel"] = max(float(f), R.F_FLOOR)
        r["appeal"] = float(a)
    return res


def appeal_pick(Fss, A, top_k=TOP_K):
    """Index of the most appealing design among the top_k fittest (ties -> higher F_ss, then lower index)."""
    order = np.lexsort((np.arange(len(Fss)), -Fss))[:top_k]
    return int(order[np.lexsort((-Fss[order], -A[order]))[0]])


def choose_mate(rng, w, A, k, exclude=None):
    """Most appealing of k candidates drawn by roulette on weights w (ties -> first drawn).

    exclude: an index that may not be drawn (the elite), or None.
    """
    w = w.astype(float).copy()
    if exclude is not None and len(w) > 1:
        w[exclude] = 0.0
    cand = rng.choice(len(w), k, p=w / w.sum())
    return int(cand[int(np.argmax(A[cand]))])


def run(seed=0, pop_size=R.POP_SIZE, n_gen=R.N_GEN, p_cross=R.P_CROSS, p_mut=R.P_MUT, n_cycles=R.N_CYCLES,
        top_k=TOP_K, p_elite=P_ELITE, k_mate=K_MATE, rest_k=REST_K, appeal=APPEAL, model=None, verbose=False, hook=None):
    """Run the SSGA.  Returns a dict with final (genome, result) picked by the appeal rule, the
    final population (list of (genome, result)), fitness_best (the highest-F_ss design of all
    generations), history, n_eval, time_s, layout, seed and settings.

    history[g] holds, for generation g: best_F_ss, mean_F_ss, best_appeal, mean_appeal, the fitness
    elite's and the appeal elite's F_ss, appeal, reference F, EFPD, cost, PBPR and SDM, the number
    of elite pairs, and the share of the elite's mates that came from the top half by appeal.
    hook (optional): called as hook(gen, parents, parent_results, children, child_results, lineage)
    with the same lineage tuples as the reference GA; it must draw no random numbers.
    """
    t0 = time.perf_counter()
    m = model if model is not None else ToyBWR()
    lay = R.Layout(m)
    rng = np.random.default_rng(seed)
    ev = R.Evaluator(lay, n_cycles)
    pop = [R.random_genome(lay, rng) for _ in range(pop_size)]
    res = annotate(ev(pop), appeal)
    history = []
    best_fit = [None]

    def update(pop, res, n_elite_pairs=0, mate_top_half=float("nan")):
        """Record one generation in history and track the best-F_ss design seen."""
        Fss, A = scores(res)
        i, j = int(np.argmax(Fss)), appeal_pick(Fss, A, top_k)
        if best_fit[0] is None or Fss[i] > best_fit[0][1]["F_ss"]:
            best_fit[0] = (pop[i], res[i])
        h = dict(best_F_ss=float(Fss[i]), mean_F_ss=float(Fss.mean()), best_appeal=float(A.max()),
                 mean_appeal=float(A.mean()), n_elite_pairs=n_elite_pairs, mate_top_half=mate_top_half)
        for tag, k in (("fit", i), ("app", j)):
            r = res[k]
            h.update({f"{tag}_F_ss": r["F_ss"], f"{tag}_appeal": r["appeal"], f"{tag}_F_ref": r["F"],
                      f"{tag}_L_efpd": r["L_efpd"], f"{tag}_cost": r["cost"], f"{tag}_pbpr": r["pbpr"],
                      f"{tag}_sdm": r["sdm"], f"{tag}_n_fresh": r["n_fresh"]})
        history.append(h)
        if verbose:
            print(f"gen {len(history) - 1:3d}  fit elite F_ss {h['fit_F_ss']:8.3f} cost {h['fit_cost']:5.1f} "
                  f"EFPD {h['fit_L_efpd']:6.1f} | appeal elite F_ss {h['app_F_ss']:8.3f} cost {h['app_cost']:5.1f} "
                  f"EFPD {h['app_L_efpd']:6.1f} F_ref {h['app_F_ref']:8.3f}", flush=True)

    update(pop, res)
    for gen in range(n_gen):
        Fss, A = scores(res)
        w = np.array([r["F_ss_sel"] for r in res])
        elite = int(np.argmax(Fss))
        sexy = appeal_pick(Fss, A, top_k)
        new = [pop[elite]]
        lineage = [(elite, None, False, None)]
        if sexy != elite:
            new.append(pop[sexy])
            lineage.append((sexy, None, False, None))
        median_A = np.median(A)
        n_ep, n_top = 0, 0
        while len(new) < pop_size:
            if rng.random() < p_elite:
                a = elite
                b = choose_mate(rng, w, A, k_mate, exclude=elite)
                n_ep += 1
                n_top += A[b] > median_A
            else:
                a = int(rng.choice(pop_size, p=w / w.sum()))
                b = choose_mate(rng, w, A, rest_k) if rest_k > 1 else int(rng.choice(pop_size, p=w / w.sum()))
            crossed = rng.random() < p_cross
            kids = R.crossover(lay, rng, pop[a], pop[b]) if crossed else (pop[a].copy(), pop[b].copy())
            for kid, (pa, pb) in zip(kids, ((a, b), (b, a))):
                mv = None
                if rng.random() < p_mut:
                    kid, mv = R.mutate(lay, rng, kid)
                if len(new) < pop_size:
                    new.append(kid)
                    lineage.append((int(pa), int(pb) if crossed else None, bool(crossed), mv))
        old_pop, old_res = pop, res
        pop = new
        res = annotate(ev(pop), appeal)
        update(pop, res, n_ep, n_top / n_ep if n_ep else float("nan"))
        if hook is not None:
            hook(gen + 1, old_pop, old_res, pop, res, lineage)
    Fss, A = scores(res)
    f = appeal_pick(Fss, A, top_k)
    return dict(final=(pop[f], res[f]), population=list(zip(pop, res)), fitness_best=best_fit[0],
                history=history, n_eval=ev.n_eval, time_s=time.perf_counter() - t0, layout=lay, seed=seed,
                settings=dict(pop=pop_size, gen=n_gen, pc=p_cross, pm=p_mut, cycles=n_cycles, top_k=top_k,
                              p_elite=p_elite, k_mate=k_mate, rest_k=rest_k, appeal=appeal))


def pareto_front(Fss, A):
    """Indices of the designs no other design beats in both F_ss and appeal (>= in both, > in one)."""
    idx = []
    for i in range(len(Fss)):
        dom = (Fss >= Fss[i]) & (A >= A[i]) & ((Fss > Fss[i]) | (A > A[i]))
        if not dom.any():
            idx.append(i)
    return idx
