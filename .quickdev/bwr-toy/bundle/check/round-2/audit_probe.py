"""Checker round 2, shortcut-audit probes (not success-test checks). Run from the copy root:
python3 check/round-2/audit_probe.py
(1) GA-path BOC all-rods-out k-eff and RPF vs solve_core (tol 1e-10) on 300 random patterns.
(2) kinf_two_mode with E_bo = 0 and k_peak != k0: does the data check still accept it?
(3) Critical search on 2,000 random patterns: at how many (pattern, state) pairs does the rodded k-eff end
    outside k_crit +- search_tol, split into "all rods in and still above" and "rods left but stopped"?
(4) Stuck rod: on 200 random patterns, the model solves the 2 cells with the largest first-order worth;
    how often is the worst stuck cell (all 13 cells solved) another one, and by how much does SDM change?"""
import sys, json, os
sys.path.insert(0, "src")
import numpy as np
import bwr_toy as b
m = b.model()
X = np.random.default_rng(4242).random((300, m.n_cand)); pat = m.decode(X)
r = m.evaluate_patterns(pat); kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
K = np.full((300,) + m.mask.shape, np.nan); K[:, m.nodes[:, 0], m.nodes[:, 1]] = kin
k1, _, pw = b.solve_core(K, m.hot)
print(f"(1) max |dk| {np.abs(k1 - r['keff'][:, 0]).max():.2e}, max |dRPF| {np.abs(pw[:, m.nodes[:, 0], m.nodes[:, 1]] - r['rpf_boc']).max():.2e}")
d = json.load(open("data/bwr_toy_data.json")); d["fuel_types"]["C"]["k_peak"] = d["fuel_types"]["C"]["k0"] + 0.10
fn = os.path.join("check", "round-2", "audit_bad_C.json"); json.dump(d, open(fn, "w"))
try:
    mm = b.ToyBWR(fn); print("(2) ToyBWR accepted a no-poison type with k_peak = k0 + 0.10; C k-inf at E=0, 0.5:", mm.kinf_hot(np.array([2, 2]), np.array([0, 0.5])))
except Exception as e:
    print("(2) rejected:", e)
XR = np.random.default_rng(2468).random((2000, m.n_cand)); rr = m.evaluate_patterns(m.decode(XR))
kc, tol = m.ctl["k_crit"], m.ctl["search_tol_dk"]
kr, x = rr["keff_rod"], rr["rod_x"]
off = np.abs(kr - kc) > tol
allin = off & (kr > kc) & (x >= m.n_cells - 1e-9)
stopped = off & ~allin & (rr["keff"] > kc + tol)
print(f"(3) states {kr.size}; rodded k-eff off k_crit by > {tol}: {int(off.sum())} (all rods in and still above: {int(allin.sum())}; rods left but stopped: {int(stopped.sum())}; "
      f"max |dk| among stopped: {np.abs(kr - kc)[stopped].max() if stopped.any() else 0:.2e}); patterns affected: {int((allin | stopped).any(1).sum())}; within the limit-check states: {int((allin | stopped)[:, :7].any(1).sum())}")
P = 200; pt = m.decode(XR[:P])
t0, E0 = m.cand_type[pt], m.cand_E0[pt]
kcold = m.kinf_cold(t0, E0); rod = kcold - m.lim["rod_worth_dk_inf"]
kk = np.zeros((P, m.n_cells))
for c in range(m.n_cells):
    st = (m.cell == c)[None, :]
    kk[:, c], _ = b.power_iteration(m.Ainv_cold, np.where(st, kcold, rod), tol=1e-8, beta=m.beta_cold)
worst = kk.max(1)
model_k = rr["k_stuck"][:P]
miss = worst - model_k > 1e-6
print(f"(4) model's 2-candidate stuck-rod k-eff below the all-cells worst in {int(miss.sum())} of {P} patterns; max SDM overstatement {np.max(worst - model_k):.2e} dk; "
      f"patterns whose SDM feasibility flips: {int(((rr['sdm'][:P] >= m.lim['SDM_min']) & (rr['sdm'][:P] - (worst - model_k) < m.lim['SDM_min'])).sum())}")
