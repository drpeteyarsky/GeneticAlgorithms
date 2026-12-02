"""Checker probe, round 2: decoder, folding, write-back, re-decode, mutation and freeze (checks C1a-C1d, C1f-C1i, C2d).

Run from the copy's root:  python3 check/round-2/probe_decoder.py
Uses the prototype's library (src/ssga/cpga.py) only to build genomes and to call decode / express / blend /
mutate / fold; every property is tested by my own code below.
"""
import sys

import numpy as np

sys.path.insert(0, "src")
from ssga import bwr_toy, cpga as C, reference_ga as R  # noqa: E402

m = bwr_toy.ToyBWR("data/bwr_toy_data.json")
cl = C.CLayout(m)
n = m.n_pos
rng = np.random.default_rng(12345)
lay = R.Layout(m)
reg0 = np.flatnonzero(lay.region == 0)
print("n_pos", n, "Region 0 locations:", reg0.tolist(), "count", len(reg0))

# my own geometry
x = m.nodes[:, 0] + 0.5
y = m.nodes[:, 1] + 0.5
rr = np.hypot(x, y)
tt = np.degrees(np.arctan2(y, x))

# designs
types = list(m.types)
print("types", types, [m.data["fuel_types"][t].get("label", "") for t in types])
UD = {"A": (4.2, 8.0), "B": (3.6, 5.0)}


def make_probe_genomes():
    """At least 1000 genomes: initial draws, full-bound draws, blends and mutants (all expressed)."""
    out = []
    for _ in range(300):
        out.append(C.express(cl, C.random_genome(cl, rng)))
    for _ in range(200):
        g = C.Genome(rng.uniform(-9, 9, n), rng.uniform(-90, 90, n), rng.uniform(3.6, 4.2, n), rng.uniform(5, 8, n), 2.0)
        out.append(C.express(cl, g))
    base = list(out)
    for _ in range(300):
        a, b = rng.choice(len(base), 2, replace=False)
        c1, c2, _ = C.blend(rng, base[a], base[b], True)
        out.append(C.express(cl, c1))
        out.append(C.express(cl, c2))
    for _ in range(300):
        g = out[int(rng.integers(len(out)))]
        h, _ = C.mutate(cl, rng, g, True)
        out.append(C.express(cl, h))
    return out


def check_map(g, tag, fails):
    """C1a, C1b (map), C1c (map), C1f (map), C1h, C1i for one expressed genome."""
    dec = g.dec
    dest = dec["dest"]
    # C1a: each location receives exactly one bundle (moved or fresh)
    inc = np.zeros(n, int)
    for k in range(n):
        if dest[k] >= 0:
            inc[dest[k]] += 1
    fresh = inc == 0
    if inc.max() > 1:
        fails["C1a"].append((tag, "double occupancy"))
    if not np.array_equal(fresh, dec["fresh"]):
        fails["C1a"].append((tag, "fresh flag mismatch"))
    # C1b: chains <= 3 locations, no loops
    pred = np.full(n, -1)
    for k in range(n):
        if dest[k] >= 0:
            pred[dest[k]] = k
    visited = np.zeros(n, bool)
    for h in np.flatnonzero(fresh):
        k, L = h, 0
        while k >= 0:
            visited[k] = True
            L += 1
            k = dest[k]
            if L > 70:
                break
        if L > 3:
            fails["C1b"].append((tag, f"chain length {L}"))
    if not visited.all():
        fails["C1b"].append((tag, f"loop: {np.flatnonzero(~visited).tolist()}"))
    # C1c
    if not fresh[reg0].all():
        fails["C1c"].append((tag, "Region 0 not fresh"))
    # C1f
    des = dec["design"][fresh]
    if not np.isin(des, [types.index("A"), types.index("B")]).all():
        fails["C1f"].append((tag, "design not A/B"))
    # C1g (genome)
    if g.dmax != 2.0:
        fails["C1g"].append((tag, f"dmax {g.dmax}"))
    # C1h: write-back
    mv = dest >= 0
    j = dest[mv]
    if not (np.allclose(g.dr[mv], rr[j] - rr[mv], atol=1e-9, rtol=0) and np.allclose(g.dth[mv], tt[j] - tt[mv], atol=1e-9, rtol=0)):
        fails["C1h"].append((tag, "move not written back"))
    for k in np.flatnonzero(fresh):
        t = types[dec["design"][k]]
        if abs(g.u[k] - UD[t][0]) > 1e-12 or abs(g.d[k] - UD[t][1]) > 1e-12:
            fails["C1h"].append((tag, f"fresh ud not written back at {k}"))
            break
    # C1i: re-decode the written-back genome
    raw = C.Genome(g.dr, g.dth, g.u, g.d, g.dmax)
    d2 = C.decode(cl, raw)
    if not (np.array_equal(d2["dest"], dest) and np.array_equal(d2["design"], dec["design"])):
        fails["C1i"].append((tag, "re-decode differs"))


def main():
    """Run all decoder checks and print a pass/fail line for each."""
    fails = {k: [] for k in ("C1a", "C1b", "C1c", "C1d", "C1f", "C1g", "C1h", "C1i", "C2d")}
    G = make_probe_genomes()
    print("probe genomes:", len(G))
    nf = [int(g.dec["fresh"].sum()) for g in G]
    print("fresh count over probe genomes: min", min(nf), "max", max(nf), "mean", round(float(np.mean(nf)), 2))
    reasons = np.array([g.dec["reason"] for g in G])
    print("reason totals:", {C.REASONS[i]: int((reasons == i).sum()) for i in range(6)})
    for i, g in enumerate(G):
        check_map(g, f"probe{i}", fails)

    # C1d: fold function examples
    ex = [((-3.0, 30.0), (3.0, 30.0)), ((5.0, -10.0), (5.0, 10.0)), ((5.0, 100.0), (5.0, 80.0)),
          ((5.0, -90.0), (5.0, 90.0)), ((5.0, 180.0), (5.0, 0.0)), ((4.0, 45.0), (4.0, 45.0))]
    for (a, b) in ex:
        got = C.fold(*a)
        ok = abs(got[0] - b[0]) < 1e-12 and abs(got[1] - b[1]) < 1e-9
        print(f"fold{a} -> {tuple(round(v, 9) for v in got)}  expected {b}  {'ok' if ok else 'FAIL'}")
        if not ok:
            fails["C1d"].append(("fold", a))
    # C1d: mirror twins decode identically
    for i in range(200):
        g = G[i]
        raw = C.Genome(rng.uniform(-9, 9, n) if i % 2 else g.dr, g.dth, g.u, g.d, 2.0)
        if i % 2:
            raw = C.Genome(rng.uniform(-3, 3, n), rng.uniform(-90, 90, n), g.u, g.d, 2.0)
        # twin 1: theta* -> -theta*  (dth' = -2 th_k - dth)
        tw1 = C.Genome(raw.dr, -2 * tt - raw.dth, raw.u, raw.d, 2.0)
        # twin 2: r* -> -r*  (dr' = -2 r_k - dr)
        tw2 = C.Genome(-2 * rr - raw.dr, raw.dth, raw.u, raw.d, 2.0)
        d0 = C.decode(cl, raw)
        for nm, tw in (("theta", tw1), ("r", tw2)):
            d1 = C.decode(cl, tw)
            if not (np.array_equal(d0["dest"], d1["dest"]) and np.array_equal(d0["design"], d1["design"])):
                fails["C1d"].append((f"twin {nm} {i}", ""))
    # C1g: blend and mutation of frozen genomes never change D_max
    for _ in range(500):
        a, b = rng.choice(len(G), 2, replace=False)
        c1, c2, _ = C.blend(rng, G[a], G[b], True)
        h, _ = C.mutate(cl, rng, G[a], True)
        for z in (c1, c2, h):
            if z.dmax != 2.0:
                fails["C1g"].append(("op", z.dmax))
    # C2d: mutation never changes unexpressed parts (spec mutation section)
    n_mut = 0
    kinds = {}
    for _ in range(6000):
        g = G[int(rng.integers(len(G)))]
        h, (kind, k) = C.mutate(cl, rng, g, True)
        n_mut += 1
        kinds[kind] = kinds.get(kind, 0) + 1
        dec = g.dec
        burned = ~dec["fresh"]
        forced = dec["reason"] == C.FORCED
        if (h.u[burned] != g.u[burned]).any() or (h.d[burned] != g.d[burned]).any():
            fails["C2d"].append(("fresh design at burned location changed", k))
        if (h.dr[forced] != g.dr[forced]).any() or (h.dth[forced] != g.dth[forced]).any():
            fails["C2d"].append(("forced move changed", k))
        if h.dmax != g.dmax:
            fails["C2d"].append(("dmax changed", k))
    print("mutations tested:", n_mut, kinds)
    for k, v in fails.items():
        print(f"{k}: {'PASS' if not v else 'FAIL'}  failures={len(v)}  first={v[:3]}")


if __name__ == "__main__":
    main()
