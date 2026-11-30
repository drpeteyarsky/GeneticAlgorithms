"""Shortcut-audit probes (not success-test checks). Run from the copy root: python3 check/round-1/audit_probe.py
(1) GA-path (Chebyshev, tol 1e-6) BOC k-eff and RPF vs solve_core (plain, tol 1e-10) on 300 random patterns.
(2) kinf_two_mode with E_bo = 0 and k_peak != k0: is there a jump at E = 0+, and does the model's data check catch it?"""
import sys, json, copy, tempfile, os
sys.path.insert(0, "src")
import numpy as np
import bwr_toy as b
m = b.model()
X = np.random.default_rng(4242).random((300, m.n_cand)); pat = m.decode(X)
r = m.evaluate_patterns(pat); kin = m.kinf_hot(m.cand_type[pat], m.cand_E0[pat])
K = np.full((300,) + m.mask.shape, np.nan); K[:, m.nodes[:, 0], m.nodes[:, 1]] = kin
k1, _, pw = b.solve_core(K, m.hot)
print(f"(1) max |dk| {np.abs(k1 - r['keff'][:, 0]).max():.2e}, max |dRPF| {np.abs(pw[:, m.nodes[:, 0], m.nodes[:, 1]] - r['rpf_boc']).max():.2e}")
print("(2) kinf_two_mode(E=[0, 1e-9, 1], k0=1.15, E_bo=0, k_peak=1.20, b=0.01) =", b.kinf_two_mode(np.array([0, 1e-9, 1.0]), 1.15, 0.0, 1.20, 0.01))
d = json.load(open("data/bwr_toy_data.json")); d["fuel_types"]["C"]["k_peak"] = 1.25
fn = os.path.join("check", "round-1", "audit_bad_C.json"); json.dump(d, open(fn, "w"))
try:
    mm = b.ToyBWR(fn); print("    ToyBWR accepted a no-poison type with k_peak 1.25 != k0 1.15; C k-inf at E=0, 0.5:", mm.kinf_hot(np.array([2, 2]), np.array([0, 0.5])))
except Exception as e:
    print("    rejected:", e)
