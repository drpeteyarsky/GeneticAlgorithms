"""The sexual-selection GA (SSGA) and the baselines it is compared with.

All algorithms share the same initialization, SBX crossover, polynomial
mutation, population size, evaluation budget and elitism count, so that only
the selection scheme differs.  Both criteria are minimized: c is the critical
fitness and s is the nice-to-have score (lower s = more attractive).
"""
import numpy as np

from .operators import binary_tournament, lex_rank, polynomial_mutation, sbx
from .metrics import summarize


# ----------------------------------------------------------------------------
# Ranking rules for the generational baselines.  Each returns a rank per
# individual (0 = best).  Infeasible individuals always rank behind feasible
# ones and among themselves by violation (Deb's feasibility rules).
# ----------------------------------------------------------------------------

def rank_fitness(c, s, cv, prob, ctx):
    """Critical criterion only (standard GA, and the SSGA's survival rule)."""
    return lex_rank(cv, c)


def rank_lex(c, s, cv, prob, ctx):
    """Strict lexicographic: s only breaks exact ties in c."""
    return lex_rank(cv, c, s)


def _tiered(c, s, cv, threshold):
    ok = (cv <= 0) & (c <= threshold)
    tier = np.where(ok, 0, np.where(cv <= 0, 1, 2))
    key = np.where(ok, s, np.where(cv <= 0, c, cv))
    return lex_rank(tier, key)


def rank_eps_lex(c, s, cv, prob, ctx):
    """epsilon-lexicographic: individuals within tol of the population's best c are tied, then ranked by s."""
    feas = cv <= 0
    best = c[feas].min() if feas.any() else np.inf
    return _tiered(c, s, cv, best + prob.tol * ctx.get("tol_scale", 1.0))


def rank_feasibility_first(c, s, cv, prob, ctx):
    """Feasibility-first: 'c <= c_star + tol' is a hard requirement, then minimize s (Deb's rules)."""
    return _tiered(c, s, cv, prob.c_star + prob.tol * ctx.get("tol_scale", 1.0))


def rank_weighted(c, s, cv, prob, ctx):
    """Weighted sum c + w*s with a small weight on the nice-to-have criterion."""
    return lex_rank(cv, c + prob.weight * s)


# ----------------------------------------------------------------------------
# Generic generational GA with elitism and a pluggable mate-choice rule.
# ----------------------------------------------------------------------------

def _generational(prob, rng, pop, gens, rank_fn, mate="tournament", k=1, k_end=None,
                  elite_parent_share=0.0, two_sex=False, n_elite=5, trace_every=10, tol_scale=1.0):
    lo, hi = prob.lower, prob.upper
    X = lo + rng.random((pop, prob.n)) * (hi - lo)
    c, s, cv = prob.evaluate(X)
    sex = rng.integers(0, 2, pop) if two_sex else None
    trace = []
    for g in range(gens):
        if g % trace_every == 0:
            trace.append((g * pop, *summarize(prob, c, s, cv, scalars_only=True)))
        ctx = {"gen": g, "gens": gens, "tol_scale": tol_scale}
        r = rank_fn(c, s, cv, prob, ctx)
        order = np.argsort(r)
        elite = list(order[:n_elite])
        best_fit = int(np.argmin(lex_rank(cv, c)))  # always keep the best-by-fitness individual
        if best_fit not in elite:
            elite[-1] = best_fit
        elite = np.array(elite)
        n_off = pop - n_elite
        n_pairs = (n_off + 1) // 2

        if two_sex:
            choosers = np.flatnonzero(sex == 0)
            displays = np.flatnonzero(sex == 1)
            if len(choosers) == 0 or len(displays) == 0:
                choosers = displays = np.arange(pop)
        else:
            choosers = displays = None

        # first parent: chosen by fitness (or, with some probability, an elite)
        p1 = binary_tournament(r, n_pairs, rng, choosers)
        if elite_parent_share > 0:
            use_elite = rng.random(n_pairs) < elite_parent_share
            pool = elite if not two_sex else (np.intersect1d(elite, choosers) if np.intersect1d(elite, choosers).size else elite)
            p1[use_elite] = pool[rng.integers(0, len(pool), use_elite.sum())]

        # mate
        if mate == "tournament":
            p2 = binary_tournament(r, n_pairs, rng, displays)
        else:  # "attractive": most attractive of k candidates, each drawn by fitness tournament
            kk = k if k_end is None else int(round(k + (k_end - k) * g / max(1, gens - 1)))
            kk = max(1, kk)
            cand = binary_tournament(r, n_pairs * kk, rng, displays).reshape(n_pairs, kk)
            # attractiveness: lower s wins; infeasible candidates are never preferred over feasible ones
            score = np.where(cv[cand] <= 0, s[cand], np.inf)
            pick = np.argmin(score, axis=1)
            all_inf = ~np.isfinite(score).any(axis=1)
            pick[all_inf] = 0  # fall back to the first fitness-chosen candidate
            p2 = cand[np.arange(n_pairs), pick]

        kids = sbx(X[p1], X[p2], lo, hi, rng)[:n_off]
        kids = polynomial_mutation(kids, lo, hi, rng)
        kc, ks, kcv = prob.evaluate(kids)
        X = np.vstack([X[elite], kids])
        c = np.concatenate([c[elite], kc])
        s = np.concatenate([s[elite], ks])
        cv = np.concatenate([cv[elite], kcv])
        if two_sex:
            sex = np.concatenate([sex[elite], rng.integers(0, 2, n_off)])
    trace.append((gens * pop, *summarize(prob, c, s, cv, scalars_only=True)))
    return X, c, s, cv, trace


# ----------------------------------------------------------------------------
# NSGA-II (Deb et al. 2002) with constrained domination, (mu + lambda) survival.
# ----------------------------------------------------------------------------

def _dominates(c, s, cv):
    """Return D where D[i, j] is True when i constrained-dominates j."""
    fi, fj = cv[:, None] <= 0, cv[None, :] <= 0
    better_obj = ((c[:, None] <= c[None, :]) & (s[:, None] <= s[None, :]) &
                  ((c[:, None] < c[None, :]) | (s[:, None] < s[None, :])))
    return np.where(fi & fj, better_obj,
                    np.where(fi & ~fj, True,
                             np.where(~fi & fj, False, cv[:, None] < cv[None, :])))


def _fronts(c, s, cv):
    D = _dominates(c, s, cv)
    n_dom = D.sum(axis=0)
    rank = np.full(len(c), -1)
    f = 0
    current = np.flatnonzero(n_dom == 0)
    while current.size:
        rank[current] = f
        n_dom = n_dom - D[current].sum(axis=0)
        n_dom[rank >= 0] = -1
        current = np.flatnonzero(n_dom == 0)
        f += 1
    return rank


def _crowding(c, s, rank):
    d = np.zeros(len(c))
    for f in np.unique(rank):
        idx = np.flatnonzero(rank == f)
        if idx.size <= 2:
            d[idx] = np.inf
            continue
        for v in (c, s):
            o = idx[np.argsort(v[idx])]
            d[o[0]] = d[o[-1]] = np.inf
            span = v[o[-1]] - v[o[0]]
            if span > 0:
                d[o[1:-1]] += (v[o[2:]] - v[o[:-2]]) / span
    return d


def _nsga2(prob, rng, pop, gens, trace_every=10, **_):
    lo, hi = prob.lower, prob.upper
    X = lo + rng.random((pop, prob.n)) * (hi - lo)
    c, s, cv = prob.evaluate(X)
    rank = _fronts(c, s, cv)
    crowd = _crowding(c, s, rank)
    trace = []
    for g in range(gens):
        if g % trace_every == 0:
            trace.append((g * pop, *summarize(prob, c, s, cv, scalars_only=True)))
        key = lex_rank(rank, -crowd)
        n_pairs = (pop + 1) // 2
        p1 = binary_tournament(key, n_pairs, rng)
        p2 = binary_tournament(key, n_pairs, rng)
        kids = polynomial_mutation(sbx(X[p1], X[p2], lo, hi, rng)[:pop], lo, hi, rng)
        kc, ks, kcv = prob.evaluate(kids)
        X = np.vstack([X, kids]); c = np.concatenate([c, kc]); s = np.concatenate([s, ks]); cv = np.concatenate([cv, kcv])
        rank = _fronts(c, s, cv)
        crowd = _crowding(c, s, rank)
        keep = lex_rank(rank, -crowd).argsort()[:pop]
        X, c, s, cv = X[keep], c[keep], s[keep], cv[keep]
        rank = _fronts(c, s, cv)
        crowd = _crowding(c, s, rank)
    trace.append((gens * pop, *summarize(prob, c, s, cv, scalars_only=True)))
    return X, c, s, cv, trace


# ----------------------------------------------------------------------------
# Registry.  Each entry: (runner, keyword arguments).
# ----------------------------------------------------------------------------

# Every generational algorithm uses the same elite breeding (a share of first
# parents drawn from the elites), so that the only difference between the GA
# and the SSGA is how the second parent is chosen.  "GA-plain" leaves elite
# breeding out, to show how much of any gain comes from elite breeding alone.
ELITE_SHARE = 0.2
K_DEFAULT = 2  # SSGA pool size; chosen with the k sweep on seeds 0-30, confirmed on fresh seeds

ALGORITHMS = {
    "GA-plain":    (_generational, dict(rank_fn=rank_fitness)),
    "GA":          (_generational, dict(rank_fn=rank_fitness, elite_parent_share=ELITE_SHARE)),
    "Lex":         (_generational, dict(rank_fn=rank_lex, elite_parent_share=ELITE_SHARE)),
    "EpsLex":      (_generational, dict(rank_fn=rank_eps_lex, elite_parent_share=ELITE_SHARE)),
    "FeasFirst":   (_generational, dict(rank_fn=rank_feasibility_first, elite_parent_share=ELITE_SHARE)),
    "Weighted":    (_generational, dict(rank_fn=rank_weighted, elite_parent_share=ELITE_SHARE)),
    "NSGA-II":     (_nsga2, {}),
    "SSGA":        (_generational, dict(rank_fn=rank_fitness, mate="attractive", k=K_DEFAULT,
                                        elite_parent_share=ELITE_SHARE)),
    "SSGA-anneal": (_generational, dict(rank_fn=rank_fitness, mate="attractive", k=4, k_end=1,
                                        elite_parent_share=ELITE_SHARE)),
    "SSGA-2sex":   (_generational, dict(rank_fn=rank_fitness, mate="attractive", k=K_DEFAULT,
                                        elite_parent_share=ELITE_SHARE, two_sex=True)),
}


def run(problem, algorithm, seed=0, pop=100, gens=200, **overrides):
    """Run one algorithm on one problem; return (summary dict, trace, final population)."""
    runner, kw = ALGORITHMS[algorithm] if isinstance(algorithm, str) else algorithm
    kw = {**kw, **overrides}
    rng = np.random.default_rng(seed)
    X, c, s, cv, trace = runner(problem, rng, pop, gens, **kw)
    return summarize(problem, c, s, cv, X=X), trace, (X, c, s, cv)
