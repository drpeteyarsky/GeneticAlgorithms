"""Performance measures for a final (or intermediate) population."""
import numpy as np


def hypervolume_2d(c, s, ideal, ref):
    """Hypervolume (minimization) of points (c, s), normalized so the ideal-to-ref box has area 1."""
    sc = (np.asarray(c) - ideal[0]) / (ref[0] - ideal[0])
    ss = (np.asarray(s) - ideal[1]) / (ref[1] - ideal[1])
    m = (sc < 1) & (ss < 1)
    if not m.any():
        return 0.0
    pts = np.unique(np.stack([sc[m], ss[m]], axis=1), axis=0)
    pts = pts[np.argsort(pts[:, 0])]
    hv, best_s = 0.0, 1.0
    for x, y in pts:  # sweep in increasing c; each new lower s adds a strip
        if y < best_s:
            hv += (1.0 - x) * (best_s - y)
            best_s = y
    return hv


def summarize(prob, c, s, cv, X=None, scalars_only=False):
    """Return the run's headline measures.

    best_c       best feasible critical value (inf if none feasible)
    s_acc        best nice-to-have among acceptable solutions (c <= c_star + tol); inf if none
    s_rel        best nice-to-have among feasible solutions within tol of this run's own best c
    acc_frac     share of the population that is acceptable
    hv           normalized hypervolume of the feasible population in (c, s)
    """
    feas = cv <= 0
    best_c = float(c[feas].min()) if feas.any() else float("inf")
    acc = prob.acceptable(c, cv)
    s_acc = float(s[acc].min()) if acc.any() else float("inf")
    rel = feas & (c <= best_c + prob.tol)
    s_rel = float(s[rel].min()) if rel.any() else float("inf")
    hv = hypervolume_2d(c[feas], s[feas], prob.hv_ideal, prob.hv_ref) if feas.any() else 0.0
    if scalars_only:
        return best_c, s_acc, s_rel, hv
    out = dict(best_c=best_c, s_acc=s_acc, s_rel=s_rel, acc_frac=float(acc.mean()), hv=hv)
    if X is not None:
        span = prob.upper - prob.lower
        Z = (X - prob.lower) / span
        d = np.sqrt(((Z[:, None, :] - Z[None, :, :]) ** 2).sum(-1))
        out["diversity"] = float(d[np.triu_indices(len(Z), 1)].mean())
    return out
