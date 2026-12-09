"""Compare two regression-baseline pairs (MC-R3b, MC-R3c, MC-R3d; TEST-PLAN-MC01 v1.1).

Usage: ``python -I compare_baselines.py <a.npz> <b.npz> [allowed,metadata,fields]``
(each ``.json`` sits next to its ``.npz``).

Checks: same array names, and for each array the same shape, dtype and ``tobytes()``; then lists every
metadata key whose value differs. Exit 0 when the arrays match and every differing key is in the allowed
list (default: identifier, model_version, data_files, commit, date_utc, decision and the environment fields).
"""
import json, sys
import numpy as np
a, b = sys.argv[1], sys.argv[2]
allowed = set(sys.argv[3].split(",")) if len(sys.argv) > 3 else {
    "identifier", "model_version", "data_files", "commit", "date_utc", "decision",
    "python", "numpy", "scipy", "platform", "machine", "blas"}
A, B = np.load(a), np.load(b)
ja, jb = json.load(open(a[:-4] + ".json")), json.load(open(b[:-4] + ".json"))
bad = []
if sorted(A.files) != sorted(B.files):
    bad.append("array names differ")
for k in sorted(set(A.files) & set(B.files)):
    x, y = A[k], B[k]
    if not (x.shape == y.shape and x.dtype == y.dtype and x.tobytes() == y.tobytes()):
        bad.append("array " + k)
print("arrays:", len(A.files), "/", len(B.files))
diff = sorted(k for k in set(ja) | set(jb) if ja.get(k) != jb.get(k))
print("metadata keys that differ:", diff)
for k in diff:
    if k not in allowed:
        bad.append("metadata " + k)
print("PASS" if not bad else "FAIL: " + "; ".join(bad[:20]))
sys.exit(1 if bad else 0)
