"""Write the data files of the three core sizes of the toy BWR model and characterize them.

Run from the repository root:
    python docs/bwr-toy/manual/make_variants.py write          # toybwr/data/bwr_toy_data.json (240) and _{560,764}.json,
                                                               # each copied byte for byte to ssga/data/
    python docs/bwr-toy/manual/make_variants.py characterize [SIZE ...]   # variants_<size>.json, variants.json, figure
    python docs/bwr-toy/manual/make_variants.py merge          # variants.json and figure from the per-size files
    python docs/bwr-toy/manual/make_variants.py figure         # Figure 4 only, from variants.json and the data files
The 240-assembly core is the base model (toybwr/data/bwr_toy_data.json).  Each larger variant keeps the
physics and fuel data of the base and changes only the core outline and the size of the candidate
inventory (same shares per position) and its reference loading pattern.

The model is imported from the model package ``toybwr`` only (SPEC-TECH-001 2.1, 9; F-0307 item 1).
The canonical data files are in ``toybwr/data/``; ``ssga/data/`` holds byte-identical copies for the
frozen GA paths, and the data-copy guard (``tests/test_bwr_toy_data_copies.py``, SPEC-TECH-001 9.2)
fails on any byte difference.  So ``write`` writes each file to ``toybwr/data/`` and copies the same
bytes to ``ssga/data/`` in the same step.

Assumptions and limits:
- ``write`` replaces the shipped data files.  A data value changes only with an approved model
  version, which also replaces ``RELEASED_DATA_SHA256`` (SPEC-TECH-001 5.5, 7.6); until it does,
  ``tests/test_bwr_toy_data_copies.py::test_released_hashes`` and the regression lock fail.  Run
  ``write`` only for such a version.
- ``characterize`` runs a short search to show that feasible loading patterns exist.  That search
  uses the repository's optimization code (``ssga.algorithms.run``, imported inside ``search``); the
  rest of the script needs only ``toybwr``.
"""
import copy
import json
import os
import shutil
import sys
import time

import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
import toybwr as b  # noqa: E402  (the model package only)

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "toybwr", "data")      # canonical data files (SPEC-TECH-001 9.2)
GA_DATA = os.path.join(ROOT, "ssga", "data")     # byte-identical copies for the frozen GA paths
BASE = os.path.join(DATA, "bwr_toy_data.json")
SIZES = (240, 560, 764)   # 240 = base


def path_of(size):
    """Return the canonical data file of one core size, in ``toybwr/data/``.

    Args:
        size: 240, 560 or 764 (full-core assemblies).

    Returns:
        The absolute path of ``bwr_toy_data.json`` (240) or ``bwr_toy_data_<size>.json``.
    """
    return BASE if size == 240 else os.path.join(DATA, f"bwr_toy_data_{size}.json")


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


RELOAD = 0.40          # reload fraction of the reference core
FRESH_SPARE = 0.10     # extra fresh candidates, as a fraction of the positions
EXPOSURE = dict(once=(15.0, 19.0), twice=(31.0, 37.0))   # BOC exposure ranges of the burned batches


def inventory(n_pos, seed):
    """Candidate inventory: fresh types A and B (both with gadolinium), 50 percent of the positions in
    all (the reload fraction plus a spare); the once-burned batch, 40 percent of the positions; and the
    twice-burned batch, also 40 percent of the positions.  Burned exposures are drawn uniformly in
    fixed ranges, and burned assemblies alternate between types A and B."""
    n_batch = int(round(RELOAD * n_pos))
    n_fresh = n_batch + int(round(FRESH_SPARE * n_pos))
    rng = np.random.default_rng(seed)
    inv = []
    for t, n in (("A", (n_fresh + 1) // 2), ("B", n_fresh // 2)):
        inv += [dict(type=t, exposure=0.0, batch="fresh") for _ in range(n)]
    for batch in ("once", "twice"):
        e = np.sort(rng.uniform(*EXPOSURE[batch], n_batch))
        for k, x in enumerate(e):
            inv.append(dict(type="A" if k % 2 == 0 else "B", exposure=round(float(x), 2), batch=batch))
    for k, a in enumerate(inv):
        a["id"] = k
    return inv


def reference_pattern(m):
    """Reference (starting) loading pattern of model m: a reload fraction of 40 percent, a checkerboard
    of fresh and once-burned assemblies in the interior, and twice-burned assemblies on the periphery.
    The periphery is every node with a face on the outer core boundary, plus, in the larger cores, the
    next-outermost nodes until the twice-burned assemblies fill the positions left after the fresh and
    once-burned batches.  Returns candidate ids per position (m.nodes order)."""
    nodes, mask = m.nodes, m.mask
    n = mask.shape[0]
    inside = lambda i, j: i < n and j < n and mask[i, j]
    outer = np.array([not (inside(i + 1, j) and inside(i, j + 1)) for i, j in nodes])
    r = np.hypot(nodes[:, 0] + 0.5, nodes[:, 1] + 0.5)
    batch = m.cand_batch
    fresh = {t: [c for c in np.flatnonzero(batch == "fresh") if m.types[m.cand_type[c]] == t] for t in ("A", "B")}
    once = np.flatnonzero(batch == "once")
    twice = np.flatnonzero(batch == "twice")
    n_fresh = len(once)                                   # one batch: 40 percent of the positions
    n_twice = m.n_pos - 2 * n_fresh
    per = np.zeros(m.n_pos, bool)
    for p in np.lexsort((-r, ~outer)):                    # outer ring first, then by radius outward-in
        if per.sum() == n_twice:
            break
        per[p] = True
    interior = np.flatnonzero(~per)
    parity = (nodes[interior, 0] + nodes[interior, 1]) % 2
    cls = 1 if abs((parity == 1).sum() - n_fresh) <= abs((parity == 0).sum() - n_fresh) else 0
    is_fresh = parity == cls
    # balance the checkerboard to exactly one batch of fresh fuel, changing the outermost interior nodes
    by_r = interior[np.argsort(-r[interior], kind="stable")]
    pos_fresh = set(interior[is_fresh])
    for p in by_r:
        if len(pos_fresh) > n_fresh and p in pos_fresh:
            pos_fresh.discard(p)
        elif len(pos_fresh) < n_fresh and p not in pos_fresh:
            pos_fresh.add(p)
    pat = np.full(m.n_pos, -1)
    for p in [p for p in m.order if p in pos_fresh]:     # type A in even rows, type B in odd rows
        t = "A" if nodes[p, 0] % 2 == 0 else "B"
        pat[p] = (fresh[t] or fresh["B" if t == "A" else "A"]).pop(0)
    once_pos = [p for p in m.order if not per[p] and p not in pos_fresh]
    for p, c in zip(once_pos, once[np.argsort(-m.cand_E0[once])]):   # most-burned once-burned at the center
        pat[p] = c
    twice_pos = [p for p in m.order if per[p]]
    for p, c in zip(twice_pos, twice[np.argsort(m.cand_E0[twice])][:n_twice][::-1]):  # least-burned kept
        pat[p] = c
    assert (pat >= 0).all() and len(set(pat)) == m.n_pos
    return [int(c) for c in pat]


def copy_path_of(size):
    """Return the GA-side copy of one core size's data file, in ``ssga/data/`` (same base name)."""
    return os.path.join(GA_DATA, os.path.basename(path_of(size)))


def write():
    """Write one data file per core size, with its inventory and reference loading pattern.

    Each file is written to ``toybwr/data/`` and then copied byte for byte to ``ssga/data/``, so the
    two folders never differ and the data-copy guard (SPEC-TECH-001 9.2) passes.

    Returns:
        Nothing; prints one line per file.

    Raises:
        OSError: a file cannot be written.
    """
    base = json.load(open(BASE))
    base["fuel_types"].pop("C", None)
    base.pop("reference_pattern", None)
    for size in SIZES:
        d = copy.deepcopy(base)
        rows = staircase(size // 4)
        # the "about" text of the shipped files, word for word, so that write() reproduces them byte for
        # byte from the shipped 240 file (the data hash leaves "about" out, SPEC-TECH-001 5.3)
        d["about"] = (f"Made-up toy BWR data, {size}-assembly core (quarter core, mirror symmetry). "
                      "Not a real plant. Units in keys. Hot lattice k-inf curves are for about "
                      "45% void, rods out; every fuel type carries gadolinium. Sources for every input: "
                      "see the manual, 'Where the model inputs come from'.")
        d["geometry"] = dict(quarter_row_lengths=rows, node_width_cm=base["geometry"]["node_width_cm"],
                             control_cell=base["geometry"]["control_cell"])
        d["inventory"] = inventory(size // 4, 20261130 + size)
        path = path_of(size)
        with open(path, "w") as f:
            json.dump(d, f, indent=1)
        d["reference_pattern"] = reference_pattern(b.ToyBWR(path))
        with open(path, "w") as f:
            json.dump(d, f, indent=1)
        # the GA-side copy gets the same bytes in the same step: the guard compares bytes, not values
        shutil.copyfile(path, copy_path_of(size))
        print("wrote", os.path.relpath(path, ROOT), "and", os.path.relpath(copy_path_of(size), ROOT),
              "rows", rows, "candidates", len(d["inventory"]))


def model(size):
    """Build the ``toybwr.ToyBWR`` model of one core size (240 = base) from its canonical data file."""
    return b.ToyBWR(path_of(size))


def search(m, seed, pop=100, gens=200):
    """Short search for loading patterns that meet the cycle-length target and every limit, used only
    to show that such patterns exist.  Returns the evaluation of the best pattern found.

    This is the one place that uses the repository's optimization code (imported here, not at the top,
    so that ``write`` and ``merge`` need only ``toybwr``)."""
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
            ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "cost", "n_fresh", "cv")}


def characterize(sizes=SIZES):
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
                             share_by_limit=dict(zip(("bundle power", "SDM"), map(float, v.mean(axis=0)))),
                             rpf_median=float(np.median(r["rpf_max"])))
        rf = m.evaluate_patterns(m.reference_pattern[None])
        res["reference"] = {k: float(np.atleast_1d(rf[k])[0]) for k in
                            ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "R", "cost", "n_fresh", "cv")}
        res["reference"]["rod_x_boc"] = float(rf["rod_x"][0, 0])
        res["search_base_limits"] = search(m, seed=1)
        print(size, json.dumps(res, indent=None)[:900], flush=True)
        with open(os.path.join(HERE, f"variants_{size}.json"), "w") as f:
            json.dump(res, f, indent=1)
    merge()


def merge():
    """Merge the per-size results into variants.json and draw the outline figure."""
    out = {}
    for size in SIZES:
        p = os.path.join(HERE, f"variants_{size}.json")
        if os.path.exists(p):
            out[size] = json.load(open(p))
    with open(os.path.join(HERE, "variants.json"), "w") as f:
        json.dump(out, f, indent=1)
    figure(out)


def figure(out):
    """Quarter-core outlines of the three sizes, drawn to the same scale, with each model's control cells.

    The cells come from each model's own ``cell`` and ``cell_bladed`` (the manual, Section 4.1), never
    from a copy of the rule, and are drawn as in Figure 1 of the manual (``make_figures.py``): the outline of each cell,
    the center cell, the cells on a symmetry plane and the interior cells with a blade, and the edge cells
    without a blade, whose assemblies are never rodded (hatched).  ``out`` gives the sizes to draw and
    their quarter-node counts; the models are built from the shipped data files."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Patch
    INK = "#191919"
    style = {"center": ("#8dbbf0", "center cell, bladed (1 node in the quarter core)"),
             "plane": ("#fbd3bd", "cell on a symmetry plane, bladed (2 nodes)"),
             "interior": ("#e8f1fc", "interior cell, bladed (4 nodes)"),
             "none": ("#d9d9d9", "edge cell without a blade: never rodded")}
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 3.0))
    for ax, (size, res) in zip(axs, sorted(out.items(), key=lambda kv: int(kv[0]))):
        m = model(int(size))
        assert int(m.n_pos) == res["quarter_nodes"], "variants file and data file disagree"
        cell, bladed = np.asarray(m.cell), np.asarray(m.cell_bladed, bool)
        n_in = np.bincount(cell, minlength=m.n_cells)
        kind = np.where(~bladed, "none", np.where(n_in == 1, "center", np.where(n_in == 2, "plane", "interior")))
        node_at = {(int(i), int(j)): k for k, (i, j) in enumerate(m.nodes)}
        for k, (i, j) in enumerate(m.nodes):
            kd = kind[cell[k]]
            ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=style[kd][0], edgecolor="white", lw=0.3,
                                       hatch="////" if kd == "none" else None, hatchcolor="#4d4d4d"))
        for k, (i, j) in enumerate(m.nodes):
            i, j = int(i), int(j)
            for (di, dj), seg in (((-1, 0), ((j, j + 1), (i, i))), ((1, 0), ((j, j + 1), (i + 1, i + 1))),
                                  ((0, -1), ((j, j), (i, i + 1))), ((0, 1), ((j + 1, j + 1), (i, i + 1)))):
                nb = node_at.get((i + di, j + dj))
                if nb is None or cell[nb] != cell[k]:
                    ax.plot(*seg, color=INK, lw=0.7, solid_capstyle="projecting")
        print(f"figure 4, {size}: {m.n_cells} cells ({int(bladed.sum())} bladed), {int((~bladed[cell]).sum())} never-rodded nodes")
        ax.set_xlim(0, 17); ax.set_ylim(17, 0); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(f"{size} assemblies\n({res['quarter_nodes']} in the quarter)", fontsize=8, color=INK)
    handles = [Patch(facecolor=style[kd][0], edgecolor=INK, lw=0.6, hatch="////" if kd == "none" else None, hatchcolor="#4d4d4d", label=style[kd][1])
               for kd in ("center", "plane", "interior", "none")]
    handles.append(plt.Line2D([], [], color=INK, lw=0.9, label="control-cell outline"))
    fig.legend(handles=handles, loc="lower center", ncol=2, fontsize=6.5, frameon=False)
    fig.subplots_adjust(left=0.02, right=0.98, top=0.86, bottom=0.2, wspace=0.08)
    fig.savefig(os.path.join(HERE, "figures", "fig-variants.png"), dpi=200)


if __name__ == "__main__":
    if sys.argv[1] == "write":
        write()
    elif sys.argv[1] == "merge":
        merge()
    elif sys.argv[1] == "figure":
        with open(os.path.join(HERE, "variants.json")) as f:
            figure(json.load(f))
    else:
        characterize(tuple(int(x) for x in sys.argv[2:]) or SIZES)
