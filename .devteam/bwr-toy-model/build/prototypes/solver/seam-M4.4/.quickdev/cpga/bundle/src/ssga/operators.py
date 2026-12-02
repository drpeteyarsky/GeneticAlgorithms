"""Variation and selection operators shared by every algorithm."""
import numpy as np


def sbx(P1, P2, lower, upper, rng, eta=15.0, pc=0.9):
    """Simulated binary crossover (Deb and Agrawal); returns two children per pair."""
    n_pairs, n = P1.shape
    C1, C2 = P1.copy(), P2.copy()
    do = rng.random(n_pairs) < pc
    mask = (rng.random((n_pairs, n)) < 0.5) & do[:, None]
    u = rng.random((n_pairs, n))
    beta = np.where(u <= 0.5, (2 * u) ** (1 / (eta + 1)), (1 / (2 * (1 - u))) ** (1 / (eta + 1)))
    c1 = 0.5 * ((1 + beta) * P1 + (1 - beta) * P2)
    c2 = 0.5 * ((1 - beta) * P1 + (1 + beta) * P2)
    C1[mask], C2[mask] = c1[mask], c2[mask]
    return np.clip(np.vstack([C1, C2]), lower, upper)


def polynomial_mutation(X, lower, upper, rng, eta=20.0, pm=None):
    """Polynomial mutation (Deb), applied gene by gene with probability pm (default 1/n)."""
    n = X.shape[1]
    pm = 1.0 / n if pm is None else pm
    Y = X.copy()
    mask = rng.random(X.shape) < pm
    u = rng.random(X.shape)
    d = np.where(u < 0.5, (2 * u) ** (1 / (eta + 1)) - 1, 1 - (2 * (1 - u)) ** (1 / (eta + 1)))
    Y[mask] = (X + d * (upper - lower))[mask]
    return np.clip(Y, lower, upper)


def binary_tournament(rank, n, rng, pool=None):
    """Return n indices chosen by binary tournament on rank (lower is better).

    If pool is given, contestants are drawn only from those indices."""
    pool = np.arange(len(rank)) if pool is None else np.asarray(pool)
    a = pool[rng.integers(0, len(pool), n)]
    b = pool[rng.integers(0, len(pool), n)]
    return np.where(rank[a] <= rank[b], a, b)


def lex_rank(*keys):
    """Rank (0 = best) by lexicographic order of the keys; the first key is most significant."""
    order = np.lexsort(tuple(reversed(keys)))
    r = np.empty(len(order), dtype=int)
    r[order] = np.arange(len(order))
    return r
