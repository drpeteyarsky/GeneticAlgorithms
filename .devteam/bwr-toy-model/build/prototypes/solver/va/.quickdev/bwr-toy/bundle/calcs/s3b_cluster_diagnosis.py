"""Does clustering four fresh assemblies raise the core's peak RPF, MFLCPR and MAPRAT, now that the
model holds the core critical with control rods?

Purpose: test the "clustered vs scattered fresh fuel" trend (success-test item S3 b) on several
families of hand-built patterns, for the shipped rodded model and for nearby model settings, and
show where the cycle peak sits.
  (1) The checker's own three pairs, built exactly as check/round-1/chk_c3_trends.py builds them
      (35 burned assemblies, lowest exposure first, filled from the core centre outward; 4 fresh
      in a 2 x 2 block at (1,1), (2,2) or (3,1), or at 4 pairwise non-adjacent positions nearest the
      block's mean radius).  For each pattern: core peak RPF over the cycle, the state, node and
      fuel where it sits, and the rod-sequence position at each state.
  (2) Pass counts (clustered worse in all three of max RPF, MFLCPR and MAPRAT) for:
      checker pairs (3); my round-1 pairs (3, same idea, stable sorts); my own 12-fresh blocks from
      calcs/s3_trends.py (3); a checker-style sample of 60 pairs (the checker's construction with
      random 4-fresh sets and random 2 x 2 blocks); and a wide sample of 150 pairs (random fresh
      set and block; burned backgrounds lowest exposure first, random, highest exposure first).
  (3) Where the cycle peak sits for 500 random loading patterns: share at BOC (state 0), and share
      at BOC on once-burned fuel (the round-1 failure mode).
Model settings compared (changed in memory only; the shipped data file is not changed): rods out
(the round-1 model); the shipped setting (sequence, hot rod worth 0.16, predictor-corrector);
the same without predictor-corrector; hot rod worth 0.12 and 0.20; and the "ceiling" rod mode.
Inputs: data/bwr_toy_data.json through src/bwr_toy.py.
Assumptions: as in README section 3; the non-shipped settings are diagnostics only.
How to run (from the bundle root):  python3 calcs/s3b_cluster_diagnosis.py
Writes out/s3b_cluster_diagnosis.txt and out/s3b_cluster_diagnosis.json.
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
import bwr_toy as b  # noqa: E402

OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)
lines = []


def say(s=""):
    """Print a line and keep it for the text output."""
    print(s)
    lines.append(s)


# ----------------------------------------------------------------------------
# pattern families
# ----------------------------------------------------------------------------

def checker_construction(m, blocks, sets):
    """Clustered and scattered patterns built exactly as the round-1 checker script builds them.

    blocks: list of 2 x 2 block corners (i0, j0); sets: list of 4 fresh candidate ids per block.
    Returns (clustered (n, n_pos), scattered (n, n_pos)).
    """
    nodes, npos = m.nodes, m.n_pos
    r = np.hypot(nodes[:, 0] + .5, nodes[:, 1] + .5)
    pos = {tuple(int(v) for v in n): k for k, n in enumerate(nodes)}
    co = list(np.argsort(r, kind="stable"))
    burned = sorted([c for c in range(m.n_cand) if not m.cand_fresh[c]], key=lambda c: m.cand_E0[c])[:npos - 4]

    def fill(fixed):
        p = -np.ones(npos, int)
        for k, c in fixed.items():
            p[k] = c
        it = iter(burned)
        for k in co:
            if p[k] < 0:
                p[k] = next(it)
        return p

    def adj(a, c):
        return abs(nodes[a][0] - nodes[c][0]) + abs(nodes[a][1] - nodes[c][1]) == 1

    PC, PS = [], []
    for (i0, j0), fs in zip(blocks, sets):
        cl = [pos[(i0 + a, j0 + c)] for a in (0, 1) for c in (0, 1)]
        cands = [k for k in np.argsort(np.abs(r - r[cl].mean())) if k not in cl]   # default sort, as the checker
        sc = []
        for k in cands:
            if all(not adj(k, s) for s in sc):
                sc.append(k)
            if len(sc) == 4:
                break
        PC.append(fill(dict(zip(cl, fs))))
        PS.append(fill(dict(zip(sc, fs))))
    return np.array(PC), np.array(PS)


def fresh_by_type(m):
    """Fresh candidate ids of types A, B and C."""
    typ = np.array(m.types)[m.cand_type]
    fr = np.flatnonzero(m.cand_fresh)
    return [[int(c) for c in fr if typ[c] == t] for t in "ABC"]


def checker_pairs(m):
    """The checker's three pairs (blocks (1,1), (2,2), (3,1); its fresh sets)."""
    A, B, C = fresh_by_type(m)
    sets = [[A[0], B[0], A[1], C[0]], [A[2], A[3], B[1], B[2]], [B[3], C[1], A[4], B[4]]]
    return checker_construction(m, [(1, 1), (2, 2), (3, 1)], sets)


def all_blocks(m):
    """Corners of every 2 x 2 block of fuel nodes."""
    pos = {tuple(int(v) for v in n) for n in m.nodes}
    return sorted((i, j) for (i, j) in pos if all((i + a, j + c) in pos for a in (0, 1) for c in (0, 1)))


def checker_sample(m, n=60, seed=11):
    """n checker-style pairs with random 4-fresh sets and random blocks (lowest-exposure background)."""
    rng = np.random.default_rng(seed)
    bl = all_blocks(m)
    fr = np.flatnonzero(m.cand_fresh)
    blocks = [bl[rng.integers(len(bl))] for _ in range(n)]
    sets = [list(rng.choice(fr, 4, replace=False)) for _ in range(n)]
    return checker_construction(m, blocks, sets)


def my_pairs(m, block, fresh_ids, background):
    """My round-1 construction (stable sorts) for one block, 4 fresh ids and a burned list."""
    r = np.hypot(m.nodes[:, 0] + 0.5, m.nodes[:, 1] + 0.5)
    pos = {tuple(int(v) for v in x): k for k, x in enumerate(m.nodes)}
    co = list(np.argsort(r, kind="stable"))
    i0, j0 = block
    cl = [pos[(i0 + a, j0 + c)] for a in (0, 1) for c in (0, 1)]
    nb = lambda a, c: abs(m.nodes[a][0] - m.nodes[c][0]) + abs(m.nodes[a][1] - m.nodes[c][1]) == 1  # noqa: E731
    sc = []
    for k in np.argsort(np.abs(r - r[cl].mean()), kind="stable"):
        if k not in cl and all(not nb(k, s) for s in sc):
            sc.append(k)
        if len(sc) == 4:
            break

    def fill(where):
        p = -np.ones(m.n_pos, int)
        p[where] = fresh_ids
        it = iter(background)
        for k in co:
            if p[k] < 0:
                p[k] = next(it)
        return p

    return fill(cl), fill(sc)


def backgrounds(m, rng):
    """Burned backgrounds: lowest exposure first, random, highest exposure first (35 ids each)."""
    burned = [c for c in range(m.n_cand) if not m.cand_fresh[c]]
    n = m.n_pos - 4
    return {"low": sorted(burned, key=lambda c: m.cand_E0[c])[:n],
            "random": list(rng.permutation(burned))[:n],
            "high": sorted(burned, key=lambda c: -m.cand_E0[c])[:n]}


def my_round1_pairs(m):
    """My three round-1 pairs (checker's blocks and fresh sets, my construction)."""
    A, B, C = fresh_by_type(m)
    sets = [[A[0], B[0], A[1], C[0]], [A[2], A[3], B[1], B[2]], [B[3], C[1], A[4], B[4]]]
    bg = backgrounds(m, np.random.default_rng(0))["low"]
    pr = [my_pairs(m, blk, fs, bg) for blk, fs in zip([(1, 1), (2, 2), (3, 1)], sets)]
    return np.array([c for c, _ in pr]), np.array([s for _, s in pr])


def wide_sample(m, n=150, seed=5):
    """n pairs: random fresh set and block; backgrounds cycle low, random, high. Returns (labels, CL, SC)."""
    rng = np.random.default_rng(seed)
    bl = all_blocks(m)
    fr = np.flatnonzero(m.cand_fresh)
    lab, PC, PS = [], [], []
    for t in range(n):
        g = ("low", "random", "high")[t % 3]
        fs = list(rng.choice(fr, 4, replace=False))
        blk = bl[rng.integers(len(bl))]
        pc, ps = my_pairs(m, blk, fs, backgrounds(m, rng)[g])
        lab.append(g); PC.append(pc); PS.append(ps)
    return np.array(lab), np.array(PC), np.array(PS)


def own_blocks(m):
    """My 12-fresh base (checkerboard at mid radius) and three 12-fresh blocks, as in calcs/s3_trends.py.
    Returns (clustered (3, n_pos), scattered (3, n_pos)) with the base repeated."""
    pos_r = np.hypot(m.nodes[:, 0] + 0.5, m.nodes[:, 1] + 0.5)
    co = list(np.argsort(pos_r, kind="stable"))
    ids = lambda batch, typ=None: [int(c) for c in np.flatnonzero((m.cand_batch == batch) & ((m.cand_type == m.types.index(typ)) if typ else True))]  # noqa: E731
    A, B, C = ids("fresh", "A"), ids("fresh", "B"), ids("fresh", "C")
    fresh = A[:5] + B[:5] + C[:2]
    burned = ids("twice")[:10] + ids("once") + ids("thrice")[:3]

    def build(fpos):
        pat = -np.ones(m.n_pos, int)
        pat[list(fpos)] = fresh
        rest = [p for p in co if pat[p] < 0]
        pat[rest] = burned[:len(rest)]
        return pat

    mid = [p for p in co if 1.0 < pos_r[p] < 6.0]
    base = build([p for p in mid if m.nodes[p].sum() % 2 == 0][:12])
    cl = []
    for centre in ((2.5, 2.5), (1.5, 3.5), (3.5, 1.5)):
        d = np.hypot(m.nodes[:, 0] + 0.5 - centre[0], m.nodes[:, 1] + 0.5 - centre[1])
        cl.append(build(list(np.argsort(d, kind="stable")[:12])))
    return np.array(cl), np.array([base] * 3)


def worse(m, PC, PS):
    """Boolean array: clustered pattern worse in all three of max RPF, MFLCPR and MAPRAT."""
    a, s = m.evaluate_patterns(PC), m.evaluate_patterns(PS)
    return (a["rpf_max"] > s["rpf_max"]) & (a["mflcpr"] > s["mflcpr"]) & (a["maprat"] > s["maprat"])


def peak_where(m, P):
    """For patterns P: (core peak RPF over the limit states, state, node index, batch of that node)."""
    r = m.evaluate_patterns(P)
    n_lim = min(m.n_steps, int(np.ceil(m.target_E / m.dE - 1e-9))) + 1
    rs = r["rpf_states"][:, :n_lim]
    flat = rs.reshape(len(P), -1).argmax(axis=1)
    st, j = np.divmod(flat, m.n_pos)
    return rs.reshape(len(P), -1).max(axis=1), st, j, m.cand_batch[P[np.arange(len(P)), j]], r


# ----------------------------------------------------------------------------
# run
# ----------------------------------------------------------------------------

m = b.ToyBWR(b.DATA_PATH)
shipped = dict(m.ctl)
say(f"Shipped control setting: {shipped}")

say("\n(1) The checker's three pairs, shipped rodded model:")
PC, PS = checker_pairs(m)
for lab, P in (("clustered", PC), ("scattered", PS)):
    pk, st, j, bt, r = peak_where(m, P)
    for i in range(3):
        say(f"  pair {i + 1} {lab}: peak RPF {pk[i]:.3f} at state {st[i]}, node {tuple(int(v) for v in m.nodes[j[i]])} ({bt[i]}); "
            f"MFLCPR {r['mflcpr'][i]:.3f}, MAPRAT {r['maprat'][i]:.3f}; rod position by state {np.round(r['rod_x'][i], 2).tolist()}; "
            f"L {r['L_efpd'][i]:.0f} EFPD")
w = worse(m, PC, PS)
say(f"  clustered worse in all three: {w.tolist()}")

variants = [
    ("rods out (round-1 model)", dict(enabled=False)),
    ("shipped (sequence, W 0.16, pred.-corr.)", {}),
    ("sequence, W 0.16, no pred.-corr.", dict(pc=False)),
    ("sequence, W 0.12, pred.-corr.", dict(rod_worth_hot_dk_inf=0.12)),
    ("sequence, W 0.20, pred.-corr.", dict(rod_worth_hot_dk_inf=0.20)),
    ("ceiling 0.5, W 0.16, pred.-corr.", dict(mode="ceiling", ceiling_width=0.5, x_guess=0.2)),
]
say("\n(2) Clustered worse in max RPF, MFLCPR and MAPRAT (all three), by pattern family:")
say("  setting                                   checker 3   my r1 3   own 12-fresh 3   checker-style 60   wide 150 (low/random/high)")
summary = {}
Xr = np.random.default_rng(31).random((500, m.n_cand))
for name, upd in variants:
    m.ctl = dict(shipped, **upd)
    c3 = worse(m, *checker_pairs(m))
    r3 = worse(m, *my_round1_pairs(m))
    o3 = worse(m, *own_blocks(m))
    cs = worse(m, *checker_sample(m))
    lab, WC, WS = wide_sample(m)
    ww = worse(m, WC, WS)
    per = "/".join(str(int(ww[lab == g].sum())) for g in ("low", "random", "high"))
    pk, st, j, bt, _ = peak_where(m, m.decode(Xr))
    boc, boc_once = float((st == 0).mean()), float(((st == 0) & (bt == "once")).mean())
    say(f"  {name:41s} {int(c3.sum())}/3 {''.join('Y' if v else 'n' for v in c3)}    {int(r3.sum())}/3       {int(o3.sum())}/3 "
        f"{''.join('Y' if v else 'n' for v in o3)}          {int(cs.sum()):2d}/60              {int(ww.sum())}/150 ({per})")
    summary[name] = dict(checker=int(c3.sum()), my_round1=int(r3.sum()), own=int(o3.sum()), checker_style=int(cs.sum()),
                         wide=int(ww.sum()), random_peak_at_boc=boc, random_peak_at_boc_once=boc_once,
                         random_peak_rpf_median=float(np.median(pk)))
    summary[name]["_peak_state_counts"] = np.bincount(st, minlength=m.n_steps + 1).tolist()
m.ctl = dict(shipped)

say("\n(3) Where the cycle peak sits for 500 random patterns (states up to the target):")
for name, s_ in summary.items():
    say(f"  {name:41s} peak at BOC {s_['random_peak_at_boc']:.1%} (on once-burned fuel at BOC {s_['random_peak_at_boc_once']:.1%}); "
        f"median peak RPF {s_['random_peak_rpf_median']:.3f}; peak state counts {s_['_peak_state_counts']}")

with open(os.path.join(OUT, "s3b_cluster_diagnosis.txt"), "w") as f:
    f.write("\n".join(lines) + "\n")
json.dump(summary, open(os.path.join(OUT, "s3b_cluster_diagnosis.json"), "w"), indent=1)
