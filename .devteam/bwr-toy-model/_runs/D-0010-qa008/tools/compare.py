"""Compare the stored outputs of two copies of a notebook, cell by cell (text only; PNG compared by presence)."""
import json, sys, difflib, hashlib
a = json.load(open(sys.argv[1])); b = json.load(open(sys.argv[2]))
assert len(a["cells"]) == len(b["cells"])
def text(c):
    out = []
    for o in c.get("outputs", []):
        if o["output_type"] == "stream":
            out.append("".join(o["text"]))
        elif "data" in o:
            d = o["data"]
            out.append("".join(d.get("text/plain", "")))
            if "image/png" in d:
                out.append("[image/png %d chars]" % len("".join(d["image/png"])))
        elif o["output_type"] == "error":
            out.append("ERROR " + o["ename"] + ": " + o["evalue"])
    return "".join(out)
n_diff = 0
for i, (ca, cb) in enumerate(zip(a["cells"], b["cells"])):
    if ca["cell_type"] != "code":
        continue
    ta, tb = text(ca), text(cb)
    if ta != tb:
        n_diff += 1
        print(f"===== cell {i} differs")
        sys.stdout.writelines(difflib.unified_diff(ta.splitlines(True), tb.splitlines(True), "stored", "rerun", n=0))
    else:
        print(f"cell {i}: identical ({len(ta)} chars)")
print("cells with differing output:", n_diff)
