"""Make the figures for the toy BWR model presentation (model version 2.0.0).  Run from the repository root:
    python docs/bwr-toy/presentation/make_slide_figures.py
Every figure comes from the model itself, through the public interface of the package ``toybwr`` and its own data
files (``toybwr.core_data_path``).  The control cells come from the model's ``cell`` and ``cell_bladed``, never from
a copy of the rule (the manual, Section 4.1); the edge cells without a blade, whose assemblies are never rodded,
are drawn hatched as in Figure 1 of the manual.  The reference loading pattern of each core is followed state by
state with the same public steps the model's cycle takes (``haling_shape``, ``state_solve``, ``critical_search``),
so that the exposure and the rod insertion of every node can be drawn; the trace is checked against
``evaluate_patterns``.  Writes PNG files to docs/bwr-toy/presentation/figures/ and prints every number that a
figure shows."""
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize
from matplotlib.patches import Patch

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
import toybwr  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GREEN, GRAY, INK, INK2 = "#257de0", "#f47230", "#2e9e6a", "#c8c8c8", "#191919", "#666666"
NONE_FILL, HATCH_INK = "#d9d9d9", "#4d4d4d"     # never-rodded cells, as in Figure 1 of the manual
plt.rcParams.update({"font.size": 15, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 16, "axes.titlecolor": INK, "font.family": "DejaVu Sans"})
DPI = 160
CMAP = plt.get_cmap("YlOrRd")


def trace(m, pat):
    """Follow one loading pattern through the cycle, as the model's cycle does; return per-state arrays:
    E (exposure), f (rod insertion fraction), rpf (rodded relative power), aro (all-rods-out relative power),
    keff (all-rods-out hot k-eff) and x (rod position)."""
    pat = np.atleast_2d(pat)
    t = m.cand_type[pat]
    E = m.cand_E0[pat].copy()
    S = m.n_steps
    out = dict(E=[], f=[], rpf=[], aro=[], keff=[], x=[])
    phi = phi_r = None
    x_prev = np.full(1, m.ctl["x_guess"])
    p_hal = m.haling_shape(t, E) if m.ctl.get("rank_by", "haling") == "haling" else None
    for s in range(S + 1):
        kin = m.kinf_hot(t, E)
        k_aro, phi_a, x, k_rod, phi_rn, rpf = m.state_solve(kin, phi, x_prev, phi_r, p_hal)
        f = m.critical_search(kin, phi_a, k_aro, x_prev, phi_r, p_hal)[3]      # the same search, for the rod map
        aro = phi_a * kin / (phi_a * kin).mean(axis=1, keepdims=True)
        for k, v in (("E", E), ("f", f), ("rpf", rpf), ("aro", aro), ("keff", k_aro), ("x", x)):
            out[k].append(v[0].copy() if np.ndim(v) == 2 else float(v[0]))
        phi, phi_r = phi_a, phi_rn
        x_prev = np.where(x > 0, x, x_prev)
        if s < S:
            *_, rpf_end = m.state_solve(m.kinf_hot(t, E + rpf * m.dE), phi, x_prev, phi_r, p_hal)
            E = E + 0.5 * (rpf + rpf_end) * m.dE
    return {k: np.array(v) for k, v in out.items()}


def cell_kind(m):
    """Return the kind of each node's cell, from the model's cells: center, plane, interior or none (no blade)."""
    cell, bladed = np.asarray(m.cell), np.asarray(m.cell_bladed, bool)
    size = np.bincount(cell, minlength=m.n_cells)
    kind = np.where(~bladed, "none", np.where(size == 1, "center", np.where(size == 2, "plane", "interior")))
    return kind[cell]


def outlines(ax, m, lw=1.4, color=INK):
    """Draw a line wherever two neighboring nodes lie in different cells, and along the outer core edge."""
    pos = {(int(i), int(j)): k for k, (i, j) in enumerate(m.nodes)}
    for k, (i, j) in enumerate(m.nodes):
        for di, dj, seg in ((1, 0, ([j, j + 1], [i + 1, i + 1])), (0, 1, ([j + 1, j + 1], [i, i + 1])),
                            (-1, 0, ([j, j + 1], [i, i])), (0, -1, ([j, j], [i, i + 1]))):
            nb = pos.get((i + di, j + dj))
            if (nb is None and (i + di >= 0 and j + dj >= 0)) or (nb is not None and m.cell[nb] != m.cell[k]):
                ax.plot(*seg, color=color, lw=lw, solid_capstyle="butt")


def hatch_unrodded(ax, m):
    """Hatch the nodes of the cells without a blade (never rodded), over whatever is drawn below."""
    for k in np.flatnonzero(cell_kind(m) == "none"):
        i, j = m.nodes[k]
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor="none", edgecolor=HATCH_INK, lw=0, hatch="////",
                                   hatchcolor=HATCH_INK, alpha=0.55))


def grid_axes(ax, n):
    """Frame a quarter-core map of n x n nodes, with the two symmetry planes dotted."""
    ax.set_xlim(-0.2, n + 0.2); ax.set_ylim(n + 0.2, -0.2); ax.set_aspect("equal")
    ax.axis("off")
    ax.plot([0, n], [0, 0], color=INK2, lw=1.5, ls=":"); ax.plot([0, 0], [0, n], color=INK2, lw=1.5, ls=":")


def draw_map(ax, m, vals, norm, fmt="{:.2f}", rods=None, title="", fs=9, cmap=CMAP, text=True, cells=False):
    """Draw one quarter-core map of node values; with rods (node fractions), also the cells and the blades."""
    for k, (i, j) in enumerate(m.nodes):
        c = cmap(norm(vals[k]))
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=c, edgecolor="white", lw=1.2))
        if text:
            lum = 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]
            ax.text(j + 0.5, i + 0.5, fmt.format(vals[k]), ha="center", va="center", fontsize=fs,
                    color="white" if lum < 0.5 else INK)
    if rods is not None or cells:
        hatch_unrodded(ax, m)
        outlines(ax, m, lw=1.2, color=INK2)
    if rods is not None:
        draw_rods(ax, m, rods)
    grid_axes(ax, m.mask.shape[0])
    if title:
        ax.set_title(title)


def blade_center(m, c):
    """Return the (row, column) of the blade of cell c in the quarter-core drawing: the middle of the cell's full-core
    footprint.  A cell one node wide that touches a symmetry plane is mirrored across it, so its blade lies on it."""
    idx = np.flatnonzero(m.cell == c)
    out = []
    for ax_ in (0, 1):
        lo, hi = m.nodes[idx, ax_].min(), m.nodes[idx, ax_].max()
        out.append(0.0 if (lo == hi == 0) else (lo + hi + 1) / 2)
    return out


def draw_rods(ax, m, f_node, color="#1f3b73"):
    """Draw a cross-shaped blade at the middle of each bladed cell, its line width set by the insertion fraction
    (no blade drawn when the cell is out).  A blade on a symmetry plane is drawn as its half inside the quarter."""
    for c in np.flatnonzero(m.cell_bladed):
        idx = np.flatnonzero(m.cell == c)
        fr = f_node[idx].max()
        if fr <= 0.02:
            continue
        ci, cj = blade_center(m, c)
        a = 0.85
        w = 1.5 + 5 * fr
        ax.plot([max(cj - a, 0), cj + a], [ci, ci], color=color, lw=w, solid_capstyle="butt", alpha=0.9)
        ax.plot([cj, cj], [max(ci - a, 0), ci + a], color=color, lw=w, solid_capstyle="butt", alpha=0.9)


def save(fig, name):
    """Save one figure as PNG in OUT."""
    fig.savefig(os.path.join(OUT, name), dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)


NUM = []


def num(figure, what, value):
    """Record one number that a figure shows (printed at the end, for the Writer's table)."""
    NUM.append((figure, what, value))
    return value


cores = {n: toybwr.ToyBWR(toybwr.core_data_path(n)) for n in (240, 560, 764)}
m = cores[240]
print("model", m.version)
Ex = np.arange(m.n_steps + 1) * m.dE
tr = trace(m, m.reference_pattern)
res = m.evaluate_patterns(m.reference_pattern[None])
assert np.allclose(tr["keff"], res["keff"][0], atol=1e-12), "trace does not match evaluate_patterns (keff)"
assert np.allclose(tr["x"], res["rod_x"][0], atol=1e-12), "trace does not match evaluate_patterns (rod_x)"
assert np.allclose(tr["rpf"], res["rpf_states"][0], atol=1e-12), "trace does not match evaluate_patterns (rpf)"
assert np.allclose(tr["E"], res["E_states"][0], atol=1e-12), "trace does not match evaluate_patterns (E)"
counted = res["n_lim"] if np.ndim(res["n_lim"]) == 0 else res["n_lim"][0]
counted = int(counted)

# --- 1. three core outlines, to scale, with the control cells from the model -----------------------------
STYLE = {"center": ("#8dbbf0", "center cell, bladed"), "plane": ("#fbd3bd", "cell on a symmetry plane, bladed"),
         "interior": ("#e8f1fc", "interior cell, bladed"), "none": (NONE_FILL, "edge cell without a blade: never rodded")}
fig, axs = plt.subplots(1, 3, figsize=(14, 6.2), gridspec_kw=dict(width_ratios=[9, 13, 16]))
for ax, (n, mm) in zip(axs, cores.items()):
    kinds = cell_kind(mm)
    for k, (i, j) in enumerate(mm.nodes):
        kd = kinds[k]
        ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=STYLE[kd][0], edgecolor="white", lw=0.6,
                                   hatch="////" if kd == "none" else None, hatchcolor=HATCH_INK))
    outlines(ax, mm, lw=1.1)
    N = 16
    ax.set_xlim(-0.3, N + 0.3); ax.set_ylim(N + 0.3, -0.3); ax.set_aspect("equal"); ax.axis("off")
    n_side = mm.mask.shape[0]
    ax.plot([0, n_side], [0, 0], color=INK2, lw=1.2, ls=":"); ax.plot([0, 0], [0, n_side], color=INK2, lw=1.2, ls=":")
    nb = int(np.sum(mm.cell_bladed))
    nn = int(np.sum(kinds == "none"))
    ax.set_title(f"{n} assemblies\n{mm.n_pos} in the quarter\n{mm.n_cells} cells, {nb} with a blade", fontsize=14,
                 loc="left")
    num("fig-cores", f"{n}: quarter-core assemblies", mm.n_pos)
    num("fig-cores", f"{n}: control cells", mm.n_cells)
    num("fig-cores", f"{n}: bladed cells", nb)
    num("fig-cores", f"{n}: never-rodded quarter-core assemblies (not printed)", nn)
handles = [Patch(facecolor=STYLE[kd][0], edgecolor=INK, lw=0.8, hatch="////" if kd == "none" else None,
                 hatchcolor=HATCH_INK, label=STYLE[kd][1]) for kd in ("center", "plane", "interior", "none")]
fig.legend(handles=handles, loc="lower center", ncol=2, frameon=False, fontsize=13)
fig.subplots_adjust(left=0.01, right=0.99, top=0.84, bottom=0.17, wspace=0.08)
save(fig, "fig-cores.png")

# --- 2. k-inf lines ----------------------------------------------------------------------------------------
E = np.linspace(0, 50, 501)
fig, ax = plt.subplots(figsize=(11, 5.6))
for typ, col in zip(m.types, (BLUE, ORANGE)):
    i = m.types.index(typ)
    k = toybwr.kinf_two_mode(E, m.tp["k0"][i], m.tp["E_bo"][i], m.tp["k_peak"][i], m.tp["b"][i])
    ax.plot(E, k, color=col, lw=3, label=f"type {typ}: " + m.data["fuel_types"][typ]["label"])
ref = m.reference_pattern
for bt, lab in (("once", "once-burned\nat BOC"), ("twice", "twice-burned\nat BOC")):
    e = m.cand_E0[ref][m.cand_batch[ref] == bt]
    lo, hi = float(e.min()), float(e.max())
    num("fig-kinf", f"{bt}-burned BOC exposure band (GWd/t, shaded, not printed)", (round(lo, 2), round(hi, 2)))
    ax.axvspan(lo, hi, color=GRAY, alpha=0.45, lw=0)
    ax.text((lo + hi) / 2, 0.86, lab, ha="center", va="bottom", fontsize=13, color=INK2)
ax.axhline(1.0, color=INK2, lw=1, ls="--")
ax.set_xlabel("assembly exposure (GWd/t)"); ax.set_ylabel("hot k-inf (about 45% void, rods out)")
ax.set_xlim(0, 50); ax.set_ylim(0.85, 1.25)
ax.legend(frameon=False, loc="upper right", fontsize=13)
fig.tight_layout()
save(fig, "fig-kinf.png")

# --- 3. reference loading pattern ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.2, 7.2))
style = {"fresh": ("#257de0", "white"), "once": ("#cfe0f7", INK), "twice": ("#9e9e9e", "white")}
for k, (i, j) in enumerate(m.nodes):
    c = ref[k]
    bt = m.cand_batch[c]
    fc, tc = style[bt]
    lab = m.types[m.cand_type[c]] if bt == "fresh" else ("1" if bt == "once" else "2")
    ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="white", lw=2))
    ax.text(j + 0.5, i + 0.42, lab, ha="center", va="center", fontsize=15, color=tc, fontweight="bold")
    ax.text(j + 0.5, i + 0.78, f"{m.cand_E0[c]:.0f}", ha="center", va="center", fontsize=9, color=tc)
grid_axes(ax, 9)
fig.tight_layout()
save(fig, "fig-loading.png")
for bt in ("fresh", "once", "twice"):
    num("fig-loading", f"quarter-core {bt} assemblies (counted from the map)", int(sum(m.cand_batch[ref] == bt)))

# --- 4. BOC power: all rods out against critical rodded -----------------------------------------------------
norm = Normalize(0.3, 2.3)
fig, axs = plt.subplots(1, 2, figsize=(13, 6.6))
draw_map(axs[0], m, tr["aro"][0], norm, title=f"all rods out (k-eff {tr['keff'][0]:.3f}), peak {tr['aro'][0].max():.2f}", fs=10)
draw_map(axs[1], m, tr["rpf"][0], norm, rods=tr["f"][0], title=f"critical rods (x = {tr['x'][0]:.2f}), peak {tr['rpf'][0].max():.2f}", fs=10)
num("fig-power-boc", "BOC all-rods-out hot k-eff", round(tr["keff"][0], 3))
num("fig-power-boc", "BOC all-rods-out peak relative power", round(tr["aro"][0].max(), 2))
num("fig-power-boc", "BOC rod position x", round(tr["x"][0], 2))
num("fig-power-boc", "BOC rodded peak relative power", round(tr["rpf"][0].max(), 2))
sm = plt.cm.ScalarMappable(norm=norm, cmap=CMAP)
cb = fig.colorbar(sm, ax=axs, shrink=0.75, pad=0.02); cb.set_label("relative assembly power")
save(fig, "fig-power-boc.png")

# --- 5. rods over the cycle ------------------------------------------------------------------------------------
states = (0, 3, 6)
xmax = 1.0 + m.ctl["ceiling_width"]
fig = plt.figure(figsize=(15, 5.4))
gs = fig.add_gridspec(1, 4, width_ratios=[1, 1, 1, 1.25], wspace=0.08)
for c, s in enumerate(states):
    ax = fig.add_subplot(gs[0, c])
    draw_map(ax, m, tr["rpf"][s], norm, rods=tr["f"][s], text=False,
             title=f"{Ex[s]:.1f} GWd/t\nx = {tr['x'][s]:.2f}")
    num("fig-rods-cycle", f"state {s}: core-average exposure (GWd/t)", round(Ex[s], 1))
    num("fig-rods-cycle", f"state {s}: rod position x", round(tr["x"][s], 2))
ax = fig.add_subplot(gs[0, 3])
ax.plot(Ex, tr["x"], color="#1f3b73", lw=3, marker="o", ms=7)
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel(f"rod position x (0 to {xmax:.1f})")
ax.set_ylim(0, max(0.8, tr["x"].max() * 1.25)); ax.yaxis.set_label_position("right"); ax.yaxis.tick_right()
ax.spines["right"].set_visible(True); ax.spines["left"].set_visible(False)
ax.set_title("rod position x over the cycle")
for s in range(len(Ex)):
    num("fig-rods-cycle", f"line: rod position x at state {s} (plotted, not printed)", round(tr["x"][s], 4))
save(fig, "fig-rods-cycle.png")

# --- 6. burnup: exposure at BOC and EOC, and the gain ------------------------------------------------------------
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
num("fig-burnup", "last state's core-average exposure (GWd/t)", round(Ex[s_end], 1))
for bt in ("fresh", "once", "twice"):
    g = gain[m.cand_batch[ref] == bt]
    num("fig-burnup", f"exposure gained by {bt} assemblies, min-max (GWd/t; node values printed rounded)",
        (round(float(g.min()), 1), round(float(g.max()), 1)))
num("fig-burnup", "exposure gained, min / max / mean (GWd/t; node values printed rounded)",
    (round(float(gain.min()), 1), round(float(gain.max()), 1), round(float(gain.mean()), 2)))

# --- 7. k-eff and cycle length -----------------------------------------------------------------------------------
L = float(res["L_efpd"][0])
LE = L / m.efpd_per_gwdt
target_efpd = m.target_E * m.efpd_per_gwdt
fig, ax = plt.subplots(figsize=(11, 5.6))
ax.axhline(m.k_target, color=INK2, lw=1.2)
ax.plot(Ex, tr["keff"], color=BLUE, lw=3, marker="o", ms=7, label="hot all-rods-out k-eff")
ax.plot([Ex[-1], LE], [tr["keff"][-1], m.k_target], color=BLUE, lw=2, ls="--")
ax.axvline(LE, color=ORANGE, lw=2, ls="--")
ax.axvline(m.target_E, color=GREEN, lw=2, ls=":")
ytop = 1.077
ax.text(LE + 0.2, ytop, f"end of cycle\n{LE:.1f} GWd/t\n= {L:.0f} EFPD", color=ORANGE, fontsize=14, va="top")
ax.text(m.target_E - 0.2, ytop, f"target\n{m.target_E:.2f} GWd/t\n= {target_efpd:.0f} EFPD", color=GREEN,
        fontsize=14, va="top", ha="right")
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel("k-eff")
sec = ax.secondary_xaxis("top", functions=(lambda e: e * m.efpd_per_gwdt, lambda d: d / m.efpd_per_gwdt))
sec.set_xlabel("EFPD")
ax.set_xlim(0, 20); ax.set_ylim(0.985, 1.08)
ax.legend(frameon=False, loc="lower left")
fig.tight_layout()
save(fig, "fig-keff.png")
num("fig-keff", "end of cycle (GWd/t)", round(LE, 1))
num("fig-keff", "cycle length (EFPD)", round(L))
num("fig-keff", "target (GWd/t)", round(m.target_E, 2))
num("fig-keff", "target (EFPD)", round(target_efpd))
for s in range(len(Ex)):
    num("fig-keff", f"line: all-rods-out k-eff at state {s} (plotted, not printed)", round(tr["keff"][s], 6))

# --- 8. bundle power over the cycle (PBPR) ------------------------------------------------------------------------
lim = m.lim["bundle_power_limit_MWt"]
pb_s = tr["rpf"].max(axis=1) * m.p_assy / lim
fig, ax = plt.subplots(figsize=(11, 5.4))
ax.axhline(1.0, color=ORANGE, lw=2, ls="--")
ax.text(0.2, 1.01, f"limit: {lim:.1f} MWt per assembly (PBPR = 1)", color=ORANGE, fontsize=13, va="bottom")
ax.plot(Ex[:counted], pb_s[:counted], color=BLUE, lw=3, marker="o", ms=7,
        label="peak bundle power / limit (rodded power)")
if counted < len(Ex):
    ax.plot(Ex[counted - 1:], pb_s[counted - 1:], color=BLUE, lw=1.5, ls=":", marker="o", ms=5, mfc="white",
            label="states past the target, not counted")
ib = int(np.argmax(pb_s[:counted]))
ax.annotate(f"PBPR {pb_s[:counted].max():.2f}", (Ex[ib], pb_s[ib]), xytext=(-12, 10), textcoords="offset points",
            ha="right", color=BLUE, fontsize=14)
ax.set_xlabel("core-average exposure (GWd/t)"); ax.set_ylabel("peak bundle power / limit")
ax.set_xlim(0, 18); ax.set_ylim(0.6, 1.45)
ax.legend(frameon=False, loc="lower right", fontsize=13)
fig.tight_layout()
save(fig, "fig-pbpr.png")
num("fig-pbpr", "bundle power limit (MWt)", lim)
num("fig-pbpr", "PBPR (maximum over the counted states)", round(pb_s[:counted].max(), 2))
num("fig-pbpr", "state of the maximum", ib)
num("fig-pbpr", "counted states", counted)
for s in range(len(Ex)):
    num("fig-pbpr", f"line: peak bundle power / limit at state {s} (plotted, not printed)", round(pb_s[s], 4))
assert abs(pb_s[:counted].max() - res["pbpr"][0]) < 1e-12

# --- 9. BOC rodded power of the reference pattern in the three cores ---------------------------------------------
fig, axs = plt.subplots(1, 3, figsize=(15, 5.6), gridspec_kw=dict(width_ratios=[9, 13, 16]))
normP = Normalize(0.0, 5.0)
for ax, (n, mm) in zip(axs, cores.items()):
    t3 = trace(mm, mm.reference_pattern)
    r3 = mm.evaluate_patterns(mm.reference_pattern[None])
    assert np.allclose(t3["rpf"], r3["rpf_states"][0], atol=1e-12)
    draw_map(ax, mm, t3["rpf"][0], normP, text=False, cells=True,
             title="")
    ax.set_title(f"{n} assemblies\nBOC peak {t3['rpf'][0].max():.2f}\ncycle PBPR {r3['pbpr'][0]:.2f}", fontsize=14,
                 loc="left")
    N = 16
    ax.set_xlim(-0.3, N + 0.3); ax.set_ylim(N + 0.3, -0.3)
    num("fig-sizes", f"{n}: BOC rodded peak relative power", round(float(t3["rpf"][0].max()), 2))
    num("fig-sizes", f"{n}: (not printed) rpf_max over the counted states", round(float(r3["rpf_max"][0]), 4))
    num("fig-sizes", f"{n}: PBPR", round(float(r3["pbpr"][0]), 2))
    num("fig-sizes", f"{n}: (not printed) L_efpd / SDM", (round(float(r3["L_efpd"][0]), 2), round(float(r3["sdm"][0]), 4)))
sm = plt.cm.ScalarMappable(norm=normP, cmap=CMAP)
cb = fig.colorbar(sm, ax=axs, shrink=0.8, pad=0.02); cb.set_label("relative power (BOC, rodded)")
save(fig, "fig-sizes.png")

# --- 10. BOC all-rods-out power alone ------------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 7.0))
draw_map(ax, m, tr["aro"][0], norm, fs=11)
sm = plt.cm.ScalarMappable(norm=norm, cmap=CMAP)
cb = fig.colorbar(sm, ax=ax, shrink=0.75, pad=0.02); cb.set_label("relative assembly power")
save(fig, "fig-power-aro.png")
num("fig-power-aro", "peak relative power (node values printed)", round(tr["aro"][0].max(), 2))

print("240 reference: L_efpd %.2f, PBPR %.5f, rpf_max %.5f, SDM %.7f, R %.7f, k_stuck %.6f, cost %.2f, n_fresh %d"
      % (res["L_efpd"][0], res["pbpr"][0], res["rpf_max"][0], res["sdm"][0], res["R"][0], res["k_stuck"][0],
         res["cost"][0], res["n_fresh"][0]))
print("hot blade worth (data):", m.ctl["rod_worth_hot_dk_inf"], "; rod mode:", m.ctl["mode"], "; rank by:",
      m.ctl.get("rank_by", "haling"))
print("NUMBERS")
for fg, what, v in NUM:
    print(f"{fg}\t{what}\t{v}")
