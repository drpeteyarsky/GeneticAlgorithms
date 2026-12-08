"""Short runs of every valid combination on every core and on the three-type library (S1 and S5).

Purpose: run each of the 12 valid combinations (spec Table 2, rows 1 to 12) through the gatool
command line with the short configuration (population 10, 3 generations, 2 cycles; SPE debut at
generation 2), seed 0, on the 240-, 560- and 764-bundle cores and on the synthetic three-type data
file, and check each run file: exit code 0, the resolved configuration (every section present, the
variant and core as asked), the model identifier equal to that core's toybwr identifier, valid
loadings of the reported and fittest designs, and one fresh count per fuel type.
Inputs: src/toybwr/data/*.json (via toybwr.model.core_data_path), data/bwr_toy_data_3types.json and
data/fuel3.toml (made by calcs/make_3type_data.py).
Assumptions: seed 0 only (the short runs test wiring, not performance).
Run from the bundle root:  PYTHONPATH=src python3 calcs/short_runs.py [--jobs 4] [--cores 240,560,764,3types]
Writes out/short/<case>/<variant>/ and out/short_runs.txt; exit code 0 if every run passes.
"""
import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
from gatool.settings import DEFAULTS, all_combinations  # noqa: E402
from toybwr import ToyBWR  # noqa: E402
from toybwr.model import core_data_path  # noqa: E402

SHORT = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]


def one(case, variant):
    """Run one short case through the CLI and check its run file.  Returns a result dict."""
    out = os.path.join("out", "short", case, variant)
    cmd = [sys.executable, "-m", "gatool", "run", "--variant", variant, "--seeds", "0", "--out", out] + SHORT
    if "spe" in variant:
        cmd += ["--set", "spe.debuts=[2]"]
    if case == "3types":
        cmd = cmd[:4] + ["data/fuel3.toml"] + cmd[4:] + ["--data", "data/bwr_toy_data_3types.json"]
    else:
        cmd += ["--core", case]
    if os.path.isdir(out):
        for f in os.listdir(out):
            os.remove(os.path.join(out, f))
    t0 = time.perf_counter()
    p = subprocess.run(cmd, capture_output=True, text=True, env=dict(os.environ, PYTHONPATH="src"))
    dt = time.perf_counter() - t0
    r = dict(case=case, variant=variant, exit=p.returncode, time_s=dt, cmd=" ".join(cmd), problems=[])
    fn = os.path.join(out, "run_seed0.json")
    if p.returncode != 0 or not os.path.exists(fn):
        r["problems"].append(f"exit {p.returncode}: {p.stderr.strip()[-300:]}")
        return r
    with open(fn) as f:
        rec = json.load(f)
    path = "data/bwr_toy_data_3types.json" if case == "3types" else core_data_path(int(case))
    mid = ToyBWR(path).version
    cfg = rec["config"]
    if set(cfg) != set(DEFAULTS):
        r["problems"].append(f"config sections {sorted(cfg)}")
    if cfg["run"]["variant"] != variant or rec["variant"] != variant:
        r["problems"].append(f"variant {rec['variant']}")
    if rec["model_version"] != mid:
        r["problems"].append(f"model {rec['model_version']} != {mid}")
    if case != "3types" and (rec["core"] != int(case) or cfg["run"]["core"] != int(case)):
        r["problems"].append(f"core {rec['core']}")
    ntypes = 3 if case == "3types" else 2
    for which in ("reported", "fittest"):
        d = rec[which]
        if not d["valid"]:
            r["problems"].append(f"{which} invalid: {d['invalid_reasons']}")
        if len(d["n_fresh_by_type"]) != ntypes or sum(d["n_fresh_by_type"].values()) != d["n_fresh"]:
            r["problems"].append(f"{which} fresh by type {d['n_fresh_by_type']} (n_fresh {d['n_fresh']})")
    r.update(model=rec["model_version"], core=rec["core"], F_ref=rec["reported"]["F_ref"],
             by_type=rec["reported"]["n_fresh_by_type"], warnings=[c for c, _ in rec["warnings"]])
    return r


def main():
    """Run every case, print and write the table.  Returns 0 if every run passes."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--cores", default="240,560,764,3types")
    a = ap.parse_args()
    variants = [n for n, valid, _ in all_combinations() if valid]
    cases = [(c, v) for c in a.cores.split(",") for v in variants]
    t0 = time.perf_counter()
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda cv: one(*cv), cases))
    lines = [f"Short runs (population 10, 3 generations, 2 cycles, SPE debut 2, seed 0): {len(res)} runs, "
             f"wall time {time.perf_counter() - t0:.0f} s",
             f"{'case':7s} {'variant':14s} exit  time_s  {'model':40s} {'F_ref':>9s}  fresh by type      warnings  ok"]
    for r in res:
        lines.append(f"{r['case']:7s} {r['variant']:14s} {r['exit']:4d} {r['time_s']:7.1f}  {r.get('model', '-'):40s} "
                     f"{r.get('F_ref', float('nan')):9.3f}  {str(r.get('by_type', '-')):18s} "
                     f"{','.join(r.get('warnings', [])):9s} {'yes' if not r['problems'] else 'NO: ' + '; '.join(r['problems'])}")
    bad = [r for r in res if r["problems"]]
    lines.append(f"passed {len(res) - len(bad)} of {len(res)}")
    text = "\n".join(lines) + "\n"
    print(text)
    with open(os.path.join("out", "short_runs.txt"), "w") as f:
        f.write(text)
    return 0 if not bad else 1


if __name__ == "__main__":
    sys.exit(main())
