"""C2a: Welch t of each preset (README long run, saved in rerun-out) vs the stored originals (copied
into check/round-1/originals/)."""
import glob, math
from common import load
RO = "check/round-1/rerun-out/out/long"
OR = "check/round-1/originals"
STORED = {"reference": [f"{OR}/reference-ga/multiseed_summary.json"],
          "cpga": [f"{OR}/cpga/multiseed_summary.json", f"{OR}/cpga-seeds5-9/multiseed_summary.json"],
          "afga": [f"{OR}/afga/multiseed_summary.json"], "ssga": [f"{OR}/ssga-bwr/multiseed_summary.json"],
          "specpga": [f"{OR}/specpga/multiseed_summary.json"]}
FIGS = [("F_ref", None), ("L_efpd", "L_efpd"), ("cost", "cost"), ("pbpr", "pbpr"), ("sdm", "sdm")]
def ms(x):
    n = len(x); m = sum(x) / n
    return m, sum((v - m) ** 2 for v in x) / (n - 1), n
def welch(a, b):
    ma, va, na = ms(a); mb, vb, nb = ms(b)
    den = math.sqrt(va / na + vb / nb)
    if den == 0:
        return 0.0 if ma == mb else float("inf")
    return (ma - mb) / den
allok = True
for p, files in STORED.items():
    st = [r for f in files for r in load(f)]
    runs = [load(f) for f in sorted(glob.glob(f"{RO}/{p}/run_seed*.json"))]
    sseeds = sorted(r["seed"] for r in st); gseeds = sorted(r["seed"] for r in runs)
    line = [f"{p:10s} seeds gatool {gseeds} stored {sseeds} same={gseeds == sseeds}"]
    ok = gseeds == sseeds
    for g, s in FIGS:
        a = [r["reported"][g] for r in runs]
        b = [(r["F_ref"] if p == "afga" else r["F"]) if g == "F_ref" else r[s] for r in st]
        t = welch(a, b)
        ok &= abs(t) < 2.1
        line.append(f"{g} t={t:+.3f} (gatool mean {ms(a)[0]:.4f}, stored mean {ms(b)[0]:.4f})")
    allok &= ok
    print("\n   ".join(line), "->", "PASS" if ok else "FAIL")
print("C2a:", "PASS" if allok else "FAIL")
