"""Choose the fitness offset F0 from the spread of F over random genomes.

Purpose: the mission says F0 is a constant chosen so that F is positive for nearly all genomes.
         I take "nearly all" to mean at least 99 % of random genomes (the GA's starting population),
         so F0 = the 1st percentile of -F_raw over random genomes, rounded up to the next 100.
Inputs:  the toy model and data file in src/ssga (copies of the user originals; physics unchanged)
         and src/ssga/reference_ga.py (equilibrium evaluation over 8 cycles, fitness without F0).
Assumptions: 375 random genomes (5 populations of 75, seed 12345, a seed no GA run uses) stand for
         "all genomes"; F0 is rounded to a round number so it does not look more precise than it is.
How to run (from the bundle root):  python3 calcs/choose_f0.py
Writes out/choose_f0.json and prints the percentiles of F_raw, the proposed F0 and the share of
random genomes with F = F_raw + F0 > 0.
"""
import json
import os
import sys

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BUNDLE, "src"))
from ssga import bwr_toy, reference_ga as R  # noqa: E402


def main():
    """Evaluate 375 random genomes, print the F_raw percentiles and the F0 rule's result."""
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "data", "bwr_toy_data.json"))
    lay = R.Layout(m)
    rng = np.random.default_rng(12345)
    Fr = []
    for _ in range(5):
        res = R.evaluate_population(lay, [R.random_genome(lay, rng) for _ in range(75)])
        Fr += [r["F_raw"] for r in res]
    Fr = np.array(Fr)
    pct = {p: float(np.percentile(Fr, p)) for p in (0, 1, 5, 25, 50, 75, 95, 100)}
    f0 = float(np.ceil(-pct[1] / 100.0) * 100.0)
    out = dict(n=len(Fr), percentiles_F_raw=pct, F0_rule=f0, share_positive_with_rule=float(np.mean(Fr + f0 > 0)),
               F0_in_module=R.F0, share_positive_with_module_F0=float(np.mean(Fr + R.F0 > 0)))
    os.makedirs(os.path.join(BUNDLE, "out"), exist_ok=True)
    with open(os.path.join(BUNDLE, "out", "choose_f0.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
