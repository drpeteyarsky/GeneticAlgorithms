"""Checker round 2: checks C4, C5 (S2 equilibrium evaluation and fitness) and C6a, C6b, C6c(1, 2)
(S2b under-relaxation option).

Run from the copy's root (after the README rerun):  python3 check/round-2/check_s2.py
I call the toy model's evaluate_loading myself on each cycle's decoded loadings of both genomes in one
batch (as the prototype evaluates them), interpolate the target exposures myself, recompute the fitness
terms with the mission's formula, and for the under-relaxation follow the supply labels cycle by cycle.
"""
import inspect
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.getcwd(), "src"))
from ssga.bwr_toy import ToyBWR  # noqa: E402
from ssga import reference_ga as R  # noqa: E402

m = ToyBWR(os.path.join("data", "bwr_toy_data.json"))
lay = R.Layout(m)
rng = np.random.default_rng(5150)
g_rand = R.random_genome(lay, rng)
d0 = json.load(open("out/run_seed0.json"))
g_best = R.Genome(**d0["best_genome"])
G = [g_rand, g_best]
NAMES = ("random genome", "seed-0 best genome")

frac = m.target_E / m.dE
J = int(np.floor(frac))
W = frac - J
print(f"target_E {m.target_E:.6f} GWd/t = {m.target_E * m.efpd_per_gwdt:.6f} EFPD; interpolate states {J},{J + 1} w={W:.6f}")


def my_eval(loads_by_genome, c):
    """My evaluate_loading call on cycle c's loadings of both genomes in one batch; returns (r, my EOC (2, n_pos))."""
    LL = [lg[c] for lg in loads_by_genome]
    r = m.evaluate_loading(np.array([x["type"] for x in LL]), np.array([x["E0"] for x in LL]),
                           fresh=np.array([np.asarray(x["batch"]) == 0 for x in LL]))
    Es = r["E_states"]
    return r, Es[:, J] + W * (Es[:, J + 1] - Es[:, J])


def my_terms(r, i):
    """My fitness terms for genome i from an evaluate_loading result."""
    nl = int(r["n_lim"])
    pb = r["rpf_states"][i, :nl].max(axis=1) * m.p_assy / 9.0
    t = dict(f_k=float(np.mean(np.abs(1 - r["keff_rod"][i, :nl]))), f_pbpr=float(np.mean(np.maximum(0, pb / 1.0 - 1))),
             f_sdm=float(max(0.0, 0.01 - r["sdm"][i]) / 0.01), f_eoc=float(r["L_efpd"][i] / 620.0),
             f_cost=float(r["cost"][i] / 28.8))
    t["F_raw"] = -100 * t["f_k"] - 160 * t["f_pbpr"] - 160 * t["f_sdm"] + t["f_eoc"] - 0.2 * t["f_cost"]
    t["F"] = t["F_raw"] + 800.0
    return t


# ================= C4 / C5 (default, relax off) =================
res = R.evaluate_population(lay, G, 8, keep_loadings=True)
loads = [r["loadings"] for r in res]
mine = [my_eval(loads, c) for c in range(len(loads[0]))]
consts = dict(W=(R.W_K, R.W_PBPR, R.W_SDM, R.W_EOC, R.W_COST), PBPR_REF=R.PBPR_REF, limit=m.lim["bundle_power_limit_MWt"],
              SDM_min=m.lim["SDM_min"], target=R.TARGET_EFPD, data_target=m.target_E * m.efpd_per_gwdt,
              COST_REF=R.COST_REF, ref_cost=float(m.cand_cost[m.reference_pattern].sum()), N_CYCLES=R.N_CYCLES, F0=R.F0)
print("constants", consts)
ok_const = (consts["W"] == (100.0, 160.0, 160.0, 1.0, 0.2) and consts["PBPR_REF"] == 1.0 and consts["limit"] == 9.0
            and consts["SDM_min"] == 0.01 and consts["target"] == 620.0 and abs(consts["data_target"] - 620) < 1e-9
            and consts["COST_REF"] == 28.8 and abs(consts["ref_cost"] - 28.8) < 1e-9 and consts["N_CYCLES"] == 8)
ok4 = ok5 = True
for i, (name, r) in enumerate(zip(NAMES, res)):
    L = r["loadings"]
    ok4 &= len(L) == 8 and len(r["cyc_L_efpd"]) == 8
    b1 = np.asarray(L[0]["batch"])
    d1 = float(np.abs(L[0]["E0"][b1 > 0] - m.cand_E0[L[0]["id"][b1 > 0]]).max())
    ok4 &= d1 == 0
    worst = 0.0
    for c in range(1, 8):
        prev = dict(zip(L[c - 1]["id"].tolist(), mine[c - 1][1][i].tolist()))
        b = np.asarray(L[c]["batch"])
        for k in np.flatnonzero(b > 0):
            worst = max(worst, abs(L[c]["E0"][k] - prev[int(L[c]["id"][k])]))
    ok4 &= worst <= 1e-5
    print(f"== {name}: {len(L)} cycles; cycle-1 burned E0 vs data file max|d| {d1:.2e}; cycles 2-8 BOC vs my EOC "
          f"at 620 EFPD of the previous cycle max|d| {worst:.2e} GWd/t")
    t8, t7 = my_terms(mine[7][0], i), my_terms(mine[6][0], i)
    keys = ("f_k", "f_pbpr", "f_sdm", "f_eoc", "f_cost", "F_raw", "F")
    dmax = max(abs(t8[k] - r[k]) for k in keys)
    differs7 = max(abs(t7[k] - r[k]) for k in keys) > 1e-4
    print("   mine cycle 8:", {k: round(t8[k], 7) for k in keys})
    print("   prototype   :", {k: round(r[k], 7) for k in keys})
    print("   mine cycle 7:", {k: round(t7[k], 7) for k in keys})
    print(f"   max|mine - prototype| {dmax:.2e}; cycle-7 terms differ: {differs7}")
    ok5 &= dmax <= 1e-5 and differs7
ok5 &= ok_const
print("C4", "PASS" if ok4 else "FAIL")
print("C5", "PASS" if ok5 else "FAIL", f"(constants ok: {ok_const})")

# ================= C6a off by default =================
defaults = {f.__name__ if hasattr(f, "__name__") else str(f): inspect.signature(f).parameters["relax"].default
            for f in (R.evaluate_population, R.Evaluator.__init__, R.run)}
txt0 = open("out/run_seed0.txt").read().splitlines()[0]
ok6a = R.RELAX is False and all(v is False for v in defaults.values()) and d0["settings"]["relax"] is False \
    and "under-relaxation off" in txt0
print("C6a RELAX =", R.RELAX, "defaults", defaults, "| run_seed0.json relax =", d0["settings"]["relax"], "|", txt0)
print("C6a", "PASS" if ok6a else "FAIL")

# ================= C6b on: label-wise average of cycles 2..n =================
resR = R.evaluate_population(lay, G, 8, keep_loadings=True, relax=True)
loadsR = [r["loadings"] for r in resR]
mineR = [my_eval(loadsR, c) for c in range(8)]
ok6b = True
acts = 0.0
for i, name in enumerate(NAMES):
    L = loadsR[i]
    # supplies by label at the end of each cycle k: label j -> my EOC of the j-th fresh / once position (raster)
    sup_E = []          # sup_E[k][batch] = array of my EOC exposures by label, cycle k (0-based)
    for k in range(8):
        b = np.asarray(L[k]["batch"])
        sup_E.append({1: mineR[k][1][i][np.flatnonzero(b == 0)], 2: mineR[k][1][i][np.flatnonzero(b == 1)]})
    worst = 0.0
    for c in range(1, 8):            # 0-based cycle index c = cycle n+1 with n = c
        n = c
        b = np.asarray(L[c]["batch"])
        for p in np.flatnonzero(b > 0):
            lab = int(L[c]["label"][p])
            bt = int(b[p])
            if n == 1:
                exp = sup_E[0][bt][lab]
            else:
                exp = np.mean([sup_E[k][bt][lab] for k in range(1, n)])   # cycles 2..n are 0-based 1..n-1
            worst = max(worst, abs(L[c]["E0"][p] - exp))
        dflt = np.asarray(loads[i][c]["E0"])
        acts = max(acts, float(np.abs(np.asarray(L[c]["E0"]) - dflt).max()))
    per_cyc = [float(np.abs(np.asarray(L[c]["E0"]) - np.asarray(loads[i][c]["E0"])).max()) for c in range(8)]
    print(f"== relax on, {name}: max|BOC - my label-wise average of cycles 2..n| = {worst:.2e} GWd/t; "
          f"max|BOC(on) - BOC(off)| per cycle {[round(x, 4) for x in per_cyc]}")
    print(f"   F on {resR[i]['F']:.4f} vs off {res[i]['F']:.4f}")
    ok6b &= worst <= 1e-5
ok6b &= acts > 1e-3
print("C6b", "PASS" if ok6b else "FAIL")

# ================= C6c(1) evaluate_population relax=False == default =================
gs = [R.random_genome(lay, rng) for _ in range(20)]
a = R.evaluate_population(lay, gs, 8)
b = R.evaluate_population(lay, gs, 8, relax=False)
same1 = json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)
print("C6c(1) evaluate_population relax=False vs default, 20 genomes, all fields identical:", same1)

# ================= C6c(2) run relax=False == default =================
r1 = R.run(seed=11, pop_size=12, n_gen=4, model=m)
r2 = R.run(seed=11, pop_size=12, n_gen=4, model=m, relax=False)


def strip(o):
    return json.dumps(dict(best=(o["best"][0].as_dict(), o["best"][1]), hof=[(g.as_dict(), r) for g, r in o["hof"]],
                           history=o["history"], n_eval=o["n_eval"]), sort_keys=True)


same2 = strip(r1) == strip(r2)
print("C6c(2) run(seed 11, pop 12, gen 4) relax=False vs default identical:", same2, "best F", r1["best"][1]["F"])
print("C6c parts 1-2", "PASS" if same1 and same2 else "FAIL")
