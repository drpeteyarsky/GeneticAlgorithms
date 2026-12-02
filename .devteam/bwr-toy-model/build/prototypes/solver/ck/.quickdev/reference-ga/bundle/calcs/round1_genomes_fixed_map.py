"""Apply the fixed batch map to the round-1 best genomes and compare with the earlier diagnosis.

Purpose: Pete's diagnosis script (period-doubling-diagnosis.py, run before my change; output in
         evidence/period_doubling_diagnosis_before_change.log) showed that a fixed map makes the
         five round-1 best genomes settle.  Its map repair was a sketch (it repeats the old supply
         repair against the map's own counts and may change Region 2).  This script runs the same
         five genomes through my fixed_batch_map, with the exact repair order now in the module, for
         24 cycles with the under-relaxation off and on, so the two can be compared.
Inputs:  check/round-1/rerun-out/run_seed<N>.json (the round-1 best genomes, as the Checker's rerun
         saved them; the Builder's own round-1 out/ files were replaced by the new runs and were
         identical); data/bwr_toy_data.json.
Assumptions: the genome encoding did not change between rounds (it did not), so the saved genomes
         decode the same way apart from the map rule.
How to run (from the bundle root):  python3 calcs/round1_genomes_fixed_map.py
Prints one line per seed and setting; writes out/round1_genomes_fixed_map.txt.
"""
import json
import os
import sys

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BUNDLE, "src"))
from ssga import bwr_toy, reference_ga as R  # noqa: E402


def main():
    """Run the five round-1 best genomes for 24 cycles with the fixed map, relaxation off and on."""
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "data", "bwr_toy_data.json"))
    lay = R.Layout(m)
    gs = []
    for s in range(5):
        with open(os.path.join(BUNDLE, "check", "round-1", "rerun-out", f"run_seed{s}.json")) as f:
            gs.append(R.Genome(**json.load(f)["best_genome"]))
    lines = []
    for relax in (False, True):
        res = R.evaluate_population(lay, gs, n_cycles=24, keep_loadings=True, relax=relax)
        for s, r in enumerate(res):
            E = [ld["E0"] for ld in r["loadings"]]
            d = [float(np.abs(E[c] - E[c - 1]).max()) for c in (7, 15, 23)]
            L = r["cyc_L_efpd"]
            lines.append(f"seed {s} relax {'on ' if relax else 'off'} fresh/once/twice {r['n_fresh']}/{r['n_once']}/"
                         f"{r['n_twice']} (map changes {r['n_repair']})  EFPD c8 {L[7]:.1f} c16 {L[15]:.1f} "
                         f"c24 {L[23]:.1f}  max|dE| c7->8 {d[0]:.3f} c15->16 {d[1]:.3f} c23->24 {d[2]:.3f}")
    text = "\n".join(lines) + "\n"
    print(text)
    with open(os.path.join(BUNDLE, "out", "round1_genomes_fixed_map.txt"), "w") as f:
        f.write(text)


if __name__ == "__main__":
    main()
