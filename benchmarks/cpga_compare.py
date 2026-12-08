"""Side-by-side comparison of the CPGA and the reference GA (spec Section 6; mission items S3 to S7).

Purpose: from the run files, build (a) the converged equilibrium cycle of each seed's best design for
both GAs side by side, (b) best and mean fitness against generation (figure and table), the locality
measures by generation (parent-child phenotype distance and |dF|), the D_max sweep and fresh count by
generation, evaluations to reach target fitness, run times and the CPGA diagnostics.
Inputs (all under results/cpga/, all run on the same toy model): run_seed<s>.json and pairs_seed<s>.json
(benchmarks/run_cpga.py, D_max frozen at 2); reference-ga/run_seed<s>.json and pairs_seed<s>.json
(benchmarks/run_reference_ga.py --log-pairs --out results/cpga/reference-ga); dmax-sweep/run_seed0_dmax<v>.json
(benchmarks/run_cpga.py --dmax <v> --out results/cpga/dmax-sweep); unfrozen/run_seed<s>_unfrozen.json
(benchmarks/run_cpga.py --seeds 0 1 2 3 4 --unfreeze --out results/cpga/unfrozen; reported in its own table,
figure cpga_unfrozen_dmax_by_generation.png and the summary key "unfrozen").  The script stops if the files
carry more than one toy-model identifier (results must never mix model versions).
Assumptions: phenotype distance = number of quarter-core locations whose equilibrium contents
(batch; fresh design, or source location of a burned bundle) differ; for a crossed child it is taken
to the nearer parent, with dF to that parent; pure copies (no crossover, no mutation) and the elite
are left out.  Target fitness levels 799.0, 799.27 (the reference GA's mean best F) and 800.0.
Run from the repository root:  python3 benchmarks/cpga_compare.py   (a few seconds; writes results/cpga/comparison/)
"""
import csv
import json
import os

import numpy as np

BUNDLE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # repository root
OUT = os.path.join(BUNDLE, "results", "cpga")
OD = os.path.join(OUT, "comparison")
SEEDS = (0, 1, 2, 3, 4)
TARGETS = (799.0, 799.27, 800.0)
GEN_BLOCKS = ((1, 15), (16, 30), (31, 45), (46, 60), (61, 75))
DIST_BINS = ((1, 2), (3, 5), (6, 10), (11, 20), (21, 60))
BLUE, ORANGE = "#257de0", "#f47230"          # categorical slots 1 and 2 (CPGA, reference GA)


def load(*p):
    """Read a JSON file under the bundle."""
    with open(os.path.join(BUNDLE, *p)) as f:
        return json.load(f)


def ref_map_text(run):
    """Text map of a reference GA best design's last cycle from its run file (batch + type / exposure)."""
    import sys
    sys.path.insert(0, BUNDLE)
    from ssga import bwr_toy, reference_ga as R
    m = bwr_toy.ToyBWR(os.path.join(BUNDLE, "ssga", "data", "bwr_toy_data.json"))
    lay = R.Layout(m)
    g = run["best_genome"]
    res = R.evaluate_population(lay, [R.Genome(g["batch3"], g["ftype"], g["perm1"], g["perm2"])], keep_loadings=True)[0]
    ld = res["loadings"][-1]
    G = [["  .   "] * 9 for _ in range(9)]
    for k, (i, j) in enumerate(m.nodes):
        b = ld["batch"][k]
        txt = m.types[ld["type"][k]] if b == 0 else f"{ld['E0'][k]:4.1f}"
        G[i][j] = f"{'fot'[b]}{txt:>4s} "
    return [" ".join(r) for r in G]


def cpga_map_text(run):
    """Text map of a CPGA best design's last cycle from its run file."""
    bm = run["best_map"]
    G = [["  .   "] * 9 for _ in range(9)]
    for k, (i, j) in enumerate(bm["nodes"]):
        a = bm["last_cycle_age"][k]
        txt = "AB"[bm["last_cycle_type"][k]] if a == 1 else f"{bm['last_cycle_E0'][k]:4.1f}"
        G[i][j] = f"{'fot'[a - 1]}{txt:>4s} "
    return [" ".join(r) for r in G]


def pair_table(rows):
    """Turn a pair log into arrays: gen, crossed, mutated, dist (nearer parent), |dF| to that parent."""
    gen = np.array([r[0] for r in rows])
    cr = np.array([r[4] for r in rows], bool)
    mu = np.array([r[5] for r in rows], bool)
    F, Fa, Fb = (np.array([r[i] for r in rows], float) for i in (7, 8, 9))
    da, db = np.array([r[10] for r in rows]), np.array([r[11] for r in rows])
    use_b = cr & (db >= 0) & (db < da)
    dist = np.where(use_b, db, da)
    dF = np.abs(F - np.where(use_b, Fb, Fa))
    nu = np.array([r[12] for r in rows])
    keep = cr | mu
    return dict(gen=gen[keep], cr=cr[keep], mu=mu[keep], dist=dist[keep], dF=dF[keep], nu=nu[keep])


def first_reach(hist, n_eval, target):
    """(generation, evaluations) when best F first reaches target, or (None, None)."""
    for g, h in enumerate(hist):
        if h["best_F"] >= target:
            return g, n_eval[g]
    return None, None


def main():
    """Build every comparison table and figure."""
    os.makedirs(OD, exist_ok=True)
    cp = {s: load("results", "cpga", f"run_seed{s}.json") for s in SEEDS}
    rf = {s: load("results", "cpga", "reference-ga", f"run_seed{s}.json") for s in SEEDS}
    cpp = {s: load("results", "cpga", f"pairs_seed{s}.json") for s in SEEDS}
    rfp = {s: load("results", "cpga", "reference-ga", f"pairs_seed{s}.json") for s in SEEDS}
    L = []
    summary = {}

    # 0. every file comes from one toy model
    ids = {r.get("model_version") for r in list(cp.values()) + list(rf.values()) + list(cpp.values()) + list(rfp.values())}
    if len(ids) != 1 or None in ids:
        raise SystemExit(f"run files carry mixed or missing toy-model identifiers: {ids}")
    L.append(f"0. Toy model of every run and pair file: {ids.pop()}")
    summary["model_version"] = cp[0]["model_version"]

    # (a) equilibrium cycle side by side
    L.append("\n(a) CONVERGED EQUILIBRIUM CYCLE OF EACH SEED'S BEST DESIGN (cycle 8)")
    hdr = ("GA         seed        F    EFPD    PBPR      SDM   cost  fresh(A/B)  once twice  resid_max  "
           "-100f_k  -160f_pbpr  -160f_sdm  +f_eoc  -0.2f_cost")
    L.append(hdr)
    tab = []
    for s in SEEDS:
        for name, run in (("CPGA", cp[s]), ("reference", rf[s])):
            b = run["best"]
            tab.append(dict(ga=name, seed=s, **{k: b[k] for k in ("F", "L_efpd", "pbpr", "sdm", "cost", "n_fresh", "n_A",
                                                                   "n_B", "n_once", "n_twice", "resid_max", "f_k", "f_pbpr",
                                                                   "f_sdm", "f_eoc", "f_cost")},
                            time_s=run["time_s"], n_eval=run["n_eval"]))
            L.append(f"{name:10s} {s:4d} {b['F']:8.3f} {b['L_efpd']:7.1f} {b['pbpr']:7.4f} {b['sdm']:+8.5f} {b['cost']:6.1f} "
                     f"{b['n_fresh']:5d} ({b['n_A']:2d}/{b['n_B']:2d}) {b['n_once']:5d} {b['n_twice']:5d} {b['resid_max']:10.4f} "
                     f"{-100 * b['f_k']:8.3f} {-160 * b['f_pbpr']:11.3f} {-160 * b['f_sdm']:10.3f} {b['f_eoc']:7.3f} "
                     f"{-0.2 * b['f_cost']:11.3f}")
    for name in ("CPGA", "reference"):
        t = [r for r in tab if r["ga"] == name]
        L.append(f"{name:10s} mean {np.mean([r['F'] for r in t]):8.3f} {np.mean([r['L_efpd'] for r in t]):7.1f} "
                 f"{np.mean([r['pbpr'] for r in t]):7.4f} {np.mean([r['sdm'] for r in t]):+8.5f} "
                 f"{np.mean([r['cost'] for r in t]):6.1f} {np.mean([r['n_fresh'] for r in t]):5.1f}")
    summary["best_designs"] = tab
    L.append("\nLast-cycle loading maps (quarter core, row 0 on the symmetry plane at top, column 0 on the left; "
             "f/o/t = fresh/once/twice; fresh shows design A/B, burned shows BOC exposure GWd/t)")
    for s in SEEDS:
        L.append(f"\nseed {s}:  {'CPGA':56s}   reference GA")
        for a, b in zip(cpga_map_text(cp[s]), ref_map_text(rf[s])):
            L.append(f"          {a}   {b}")

    # (b) fitness against generation
    ng = len(cp[0]["history"])
    rows_csv = []
    for g in range(ng):
        row = dict(gen=g)
        for name, runs, pairs in (("cpga", cp, cpp), ("ref", rf, rfp)):
            for s in SEEDS:
                h = runs[s]["history"][g]
                row[f"{name}_best_s{s}"] = round(h["best_F"], 4)
                row[f"{name}_mean_s{s}"] = round(h["mean_F"], 4)
            row[f"{name}_best_avg"] = round(np.mean([runs[s]["history"][g]["best_F"] for s in SEEDS]), 4)
            row[f"{name}_mean_avg"] = round(np.mean([runs[s]["history"][g]["mean_F"] for s in SEEDS]), 4)
            row[f"{name}_neval_avg"] = round(np.mean([pairs[s]["n_eval_by_gen"][g] for s in SEEDS]), 1)
        row["cpga_bestfresh_avg"] = np.mean([cp[s]["history"][g]["n_fresh"] for s in SEEDS])
        rows_csv.append(row)
    with open(os.path.join(OD, "fitness_vs_generation.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows_csv[0]))
        w.writeheader()
        w.writerows(rows_csv)
    L.append("\n(b) BEST AND MEAN FITNESS AGAINST GENERATION (average over the 5 seeds; per-seed values in "
             "fitness_vs_generation.csv)")
    L.append("gen   CPGA best  CPGA mean  CPGA evals   ref best   ref mean  ref evals")
    for g in list(range(0, ng, 5)) + ([ng - 1] if (ng - 1) % 5 else []):
        r = rows_csv[g]
        L.append(f"{g:3d} {r['cpga_best_avg']:10.3f} {r['cpga_mean_avg']:10.3f} {r['cpga_neval_avg']:11.0f} "
                 f"{r['ref_best_avg']:10.3f} {r['ref_mean_avg']:10.3f} {r['ref_neval_avg']:10.0f}")
    plot_fitness(cp, rf, cpp, rfp, ng)

    # S5 locality by generation
    L.append("\nS5. LOCALITY: parent-child pairs (crossed and/or mutated children; elite and pure copies left out). "
             "dist = locations whose equilibrium contents differ from the nearer parent; |dF| to that parent.")
    loc = {}
    for name, pairs in (("CPGA", cpp), ("reference", rfp)):
        P = [pair_table(pairs[s]["rows"]) for s in SEEDS]
        T = {k: np.concatenate([p[k] for p in P]) for k in P[0]}
        loc[name] = T
        L.append(f"\n{name}: pairs by generation block (all seeds)")
        L.append("  gens     kind        n   dist=0  median dist  mean dist  median|dF|  mean|dF|  "
                 "frac|dF|<0.1  Spearman(dist,|dF|)")
        for g0, g1 in GEN_BLOCKS:
            for kind, sel in (("mut only", ~T["cr"] & T["mu"]), ("crossed", T["cr"])):
                mk = sel & (T["gen"] >= g0) & (T["gen"] <= g1)
                if not mk.any():
                    continue
                d, dF = T["dist"][mk], T["dF"][mk]
                L.append(f"  {g0:2d}-{g1:2d}  {kind:9s} {mk.sum():6d} {np.mean(d == 0):8.2f} {np.median(d):12.1f} "
                         f"{d.mean():10.2f} {np.median(dF):11.4f} {dF.mean():9.3f} {np.mean(dF < 0.1):13.2f} "
                         f"{spearman(d, dF):20.3f}")
        L.append(f"{name}: |dF| by phenotype distance (all generations, crossed or mutated, dist > 0)")
        L.append("  dist       n   median|dF|  mean|dF|  frac|dF|<0.1  frac|dF|<1")
        for d0, d1 in DIST_BINS:
            mk = (T["dist"] >= d0) & (T["dist"] <= d1)
            if mk.any():
                dF = T["dF"][mk]
                L.append(f"  {d0:2d}-{d1:2d} {mk.sum():6d} {np.median(dF):12.4f} {dF.mean():9.3f} {np.mean(dF < 0.1):13.2f} "
                         f"{np.mean(dF < 1):11.2f}")
        mk = (T["gen"] >= 46) & (T["dist"] >= 1) & (T["dist"] <= 5)
        L.append(f"  generations 46-75, dist 1-5: n {mk.sum()}, frac |dF| < 0.1 = {np.mean(T['dF'][mk] < 0.1):.2f}")
    summary["locality_late_small"] = {n: float(np.mean(loc[n]["dF"][(loc[n]["gen"] >= 46) & (loc[n]["dist"] >= 1) &
                                                                     (loc[n]["dist"] <= 5)] < 0.1)) for n in loc}

    # S6 D_max sweep and fresh count by generation
    L.append("\nS6. D_MAX FREEZE DATA")
    L.append("Frozen D_max sweep, seed 0 (75 x 75): best design's fresh count, F, EFPD")
    sweep = []
    for v in (0.5, 1, 2, 3, 4):
        p = ("results", "cpga", "run_seed0.json") if v == 2 else ("results", "cpga", "dmax-sweep", f"run_seed0_dmax{v:g}.json")
        if not os.path.exists(os.path.join(BUNDLE, *p)):
            L.append(f"  D_max {v:g}: missing")
            continue
        b = load(*p)["best"]
        sweep.append(dict(dmax=v, n_fresh=b["n_fresh"], F=b["F"], L_efpd=b["L_efpd"], n_poor=b["n_poor"]))
        L.append(f"  D_max {v:3g}: fresh {b['n_fresh']:3d}  F {b['F']:8.3f}  EFPD {b['L_efpd']:6.1f}  "
                 f"poor-match discharges {b['n_poor']:2d}")
    summary["dmax_sweep"] = sweep
    L.append("Best design's fresh count by generation, D_max = 2 (every 5th generation; the reference GA's best designs "
             "have 20-21)")
    for s in SEEDS:
        L.append(f"  seed {s}: " + " ".join(f"{h['n_fresh']:2d}" for h in cp[s]["history"][::5]) +
                 f"   final {cp[s]['history'][-1]['n_fresh']}")
    L.append("  population mean fresh count, generation 0 / 75: " + ", ".join(
        f"{cp[s]['history'][0]['mean_n_fresh']:.1f} / {cp[s]['history'][-1]['mean_n_fresh']:.1f}" for s in SEEDS))
    plot_fresh(cp, ng)
    summary["unfrozen"] = unfrozen_arm(L, cp, rf)

    # S7 evaluations to target, run time, diagnostics
    L.append("\nS7. EVALUATIONS TO REACH A TARGET FITNESS (distinct genomes for the reference GA, distinct phenotypes "
             "for the CPGA; generation in brackets; '-' = not reached)")
    L.append("seed  " + "  ".join(f"CPGA F>={t:<8g} ref F>={t:<8g}" for t in TARGETS))
    for s in SEEDS:
        cells = []
        for t in TARGETS:
            for runs, pairs in ((cp, cpp), (rf, rfp)):
                g, e = first_reach(runs[s]["history"], pairs[s]["n_eval_by_gen"], t)
                cells.append("-" if g is None else f"{e} ({g})")
        L.append(f"{s:4d}  " + "  ".join(f"{c:>17s}" for c in cells))
    L.append("Run time per run (s) and distinct evaluations: CPGA " +
             ", ".join(f"{cp[s]['time_s']:.0f} / {cp[s]['n_eval']}" for s in SEEDS) +
             ";  reference GA " + ", ".join(f"{rf[s]['time_s']:.0f} / {rf[s]['n_eval']}" for s in SEEDS))
    L.append("\nCPGA diagnostics (spec Section 6 item 5)")
    L.append("seed  mean snap (best)  forced  off-core  poor  repairs chain/loop  adjacency fallbacks  "
             "adjacent once pairs  pop mean snap g0/g75  children with an unexpressed design expressed")
    for s in SEEDS:
        b = cp[s]["best"]
        h = cp[s]["history"]
        P = pair_table(cpp[s]["rows"])
        allrows = cpp[s]["rows"]
        nu = np.array([r[12] for r in allrows])
        L.append(f"{s:4d} {b['mean_snap']:17.3f} {b['n_forced']:7d} {b['n_offcore']:9d} {b['n_poor']:5d} "
                 f"{b['n_rep_chain']:10d}/{b['n_rep_loop']:<8d} {b['n_fallback']:20d} {b['n_adj_once']:20d} "
                 f"{h[0]['mean_snap']:11.3f}/{h[-1]['mean_snap']:.3f} {np.mean(nu > 0):18.1%} (mean {nu.mean():.2f} locations)")
    L.append("Reference GA best designs: adjacent once pairs are not counted by the reference decoder; see maps above.")
    text = "\n".join(L) + "\n"
    print(text)
    with open(os.path.join(OD, "comparison.txt"), "w") as f:
        f.write(text)
    with open(os.path.join(OD, "comparison.json"), "w") as f:
        json.dump(summary, f, indent=1)


def unfrozen_arm(L, cp, rf):
    """S6 unfrozen-D_max arm: per seed, best F, EFPD, fresh count, PBPR, final D_max and the best genome's
    D_max by generation, next to the frozen (D_max = 2) run and the reference GA of the same seed.  Appends text
    lines to L, draws the D_max figure and returns the rows (None if the arm's run files are missing)."""
    paths = {s: ("results", "cpga", "unfrozen", f"run_seed{s}_unfrozen.json") for s in SEEDS}
    if not all(os.path.exists(os.path.join(BUNDLE, *p)) for p in paths.values()):
        L.append("\nUnfrozen D_max arm: run files missing (run benchmarks/run_cpga.py --seeds 0 1 2 3 4 --unfreeze --out results/cpga/unfrozen)")
        return None
    un = {s: load(*paths[s]) for s in SEEDS}
    L.append("\nUNFROZEN D_MAX ARM (D_max evolves in [0.5, 4] pitches; seeds 0-4, 75 x 75; separate from the frozen runs)")
    L.append("seed   unfrozen: F       EFPD  PBPR    cost fresh(A/B) D_max | frozen D_max=2: F   EFPD fresh | "
             "reference: F   EFPD fresh")
    rows = []
    for s in SEEDS:
        b, f, r = un[s]["best"], cp[s]["best"], rf[s]["best"]
        dm = un[s]["best_genome"]["dmax"]
        traj = [h["best_dmax"] for h in un[s]["history"]]
        rows.append(dict(seed=s, F=b["F"], L_efpd=b["L_efpd"], pbpr=b["pbpr"], cost=b["cost"], n_fresh=b["n_fresh"],
                         n_A=b["n_A"], n_B=b["n_B"], resid_max=b["resid_max"], n_poor=b["n_poor"], dmax_best=dm,
                         best_dmax_by_gen=traj, mean_dmax_by_gen=[h["mean_dmax"] for h in un[s]["history"]],
                         fresh_by_gen=[h["n_fresh"] for h in un[s]["history"]], time_s=un[s]["time_s"],
                         n_eval=un[s]["n_eval"], frozen_F=f["F"], frozen_L_efpd=f["L_efpd"], frozen_n_fresh=f["n_fresh"]))
        L.append(f"{s:4d} {b['F']:16.3f} {b['L_efpd']:9.1f} {b['pbpr']:6.4f} {b['cost']:5.1f} {b['n_fresh']:4d} "
                 f"({b['n_A']:2d}/{b['n_B']:2d}) {dm:5.2f} | {f['F']:16.3f} {f['L_efpd']:6.1f} {f['n_fresh']:5d} | "
                 f"{r['F']:12.3f} {r['L_efpd']:6.1f} {r['n_fresh']:5d}")
    for k, lab in (("F", "F"), ("L_efpd", "EFPD"), ("n_fresh", "fresh"), ("dmax_best", "final D_max")):
        v = np.array([x[k] for x in rows], float)
        L.append(f"  unfrozen {lab:11s} mean {v.mean():9.3f}  min {v.min():9.3f}  max {v.max():9.3f}")
    L.append(f"  F unfrozen - frozen by seed: " + ", ".join(f"{x['F'] - x['frozen_F']:+.3f}" for x in rows))
    L.append("Best genome's D_max by generation, unfrozen arm (every 5th generation, pitches; last value = generation 75)")
    for x in rows:
        L.append(f"  seed {x['seed']}: " + " ".join(f"{v:4.2f}" for v in x["best_dmax_by_gen"][::5]) +
                 f"   final {x['best_dmax_by_gen'][-1]:.2f}   (population mean g0/g75: "
                 f"{x['mean_dmax_by_gen'][0]:.2f}/{x['mean_dmax_by_gen'][-1]:.2f})")
    L.append("Best design's fresh count by generation, unfrozen arm (every 5th generation)")
    for x in rows:
        L.append(f"  seed {x['seed']}: " + " ".join(f"{v:2d}" for v in x["fresh_by_gen"][::5]) +
                 f"   final {x['fresh_by_gen'][-1]}")
    L.append("Run time (s) / distinct evaluations: " + ", ".join(f"{x['time_s']:.0f} / {x['n_eval']}" for x in rows))
    plot_dmax(rows)
    return rows


def plot_dmax(rows):
    """Figure: the best genome's D_max by generation in the unfrozen arm (one line per seed)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for x in rows:
        s = x["seed"]
        ax.plot(np.arange(len(x["best_dmax_by_gen"])), x["best_dmax_by_gen"], color=BLUE, lw=1.2, alpha=0.3 + 0.17 * s,
                ls=("-", "--", ":", "-.", (0, (5, 1, 1, 1)))[s], label=f"seed {s}")
    ax.axhline(2, color="#999999", lw=1, ls="--")
    ax.text(1, 2.05, "frozen value 2", fontsize=8, color="#666666")
    style(ax)
    ax.set_ylim(0.5, 4)
    ax.set_xlabel("generation", color="#666666")
    ax.set_ylabel("D_max of best genome (pitches)", color="#666666")
    ax.set_title("CPGA unfrozen-D_max arm: best genome's D_max", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8, ncol=5, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(OD, "cpga_unfrozen_dmax_by_generation.png"), dpi=130)
    plt.close(fig)


def spearman(a, b):
    """Spearman rank correlation of two arrays (average ranks for ties); nan if either is constant."""
    def rank(x):
        """Average ranks of x."""
        o = np.argsort(x, kind="stable")
        r = np.empty(len(x))
        r[o] = np.arange(len(x))
        u, inv = np.unique(x, return_inverse=True)
        s = np.bincount(inv, r) / np.bincount(inv)
        return s[inv]
    if len(a) < 3 or np.all(a == a[0]) or np.all(b == b[0]):
        return float("nan")
    return float(np.corrcoef(rank(a), rank(b))[0, 1])


def style(ax):
    """Recessive axes: light grid, no top/right spines."""
    ax.grid(True, color="#e6e6e6", lw=0.8)
    ax.set_axisbelow(True)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#999999")
    ax.tick_params(colors="#666666")


def plot_fitness(cp, rf, cpp, rfp, ng):
    """Figure: best F (top) and mean F (bottom) against generation, thin lines per seed, thick seed mean."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 3, figsize=(15, 4.6))
    gens = np.arange(ng)
    for name, runs, pairs, col in (("CPGA", cp, cpp, BLUE), ("Reference GA", rf, rfp, ORANGE)):
        B = np.array([[h["best_F"] for h in runs[s]["history"]] for s in SEEDS])
        M = np.array([[h["mean_F"] for h in runs[s]["history"]] for s in SEEDS])
        E = np.array([pairs[s]["n_eval_by_gen"] for s in SEEDS])
        for s in range(len(SEEDS)):
            axs[0].plot(gens, B[s], color=col, lw=0.8, alpha=0.35)
            axs[1].plot(gens, M[s], color=col, lw=0.8, alpha=0.35)
            axs[2].plot(E[s], B[s], color=col, lw=0.8, alpha=0.35)
        axs[0].plot(gens, B.mean(0), color=col, lw=2, label=f"{name} (seed mean)")
        axs[1].plot(gens, M.mean(0), color=col, lw=2, label=name)
        axs[2].plot(E.mean(0), B.mean(0), color=col, lw=2, label=name)
    axs[0].set_ylim(790, 802)
    axs[0].set_title("Best F by generation (zoom 790-802)", loc="left", fontsize=11)
    axs[1].set_ylim(500, 805)
    axs[1].set_title("Population mean F by generation", loc="left", fontsize=11)
    axs[2].set_ylim(790, 802)
    axs[2].set_title("Best F by distinct evaluations", loc="left", fontsize=11)
    for ax, xl in zip(axs, ("generation", "generation", "distinct evaluations")):
        style(ax)
        ax.set_xlabel(xl, color="#666666")
        ax.set_ylabel("F", color="#666666")
    axs[0].legend(frameon=False, loc="lower right")
    fig.text(0.01, 0.01, "Thin lines: seeds 0-4; thick: mean over seeds. F0 = 800.", color="#666666", fontsize=9)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(os.path.join(OD, "fitness_vs_generation.png"), dpi=130)
    plt.close(fig)


def plot_fresh(cp, ng):
    """Figure: best design's fresh count by generation for the D_max = 2 CPGA runs (one line per seed)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7, 3.6))
    for s in SEEDS:
        ax.plot(np.arange(ng), [h["n_fresh"] for h in cp[s]["history"]], color=BLUE, lw=1.2, alpha=0.3 + 0.17 * s,
                ls=("-", "--", ":", "-.", (0, (5, 1, 1, 1)))[s], label=f"seed {s}")
    ax.axhline(20, color="#999999", lw=1, ls="--")
    ax.text(1, 20.2, "reference GA best designs: 20-21", fontsize=8, color="#666666")
    style(ax)
    ax.set_xlabel("generation", color="#666666")
    ax.set_ylabel("fresh bundles (quarter core)", color="#666666")
    ax.set_title("CPGA best design's fresh count, D_max frozen at 2", loc="left", fontsize=11)
    ax.legend(frameon=False, fontsize=8, ncol=5, loc="lower right")
    fig.tight_layout()
    fig.savefig(os.path.join(OD, "cpga_fresh_by_generation.png"), dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    main()
