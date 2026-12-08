"""Command-line run of the SPECPGA (slicing with punctuated equilibrium on the CPGA), 240-bundle toy BWR.

Usage (from the repository root):
    python3 benchmarks/run_specpga.py --seed 0                     # one run: 75 x 75, debut at generation 25
    python3 benchmarks/run_specpga.py --seeds 0 1 2 3 4            # five seeds on 4 worker processes
    python3 benchmarks/run_specpga.py --seeds 0 1 2 3 4 --debuts 25 50 --stages move move,fresh move,fresh,dmax
Options: --pop, --gen, --cycles, --pc, --pm (defaults: the reference GA's settings, imported);
--debuts (debut generations, default 25); --stages (open gene groups per stage, comma-separated,
default "move" then "move,fresh,dmax"); --design (default fresh design of the frozen loading genes,
default A); --dmax (frozen D_max, default 2); --debut-mode (mutated, the default: the elite with every gene mutated, never silent; or random);
--data, --out (default results/specpga/), --workers, --verbose, --no-pairs.
Files: run_seed<seed><tag>.txt / .json, pairs_seed<seed><tag>.json and multiseed_summary<tag>.txt /
.json, where the tag is "" for the defaults and otherwise names the settings that differ.
Every file records the toy model id.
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
from ssga import bwr_toy, cpga as C, pairlog, specpga as S  # noqa: E402
import run_cpga as RC  # noqa: E402

DEF_DESIGN = "A"


def tag(a):
    """File-name tag of a run setting ("" for the defaults)."""
    t = ""
    if a.debuts != list(S.DEBUTS):
        t += "_debut" + "-".join(str(d) for d in a.debuts)
    if [sorted(s) for s in a.stages] != [sorted(s) for s in S.STAGES]:
        t += "_stages" + "-".join("+".join(s) for s in a.stages)
    if a.design != DEF_DESIGN:
        t += f"_design{a.design}"
    if a.dmax != C.DMAX_FROZEN:
        t += f"_dmax{a.dmax:g}"
    if a.debut_mode != "mutated":
        t += f"_{a.debut_mode}"
    return t


def one_run(args_tuple):
    """Run one seed and write its files.  Returns (summary row, text)."""
    seed, a = args_tuple
    m = bwr_toy.ToyBWR(a.data)
    cl = C.CLayout(m)
    hook = None if a.no_pairs else pairlog.PairLogger(lambda g: C.phenotype(cl, g), lambda g: g.dec["key"],
                                                       lambda g: g.dec["fresh"])
    out = S.run(seed=seed, pop_size=a.pop, n_gen=a.gen, p_cross=a.pc, p_mut=a.pm, n_cycles=a.cycles, cl=cl,
                verbose=a.verbose, stages=a.stages, debuts=a.debuts, design=a.design, dmax=a.dmax,
                debut_mode=a.debut_mode, hook=hook)
    g_best = out["best"][0]
    best = C.evaluate_population(cl, [g_best], a.cycles, keep_loadings=True)[0]
    re = C.decode(cl, g_best)
    rewrite_ok = bool(np.array_equal(re["dest"], g_best.dec["dest"]) and np.array_equal(re["design"], g_best.dec["design"]))
    h = out["history"]
    found = next(i for i, x in enumerate(h) if x["best_F"] >= out["best"][1]["F"] - 1e-9)
    sched = "; ".join(f"from gen {0 if i == 0 else a.debuts[i - 1]}: {'+'.join(s)}" for i, s in enumerate(a.stages))
    text = (f"SPECPGA, seed {seed}: population {a.pop}, generations {a.gen}, cycles {a.cycles}, pc {a.pc}, pm {a.pm}\n"
            f"stages: {sched}; default design {a.design}, frozen D_max {a.dmax:g}, debut population {a.debut_mode}\n"
            f"run time {out['time_s']:.1f} s, distinct phenotypes evaluated {out['n_eval']}\n"
            f"best design found in generation {found} (stage {h[found]['stage']})\n"
            + "".join(f"debut at generation {d}: best F before {h[d - 1]['best_F']:.4f}, at debut {h[d]['best_F']:.4f}, "
                      f"median F of the debut generation {h[d]['median_F']:.4f}\n" for d in a.debuts)
            + (f"debut draws per newcomer: mean {np.mean(out['debut_draws']):.2f}, max {max(out['debut_draws'])}\n"
               if out["debut_draws"] else "") + "\n"
            + RC.describe("BEST DESIGN (equilibrium, last cycle)", best)
            + f"  GA fitness at selection time: {out['best'][1]['F']:.6f}   D_max {g_best.dmax:.3f}   "
              f"re-decoding the written-back genome gives the same map: {rewrite_ok}\n\n"
            + "  last-cycle core map (quarter core; f/o/t = fresh/once/twice; fresh shows design, burned shows BOC GWd/t; "
              "* = Region 0):\n" + RC.core_map(cl, best) + "\n\n"
            + "  shuffle chains (row, col), fresh location first:\n    " + "\n    ".join(RC.chains(cl, g_best.dec)) + "\n\n"
            + "best F by generation (every 5th):\n  " + " ".join(f"{x['best_F']:.3f}" for x in h[::5]) + "\n"
            + "best design's fresh count (design A) by generation (every 5th):\n  "
            + " ".join(f"{x['n_fresh']}({x['n_A']})" for x in h[::5]) + "\n"
            + "hall of fame F: " + " ".join(f"{r['F']:.4f}" for _, r in out["hof"]) + "\n"
            + f"model: {m.version}\n")
    os.makedirs(a.out, exist_ok=True)
    strip = {k: best[k] for k in best if k != "loadings"}
    ld = best["loadings"][-1]
    dec = g_best.dec
    t = tag(a)
    with open(os.path.join(a.out, f"run_seed{seed}{t}.json"), "w") as f:
        json.dump(dict(seed=seed, settings=dict(pop=a.pop, gen=a.gen, cycles=a.cycles, pc=a.pc, pm=a.pm, F0=C.F0,
                                                stages=a.stages, debuts=a.debuts, design=a.design, dmax=a.dmax,
                                                debut_mode=a.debut_mode),
                       time_s=out["time_s"], n_eval=out["n_eval"], best_genome=g_best.as_dict(), best=strip,
                       ga_best_F=out["best"][1]["F"], found_gen=found, rewrite_redecode_same=rewrite_ok,
                       best_map=dict(dest=dec["dest"].tolist(), reason=[C.REASONS[x] for x in dec["reason"]],
                                     fresh=dec["fresh"].tolist(), design=dec["design"].tolist(), age=dec["age"].tolist(),
                                     last_cycle_age=ld["age"].tolist(), last_cycle_type=ld["type"].tolist(),
                                     last_cycle_E0=ld["E0"].tolist(), nodes=cl.m.nodes.tolist()),
                       hof=[dict(genome=g.as_dict(), F=r["F"]) for g, r in out["hof"]], history=h,
                       model_version=m.version), f, indent=1)
    with open(os.path.join(a.out, f"run_seed{seed}{t}.txt"), "w") as f:
        f.write(text)
    if hook is not None:
        with open(os.path.join(a.out, f"pairs_seed{seed}{t}.json"), "w") as f:
            json.dump(dict(hook.as_dict(), model_version=m.version), f)
    return (dict(seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], found_gen=found,
                 **{k: best[k] for k in RC.SCALARS}, model_version=m.version), text)


def main(argv=None):
    """Parse arguments, run the seeds, print and write the reports.  Returns 0, or 2 on bad input."""
    ap = argparse.ArgumentParser(description="SPECPGA on the 240-bundle toy BWR")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, nargs="+")
    ap.add_argument("--pop", type=int, default=C.POP_SIZE)
    ap.add_argument("--gen", type=int, default=C.N_GEN)
    ap.add_argument("--cycles", type=int, default=C.N_CYCLES)
    ap.add_argument("--pc", type=float, default=C.P_CROSS)
    ap.add_argument("--pm", type=float, default=C.P_MUT)
    ap.add_argument("--debuts", type=int, nargs="+", default=list(S.DEBUTS))
    ap.add_argument("--stages", nargs="+", default=[",".join(s) for s in S.STAGES])
    ap.add_argument("--design", choices=sorted(C.DESIGN_UD), default=DEF_DESIGN)
    ap.add_argument("--dmax", type=float, default=C.DMAX_FROZEN)
    ap.add_argument("--debut-mode", choices=S.DEBUT_MODES, default="mutated")
    ap.add_argument("--data", default=os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, "results", "specpga"))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--no-pairs", action="store_true")
    a = ap.parse_args(argv)
    try:
        a.stages = [s.split(",") for s in a.stages]
        if a.pop < 2 or a.gen < 1 or a.cycles < 3 or not (0 <= a.pc <= 1) or not (0 <= a.pm <= 1) or a.workers < 1:
            raise ValueError("need --pop >= 2, --gen >= 1, --cycles >= 3, 0 <= --pc, --pm <= 1, --workers >= 1")
        if not (C.DMAX_B[0] <= a.dmax <= C.DMAX_B[1]):
            raise ValueError(f"--dmax must lie in [{C.DMAX_B[0]}, {C.DMAX_B[1]}] pitches")
        S.check_schedule(a.stages, a.debuts, a.gen)
        seeds = a.seeds if a.seeds else [a.seed]
        if min(seeds) < 0:
            raise ValueError("seeds must be >= 0")
        C.CLayout(bwr_toy.ToyBWR(a.data))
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
        lines = [f"SPECPGA multi-seed summary{tag(a)}: seeds {seeds}, population {a.pop}, generations {a.gen}, "
                 f"cycles {a.cycles}, debuts {a.debuts}, stages {['+'.join(s) for s in a.stages]}, design {a.design}, "
                 f"debut population {a.debut_mode}; wall time {time.perf_counter() - t0:.1f} s",
                 "seed      F    PBPR      SDM    EFPD  cost  fresh (A) once twice  found  n_eval  time_s"]
        for r in rows:
            lines.append(f"{r['seed']:4d} {r['F']:8.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} {r['L_efpd']:7.1f} "
                         f"{r['cost']:5.1f} {r['n_fresh']:5d} ({r['n_A']:2d}) {r['n_once']:4d} {r['n_twice']:5d} "
                         f"{r['found_gen']:6d} {r['n_eval']:7d} {r['time_s']:7.1f}")
        for k in ("F", "pbpr", "sdm", "L_efpd", "cost", "n_fresh"):
            v = np.array([r[k] for r in rows], float)
            lines.append(f"{k:7s} mean {v.mean():9.4f}  std {v.std(ddof=1):8.4f}  min {v.min():9.4f}  max {v.max():9.4f}")
        lines += [f"model: {v}" for v in dict.fromkeys(r["model_version"] for r in rows)]
        summary = "\n".join(lines) + "\n"
        print(summary)
        with open(os.path.join(a.out, f"multiseed_summary{tag(a)}.txt"), "w") as f:
            f.write(summary)
        with open(os.path.join(a.out, f"multiseed_summary{tag(a)}.json"), "w") as f:
            json.dump(rows, f, indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
