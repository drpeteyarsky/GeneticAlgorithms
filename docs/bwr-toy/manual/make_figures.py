"""Make the extra figures for the toy BWR model manual.  Run from the repository root:
    python docs/bwr-toy/manual/make_figures.py
Writes docs/bwr-toy/manual/figures/fig-geometry.png, fig-kinf-and-power.png and fig-cycle-history.png and prints
the numbers quoted in the manual for the example pattern.

The script uses only the model package ``toybwr`` (SPEC-TECH-001 2.1, 9; F-0307 item 1): the manual
documents the model, not the optimizer code.  The model is the 240-assembly core of
``toybwr/data/bwr_toy_data.json`` (``toybwr.DATA_PATH``), so the figures show the numbers of the
running ``toybwr.MODEL_VERSION``; the identifier is printed first.

Figure 1 draws the control cells from the model's own ``m.cell`` and ``m.cell_bladed`` (the control
cells of the manual, Section 4.1), never from a copy of the rule: the outline of each cell, the center
cell, the cells on a symmetry plane and the interior cells with a blade, and the edge cells without a
blade, whose assemblies are never rodded (hatched).  Figure 3 draws the line at k-eff = ``k_target``
(1.000) dark, thicker and on top with a label, so that it is not taken for a gridline.

Parameters: none (no command-line arguments).
Returns: nothing; writes the three PNG files and prints to standard output.
Raises: whatever ``toybwr.ToyBWR`` raises for a bad data file (``toybwr.ToyBWRInputError``).
Assumes matplotlib is installed (it is not a dependency of ``toybwr``)."""
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
import toybwr as b  # noqa: E402  (the model package only; never the GA code)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GRAY, INK, INK2 = "#257de0", "#f47230", "#c8c8c8", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

m = b.ToyBWR()   # toybwr/data/bwr_toy_data.json, the canonical 240-core file (SPEC-TECH-001 9.2)
print("model:", m.version)

# --- Figure: geometry, loading order and control cells -------------------------------
fig, (ax, axr) = plt.subplots(1, 2, figsize=(7.4, 4.4))
n = m.mask.shape[0]
rank = np.empty(m.n_pos, int)
rank[m.order] = np.arange(m.n_pos)
# Control cells from the model itself (m.cell, m.cell_bladed; the manual, Section 4.1), never from a copy of the rule.
cell, bladed = np.asarray(m.cell), np.asarray(m.cell_bladed, bool)
size = np.bincount(cell, minlength=m.n_cells)          # quarter-core nodes per cell: 1, 2 or 4
kind = np.where(~bladed, "none", np.where(size == 1, "center", np.where(size == 2, "plane", "interior")))
CELL_STYLE = {"center": ("#8dbbf0", "center cell, bladed (1 node in the quarter core)"),
              "plane": ("#fbd3bd", "cell on a symmetry plane, bladed (2 nodes)"),
              "interior": ("#e8f1fc", "interior cell, bladed (4 nodes)"),
              "none": ("#d9d9d9", "edge cell without a blade: never rodded")}
node_at = {(int(i), int(j)): k for k, (i, j) in enumerate(m.nodes)}
for k, (i, j) in enumerate(m.nodes):
    kd = kind[cell[k]]
    ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=CELL_STYLE[kd][0], edgecolor="white", lw=0.6,
                               hatch="////" if kd == "none" else None, hatchcolor="#4d4d4d"))
    ax.text(j + 0.5, i + 0.5, str(rank[k] + 1), ha="center", va="center", fontsize=8,
            color=INK2 if kd == "none" else INK)
# cell outlines: a thick edge wherever two neighbouring nodes lie in different cells, or at the core edge
for k, (i, j) in enumerate(m.nodes):
    i, j = int(i), int(j)
    for (di, dj), seg in (((-1, 0), ((j, j + 1), (i, i))), ((1, 0), ((j, j + 1), (i + 1, i + 1))),
                          ((0, -1), ((j, j), (i, i + 1))), ((0, 1), ((j + 1, j + 1), (i, i + 1)))):
        nb = node_at.get((i + di, j + dj))
        if nb is None or cell[nb] != cell[k]:
            ax.plot(*seg, color=INK, lw=1.4, solid_capstyle="projecting")
from matplotlib.patches import Patch  # noqa: E402
handles = [Patch(facecolor=CELL_STYLE[kd][0], edgecolor=INK, lw=0.8, hatch="////" if kd == "none" else None, hatchcolor="#4d4d4d",
                 label=CELL_STYLE[kd][1]) for kd in ("center", "plane", "interior", "none") if (kind == kd).any()]
handles.append(plt.Line2D([], [], color=INK, lw=1.4, label="control-cell outline"))
print("figure 1: %d cells (%d bladed), %d never-rodded nodes; cell sizes %s"
      % (m.n_cells, bladed.sum(), (~bladed[cell]).sum(),
         {kd: int((kind == kd).sum()) for kd in ("center", "plane", "interior", "none")}))
ax.set_xlim(0, n); ax.set_ylim(n, 0)
ax.set_aspect("equal")
ax.set_xticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
ax.set_yticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
ax.set_xlabel("column j (column 0 lies on a symmetry plane)")
ax.set_ylabel("row i (row 0 lies on a symmetry plane)")
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
ax.tick_params(length=0)
ax.set_title("loading order and control cells", fontsize=9, color=INK)
# right: reference loading pattern
ref = m.reference_pattern
style = {"fresh": ("#257de0", "white"), "once": ("#cfe0f7", INK), "twice": ("#c8c8c8", INK)}
for k, (i, j) in enumerate(m.nodes):
    c = ref[k]
    bt = m.cand_batch[c]
    fc, tc = style[bt]
    lab = m.types[m.cand_type[c]] if bt == "fresh" else ("1" if bt == "once" else "2")
    axr.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=fc, edgecolor="white", lw=2))
    axr.text(j + 0.5, i + 0.5, lab, ha="center", va="center", fontsize=8, color=tc)
axr.set_xlim(0, n); axr.set_ylim(n, 0); axr.set_aspect("equal")
axr.set_xticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
axr.set_yticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
axr.set_xlabel("column j")
axr.spines["left"].set_visible(False); axr.spines["bottom"].set_visible(False)
axr.tick_params(length=0)
axr.set_title("reference loading pattern", fontsize=9, color=INK)
fig.legend(handles=handles, loc="lower center", ncol=3, fontsize=7, frameon=False)
fig.tight_layout(rect=(0, 0.11, 1, 1))
fig.savefig(os.path.join(OUT, "fig-geometry.png"), dpi=200)
plt.close(fig)

# --- Example pattern: the reference loading pattern of the data file -----------------------
pat = m.reference_pattern[None]
r = m.evaluate_patterns(pat)
Ex = np.arange(m.n_steps + 1) * m.dE
print("example: L_efpd %.1f shortfall %.1f cost %.2f n_fresh %d PBPR %.3f RPFmax %.3f SDM %.4f R %.4f cv %.3f"
      % (r["L_efpd"][0], r["shortfall"][0], r["cost"][0], r["n_fresh"][0], r["pbpr"][0],
         r["rpf_max"][0], r["sdm"][0], r["R"][0], r["cv"][0]))
print("keff ARO", np.round(r["keff"][0], 4))
print("keff rod", np.round(r["keff_rod"][0], 4))
print("rod x", np.round(r["rod_x"][0], 2))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
a1.axhline(m.k_target, color=INK, lw=1.4, zorder=3)
a1.text(0.2, m.k_target + 0.001, "k-eff = %.3f" % m.k_target, fontsize=7, color=INK, va="bottom")
a1.plot(Ex, r["keff"][0], color=BLUE, lw=2, marker="o", ms=4)
a1.axvline(r["L_efpd"][0] / m.efpd_per_gwdt, color=INK2, lw=1, ls="--")
a1.set_xlabel("core-average cycle exposure (GWd/t)")
a1.set_ylabel("hot all-rods-out k-eff")
a1.text(r["L_efpd"][0] / m.efpd_per_gwdt + 0.2, a1.get_ylim()[1] - 0.004, "end of cycle\n%.0f EFPD" % r["L_efpd"][0],
        va="top", fontsize=8, color=INK2)
a2.plot(Ex, r["rpf_states"][0].max(axis=1), color=ORANGE, lw=2, marker="o", ms=4, label="rodded peak relative power")
a2.axhline(r["p_haling"][0].max(), color=BLUE, lw=1.5, ls="--", label="peak of the Haling target")
a2.axhline(m.lim["bundle_power_limit_MWt"] / m.p_assy, color=INK2, lw=1, ls=":", label="bundle power limit")
a2.set_xlabel("core-average cycle exposure (GWd/t)")
a2.set_ylabel("peak relative bundle power")
a2.legend(fontsize=7, frameon=False, loc="lower right")
a2.set_ylim(bottom=0)
for a in (a1, a2):
    a.grid(axis="y", color="#ececec", lw=0.8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig-cycle-history.png"), dpi=200)
plt.close(fig)

# --- Figure: k-inf curves and the rodded BOC power of the example pattern --------------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 3.0), gridspec_kw=dict(width_ratios=[1.15, 1]))
Eg = np.linspace(0, 50, 501)
labels = {t: m.data["fuel_types"][t]["label"] for t in m.types}
for k, (t, col) in enumerate(zip(m.types, (BLUE, ORANGE))):
    a1.plot(Eg, m.kinf_hot(np.full(Eg.shape, k), Eg), color=col, lw=2, label=f"{t}: {labels[t]}")
a1.axhline(1.0, color=GRAY, lw=1)
a1.set_xlabel("exposure (GWd/t)")
a1.set_ylabel("hot k-inf (45% void, rods out)")
a1.legend(fontsize=7, frameon=False, loc="lower left")
a1.grid(axis="y", color="#ececec", lw=0.8)
P0 = np.full(m.mask.shape, np.nan)
P0[tuple(m.nodes.T)] = r["rpf_states"][0, 0]
im = a2.imshow(P0, cmap="Blues", vmin=0, vmax=np.nanmax(P0))
for (i, j), v in np.ndenumerate(P0):
    if np.isfinite(v):
        a2.text(j, i, f"{v:.2f}", ha="center", va="center", fontsize=6,
                color="white" if v > 0.6 * np.nanmax(P0) else INK)
a2.set_xticks(range(P0.shape[1])); a2.set_yticks(range(P0.shape[0]))
a2.tick_params(length=0)
for sp in a2.spines.values():
    sp.set_visible(False)
a2.set_title("rodded BOC relative power, reference pattern", fontsize=8, color=INK)
fig.colorbar(im, ax=a2, fraction=0.046, pad=0.04)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig-kinf-and-power.png"), dpi=200)
plt.close(fig)
