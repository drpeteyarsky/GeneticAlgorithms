"""Asymmetric fitness genetic algorithm (AFGA) on the toy BWR model (docs/afga/spec.md).

The AFGA is the reference GA (ssga/reference_ga.py) with one change: the peak bundle power ratio
(PBPR) and cold shutdown margin (SDM) terms of the fitness pass through a log of one plus the
fractional margin to the limit, with a small weight on the reward side and the reference weight on
the penalty side (spec Section 4, approved by Pete 2026-12-08):

    x_P,s = 2 - PBPR_s  (each depletion state s up to the target),   x_S = SDM / SDM_min  (BOC)
    lam(x) = ln x for x >= X_C;  ln X_C + (x - X_C) / X_C below X_C  (same value and slope at X_C)
    p_pbpr = mean_s max(0, -lam(x_P,s))     r_pbpr = max(0, lam(min_s x_P,s))
    p_sdm  = max(0, -lam(x_S))              r_sdm  = max(0, lam(x_S))
    F_AF = -100 f_k - W_MINUS (p_pbpr + p_sdm) + W_PLUS_PBPR r_pbpr + W_PLUS_SDM r_sdm
           + 1 f_eoc - 0.2 f_cost + F0

Everything else (genome, operators, selection with the floor, one elite, hall of fame, 75 x 75,
equilibrium evaluation) is the reference GA's own code.  Selection, the elite and the hall of fame
use F_AF (the result key "F"); every result also carries F_ref, the reference GA fitness of the same
design, and the AFGA parts, so the two fitness functions can be compared design by design.
"""
import numpy as np

from . import reference_ga as R

W_MINUS = 160.0             # penalty weight on both safety terms (= the reference GA's weight)
W_PLUS_PBPR = 1.0           # reward weight on the PBPR margin
W_PLUS_SDM = 0.2            # reward weight on the SDM margin
X_C = 0.5                   # below X_C the log continues as a straight line (PBPR 1.5, SDM 0.005)


def lam(x):
    """ln(x) for x >= X_C and its tangent line at X_C below X_C (defined for every real x)."""
    x = np.asarray(x, float)
    return np.where(x >= X_C, np.log(np.maximum(x, X_C)), np.log(X_C) + (x - X_C) / X_C)


def safety_parts(pbpr_states, sdm, sdm_min):
    """AFGA safety parts from the PBPR of each state up to the target, pbpr_states (P, n_lim), and
    the BOC SDM (P,).  Returns p_pbpr, r_pbpr, p_sdm, r_sdm, each (P,) and >= 0."""
    lp = lam(2.0 - np.asarray(pbpr_states, float))
    ls = lam(np.asarray(sdm, float) / sdm_min)
    return dict(p_pbpr=np.maximum(0.0, -lp).mean(axis=1), r_pbpr=np.maximum(0.0, lp.min(axis=1)),
                p_sdm=np.maximum(0.0, -ls), r_sdm=np.maximum(0.0, ls))


def combine(ref_terms, parts):
    """F_AF without F0 from the reference terms (f_k, f_eoc, f_cost) and the AFGA safety parts."""
    return (-R.W_K * ref_terms["f_k"] - W_MINUS * (parts["p_pbpr"] + parts["p_sdm"])
            + W_PLUS_PBPR * parts["r_pbpr"] + W_PLUS_SDM * parts["r_sdm"]
            + R.W_EOC * ref_terms["f_eoc"] - R.W_COST * ref_terms["f_cost"])


def fitness_terms(m, r):
    """AFGA fitness from one cycle's evaluate_loading result r (arrays over the population).

    Returns the reference GA's dict (fitness_terms) with F and F_raw replaced by the AFGA values,
    and adds F_ref and F_ref_raw (the reference values), the parts p_pbpr, r_pbpr, p_sdm, r_sdm,
    and dF = F - F_ref."""
    ft = R.fitness_terms(m, r)
    parts = safety_parts(ft["pbpr_states"][:, :r["n_lim"]], r["sdm"], m.lim["SDM_min"])
    F_raw = combine(ft, parts)
    out = dict(ft, F_ref=ft["F"], F_ref_raw=ft["F_raw"], F_raw=F_raw, F=F_raw + R.F0, **parts)
    out["dF"] = out["F"] - out["F_ref"]
    return out


def score_result(m, res):
    """AFGA fitness of a stored reference GA or CPGA result dict (needs pbpr_states, sdm, f_k, f_eoc,
    f_cost).  The states up to the target are the first n_lim of pbpr_states, where n_lim is the
    model's fixed count (toybwr evaluate_loading).  Returns a dict of F_AF and the parts."""
    n_lim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
    ps = np.asarray(res["pbpr_states"], float)[None, :n_lim]
    parts = {k: float(v[0]) for k, v in safety_parts(ps, np.array([res["sdm"]]), m.lim["SDM_min"]).items()}
    F = float(combine({k: res[k] for k in ("f_k", "f_eoc", "f_cost")}, parts)) + R.F0
    return dict(F_AF=F, **parts)


def run(seed=0, **kw):
    """Run the AFGA: the reference GA's run with the AFGA fitness.  Same arguments and return value
    as reference_ga.run; result key "F" is F_AF and "F_ref" is the reference fitness."""
    return R.run(seed=seed, fitness=fitness_terms, **kw)
