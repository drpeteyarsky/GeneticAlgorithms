"""Physics sanity and trend checks of the toy BWR model (success-test items on physics).

Purpose: show (1) the nodal-solver sanity cases and the two-mode k-inf model, and
(2) that hand-built loading patterns move the surrogates in the directions a BWR
designer expects:
  (a) a thrice-burned assembly swapped for a fresh one raises cycle length;
  (b) clustering fresh assemblies raises peaking and worsens MFLCPR/MAPLHGR margin
      compared with scattering them;
  (c) moving fresh fuel from the interior to the periphery lowers cycle length;
  (d) putting the most reactive assemblies in one control cell worsens cold
      shutdown margin compared with spreading them.
Inputs: data/bwr_toy_data.json (made-up toy data) through src/bwr_toy.py.
Assumptions: the hand-built patterns below are my choice; each comparison keeps
the same set of loaded assemblies (or changes exactly one), so only placement differs.
How to run (from the bundle root):  python3 calcs/s3_trends.py
Writes out/s3_trends.txt, out/s3_trends.json and out/fig-kinf-and-power.png.
The thermal values in (b) are the worst over the cycle on the rodded power shapes (the model holds
the core critical with control rods at each state; see README section 3).
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
import bwr_toy as b  # noqa: E402

OUT = os.path.join(ROOT, "out")
os.makedirs(OUT, exist_ok=True)
m = b.model()
lines = []
res = {}


def say(s=""):
    """Print a line and keep it for the text output."""
    print(s)
    lines.append(s)


def ev(pat):
    """Evaluate one pattern; return a dict of scalars."""
    r = m.evaluate_patterns(np.asarray(pat)[None])
    return {k: float(r[k][0]) for k in ("L_efpd", "mflcpr", "maprat", "rpf_max", "sdm", "cost", "cv")}


def ids(batch, typ=None):
    """Candidate ids of one batch (and fuel type), in inventory order."""
    sel = m.cand_batch == batch
    if typ is not None:
        sel &= m.cand_type == m.types.index(typ)
    return list(np.flatnonzero(sel))


pos_r = np.hypot(m.nodes[:, 0] + 0.5, m.nodes[:, 1] + 0.5)
centre_out = list(np.argsort(pos_r, kind="stable"))


def build(fresh_pos, fresh_ids, burned_ids):
    """Pattern with fresh_ids at fresh_pos; burned_ids fill the other positions centre-outward
    in the given order."""
    pat = -np.ones(m.n_pos, int)
    pat[list(fresh_pos)] = fresh_ids
    rest = [p for p in centre_out if pat[p] < 0]
    pat[rest] = burned_ids[:len(rest)]
    assert len(set(pat)) == m.n_pos and pat.min() >= 0
    return pat


# ---------------------------------------------------------------- S3b sanity
say("== Solver sanity (one-group 2D nodal diffusion) ==")
for name, p in (("hot", m.hot), ("cold", m.cold)):
    say(f"{name}: D = {p['D']} cm, Sigma_a = {p['sigma_a']} /cm, M^2 = {p['D'] / p['sigma_a']:.1f} cm^2, "
        f"node width h = {p['h']} cm, outer albedo = {p['albedo']}, symmetry planes reflective")
sanity = []
for kinf in (0.95, 1.10):
    K = np.where(m.mask, kinf, np.nan)
    k, f, _ = b.solve_core(K, dict(m.hot, albedo=1.0))
    sanity.append(dict(case=f"uniform kinf={kinf}, all reflective", keff=k, err=abs(k - kinf),
                       flux_dev=float(np.nanmax(np.abs(f - 1)))))
    for alb in (0.0, 0.85):
        k, f, pw = b.solve_core(K, dict(m.hot, albedo=alb))
        sanity.append(dict(case=f"uniform kinf={kinf}, outer albedo={alb}", keff=k, err=kinf - k,
                           flux_centre=float(f[0, 0]), flux_edge_min=float(np.nanmin(f)), peak_at_centre=bool(np.nanargmax(f) == 0)))
for s in sanity:
    say("  " + ", ".join(f"{k}={v:.3g}" if isinstance(v, float) else f"{k}={v}" for k, v in s.items()))
res["sanity"] = sanity

say("\n== Two-mode linear reactivity model (hot k-inf) ==")
for t in m.types:
    q = m.data["fuel_types"][t]
    say(f"  {t} ({q['label']}): k0={q['k0']}, poison burnout E_bo={q['E_bo']} GWd/t, peak={q['k_peak']}, "
        f"decline={q['b']}/GWd/t; k-inf at 0/5/E_bo/20/35 GWd/t = "
        + " / ".join(f"{float(b.kinf_two_mode(E, q['k0'], q['E_bo'], q['k_peak'], q['b'])):.3f}"
                     for E in (0, 5, q['E_bo'], 20, 35)))

# ---------------------------------------------------------------- base pattern
A, B, C = ids("fresh", "A"), ids("fresh", "B"), ids("fresh", "C")
once, twice, thrice = ids("once"), ids("twice"), ids("thrice")
fresh = A[:5] + B[:5] + C[:2]                       # 12 fresh
burned = twice[:10] + once + thrice[:3]            # 27 burned: twice-burned in the centre, thrice-burned at the edge
mid = [p for p in centre_out if 1.0 < pos_r[p] < 6.0]
checker = [p for p in mid if (m.nodes[p].sum() % 2 == 0)]
scattered_pos = checker[:12]
base = build(scattered_pos, fresh, burned)
r0 = ev(base)
say("\n== Base pattern (12 fresh scattered on a checkerboard at mid radius) ==")
say("  " + ", ".join(f"{k}={v:.3f}" for k, v in r0.items()))
res["base"] = r0

# (a) thrice-burned -> fresh
say("\n(a) Swap each thrice-burned assembly for an unused fresh A:")
ok_a = []
for tid in thrice[:3]:
    p = int(np.flatnonzero(base == tid)[0])
    pat = base.copy()
    pat[p] = A[5]
    r = ev(pat)
    ok_a.append(r["L_efpd"] > r0["L_efpd"])
    say(f"  position {tuple(int(v) for v in m.nodes[p])}: L {r0['L_efpd']:.1f} -> {r['L_efpd']:.1f} EFPD  (raises: {ok_a[-1]})")
res["a"] = bool(all(ok_a))

# (b) clustered vs scattered fresh
say("\n(b) Same assemblies, fresh clustered in one block vs scattered:")
ok_b = []
for centre in ((2.5, 2.5), (1.5, 3.5), (3.5, 1.5)):
    d = np.hypot(m.nodes[:, 0] + 0.5 - centre[0], m.nodes[:, 1] + 0.5 - centre[1])
    block = list(np.argsort(d, kind="stable")[:12])
    rc = ev(build(block, fresh, burned))
    worse = rc["rpf_max"] > r0["rpf_max"] and rc["mflcpr"] > r0["mflcpr"] and rc["maprat"] > r0["maprat"]
    ok_b.append(worse)
    say(f"  block around {centre}: RPFmax {r0['rpf_max']:.3f} -> {rc['rpf_max']:.3f}, MFLCPR {r0['mflcpr']:.3f} -> "
        f"{rc['mflcpr']:.3f}, MAPRAT {r0['maprat']:.3f} -> {rc['maprat']:.3f}  (worse: {worse})")
res["b"] = bool(all(ok_b))

# (c) interior -> periphery
say("\n(c) Move fresh fuel from the interior to the periphery:")
periph = [p for p in centre_out if pos_r[p] > 5.5]
ok_c = []
rp = ev(build(periph[-12:], fresh, burned))
ok_c.append(rp["L_efpd"] < r0["L_efpd"])
say(f"  all 12 fresh on the outermost positions: L {r0['L_efpd']:.1f} -> {rp['L_efpd']:.1f} EFPD  (lowers: {ok_c[-1]})")
fresh_in = [p for p in scattered_pos]
burned_out = [p for p in periph if m.cand_batch[base[p]] != "fresh"]
for k in range(4):
    pi, po = fresh_in[k], burned_out[-1 - k]
    pat = base.copy()
    pat[pi], pat[po] = base[po], base[pi]
    r = ev(pat)
    ok_c.append(r["L_efpd"] < r0["L_efpd"])
    say(f"  swap fresh at {tuple(int(v) for v in m.nodes[pi])} with burned at edge {tuple(int(v) for v in m.nodes[po])}: L {r0['L_efpd']:.1f} -> "
        f"{r['L_efpd']:.1f} EFPD  (lowers: {ok_c[-1]})")
res["c"] = bool(all(ok_c))

# (d) most reactive assemblies in one control cell vs spread
say("\n(d) The four most reactive (cold) assemblies in one control cell vs spread over four cells:")
kc0 = m.kinf_cold(m.cand_type, m.cand_E0)
top4 = list(np.argsort(-kc0, kind="stable")[:4])
others_f = [i for i in fresh if i not in top4]
extra = [i for i in A + B if i not in fresh and i not in top4][: max(0, 12 - len(others_f) - 4)]
ok_d = []
for cell in (int(m.cell[centre_out[0]]), int(m.cell[int(np.flatnonzero((m.nodes == [2, 2]).all(1))[0])])):
    cell_pos = list(np.flatnonzero(m.cell == cell))[:4]
    # spread: one per cell, the node of each other cell closest to this cell's radius
    rr = pos_r[cell_pos].mean()
    other_cells = sorted({int(c) for c in m.cell} - {cell}, key=lambda c: abs(pos_r[m.cell == c].mean() - rr))[:4]
    spread_pos = [int(np.flatnonzero(m.cell == c)[np.argmin(abs(pos_r[m.cell == c] - rr))]) for c in other_cells]
    fill_f = others_f + extra
    rest_free = [p for p in scattered_pos + mid if p not in cell_pos and p not in spread_pos]
    rest_free = list(dict.fromkeys(rest_free))
    n_fill = 12 - 4
    burned_d = [i for i in burned if i not in top4] + twice[10:] + thrice[3:]
    pat_cl = build(cell_pos + rest_free[:n_fill], top4 + fill_f[:n_fill], burned_d)
    pat_sp = build(spread_pos + rest_free[:n_fill], top4 + fill_f[:n_fill], burned_d)
    rc, rs = ev(pat_cl), ev(pat_sp)
    ok_d.append(rc["sdm"] < rs["sdm"])
    say(f"  top-4 cold k-inf assemblies: " + ", ".join(f"{m.cand_batch[i]} {m.types[m.cand_type[i]]} E={m.cand_E0[i]:.1f}" for i in top4)) if cell == 0 else None
    say(f"  cell {cell} (mean radius {rr:.1f} nodes): SDM spread {rs['sdm']:.4f} -> clustered {rc['sdm']:.4f} dk "
        f"(worse when clustered: {ok_d[-1]})")
res["d"] = bool(all(ok_d))

say("\nSummary: " + ", ".join(f"({k}) {'PASS' if res[k] else 'FAIL'}" for k in "abcd"))

# ---------------------------------------------------------------- figure
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

fig, ax = plt.subplots(1, 2, figsize=(9, 3.6), dpi=150)
E = np.linspace(0, 45, 181)
for t, col in zip(m.types, ("#257de0", "#f47230", "#666666")):
    q = m.data["fuel_types"][t]
    ax[0].plot(E, b.kinf_two_mode(E, q["k0"], q["E_bo"], q["k_peak"], q["b"]), color=col, lw=2, label=f"{t}: {q['label']}")
ax[0].set_xlabel("exposure (GWd/t)")
ax[0].set_ylabel("hot k-inf")
ax[0].legend(frameon=False, fontsize=7)
ax[0].set_title("Two-mode linear reactivity model", fontsize=9, loc="left")
pw = np.full(m.mask.shape, np.nan)
rb = m.evaluate_patterns(base[None])
pw[tuple(m.nodes.T)] = rb["rpf_states"][0, 0]
im = ax[1].imshow(pw, cmap="viridis", origin="upper")
for (i, j) in m.nodes:
    ax[1].text(j, i, f"{pw[i, j]:.2f}", ha="center", va="center", fontsize=6, color="white")
ax[1].set_title(f"Base pattern BOC radial power, rodded (rod position\n{rb['rod_x'][0, 0]:.2f} cells; row/col 0 = symmetry planes)", fontsize=9, loc="left")
fig.colorbar(im, ax=ax[1], shrink=0.8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig-kinf-and-power.png"))

open(os.path.join(OUT, "s3_trends.txt"), "w").write("\n".join(lines) + "\n")
json.dump(res, open(os.path.join(OUT, "s3_trends.json"), "w"), indent=1, default=float)
