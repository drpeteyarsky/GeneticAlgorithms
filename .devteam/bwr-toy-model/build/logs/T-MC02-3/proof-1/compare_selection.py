"""Compare two outputs of selection_identity.py (proof 1: every array byte-identical).

Usage: python compare_selection.py <old.npz> <new.npz>

Every array other than the ``model_version`` strings must have the same name, shape, dtype and bytes.
The identifiers are printed per case (they carry the version and data hash, so they differ by design).
Exit 0 on PASS, 1 otherwise.
"""
import sys

import numpy as np

a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
names_a = {k for k in a.files if not k.endswith("/model_version")}
names_b = {k for k in b.files if not k.endswith("/model_version")}
ok = names_a == names_b
if not ok:
    print("array names differ:", sorted(names_a ^ names_b))
bad = [k for k in sorted(names_a & names_b)
       if not (a[k].shape == b[k].shape and a[k].dtype == b[k].dtype and a[k].tobytes() == b[k].tobytes())]
cases = sorted({k.rsplit("/", 1)[0] for k in names_a})
rows = {c: sum(1 for k in names_a if k.startswith(c + "/")) for c in cases}
for c in cases:
    n = a[c + "/keff"].shape[0]
    print(f"{c}: {n} loadings, {rows[c]} arrays, identical: {not any(k.startswith(c + '/') for k in bad)}; "
          f"identifiers {a[c + '/model_version']} -> {b[c + '/model_version']}")
print(f"{len(names_a)} arrays compared; not byte-identical: {bad or 'none'}")
ok &= not bad
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
