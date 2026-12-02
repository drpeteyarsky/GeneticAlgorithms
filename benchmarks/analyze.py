"""Summarize raw benchmark results: tables, significance tests and figures.

Usage:  python benchmarks/analyze.py [--raw results/confirmation/raw.json.gz] [--out results]
"""
import argparse
import gzip
import collections
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from scipy.stats import mannwhitneyu  # noqa: E402

import sys  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ssga import PROBLEMS  # noqa: E402

MAIN = ["GA-plain", "GA", "Lex", "EpsLex", "FeasFirst", "Weighted", "NSGA-II", "SSGA", "SSGA-anneal", "SSGA-2sex"]
SSGA_FAMILY = {"SSGA", "SSGA-anneal", "SSGA-2sex"}
BASELINES = ["GA-plain", "GA", "Lex", "EpsLex", "FeasFirst", "Weighted", "NSGA-II"]
# measure -> (label, lower is better)
MEASURES = {"best_c": ("best critical value", True),
            "s_acc": ("best nice-to-have among acceptable", True),
            "s_rel": ("best nice-to-have within tol of run's best", True),
            "hv": ("hypervolume", False)}
K_DEFAULT = 2
BLUE, GRAY, ORANGE, INK, INK2 = "#257de0", "#9a9a9a", "#f47230", "#191919", "#666666"


def a12(x, y):
    """Vargha-Delaney A: probability that a draw from x beats (is lower than) a draw from y, ties count half."""
    x, y = np.asarray(x), np.asarray(y)
    lt = (x[:, None] < y[None, :]).sum()
    eq = (x[:, None] == y[None, :]).sum()
    return (lt + 0.5 * eq) / (len(x) * len(y))


def holm(pvals):
    p = np.asarray(pvals, float)
    order = np.argsort(p)
    adj = np.empty_like(p)
    running = 0.0
    for rank, i in enumerate(order):
        running = max(running, (len(p) - rank) * p[i])
        adj[i] = min(1.0, running)
    return adj


def finite(v, worst):
    v = np.asarray(v, float)
    return np.where(np.isfinite(v), v, worst)


def fmt(x):
    if not np.isfinite(x):
        return "—"
    if x == 0:
        return "0"
    if abs(x) >= 100 or abs(x) < 1e-3:
        return f"{x:.3g}"
    return f"{x:.4f}" if abs(x) < 1 else f"{x:.3f}"


#: The value a row without ``model_version`` counts as (SPEC-TECH-001 5.7).
NOT_RECORDED = "not recorded"


def model_versions(rows):
    """Return {problem: {identifier or "not recorded": run count}} for the raw rows, identifiers in the
    order they first appear (SPEC-TECH-001 5.7)."""
    out = {}
    for r in rows:
        ids = out.setdefault(r["problem"], {})
        v = r.get("model_version") or NOT_RECORDED
        ids[v] = ids.get(v, 0) + 1
    return out


def _counts(ids):
    """Format {identifier: count} as "<id1> (<n1> runs), <id2> (<n2> runs)"."""
    return ", ".join(f"{v} ({n} runs)" for v, n in ids.items())


def _axis_scale(values, scale):
    """Return how one figure panel can show ``values`` on the ``scale`` it asks for (F-0323).

    Parameters: ``values``, the medians the panel plots (any nested sequence of floats; ``inf`` and
    ``nan`` allowed); ``scale``, ``"log"`` or ``"linear"``.
    Returns ``"skip"`` when no value is finite (nothing can be drawn, for example when no run of a
    short BWR run found a feasible loading, so every median is ``inf``); ``"linear"`` when a log scale
    was asked for but no finite value is above zero (matplotlib refuses a log axis then, with
    "Data cannot be log-scaled"); otherwise ``scale`` unchanged. Raises nothing.
    """
    v = np.asarray(values, float).ravel()
    v = v[np.isfinite(v)]
    if v.size == 0:
        return "skip"
    if scale == "log" and not np.any(v > 0):
        return "linear"
    return scale


def _fig1_panels(G, problems, ks):
    """Return the Figure 1 data: {problem: (pool sizes, [(values, label, asked scale), ...])}.

    One entry per problem, with the two panels of that problem: the median best critical value minus the
    optimum (log scale), and the median best nice-to-have within tolerance (log scale on T1 and T2,
    linear elsewhere). ``G`` maps (problem, algorithm) to rows; ``ks`` are the pool sizes to show.
    """
    out = {}
    for p in problems:
        bc, sr, kk = [], [], []
        for k in ks:
            rs = G.get((p, f'SSGA{{"k": {k}}}')) or (G[(p, "SSGA")] if k == K_DEFAULT else [])
            if rs:
                kk.append(k)
                bc.append(np.median([r["best_c"] for r in rs]))
                sr.append(np.median([r["s_rel"] for r in rs]))
        prob = PROBLEMS[p]
        out[p] = (kk, [(np.array(bc) - prob.c_star, "median best critical c", "log"),
                       (np.array(sr), "median best s (within tol)", "log" if p in ("T1", "T2") else "linear")])
    return out


#: Figure 2's algorithms and colours.
FIG2_SERIES = [("GA", GRAY), ("FeasFirst", ORANGE), ("SSGA", BLUE)]


def _fig2_panels(G, problems):
    """Return the Figure 2 data: {problem: [(panel label, asked scale, [(alg, colour, evals, medians)])]}.

    Two panels per problem: the median ``best_c`` trace and the median ``s_rel`` trace of the
    algorithms of ``FIG2_SERIES``, each on a log scale except on T4 (linear). ``G`` maps
    (problem, algorithm) to rows whose ``trace`` is points x (evals, best_c, s_acc, s_rel, hv).
    """
    out = {}
    for p in problems:
        panels = []
        for idx, lab in ((1, "median best critical c"), (3, "median best s (within tol)")):
            lines = []
            for alg, col in FIG2_SERIES:
                tr = np.array([r["trace"] for r in G[(p, alg)]], float)
                lines.append((alg, col, tr[0, :, 0], np.median(tr[:, :, idx], axis=0)))
            panels.append((lab, "log" if p != "T4" else "linear", lines))
        out[p] = panels
    return out


def figure_notes(G, problems, ks):
    """Return the results.md lines that say which figure panels are left empty or drawn linearly (F-0323).

    A panel whose plotted medians are all infinite is left empty; a log panel with no median above zero is
    drawn on a linear axis. Returns [] when every panel is drawn as usual.
    """
    notes = []
    fig1 = _fig1_panels(G, problems, ks) if ks else {}
    fig2 = _fig2_panels(G, problems)
    for name, panels in (("Figure 1 (fig1-mating-bias.png)", {p: [(v, lab, sc) for v, lab, sc in fig1[p][1]] for p in fig1}),
                         ("Figure 2 (fig2-convergence.png)", {p: [(np.array([m for *_, m in ls]), lab, sc)
                                                                  for lab, sc, ls in fig2[p]] for p in fig2})):
        for p in problems:
            for vals, lab, scale in panels.get(p, []):
                how = _axis_scale(vals, scale)
                if how == "skip":
                    notes.append(f"- {name}, {p}, {lab}: not plotted; every plotted median is infinite "
                                 "(no run reached a finite value).")
                elif how != scale:
                    notes.append(f"- {name}, {p}, {lab}: drawn on a linear axis, not a log axis; "
                                 "no plotted median is above zero.")
    return ["# Figures", ""] + notes + [""] if notes else []


def main(argv=None):
    """Write results.md, significance.json, model_versions.json and the figures for a raw results file.

    Before writing anything, refuses (exit code 2, message on standard error) when one problem's rows
    come from more than one model version, unless ``--allow-mixed-models`` is given (SPEC-TECH-001 5.7).
    ``argv`` defaults to sys.argv.
    """
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw", default="results/confirmation/raw.json.gz")
    ap.add_argument("--out", default="results")
    ap.add_argument("--allow-mixed-models", action="store_true",
                    help="combine runs of one problem that come from more than one model version")
    a = ap.parse_args(argv)
    with (gzip.open(a.raw, "rt") if a.raw.endswith(".gz") else open(a.raw)) as f:
        rows = json.load(f)["rows"]
    versions = model_versions(rows)
    mixed = {p: ids for p, ids in sorted(versions.items()) if len(ids) > 1}
    if mixed and not a.allow_mixed_models:
        for p, ids in mixed.items():
            print(f"error: results for {p} come from more than one model version: {_counts(ids)}; "
                  "analyse them separately, or pass --allow-mixed-models to combine them", file=sys.stderr)
        sys.exit(2)
    G = collections.defaultdict(list)
    for r in rows:
        G[(r["problem"], r["algorithm"])].append(r)
    problems = sorted({r["problem"] for r in rows})
    lines = ["Warning: results combine more than one model version (--allow-mixed-models): "
             + "; ".join(f"{p}: {_counts(ids)}" for p, ids in mixed.items()), ""] if mixed else []
    lines += ["# Benchmark results", "",
             f"Runs per configuration: {len(G[(problems[0], 'GA')])} (seeds {min(r['seed'] for r in rows)} to {max(r['seed'] for r in rows)}).  Values are medians over runs.  "
             "\"Acceptable\" is the share of runs whose final population holds at least one solution with "
             "c <= c_star + tol.  A dash means fewer than half of the runs found an acceptable solution.", ""]

    # ---- median table ------------------------------------------------------
    for p in problems:
        lines += [f"## {p}", ""]
        if set(versions.get(p, {})) != {NOT_RECORDED}:
            lines += [f"Model version: {_counts(versions[p])}", ""]
        lines += ["| Algorithm | best c | acceptable runs | best s (acceptable) | best s (within tol of own best c) | hypervolume | diversity |",
                  "|---|---|---|---|---|---|---|"]
        for alg in MAIN:
            rs = G[(p, alg)]
            if not rs:
                continue
            ok = np.mean([np.isfinite(r["s_acc"]) for r in rs])
            sacc = np.median(finite([r["s_acc"] for r in rs], np.inf))
            lines.append(f"| {alg} | {fmt(np.median([r['best_c'] for r in rs]))} | {ok:.0%} | {fmt(sacc)} | "
                         f"{fmt(np.median([r['s_rel'] for r in rs]))} | {fmt(np.median([r['hv'] for r in rs]))} | "
                         f"{fmt(np.median([r['diversity'] for r in rs]))} |")
        lines.append("")

    # ---- significance: each SSGA variant vs each baseline ------------------
    lines += ["# Significance tests", "",
              "Two-sided Mann-Whitney U tests of each SSGA variant against each baseline, Holm-corrected within each "
              "problem and measure.  A is the Vargha-Delaney effect size (probability the SSGA run is better; 0.5 = no "
              "difference, above 0.71 or below 0.29 is a large effect).  Runs with no acceptable solution count as the "
              "worst value for the acceptable-set measure.  Cells show A, with ▲ (SSGA significantly better), "
              "▼ (significantly worse) or a blank (not significant at 0.05).", ""]
    sig = {}
    for meas, (label, lower) in MEASURES.items():
        lines += [f"## {label} (`{meas}`)", "", "| Problem | SSGA variant | " + " | ".join(BASELINES) + " |",
                  "|---|---|" + "---|" * len(BASELINES)]
        for p in problems:
            for v in ["SSGA", "SSGA-anneal", "SSGA-2sex"]:
                x = np.array([r[meas] for r in G[(p, v)]], float)
                cells, ps, As = [], [], []
                for b in BASELINES:
                    y = np.array([r[meas] for r in G[(p, b)]], float)
                    worst = 1e300
                    xx, yy = (finite(x, worst), finite(y, worst)) if lower else (x, y)
                    if not lower:
                        xx, yy = -xx, -yy
                    pv = 1.0 if np.all(xx == xx[0]) and np.all(yy == xx[0]) else mannwhitneyu(xx, yy, alternative="two-sided").pvalue
                    ps.append(pv)
                    As.append(a12(xx, yy))
                adj = holm(ps)
                for b, A, q in zip(BASELINES, As, adj):
                    mark = ("▲" if A > 0.5 else "▼") if q < 0.05 else ""
                    cells.append(f"{A:.2f}{mark}")
                    sig[(meas, p, v, b)] = (A, q)
                lines.append(f"| {p} | {v} | " + " | ".join(cells) + " |")
        lines.append("")

    # ---- k sweep -----------------------------------------------------------
    ks = sorted({json.loads(alg[4:])["k"] for (p, alg) in G if alg.startswith("SSGA{")})
    if ks and K_DEFAULT not in ks:
        ks = sorted(ks + [K_DEFAULT])
    if ks:
        lines += ["# Mating-bias sweep (SSGA pool size k)", "",
                  "k = 1 is the GA; larger k means a stronger preference for attractive mates.  "
                  "Medians over runs.", "",
                  "| Problem | k | best c | acceptable runs | best s (within tol of own best c) |", "|---|---|---|---|---|"]
        for p in problems:
            for k in ks:
                rs = G.get((p, f'SSGA{{"k": {k}}}')) or (G[(p, "SSGA")] if k == K_DEFAULT else [])
                if not rs:
                    continue
                ok = np.mean([np.isfinite(r["s_acc"]) for r in rs])
                lines.append(f"| {p} | {k} | {fmt(np.median([r['best_c'] for r in rs]))} | {ok:.0%} | {fmt(np.median([r['s_rel'] for r in rs]))} |")
        lines.append("")

    tols = sorted({json.loads(alg[len("FeasFirst"):])["tol_scale"] for (p, alg) in G if alg.startswith("FeasFirst{")})
    if tols:
        lines += ["# Tolerance misspecification", "",
                  "FeasFirst and EpsLex are told the tolerance scaled by the factor shown; the measures still use the true "
                  "tolerance.  The SSGA does not use the tolerance at all.  Medians over runs.", "",
                  "| Problem | Algorithm | factor | best c | acceptable runs | best s (acceptable) |", "|---|---|---|---|---|---|"]
        for p in problems:
            for alg in ("FeasFirst", "EpsLex"):
                for f in sorted(tols + [1.0]):
                    rs = G[(p, alg)] if f == 1.0 else G[(p, f'{alg}{{"tol_scale": {f}}}')]
                    ok = np.mean([np.isfinite(r["s_acc"]) for r in rs])
                    sacc = np.median(finite([r["s_acc"] for r in rs], np.inf))
                    lines.append(f"| {p} | {alg} | {f:g} | {fmt(np.median([r['best_c'] for r in rs]))} | {ok:.0%} | {fmt(sacc)} |")
            rs = G[(p, "SSGA")]
            ok = np.mean([np.isfinite(r["s_acc"]) for r in rs])
            lines.append(f"| {p} | SSGA | n/a | {fmt(np.median([r['best_c'] for r in rs]))} | {ok:.0%} | {fmt(np.median(finite([r['s_acc'] for r in rs], np.inf)))} |")
        lines.append("")

    lines += figure_notes(G, problems, ks)

    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, "results.md"), "w").write("\n".join(lines))
    json.dump({"|".join(k): v for k, v in sig.items()}, open(os.path.join(a.out, "significance.json"), "w"))
    with open(os.path.join(a.out, "model_versions.json"), "w") as f:
        json.dump(versions, f, indent=1)
    figures(G, problems, ks, a.out)
    print("\n".join(lines))


def _style(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    ax.spines["left"].set_color(GRAY)
    ax.spines["bottom"].set_color(GRAY)
    ax.tick_params(colors=INK2, labelsize=8)
    ax.grid(axis="x", color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)


def figures(G, problems, ks, out):
    """Draw fig1-mating-bias.png (only when there is a pool-size sweep) and fig2-convergence.png into ``out``.

    A panel whose plotted medians are all infinite is left empty with a short note, and a log panel with
    no median above zero is drawn on a linear axis, so a short or failing BWR run still gets its figures
    instead of a traceback (F-0323). ``figure_notes`` states the same panels in results.md.
    ``G`` maps (problem, algorithm) to rows; ``ks`` are the pool sizes of the sweep. Returns nothing.
    """
    plt.rcParams.update({"font.size": 9, "text.color": INK, "axes.labelcolor": INK2})

    def _empty(ax):
        """Mark an axis that has nothing finite to draw."""
        ax.text(0.5, 0.5, "no finite median", transform=ax.transAxes, ha="center", va="center",
                fontsize=8, color=INK2)

    # Figure 1: effect of the mating-bias strength k (pool size) on both criteria
    if ks:
        fig1 = _fig1_panels(G, problems, ks)
        fig, axes = plt.subplots(2, len(problems), figsize=(3.3 * len(problems), 5.0), dpi=200, sharex=True)
        for j, p in enumerate(problems):
            kk, panels = fig1[p]
            prob = PROBLEMS[p]
            for i, (y, lab, scale) in enumerate(panels):
                ax = axes[i, j]
                how = _axis_scale(y, scale)
                if how == "skip":
                    _empty(ax)
                else:
                    ax.plot(kk, y, color=BLUE, lw=2, marker="o", ms=5, mec="white", mew=1.5)
                    if i == 0:
                        ax.axhline(prob.tol, color=GRAY, lw=1, ls="--")
                        ax.annotate("tolerance", (kk[-1], prob.tol), xytext=(0, 3), textcoords="offset points",
                                    ha="right", fontsize=7, color=INK2)
                    ax.set_yscale(how)
                _style(ax)
                ax.grid(axis="y", color="#e6e6e6", lw=0.8)
                if j == 0:
                    ax.set_ylabel(lab)
            axes[0, j].set_title(p + ("  (c minus optimum)" if prob.c_star else ""), fontsize=10, loc="left")
            axes[1, j].set_xlabel("pool size k (k = 1 is the GA)")
            axes[1, j].set_xscale("log", base=2)
            axes[1, j].set_xticks(kk)
            axes[1, j].set_xticklabels([str(k) for k in kk])
        fig.tight_layout()
        fig.savefig(os.path.join(out, "fig1-mating-bias.png"))
        plt.close(fig)

    # Figure 2: convergence of best c and s_rel for GA, FeasFirst and SSGA
    fig2 = _fig2_panels(G, problems)
    fig, axes = plt.subplots(2, len(problems), figsize=(3.3 * len(problems), 5.2), dpi=200, sharex=True)
    legend_ax = None
    for j, p in enumerate(problems):
        for i, (lab, scale, series) in enumerate(fig2[p]):
            ax = axes[i, j]
            how = _axis_scale([med for *_, med in series], scale)
            if how == "skip":
                _empty(ax)
            else:
                for alg, col, ev, med in series:
                    ax.plot(ev, med, color=col, lw=2, label=alg)
                ax.set_yscale(how)
                if legend_ax is None and i == 0:
                    legend_ax = ax
            _style(ax)
            ax.grid(axis="y", color="#e6e6e6", lw=0.8)
        axes[0, j].set_title(p, fontsize=10, loc="left")
        axes[1, j].set_xlabel("evaluations")
    axes[0, 0].set_ylabel("median best critical c")
    axes[1, 0].set_ylabel("median best s (within tol)")
    # The legend goes on the first top panel that has lines (an empty panel has nothing to label).
    if legend_ax is not None:
        legend_ax.legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig2-convergence.png"))
    plt.close(fig)


if __name__ == "__main__":
    main()
