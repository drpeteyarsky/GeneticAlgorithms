"""Compare two dumps of ``dump_default.py`` (MC-2a, MC-2b, MC-2f, MC-1h, MC-1i).

Usage: ``python -I compare_default.py <x200.npz> <x200.json> <xb.npz> <xb.json>``

Prints one line per check and ``ALL PASS`` or the failures; exit 0 when all pass, 1 otherwise.
Bit-identical means same dtype, shape and ``tobytes()``. ``model_version`` must differ only in the
version and data parts (form ``bwr-toy-<v>+data.<12 hex>``).
"""
import json, re, sys
import numpy as np
a, am, b, bm = np.load(sys.argv[1]), json.load(open(sys.argv[2])), np.load(sys.argv[3]), json.load(open(sys.argv[4]))
fail = []
if set(a.files) != set(b.files):
    fail.append(f"key sets differ: only X200 {sorted(set(a.files)-set(b.files))[:5]}, only XB {sorted(set(b.files)-set(a.files))[:5]}")
for k in sorted(set(a.files) & set(b.files)):
    x, y = a[k], b[k]
    if not (x.dtype == y.dtype and x.shape == y.shape and x.tobytes() == y.tobytes()):
        fail.append("array differs: " + k)
print(f"arrays compared: {len(set(a.files) & set(b.files))}")
rx = re.compile(r"^bwr-toy-\d+\.\d+\.\d+\+data\.[0-9a-f]{12}$")
for c in ("240", "560", "764"):
    for key in ("types", "n_cand", "AB", "rest", "rest_toybwr", "rest_ssga", "AB_toybwr", "AB_ssga"):
        ok = am[c][key] == bm[c][key]
        print(c, key, "equal" if ok else "DIFFER")
        if not ok: fail.append(f"{c} {key}")
    for k, v in bm[c].items():
        if k.endswith("model_version"):
            if not (rx.match(v) and rx.match(am[c][k]) and v == bm[c]["version"]):
                fail.append(f"{c} {k} form {v} / {am[c][k]}")
    print(c, "version", am[c]["version"], "->", bm[c]["version"])
print("ALL PASS" if not fail else "FAILURES:\n" + "\n".join(fail))
sys.exit(1 if fail else 0)
