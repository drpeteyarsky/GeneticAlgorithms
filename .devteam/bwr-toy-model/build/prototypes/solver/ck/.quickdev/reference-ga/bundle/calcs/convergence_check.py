"""Check whether the GA's best designs reach an equilibrium, with and without exposure under-relaxation.

Purpose: the fitness scores cycle 8 only, so it is meaningful only if cycle 8 is close to the
         design's equilibrium.  With the earlier cycle-by-cycle supply repair the best designs
         cycled with period 2 or 3.  With the fixed batch map I want to know, for each seed's best
         design and for the data file's reference pattern: is the batch map the same in all cycles,
         how large is the BOC exposure change from cycle 7 to 8 and from cycle 15 to 16, and how
         much do the cycle length and F change between cycle 8 and cycle 16?  I run every case once
         with the under-relaxation off (the default, which the GA used) and once with it on.
Inputs:  out/run_seed<N>.json written by src/run_reference_ga.py --seeds 0 1 2 3 4 (best genomes);
         the toy model and data file in the bundle (data/bwr_toy_data.json).
Assumptions: 16 cycles are enough to see the long-run behaviour.  F at cycle 16 is the same
         fitness formula applied to cycle 16 instead of cycle 8.  All cases of one setting are
         evaluated in one batch (the batch dependence of the toy solver is about 1e-4 in F).
How to run (from the bundle root, after the multi-seed run):  python3 calcs/convergence_check.py
Writes out/convergence_check.txt and out/convergence_check.json.
"""
import glob
import json
import os
import re
import sys

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BUNDLE, "src"))
from ssga import bwr_toy, reference_ga as R  # noqa: E402


def cases(lay):
    """The reference genome and each saved seed's best genome (default runs, not _relax files)."""
    out = [("reference", R.reference_genome(lay))]
    paths = [p for p in glob.glob(os.path.join(BUNDLE, "out", "run_seed*.json"))
             if re.fullmatch(r"run_seed\d+\.json", os.path.basename(p))]
    for p in sorted(paths, key=lambda p: int(re.findall(r"\d+", os.path.basename(p))[0])):
        with open(p) as f:
            d = json.load(f)
        out.append((f"seed {d['seed']}", R.Genome(**d["best_genome"])))
    return out


def main():
    """Run every case for 8 and 16 cycles with relaxation off and on; print and save the table."""
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "data", "bwr_toy_data.json"))
    lay = R.Layout(m)
    cs = cases(lay)
    gs = [g for _, g in cs]
    lines = ["case       relax  map same all cycles  fresh/once/twice  max|dE| c7->8  c15->16   "
             "EFPD c8 / c16      F c8 / c16"]
    rows = []
    for relax in (False, True):
        r16 = R.evaluate_population(lay, gs, n_cycles=16, keep_loadings=True, relax=relax)
        r8 = R.evaluate_population(lay, gs, n_cycles=8, relax=relax)
        for (name, _), a, b in zip(cs, r16, r8):
            L = a["loadings"]
            same = all(np.array_equal(ld["batch"], L[0]["batch"]) for ld in L)
            d78 = float(np.abs(L[7]["E0"] - L[6]["E0"]).max())
            d1516 = float(np.abs(L[15]["E0"] - L[14]["E0"]).max())
            row = dict(case=name, relax=relax, map_same=same, n=(a["n_fresh"], a["n_once"], a["n_twice"]),
                       resid_7_8=d78, resid_15_16=d1516, efpd8=b["L_efpd"], efpd16=a["L_efpd"], F8=b["F"], F16=a["F"],
                       cyc_L_efpd=a["cyc_L_efpd"])
            rows.append(row)
            lines.append(f"{name:10s} {'on ' if relax else 'off'}    {str(same):5s}                "
                         f"{a['n_fresh']:2d}/{a['n_once']:2d}/{a['n_twice']:2d}          {d78:8.3f}  {d1516:8.3f}   "
                         f"{b['L_efpd']:6.1f} / {a['L_efpd']:6.1f}   {b['F']:8.3f} / {a['F']:8.3f}")
    text = "\n".join(lines) + "\n"
    print(text)
    with open(os.path.join(BUNDLE, "out", "convergence_check.txt"), "w") as f:
        f.write(text)
    with open(os.path.join(BUNDLE, "out", "convergence_check.json"), "w") as f:
        json.dump(rows, f, indent=1)


if __name__ == "__main__":
    main()
