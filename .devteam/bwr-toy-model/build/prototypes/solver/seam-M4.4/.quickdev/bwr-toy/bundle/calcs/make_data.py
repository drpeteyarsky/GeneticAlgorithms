"""Write the made-up toy BWR data file data/bwr_toy_data.json.

Purpose: keep every made-up number of the toy model in one data file, written
by a script so that the values and their reasons are visible in one place.
Inputs: none (all values are made up, chosen to be in a plausible range for a
small BWR; the reasons are in the comments below and in README section 4).
Assumptions: see README section 4 ("Made-up data", "Hard-coded values").
How to run (from the bundle root):  python3 calcs/make_data.py
The file it writes is already in data/; rerunning rewrites the same content.
"""
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data", "bwr_toy_data.json")


def inventory():
    """Return the candidate-assembly inventory as a list of dicts (type, exposure GWd/t, label)."""
    rng = np.random.default_rng(20261130)  # fixed seed: the inventory is part of the problem definition
    inv = []
    for t, n in (("A", 10), ("B", 10), ("C", 6)):
        inv += [dict(type=t, exposure=0.0, batch="fresh") for _ in range(n)]
    # burned assemblies: exposures at the start of this cycle (end of the previous cycle)
    for batch, n, lo, hi in (("once", 14, 10.0, 16.0), ("twice", 14, 21.0, 29.0), ("thrice", 10, 31.0, 38.0)):
        e = np.sort(rng.uniform(lo, hi, n))
        for k, x in enumerate(e):
            inv.append(dict(type="A" if k % 2 == 0 else "B", exposure=round(float(x), 2), batch=batch))
    for k, a in enumerate(inv):
        a["id"] = k
    return inv


DATA = {
    "about": "Made-up toy BWR data (quarter core, mirror symmetry). Not a real plant. Units in keys.",
    "geometry": {
        "quarter_grid": 7,                 # 7 x 7 node grid in the quarter core
        "core_radius_nodes": 7.0,          # keep nodes whose centre lies within this radius (node widths)
        "node_width_cm": 15.24,            # one node = one assembly, 6 inch pitch
        "control_cell": 2,                 # 2 x 2 assemblies around one cruciform blade
    },
    # one-group diffusion parameters, hot (about 40 % void) and cold (20 C, no void)
    "diffusion": {
        "hot":  {"D_cm": 1.30, "sigma_a_per_cm": 0.0130, "albedo": 0.85},   # M^2 = D/Sa = 100 cm^2
        "cold": {"D_cm": 1.10, "sigma_a_per_cm": 0.0156, "albedo": 0.85},   # M^2 = 71 cm^2
    },
    # two-mode linear reactivity model for hot (40 % void, rods out) lattice k-inf vs exposure E (GWd/t):
    #  poisoned fuel: k = k0 + a*E for E <= E_bo (gadolinium suppressed, rising),
    #                 then k = k_peak - b*(E - E_bo) (poison-free linear decline); k_peak = k0 + a*E_bo
    #  unpoisoned fuel (E_bo = 0): k = k0 - b*E
    # cold_swing: cold k-inf = hot k-inf + cold_swing0 - cold_swing_slope*E
    "fuel_types": {
        "A": {"label": "4.2 wt% U-235, 8 Gd rods", "k0": 1.060, "E_bo": 11.0, "k_peak": 1.200, "b": 0.0085,
               "cold_swing0": 0.030, "cold_swing_slope": 0.0003, "cost_Musd": 1.30},
        "B": {"label": "3.6 wt% U-235, 5 Gd rods", "k0": 1.090, "E_bo": 8.0, "k_peak": 1.165, "b": 0.0090,
               "cold_swing0": 0.030, "cold_swing_slope": 0.0003, "cost_Musd": 1.10},
        "C": {"label": "3.2 wt% U-235, no Gd", "k0": 1.150, "E_bo": 0.0, "k_peak": 1.150, "b": 0.0095,
               "cold_swing0": 0.030, "cold_swing_slope": 0.0003, "cost_Musd": 0.85},
    },
    "cycle": {
        "assembly_power_MWt": 4.6,         # core average
        "assembly_mass_tHM": 0.18,
        "dE_step_GWd_t": 2.5,              # core-average exposure per depletion step
        "n_steps": 7,                      # states at 0, 2.5, ..., 17.5 GWd/t (target 15.8 GWd/t inside the range)
        "k_target": 1.000,                 # hot rods-out k-eff at end of cycle in this model (bias included)
        "target_EFPD": 620.0,              # tuned, see README and evidence/tuning-notes.txt
        "linear_slope_dk_per_GWd_t": 0.008, # used only to extrapolate when k-eff never reaches k_target
    },
    "limits": {
        "OLMCPR": 1.38, "CPR0": 2.70,              # MCPR_i = CPR0/(RPF_i * Rfac_i); MFLCPR = OLMCPR/MCPR
        "Rfac_fresh_extra": 0.08, "Rfac_E_scale": 12.0,  # Rfac = 1 + 0.08*max(0, 1 - E/12)
        "avg_LHGR_kW_ft": 4.65, "axial_peak": 1.40,     # APLHGR_i = avg_LHGR * axial_peak * RPF_i
        "MAPLHGR_flat_kW_ft": 12.0, "MAPLHGR_knee_GWd_t": 15.0, "MAPLHGR_slope": 0.09,  # limit vs exposure
        "RPF_max": 1.85,                           # radial peaking design limit
        "SDM_min": 0.010,                          # cold shutdown margin, dk (1 % dk/k)
        "rod_worth_dk_inf": 0.16,                  # cold k-inf reduction of a node inside a rodded cell (cold SDM)
    },
    # hot control-rod treatment: at each depletion state a critical search inserts rods, hottest
    # control cell first, until hot k-eff = k_crit; see README section 3
    "control": {
        "enabled": True,
        "mode": "sequence",                # "sequence": hottest cell first, one cell after another; "ceiling": see bwr_toy.rod_fraction
        "ceiling_width": 0.4,              # used by mode "ceiling" only
        "k_crit": 1.000,                   # hot critical eigenvalue held by the rods (bias included)
        "rod_worth_hot_dk_inf": 0.16,      # hot k-inf reduction of a fully rodded node (same as the cold worth)
        "search_tol_dk": 5e-4,             # critical search stops when |k-eff - k_crit| <= this
        "max_iter": 8,                     # critical search iterations per state
        "x_guess": 1.5,                    # first guess of the rod-sequence position at BOC
        "pc": True,                        # predictor-corrector depletion (mean of start and end rodded shapes)
    },
    "inventory": inventory(),
}

if __name__ == "__main__":
    with open(OUT, "w") as f:
        json.dump(DATA, f, indent=1)
    print("wrote", os.path.normpath(OUT), "with", len(DATA["inventory"]), "candidate assemblies")
