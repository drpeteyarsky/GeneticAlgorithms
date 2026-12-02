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
    plt.rcParams.update({"font.size": 9, "text.color": INK, "axes.labelcolor": INK2})
    # Figure 1: effect of the mating-bias strength k (pool size) on both criteria
    if ks:
        fig, axes = plt.subplots(2, len(problems), figsize=(3.3 * len(problems), 5.0), dpi=200, sharex=True)
        for j, p in enumerate(problems):
            bc, sr, kk = [], [], []
            for k in ks:
                rs = G.get((p, f'SSGA{{"k": {k}}}')) or (G[(p, "SSGA")] if k == K_DEFAULT else [])
                if rs:
                    kk.append(k)
                    bc.append(np.median([r["best_c"] for r in rs]))
                    sr.append(np.median([r["s_rel"] for r in rs]))
            prob = PROBLEMS[p]
            for i, (vals, lab) in enumerate(((bc, "median best critical c"), (sr, "median best s (within tol)"))):
                ax = axes[i, j]
                y = np.array(vals) - (prob.c_star if i == 0 else 0.0)
                ax.plot(kk, y, color=BLUE, lw=2, marker="o", ms=5, mec="white", mew=1.5)
                if i == 0:
                    ax.axhline(prob.tol, color=GRAY, lw=1, ls="--")
                    ax.annotate("tolerance", (kk[-1], prob.tol), xytext=(0, 3), textcoords="offset points",
                                ha="right", fontsize=7, color=INK2)
                if i == 0 or p in ("T1", "T2"):
                    ax.set_yscale("log")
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

    # Figure 2: convergence of best c and s_rel for GA, best SSGA, EpsLex, NSGA-II
    series = [("GA", GRAY), ("FeasFirst", ORANGE), ("SSGA", BLUE)]
    fig, axes = plt.subplots(2, len(problems), figsize=(3.3 * len(problems), 5.2), dpi=200, sharex=True)
    for j, p in enumerate(problems):
        for alg, col in series:
            tr = np.array([r["trace"] for r in G[(p, alg)]], float)  # runs x points x (evals, best_c, s_acc, s_rel, hv)
            ev = tr[0, :, 0]
            for i, idx in enumerate((1, 3)):
                med = np.median(tr[:, :, idx], axis=0)
                axes[i, j].plot(ev, med, color=col, lw=2, label=alg)
        axes[0, j].set_title(p, fontsize=10, loc="left")
        for i in range(2):
            axes[i, j].set_yscale("log" if p != "T4" else "linear")
            _style(axes[i, j])
            axes[i, j].grid(axis="y", color="#e6e6e6", lw=0.8)
        axes[1, j].set_xlabel("evaluations")
    axes[0, 0].set_ylabel("median best critical c")
    axes[1, 0].set_ylabel("median best s (within tol)")
    axes[0, 0].legend(frameon=False, fontsize=7)
    fig.tight_layout()
    fig.savefig(os.path.join(out, "fig2-convergence.png"))
    plt.close(fig)


if __name__ == "__main__":
    main()
