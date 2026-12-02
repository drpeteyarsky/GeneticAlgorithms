"""Checker round 1: checks C1, C1e, C2, C2b, C3 (success-test item S1, decoder).

Run from the copy's root:  python3 check/round-1/check_s1.py
My own region layout, repair rule and shuffle decoding, written from mission.md; the prototype's
decoded loadings (evaluate_population keep_loadings=True) are compared against them.
"""
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
N = m.n_pos

# ---------------- my own layout (C3) ----------------
code = {"fresh": 0, "once": 1, "twice": 2}
refb = np.array([code[x] for x in m.cand_batch[m.reference_pattern]])
my_region = np.full(N, 3)
my_region[refb == 2] = 2
centre = (m.nodes[:, 0] <= 3) & (m.nodes[:, 1] <= 3)
my_region[centre & (refb == 0)] = 0
my_region[centre & (refb == 1)] = 1
c3 = dict(n_r2=int((my_region == 2).sum()), n_centre=int(centre.sum()), n_r0=int((my_region == 0).sum()),
          n_r1=int((my_region == 1).sum()), n_r3=int((my_region == 3).sum()),
          centre_overlaps_r2=bool(np.any(centre & (refb == 2))),
          same_as_prototype=bool(np.array_equal(my_region, lay.region)))
# checkerboard: in the centre, fresh where (row+col) has one parity, once on the other
par = (m.nodes[:, 0] + m.nodes[:, 1]) % 2
c3["checkerboard"] = bool(len(set(par[my_region == 0])) == 1 and len(set(par[my_region == 1])) == 1
                          and set(par[my_region == 0]) != set(par[my_region == 1]))
ok3 = (c3["n_r2"] == 12 and c3["n_centre"] == 16 and c3["n_r0"] == 8 and c3["n_r1"] == 8 and c3["n_r3"] == 32
       and not c3["centre_overlaps_r2"] and c3["same_as_prototype"] and c3["checkerboard"])
print("C3", c3, "PASS" if ok3 else "FAIL")

R3 = np.flatnonzero(my_region == 3)
once_ids0 = np.flatnonzero(m.cand_batch == "once")
twice_ids0 = np.flatnonzero(m.cand_batch == "twice")


def my_decode(g, sup1_ids, sup2_ids):
    """My decoding of the batch map and burned ids given supply id lists (ordered by label)."""
    b = my_region.copy()
    b[R3] = g.batch3
    for c, s in ((2, len(sup2_ids)), (1, len(sup1_ids))):
        excess = int((b == c).sum()) - s
        if excess > 0:
            cand = [k for k in R3 if b[k] == c][::-1]
            if excess > len(cand):
                return None  # the mission's repair cannot meet the supply within Region 3
            for k in cand[:excess]:
                b[k] = c - 1
    ids = np.full(N, -1)
    for c, perm, sup in ((1, g.perm1, sup1_ids), (2, g.perm2, sup2_ids)):
        pos = np.flatnonzero(b == c)
        lab = [x for x in perm if x < len(sup)][:len(pos)]
        ids[pos] = np.asarray(sup)[lab]
    return b, ids


def check_genomes(genomes, tag):
    """Decode genomes over 8 cycles with the prototype and check every C1 condition; return (#viol, details)."""
    res = R.evaluate_population(lay, genomes, 8, keep_loadings=True)
    viol = {}

    def bad(k, msg):
        viol.setdefault(k, []).append(msg)

    for gi, (g, r) in enumerate(zip(genomes, res)):
        L = r["loadings"]
        if len(L) != 8:
            bad("n_cycles", (gi, len(L)))
        discharged_twice = set()
        prev = None
        for c, ld in enumerate(L):
            b, ids, E0 = np.asarray(ld["batch"]), np.asarray(ld["id"]), np.asarray(ld["E0"])
            if len(b) != 60 or len(ids) != 60:
                bad("60 positions", (gi, c))
            for rg in (0, 1, 2):
                if np.any(b[my_region == rg] != rg):
                    bad(f"Region {rg} batch", (gi, c + 1, int((b[my_region == rg] != rg).sum())))
            if len(set(ids.tolist())) != 60 or np.any(ids < 0):
                bad("bundle loaded twice / unnumbered", (gi, c + 1))
            if prev is None:
                s1, s2 = list(once_ids0), list(twice_ids0)
            else:
                pb, pid = np.asarray(prev["batch"]), np.asarray(prev["id"])
                s1 = list(pid[pb == 0])           # previous fresh, raster order
                s2 = list(pid[pb == 1])           # previous once, raster order
            if (b == 1).sum() > len(s1):
                bad("once count > supply", (gi, c + 1, int((b == 1).sum()), len(s1)))
            if (b == 2).sum() > len(s2):
                bad("twice count > supply", (gi, c + 1, int((b == 2).sum()), len(s2)))
            mine = my_decode(g, s1, s2)
            if mine is None:
                bad("repair cannot meet supply within Region 3 (mission rule)", (gi, c + 1))
            else:
                mb, mids = mine
                if not np.array_equal(mb, b):
                    bad("batch map != my repair", (gi, c + 1))
                elif not np.array_equal(mids[b > 0], ids[b > 0]):
                    bad("burned ids != my shuffle decoding (labels >= supply skipped)", (gi, c + 1))
            if prev is not None:
                pb, pid = np.asarray(prev["batch"]), np.asarray(prev["id"])
                pE = np.asarray(prev["E_eoc"])
                if not set(ids[b == 1]) <= set(pid[pb == 0]):
                    bad("once bundle not fresh last cycle", (gi, c + 1))
                if not set(ids[b == 2]) <= set(pid[pb == 1]):
                    bad("twice bundle not once last cycle", (gi, c + 1))
            if set(ids.tolist()) & discharged_twice:
                bad("twice-burned bundle returned", (gi, c + 1))
            discharged_twice |= set(ids[b == 2].tolist())
            prev = ld
    nv = sum(len(v) for v in viol.values())
    print(f"{tag}: {len(genomes)} genomes x 8 cycles, violations {nv}")
    for k, v in viol.items():
        print(f"   {k}: {len(v)} e.g. {v[:3]}")
    return nv, res


# ---------------- C1 random genomes ----------------
rng = np.random.default_rng(20261130)
gen = [R.Genome(rng.integers(0, 3, 32), rng.integers(0, 2, lay.Lf), rng.permutation(lay.L1), rng.permutation(lay.L2))
       for _ in range(300)]
print("padded lengths Lf, L1, L2 =", lay.Lf, lay.L1, lay.L2, "(largest possible supply: 60 - 8 = 52)")
nv1 = 0
for i in range(0, 300, 75):
    nv, res = check_genomes(gen[i:i + 75], f"C1 batch {i // 75}")
    nv1 += nv
    r2 = sum(r["n_r2_repair"] for r in res)
    print(f"   prototype's Region 2 overflow count in this batch: {r2}")
print("C1", "PASS" if nv1 == 0 else "FAIL", "total violations", nv1)

# ---------------- C1e edge genome ----------------
ge = R.Genome(np.zeros(32, int), rng.integers(0, 2, lay.Lf), rng.permutation(lay.L1), rng.permutation(lay.L2))
nve, rese = check_genomes([ge], "C1e all-fresh Region 3")
L = rese[0]["loadings"]
for c, ld in enumerate(L[:3]):
    b = np.asarray(ld["batch"])
    print(f"   cycle {c + 1}: fresh {int((b == 0).sum())} once {int((b == 1).sum())} twice {int((b == 2).sum())}; "
          f"Region 2 batches {b[my_region == 2].tolist()}")
print("C1e", "PASS" if nve == 0 else "FAIL")

# ---------------- C2 / C2b hand-worked ----------------
batch3 = np.zeros(32, int)
batch3[0] = batch3[1] = 1      # R3 positions 4, 5 -> once
batch3[-1] = 2                 # R3 position 55 -> twice
head1 = [50, 3, 51, 0, 1, 2, 4, 5, 6, 7, 8, 9]
perm1 = head1 + [x for x in range(lay.L1) if x not in head1]
head2 = [51] + list(range(13))
perm2 = head2 + [x for x in range(lay.L2) if x not in head2]
ftype = np.arange(lay.Lf) % 2
gh = R.Genome(batch3, ftype, perm1, perm2)

# expected, written out by hand from the data file (once ids 30..53, twice ids 54..77)
exp_once = {0: 33, 2: 30, 4: 31, 5: 32, 10: 34, 12: 35, 18: 36, 20: 37, 27: 38, 29: 39}
exp_twice = {8: 54, 17: 55, 25: 56, 33: 57, 40: 58, 47: 59, 52: 60, 53: 61, 55: 62, 56: 63, 57: 64, 58: 65, 59: 66}
exp_fresh = [1, 3, 6, 7, 9, 11, 13, 14, 15, 16, 19, 21, 22, 23, 24, 26, 28, 30, 31, 32, 34, 35, 36, 37, 38, 39,
             41, 42, 43, 44, 45, 46, 48, 49, 50, 51, 54]


def compare(ld, e1, e2, ef, tag):
    """Compare one decoded cycle with hand-written expectations."""
    b, ids, t, E0 = ld["batch"], ld["id"], ld["type"], ld["E0"]
    ok = True
    ok &= sorted(np.flatnonzero(b == 1).tolist()) == sorted(e1)
    ok &= sorted(np.flatnonzero(b == 2).tolist()) == sorted(e2)
    ok &= np.flatnonzero(b == 0).tolist() == ef
    ok &= all(ids[k] == v for k, v in e1.items()) and all(ids[k] == v for k, v in e2.items())
    ok &= all(t[k] == i % 2 for i, k in enumerate(ef))            # i-th fresh position gets ftype[i]
    ok &= all(t[k] == m.cand_type[v] and E0[k] == m.cand_E0[v] for k, v in list(e1.items()) + list(e2.items()))
    ok &= all(E0[k] == 0 for k in ef)
    print(f"{tag}: once {dict((int(k), int(ids[k])) for k in np.flatnonzero(b == 1))}")
    print(f"{tag}: twice {dict((int(k), int(ids[k])) for k in np.flatnonzero(b == 2))}")
    print(f"{tag}: fresh positions {np.flatnonzero(b == 0).tolist()} types {t[b == 0].tolist()}")
    print(tag, "PASS" if ok else "FAIL")
    return ok


ld = R.decode_cycle(lay, gh, lay.once0, lay.twice0)
compare(ld, exp_once, exp_twice, exp_fresh, "C2")
once9 = {k: v[:9] for k, v in lay.once0.items()}
ld = R.decode_cycle(lay, gh, once9, lay.twice0)
exp_once_b = {0: 33, 2: 30, 4: 31, 10: 32, 12: 34, 18: 35, 20: 36, 27: 37, 29: 38}
exp_fresh_b = sorted(exp_fresh + [5])
print("C2b n_repair reported:", ld["n_repair"])
compare(ld, exp_once_b, exp_twice, exp_fresh_b, "C2b")
