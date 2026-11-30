"""Make the extra figures for the toy BWR model manual.  Run from the repository root:
    python docs/bwr-toy/manual/make_figures.py
Writes docs/bwr-toy/manual/figures/fig-geometry.png and fig-cycle-history.png and prints
the numbers quoted in the manual for the example pattern."""
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
from ssga import bwr_toy as b  # noqa: E402
from ssga.algorithms import run  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")
os.makedirs(OUT, exist_ok=True)
BLUE, ORANGE, GRAY, INK, INK2 = "#257de0", "#f47230", "#c8c8c8", "#191919", "#666666"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": INK2, "axes.labelcolor": INK, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

m = b.model()

# --- Figure: geometry, loading order and control cells -------------------------------
fig, ax = plt.subplots(figsize=(4.6, 4.6))
n = m.mask.shape[0]
rank = np.empty(m.n_pos, int)
rank[m.order] = np.arange(m.n_pos)
cell_colors = ["#e8f1fc", "#fde9de"]
for k, (i, j) in enumerate(m.nodes):
    cc = m.cell[k]
    ci, cj = i // 2, j // 2
    ax.add_patch(plt.Rectangle((j, i), 1, 1, facecolor=cell_colors[(ci + cj) % 2], edgecolor="white", lw=2))
    ax.text(j + 0.5, i + 0.5, str(rank[k] + 1), ha="center", va="center", fontsize=8, color=INK)
ax.set_xlim(0, n); ax.set_ylim(n, 0)
ax.set_aspect("equal")
ax.set_xticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
ax.set_yticks(np.arange(n) + 0.5, [str(x) for x in range(n)])
ax.set_xlabel("column j (column 0 lies on a symmetry plane)")
ax.set_ylabel("row i (row 0 lies on a symmetry plane)")
ax.spines["left"].set_visible(False); ax.spines["bottom"].set_visible(False)
ax.tick_params(length=0)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig-geometry.png"), dpi=200)
plt.close(fig)

# --- Example pattern: best acceptable pattern of one GA run on BWR-cost ---------------
prob = b.BWR_PROBLEMS["BWR-cost"]
summ, trace, (X, c, s, cv) = run(prob, "GA", seed=0)
ok = (cv <= 0) & (c <= prob.tol)
i = np.flatnonzero(ok)[np.argmin(s[ok])] if ok.any() else int(np.argmin(c + 1e3 * cv))
pat = m.decode(X[i:i + 1])
r = m.evaluate_patterns(pat)
Ex = np.arange(m.n_steps + 1) * m.dE
print("example: L_efpd %.1f shortfall %.1f cost %.2f n_fresh %d MFLCPR %.3f MAPRAT %.3f RPFmax %.3f SDM %.4f R %.4f cv %.3f"
      % (r["L_efpd"][0], r["shortfall"][0], r["cost"][0], r["n_fresh"][0], r["mflcpr"][0], r["maprat"][0],
         r["rpf_max"][0], r["sdm"][0], r["R"][0], r["cv"][0]))
print("keff ARO", np.round(r["keff"][0], 4))
print("keff rod", np.round(r["keff_rod"][0], 4))
print("rod x", np.round(r["rod_x"][0], 2))

fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.2, 2.9))
a1.axhline(m.k_target, color=GRAY, lw=1)
a1.plot(Ex, r["keff"][0], color=BLUE, lw=2, marker="o", ms=4)
a1.axvline(r["L_efpd"][0] / m.efpd_per_gwdt, color=INK2, lw=1, ls="--")
a1.set_xlabel("core-average cycle exposure (GWd/t)")
a1.set_ylabel("hot all-rods-out k-eff")
a1.text(r["L_efpd"][0] / m.efpd_per_gwdt + 0.2, a1.get_ylim()[1] - 0.004, "end of cycle\n%.0f EFPD" % r["L_efpd"][0],
        va="top", fontsize=8, color=INK2)
a2.plot(Ex, r["rod_x"][0], color=ORANGE, lw=2, marker="o", ms=4)
a2.set_xlabel("core-average cycle exposure (GWd/t)")
a2.set_ylabel("rod-sequence position x (rodded cells)")
a2.set_ylim(bottom=0)
for a in (a1, a2):
    a.grid(axis="y", color="#ececec", lw=0.8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig-cycle-history.png"), dpi=200)
plt.close(fig)
