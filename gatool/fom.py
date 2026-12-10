"""Figures of merit: the selection fitness, the SS appeal and F_ref from one table (spec Section 5.2).

``make_fitness(fom_cfg, model, model0)`` returns a callable fitness(m, r) for the GA evaluators in
``ssga.reference_ga`` and ``ssga.cpga``: it takes one cycle's ``evaluate_loading`` result r (arrays
over the population) and returns (P,) arrays: F (selection fitness, F0 + the fitness terms), F_raw,
the reference-normalized quantities f_k, f_pbpr, f_sdm, f_eoc, f_cost, F_ref (the reference GA
fitness with the default table and the per-core normalizations), appeal (sum of the appeal terms),
efpd_extrapolated (1.0 where toybwr extrapolated the cycle length past the depletion window, else 0.0;
``extrapolated``), and, per figure, its normalized value v_<name> and term t_<name>.
"""
import numpy as np

from .settings import DEFAULTS, FIGURES, SIGN

# The one PBPR limit of gatool (runner, compare and the pbpr terms use it).  PBPR is the peak bundle
# power divided by the data file's bundle_power_limit_MWt (figure_values), so the limit is 1 by
# definition and already follows the data file; reading a second number from it would add nothing.
PBPR_LIMIT = 1.0

#: toybwr's per-loading flag of an extrapolated cycle length in an evaluation result (toybwr 2.2.0 and later;
#: technical Section 3.3, [B7] T9).
EXTRAPOLATED_KEY = "L_extrapolated"


def extrapolated(m, r):
    """Per design, whether toybwr extrapolated the cycle length past the depletion window (technical Section 6,
    item 2; delta 9.3).

    Args:
        m: the model that produced r (the model of the problem, for the last scored cycle).
        r: one ``evaluate_loading`` result (arrays over the population).

    Returns:
        (P,) bool array: toybwr's own ``r["L_extrapolated"]`` where the result has it (2.2.0 and later), else
        toybwr's extrapolation condition ``keff[:, -1] >= m.k_target``, under which toybwr 2.0.0 and 2.1.0
        extrapolate too (F-0081, option 2).  Never None.

    Raises:
        KeyError if r has neither ``L_extrapolated`` nor ``keff`` (no toybwr version gives such a result).
    """
    return np.asarray(r.get(EXTRAPOLATED_KEY, r["keff"][:, -1] >= m.k_target), bool)


def window(m):
    """End of the depletion window of model m's problem, in EFPD (technical Section 6, item 1).

    Args:
        m: a ToyBWR (the model of the problem: toybwr sets ``n_steps`` per problem, 11 steps on a
            selection with a library type at 2.1.0, else the data file's ``cycle.n_steps``).

    Returns:
        ``m.n_steps * m.dE * m.efpd_per_gwdt`` (float): 684.78 EFPD with 7 steps, 1076.09 with 11, on the
        released files.  The tool fixes no window of its own.

    Raises:
        AttributeError if m lacks one of the three attributes (toybwr 2.0.0 and later have them).
    """
    return float(m.n_steps * m.dE * m.efpd_per_gwdt)


def norms(m):
    """Per-core normalizations: (reference cost in M$ per quarter core, target cycle length in EFPD).

    The reference cost is the fresh-fuel cost of the data file's reference pattern; it is rounded to
    1e-9 M$ so that the 240 core gives exactly the 28.8 the existing modules use (the float sum is
    28.799999999999997)."""
    # shortcut: the reference cost is rounded to 1e-9 M$ so the 240 core gives exactly 28.8 and the presets stay
    # bit-identical; far below any real cost difference; drop it only if the presets are re-baselined
    cost_ref = round(float(m.cand_cost[m.reference_pattern].sum()), 9)
    return cost_ref, float(m.data["cycle"]["target_EFPD"])


def lam(x, x_c):
    """ln x for x >= x_c and its tangent line at x_c below (the AFGA's lambda, with a configurable x_c)."""
    x = np.asarray(x, float)
    return np.where(x >= x_c, np.log(np.maximum(x, x_c)), np.log(x_c) + (x - x_c) / x_c)


def figure_values(m, r, cost_ref, target):
    """Normalized raw quantities of one cycle result r: f_k (P,), pbpr_states (P, n_lim), x_S (P,),
    f_eoc (P,), f_cost (P,), cost_per_efpd (P,), plus the reference GA's f_pbpr and f_sdm."""
    nl = r["n_lim"]
    f_k = np.abs(1.0 - r["keff_rod"][:, :nl]).mean(axis=1)
    pbpr_all = r["rpf_states"].max(axis=2) * m.p_assy / m.lim["bundle_power_limit_MWt"]
    ps = pbpr_all[:, :nl]
    sdm_min = m.lim["SDM_min"]
    f_eoc = r["L_efpd"] / target
    f_cost = r["cost"] / cost_ref
    return dict(f_k=f_k, pbpr_all=pbpr_all, ps=ps, sdm=r["sdm"], sdm_min=sdm_min, f_eoc=f_eoc, f_cost=f_cost,
                f_pbpr=np.maximum(0.0, ps / PBPR_LIMIT - 1.0).mean(axis=1),
                f_sdm=np.maximum(0.0, sdm_min - r["sdm"]) / sdm_min,
                # shortcut: the appeal floor 1e-6 on f_eoc is the SSGA's own guard against division by zero
                # (ssga_bwr.scores); keeps the ssga preset identical; change it only with a rerun of that preset
                cost_per_efpd=f_cost / np.maximum(f_eoc, 1e-6))


def term(name, fig, v):
    """Term of one figure (P,) with its form and weights; v from ``figure_values``.

    linear: sign * w * value, with the one-sided penalties of the reference GA for pbpr (mean or worst
    over the states) and sdm; asym (pbpr, sdm): -w_minus * penalty + w_plus * reward with the AFGA's
    log margin, x_P = 2 - PBPR per state and x_S = SDM / SDM_min."""
    form = fig["form"]
    if name == "pbpr":
        if form == "linear":
            over = np.maximum(0.0, v["ps"] / PBPR_LIMIT - 1.0)
            val = over.mean(axis=1) if fig.get("states", "mean") == "mean" else over.max(axis=1)
            return -fig["w"] * val, val
        lp = lam(2.0 - v["ps"], fig["x_c"])
        pen = np.maximum(0.0, -lp)
        pen = pen.mean(axis=1) if fig.get("states", "mean") == "mean" else pen.max(axis=1)
        rew = np.maximum(0.0, lp.min(axis=1))
        return -fig["w_minus"] * pen + fig["w_plus"] * rew, pen - rew
    if name == "sdm":
        if form == "linear":
            val = np.maximum(0.0, v["sdm_min"] - v["sdm"]) / v["sdm_min"]
            return -fig["w"] * val, val
        ls = lam(v["sdm"] / v["sdm_min"], fig["x_c"])
        pen, rew = np.maximum(0.0, -ls), np.maximum(0.0, ls)
        return -fig["w_minus"] * pen + fig["w_plus"] * rew, pen - rew
    val = {"k": v["f_k"], "eoc": v["f_eoc"], "cost": v["f_cost"], "cost_per_efpd": v["cost_per_efpd"]}[name]
    return (fig["w"] * val if SIGN[name] > 0 else -fig["w"] * val), val


def _sum(terms):
    """Sum of a list of (P,) arrays in order, starting from the first (keeps the reference GA's float
    order); zeros if the list is empty."""
    if not terms:
        return None
    s = terms[0]
    for t in terms[1:]:
        s = s + t
    return s


def make_fitness(fom, model, model0=None):
    """Build the fitness callable for one resolved [fom] section (see module docstring).

    Args:
        fom: the resolved [fom] section.
        model: the model of the problem (kept for the interface; the callable takes the model with each
            result).
        model0: the default model, whose reference pattern gives the per-core normalizations (with a
            fresh-type selection the problem's own model has none); None means ``model`` (no selection).

    Returns:
        fitness(m, r) -> dict of (P,) arrays, with attribute ``norms`` = (reference cost, target EFPD).

    Raises:
        Nothing here; ``norms`` fails if the normalizing model has no reference pattern (validate's E8).
    """
    cost_ref, target = norms(model if model0 is None else model0)
    ref_table = DEFAULTS["fom"]

    def fitness(m, r):
        """Selection fitness, appeal, F_ref and the figures of merit of one cycle result (arrays)."""
        v = figure_values(m, r, cost_ref, target)
        P = len(r["L_efpd"])
        fit, app, out = [], [], {}
        for name in FIGURES:
            fig = fom[name]
            t, val = term(name, fig, v)
            out[f"t_{name}"] = t
            out[f"v_{name}"] = val
            if fig["role"] in ("fitness", "both"):
                fit.append(t)
            if fig["role"] in ("appeal", "both"):
                app.append(t)
        F_raw = _sum(fit)
        F_raw = np.zeros(P) if F_raw is None else F_raw
        A = _sum(app)
        ref_terms = [term(n, ref_table[n], v)[0] for n in FIGURES if ref_table[n]["role"] == "fitness"]
        F_ref_raw = _sum(ref_terms)
        out.update(F=F_raw + fom["f0"], F_raw=F_raw, F_ref=F_ref_raw + ref_table["f0"], F_ref_raw=F_ref_raw,
                   appeal=np.zeros(P) if A is None else A,
                   f_k=v["f_k"], f_pbpr=v["f_pbpr"], f_sdm=v["f_sdm"], f_eoc=v["f_eoc"], f_cost=v["f_cost"],
                   pbpr_states=v["pbpr_all"],
                   # as float: the ssga evaluators copy every (P,) array of the fitness as float into each result
                   efpd_extrapolated=extrapolated(m, r).astype(float))
        return out

    fitness.norms = (cost_ref, target)
    return fitness
