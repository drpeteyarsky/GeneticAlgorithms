"""Checker round 2, probes C3a, C3b-1, C3b-2, C3b-3, C3c, C3d: hand-built loading patterns (my construction).
Run from the copy root: python3 check/round-2/chk_c3_trends.py"""
import sys
sys.path.insert(0, "src")
import numpy as np
import bwr_toy as b
m = b.model()
nodes = m.nodes; npos = m.n_pos
r = np.hypot(nodes[:, 0] + .5, nodes[:, 1] + .5)
pos = {tuple(n): k for k, n in enumerate(nodes)}
co = list(np.argsort(r, kind="stable"))          # centre-outward position order
batch = m.cand_batch; typ = np.array(m.types)[m.cand_type]
fresh = np.flatnonzero(batch == "fresh"); thrice = np.flatnonzero(batch == "thrice")
burned_ids = np.flatnonzero(batch != "fresh")
print("batches:", {k: int((batch == k).sum()) for k in np.unique(batch)}, "target EFPD", round(m.target_E * m.efpd_per_gwdt, 1))
def ev(p):
    q = m.evaluate_patterns(np.asarray(p)[None]); return {k: float(q[k][0]) for k in ("L_efpd", "rpf_max", "mflcpr", "maprat", "sdm")}
def fill(fixed, others):
    """fixed: {position: cand}; other positions filled centre-outward with the list others."""
    p = -np.ones(npos, int)
    for k, c in fixed.items(): p[k] = c
    it = iter(others)
    for k in co:
        if p[k] < 0: p[k] = next(it)
    assert len(set(p)) == npos; return p
def adj(a, b_): return abs(nodes[a][0] - nodes[b_][0]) + abs(nodes[a][1] - nodes[b_][1]) == 1
def scattered(cl, n):
    """n pairwise non-adjacent positions outside cl, radii nearest cl's mean radius."""
    sc = []
    for k in [k for k in np.argsort(np.abs(r - r[cl].mean()), kind="stable") if k not in cl]:
        if all(not adj(k, s) for s in sc): sc.append(k)
        if len(sc) == n: break
    return sc
def pair(cl, fs, bg, label):
    sc = scattered(cl, len(cl))
    pc = fill(dict(zip(cl, fs)), bg); ps = fill(dict(zip(sc, fs)), bg)
    a_, s_ = ev(pc), ev(ps)
    w = a_["rpf_max"] > s_["rpf_max"] and a_["mflcpr"] > s_["mflcpr"] and a_["maprat"] > s_["maprat"]
    print(f"  {label}: cluster {[tuple(int(v) for v in nodes[k]) for k in cl]} (mean r {r[cl].mean():.2f}) vs scattered {[tuple(int(v) for v in nodes[k]) for k in sc]} (mean r {r[sc].mean():.2f}); fresh types {list(typ[fs])}")
    print(f"     clustered RPF {a_['rpf_max']:.3f} MFLCPR {a_['mflcpr']:.3f} MAPRAT {a_['maprat']:.3f} | scattered RPF {s_['rpf_max']:.3f} MFLCPR {s_['mflcpr']:.3f} MAPRAT {s_['maprat']:.3f} | clustered worse in all three: {w}")
    return w
# C3a
rng = np.random.default_rng(2026); res = []
p_in = co[2]; p_mid = [k for k in co if 3.5 <= r[k] <= 4.6][0]
print(f"C3a positions: interior {tuple(int(v) for v in nodes[p_in])} r={r[p_in]:.2f}, mid {tuple(int(v) for v in nodes[p_mid])} r={r[p_mid]:.2f}")
for base in range(5):
    th = rng.choice(thrice, 2, replace=False)
    fr_out = rng.choice(fresh, 4, replace=False)                 # kept unloaded
    rest = [c for c in rng.permutation(64) if c not in th and c not in fr_out][:npos - 2]
    p = fill({p_in: th[0], p_mid: th[1]}, rest)
    L0 = ev(p)["L_efpd"]
    for k, t, f in ((p_in, th[0], fr_out[0]), (p_mid, th[1], fr_out[1])):
        q = p.copy(); q[k] = f
        L1 = ev(q)["L_efpd"]; res.append(L1 > L0)
        print(f"  base {base} pos {tuple(int(v) for v in nodes[k])}: thrice E={m.cand_E0[t]:.1f} -> fresh {typ[f]}: L {L0:.1f} -> {L1:.1f} EFPD, rises {L1 > L0}")
print("C3a pass:", all(res), f"({sum(res)}/{len(res)})")
# C3b-1 (round-1 construction, exact)
burned_low = sorted(burned_ids, key=lambda c: m.cand_E0[c])[:npos - 4]
A = [c for c in fresh if typ[c] == "A"]; B = [c for c in fresh if typ[c] == "B"]; C = [c for c in fresh if typ[c] == "C"]
sets = [[A[0], B[0], A[1], C[0]], [A[2], A[3], B[1], B[2]], [B[3], C[1], A[4], B[4]]]
res = [pair([pos[(i0 + a, j0 + c)] for a in (0, 1) for c in (0, 1)], fs, burned_low, f"C3b-1 block {(i0, j0)}")
       for (i0, j0), fs in zip([(1, 1), (2, 2), (3, 1)], sets)]
print("C3b-1 pass:", all(res), f"({sum(res)}/{len(res)})")
# C3b-2 (new pairs, random fresh sets and random burned background)
rf, rb = np.random.default_rng(314), np.random.default_rng(315); res = []
for (i0, j0) in [(0, 2), (2, 0), (1, 3)]:
    fs = list(rf.choice(fresh, 4, replace=False)); bg = list(rb.choice(burned_ids, npos - 4, replace=False))
    res.append(pair([pos[(i0 + a, j0 + c)] for a in (0, 1) for c in (0, 1)], fs, bg, f"C3b-2 block {(i0, j0)}"))
print("C3b-2 pass:", all(res), f"({sum(res)}/{len(res)})")
# C3b-3 (8 fresh, 2 x 4 and 4 x 2 blocks)
burned_low8 = sorted(burned_ids, key=lambda c: m.cand_E0[c])[:npos - 8]
fs8 = [A[0], B[0], A[1], C[0], A[2], B[1], A[3], B[2]]
blocks8 = [[pos[(i, j)] for i in (0, 1) for j in (1, 2, 3, 4)], [pos[(i, j)] for i in (1, 2, 3, 4) for j in (2, 3)]]
res = [pair(cl, fs8, burned_low8, f"C3b-3 block {k}") for k, cl in enumerate(blocks8)]
print("C3b-3 pass:", all(res), f"({sum(res)}/{len(res)})")
# C3c
res = []
burned_all = sorted(burned_ids, key=lambda c: m.cand_E0[c])
fr_order = list(dict.fromkeys([x for t in zip(A, B, C + C) for x in t] + list(fresh)))
rc = np.random.default_rng(316)
cases = [(nf, burned_all[:npos - nf], "lowest-exposure burned") for nf in (4, 8, 12)]
cases += [(8, list(rc.choice(burned_ids, npos - 8, replace=False)), f"random burned {i}") for i in range(2)]
for nf, bs, lab in cases:
    fs = fr_order[:nf]
    pin = fill(dict(zip(co[:nf], fs)), bs); pout = fill(dict(zip(co[::-1][:nf], fs)), bs)
    Li, Lo = ev(pin)["L_efpd"], ev(pout)["L_efpd"]; res.append(Lo < Li)
    print(f"  {nf} fresh, {lab}: interior L {Li:.1f} EFPD, periphery L {Lo:.1f} EFPD, lower on periphery {Lo < Li}")
print("C3c pass:", all(res), f"({sum(res)}/{len(res)})")
# C3d
kc = m.kinf_cold(m.cand_type, m.cand_E0)
top4 = list(np.argsort(-kc)[:4])
print("  top-4 cold k-inf candidates:", [(int(c), batch[c], typ[c], round(float(m.cand_E0[c]), 1), round(float(kc[c]), 4)) for c in top4])
others = [c for c in np.random.default_rng(99).permutation(64) if c not in top4][:npos - 4]
cellc = np.array([[nodes[k][0] // 2, nodes[k][1] // 2] for k in range(npos)])
res = []
for ci in ((0, 0), (1, 1), (0, 1)):
    incell = [k for k in range(npos) if tuple(cellc[k]) == ci]
    rcm = r[incell].mean()
    cells = sorted({tuple(int(v) for v in x) for x in cellc}, key=lambda c: (abs(c[0] - ci[0]) + abs(c[1] - ci[1]), c))
    sp = []
    for c in cells:
        ks = [k for k in range(npos) if tuple(cellc[k]) == c]
        if not ks: continue
        sp.append(min(ks, key=lambda k: abs(r[k] - rcm)))
        if len(sp) == 4: break
    a_ = ev(fill(dict(zip(incell, top4)), others)); s_ = ev(fill(dict(zip(sp, top4)), others))
    res.append(a_["sdm"] < s_["sdm"])
    print(f"  cell {ci} nodes {[tuple(int(v) for v in nodes[k]) for k in incell]}: SDM one cell {a_['sdm']:.4f}; spread over {[tuple(int(v) for v in nodes[k]) for k in sp]}: SDM {s_['sdm']:.4f}; worse in one cell {a_['sdm'] < s_['sdm']}")
print("C3d pass:", all(res), f"({sum(res)}/{len(res)})")
