"""Command-line run of the correlated phenotype GA (CPGA) on the 240-bundle toy BWR core.

Usage (from the repository root):
    python3 benchmarks/run_cpga.py --seed 0                    # one full run (75 x 75, D_max frozen at 2)
    python3 benchmarks/run_cpga.py --seeds 0 1 2 3 4           # five seeds on 4 worker processes
    python3 benchmarks/run_cpga.py --seed 0 --dmax 0.5 --out results/cpga/dmax-sweep   # frozen D_max sweep point
Options: --pop, --gen, --cycles, --pc, --pm (defaults: the reference GA's settings, imported),
--dmax (frozen D_max value, default 2), --unfreeze (D_max evolves; --dmax then ignored),
--mutation (never_silent, the default, or gaussian; non-default values are added to the file names),
--data (default ssga/data/bwr_toy_data.json), --out (default results/cpga/), --workers (default 4), --verbose,
--no-pairs (skip the parent-child log).  Files: run_seed<seed><tag>.txt / .json,
pairs_seed<seed><tag>.json and, for several seeds, multiseed_summary<tag>.txt / .json, where the
tag is "" for frozen D_max = 2, "_dmax<value>" for another frozen value and "_unfrozen".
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
from ssga import bwr_toy, cpga as C, pairlog  # noqa: E402

SCALARS = ("F", "F_raw", "f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "pbpr", "sdm", "L_efpd", "cost",
           "n_fresh", "n_once", "n_twice", "n_A", "n_B", "resid_max", "resid_mean", "n_forced", "n_offcore",
           "n_poor", "n_rep_chain", "n_rep_loop", "n_fallback", "mean_snap", "n_adj_once", "n_r2_fill",
           "n_rep_once", "n_rep_r2", "n_pass", "converged")


def tag(a):
    """File-name tag of a run setting."""
    m = "" if a.mutation == "never_silent" else f"_{a.mutation}"
    if a.unfreeze:
        return "_unfrozen" + m
    return ("" if a.dmax == C.DMAX_FROZEN else f"_dmax{a.dmax:g}") + m


def core_map(cl, res):
    """Text map of the last cycle: batch letter (f/o/t) + fresh design or BOC exposure; R0 marked *."""
    m = cl.m
    ld = res["loadings"][-1]
    G = [["  .   "] * m.mask.shape[1] for _ in range(m.mask.shape[0])]
    for k, (i, j) in enumerate(m.nodes):
        a = int(ld["age"][k])
        txt = m.types[ld["type"][k]] if a == 1 else f"{ld['E0'][k]:4.1f}"
        G[i][j] = f"{'fot'[a - 1]}{txt:>4s}{'*' if cl.region0[k] else ' '}"
    return "\n".join(" ".join(row) for row in G)


def chains(cl, dec):
    """The decoded shuffle map as chains of (row, col) locations, fresh location first."""
    out = []
    for h in np.flatnonzero(dec["fresh"]):
        k, s = h, []
        while k >= 0:
            s.append(f"({cl.m.nodes[k][0]},{cl.m.nodes[k][1]})")
            k = dec["dest"][k]
        out.append(" -> ".join(s) + " -> out  [" + cl.m.types[dec["design"][h]] + "]")
    return out


def describe(name, r):
    """Multi-line text block of one design's fitness terms, core quantities and decoder diagnostics."""
    return (f"{name}\n"
            f"  F = {r['F']:.4f}  (F_raw = {r['F_raw']:.4f}, F0 = {C.F0})\n"
            f"  terms: f_k = {r['f_k']:.5f}  f_pbpr = {r['f_pbpr']:.5f}  f_sdm = {r['f_sdm']:.4f}  "
            f"f_eoc = {r['f_eoc']:.4f}  f_cost = {r['f_cost']:.4f}\n"
            f"  PBPR (worst state to target) = {r['pbpr']:.4f}   SDM = {r['sdm']:+.5f} dk   "
            f"cycle length = {r['L_efpd']:.1f} EFPD   fresh cost = {r['cost']:.2f} M$\n"
            f"  batch sizes (quarter core, last cycle): fresh {r['n_fresh']} (A {r['n_A']}, B {r['n_B']}), "
            f"once {r['n_once']}, twice {r['n_twice']}  -> reload fraction {r['n_fresh'] / (r['n_fresh'] + r['n_once'] + r['n_twice']):.1%}\n"
            f"  decoder: forced {r['n_forced']}, off-core {r['n_offcore']}, poor-match {r['n_poor']} discharges; "
            f"repairs chain {r['n_rep_chain']}, loop {r['n_rep_loop']}, once-burned moves {r['n_rep_once']}, "
            f"Region 2 moves {r['n_rep_r2']}; Region 2 fills {r['n_r2_fill']}; adjacency fallbacks {r['n_fallback']}; "
            f"mean snap distance {r['mean_snap']:.3f} pitch; face-adjacent once-burned interior pairs {r['n_adj_once']}\n"
            f"  convergence residual (BOC exposure change, cycle {len(r['cyc_L_efpd']) - 1} -> {len(r['cyc_L_efpd'])}): "
            f"max {r['resid_max']:.4f} GWd/t, mean {r['resid_mean']:.4f} GWd/t\n"
            f"  per cycle EFPD: {' '.join(f'{x:.0f}' for x in r['cyc_L_efpd'])}   (cycle 1 = reference pattern)\n"
            f"  per cycle PBPR: {' '.join(f'{x:.3f}' for x in r['cyc_pbpr'])}\n"
            f"  per cycle fresh count: {' '.join(str(x) for x in r['cyc_n_fresh'])}\n")


def one_run(args_tuple):
    """Run one seed and write run_seed<seed><tag>.json / .txt (and the pair log).  Returns (summary, text)."""
    seed, a = args_tuple
    m = bwr_toy.ToyBWR(a.data)
    cl = C.CLayout(m)
    hook = None if a.no_pairs else pairlog.PairLogger(lambda g: C.phenotype(cl, g), lambda g: g.dec["key"],
                                                       lambda g: g.dec["fresh"])
    out = C.run(seed=seed, pop_size=a.pop, n_gen=a.gen, p_cross=a.pc, p_mut=a.pm, n_cycles=a.cycles, cl=cl,
                verbose=a.verbose, dmax=a.dmax, freeze=not a.unfreeze, hook=hook, mutation=a.mutation)
    g_best = out["best"][0]
    best = C.evaluate_population(cl, [g_best], a.cycles, keep_loadings=True)[0]
    re = C.decode(cl, g_best)
    rewrite_ok = bool(np.array_equal(re["dest"], g_best.dec["dest"]) and np.array_equal(re["design"], g_best.dec["design"]))
    h = out["history"]
    text = (f"CPGA, seed {seed}: population {a.pop}, generations {a.gen}, cycles {a.cycles}, pc {a.pc}, pm {a.pm}, "
            f"D_max {'unfrozen' if a.unfreeze else f'frozen at {a.dmax:g}'} pitches, mutation {a.mutation}\n"
            f"run time {out['time_s']:.1f} s, distinct phenotypes evaluated {out['n_eval']}\n"
            f"initial population: mean fresh count {h[0]['mean_n_fresh']:.1f} (batch fraction {h[0]['mean_n_fresh'] / cl.n:.1%})\n\n"
            + describe("BEST DESIGN (equilibrium, last cycle)", best)
            + f"  GA fitness at selection time: {out['best'][1]['F']:.6f}   D_max {g_best.dmax:.3f}   "
              f"re-decoding the written-back genome gives the same map: {rewrite_ok}\n\n"
            + "  last-cycle core map (quarter core; f/o/t = fresh/once/twice; fresh shows design, burned shows BOC GWd/t; "
              "* = Region 0):\n" + core_map(cl, best) + "\n\n"
            + "  shuffle chains (row, col), fresh location first:\n    " + "\n    ".join(chains(cl, g_best.dec)) + "\n\n"
            + "best F by generation (every 5th):\n  " + " ".join(f"{x['best_F']:.3f}" for x in h[::5]) + "\n"
            + "best design's fresh count by generation (every 5th):\n  " + " ".join(str(x["n_fresh"]) for x in h[::5]) + "\n"
            + ("best design's D_max by generation (every 5th, pitches):\n  "
               + " ".join(f"{x['best_dmax']:.2f}" for x in h[::5]) + "\n" if a.unfreeze else "")
            + "hall of fame F: " + " ".join(f"{r['F']:.4f}" for _, r in out["hof"]) + "\n"
            + f"model: {m.version}\n")
    os.makedirs(a.out, exist_ok=True)
    strip = {k: best[k] for k in best if k != "loadings"}
    ld = best["loadings"][-1]
    dec = g_best.dec
    with open(os.path.join(a.out, f"run_seed{seed}{tag(a)}.json"), "w") as f:
        json.dump(dict(seed=seed, settings=dict(pop=a.pop, gen=a.gen, cycles=a.cycles, pc=a.pc, pm=a.pm, F0=C.F0,
                                                dmax=a.dmax, freeze=not a.unfreeze, mutation=a.mutation),
                       time_s=out["time_s"], n_eval=out["n_eval"], best_genome=g_best.as_dict(), best=strip,
                       ga_best_F=out["best"][1]["F"], rewrite_redecode_same=rewrite_ok,
                       best_map=dict(dest=dec["dest"].tolist(), reason=[C.REASONS[x] for x in dec["reason"]],
                                     fresh=dec["fresh"].tolist(), design=dec["design"].tolist(), age=dec["age"].tolist(),
                                     last_cycle_age=ld["age"].tolist(), last_cycle_type=ld["type"].tolist(),
                                     last_cycle_E0=ld["E0"].tolist(), nodes=cl.m.nodes.tolist()),
                       hof=[dict(genome=g.as_dict(), F=r["F"]) for g, r in out["hof"]], history=h,
                       model_version=m.version), f, indent=1)
    with open(os.path.join(a.out, f"run_seed{seed}{tag(a)}.txt"), "w") as f:
        f.write(text)
    if hook is not None:
        with open(os.path.join(a.out, f"pairs_seed{seed}{tag(a)}.json"), "w") as f:
            json.dump(dict(hook.as_dict(), model_version=m.version), f)
    return (dict(seed=seed, time_s=out["time_s"], n_eval=out["n_eval"], **{k: best[k] for k in SCALARS},
                 model_version=m.version), text)


def main(argv=None):
    """Parse arguments, run one or several seeds, print the reports and write them.  Returns the exit
    code (0 = success, 2 = bad input)."""
    ap = argparse.ArgumentParser(description="Correlated phenotype GA on the 240-bundle toy BWR")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--seeds", type=int, nargs="+")
    ap.add_argument("--pop", type=int, default=C.POP_SIZE)
    ap.add_argument("--gen", type=int, default=C.N_GEN)
    ap.add_argument("--cycles", type=int, default=C.N_CYCLES)
    ap.add_argument("--pc", type=float, default=C.P_CROSS)
    ap.add_argument("--pm", type=float, default=C.P_MUT)
    ap.add_argument("--dmax", type=float, default=C.DMAX_FROZEN)
    ap.add_argument("--unfreeze", action="store_true")
    ap.add_argument("--mutation", choices=C.MUTATIONS, default="never_silent",
                    help="never_silent (default): redraw until the loading changes; gaussian: one step (spec rev. 2)")
    ap.add_argument("--data", default=os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json"))
    ap.add_argument("--out", default=os.path.join(ROOT, *"results/cpga".split("/")))
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--no-pairs", action="store_true")
    a = ap.parse_args(argv)
    try:
        if a.pop < 2 or a.gen < 0 or a.cycles < 3 or not (0 <= a.pc <= 1) or not (0 <= a.pm <= 1) or a.workers < 1:
            raise ValueError("need --pop >= 2, --gen >= 0, --cycles >= 3, 0 <= --pc, --pm <= 1, --workers >= 1")
        if not (C.DMAX_B[0] <= a.dmax <= C.DMAX_B[1]):
            raise ValueError(f"--dmax must lie in [{C.DMAX_B[0]}, {C.DMAX_B[1]}] pitches")
        seeds = a.seeds if a.seeds else [a.seed]
        if min(seeds) < 0:
            raise ValueError("seeds must be >= 0")
        C.CLayout(bwr_toy.ToyBWR(a.data))          # checks the data file before any run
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
        lines = [f"CPGA multi-seed summary{tag(a)}: seeds {seeds}, population {a.pop}, generations {a.gen}, cycles {a.cycles}; "
                 f"wall time {time.perf_counter() - t0:.1f} s on {min(a.workers, len(seeds))} workers",
                 "seed      F    PBPR      SDM    EFPD  cost  fresh once twice  resid_max  n_eval  time_s"]
        for r in rows:
            lines.append(f"{r['seed']:4d} {r['F']:8.3f} {r['pbpr']:7.4f} {r['sdm']:+8.5f} {r['L_efpd']:7.1f} "
                         f"{r['cost']:5.1f} {r['n_fresh']:5d} {r['n_once']:4d} {r['n_twice']:5d} "
                         f"{r['resid_max']:10.4f} {r['n_eval']:7d} {r['time_s']:7.1f}")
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
