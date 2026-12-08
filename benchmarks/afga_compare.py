"""Comparison of the AFGA with the reference GA and the CPGA on toy model 2.0.0 (docs/afga/spec.md Section 7).

Inputs: results/afga/run_seed<s>.json and designs_seed<s>.json (benchmarks/run_afga.py --seeds 0 1 2 3 4);
results/cpga/reference-ga/run_seed<s>.json and results/cpga/run_seed<s>.json (the committed 2.0.0 runs);
results/afga/rescore/<ga>_designs_seed<s>.json (benchmarks/afga_rescore_runs.py: the same runs, every design
scored with both fitness functions).  Stops if the files carry more than one toy-model identifier.
Writes results/afga/comparison/: comparison.txt, comparison.json, fitness_vs_generation.png / .csv.
Run from the repository root:  python3 benchmarks/afga_compare.py   (a few seconds)
"""
import csv
import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ssga import afga as A, bwr_toy  # noqa: E402

SEEDS = range(5)
OD = os.path.join(ROOT, "results", "afga", "comparison")
GAS = ("reference", "cpga", "afga")
NAME = {"reference": "Reference GA", "cpga": "CPGA", "afga": "AFGA"}
COLOR = {"cpga": "#257de0", "reference": "#f47230", "afga": "#00b894"}   # CPGA and reference as in docs/cpga
RUN = {"reference": ("results", "cpga", "reference-ga"), "cpga": ("results", "cpga"), "afga": ("results", "afga")}


def load(*p):
    with open(os.path.join(ROOT, *p)) as f:
        return json.load(f)


def designs(ga, s):
    """(columns -> array) of every design of one run, both fitness values."""
    d = load("results", "afga", f"designs_seed{s}.json") if ga == "afga" else load("results", "afga", "rescore", f"{ga}_designs_seed{s}.json")
    a = np.array(d["rows"], float)
    c = {k: a[:, i] for i, k in enumerate(d["columns"])}
    if ga == "afga":
        c["F_AF"] = c["F"]
    return c, d["model_version"]


def main():
    m = bwr_toy.ToyBWR()
    ids = set()
    best_rows, curves, final = [], {}, {}
    for ga in GAS:
        for s in SEEDS:
            r = load(*RUN[ga], f"run_seed{s}.json")
            ids.add(r["model_version"])
            b = r["best"]
            if ga == "afga":
                F_af, F_ref = b["F"], b["F_ref"]
            else:
                F_af, F_ref = A.score_result(m, b)["F_AF"], b["F"]
            best_rows.append(dict(ga=ga, seed=s, F_ref=F_ref, F_AF=F_af, pbpr=b["pbpr"], sdm=b["sdm"], L_efpd=b["L_efpd"],
                                  cost=b["cost"], n_fresh=b["n_fresh"], n_once=b["n_once"], n_twice=b["n_twice"],
                                  resid_max=b["resid_max"], n_eval=r["n_eval"],
                                  meets=bool(b["pbpr"] <= 1.0 and b["sdm"] >= m.lim["SDM_min"])))
            c, mid = designs(ga, s)
            ids.add(mid)
            g = c["gen"].astype(int)
            G = g.max() + 1
            for key in ("F_ref", "F_AF"):
                curves.setdefault((ga, key), []).append([c[key][g == k].max() for k in range(G)])
            last = g == G - 1
            final.setdefault(ga, []).append(dict(
                frac_pbpr_ok=float((c["pbpr"][last] <= 1.0).mean()), med_pbpr=float(np.median(c["pbpr"][last])),
                med_sdm=float(np.median(c["sdm"][last])), med_L=float(np.median(c["L_efpd"][last])),
                best_ref_ever=float(c["F_ref"].max()), best_af_ever=float(c["F_AF"].max())))
    if len(ids) != 1:
        raise SystemExit(f"mixed toy-model identifiers: {sorted(ids)}")
    mid = ids.pop()
    os.makedirs(OD, exist_ok=True)
    L = [f"AFGA comparison, toy model {mid}, seeds 0-4, 75 x 75, 8 cycles", "",
         "Best design of each run (selected by the GA's own fitness; equilibrium, last cycle)",
         "GA            seed    F_ref     F_AF    PBPR      SDM    EFPD  cost  f/o/t     resid  meets"]
    for r in best_rows:
        L.append(f"{NAME[r['ga']]:13s} {r['seed']:4d} {r['F_ref']:8.3f} {r['F_AF']:8.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} "
                 f"{r['L_efpd']:7.1f} {r['cost']:5.1f} {r['n_fresh']:2d}/{r['n_once']:2d}/{r['n_twice']:2d} {r['resid_max']:7.4f}  "
                 f"{'yes' if r['meets'] else 'NO'}")
    L += ["", "Means over seeds (std); 'meets' = PBPR <= 1 and SDM >= 0.01",
          "GA            F_ref            F_AF             PBPR            SDM              EFPD          cost        meets"]
    summ = {}
    for ga in GAS:
        rr = [r for r in best_rows if r["ga"] == ga]
        f = lambda k: (float(np.mean([r[k] for r in rr])), float(np.std([r[k] for r in rr], ddof=1)))
        summ[ga] = {k: f(k) for k in ("F_ref", "F_AF", "pbpr", "sdm", "L_efpd", "cost", "n_fresh")}
        summ[ga]["meets"] = sum(r["meets"] for r in rr)
        sg = summ[ga]
        L.append(f"{NAME[ga]:13s} {sg['F_ref'][0]:8.3f} ({sg['F_ref'][1]:.3f})  {sg['F_AF'][0]:8.3f} ({sg['F_AF'][1]:.3f})  "
                 f"{sg['pbpr'][0]:.4f} ({sg['pbpr'][1]:.4f})  {sg['sdm'][0]:.4f} ({sg['sdm'][1]:.4f})  "
                 f"{sg['L_efpd'][0]:5.1f} ({sg['L_efpd'][1]:4.1f})  {sg['cost'][0]:4.1f} ({sg['cost'][1]:.1f})  {sg['meets']}/5")
    L += ["", "Final population (generation 75), means over seeds",
          "GA            share PBPR<=1  median PBPR  median SDM  median EFPD  best F_ref seen  best F_AF seen"]
    for ga in GAS:
        q = {k: float(np.mean([x[k] for x in final[ga]])) for k in final[ga][0]}
        summ[ga]["final"] = q
        L.append(f"{NAME[ga]:13s} {q['frac_pbpr_ok']:13.2f} {q['med_pbpr']:12.4f} {q['med_sdm']:11.4f} {q['med_L']:12.1f} "
                 f"{q['best_ref_ever']:16.3f} {q['best_af_ever']:15.3f}")
    L += ["", f"model: {mid}"]
    txt = "\n".join(L) + "\n"
    print(txt)
    open(os.path.join(OD, "comparison.txt"), "w").write(txt)
    json.dump(dict(best=best_rows, summary=summ, model_version=mid), open(os.path.join(OD, "comparison.json"), "w"), indent=1)
    # fitness vs generation
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.4))
    rows = []
    for a, key, title in ((ax[0], "F_ref", "(a) Reference GA fitness, F_ref"), (ax[1], "F_AF", "(b) AFGA fitness, F_AF")):
        for ga in GAS:
            y = np.array(curves[(ga, key)])
            gen = np.arange(y.shape[1])
            a.fill_between(gen, y.min(0), y.max(0), color=COLOR[ga], alpha=0.15, lw=0)
            a.plot(gen, y.mean(0), color=COLOR[ga], lw=2, label=NAME[ga])
            for k in gen:
                rows.append([key, ga, int(k), float(y[:, k].mean()), float(y[:, k].min()), float(y[:, k].max())])
        a.set_ylim(796, 801)
        a.set_xlabel("Generation")
        a.set_ylabel("Best fitness in the population")
        a.set_title(title, loc="left", fontsize=11)
        a.grid(color="#e5e5e5", lw=0.8)
        a.set_axisbelow(True)
        for sp in ("top", "right"):
            a.spines[sp].set_visible(False)
    ax[0].legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(OD, "fitness_vs_generation.png"), dpi=150)
    with open(os.path.join(OD, "fitness_vs_generation.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["fitness", "ga", "gen", "mean_best", "min_best", "max_best"])
        w.writerows(rows)


if __name__ == "__main__":
    main()
