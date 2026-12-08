"""C4b heuristic switches, C4c SPE fresh slice first, C4d top_k_elite / top_k_final, C4e default seeds."""
import gatool
from gatool.settings import resolve
from common import *
D = "check/round-1/c4"
S = ["--seeds", "0"] + SHORT
def run(name, args):
    od = f"{D}/{name}"
    rc, out = gatool(["run"] + args + ["--out", od])
    f = f"{od}/run_seed0.json"
    return rc, (load(f) if os.path.exists(f) else None), out
# C4b
jobs = {}
for g in ("ref", "cp"):
    jobs[f"{g}-default"] = ["--variant", g] + S
    jobs[f"{g}-checkerboard"] = ["--variant", g] + S + ["--set", "heuristics.checkerboard=false"]
    jobs[f"{g}-periphery"] = ["--variant", g] + S + ["--set", "heuristics.twice_burned_periphery=false"]
jobs["cp-no_adjacent_once"] = ["--variant", "cp"] + S + ["--set", "heuristics.no_adjacent_once=false"]
names = list(jobs)
R = dict(zip(names, pmap(lambda n: run(n, jobs[n]), names)))
ok = True
for n in names:
    rc, r, out = R[n]
    v = r is not None and r["reported"]["valid"] and r["fittest"]["valid"]
    line = f"{n:22s} exit {rc} valid(reported, fittest) {v}"
    good = rc == 0 and v
    if not n.endswith("default") and "no_adjacent" not in n:
        g = n.split("-")[0]
        d0 = R[f"{g}-default"][1]["reported"]["region"]
        d1 = r["reported"]["region"]
        diff = sum(a != b for a, b in zip(d0, d1))
        line += f"; region map differs from default at {diff} of {len(d0)} locations"
        good &= diff > 0
    ok &= good
    print(line, "OK" if good else "NOT OK")
print("C4b:", "PASS" if ok else "FAIL")
# C4c
ok = True
for fm in ("shared", "zero"):
    rc, r, out = run(f"spe-fresh-{fm}", ["--variant", "cp+spe"] + S + ["--set", 'spe.stages=[["fresh"],["move","fresh","dmax"]]',
                     "--set", "spe.debuts=[2]", "--set", f'spe.frozen_move="{fm}"'])
    st = [h.get("stage") for h in r["history"]] if r else None
    good = rc == 0 and r["reported"]["valid"] and st is not None and st[0] == 0 and 1 in st
    ok &= good
    print(f"frozen_move={fm}: exit {rc}; stored stages {r['stages'] if r else None}; history stage by generation {st}; valid {r['reported']['valid'] if r else None}", "OK" if good else "NOT OK")
    if rc: print(out[-800:])
print("C4c:", "PASS" if ok else "FAIL")
# C4d
L = ["--variant", "ss", "--seeds", "0", "--set", "ga.pop_size=20", "--set", "ga.n_gen=5", "--set", "ga.n_cycles=2"]
cases = {"ss-default": [], "ss-final1": ["--set", "ss.top_k_final=1"], "ss-elite1": ["--set", "ss.top_k_elite=1"]}
RR = {k: run(k, L + v) for k, v in cases.items()}
d, f1, e1 = RR["ss-default"][1], RR["ss-final1"][1], RR["ss-elite1"][1]
h_same_f = f1["history"] == d["history"]
rep_eq_fit = f1["reported"]["F_ref"] == f1["fittest"]["F_ref"] and f1["reported"]["genome"] == f1["fittest"]["genome"]
h_diff_e = e1["history"] != d["history"]
print(f"top_k_final=1: history identical to default {h_same_f}; reported == fittest (F_ref {f1['reported']['F_ref']:.4f} vs {f1['fittest']['F_ref']:.4f}, same genome) {rep_eq_fit}")
print(f"default: reported F_ref {d['reported']['F_ref']:.4f}, fittest F_ref {d['fittest']['F_ref']:.4f}")
print(f"top_k_elite=1: history differs from default {h_diff_e}; config ss {e1['config']['ss']}")
print("C4d:", "PASS" if h_same_f and rep_eq_fit and h_diff_e else "FAIL")
# C4e
rc, out = gatool(["check", "--variant", "ref"])
import json as _j
i = out.index("{"); cli = _j.loads(out[i:])["run"]["seeds"]
py = resolve(gatool.config(variant="ref"))[0]["run"]["seeds"]
print(f"check --variant ref: exit {rc}, run.seeds {cli}; gatool.config(variant='ref') resolved: {py}")
print("C4e:", "PASS" if cli == list(range(10)) == py else "FAIL")
