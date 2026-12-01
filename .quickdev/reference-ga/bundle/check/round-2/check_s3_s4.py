"""Checker round 2: checks C7, C8 (S3 operators), C9, C10, C12 (S4 GA run), K2.  (Adapted from my round-1 script; ids renumbered to the round-2 plan.)

Run from the copy's root (after the README rerun):  python3 check/round-2/check_s3_s4.py
"""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
print("K2: n_pos =", m.n_pos, "n_cand =", m.n_cand, "PASS" if m.n_pos == 60 else "FAIL")
rng = np.random.default_rng(8086)


def my_valid(g):
    """My own validity test of a genome."""
    return (g.batch3.shape == (32,) and set(np.unique(g.batch3)) <= {0, 1, 2}
            and g.ftype.shape == (lay.Lf,) and set(np.unique(g.ftype)) <= {0, 1}
            and sorted(g.perm1.tolist()) == list(range(lay.L1)) and sorted(g.perm2.tolist()) == list(range(lay.L2)))


def rand_g():
    return R.Genome(rng.integers(0, 3, 32), rng.integers(0, 2, lay.Lf), rng.permutation(lay.L1), rng.permutation(lay.L2))


hof = []
for p in sorted(glob.glob("out/run_seed*.json")):
    hof += [R.Genome(**h["genome"]) for h in json.load(open(p))["hof"]]
print("hall-of-fame genomes loaded from out/:", len(hof))

# ---------------- C6 crossover ----------------
fail6 = {"invalid child": 0, "fresh-type not a two-point swap": 0, "Region 0-2 nominal batch changed": 0}
cells_seen = set()
for t in range(3000):
    if t % 2 == 0:
        ga, gb = rand_g(), rand_g()
    else:
        ga, gb = hof[rng.integers(len(hof))], (rand_g() if t % 4 == 1 else hof[rng.integers(len(hof))])
    st = rng.bit_generator.state
    cell = int(rng.integers(m.n_cells))
    rng.bit_generator.state = st                    # crossover() draws the same cell first
    c1, c2 = R.crossover(lay, rng, ga, gb)
    cells_seen.add(cell)
    c1r, c2r = R.region_crossover(lay, ga, gb, cell), R.region_crossover(lay, gb, ga, cell)
    for c in (c1, c2):
        if not my_valid(c):
            fail6["invalid child"] += 1
        nb = R.nominal_batch(lay, c)
        if np.any(nb[lay.region < 3] != lay.region[lay.region < 3]):
            fail6["Region 0-2 nominal batch changed"] += 1
    same = (c1.ftype == c1r.ftype) & (c2.ftype == c2r.ftype)
    swap = (c1.ftype == c2r.ftype) & (c2.ftype == c1r.ftype)
    D = np.flatnonzero(~same)
    if len(D) and not np.all(swap[D.min():D.max() + 1]):
        fail6["fresh-type not a two-point swap"] += 1
    if not (np.array_equal(c1.batch3, c1r.batch3) and np.array_equal(c1.perm1, c1r.perm1)):
        fail6["invalid child"] += 1                 # crossover must equal region crossover + ftype swap
print("C7 failures:", fail6, "cells used:", len(cells_seen), "of", m.n_cells,
      "PASS" if sum(fail6.values()) == 0 else "FAIL")

# ---------------- C7 mutation ----------------
fail7 = {k: 0 for k in range(6)}
noop7 = {k: 0 for k in range(6)}
for move in range(6):
    for t in range(500):
        g = rand_g() if t % 5 else hof[rng.integers(len(hof))]
        h, mv = R.mutate(lay, rng, g, move)
        ok = my_valid(h) and mv == move
        nb_g, nb_h = R.nominal_batch(lay, g), R.nominal_batch(lay, h)
        if move == 0:
            d = np.flatnonzero(h.ftype != g.ftype)
            nf = int((nb_g == 0).sum())
            ok &= (len(d) == 1 and d[0] < nf and h.ftype[d[0]] != g.ftype[d[0]]
                   and np.array_equal(h.batch3, g.batch3) and np.array_equal(h.perm1, g.perm1)
                   and np.array_equal(h.perm2, g.perm2))
        elif move in (1, 2):
            pg, ph = (g.perm1, h.perm1) if move == 1 else (g.perm2, h.perm2)
            other = (g.perm2, h.perm2) if move == 1 else (g.perm1, h.perm1)
            d = np.flatnonzero(pg != ph)
            ok &= (len(d) == 2 and ph[d[0]] == pg[d[1]] and ph[d[1]] == pg[d[0]]
                   and np.array_equal(h.batch3, g.batch3) and np.array_equal(h.ftype, g.ftype)
                   and np.array_equal(*other))
        else:
            c = move - 3
            d = np.flatnonzero(h.batch3 != g.batch3)
            if np.all(g.batch3 == c):
                noop7[move] += 1
                ok &= len(d) == 0
            else:
                ok &= (len(d) == 1 and h.batch3[d[0]] == c and (nb_h == c).sum() == (nb_g == c).sum() + 1
                       and (nb_h == g.batch3[d[0]]).sum() == (nb_g == g.batch3[d[0]]).sum() - 1)
        fail7[move] += not ok
print("C8 failures per move:", fail7, "no-ops (no eligible position):", noop7,
      "PASS" if sum(fail7.values()) == 0 else "FAIL")

# ---------------- C8 run settings from the rerun's JSON ----------------
d0 = json.load(open("out/run_seed0.json"))
s = d0["settings"]
c8 = (s["pop"] == 75 and s["gen"] == 75 and s["pc"] == 0.8 and s["pm"] == 0.2 and s["cycles"] == 8
      and len(d0["history"]) == 76 and len(d0["hof"]) == 5)
print("C9 settings", s, "history", len(d0["history"]), "hof", len(d0["hof"]), "PASS(json part)" if c8 else "FAIL")

# ---------------- C9 elite in operation (instrumented short run) ----------------
pops = []
orig_call = R.Evaluator.__call__


def rec(self, genomes):
    out = orig_call(self, genomes)
    pops.append([(g.key(), r["F"]) for g, r in zip(genomes, out)])
    return out


R.Evaluator.__call__ = rec
R.run(seed=7, pop_size=20, n_gen=10, model=m)
R.Evaluator.__call__ = orig_call
bad9 = 0
for a, b in zip(pops[:-1], pops[1:]):
    kbest, Fbest = max(a, key=lambda x: x[1])
    if not any(k == kbest and F == Fbest for k, F in b):
        bad9 += 1
print("C10 generations recorded:", len(pops), "elite missing in", bad9, "PASS(elite part)" if bad9 == 0 and len(pops) == 11 else "FAIL")

# ---------------- C11 best F never decreases ----------------
ok11 = True
for p in sorted(glob.glob("out/run_seed*.json")):
    h = [x["best_F"] for x in json.load(open(p))["history"]]
    dec = [i for i in range(1, len(h)) if h[i] < h[i - 1]]
    print(f"C12 {p}: {len(h)} generations, best F {h[0]:.4f} -> {h[-1]:.4f}, decreases at {dec}")
    ok11 &= not dec and len(h) == 76
print("C12", "PASS" if ok11 else "FAIL")
