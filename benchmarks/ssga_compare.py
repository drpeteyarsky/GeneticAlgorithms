"""Compare the SSGA variants with the reference GA on the toy BWR (results/ssga-bwr/).

Usage (from the repository root, after run_reference_ga.py --out results/ssga-bwr/reference-ga and
run_ssga.py with tags "" (defaults), "_cost", "_strong" and "_noappeal"):
    python3 benchmarks/ssga_compare.py
Writes results/ssga-bwr/comparison/comparison.txt and the figures in docs/ssga-bwr/figures/.
Stops if the run files carry more than one model identifier.
"""
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "results", "ssga-bwr")
FIG = os.path.join(ROOT, "docs", "ssga-bwr", "figures")
SEEDS = range(10)
VARIANTS = [  # (label, file pattern, colour) -- colours: categorical slots 1-5 of the dataviz palette
    ("Reference GA", os.path.join("reference-ga", "run_seed{s}.json"), "#257de0"),
    ("SSGA, elite mating only", "run_seed{s}_noappeal.json", "#f47230"),
    ("SSGA, cost appeal", "run_seed{s}_cost.json", "#00b894"),
    ("SSGA, strong cost appeal", "run_seed{s}_strong.json", "#f2a600"),
    ("SSGA, cost-per-energy appeal", "run_seed{s}.json", "#ee7fac"),
]
W_COST = 0.2


def load():
    """Return {label: list of run dicts}, each with 'design' (the reported design) and 'curve' (F_ref of
    the fitness elite by generation)."""
    out, models = {}, set()
    for lab, pat, _ in VARIANTS:
        runs = []
        for s in SEEDS:
            d = json.load(open(os.path.join(RES, pat.format(s=s))))
            models.add(d["model_version"])
            if "final" in d:
                des = d["final"]
                curve = [h["fit_F_ref"] for h in d["history"]]
            else:
                des = dict(d["best"])
                des["F_ss"] = des["F"] + W_COST * des["f_cost"]
                curve = [h["best_F"] for h in d["history"]]
            runs.append(dict(seed=s, design=des, curve=np.array(curve)))
        out[lab] = runs
    if len(models) != 1:
        sys.exit(f"error: the run files carry more than one model identifier: {sorted(models)}")
    return out, models.pop()


def welch(a, b):
    """Welch t statistic of mean(a) - mean(b)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    return (a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))


def main():
    """Write the comparison text and the two figures."""
    data, model = load()
    keys = ("F", "F_ss", "L_efpd", "cost", "pbpr", "sdm", "n_fresh", "n_A", "n_B")
    L = [f"SSGA comparison on the 240-bundle toy core, seeds {list(SEEDS)}; model {model}",
         "Reported design: reference GA = best of its hall of fame (by F); SSGA = most appealing of the 10",
         "fittest designs of the final generation.  F = reference GA fitness (with cost); F_ss = without cost.", ""]
    L.append(f"{'variant':26s} " + " ".join(f"{k:>14s}" for k in keys) + "   M$/100 EFPD")
    for lab, runs in data.items():
        row = []
        for k in keys:
            v = np.array([r["design"][k] for r in runs], float)
            row.append(f"{v.mean():7.3f}+-{v.std(ddof=1):5.3f}" if k not in ("n_fresh", "n_A", "n_B") else f"{v.mean():14.1f}")
        cpe = np.array([100 * r["design"]["cost"] / r["design"]["L_efpd"] for r in runs])
        L.append(f"{lab:30s} " + " ".join(f"{x:>14s}" for x in row) + f"   {cpe.mean():.3f}+-{cpe.std(ddof=1):.3f}")
    L += ["", "Welch t against the reference GA (|t| > 2.1 is roughly significant at 5% for 10 vs 10 seeds):"]
    ref = data["Reference GA"]
    for lab, runs in list(data.items())[1:]:
        L.append(f"  {lab:30s} " + "  ".join(
            f"{k} {welch([r['design'][k] for r in runs], [r['design'][k] for r in ref]):+5.2f}"
            for k in ("F", "F_ss", "L_efpd", "cost")))
    L += ["", "Per seed (F, EFPD, cost, PBPR):"]
    for s in SEEDS:
        L.append(f"  seed {s}: " + " | ".join(
            f"{lab.split(',')[-1].strip()[:13]:13s} {d['F']:.3f} {d['L_efpd']:5.1f} {d['cost']:4.1f} {d['pbpr']:.3f}"
            for lab, runs in data.items() for d in [runs[s]["design"]]))
    L += ["", "Mean F (reference GA fitness) of the fitness elite at generations 0, 10, 20, 40, 75:"]
    for lab, runs in data.items():
        c = np.mean([r["curve"] for r in runs], axis=0)
        L.append(f"  {lab:30s} " + " ".join(f"{c[g]:.3f}" for g in (0, 10, 20, 40, 75)))
    L.append(f"\nmodel: {model}")
    os.makedirs(os.path.join(RES, "comparison"), exist_ok=True)
    txt = "\n".join(L) + "\n"
    open(os.path.join(RES, "comparison", "comparison.txt"), "w").write(txt)
    print(txt)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#999999", "axes.labelcolor": "#191919",
                         "xtick.color": "#666666", "ytick.color": "#666666"})
    os.makedirs(FIG, exist_ok=True)
    # Figure 1: F of the fitness elite against generation (mean over seeds)
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    for lab, _, col in VARIANTS:
        c = np.mean([r["curve"] for r in data[lab]], axis=0)
        ax.plot(np.arange(len(c)), c, color=col, lw=2, label=lab)
    ax.set_xlabel("Generation")
    ax.set_ylabel("Reference GA fitness F of the fitness elite\n(mean over 10 seeds)")
    ax.set_ylim(797.5, 800.0)
    ax.grid(axis="y", color="#e5e5e5", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig2-fitness-vs-generation.png"))
    # Figure 2: cycle length against fresh-fuel cost of the reported designs
    fig, ax = plt.subplots(figsize=(7, 4.2), dpi=150)
    for (lab, _, col), mk in zip(VARIANTS, "osD^v"):
        x = [r["design"]["cost"] for r in data[lab]]
        y = [r["design"]["L_efpd"] for r in data[lab]]
        ax.scatter(x, y, s=46, color=col, marker=mk, edgecolor="white", linewidth=1.5, label=lab, zorder=3)
    ax.set_xlabel("Fresh-fuel cost per quarter core (M$)")
    ax.set_ylabel("Equilibrium cycle length (EFPD)")
    ax.grid(color="#e5e5e5", lw=0.8)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, "fig1-cost-vs-cycle-length.png"))


if __name__ == "__main__":
    main()
