"""C5a: my own three-type data file (type C made from B) and every valid combination, short runs."""
import copy, json
from common import *
D = "check/round-1/c5"
os.makedirs(D, exist_ok=True)
d = load("src/toybwr/data/bwr_toy_data.json")
d["fuel_types"]["C"] = dict(d["fuel_types"]["B"], k0=1.06, E_bo=10.0, k_peak=1.20, cost_Musd=1.0, label="4.0 wt% U-235, 4 Gd rods")
d["about"] = "Checker's synthetic three-type file (type C from B), round 1"
json.dump(d, open(f"{D}/three.json", "w"), indent=1)
open(f"{D}/fuelC.toml", "w").write("[fuel.C]\nu235_wt = 4.0\nn_gd = 4\n")
def go(v):
    od = f"{D}/{v}"
    rc, out = gatool(["run", f"{D}/fuelC.toml"] + short_args(v) + ["--data", f"{D}/three.json", "--out", od])
    return rc, out, od
ok = 0
for v, (rc, out, od) in zip(COMBOS, pmap(go, COMBOS)):
    f = f"{od}/run_seed0.json"
    if rc == 0 and os.path.exists(f):
        r = load(f)["reported"]; nb = r["n_fresh_by_type"]
        good = sorted(nb) == ["A", "B", "C"] and sum(nb.values()) == r["n_fresh"]
        print(f"{v:14s} exit {rc} n_fresh_by_type {nb} n_fresh {r['n_fresh']} {'OK' if good else 'NOT OK'}")
    else:
        good = False; print(f"{v:14s} exit {rc} {out[-400:]}")
    ok += good
print(f"C5a: {ok} of 12 -> {'PASS' if ok == 12 else 'FAIL'}")
