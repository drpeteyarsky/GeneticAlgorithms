"""Checker round 2: checks C1, C1x, C1e, C2, C2b, C3 (success-test item S1, decoder with the fixed batch map).

Run from the copy's root:  python3 check/round-2/check_s1.py
My own region layout, map repair (the order README section 4 states) and shuffle decoding, written from
mission.md and the README; the prototype's decoded loadings (evaluate_population keep_loadings=True) and
its fixed_batch_map are compared against them.
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
N = m.n_pos

# ---------------- C3 my own layout ----------------
code = {"fresh": 0, "once": 1, "twice": 2}
refb = np.array([code[x] for x in m.cand_batch[m.reference_pattern]])
REG = np.full(N, 3)
REG[refb == 2] = 2
centre = (m.nodes[:, 0] <= 3) & (m.nodes[:, 1] <= 3)
REG[centre & (refb == 0)] = 0
REG[centre & (refb == 1)] = 1
par = (m.nodes[:, 0] + m.nodes[:, 1]) % 2
c3 = dict(n_r2=int((REG == 2).sum()), n_centre=int(centre.sum()), n_r0=int((REG == 0).sum()), n_r1=int((REG == 1).sum()),
          n_r3=int((REG == 3).sum()), centre_overlaps_r2=bool(np.any(centre & (refb == 2))),
          same_as_prototype=bool(np.array_equal(REG, lay.region)),
          checkerboard=bool(len(set(par[REG == 0])) == 1 and len(set(par[REG == 1])) == 1
                            and set(par[REG == 0]) != set(par[REG == 1])))
ok3 = (c3["n_r2"] == 12 and c3["n_centre"] == 16 and c3["n_r0"] == 8 and c3["n_r1"] == 8 and c3["n_r3"] == 32
       and not c3["centre_overlaps_r2"] and c3["same_as_prototype"] and c3["checkerboard"])
print("C3", c3, "PASS" if ok3 else "FAIL")

R3 = np.flatnonzero(REG == 3)
ONCE0 = np.flatnonzero(m.cand_batch == "once")
TWICE0 = np.flatnonzero(m.cand_batch == "twice")


def nominal(batch3):
    b = REG.copy()
    b[R3] = batch3
    return b


def my_map(batch3):
    """My implementation of the repair order stated in README section 4.  Returns (map, changes)."""
    b = nominal(batch3)
    ch = 0
    while True:
        nf, n1, n2 = (int((b == c).sum()) for c in (0, 1, 2))
        if n2 > n1:
            t = [k for k in R3 if b[k] == 2]
            if not t:
                t = [k for k in R3 if b[k] == 0]
            b[t[-1]] = 1
        elif n1 > nf:
            b[[k for k in R3 if b[k] == 1][-1]] = 0
        else:
            return b, ch
        ch += 1


def map_rules(b, batch3):
    """List of broken map rules (c), (d), (e), (f-only-R3) for a map b."""
    bad = []
    for rg in (0, 1, 2):
        if np.any(b[REG == rg] != rg):
            bad.append(f"Region {rg} batch")
    nf, n1, n2 = (int((b == c).sum()) for c in (0, 1, 2))
    if n1 < 12:
        bad.append("fewer than 12 once")
    if n1 > nf:
        bad.append("once > fresh")
    if n2 > n1:
        bad.append("twice > once")
    nb = nominal(batch3)
    if np.any((b != nb) & (REG != 3)):
        bad.append("change outside Region 3")
    return bad


def check_genomes(genomes, tag):
    """Decode with the prototype over 8 cycles and check C1 (a)-(k).  Returns (#violations, results)."""
    res = R.evaluate_population(lay, genomes, 8, keep_loadings=True)
    viol = {}

    def bad(k, msg):
        viol.setdefault(k, []).append(msg)

    for gi, (g, r) in enumerate(zip(genomes, res)):
        L = r["loadings"]
        if len(L) != 8:
            bad("not 8 cycles", (gi, len(L)))
        mb, mch = my_map(g.batch3)
        twice_seen = set()
        prev = None
        for c, ld in enumerate(L):
            b, ids = np.asarray(ld["batch"]), np.asarray(ld["id"])
            if not np.array_equal(b, np.asarray(L[0]["batch"])):
                bad("(a) map differs from cycle 1", (gi, c + 1))
            if len(b) != 60 or len(ids) != 60:
                bad("(b) not 60 positions", (gi, c + 1))
            for x in map_rules(b, g.batch3):
                bad("(c-f) " + x, (gi, c + 1))
            if not np.array_equal(b, mb):
                bad("(f) map != my repair order", (gi, c + 1))
            if len(set(ids.tolist())) != 60 or np.any(ids < 0):
                bad("(g) bundle loaded twice / unnumbered", (gi, c + 1))
            if prev is None:
                s1, s2 = list(ONCE0), list(TWICE0)
            else:
                pb, pid = np.asarray(prev["batch"]), np.asarray(prev["id"])
                s1, s2 = list(pid[pb == 0]), list(pid[pb == 1])     # raster order
            if (b == 1).sum() > len(s1):
                bad("(h) once count > supply", (gi, c + 1))
            if (b == 2).sum() > len(s2):
                bad("(h) twice count > supply", (gi, c + 1))
            for cc, perm, sup in ((1, g.perm1, s1), (2, g.perm2, s2)):
                pos = np.flatnonzero(b == cc)
                lab = [x for x in perm if x < len(sup)][:len(pos)]
                if len(lab) != len(pos) or not np.array_equal(np.asarray(sup)[lab], ids[pos]):
                    bad(f"(i) batch {cc} ids != supply entries named by the permutation", (gi, c + 1))
            if prev is not None:
                pb, pid = np.asarray(prev["batch"]), np.asarray(prev["id"])
                if not set(ids[b == 1].tolist()) <= set(pid[pb == 0].tolist()):
                    bad("(j) once bundle not fresh last cycle", (gi, c + 1))
                if not set(ids[b == 2].tolist()) <= set(pid[pb == 1].tolist()):
                    bad("(j) twice bundle not once last cycle", (gi, c + 1))
            if set(ids.tolist()) & twice_seen:
                bad("(k) twice-burned bundle returned", (gi, c + 1))
            twice_seen |= set(ids[b == 2].tolist())
            prev = ld
        if r["n_repair"] != mch:
            bad("n_repair != my count", (gi, r["n_repair"], mch))
    nv = sum(len(v) for v in viol.values())
    print(f"{tag}: {len(genomes)} genomes x 8 cycles, violations {nv}")
    for k, v in viol.items():
        print(f"   {k}: {len(v)} e.g. {v[:3]}")
    return nv, res


rng = np.random.default_rng(20261201)


def rg(batch3):
    return R.Genome(batch3, rng.integers(0, 2, lay.Lf), rng.permutation(lay.L1), rng.permutation(lay.L2))


# ---------------- C1 random + skewed ----------------
gens = [rg(rng.integers(0, 3, 32)) for _ in range(300)]
for c in (0, 1, 2):
    for _ in range(20):
        p = np.full(3, 0.1)
        p[c] = 0.8
        gens.append(rg(rng.choice(3, 32, p=p)))
nv1 = 0
counts = []
for i in range(0, len(gens), 72):
    nv, res = check_genomes(gens[i:i + 72], f"C1 batch {i // 72}")
    nv1 += nv
    counts += [(r["n_fresh"], r["n_once"], r["n_twice"], r["n_repair"]) for r in res]
cnt = np.array(counts)
print(f"   maps seen: fresh {cnt[:, 0].min()}-{cnt[:, 0].max()}, once {cnt[:, 1].min()}-{cnt[:, 1].max()}, "
      f"twice {cnt[:, 2].min()}-{cnt[:, 2].max()}, repairs {cnt[:, 3].min()}-{cnt[:, 3].max()} "
      f"(genomes needing a repair: {(cnt[:, 3] > 0).sum()} of {len(cnt)})")
print("C1", "PASS" if nv1 == 0 else "FAIL", "total violations", nv1, "over", len(gens), "genomes")

# ---------------- C1x all count mixes ----------------
nvx, nmix = 0, 0
worst = [0, 0]
for nf3 in range(33):
    for n13 in range(33 - nf3):
        n23 = 32 - nf3 - n13
        nmix += 1
        for _ in range(3):
            b3 = rng.permutation(np.array([0] * nf3 + [1] * n13 + [2] * n23))
            g = rg(b3)
            b, ch = R.fixed_batch_map(lay, g)
            mb, mch = my_map(b3)
            errs = map_rules(b, b3)
            if not np.array_equal(b, mb) or ch != mch:
                errs.append("!= my repair order")
            n1, n2 = int((b == 1).sum()), int((b == 2).sum())
            worst = [max(worst[0], n1), max(worst[1], n2)]
            if n1 > 24 or n2 > 24:
                errs.append("needs more than the 24/24 inventory")
            if errs:
                nvx += 1
                if nvx <= 5:
                    print("   C1x violation", (nf3, n13, n23), errs)
print(f"C1x: {nmix} count mixes x 3 arrangements, largest once {worst[0]}, largest twice {worst[1]}, violations {nvx}",
      "PASS" if nvx == 0 else "FAIL")

# ---------------- C1e edge genomes ----------------
nve = 0
for c, name in ((0, "all fresh"), (1, "all once"), (2, "all twice")):
    nv, res = check_genomes([rg(np.full(32, c))], f"C1e Region 3 {name}")
    r = res[0]
    print(f"   map {r['n_fresh']}/{r['n_once']}/{r['n_twice']}, repairs {r['n_repair']}, per-cycle fresh {r['cyc_n_fresh']}")
    nve += nv
print("C1e", "PASS" if nve == 0 else "FAIL")

# ---------------- C2 hand-worked genome HA ----------------
pos_of = {int(k): i for i, k in enumerate(R3)}
b3 = np.ones(32, int)
for k in (4, 5, 6, 7):
    b3[pos_of[k]] = 2
head1 = [51, 23, 30, 22]
perm1 = head1 + [x for x in range(lay.L1) if x not in head1]
head2 = [40, 5, 3]
perm2 = head2 + [x for x in range(lay.L2) if x not in head2]
ftype = np.array([1 if i % 3 == 0 else 0 for i in range(lay.Lf)])
gA = R.Genome(b3, ftype, perm1, perm2)
# by hand (see plan.txt)
exp_fresh = [1, 3, 9, 11, 19, 21, 26, 28, 38, 39, 41, 42, 43, 44, 45, 46, 48, 49, 50, 51, 54, 55]
exp_once_pos = [0, 2, 10, 12, 13, 14, 15, 16, 18, 20, 22, 23, 24, 27, 29, 30, 31, 32, 34, 35, 36, 37]
exp_once_ids = [53, 52] + list(range(30, 50))
exp_twice_pos = [4, 5, 6, 7, 8, 17, 25, 33, 40, 47, 52, 53, 56, 57, 58, 59]
exp_twice_ids = [59, 57, 54, 55, 56, 58] + list(range(60, 70))
exp_c2_twice_src = [14, 12, 0, 2, 10, 13, 15, 16, 18, 20, 22, 23, 24, 27, 29, 30]
exp_c2_twice_ids = [33, 31, 53, 52, 30, 32, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43]
rA = R.evaluate_population(lay, [gA], 8, keep_loadings=True)[0]
L1, L2 = rA["loadings"][0], rA["loadings"][1]
b = np.asarray(L1["batch"])
ok2 = True
chk = {
    "n_repair 14": rA["n_repair"] == 14,
    "counts 22/22/16": (rA["n_fresh"], rA["n_once"], rA["n_twice"]) == (22, 22, 16),
    "fresh positions": np.flatnonzero(b == 0).tolist() == exp_fresh,
    "once positions": np.flatnonzero(b == 1).tolist() == exp_once_pos,
    "twice positions": np.flatnonzero(b == 2).tolist() == exp_twice_pos,
    "cycle-1 once ids": L1["id"][exp_once_pos].tolist() == exp_once_ids,
    "cycle-1 twice ids": L1["id"][exp_twice_pos].tolist() == exp_twice_ids,
    "cycle-1 burned E0 = data file": bool(np.all(L1["E0"][b > 0] == m.cand_E0[L1["id"][b > 0]])),
    "cycle-1 burned types = data file": bool(np.all(L1["type"][b > 0] == m.cand_type[L1["id"][b > 0]])),
    "fresh types ftype[i] (cycles 1, 2)": all(ld["type"][exp_fresh].tolist() == ftype[:22].tolist() for ld in (L1, L2)),
    "cycle-2 map same": np.array_equal(np.asarray(L2["batch"]), b),
    "cycle-2 once = k-th fresh of cycle 1": L2["id"][exp_once_pos].tolist() == L1["id"][exp_fresh].tolist(),
    "cycle-2 once E0 = cycle-1 EOC": bool(np.allclose(L2["E0"][exp_once_pos], L1["E_eoc"][exp_fresh], atol=0, rtol=0)),
    "cycle-2 twice from hand list": L2["id"][exp_twice_pos].tolist() == L1["id"][exp_c2_twice_src].tolist() == exp_c2_twice_ids,
    "cycle-2 twice E0 = cycle-1 EOC": bool(np.all(L2["E0"][exp_twice_pos] == L1["E_eoc"][exp_c2_twice_src])),
}
for k, v in chk.items():
    print(f"   C2 {k}: {v}")
    ok2 &= bool(v)
print("   C2 cycle-1 once ids:", L1["id"][exp_once_pos].tolist())
print("   C2 cycle-1 twice ids:", L1["id"][exp_twice_pos].tolist())
print("   C2 cycle-2 twice ids:", L2["id"][exp_twice_pos].tolist())
print("C2", "PASS" if ok2 else "FAIL")

# ---------------- C2b hand-worked genome HB ----------------
b3 = np.zeros(32, int)
b3[pos_of[4]] = b3[pos_of[5]] = 1
b3[pos_of[55]] = 2
gB = rg(b3)
mapB, chB = R.fixed_batch_map(lay, gB)
rB = R.evaluate_population(lay, [gB], 8, keep_loadings=True)[0]
okb = (chB == 2 and np.flatnonzero(mapB == 1).tolist() == [0, 2, 4, 5, 10, 12, 18, 20, 27, 29, 54, 55]
       and [int((mapB == c).sum()) for c in (0, 1, 2)] == [36, 12, 12]
       and all(np.array_equal(np.asarray(ld["batch"]), mapB) for ld in rB["loadings"]))
print(f"   C2b changes {chB}, once positions {np.flatnonzero(mapB == 1).tolist()}, counts "
      f"{[int((mapB == c).sum()) for c in (0, 1, 2)]}")
print("C2b", "PASS" if okb else "FAIL")
