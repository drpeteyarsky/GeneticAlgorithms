"""Compare a candidate baseline pair with a reference pair by the FINAL 3 rule (proof 1 of T-MC02-3).

Usage: python compare_baselines.py <candidate stem> <reference stem>

Every array: same names, shapes, dtypes and bytes. Metadata: only the fields named in ALLOWED may
differ; the environment fields are printed if they differ, not judged; seeds, cases, CLI text and
commit_source must be equal. Exit 0 on PASS, 1 on any difference.
"""
import json
import sys

import numpy as np

ALLOWED = {"identifier", "model_version", "data_files", "commit", "date_utc", "decision"}
ENV = {"python", "numpy", "scipy", "platform", "machine", "blas"}


def main(cand, ref):
    """Print the comparison; return 0 on PASS, 1 otherwise."""
    a, b = np.load(cand + ".npz"), np.load(ref + ".npz")
    ok = True
    if sorted(a.files) != sorted(b.files):
        print("array names differ:", sorted(set(a.files) ^ set(b.files)))
        ok = False
    bad = [k for k in sorted(set(a.files) & set(b.files))
           if not (a[k].shape == b[k].shape and a[k].dtype == b[k].dtype and a[k].tobytes() == b[k].tobytes())]
    print(f"arrays: {len(a.files)} candidate, {len(b.files)} reference; not byte-identical: {bad or 'none'}")
    ok &= not bad
    ma, mb = json.load(open(cand + ".json")), json.load(open(ref + ".json"))
    keys = sorted(set(ma) | set(mb))
    for k in keys:
        if ma.get(k) == mb.get(k):
            continue
        kind = "allowed" if k in ALLOWED else "environment (not judged)" if k in ENV else "NOT ALLOWED"
        va, vb = json.dumps(ma.get(k))[:160], json.dumps(mb.get(k))[:160]
        print(f"metadata {k!r} differs ({kind}):\n    candidate {va}\n    reference {vb}")
        if kind == "NOT ALLOWED":
            ok = False
    for k in ("seeds", "cases", "cli", "commit_source"):
        print(f"metadata {k!r} equal: {ma.get(k) == mb.get(k)}")
    print("RESULT:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1], sys.argv[2]))
