"""C1a, C1b: 12 valid combinations x 3 cores, short configuration, through the CLI."""
from common import *
from toybwr import ToyBWR
OUT = "check/round-1/c1"
CORES = {240: "src/toybwr/data/bwr_toy_data.json", 560: "src/toybwr/data/bwr_toy_data_560.json",
         764: "src/toybwr/data/bwr_toy_data_764.json"}
ids = {c: ToyBWR(p).version for c, p in CORES.items()}
print("my identifiers:", ids, "distinct:", len(set(ids.values())) == 3)
jobs = [(c, v) for c in CORES for v in COMBOS]
def go(j):
    c, v = j
    od = f"{OUT}/{c}/{v}"
    return gatool(["run"] + short_args(v) + ["--core", str(c), "--out", od]) + (od,)
res = pmap(go, jobs)
a_ok = b_ok = 0
GA_KEYS = {"pop_size", "n_gen", "p_cross", "p_mut", "n_elite", "n_hof", "n_cycles"}
SECTIONS = {"run", "ga", "heuristics", "fom", "fuel", "ref", "cp", "ss", "spe"}
for (c, v), (rc, out, od) in zip(jobs, res):
    f = f"{od}/run_seed0.json"
    a = rc == 0 and os.path.exists(f)
    a_ok += a
    probs = []
    if a:
        r = load(f); cfg = r["config"]
        if set(cfg) != SECTIONS: probs.append(f"sections {sorted(cfg)}")
        if cfg["run"]["variant"] != v: probs.append("variant " + cfg["run"]["variant"])
        g = cfg["ga"]
        if (g["pop_size"], g["n_gen"], g["n_cycles"]) != (10, 3, 2): probs.append("ga values")
        if not GA_KEYS <= set(g): probs.append("ga keys")
        if "spe" in v and cfg["spe"]["debuts"] != [2]: probs.append("debuts")
        if r["model_version"] != ids[c]: probs.append("model " + r["model_version"])
    else:
        probs.append("run failed: " + out[-300:])
    b_ok += not probs
    print(f"{c} {v:14s} exit {rc}  model {load(f)['model_version'] if a else '-'}  {'OK' if not probs else probs}")
print(f"C1a: {a_ok} of 36 runs exit 0 with a run file -> {'PASS' if a_ok == 36 else 'FAIL'}")
print(f"C1b: {b_ok} of 36 run files meet every condition -> {'PASS' if b_ok == 36 and len(set(ids.values())) == 3 else 'FAIL'}")
