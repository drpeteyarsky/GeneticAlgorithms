"""Checker round 1: checks C4 and C5 (success-test item S2, equilibrium evaluation and fitness).

Run from the copy's root (after the README rerun):  python3 check/round-1/check_s2b.py
Adaptation of check_s2.py: each cycle's loadings of BOTH genomes go to evaluate_loading in one call
(P=2), as the prototype evaluates them, so that the toy model's whole-batch solver tolerance does not
differ between my call and the prototype's.  Pass conditions unchanged.
I call the toy model's evaluate_loading myself on each decoded loading, interpolate the target
exposures myself, and recompute every fitness term from the toy-model outputs with the mission's formula.
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
rng = np.random.default_rng(99)
g_rand = R.random_genome(lay, rng)
g_best = R.Genome(**json.load(open("out/run_seed0.json"))["best_genome"])
res = R.evaluate_population(lay, [g_rand, g_best], 8, keep_loadings=True)

# module constants
consts = dict(W=(R.W_K, R.W_PBPR, R.W_SDM, R.W_EOC, R.W_COST), PBPR_REF=R.PBPR_REF, limit=m.lim["bundle_power_limit_MWt"],
              p_assy=m.p_assy, SDM_min=m.lim["SDM_min"], target=R.TARGET_EFPD, data_target=m.target_E * m.efpd_per_gwdt,
              COST_REF=R.COST_REF, N_CYCLES=R.N_CYCLES, F0=R.F0)
print("constants", consts)
ok_const = (consts["W"] == (100.0, 160.0, 160.0, 1.0, 0.2) and consts["PBPR_REF"] == 1.0 and consts["limit"] == 9.0
            and consts["SDM_min"] == 0.01 and consts["target"] == 620.0 and abs(consts["data_target"] - 620) < 1e-9
            and consts["COST_REF"] == 28.8 and consts["N_CYCLES"] == 8)
ref_cost = float(m.cand_cost[m.reference_pattern].sum())
print("reference pattern fresh cost from the data file:", ref_cost)
ok_cost = abs(ref_cost - 28.8) < 1e-9

frac = m.target_E / m.dE
j = int(np.floor(frac))
w = frac - j
print(f"target_E {m.target_E:.6f} GWd/t, dE {m.dE}, target at state {frac:.6f} -> interpolate states {j},{j + 1} w={w:.6f}")


def my_terms(r):
    """Fitness terms from one evaluate_loading result (P=1), my own code."""
    nl = int(r["n_lim"])
    keff_rod = r["keff_rod"][0, :nl]
    pbpr_s = r["rpf_states"][0, :nl].max(axis=1) * m.p_assy / 9.0
    t = dict(f_k=float(np.mean(np.abs(1 - keff_rod))), f_pbpr=float(np.mean(np.maximum(0, pbpr_s / 1.0 - 1))),
             f_sdm=float(max(0.0, 0.01 - r["sdm"][0]) / 0.01), f_eoc=float(r["L_efpd"][0] / 620.0),
             f_cost=float(r["cost"][0] / 28.8))
    t["F_raw"] = -100 * t["f_k"] - 160 * t["f_pbpr"] - 160 * t["f_sdm"] + 1 * t["f_eoc"] - 0.2 * t["f_cost"]
    t["F"] = t["F_raw"] + 800.0
    # for information only: the same averages over the states strictly before the target (0..j)
    t["info_f_k_states_0_to_j"] = float(np.mean(np.abs(1 - r["keff_rod"][0, :j + 1])))
    t["info_f_pbpr_states_0_to_j"] = float(np.mean(np.maximum(0, r["rpf_states"][0, :j + 1].max(axis=1) * m.p_assy / 9.0 - 1)))
    t["n_lim"] = nl
    return t


ok4 = ok5 = True
for name, r in zip(("random genome", "seed-0 best genome"), res):
    L = r["loadings"]
    print(f"\n== {name}: {len(L)} cycles in the loadings, {len(r['cyc_L_efpd'])} in the per-cycle history")
    ok4 &= len(L) == 8 and len(r["cyc_L_efpd"]) == 8
    b1 = np.asarray(L[0]["batch"])
    d1 = np.abs(L[0]["E0"][b1 > 0] - m.cand_E0[L[0]["id"][b1 > 0]]).max()
    print(f"cycle 1 burned BOC exposure vs data file: max |diff| {d1:.3e}")
    ok4 &= d1 == 0
    gi = 0 if name == "random genome" else 1
    my_eoc = []
    for c, ld in enumerate(L):
        LL = [res[0]["loadings"][c], res[1]["loadings"][c]]
        rr = m.evaluate_loading(np.array([x["type"] for x in LL]), np.array([x["E0"] for x in LL]),
                                fresh=np.array([np.asarray(x["batch"]) == 0 for x in LL]))
        rr = {k: (v[gi:gi + 1] if isinstance(v, np.ndarray) and v.ndim >= 1 and len(v) == 2 else v) for k, v in rr.items()}
        Es = rr["E_states"][0]
        my_eoc.append((dict(zip(ld["id"].tolist(), (Es[j] + w * (Es[j + 1] - Es[j])).tolist())), rr))
    worst = 0.0
    for c in range(1, 8):
        ld = L[c]
        b = np.asarray(ld["batch"])
        prev_map = my_eoc[c - 1][0]
        for k in np.flatnonzero(b > 0):
            worst = max(worst, abs(ld["E0"][k] - prev_map[int(ld["id"][k])]))
    print(f"cycles 2-8: max |BOC exposure - my own EOC-at-620-EFPD of that bundle last cycle| = {worst:.3e} GWd/t")
    ok4 &= worst <= 1e-5
    mine = my_terms(my_eoc[7][1])
    mine7 = my_terms(my_eoc[6][1])
    print("my terms, cycle 8:", {k: round(v, 8) for k, v in mine.items()})
    print("prototype        :", {k: round(r[k], 8) for k in ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "F_raw", "F")})
    print("my terms, cycle 7:", {k: round(mine7[k], 8) for k in ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "F")})
    dmax = max(abs(mine[k] - r[k]) for k in ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "F_raw", "F"))
    differs7 = max(abs(mine7[k] - r[k]) for k in ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "F")) > 1e-4
    print(f"max |mine - prototype| = {dmax:.3e}; cycle-7 terms differ from reported: {differs7}")
    ok5 &= dmax <= 1e-5 and differs7
ok5 &= ok_const and ok_cost
print("\nC4", "PASS" if ok4 else "FAIL")
print("C5", "PASS" if ok5 else "FAIL", f"(constants ok {ok_const}, reference cost 28.8 ok {ok_cost})")
