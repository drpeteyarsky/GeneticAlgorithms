"""Write the data files of the larger core variants of the toy BWR model and characterize them.

Run from the repository root:
    python docs/bwr-toy/manual/make_variants.py write          # ssga/data/bwr_toy_data_{240,560,764}.json
    python docs/bwr-toy/manual/make_variants.py characterize [SIZE ...]   # variants_<size>.json, variants.json, figure
    python docs/bwr-toy/manual/make_variants.py merge          # variants.json and figure from the per-size files
Each variant keeps the physics and fuel data of the 156-assembly base model and changes only the core
outline, the size of the candidate inventory (scaled with the number of positions, same batch shares)
and, where stated, the operating limits.
"""
import copy
import json
import os
import sys
import time

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
from ssga import bwr_toy as b  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "ssga", "data")
BASE = os.path.join(DATA, "bwr_toy_data.json")
SIZES = (240, 560, 764)
REALISTIC = dict(CPR0=2.05, avg_LHGR_kW_ft=5.94, RPF_max=1.42)


def staircase(n_quarter, n=24):
    """Quarter-core row lengths with n_quarter nodes: add nodes in order of distance from the core
    center, keeping the outline a staircase that is symmetric about the diagonal (octant symmetry)."""
    cells = sorted(((i, j) for i in range(n) for j in range(n) if i <= j),
                   key=lambda c: ((c[0] + .5) ** 2 + (c[1] + .5) ** 2, c))
    m = np.zeros((n, n), bool)
    count = 0
    for i, j in cells:
        add = 1 if i == j else 2
        if count + add > n_quarter or not ((i == 0 or m[i - 1, j]) and (j == 0 or m[i, j - 1])):
            continue
        m[i, j] = m[j, i] = True
        count += add
        if count == n_quarter:
            break
    assert count == n_quarter
    return [int(r.sum()) for r in m if r.sum()]


def inventory(n_pos, seed):
    """Candidate inventory scaled from the base (26 fresh, 14 once-, 14 twice-, 10 thrice-burned for
    39 positions), with burned exposures drawn uniformly in the base ranges."""
    f = n_pos / 39.0
    rng = np.random.default_rng(seed)
    inv = []
    for t, n in (("A", 10), ("B", 10), ("C", 6)):
        inv += [dict(type=t, exposure=0.0, batch="fresh") for _ in range(int(round(n * f)))]
    for batch, n, lo, hi in (("once", 14, 10.0, 16.0), ("twice", 14, 21.0, 29.0), ("thrice", 10, 31.0, 38.0)):
        e = np.sort(rng.uniform(lo, hi, int(round(n * f))))
        for k, x in enumerate(e):
            inv.append(dict(type="A" if k % 2 == 0 else "B", exposure=round(float(x), 2), batch=batch))
    for k, a in enumerate(inv):
        a["id"] = k
    return inv


def write():
    """Write one data file per variant size."""
    base = json.load(open(BASE))
    for size in SIZES:
        d = copy.deepcopy(base)
        rows = staircase(size // 4)
        d["about"] = (f"Made-up toy BWR data, {size}-assembly variant (quarter core, mirror symmetry). "
                      "Not a real plant. Units in keys.")
        d["geometry"] = dict(quarter_row_lengths=rows, node_width_cm=base["geometry"]["node_width_cm"],
                             control_cell=base["geometry"]["control_cell"])
        d["inventory"] = inventory(size // 4, 20261130 + size)
        d["control"]["max_iter"] = 12  # more control cells: allow a few more critical-search iterations
        path = os.path.join(DATA, f"bwr_toy_data_{size}.json")
        with open(path, "w") as f:
            json.dump(d, f, indent=1)
        print("wrote", os.path.relpath(path, ROOT), "rows", rows, "candidates", len(d["inventory"]))


def model(size, limits=None):
    """Build the model of one core size (156 = base), optionally with replaced operating limits."""
    path = BASE if size == 156 else os.path.join(DATA, f"bwr_toy_data_{size}.json")
    m = b.ToyBWR(path)
    if limits:
        m.lim = dict(m.lim, **limits)
    return m


def search(m, seed, pop=100, gens=200):
    """Short search for loading patterns that meet the cycle-length target and every limit, used only
    to show that such patterns exist.  Returns the evaluation of the best pattern found."""
    from ssga.algorithms import run
    from ssga.problems import Problem

    def f(X):
        r = m.evaluate_patterns(m.decode(X))
        return r["shortfall"], r["cost"], r["cv"]
    n = m.n_cand
    prob = Problem("variant", "", np.zeros(n), np.ones(n), f, c_star=0.0, tol=5.0, s_best_acceptable=float("nan"),
                   hv_ref=(150.0, 300.0), hv_ideal=(0.0, 0.0), weight=0.5)
    _, _, (X, c, s, cv) = run(prob, "GA", seed=seed, pop=pop, gens=gens)
    key = np.where(cv <= 0, c, 1e6 + cv)
    i = int(np.argmin(key + 1e-6 * s))
    r = m.evaluate_patterns(m.decode(X[i:i + 1]))
    return {k: float(np.atleast_1d(r[k])[0]) for k in
            ("L_efpd", "shortfall", "mflcpr", "maprat", "rpf_max", "sdm", "cost", "n_fresh", "cv")}


def characterize(sizes=(156,) + SIZES):
    """Geometry, uniform-core and random-sample properties, and a search, for each size; writes
    variants_<size>.json per size, then merges every size found into variants.json and the figure."""
    for size in sizes:
        m = model(size)
        rows = [int(r.sum()) for r in m.mask if r.sum()]
        K = np.where(m.mask, 1.10, np.nan)
        keff, _, pw = b.solve_core(K, m.hot)
        res = dict(quarter_nodes=int(m.n_pos), assemblies=int(4 * m.n_pos), rows=rows, control_cells=int(m.n_cells),
                   candidates=int(m.n_cand), n_fresh_available=int(m.cand_fresh.sum()),
                   equiv_diameter_m=float(2 * np.sqrt(4 * m.n_pos / np.pi) * m.h / 100),
                   uniform_keff_kinf110=float(keff), uniform_rpf=float(np.nanmax(pw)),
                   dominance_hot=float(b.dominance_estimate(m.Ainv_hot)))
        X = np.random.default_rng(7).random((300, m.n_cand))
        t0 = time.time()
        r = m.evaluate_patterns(m.decode(X))
        res["ms_per_pattern"] = 1000 * (time.time() - t0) / len(X)
        need = r["rod_x"] > 0
        res["search_miss_share"] = float(np.mean(np.abs(r["keff_rod"][need] - m.ctl["k_crit"]) > 2 * m.ctl["search_tol_dk"]))
        v = r["violations"] > 0
        res["random"] = dict(L_efpd_median=float(np.median(r["L_efpd"])), L_efpd_p90=float(np.percentile(r["L_efpd"], 90)),
                             share_infeasible=float(np.mean(v.any(axis=1))),
                             share_by_limit=dict(zip(("MFLCPR", "MAPRAT", "RPF", "SDM"), map(float, v.mean(axis=0)))),
                             rpf_median=float(np.median(r["rpf_max"])))
        res["search_base_limits"] = search(m, seed=1)
        mr = model(size, REALISTIC)
        rr = mr.evaluate_patterns(mr.decode(X))
        res["random_realistic_share_infeasible"] = float(np.mean(rr["cv"] > 0))
        res["search_realistic_limits"] = search(mr, seed=1)
        print(size, json.dumps(res, indent=None)[:900], flush=True)
        with open(os.path.join(HERE, f"variants_{size}.json"), "w") as f:
            json.dump(res, f, indent=1)
    merge()


def merge():
    """Merge the per-size results into variants.json and draw the outline figure."""
    out = {}
    for size in (156,) + SIZES:
        p = os.path.join(HERE, f"variants_{size}.json")
        if os.path.exists(p):
            out[size] = json.load(open(p))
    with open(os.path.join(HERE, "variants.json"), "w") as f:
        json.dump(out, f, indent=1)
    figure(out)


def figure(out):
    """Quarter-core outlines of the four sizes, drawn to the same scale."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axs = plt.subplots(1, 4, figsize=(7.4, 2.3))
    for ax, (size, res) in zip(axs, sorted(out.items(), key=lambda kv: int(kv[0]))):
        for i, r in enumerate(res["rows"]):
            for j in range(r):
                ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor="#e8f1fc" if ((i // 2) + (j // 2)) % 2 else "#cfe0f7",
                                           edgecolor="white", lw=0.6))
        ax.set_xlim(0, 17); ax.set_ylim(17, 0); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(f"{size} assemblies\n({res['quarter_nodes']} in the quarter)", fontsize=8, color="#191919")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "figures", "fig-variants.png"), dpi=200)


if __name__ == "__main__":
    if sys.argv[1] == "write":
        write()
    elif sys.argv[1] == "merge":
        merge()
    else:
        characterize(tuple(int(x) for x in sys.argv[2:]) or (156,) + SIZES)
