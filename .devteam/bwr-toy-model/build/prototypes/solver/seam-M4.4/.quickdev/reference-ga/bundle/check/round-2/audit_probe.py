"""Checker round 2, shortcut-audit probe.  With the fixed batch map, how often does each mutation move leave
the decoded cycle-1 loading unchanged, and how often do moves 4-6 (add fresh / once / twice) fail to raise
that batch's count in the repaired map?  1000 random genomes per move (my seed).  Run from the copy's root."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
rng = np.random.default_rng(4711)
for move in range(6):
    silent = noinc = 0
    for _ in range(1000):
        g = R.random_genome(lay, rng)
        h, _ = R.mutate(lay, rng, g, move)
        a, b = R.decode_cycle(lay, g, lay.once0, lay.twice0), R.decode_cycle(lay, h, lay.once0, lay.twice0)
        silent += all(np.array_equal(a[k], b[k]) for k in ("batch", "type", "E0", "id"))
        if move >= 3:
            c = move - 3
            noinc += (b["batch"] == c).sum() <= (a["batch"] == c).sum()
    extra = f"; repaired-map count of that batch not raised in {noinc} of 1000" if move >= 3 else ""
    print(f"move {move + 1} ({R.MOVES[move]}): decoded cycle-1 loading unchanged in {silent} of 1000{extra}")
