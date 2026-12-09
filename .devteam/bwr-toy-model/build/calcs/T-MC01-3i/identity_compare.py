"""Compare two identity_worker.py outputs array by array (shape, dtype and bytes).

Usage: python -I identity_compare.py <a.npz> <b.npz>
Prints one line per core and problem and exits 1 on any difference.
"""
import sys
from collections import defaultdict
import numpy as np

a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
assert sorted(a.files) == sorted(b.files), "different key sets"
by_case, bad = defaultdict(list), 0
for k in sorted(a.files):
    x, y = a[k], b[k]
    same = x.shape == y.shape and x.dtype == y.dtype and x.tobytes() == y.tobytes()
    core, prob, what, key = k.split("|")
    by_case[(core, prob)].append((what, key, same))
    bad += not same
for (core, prob), rows in by_case.items():
    diff = [f"{w}/{k}" for w, k, s in rows if not s]
    n_eval = len([r for r in rows if r[0] != "meta"])
    print(f"{core} {prob}: {n_eval} output arrays (+ n_steps, version) compared; "
          + ("all bit-identical" if not diff else "DIFFER: " + ", ".join(diff)))
print("RESULT:", "PASS" if not bad else f"FAIL ({bad} arrays differ)")
sys.exit(1 if bad else 0)
