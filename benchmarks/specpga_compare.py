"""Compare the SPECPGA with the reference GA, the CPGA and the SSGA on the 240-bundle toy core.

Usage (from the repository root, after the runs):
    python3 benchmarks/specpga_compare.py [--specpga results/specpga] [--tag ""] [--out results/specpga/comparison]
Sources (10 seeds each, all on the same toy model id, which the script checks):
    reference GA  results/ssga-bwr/reference-ga/run_seed<s>.json   (best of the hall of fame)
    CPGA          results/cpga/run_seed<0-4>.json and results/specpga/cpga-seeds5-9/run_seed<5-9>.json
    SSGA          results/ssga-bwr/run_seed<s>.json                 (cost-per-energy appeal; final design)
    SPECPGA       <specpga>/run_seed<s><tag>.json
F is the reference GA fitness for every GA (the SSGA's final design is scored on that scale too).
Writes comparison.txt and fig-fitness-vs-generation.png in --out.
"""
import argparse
import json
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEEDS = list(range(10))
GENS = (0, 10, 20, 24, 25, 26, 30, 40, 50, 60, 75)


def load(path):
    """Read one JSON file."""
    with open(path) as f:
        return json.load(f)


def gather(spec_dir, tag):
    """Return {name: list of (best result dict, best-F-by-generation list, model id)} for the four GAs."""
    out = {}
    rows = []
    for s in SEEDS:
        r = load(os.path.join(ROOT, "results", "ssga-bwr", "reference-ga", f"run_seed{s}.json"))
        rows.append((r["best"], [h["best_F"] for h in r["history"]], r["model_version"]))
    out["Reference GA"] = rows
    rows = []
    for s in SEEDS:
        d = os.path.join(ROOT, "results", "cpga") if s < 5 else os.path.join(ROOT, "results", "specpga", "cpga-seeds5-9")
        r = load(os.path.join(d, f"run_seed{s}.json"))
        rows.append((r["best"], [h["best_F"] for h in r["history"]], r["model_version"]))
    out["CPGA"] = rows
    rows = []
    for s in SEEDS:
        r = load(os.path.join(ROOT, "results", "ssga-bwr", f"run_seed{s}.json"))
        rows.append((r["final"], [h["fit_F_ref"] for h in r["history"]], r["model_version"]))
    out["SSGA"] = rows
    rows = []
    for s in SEEDS:
        r = load(os.path.join(spec_dir, f"run_seed{s}{tag}.json"))
        b = dict(r["best"], found_gen=r["found_gen"])
        rows.append((b, [h["best_F"] for h in r["history"]], r["model_version"], r["history"]))
    out["SPECPGA"] = rows
    return out


def welch(a, b):
    """Welch t statistic of the difference in means b - a."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    return (b.mean() - a.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b))


def main(argv=None):
    """Write the comparison table and figure.  Returns 0, or 2 if the model ids differ."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--specpga", default=os.path.join(ROOT, "results", "specpga"))
    ap.add_argument("--tag", default="")
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "specpga", "comparison"))
    a = ap.parse_args(argv)
    data = gather(a.specpga, a.tag)
    ids = {row[2] for rows in data.values() for row in rows}
    if len(ids) != 1:
        print(f"error: results come from different toy models: {sorted(ids)}", file=sys.stderr)
        return 2
    model = ids.pop()
    L = [f"SPECPGA comparison on the 240-bundle toy core, seeds {SEEDS}; model {model}",
         "Every GA: population 75, 75 generations (generation 0 = initial population), 8 cycles.",
         "Reported design: best of the hall of fame (reference GA, CPGA, SPECPGA); SSGA = its final design",
         "(most appealing of the 10 fittest, cost-per-energy appeal).  F = reference GA fitness.", ""]
    keys = ("F", "L_efpd", "cost", "pbpr", "sdm", "n_fresh", "n_A")
    L.append(f"{'GA':14s}" + "".join(f"{k:>18s}" for k in keys) + "   M$/100 EFPD")
    vals = {}
    for name, rows in data.items():
        v = {k: np.array([r[0][k] for r in rows], float) for k in keys}
        v["cpe"] = 100 * v["cost"] / v["L_efpd"]
        vals[name] = v
        L.append(f"{name:14s}" + "".join(f"{v[k].mean():10.3f}+-{v[k].std(ddof=1):6.3f}" for k in keys)
                 + f"   {v['cpe'].mean():.3f}+-{v['cpe'].std(ddof=1):.3f}")
    L += ["", "Thermal limit and criticality of the reported designs (f_pbpr > 0 means PBPR above 1.0 in some state):"]
    for name, rows in data.items():
        fp = np.array([r[0]["f_pbpr"] for r in rows])
        fk = np.array([r[0]["f_k"] for r in rows])
        ok = fp == 0
        L.append(f"  {name:13s} designs over the limit {int((~ok).sum()):2d} of {len(rows)}; max PBPR {vals[name]['pbpr'].max():.3f}; "
                 f"mean f_k {fk.mean():.4f} (F penalty {100 * fk.mean():.2f}); mean 160 f_pbpr {160 * fp.mean():.2f}; "
                 f"mean F of designs within the limit {vals[name]['F'][ok].mean() if ok.any() else float('nan'):.3f}")
    L += ["", "Welch t of the SPECPGA against each GA (|t| > 2.1 is roughly significant at 5% for 10 vs 10 seeds):"]
    for name in ("Reference GA", "CPGA", "SSGA"):
        L.append(f"  vs {name:13s} F {welch(vals[name]['F'], vals['SPECPGA']['F']):+.2f}   "
                 f"L_efpd {welch(vals[name]['L_efpd'], vals['SPECPGA']['L_efpd']):+.2f}   "
                 f"cost {welch(vals[name]['cost'], vals['SPECPGA']['cost']):+.2f}   "
                 f"M$/100 EFPD {welch(vals[name]['cpe'], vals['SPECPGA']['cpe']):+.2f}")
    L += ["", "Mean best F by generation " + " ".join(f"{g:>8d}" for g in GENS)]
    curves = {}
    for name, rows in data.items():
        c = np.array([r[1][:76] for r in rows], float)
        curves[name] = c
        L.append(f"  {name:23s} " + " ".join(f"{c[:, g].mean():8.3f}" for g in GENS))
    sp = data["SPECPGA"]
    hist = [r[3] for r in sp]
    debut = next(i for i, h in enumerate(hist[0]) if h["debut"])
    L += ["", f"SPECPGA debut (generation {debut}):"]
    pre = np.array([h[debut - 1]["best_F"] for h in hist])
    post = np.array([h[-1]["best_F"] for h in hist])
    med = np.array([h[debut]["median_F"] for h in hist])
    gain_at = np.array([h[debut]["best_F"] - h[debut - 1]["best_F"] for h in hist])
    found = np.array([r[0]["found_gen"] for r in sp])
    L.append(f"  best F before the debut {pre.mean():.3f}, at the end {post.mean():.3f} (gain {np.mean(post - pre):+.3f}); "
             f"seeds improved after the debut: {int(np.sum(post > pre + 1e-9))} of {len(sp)}")
    L.append(f"  a newcomer beat the elite in the debut generation itself in {int(np.sum(gain_at > 1e-9))} of {len(sp)} seeds; "
             f"median F of the debut generation {med.mean():.3f}")
    L.append(f"  generation in which the reported design was found: {sorted(found.tolist())}")
    L.append(f"  fresh design A in the reported design: {[int(r[0]['n_A']) for r in sp]} of "
             f"{[int(r[0]['n_fresh']) for r in sp]} fresh")
    L += ["", "Per seed (F, EFPD, cost):"]
    for i, s in enumerate(SEEDS):
        L.append(f"  seed {s}: " + " | ".join(f"{n[:8]:8s} {data[n][i][0]['F']:.3f} {data[n][i][0]['L_efpd']:5.1f} "
                                              f"{data[n][i][0]['cost']:4.1f}" for n in data))
    L += ["", f"model: {model}"]
    os.makedirs(a.out, exist_ok=True)
    text = "\n".join(L) + "\n"
    with open(os.path.join(a.out, "comparison.txt"), "w") as f:
        f.write(text)
    print(text)

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    colors = {"Reference GA": "#6b6b6b", "CPGA": "#2a6fdb", "SSGA": "#d9822b", "SPECPGA": "#1a9e5f"}
    fig, ax = plt.subplots(figsize=(7.5, 4.6), dpi=150)
    g = np.arange(76)
    for name, c in curves.items():
        m, s = c.mean(0), c.std(0, ddof=1) / np.sqrt(len(c))
        ax.plot(g, m, color=colors[name], lw=2, label=name)
        ax.fill_between(g, m - s, m + s, color=colors[name], alpha=0.15, lw=0)
    ax.axvline(debut, color="#1a9e5f", ls=":", lw=1)
    ax.text(debut + 0.8, ax.get_ylim()[0] + 0.1, "SPECPGA debut", color="#1a9e5f", fontsize=8)
    ax.set_xlabel("generation")
    ax.set_ylabel("best fitness F (mean of 10 seeds, band = 1 standard error)")
    ax.set_xlim(0, 75)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False, loc="lower right")
    ax.set_title(f"Best fitness by generation, 240-bundle toy core ({model})", fontsize=9)
    fig.tight_layout()
    fig.savefig(os.path.join(a.out, "fig-fitness-vs-generation.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
