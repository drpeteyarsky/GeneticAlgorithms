"""Settling check of the best designs (mission item S3): are the 8-cycle scores settled values?

Purpose: the fitness scores cycle 8 only.  This runs each seed's best CPGA genome (results/cpga/run_seed<s>.json,
D_max frozen at 2) and best reference GA genome (results/cpga/reference-ga/run_seed<s>.json) for 8, 12, 16 and 24
cycles with the same map.  For each seed it reports the S3 quantities:
  resid(7->8)  = max over locations of the BOC exposure change from cycle 7 to cycle 8 (GWd/t), reported only;
  dF           = F(24 cycles) - F(8 cycles);       pass needs |dF| < 0.01;
  dEFPD        = EFPD(24 cycles) - EFPD(8 cycles); pass needs |dEFPD| < 2.
S3 is judged on the CPGA frozen-D_max rows only.  The reference GA rows, and the unfrozen-D_max arm
(results/cpga/unfrozen/run_seed<s>_unfrozen.json, if present), are shown for information with the same test.
Inputs: the run files above (made by benchmarks/run_cpga.py, benchmarks/run_reference_ga.py --log-pairs and
benchmarks/run_cpga.py --unfreeze, all under results/cpga/); ssga/data/bwr_toy_data.json.
Assumptions: all genomes of one GA are evaluated in one batch per cycle count (the toy model's solver
tolerance makes F depend on the batch by up to about 6e-4, far below the 0.01 limit).  The thresholds
0.01 in F and 2 EFPD are the mission's.
Run from the repository root:  python3 benchmarks/cpga_convergence_check.py   (about 1-2 min; writes
results/cpga/comparison/convergence_check.txt and .json)
"""
import json
import os
import sys

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repository root
sys.path.insert(0, BUNDLE)
from ssga import bwr_toy, cpga as C, reference_ga as R  # noqa: E402

SEEDS = (0, 1, 2, 3, 4)
CYCLES = (8, 12, 16, 24)
TOL_F, TOL_EFPD = 0.01, 2.0                 # mission S3 limits


def load(path):
    """Read a JSON file."""
    with open(path) as f:
        return json.load(f)


def main():
    """Evaluate the best genomes for several cycle counts, apply the S3 test per seed and write the tables."""
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "ssga", "data", "bwr_toy_data.json"))
    cl = C.CLayout(m)
    lay = cl.lay
    sets = []                                   # (label, evaluate function, genomes)
    cg, rg, ug = [], [], []
    for s in SEEDS:
        d = load(os.path.join(BUNDLE, "results", "cpga", f"run_seed{s}.json"))["best_genome"]
        cg.append(C.express(cl, C.Genome(d["dr"], d["dth"], d["u"], d["d"], d["dmax"])))
        d = load(os.path.join(BUNDLE, "results", "cpga", "reference-ga", f"run_seed{s}.json"))["best_genome"]
        rg.append(R.Genome(d["batch3"], d["ftype"], d["perm1"], d["perm2"]))
        p = os.path.join(BUNDLE, "results", "cpga", "unfrozen", f"run_seed{s}_unfrozen.json")
        if os.path.exists(p):
            d = load(p)["best_genome"]
            ug.append(C.express(cl, C.Genome(d["dr"], d["dth"], d["u"], d["d"], d["dmax"])))
    sets.append(("CPGA", lambda gs, n: C.evaluate_population(cl, gs, n), cg))
    sets.append(("reference", lambda gs, n: R.evaluate_population(lay, gs, n), rg))
    if len(ug) == len(SEEDS):
        sets.append(("CPGA-unfrozen", lambda gs, n: C.evaluate_population(cl, gs, n), ug))
    rows = []
    for n in CYCLES:
        for name, fn, gs in sets:
            for s, r in zip(SEEDS, fn(gs, n)):
                rows.append(dict(ga=name, seed=s, cycles=n, F=r["F"], L_efpd=r["L_efpd"], pbpr=r["pbpr"],
                                 resid_max=r["resid_max"], n_fresh=r["n_fresh"]))
    get = {(r["ga"], r["seed"], r["cycles"]): r for r in rows}
    verdict = []
    lines = ["S3 SETTLING TEST: best design of each seed run to 8 and 24 cycles with the same map.",
             "resid(7->8) = max BOC exposure change from cycle 7 to 8, GWd/t (reported, no limit); "
             f"dF = F(24) - F(8), pass if |dF| < {TOL_F:g}; dEFPD = EFPD(24) - EFPD(8), pass if |dEFPD| < {TOL_EFPD:g}.",
             "S3 is judged on the CPGA rows (D_max frozen at 2); the other rows are for information.", ""]
    for name, _, _ in sets:
        lines.append(f"{name}")
        lines.append("  seed  resid(7->8)  resid(23->24)      F(8)     F(24)        dF   EFPD(8)  EFPD(24)   dEFPD  "
                     "|dF|<0.01  |dEFPD|<2  settled")
        for s in SEEDS:
            a, b = get[(name, s, 8)], get[(name, s, 24)]
            dF, dL = b["F"] - a["F"], b["L_efpd"] - a["L_efpd"]
            okF, okL = abs(dF) < TOL_F, abs(dL) < TOL_EFPD
            verdict.append(dict(ga=name, seed=s, resid_7_8=a["resid_max"], resid_23_24=b["resid_max"], F8=a["F"],
                                F24=b["F"], dF=dF, EFPD8=a["L_efpd"], EFPD24=b["L_efpd"], dEFPD=dL, pass_F=okF,
                                pass_EFPD=okL, settled=okF and okL))
            lines.append(f"  {s:4d} {a['resid_max']:12.4f} {b['resid_max']:14.4f} {a['F']:9.4f} {b['F']:9.4f} {dF:+9.4f} "
                         f"{a['L_efpd']:9.1f} {b['L_efpd']:9.1f} {dL:+7.2f}  {'yes' if okF else 'NO':>9s}  "
                         f"{'yes' if okL else 'NO':>9s}  {'yes' if okF and okL else 'NO':>7s}")
        v = [x for x in verdict if x["ga"] == name]
        lines.append(f"  {name}: settled for {sum(x['settled'] for x in v)} of {len(v)} seeds; max |dF| "
                     f"{max(abs(x['dF']) for x in v):.4f}; max |dEFPD| {max(abs(x['dEFPD']) for x in v):.2f}")
        lines.append("")
    s3 = all(x["settled"] for x in verdict if x["ga"] == "CPGA")
    lines.append(f"S3 settling test (CPGA, D_max frozen at 2, seeds 0-4): {'PASS' if s3 else 'FAIL'}")
    lines += ["", "All cycle counts (F scored on the last cycle; resid = max BOC exposure change between the last two "
              "cycles, GWd/t)", "GA             seed  cycles        F     EFPD    PBPR   resid_max  fresh"]
    for r in sorted(rows, key=lambda r: ([x[0] for x in sets].index(r["ga"]), r["seed"], r["cycles"])):
        lines.append(f"{r['ga']:14s} {r['seed']:4d} {r['cycles']:7d} {r['F']:9.4f} {r['L_efpd']:7.1f} {r['pbpr']:7.4f} "
                     f"{r['resid_max']:10.4f} {r['n_fresh']:6d}")
    text = "\n".join(lines) + "\n"
    print(text)
    od = os.path.join(BUNDLE, "results", "cpga", "comparison")
    os.makedirs(od, exist_ok=True)
    with open(os.path.join(od, "convergence_check.txt"), "w") as f:
        f.write(text)
    with open(os.path.join(od, "convergence_check.json"), "w") as f:
        json.dump(dict(limits=dict(abs_dF=TOL_F, abs_dEFPD=TOL_EFPD), s3_pass=s3, per_seed=verdict, rows=rows), f,
                  indent=1)


if __name__ == "__main__":
    main()
