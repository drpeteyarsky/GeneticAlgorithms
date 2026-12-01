"""Checker round 2: C16 third part.  Bit-identity of evaluate_patterns between a copy of the user-original
bwr_toy.py (check/round-2/origpkg/orig_ssga, copied from /home/user/GeneticAlgorithms/ssga/) and src/ssga/bwr_toy.py,
on 40 random patterns (my seed) plus the reference pattern.  Run from the copy's root."""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "check", "round-2", "origpkg"))
sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from orig_ssga import bwr_toy as O  # noqa: E402
from ssga import bwr_toy as N  # noqa: E402

path = os.path.join("data", "bwr_toy_data.json")
mo, mn = O.ToyBWR(path), N.ToyBWR(path)
pats = [mo.decode(np.random.default_rng(2718).random((40, mo.n_cand))), mo.reference_pattern[None]]
ok = True
for pat in pats:
    ro, rn = mo.evaluate_patterns(pat), mn.evaluate_patterns(pat)
    diff = [k for k in ro if not ((ro[k] is None and rn[k] is None) or np.array_equal(np.asarray(ro[k]), np.asarray(rn[k])))]
    print(f"P={len(pat)}: {len(ro)} keys compared, keys differing: {diff}")
    ok &= not diff
print("C16 own bit-identity", "PASS" if ok else "FAIL")
