"""C8a: same seeds, 1 vs 4 workers, identical run files apart from time_s and run.workers / run.out."""
from common import *
D = "check/round-1/c8"
ok = True
for v in ("cp+ss+spe", "ref"):
    a = ["run", "--variant", v, "--seeds", "0-3"] + SHORT + (["--set", "spe.debuts=[2]"] if "spe" in v else [])
    r1 = gatool(a + ["--workers", "1", "--out", f"{D}/{v}-w1"]); r4 = gatool(a + ["--workers", "4", "--out", f"{D}/{v}-w4"])
    for s in range(4):
        x, y = load(f"{D}/{v}-w1/run_seed{s}.json"), load(f"{D}/{v}-w4/run_seed{s}.json")
        for z in (x, y):
            z.pop("time_s"); z["config"]["run"].pop("workers"); z["config"]["run"].pop("out")
        same = x == y
        ok &= same and r1[0] == 0 and r4[0] == 0
        print(f"{v} seed {s}: exit {r1[0]}/{r4[0]}; identical {same}; F_ref {x['reported']['F_ref']:.6f} / {y['reported']['F_ref']:.6f}")
print("C8a:", "PASS" if ok else "FAIL")
