"""Command-line run of the sexual-selection GA (SSGA) on the 240-bundle toy BWR core.

Usage (from the repository root):
    python3 benchmarks/run_ssga.py --seed 0                 # one full run (75 x 75), report to results/ssga-bwr/
    python3 benchmarks/run_ssga.py --seeds 0 1 2 3 4        # multi-seed run on 4 worker processes
Options: --pop, --gen, --cycles, --pc, --pm (defaults: the reference GA's settings); --top-k, --p-elite,
--k-mate, --rest-k, --appeal (defaults: ssga/ssga_bwr.py); --data; --out (default results/ssga-bwr/); --workers;
--tag (suffix for the output file names, e.g. "_k5").
The comparison runs in results/ssga-bwr/ used: (no tag) the defaults; _cost --appeal cost;
_strong --appeal cost --p-elite 0.4 --k-mate 5 --rest-k 2; _noappeal --k-mate 1 --top-k 1.
Each process runs numpy on one thread.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from ssga import bwr_toy, reference_ga as R, ssga_bwr as S  # noqa: E402
from benchmarks.run_reference_ga import core_map, describe  # noqa: E402

SCALARS = ("F_ss", "appeal", "F", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "pbpr", "sdm", "L_efpd", "cost",
           "n_fresh", "n_once", "n_twice", "n_A", "n_B", "resid_max")


def strip(r):
    """Result dict without the bulky per-state and per-cycle loading entries."""
    return {k: v for k, v in r.items() if k not in ("loadings",)}


def describe_ss(name, r):
    """Text block of one design: SSGA fitness and appeal, then the reference GA's description."""
    return (f"{name}\n  SSGA fitness F_ss = {r['F_ss']:.4f}   appeal = {r['appeal']:.4f} "
            f"(cost {r['cost']:.2f} M$)\n" + describe("  reference GA view:", r))


def one_run(args_tuple):
    """Run one seed; write out/run_seed<seed><tag>.json and .txt.  Returns (summary row, text)."""
    seed, a = args_tuple
    m = bwr_toy.ToyBWR(a.data)
    out = S.run(seed=seed, pop_size=a.pop, n_gen=a.gen, p_cross=a.pc, p_mut=a.pm, n_cycles=a.cycles,
                top_k=a.top_k, p_elite=a.p_elite, k_mate=a.k_mate, rest_k=a.rest_k, appeal=a.appeal, model=m, verbose=a.verbose)
    lay = out["layout"]
    full = lambda g: S.annotate(R.evaluate_population(lay, [g], a.cycles, keep_loadings=True), a.appeal)[0]
    fin, fit = full(out["final"][0]), full(out["fitness_best"][0])
    pop_res = [r for _, r in out["population"]]
    Fss, A = S.scores(pop_res)
    i_fit = int(np.argmax(Fss))
    front = S.pareto_front(Fss, A)
    front_rows = sorted({(round(Fss[i], 4), round(A[i], 4), round(pop_res[i]["F"], 4), round(pop_res[i]["L_efpd"], 1),
                          round(pop_res[i]["cost"], 2), round(pop_res[i]["pbpr"], 4)) for i in front})
    text = (f"SSGA, seed {seed}: settings {out['settings']}\n"
            f"run time {out['time_s']:.1f} s, distinct genomes evaluated {out['n_eval']}\n\n"
            + describe_ss("FINAL DESIGN (most appealing of the top-k fittest, final generation)", fin)
            + "\n  last-cycle core map:\n" + core_map(lay, fin) + "\n\n"
            + describe_ss("HIGHEST-F_ss DESIGN OF THE FINAL GENERATION", pop_res[i_fit] | {"cyc_L_efpd": pop_res[i_fit]["cyc_L_efpd"]})
            + "\n" + describe_ss("HIGHEST-F_ss DESIGN OF THE RUN", fit)
            + "\nfinal-generation Pareto front (F_ss, appeal, F_ref, EFPD, cost, PBPR):\n"
            + "".join(f"  {r}\n" for r in front_rows)
            + "fitness elite F_ss by generation (every 5th): "
            + " ".join(f"{h['fit_F_ss']:.3f}" for h in out["history"][::5]) + "\n"
            + "appeal elite cost by generation (every 5th): "
            + " ".join(f"{h['app_cost']:.1f}" for h in out["history"][::5]) + "\n"
            + f"model: {m.version}\n")
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"run_seed{seed}{a.tag}.txt"), "w") as f:
        f.write(text)
    with open(os.path.join(a.out, f"run_seed{seed}{a.tag}.json"), "w") as f:
        json.dump(dict(seed=seed, settings=out["settings"], time_s=out["time_s"], n_eval=out["n_eval"],
                       final_genome=out["final"][0].as_dict(), final=strip(fin),
                       fitness_best_genome=out["fitness_best"][0].as_dict(), fitness_best=strip(fit),
                       population=[{k: r[k] for k in SCALARS} for r in pop_res], pareto_front=front,
                       history=out["history"], model_version=m.version), f, indent=1)
    row = dict(seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], **{k: fin[k] for k in SCALARS},
               fit_best=dict({k: fit[k] for k in SCALARS}), model_version=m.version)
    return row, text


def main(argv=None):
    """Parse arguments, run the seeds, print and write the reports.  Returns the exit code."""
    ap = argparse.ArgumentParser(description="SSGA on the 240-bundle toy BWR")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, nargs="+")
    ap.add_argument("--pop", type=int, default=R.POP_SIZE)
    ap.add_argument("--gen", type=int, default=R.N_GEN)
    ap.add_argument("--cycles", type=int, default=R.N_CYCLES)
    ap.add_argument("--pc", type=float, default=R.P_CROSS)
    ap.add_argument("--pm", type=float, default=R.P_MUT)
    ap.add_argument("--top-k", type=int, default=S.TOP_K)
    ap.add_argument("--p-elite", type=float, default=S.P_ELITE)
    ap.add_argument("--k-mate", type=int, default=S.K_MATE)
    ap.add_argument("--rest-k", type=int, default=S.REST_K)
    ap.add_argument("--appeal", choices=("cost", "cost_per_efpd"), default=S.APPEAL)
    ap.add_argument("--data", default=os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "ssga-bwr"))
    ap.add_argument("--tag", default="")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv)
    if a.pop < 3 or a.gen < 0 or a.cycles < 2 or a.top_k < 1 or a.k_mate < 1 or a.rest_k < 1 \
            or not (0 <= a.p_elite <= 1) or not (0 <= a.pc <= 1) or not (0 <= a.pm <= 1):
        print("error: bad settings", file=sys.stderr)
        return 2
    seeds = a.seeds if a.seeds else [a.seed]
    t0 = time.perf_counter()
    if len(seeds) == 1:
        results = [one_run((seeds[0], a))]
    else:
        from multiprocessing import Pool
        with Pool(min(a.workers, len(seeds))) as pool:
            results = pool.map(one_run, [(s, a) for s in seeds])
    for _, text in results:
        print(text)
    rows = [r for r, _ in results]
    lines = [f"SSGA multi-seed summary (final designs): seeds {seeds}, settings top_k {a.top_k}, p_elite {a.p_elite}, "
             f"k_mate {a.k_mate}, rest_k {a.rest_k}, appeal {a.appeal}; wall time {time.perf_counter() - t0:.1f} s",
             "seed    F_ss   F_ref    PBPR      SDM    EFPD  cost  fresh(A/B) once twice  time_s"]
    for r in rows:
        lines.append(f"{r['seed']:4d} {r['F_ss']:7.3f} {r['F']:7.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} {r['L_efpd']:7.1f} "
                     f"{r['cost']:5.1f} {r['n_fresh']:3d} ({r['n_A']}/{r['n_B']}) {r['n_once']:4d} {r['n_twice']:5d} {r['time_s']:7.1f}")
    for k in ("F_ss", "F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
        v = np.array([r[k] for r in rows], float)
        lines.append(f"{k:7s} mean {v.mean():9.4f}  std {v.std(ddof=1) if len(v) > 1 else 0:8.4f}  "
                     f"min {v.min():9.4f}  max {v.max():9.4f}")
    lines += [f"model: {v}" for v in dict.fromkeys(r["model_version"] for r in rows)]
    summary = "\n".join(lines) + "\n"
    print(summary)
    if len(seeds) > 1:
        with open(os.path.join(a.out, f"multiseed_summary{a.tag}.txt"), "w") as f:
            f.write(summary)
        with open(os.path.join(a.out, f"multiseed_summary{a.tag}.json"), "w") as f:
            json.dump(rows, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
