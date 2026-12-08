"""Plot the reference GA and proposed AFGA safety terms against PBPR and SDM (spec figure 1)."""
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

W_MINUS, W_PLUS_PBPR, W_PLUS_SDM, X_C = 160.0, 1.0, 0.2, 0.5
SDM_MIN = 0.01
BLUE, ORANGE, AQUA, INK, GRID = "#257de0", "#f47230", "#00b894", "#333333", "#e5e5e5"


def L(x):
    """Log with a linear continuation (same slope) below X_C."""
    x = np.asarray(x, float)
    return np.where(x >= X_C, np.log(np.maximum(x, X_C)), np.log(X_C) + (x - X_C) / X_C)


def afga(x, w_plus):
    l = L(x)
    return np.where(l >= 0, w_plus * l, W_MINUS * l)


p = np.linspace(0.7, 1.6, 600)
s = np.linspace(-0.005, 0.03, 600)
ref_p = -W_MINUS * np.maximum(0, p - 1)
ref_s = -W_MINUS * np.maximum(0, SDM_MIN - s) / SDM_MIN
pure_p = W_MINUS * np.log(1 / p)            # log(limit/peak), one weight on both sides
af_p = afga(2 - p, W_PLUS_PBPR)
af_s = afga(s / SDM_MIN, W_PLUS_SDM)

fig, ax = plt.subplots(2, 2, figsize=(11, 8))
for a in ax.flat:
    a.grid(color=GRID, lw=0.8)
    a.set_axisbelow(True)
    for sp in ("top", "right"):
        a.spines[sp].set_visible(False)
    a.axhline(0, color=INK, lw=0.8)
    a.tick_params(colors=INK)

def panel(a, x, ys, xl, title, vline, ylim=None):
    for y, c, ls, lab in ys:
        a.plot(x, y, color=c, lw=2, ls=ls, label=lab)
    a.axvline(vline, color=INK, lw=0.8, ls=":")
    a.set_xlabel(xl, color=INK)
    a.set_ylabel("Contribution to fitness F", color=INK)
    a.set_title(title, color=INK, loc="left", fontsize=11)
    if ylim:
        a.set_ylim(*ylim)

pb = [(ref_p, BLUE, "-", "Reference GA: -160 max(0, PBPR - 1)"),
      (pure_p, AQUA, ":", "Pure log: 160 ln(limit / peak)"),
      (af_p, ORANGE, "--", "AFGA: ln(2 - PBPR), w+ = 1, w- = 160")]
sd = [(ref_s, BLUE, "-", "Reference GA: -160 max(0, 1 - SDM / SDMmin)"),
      (af_s, ORANGE, "--", "AFGA: ln(SDM / SDMmin), w+ = 0.2, w- = 160")]
panel(ax[0, 0], p, pb, "PBPR (peak bundle power / 9.0 MWt)", "(a) PBPR, full range", 1.0, (-200, 60))
panel(ax[0, 1], s, sd, "BOC cold SDM (Δk)", "(b) SDM, full range", SDM_MIN, (-300, 20))
panel(ax[1, 0], p, pb, "PBPR", "(c) PBPR, margin side (zoomed)", 1.0, (-0.5, 0.35))
panel(ax[1, 1], s, sd, "BOC cold SDM (Δk)", "(d) SDM, margin side (zoomed)", SDM_MIN, (-0.5, 0.35))
ax[1, 0].set_xlim(0.7, 1.01)
ax[1, 1].set_xlim(0.009, 0.03)
ax[0, 0].legend(frameon=False, fontsize=8.5, loc="lower left", labelcolor=INK)
ax[0, 1].legend(frameon=False, fontsize=8.5, loc="lower right", labelcolor=INK)
fig.tight_layout()
fig.savefig(sys.argv[1] if len(sys.argv) > 1 else "fig1-safety-terms.png", dpi=150)
