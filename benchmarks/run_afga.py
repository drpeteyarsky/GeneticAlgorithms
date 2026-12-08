"""Command-line run of the asymmetric fitness GA (AFGA, docs/afga/spec.md) on the 240-bundle toy BWR core.

Usage (from the repository root):
    python3 benchmarks/run_afga.py --seed 0                 # one full run (75 x 75), report to results/afga/
    python3 benchmarks/run_afga.py --seeds 0 1 2 3 4        # multi-seed run on 4 worker processes
Options as benchmarks/run_reference_ga.py (--pop, --gen, --cycles, --pc, --pm, --data, --out, --workers,
--verbose); the exposure under-relaxation stays off.  Selection uses F_AF (result key "F"); every
report also gives F_ref, the reference GA fitness of the same design.
Files per seed: run_seed<s>.json / .txt (best design, hall of fame, history) and designs_seed<s>.json,
one row for every design evaluated in every generation (generation 0 included) with F_AF, F_ref,
the reference terms, the AFGA safety parts and the core quantities (spec Section 6).  Every file
carries the toy-model identifier.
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
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
from ssga import afga as A, bwr_toy, reference_ga as R  # noqa: E402
import run_reference_ga as RR  # noqa: E402

COLS = ("F", "F_ref", "dF", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "p_pbpr", "r_pbpr", "p_sdm", "r_sdm",
        "pbpr", "sdm", "L_efpd", "cost", "n_fresh", "n_once", "n_twice")
SCALARS = RR.SCALARS + ("F_ref", "dF", "p_pbpr", "r_pbpr", "p_sdm", "r_sdm")


class DesignLog:
    """GA hook that keeps one row per design per generation (reads only, draws no random numbers)."""

    def __init__(self):
        self.rows = []

    def add(self, gen, res):
        for i, r in enumerate(res):
            self.rows.append([gen, i] + [round(float(r[k]), 6) for k in COLS])

    def __call__(self, gen, parents, parent_results, children, child_results, lineage):
        if gen == 1:
            self.add(0, parent_results)
        self.add(gen, child_results)


def describe(name, r):
    """Reference GA text block plus the AFGA lines."""
    return (RR.describe(name, r)
            + f"  AFGA: F_AF = {r['F']:.4f}  F_ref = {r['F_ref']:.4f}  (F_AF - F_ref = {r['dF']:+.4f})\n"
            f"  AFGA parts: -160 p_pbpr = {-A.W_MINUS * r['p_pbpr']:.3f}  +1 r_pbpr = {A.W_PLUS_PBPR * r['r_pbpr']:.4f}  "
            f"-160 p_sdm = {-A.W_MINUS * r['p_sdm']:.3f}  +0.2 r_sdm = {A.W_PLUS_SDM * r['r_sdm']:.4f}\n")


def one_run(args_tuple):
    """Run one seed and write the run, report and design files.  Returns (summary dict, text report)."""
    seed, a = args_tuple
    m = bwr_toy.ToyBWR(a.data)
    log = DesignLog()
    out = A.run(seed=seed, pop_size=a.pop, n_gen=a.gen, p_cross=a.pc, p_mut=a.pm, n_cycles=a.cycles, model=m,
                verbose=a.verbose, hook=log)
    if a.gen == 0:
        log.add(0, [r for _, r in out["hof"]])
    lay = out["layout"]
    g_best = out["best"][0]
    ev = lambda gs, n, kl: R.evaluate_population(lay, gs, n, keep_loadings=kl, fitness=A.fitness_terms)
    best = ev([g_best], a.cycles, True)[0]
    ref = ev([R.reference_genome(lay)], a.cycles, True)[0]
    hof_ref = max(out["hof"], key=lambda gr: gr[1]["F_ref"])
    text = (f"AFGA, seed {seed}: population {a.pop}, generations {a.gen}, cycles {a.cycles}, pc {a.pc}, pm {a.pm}; "
            f"w- {A.W_MINUS}, w+ PBPR {A.W_PLUS_PBPR}, w+ SDM {A.W_PLUS_SDM}, x_c {A.X_C}\n"
            f"run time {out['time_s']:.1f} s, distinct genomes evaluated {out['n_eval']}\n\n"
            + describe("BEST DESIGN BY F_AF (equilibrium, last cycle)", best)
            + f"  GA fitness at selection time: {out['best'][1]['F']:.6f}\n\n"
            + "  last-cycle core map (quarter core; f/o/t = fresh/once/twice; fresh shows type, burned shows "
              "BOC GWd/t; * = Regions 0-2):\n" + RR.core_map(lay, best) + "\n\n"
            + describe("DATA-FILE REFERENCE PATTERN as an equilibrium genome", ref)
            + "\nconvergence of the best F_AF by generation:\n  "
            + " ".join(f"{h['best_F']:.3f}" for h in out["history"][::5])
            + "\nF_ref of that design by generation:\n  "
            + " ".join(f"{h['F_ref_of_best']:.3f}" for h in out["history"][::5])
            + "\nhall of fame F_AF: " + " ".join(f"{r['F']:.4f}" for _, r in out["hof"])
            + "\nhall of fame F_ref: " + " ".join(f"{r['F_ref']:.4f}" for _, r in out["hof"])
            + f"\nbest F_ref in the hall of fame: {hof_ref[1]['F_ref']:.4f}\n"
            + f"model: {m.version}\n")
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"run_seed{seed}.txt"), "w") as f:
        f.write(text)
    strip = lambda r: {k: r[k] for k in r if k != "loadings"}
    settings = dict(pop=a.pop, gen=a.gen, cycles=a.cycles, pc=a.pc, pm=a.pm, F0=R.F0, relax=False,
                    w_minus=A.W_MINUS, w_plus_pbpr=A.W_PLUS_PBPR, w_plus_sdm=A.W_PLUS_SDM, x_c=A.X_C)
    with open(os.path.join(a.out, f"run_seed{seed}.json"), "w") as f:
        json.dump(dict(seed=seed, settings=settings, time_s=out["time_s"], n_eval=out["n_eval"],
                       best_genome=g_best.as_dict(), best=strip(best), ga_best_F=out["best"][1]["F"],
                       hof=[dict(genome=g.as_dict(), F=r["F"], F_ref=r["F_ref"]) for g, r in out["hof"]],
                       reference_equilibrium=strip(ref), history=out["history"], model_version=m.version), f, indent=1)
    with open(os.path.join(a.out, f"designs_seed{seed}.json"), "w") as f:
        json.dump(dict(columns=["gen", "index"] + list(COLS), rows=log.rows, model_version=m.version), f, separators=(",", ":"))
    return dict(seed=seed, time_s=out["time_s"], **{k: best[k] for k in SCALARS}, model_version=m.version), text


def main(argv=None):
    """Parse arguments, run one or several seeds, print the reports and write them to out/."""
    ap = argparse.ArgumentParser(description="AFGA on the 240-bundle toy BWR")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, nargs="+")
    ap.add_argument("--pop", type=int, default=R.POP_SIZE)
    ap.add_argument("--gen", type=int, default=R.N_GEN)
    ap.add_argument("--cycles", type=int, default=R.N_CYCLES)
    ap.add_argument("--pc", type=float, default=R.P_CROSS)
    ap.add_argument("--pm", type=float, default=R.P_MUT)
    ap.add_argument("--data", default=os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "afga"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.pop < 2 or a.gen < 0 or a.cycles < 2 or not (0 <= a.pc <= 1) or not (0 <= a.pm <= 1) or a.workers < 1:
            raise ValueError("need --pop >= 2, --gen >= 0, --cycles >= 2, 0 <= --pc, --pm <= 1, --workers >= 1")
        seeds = a.seeds if a.seeds else [a.seed]
        if min(seeds) < 0:
            raise ValueError("seeds must be >= 0")
        R.Layout(bwr_toy.ToyBWR(a.data))
    except (OSError, ValueError, KeyError, TypeError, IndexError) as e:
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    t0 = time.perf_counter()
    if len(seeds) == 1:
        results = [one_run((seeds[0], a))]
    else:
        from multiprocessing import Pool
        with Pool(min(a.workers, len(seeds))) as pool:
            results = pool.map(one_run, [(s, a) for s in seeds])
    for _, text in results:
        print(text)
    if len(seeds) > 1:
        rows = [r for r, _ in results]
        lines = [f"AFGA multi-seed summary: seeds {seeds}, population {a.pop}, generations {a.gen}, cycles {a.cycles}; "
                 f"wall time {time.perf_counter() - t0:.1f} s on {min(a.workers, len(seeds))} workers",
                 "seed     F_AF    F_ref    PBPR      SDM    EFPD  cost  fresh once twice  resid_max  time_s"]
        for r in rows:
            lines.append(f"{r['seed']:4d} {r['F']:8.3f} {r['F_ref']:8.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} "
                         f"{r['L_efpd']:7.1f} {r['cost']:5.1f} {r['n_fresh']:5d} {r['n_once']:4d} {r['n_twice']:5d} "
                         f"{r['resid_max']:10.4f} {r['time_s']:7.1f}")
        for k in ("F", "F_ref", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
            v = np.array([r[k] for r in rows], float)
            lines.append(f"{k:7s} mean {v.mean():9.4f}  std {v.std(ddof=1):8.4f}  min {v.min():9.4f}  max {v.max():9.4f}")
        lines += [f"model: {v}" for v in dict.fromkeys(r["model_version"] for r in rows)]
        summary = "\n".join(lines) + "\n"
        print(summary)
        with open(os.path.join(a.out, "multiseed_summary.txt"), "w") as f:
            f.write(summary)
        with open(os.path.join(a.out, "multiseed_summary.json"), "w") as f:
            json.dump(rows, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
