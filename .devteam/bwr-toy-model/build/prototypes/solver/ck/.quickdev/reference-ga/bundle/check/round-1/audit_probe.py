"""Checker round 1, shortcut-audit probe: how often does a mutation move leave the decoded cycle-1
loading unchanged (silent move)?  Cycle 1 only, decode_cycle with the data-file inventory, 1000
random genomes per move.  Run from the copy's root."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
rng = np.random.default_rng(31337)
for move in range(6):
    silent = 0
    for _ in range(1000):
        g = R.random_genome(lay, rng)
        h, _ = R.mutate(lay, rng, g, move)
        a, b = R.decode_cycle(lay, g, lay.once0, lay.twice0), R.decode_cycle(lay, h, lay.once0, lay.twice0)
        silent += all(np.array_equal(a[k], b[k]) for k in ("batch", "type", "E0", "id"))
    print(f"move {move} ({R.MOVES[move]}): decoded cycle-1 loading unchanged in {silent} of 1000")
