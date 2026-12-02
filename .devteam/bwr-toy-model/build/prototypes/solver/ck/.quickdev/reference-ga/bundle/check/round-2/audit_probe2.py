"""Checker round 2, shortcut-audit probe 2.  Same as audit_probe.py for moves 4-6, but on genomes from the
rerun's hall of fame (out/run_seed0..4.json, relax off), which are what the GA works on late in a run:
how often does the repaired map's count of the named batch not rise?  200 draws per move.  Run from the copy's root."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
rng = np.random.default_rng(4712)
hof = [R.Genome(**h["genome"]) for s in range(5) for h in json.load(open(f"out/run_seed{s}.json"))["hof"]]
print("hall-of-fame genomes:", len(hof), "nominal vs repaired counts of the first five:",
      [(tuple(np.bincount(R.nominal_batch(lay, g), minlength=3)), tuple(np.bincount(R.fixed_batch_map(lay, g)[0], minlength=3)))
       for g in hof[:5]])
for move in (3, 4, 5):
    c = move - 3
    noinc = silent = 0
    for _ in range(200):
        g = hof[rng.integers(len(hof))]
        h, _ = R.mutate(lay, rng, g, move)
        a, b = R.fixed_batch_map(lay, g)[0], R.fixed_batch_map(lay, h)[0]
        noinc += (b == c).sum() <= (a == c).sum()
        silent += np.array_equal(a, b)
    print(f"move {move + 1} ({R.MOVES[move]}): repaired-map count not raised in {noinc} of 200; repaired map unchanged in {silent} of 200")
