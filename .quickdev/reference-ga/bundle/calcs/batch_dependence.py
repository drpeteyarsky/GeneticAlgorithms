"""Measure how much a genome's fitness depends on the other genomes in its evaluation batch.

Purpose: the toy model's iterative solvers stop on a tolerance over the whole batch, so a genome's
         F can change slightly with the batch it is evaluated in.  The round-1 check found up to
         8.7e-5 in F, larger than the 1e-6 I had stated.  I measure the size here with the fixed
         batch map, to state it correctly in the README.
Inputs:  the toy model and data file in the bundle (data/bwr_toy_data.json); 20 random genomes
         (seed 555, a seed no GA run uses) and the reference genome.
Assumptions: a batch of 75 (one GA population) and a batch of 1 are the two extremes that matter.
How to run (from the bundle root):  python3 calcs/batch_dependence.py
Prints the largest and median |F(alone) - F(in a batch of 75)| and writes out/batch_dependence.json.
"""
import json
import os
import sys

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BUNDLE, "src"))
from ssga import bwr_toy, reference_ga as R  # noqa: E402


def main():
    """Evaluate 21 genomes alone and inside a batch of 75; report the differences in F."""
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "data", "bwr_toy_data.json"))
    lay = R.Layout(m)
    rng = np.random.default_rng(555)
    test = [R.reference_genome(lay)] + [R.random_genome(lay, rng) for _ in range(20)]
    others = [R.random_genome(lay, rng) for _ in range(75 - len(test))]
    in_batch = R.evaluate_population(lay, test + others)[:len(test)]
    alone = [R.evaluate_population(lay, [g])[0] for g in test]
    dF = np.array([abs(a["F"] - b["F"]) for a, b in zip(alone, in_batch)])
    dE = np.array([abs(a["L_efpd"] - b["L_efpd"]) for a, b in zip(alone, in_batch)])
    out = dict(n=len(test), max_abs_dF=float(dF.max()), median_abs_dF=float(np.median(dF)),
               max_abs_dEFPD=float(dE.max()), dF=dF.tolist())
    with open(os.path.join(BUNDLE, "out", "batch_dependence.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(f"{len(test)} genomes, alone vs in a batch of 75: max |dF| = {dF.max():.2e}, "
          f"median |dF| = {np.median(dF):.2e}, max |dEFPD| = {dE.max():.2e}")


if __name__ == "__main__":
    main()
