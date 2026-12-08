"""Command-line run of the reference GA on the 240-bundle toy BWR core.

Usage (from the repository root):
    python3 benchmarks/run_reference_ga.py --seed 0                 # one full run (75 x 75), report to results/reference-ga/
    python3 benchmarks/run_reference_ga.py --seeds 0 1 2 3 4        # multi-seed run on 4 worker processes
Options: --pop, --gen, --cycles, --pc, --pm (defaults: the proposal's settings), --relax (switch on
the exposure under-relaxation; off by default), --data (default
ssga/data/bwr_toy_data.json), --out (default results/reference-ga/), --workers (default 4).
With --relax the output files get the tag "_relax" (run_seed0_relax.txt, ...).
--log-pairs attaches the parent-child logger (ssga/pairlog.py) as the GA's hook and writes
pairs_seed<seed>.json next to the run files; the logger draws no random numbers, so the results are
the same with or without it.
Each process runs numpy on one thread, so a single run uses one processor core.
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
from ssga import bwr_toy, pairlog, reference_ga as R  # noqa: E402

SCALARS = ("F", "F_raw", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "pbpr", "sdm", "L_efpd", "cost",
           "n_fresh", "n_once", "n_twice", "n_A", "n_B", "n_repair", "resid_max", "resid_mean")


def tag(a):
    """File-name tag of a run: "_relax" when the exposure under-relaxation is on, else ""."""
    return "_relax" if a.relax else ""


def core_map(lay, res):
    """Text map of the last cycle's loading: batch letter (f/o/t) + fresh type or BOC exposure."""
    m = lay.m
    ld = res["loadings"][-1]
    G = [["  .   "] * m.mask.shape[1] for _ in range(m.mask.shape[0])]
    for k, (i, j) in enumerate(m.nodes):
        bt = "fot"[ld["batch"][k]]
        txt = m.types[ld["type"][k]] if ld["batch"][k] == 0 else f"{ld['E0'][k]:4.1f}"
        G[i][j] = f"{bt}{txt:>4s}{'*' if lay.region[k] < 3 else ' '}"
    return "\n".join(" ".join(row) for row in G)


def describe(name, r):
    """Multi-line text block of one design's fitness terms and core quantities."""
    return (f"{name}\n"
            f"  F = {r['F']:.4f}  (F_raw = {r['F_raw']:.4f}, F0 = {R.F0})\n"
            f"  terms: f_k = {r['f_k']:.5f}  f_pbpr = {r['f_pbpr']:.5f}  f_sdm = {r['f_sdm']:.4f}  "
            f"f_eoc = {r['f_eoc']:.4f}  f_cost = {r['f_cost']:.4f}\n"
            f"  weighted: -100 f_k = {-100 * r['f_k']:.3f}  -160 f_pbpr = {-160 * r['f_pbpr']:.3f}  "
            f"-160 f_sdm = {-160 * r['f_sdm']:.3f}  +f_eoc = {r['f_eoc']:.3f}  -0.2 f_cost = {-0.2 * r['f_cost']:.3f}\n"
            f"  PBPR (worst state to target) = {r['pbpr']:.4f}   SDM = {r['sdm']:+.5f} dk   "
            f"cycle length = {r['L_efpd']:.1f} EFPD   fresh cost = {r['cost']:.2f} M$\n"
            f"  batch sizes (quarter core, last cycle): fresh {r['n_fresh']} (A {r['n_A']}, B {r['n_B']}), "
            f"once {r['n_once']}, twice {r['n_twice']}  -> reload fraction {r['n_fresh'] / 60:.1%}\n"
            f"  fixed batch map (used in every cycle): positions changed by the map repair {r['n_repair']}\n"
            + (f"  convergence residual (BOC exposure change, cycle {len(r['cyc_L_efpd']) - 1} -> {len(r['cyc_L_efpd'])}): "
               f"max {r['resid_max']:.4f} GWd/t, mean {r['resid_mean']:.4f} GWd/t\n"
               if len(r['cyc_L_efpd']) > 1 else "  convergence residual: none (one cycle)\n")
            + f"  per cycle EFPD: {' '.join(f'{x:.0f}' for x in r['cyc_L_efpd'])}\n"
            f"  per cycle PBPR: {' '.join(f'{x:.3f}' for x in r['cyc_pbpr'])}\n"
            f"  per cycle SDM : {' '.join(f'{x:+.4f}' for x in r['cyc_sdm'])}\n"
            f"  per cycle fresh count: {' '.join(str(x) for x in r['cyc_n_fresh'])}\n")


def one_run(args_tuple):
    """Run one seed and write out/run_seed<seed>.json and .txt.  Returns (summary dict, text report).

    The run JSON and the summary dict carry ``model_version`` (``m.version`` of the model built here),
    and the text report ends with the line ``model: <identifier>`` (SPEC-TECH-001 5.7).
    """
    seed, a = args_tuple
    m = bwr_toy.ToyBWR(a.data)
    hook = None
    if a.log_pairs:
        lay0 = R.Layout(m)
        hook = pairlog.PairLogger(lambda g: pairlog.ref_phenotype(lay0, g), lambda g: g.key())
    out = R.run(seed=seed, pop_size=a.pop, n_gen=a.gen, p_cross=a.pc, p_mut=a.pm, n_cycles=a.cycles, model=m,
                verbose=a.verbose, relax=a.relax, hook=hook)
    lay = out["layout"]
    g_best = out["best"][0]
    # re-evaluate the best and the reference genome alone with the loadings kept (for the report)
    best = R.evaluate_population(lay, [g_best], a.cycles, keep_loadings=True, relax=a.relax)[0]
    ref = R.evaluate_population(lay, [R.reference_genome(lay)], a.cycles, keep_loadings=True, relax=a.relax)[0]
    ref1 = R.evaluate_population(lay, [R.reference_genome(lay)], 1, keep_loadings=False)[0]
    text = (f"Reference GA, seed {seed}: population {a.pop}, generations {a.gen}, cycles {a.cycles}, "
            f"pc {a.pc}, pm {a.pm}, exposure under-relaxation {'on' if a.relax else 'off'}\n"
            f"run time {out['time_s']:.1f} s, distinct genomes evaluated {out['n_eval']}\n\n"
            + describe("BEST DESIGN (equilibrium, last cycle)", best)
            + f"  GA fitness at selection time: {out['best'][1]['F']:.6f}\n\n"
            + "  last-cycle core map (quarter core; f/o/t = fresh/once/twice; fresh shows type, burned shows "
              "BOC GWd/t; * = Regions 0-2):\n" + core_map(lay, best) + "\n\n"
            + describe("DATA-FILE REFERENCE PATTERN as an equilibrium genome (same labels every cycle)", ref)
            + "\n" + describe("DATA-FILE REFERENCE PATTERN, single cycle from the data-file inventory", ref1)
            + "\nconvergence of the best F by generation:\n"
            + "  " + " ".join(f"{h['best_F']:.3f}" for h in out["history"][::5]) + "\n"
            + "hall of fame F: " + " ".join(f"{r['F']:.4f}" for _, r in out["hof"]) + "\n"
            + f"model: {m.version}\n")
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, f"run_seed{seed}{tag(a)}.txt"), "w") as f:
        f.write(text)
    strip = lambda r: {k: r[k] for k in r if k != "loadings"}
    with open(os.path.join(a.out, f"run_seed{seed}{tag(a)}.json"), "w") as f:
        json.dump(dict(seed=seed, settings=dict(pop=a.pop, gen=a.gen, cycles=a.cycles, pc=a.pc, pm=a.pm, F0=R.F0, relax=a.relax),
                       time_s=out["time_s"], n_eval=out["n_eval"], best_genome=g_best.as_dict(), best=strip(best),
                       ga_best_F=out["best"][1]["F"],
                       hof=[dict(genome=g.as_dict(), F=r["F"]) for g, r in out["hof"]],
                       reference_equilibrium=strip(ref), reference_single_cycle=strip(ref1),
                       history=out["history"], model_version=m.version), f, indent=1)
    if hook is not None:
        with open(os.path.join(a.out, f"pairs_seed{seed}{tag(a)}.json"), "w") as f:
            json.dump(dict(hook.as_dict(), model_version=m.version), f)
    return dict(seed=seed, time_s=out["time_s"], **{k: best[k] for k in SCALARS}, model_version=m.version), text


def main(argv=None):
    """Parse arguments, run one or several seeds, print the reports and write them to out/.
    Returns the process exit code (0 = success, 2 = bad input)."""
    ap = argparse.ArgumentParser(description="Reference GA (Mueterthies et al.) on the 240-bundle toy BWR")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, nargs="+")
    ap.add_argument("--pop", type=int, default=R.POP_SIZE)
    ap.add_argument("--gen", type=int, default=R.N_GEN)
    ap.add_argument("--cycles", type=int, default=R.N_CYCLES)
    ap.add_argument("--pc", type=float, default=R.P_CROSS)
    ap.add_argument("--pm", type=float, default=R.P_MUT)
    ap.add_argument("--data", default=os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, *"results/reference-ga".split("/")))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--relax", action="store_true", help="switch on the exposure under-relaxation")
    ap.add_argument("--log-pairs", action="store_true", help="log parent-child pairs (pairs_seed<seed>.json)")
    a = ap.parse_args(argv)
    try:
        if a.pop < 2 or a.gen < 0 or a.cycles < 2 or not (0 <= a.pc <= 1) or not (0 <= a.pm <= 1) or a.workers < 1:
            raise ValueError("need --pop >= 2, --gen >= 0, --cycles >= 2, 0 <= --pc, --pm <= 1, --workers >= 1")
        seeds = a.seeds if a.seeds else [a.seed]
        if min(seeds) < 0:
            raise ValueError("seeds must be >= 0")
        R.Layout(bwr_toy.ToyBWR(a.data))          # checks the data file before any run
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
        lines = [f"Multi-seed summary: seeds {seeds}, population {a.pop}, generations {a.gen}, cycles {a.cycles}, "
                 f"under-relaxation {'on' if a.relax else 'off'}; "
                 f"wall time {time.perf_counter() - t0:.1f} s on {min(a.workers, len(seeds))} workers",
                 "seed      F    PBPR      SDM    EFPD  cost  fresh once twice  resid_max  time_s"]
        for r in rows:
            lines.append(f"{r['seed']:4d} {r['F']:8.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} {r['L_efpd']:7.1f} "
                         f"{r['cost']:5.1f} {r['n_fresh']:5d} {r['n_once']:4d} {r['n_twice']:5d} "
                         f"{r['resid_max']:10.4f} {r['time_s']:7.1f}")
        for k in ("F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
            v = np.array([r[k] for r in rows], float)
            lines.append(f"{k:7s} mean {v.mean():9.4f}  std {v.std(ddof=1) if len(v) > 1 else 0:8.4f}  "
                         f"min {v.min():9.4f}  max {v.max():9.4f}")
        lines += [f"model: {v}" for v in dict.fromkeys(r["model_version"] for r in rows)]
        summary = "\n".join(lines) + "\n"
        print(summary)
        os.makedirs(a.out, exist_ok=True)
        with open(os.path.join(a.out, f"multiseed_summary{tag(a)}.txt"), "w") as f:
            f.write(summary)
        with open(os.path.join(a.out, f"multiseed_summary{tag(a)}.json"), "w") as f:
            json.dump(rows, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
