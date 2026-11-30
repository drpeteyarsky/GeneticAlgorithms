"""Checker round 2, probes C2a, C2b, C4a, C4b, C5a, C5b, C7, K3(i), K4. Run from the copy root:
python3 check/round-2/chk_main.py   (writes check/round-2/chk_main_out.json)"""
import sys, json, traceback
sys.path.insert(0, "src")
import numpy as np
import bwr_toy as b
import ssga
from ssga import ALGORITHMS, Problem, run
m = b.model(); PC = b.BWR_PROBLEMS["BWR-cost"]; PM = b.BWR_PROBLEMS["BWR-margin"]
out = {}
# C2a
X = np.random.default_rng(1).random((7, m.n_cand))
ok = isinstance(PC, Problem) and isinstance(PM, Problem) and Problem is ssga.problems.Problem
for P in (PC, PM):
    r = P.evaluate(X)
    good = isinstance(r, tuple) and len(r) == 3 and all(np.shape(a) == (7,) and np.all(np.isfinite(a)) for a in r) \
        and np.all(r[0] >= 0) and np.all(r[2] >= 0)
    print(f"C2a {P.name}: type ok {ok}, n={P.n}, returns 3 arrays of shape (7,), finite, c>=0, cv>=0: {good}")
    print("    c =", np.round(r[0], 1), " s =", np.round(r[1], 3), " cv =", np.round(r[2], 3))
    ok = ok and good
print("C2a pass:", ok); out["C2a"] = bool(ok)
# C2b
print("C2b: algorithms =", list(ALGORITHMS), "count", len(ALGORITHMS))
pool = []; okb = len(ALGORITHMS) == 10; hits = []
for alg in ALGORITHMS:
    try:
        summ, _, (Xf, c, s, cv) = run(PC, alg, seed=3)
        pool.append(Xf)
        h = np.flatnonzero((cv <= 0) & (c <= 0))
        if len(h): hits.append((alg, Xf[h[0]]))
        print(f"    {alg:12s} completed: best_c {summ['best_c']:.2f}, acc runs-> s_acc {summ['s_acc']:.2f}, final pop feasible&c=0: {len(h)}")
    except Exception:
        okb = False; traceback.print_exc()
print("C2b pass:", okb); out["C2b"] = bool(okb)
# C4a
XR = np.random.default_rng(2468).random((2000, m.n_cand))
r = m.evaluate_patterns(m.decode(XR))
v = r["violations"] > 0
share = v.any(1).mean()
print("C4a: by constraint (MFLCPR, MAPLHGR, peaking, SDM):", np.round(v.mean(0), 4), "at least one:", round(float(share), 4),
      "pass:", 0.05 <= share <= 0.95)
out["C4a"] = dict(share=float(share), pass_=bool(0.05 <= share <= 0.95))
# C5
for alg, seed in (("GA", 10), ("GA", 11), ("GA", 12), ("NSGA-II", 10), ("NSGA-II", 11), ("NSGA-II", 12)):
    Xf, c, s_, cv = run(PC, alg, seed=seed)[2]
    pool.append(Xf)
    h = np.flatnonzero((cv <= 0) & (c <= 0))
    if len(h): hits.append((f"{alg} seed {seed}", Xf[h[0]]))
# C4b
conf = []
for alg, x in hits:
    rr = m.evaluate_patterns(m.decode(x[None]))
    conf.append((alg, float(rr["cv"][0]), float(rr["shortfall"][0]), float(rr["L_efpd"][0]), float(rr["cost"][0])))
print("C4b: re-evaluated first feasible c=0 pattern per algorithm (alg, cv, shortfall, L, cost):")
for t in conf: print("   ", t)
p4b = any(t[1] == 0 and t[2] == 0 for t in conf)
print("C4b pass:", p4b); out["C4b"] = bool(p4b)
XX = np.vstack([XR] + pool)
rr = m.evaluate_patterns(m.decode(XX))
f = rr["cv"] <= 0
L, cost = rr["L_efpd"][f], rr["cost"][f]
pts = np.unique(np.round(np.stack([-L, cost], 1), 6), axis=0)
front = np.array([p for p in pts if not np.any(np.all(pts <= p, 1) & np.any(pts < p, 1))])
print(f"C5: pool {len(XX)} patterns, feasible {int(f.sum())}; non-dominated (max L, min cost): {len(front)} points")
print("    front:", "; ".join(f"({-a:.1f} EFPD, {c_:.2f} M$)" for a, c_ in front[np.argsort(front[:, 1])]))
cmin = cost.min(); Lc = L[cost == cmin].max()
print(f"C5a pass: {len(front) >= 5}")
TGT = m.target_E * m.efpd_per_gwdt
print(f"C5b: cheapest feasible cost {cmin:.2f} M$, its (best) cycle length {Lc:.1f} EFPD; target {TGT:.1f}; pass (L < target): {Lc < TGT}")
out["C5a"] = dict(n=len(front), pass_=bool(len(front) >= 5)); out["C5b"] = dict(cost=float(cmin), L=float(Lc), pass_=bool(Lc < TGT))
# C7
okm = True
for alg in ("SSGA", "GA"):
    summ, _, (Xf, c, s, cv) = run(PM, alg, seed=4)
    print(f"C7 BWR-margin {alg}: best_c {summ['best_c']:.2f}, s range {s.min():.3f}-{s.max():.3f}")
    okm = okm and 0.5 <= s.min() and s.max() <= 2
print("C7 (run part) pass:", okm); out["C7run"] = bool(okm)
# K3(i)
a = run(PC, "SSGA", seed=9)[2]; bb = run(PC, "SSGA", seed=9)[2]
same = all(np.array_equal(x, y) for x, y in zip(a[1:], bb[1:]))
print("K3(i) identical (c,s,cv) on repeat, seed 9:", same); out["K3i"] = bool(same)
# K4
ft = m.tp
kf = m.kinf_hot(np.arange(len(m.types)), np.zeros(len(m.types)))
M2 = m.hot["D"] / m.hot["sigma_a"]; M2c = m.cold["D"] / m.cold["sigma_a"]
best = np.vstack([p[:5] for p in pool[:10]])
kb = m.evaluate_patterns(m.decode(best))["keff"][:, 0]
print(f"K4: fresh hot k-inf at E=0 {np.round(kf,3)} (types {m.types}), peak {ft['k_peak']}; M2 hot {M2:.1f} cm2, cold {M2c:.1f} cm2; h {m.h} cm;"
      f" hot rod worth {m.ctl['rod_worth_hot_dk_inf']}; BOC keff of final-pop patterns {kb.min():.4f}-{kb.max():.4f}")
k4 = np.all((kf >= 1.0) & (kf <= 1.35)) and np.all(ft["k_peak"] <= 1.35) and 30 <= M2 <= 150 and 30 <= M2c <= 150 and 14 <= m.h <= 16 \
    and kb.min() >= 0.98 and kb.max() <= 1.15 and 0.05 <= m.ctl["rod_worth_hot_dk_inf"] <= 0.30
print("K4 pass:", bool(k4)); out["K4"] = bool(k4)
json.dump(out, open("check/round-2/chk_main_out.json", "w"), indent=1)
