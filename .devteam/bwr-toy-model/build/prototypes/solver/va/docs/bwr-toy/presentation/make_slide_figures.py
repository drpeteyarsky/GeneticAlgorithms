"""Make the figures for the toy BWR model presentation.  Run from the repository root:
    python docs/bwr-toy/presentation/make_slide_figures.py
Every figure comes from the model itself (ssga/bwr_toy.py and the data files in ssga/data/).
The reference loading pattern of each core is followed state by state with the same steps as
ToyBWR.evaluate_patterns, so that the exposure and the rod insertion of every node can be drawn.
Writes PNG files to docs/bwr-toy/presentation/figures/ and prints the numbers quoted on the slides."""
import json
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
from ssga import bwr_toy as b  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)
DATA = os.path.join(ROOT, "ssga", "data")
BLUE, ORANGE, GREEN, GRAY, INK, INK2 = "#257de0", "#f47230", "#2e9e6a", "#c8c8c8", "#191919", "#666666"
plt.rcParams.update({"font.size": 15, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 16, "axes.titlecolor": INK, "font.family": "DejaVu Sans"})
DPI = 160
CMAP = plt.get_cmap("YlOrRd")


def trace(m, pat):
    """Follow one pattern through the cycle; return per-state exposure, rod fraction and power."""
    pat = np.atleast_2d(pat)
    t = m.cand_type[pat]
    E = m.cand_E0[pat].copy()
    S = m.n_steps
    out = dict(E=[], f=[], rpf=[], aro=[], keff=[], x=[])
    phi = phi_r = None
    x_prev = np.full(1, m.ctl["x_guess"])
    for s in range(S + 1):
        kin = m.kinf_hot(t, E)
        k_aro, phi = b.power_iteration(m.Ainv_hot, kin, phi0=phi, tol=1e-6, beta=m.beta_hot)
        x, k_rod, phi_r, f = m.critical_search(kin, phi, k_aro, x_prev, phi_r)
        rpf = phi_r * (kin - m.ctl["rod_worth_hot_dk_inf"] * f)
        rpf = rpf / rpf.mean(axis=1, keepdims=True)
        aro = phi * kin / (phi * kin).mean(axis=1, keepdims=True)
        x_prev = np.where(x > 0, x, x_prev)
        for k, v in (("E", E), ("f", f), ("rpf", rpf), ("aro", aro), ("keff", k_aro), ("x", x)):
            out[k].append(v[0].copy() if np.ndim(v) == 2 else float(v[0]))
        if s < S:
            *_, rpf_end = m.state_solve(m.kinf_hot(t, E + rpf * m.dE), phi, x_prev, phi_r)
            E = E + 0.5 * (rpf + rpf_end) * m.dE
    return {k: np.array(v) for k, v in out.items()}


def grid(m, v):
    g = np.full(m.mask.shape, np.nan)
    g[m.nodes[:, 0], m.nodes[:, 1]] = v
    return g


def draw_map(ax, m, vals, norm, fmt="{:.2f}", rods=None, title="", fs=9, cmap=CMAP, text=True):
    n = m.mask.shape[0]
    for k, (i, j) in enumerate(m.nodes):
        c = cmap(norm(vals[k]))
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=c, edgecolor="white", lw=1.2))
        if text:
            lum = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
            ax.text(j + 0.5, i + 0.5, fmt.format(vals[k]), ha="center", va="center", fontsize=fs,
                    color="white" if lum < 0.5 else INK)
    if rods is not None:
        draw_rods(ax, m, rods)
    ax.set_xlim(-0.2, n + 0.2); ax.set_ylim(n + 0.2, -0.2); ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([0, n], [0, 0], color=INK2, lw=1.5, ls=":"); ax.plot([0, 0], [0, n], color=INK2, lw=1.5, ls=":")
    if title:
        ax.set_title(title)


def draw_rods(ax, m, f_node, color="#1f3b73"):
    """Draw a cruciform blade at the center of each 2 x 2 control cell, with its line width set by the
    insertion fraction (no blade drawn when the cell is out)."""
    cs = m.data["geometry"]["control_cell"]
    for c in range(m.n_cells):
        idx = np.flatnonzero(m.cell == c)
        fr = f_node[idx[0]]
        if fr <= 0.02:
            continue
        i0, j0 = (m.nodes[idx[0]] // cs) * cs
        ci, cj = i0 + cs / 2, j0 + cs / 2
        a = 0.85
        ax.plot([cj - a, cj + a], [ci, ci], color=color, lw=1.5 + 5 * fr, solid_capstyle="butt", alpha=0.9)
        ax.plot([cj, cj], [ci - a, ci + a], color=color, lw=1.5 + 5 * fr, solid_capstyle="butt", alpha=0.9)


def save(fig, name):
    fig.savefig(os.path.join(OUT, name), dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)


cores = {n: b.ToyBWR(os.path.join(DATA, f)) for n, f in
         ((240, "bwr_toy_data.json"), (560, "bwr_toy_data_560.json"), (764, "bwr_toy_data_764.json"))}
m = cores[240]
Ex = np.arange(m.n_steps + 1) * m.dE
tr = trace(m, m.reference_pattern)
res = m.evaluate_patterns(m.reference_pattern[None])
print("240 reference: L %.1f EFPD, MFLCPR %.3f, RPF %.2f, SDM %.4f, R %.4f, cost %.2f, n_fresh %d"
      % (res["L_efpd"][0], res["mflcpr"][0], res["rpf_max"][0], res["sdm"][0], res["R"][0], res["cost"][0],
         res["n_fresh"][0]))
assert np.allclose(tr["keff"], res["keff"][0], atol=2e-5), "trace does not match evaluate_patterns"
assert np.allclose(tr["rpf"], res["rpf_states"][0], atol=2e-3)
print("keff ARO", np.round(tr["keff"], 4))
print("rod x", np.round(tr["x"], 2))
print("max rodded power per state", np.round(tr["rpf"].max(axis=1), 2))
print("max ARO power BOC %.2f, rodded %.2f" % (tr["aro"][0].max(), tr["rpf"][0].max()))

# --- 1. three core outlines, to scale -------------------------------------------------------------
fig, axs = plt.subplots(1, 3, figsize=(14, 5.2), gridspec_kw=dict(width_ratios=[9, 13, 16]))
for ax, (n, mm) in zip(axs, cores.items()):
    cs = mm.data["geometry"]["control_cell"]
    for k, (i, j) in enumerate(mm.nodes):
        ci, cj = i // cs, j // cs
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=["#cfe0f7", "#fde3d3"][(ci + cj) % 2],
                                   edgecolor="white", lw=0.8))
    N = 16
    ax.set_xlim(-0.3, N + 0.3); ax.set_ylim(N + 0.3, -0.3); ax.set_aspect("equal"); ax.axis("off")
    ax.plot([0, N], [0, 0], color=INK2, lw=1.2, ls=":"); ax.plot([0, 0], [0, N], color=INK2, lw=1.2, ls=":")
    ax.set_title(f"{n} assemblies\n{mm.n_pos} in the quarter, {mm.n_cells} control cells", fontsize=15)
fig.tight_layout()
save(fig, "fig-cores.png")

# --- 2. k-inf lines --------------------------------------------------------------------------------
E = np.linspace(0, 50, 501)
fig, ax = plt.subplots(figsize=(11, 5.6))
for typ, col in zip(m.types, (BLUE, ORANGE)):
    i = m.types.index(typ)
    k = b.kinf_two_mode(E, m.tp["k0"][i], m.tp["E_bo"][i], m.tp["k_peak"][i], m.tp["b"][i])
    ax.plot(E, k, color=col, lw=3, label=f"type {typ}: " + m.data["fuel_types"][typ]["label"])
for lo, hi, lab in ((15.17, 18.81, "once-burned\nat BOC"), (31.01, 36.72, "twice-burned\nat BOC")):
    ax.axvspan(lo, hi, color=GRAY, alpha=0.45, lw=0)
    ax.text((lo + hi) / 2, 0.86, lab, ha="center", va="bottom", fontsize=13, color=INK2)
ax.axhline(1.0, color=INK2, lw=1, ls="--")
ax.set_xlabel("assembly exposure (GWd/t)"); ax.set_ylabel("hot k-inf (45% void, rods out)")
ax.set_xlim(0, 50); ax.set_ylim(0.85, 1.25)
ax.legend(frameon=False, loc="upper right", fontsize=13)
fig.tight_layout()
save(fig, "fig-kinf.png")

# --- 3. reference loading pattern -----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 7.2))
style = {"fresh": ("#257de0", "white"), "once": ("#cfe0f7", INK), "twice": ("#9e9e9e", "white")}
ref = m.reference_pattern
for k, (i, j) in enumerate(m.nodes):
    c = ref[k]
    bt = m.cand_batch[c]
    fc, tc = style[bt]
    lab = m.types[m.cand_type[c]] if bt == "fresh" else ("1" if bt == "once" else "2")
    ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="white", lw=2))
    ax.text(j + 0.5, i + 0.42, lab, ha="center", va="center", fontsize=15, color=tc, fontweight="bold")
    ax.text(j + 0.5, i + 0.78, f"{m.cand_E0[c]:.0f}", ha="center", va="center", fontsize=9, color=tc)
ax.set_xlim(-0.2, 9.2); ax.set_ylim(9.2, -0.2); ax.set_aspect("equal"); ax.axis("off")
ax.plot([0, 9], [0, 0], color=INK2, lw=1.5, ls=":"); ax.plot([0, 0], [0, 9], color=INK2, lw=1.5, ls=":")
fig.tight_layout()
save(fig, "fig-loading.png")
nb = {k: int(sum(m.cand_batch[ref] == k)) for k in ("fresh", "once", "twice")}
print("reference batches", nb)

# --- 4. BOC power: all rods out vs critical rodded ------------------------------------------------
norm = Normalize(0.3, 2.3)
fig, axs = plt.subplots(1, 2, figsize=(13, 6.6))
draw_map(axs[0], m, tr["aro"][0], norm, title=f"all rods out (k-eff {tr['keff'][0]:.3f}), peak {tr['aro'][0].max():.2f}", fs=10)
draw_map(axs[1], m, tr["rpf"][0], norm, rods=tr["f"][0], title=f"critical rods ({tr['x'][0]:.1f} cells), peak {tr['rpf'][0].max():.2f}", fs=10)
sm = plt.cm.ScalarMappable(norm=norm, cmap=CMAP)
cb = fig.colorbar(sm, ax=axs, shrink=0.75, pad=0.02); cb.set_label("relative assembly power")
save(fig, "fig-power-boc.png")

# --- 5. rods over the cycle ------------------------------------------------------------------------
states = (0, 3, 6)
fig = plt.figure(figsize=(15, 5.4))
gs = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, 1.25], wspace=0.08)
for c, s in enumerate(states):
    ax = fig.add_subplot(gs[0, c])
    draw_map(ax, m, tr["rpf"][s], norm, rods=tr["f"][s], text=False,
             title=f"{Ex[s]:.1f} GWd/t\n{tr['x'][s]:.1f} cells rodded")
ax = fig.add_subplot(gs[0, 3])
ax.plot(Ex, tr["x"], color="#1f3b73", lw=3, marker="o", ms=7)
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel("rodded cells (of 17)")
ax.set_ylim(0, max(6, tr["x"].max() * 1.2)); ax.yaxis.set_label_position("right"); ax.yaxis.tick_right()
ax.spines["right"].set_visible(True); ax.spines["left"].set_visible(False)
ax.set_title("rod sequence position x")
save(fig, "fig-rods-cycle.png")

# --- 6. burnup: exposure at BOC and EOC, and the gain -----------------------------------------------
s_end = m.n_steps
fig, axs = plt.subplots(1, 3, figsize=(16, 6.0))
nE = Normalize(0, 45)
cmE = plt.get_cmap("viridis_r")
draw_map(axs[0], m, tr["E"][0], nE, fmt="{:.0f}", cmap=cmE, fs=10, title="exposure at BOC (GWd/t)")
draw_map(axs[1], m, tr["E"][s_end], nE, fmt="{:.0f}", cmap=cmE, fs=10, title=f"exposure after {Ex[s_end]:.1f} GWd/t")
gain = tr["E"][s_end] - tr["E"][0]
draw_map(axs[2], m, gain, Normalize(5, 30), fmt="{:.0f}", cmap=plt.get_cmap("Blues"), fs=10,
         title="exposure gained (GWd/t)")
fig.tight_layout()
save(fig, "fig-burnup.png")
print("gain min %.1f max %.1f mean %.2f" % (gain.min(), gain.max(), gain.mean()))

# --- 7. k-eff and cycle length -----------------------------------------------------------------------
L = res["L_efpd"][0]
LE = L / m.efpd_per_gwdt
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.axhline(m.k_target, color=INK2, lw=1.2)
ax.plot(Ex, tr["keff"], color=BLUE, lw=3, marker="o", ms=7, label="hot all-rods-out k-eff")
ax.plot([Ex[-1], LE], [tr["keff"][-1], m.k_target], color=BLUE, lw=2, ls="--")
ax.axvline(LE, color=ORANGE, lw=2, ls="--")
ax.axvline(m.target_E, color=GREEN, lw=2, ls=":")
ax.text(LE + 0.2, 1.077, f"end of cycle\n{LE:.1f} GWd/t\n= {L:.0f} EFPD", color=ORANGE, fontsize=14, va="top")
ax.text(m.target_E - 0.2, 1.077, f"target\n{m.target_E:.2f} GWd/t\n= 620 EFPD", color=GREEN, fontsize=14,
        va="top", ha="right")
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel("k-eff")
sec = ax.secondary_xaxis("top", functions=(lambda e: e * m.efpd_per_gwdt, lambda d: d / m.efpd_per_gwdt))
sec.set_xlabel("EFPD")
ax.set_xlim(0, 20); ax.set_ylim(0.985, 1.08)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
save(fig, "fig-keff.png")

# --- 8. thermal limit over the cycle -----------------------------------------------------------------
lim = m.lim
rfac = 1.0 + lim["Rfac_fresh_extra"] * np.maximum(0.0, 1.0 - tr["E"] / lim["Rfac_E_scale"])
mfl_s = (lim["OLMCPR"] * tr["rpf"] * rfac / lim["CPR0"]).max(axis=1)
fig, ax = plt.subplots(figsize=(11, 5.4))
ax.axhline(1.0, color=ORANGE, lw=2, ls="--")
ax.text(0.2, 1.005, "limit (MFLCPR = 1)", color=ORANGE, fontsize=13, va="bottom")
ax.plot(Ex, mfl_s, color=BLUE, lw=3, marker="o", ms=7, label="MFLCPR (rodded power)")
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel("MFLCPR")
ax.set_xlim(0, 18); ax.set_ylim(0.8, 1.25)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
save(fig, "fig-mflcpr.png")
print("MFLCPR per state", np.round(mfl_s, 3))

# --- 9. BOC rodded power of the reference pattern in the three cores -------------------------------
fig, axs = plt.subplots(1, 3, figsize=(15, 5.6), gridspec_kw=dict(width_ratios=[9, 13, 16]))
normP = Normalize(0.0, 5.0)
for ax, (n, mm) in zip(axs, cores.items()):
    t3 = trace(mm, mm.reference_pattern)
    r3 = mm.evaluate_patterns(mm.reference_pattern[None])
    draw_map(ax, mm, t3["rpf"][0], normP, text=False,
             title=f"{n} assemblies\nRPF {r3['rpf_max'][0]:.2f}, MFLCPR {r3['mflcpr'][0]:.2f}")
    N = 16
    ax.set_xlim(-0.3, N + 0.3); ax.set_ylim(N + 0.3, -0.3)
    print(n, "reference: L %.0f MFLCPR %.3f RPF %.2f SDM %.4f" % (r3["L_efpd"][0], r3["mflcpr"][0], r3["rpf_max"][0], r3["sdm"][0]))
sm = plt.cm.ScalarMappable(norm=normP, cmap=CMAP)
cb = fig.colorbar(sm, ax=axs, shrink=0.8, pad=0.02); cb.set_label("relative power (BOC, rodded)")
save(fig, "fig-sizes.png")
print("done")

# --- 10. BOC all-rods-out power alone ----------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 7.0))
draw_map(ax, m, tr["aro"][0], norm, fs=11)
sm = plt.cm.ScalarMappable(norm=norm, cmap=CMAP)
cb = fig.colorbar(sm, ax=ax, shrink=0.75, pad=0.02); cb.set_label("relative assembly power")
save(fig, "fig-power-aro.png")
