"""Checker round 2, probes C3b-a, C3b-b1, C3b-b2, C3b-c1, C3b-c2. Run from the copy root:
python3 check/round-2/chk_c3b_physics.py"""
import sys
sys.path.insert(0, "src")
import numpy as np, scipy.linalg as sl
import bwr_toy as b
m = b.model()
# C3b-a
E = np.arange(0, 60.0001, 0.25); ok = True; kinds = set()
for ti, t in enumerate(m.types):
    k = m.kinf_hot(np.full(E.shape, ti), E); Ebo = m.tp["E_bo"][ti]
    if Ebo > 0:
        kinds.add("poison")
        e1, e2 = E <= Ebo + 1e-12, E >= Ebo - 1e-12
        d1 = np.abs(np.diff(k[e1], 2)).max(); d2 = np.abs(np.diff(k[e2], 2)).max()
        s1 = np.diff(k[e1])[0] / .25; s2 = np.diff(k[e2])[0] / .25
        Emax = E[np.argmax(k)]
        good = d1 < 1e-9 and d2 < 1e-9 and abs(s1 - s2) > 1e-4 and abs(Emax - Ebo) < 1e-9 and np.all(k[E < Ebo] < m.tp["k_peak"][ti]) and s2 < 0
        print(f"  type {t}: E_bo {Ebo}, early slope {s1:+.5f}/GWd/t, late slope {s2:+.5f}, 2nd-diff max {d1:.1e}/{d2:.1e}, argmax E {Emax}, k(0) {k[0]:.4f}, k(E_bo) {k.max():.4f}, two-mode ok {good}")
    else:
        kinds.add("none")
        d = np.abs(np.diff(k, 2)).max(); s = np.diff(k)[0] / .25
        good = d < 1e-9 and s < 0
        print(f"  type {t}: no poison, slope {s:+.5f}/GWd/t, 2nd-diff max {d:.1e}, single linear ok {good}")
    ok = ok and good
burned = m.cand_batch != "fresh"
direct = b.kinf_two_mode(m.cand_E0, m.tp["k0"][m.cand_type], m.tp["E_bo"][m.cand_type], m.tp["k_peak"][m.cand_type], m.tp["b"][m.cand_type])
agree = np.allclose(direct[burned], m.kinf_hot(m.cand_type, m.cand_E0)[burned], atol=0, rtol=1e-15)
print("  both kinds present:", kinds == {"poison", "none"}, "; burned BOC k-inf = kinf_two_mode:", agree)
print("C3b-a pass:", bool(ok and kinds == {"poison", "none"} and agree))
# my own solver
def my_solve(K, D, sa, h, alb, sym):
    mask = np.isfinite(K); nodes = [tuple(x) for x in np.argwhere(mask)]; ix = {n: i for i, n in enumerate(nodes)}
    n = len(nodes); A = np.zeros((n, n))
    g = (1 - alb) / (2 * (1 + alb)); d = 2 * D / h
    jphi = 0.0 if g == 0 else d * g / (d + g)       # partial-current albedo with half-node diffusion
    for (i, j), p in ix.items():
        A[p, p] += sa * h * h                       # absorption * area
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            q = (i + di, j + dj)
            if q in ix:
                A[p, p] += D; A[p, ix[q]] -= D      # D/h * (phi_p - phi_q) * h
            elif sym == "quarter" and ((di == -1 and i == 0) or (dj == -1 and j == 0)):
                pass
            else:
                A[p, p] += jphi * h
    F = np.diag(sa * h * h * K[mask])               # nu*Sigma_f = kinf * Sigma_a
    w, V = sl.eig(F, A)
    i = np.argmax(w.real); v = np.abs(V[:, i].real); v /= v.mean()
    fl = np.full(K.shape, np.nan); fl[mask] = v
    return float(w[i].real), fl
hot = m.hot; mask = m.mask
rng = np.random.default_rng(31)
ok = True
for c in range(4):
    if c < 3:
        K = np.where(mask, rng.uniform(0.9, 1.25, mask.shape), np.nan); par = dict(hot)
    else:
        K = rng.uniform(0.9, 1.25, (9, 9)); par = dict(hot, albedo=0.0, symmetry="none")
    k1, f1, _ = b.solve_core(K, par); k2, f2 = my_solve(K, par["D"], par["sigma_a"], par["h"], par["albedo"], par["symmetry"])
    dk, df = abs(k1 - k2), np.nanmax(np.abs(f1 - f2))
    print(f"  case {c}: solve_core keff {k1:.8f}, my solver {k2:.8f}, |dk| {dk:.1e}, max |dflux| {df:.1e}")
    ok = ok and dk < 1e-6 and df < 1e-5
print("C3b-b1 pass:", ok)
# C3b-b2
X = np.random.default_rng(5).random((5, m.n_cand)); pat = m.decode(X)
r = m.evaluate_patterns(pat); ok = True
kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
for p in range(5):
    K = np.full(mask.shape, np.nan); K[tuple(m.nodes.T)] = kin[p]
    k1, _, pw = b.solve_core(K, hot)
    dk = abs(k1 - r["keff"][p, 0]); dp = np.abs(pw[tuple(m.nodes.T)] - r["rpf_boc"][p]).max()
    print(f"  pattern {p}: GA keff {r['keff'][p,0]:.6f}, solve_core {k1:.6f}, |dk| {dk:.1e}, max |dRPF| {dp:.1e}")
    ok = ok and dk < 1e-4 and dp < 1e-3
print("C3b-b2 pass:", ok)
print("C3b-b3 model params: hot", {k: hot[k] for k in ("D", "sigma_a", "h", "albedo", "symmetry")}, "cold", {k: m.cold[k] for k in ("D", "sigma_a", "albedo")})
# C3b-c1
ok = True
for kv in (1.10, 0.95):
    for name, K, par in (("quarter mask", np.where(mask, kv, np.nan), dict(hot, albedo=1.0)),
                         ("8x8 none", np.full((8, 8), kv), dict(hot, albedo=1.0, symmetry="none"))):
        k, fl, _ = b.solve_core(K, par); e = abs(k - kv); fd = np.nanmax(np.abs(fl - 1))
        print(f"  reflective {name} kinf {kv}: keff {k:.12f}, |keff-kinf| {e:.1e}, max|flux-1| {fd:.1e}")
        ok = ok and e <= 1e-6 and fd <= 1e-6
print("C3b-c1 pass:", ok)
# C3b-c2
ok = True
for name, K, par, ctr, row in (("quarter vacuum", np.where(mask, 1.1, np.nan), dict(hot, albedo=0.0), (0, 0), (0, slice(0, None))),
                               ("quarter albedo 0.85", np.where(mask, 1.1, np.nan), dict(hot), (0, 0), (0, slice(0, None))),
                               ("9x9 vacuum none", np.full((9, 9), 1.1), dict(hot, albedo=0.0, symmetry="none"), (4, 4), (4, slice(4, None)))):
    k, fl, _ = b.solve_core(K, par)
    rv = fl[row]; rv = rv[np.isfinite(rv)]
    peak = np.unravel_index(np.nanargmax(fl), fl.shape)
    good = k < 1.1 and peak == ctr and np.all(np.diff(rv) < 0)
    print(f"  {name}: keff {k:.5f} (< 1.1: {k < 1.1}), peak node {tuple(int(x) for x in peak)} (centre {ctr}), centre->edge row {np.round(rv,3)}, ok {good}")
    ok = ok and good
print("C3b-c2 pass:", ok)
# C3b-b4: rodded BOC solve vs solve_core on the rodded k-inf map
X = np.random.default_rng(6).random((5, m.n_cand)); pat = m.decode(X)
r = m.evaluate_patterns(pat); kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
k_aro, phi = b.power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot)
x0 = np.full(5, m.ctl["x_guess"])
x, k_rod, phi_r, f = m.critical_search(kin, phi, k_aro, x0, None)
W = m.ctl["rod_worth_hot_dk_inf"]; ok = True
for p in range(5):
    K = np.full(mask.shape, np.nan); K[tuple(m.nodes.T)] = kin[p] - W * f[p]
    k1, _, pw = b.solve_core(K, hot)
    dk = abs(k1 - r["keff_rod"][p, 0]); dp = np.abs(pw[tuple(m.nodes.T)] - r["rpf_states"][p, 0]).max()
    print(f"  pattern {p}: rod x {x[p]:.3f} (evaluate_patterns {r['rod_x'][p,0]:.3f}), GA rodded keff {r['keff_rod'][p,0]:.6f}, solve_core {k1:.6f}, |dk| {dk:.1e}, max |dRPF| {dp:.1e}")
    ok = ok and dk < 1e-4 and dp < 1e-3
print("C3b-b4 pass:", ok)
