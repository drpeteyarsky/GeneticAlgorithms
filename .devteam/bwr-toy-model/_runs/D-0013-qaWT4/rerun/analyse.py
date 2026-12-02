"""Apply CALC-007's own cell-74 functions to the WT-4 raw files and compare with the recorded readings."""
import json, os, hashlib, sys
import numpy as np
nb = json.load(open("/home/user/ga/.devteam/bwr-toy-model/build/calcs/CALC-007-solver-candidates.ipynb"))
src = "".join(nb["cells"][74]["source"])
start = src.index("def series_stats")
g = dict(np=np, json=json, os=os)
exec("from scipy.stats import chi2\nSIGMA_P, SIGMA_C = 0.0372, 0.0\nWORKER_SHA = 'fce0098619f912c798fc5cc09d4a19e96cc641379c413c9ce497551f97ac421a'\n" + src[start:], g)
RUN = "/home/user/ga/.devteam/bwr-toy-model/_runs/D-0013-qaWT4"
WIN = "/home/user/ga/.devteam/bwr-toy-model/build/prototypes/solver/windows-D-0013"
def load(p):
    rec = json.load(open(p)); return rec, {s["id"]: s for s in rec["series"]}, {(c["cfg"]["core"], c["cfg"]["P"], c["cfg"]["cycles"]): c for c in rec["configurations"]}
def reading(p, cost):
    rec, ser, cfg = load(p)
    c = cfg[(240, 75, 1)]
    st = [g["series_stats"](ser[i], cost=cost) for i in c["judged_series"]]
    return rec, c, st, g["judged_reading"](st)
for name, orig, new, cost in (("L4", "WT-2.json", "WT-4-L4.json", False), ("Lv", "WT-P.json", "WT-4-Lv.json", True)):
    print("=" * 20, name)
    for lab, p in (("recorded", os.path.join(WIN, orig)), ("QA rerun", os.path.join(RUN, new))):
        rec, c, st, r = reading(p, cost)
        print(lab, os.path.basename(p), hashlib.sha256(open(p, "rb").read()).hexdigest())
        g["window_record"](rec)
        print(f"  k={c['k']} n_s={c['n_s']} replaced={c['replaced_series']} flagged={c['flagged']} void={c['void']} cells={c['cells']}")
        g["series_table"](st, unit="c" if cost else "r")
        g["reading_line"](r)
        print(f"  t_R mean {np.mean([s['t_r'] for s in st]):.4f}  t_C mean {np.mean([s['t_c'] for s in st]):.4f}")
        if name == "L4":
            print("  verdict: meets 1.3 bar" if (r["M"] >= 1.3 and r["lo"] > 1.0) else "  verdict: does not meet 1.3 bar", "| clearly slower:", r["hi"] < 1.0, "| stop rule (hi>=1):", r["hi"] >= 1.0, f"| 1/M = {1/r['M']:.2f}")
        else:
            v = "within" if r["M"] <= 1.05 else ("clearly over" if r["lo"] > 1.05 else "unresolved")
            print("  verdict:", v)
        if lab == "recorded": R0 = r
        else: R1 = r
    print(f"  |M_rerun - M_rec| = {abs(R1['M']-R0['M']):.4f}; 2 SE(rec) = {2*R0['SE']:.4f}; 2 SE(rerun) = {2*R1['SE']:.4f}")
    print(f"  rerun M within recorded M +/- 2SE: {R0['lo'] <= R1['M'] <= R0['hi']}; recorded M within rerun M +/- 2SE: {R1['lo'] <= R0['M'] <= R1['hi']}")
    se_diff = (R0['SE']**2 + R1['SE']**2) ** 0.5
    print(f"  (info) difference / SE of difference = {(R1['M']-R0['M'])/se_diff:+.2f}")
