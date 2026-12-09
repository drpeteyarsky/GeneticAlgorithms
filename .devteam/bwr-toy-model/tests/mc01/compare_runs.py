"""Compare two GA result folders (MC-R2c, MC-R2d, MC-R2e): every JSON file present in both, equal after
removing ``model_version``/identifier strings and wall-clock fields. Usage: ``python -I compare_runs.py <a> <b>``.
Exit 0 when all files are equal; prints each differing file and its first differing key path."""
import json, os, re, sys
IGN = re.compile(r"(time|wall|date|elapsed|seconds|host|commit|path|out)", re.I)
def norm(x, path=""):
    if isinstance(x, dict):
        return {k: norm(v, path + "/" + k) for k, v in x.items() if not IGN.search(k) and k != "model_version"}
    if isinstance(x, list):
        return [norm(v, path) for v in x]
    if isinstance(x, str):
        return re.sub(r"bwr-toy-[0-9][^ \"']*", "<ID>", x)
    return x
def first_diff(a, b, p=""):
    if type(a) != type(b): return p
    if isinstance(a, dict):
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k): return first_diff(a.get(k), b.get(k), p + "/" + k)
    if isinstance(a, list):
        if len(a) != len(b): return p + "[len]"
        for i, (x, y) in enumerate(zip(a, b)):
            if x != y: return first_diff(x, y, f"{p}[{i}]")
    return p
A, B = sys.argv[1], sys.argv[2]; bad = 0; n = 0
for root, _, files in os.walk(A):
    for f in sorted(files):
        if not f.endswith(".json"): continue
        pa = os.path.join(root, f); pb = os.path.join(B, os.path.relpath(pa, A))
        if not os.path.exists(pb): print("missing in B:", pb); bad += 1; continue
        a, b = norm(json.load(open(pa))), norm(json.load(open(pb))); n += 1
        if a != b: print("DIFF", os.path.relpath(pa, A), first_diff(a, b)); bad += 1
print(f"{n} files compared, {bad} differ"); sys.exit(1 if bad else 0)
