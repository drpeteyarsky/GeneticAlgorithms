"""Independent rerun of the D-0051 guard and the CALC-021 (c) ranking cells (TEST-PLAN-MC02, MC2-G1, MC2-G2).

Usage:
    python -I guard.py <tree> <baseline_2.2.0.npz>

For each core (240, 560, 764) and set (default problem; ``["E45G4", "E46G4"]``; ``["A", "B"]``):
- loadings: default problem = the regression loadings stored in the baseline
  (``inputs/c<n>_patterns``: the reference loading and the seeded random ones) plus 300 random
  key vectors from ``np.random.default_rng(3240)``, ``(3560)``, ``(3764)`` (EXTRAP 8 (b));
  each choice = 300 random key vectors from ``np.random.default_rng(<seed> + 1000 * j)``, j = 1, 2
  (the build's exact key vectors for the choices are not in my inputs, so the choice cells are
  my own sample);
- R4 = ``L_efpd`` of the build; R0 = the 2.1.0 line (EXTRAP 3.2, the two 2.1.0 lines) recomputed
  from the build's ``keff``, which proof 2 shows equals the 2.1.0 value bit for bit;
- resolved = ``L_efpd`` with the window forced to 25 steps (``m.n_steps = 25`` after
  construction, EXTRAP 2 "resolved length");
- Spearman (scipy.stats.spearmanr) over the rows flagged ``L_extrapolated``, for R4 and R0.

Guard (EXTRAP v1.1 3.4): stop if (a) the default problem on 560 or 764 gives R4 Spearman < 0.90,
or (b) any core and set with >= 10 extrapolated rows has R4 more than 0.02 below R0.
Also prints the error of R4 against resolved by band of distance (steps past the last state).

Prints one line per cell and ``GUARD PASS`` or ``GUARD STOP``; exit 0 or 1.
"""
import sys
import time

import numpy as np
from scipy.stats import spearmanr

tree, base = sys.argv[1], sys.argv[2]
sys.path.insert(0, tree)
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from toybwr import ToyBWR, core_data_path  # noqa: E402
from extrap_rule import old_L_end  # noqa: E402

B = np.load(base)
SEED = {240: 3240, 560: 3560, 764: 3764}
SETS = [("default problem", None), ('["E45G4", "E46G4"]', ["E45G4", "E46G4"]), ('["A", "B"]', ["A", "B"])]
stop = False
bands = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 6), (6, np.inf)]
pooled_default = []
print("| core | set | rows | extrapolated | capped | unresolved at 25 | Spearman R4 | Spearman R0 | R4 - R0 |")
print("|---|---|---|---|---|---|---|---|---|")
for n in (240, 560, 764):
    for j, (label, ft) in enumerate(SETS):
        t0 = time.time()
        m = ToyBWR(core_data_path(n)) if ft is None else ToyBWR(core_data_path(n), fresh_types=ft)
        keys = np.random.default_rng(SEED[n] + 1000 * j).random((300, m.n_cand))
        pat = m.decode(keys)
        if ft is None:
            pat = np.vstack([B[f"inputs/c{n}_patterns"], pat])
        r = m.evaluate_patterns(pat)
        S = m.n_steps
        m.n_steps = 25
        rr = m.evaluate_patterns(pat)
        ext = r["L_extrapolated"]
        R4, res = r["L_efpd"], rr["L_efpd"]
        R0 = np.where(ext, old_L_end(r["keff"], m.dE, m.k_target) * m.efpd_per_gwdt, R4)
        capped = ext & (R0 == (S + 2) * m.dE * m.efpd_per_gwdt)
        unres = int(rr["L_extrapolated"][ext].sum())
        k = int(ext.sum())
        s4 = spearmanr(R4[ext], res[ext]).statistic if k > 1 else float("nan")
        s0 = spearmanr(R0[ext], res[ext]).statistic if k > 1 else float("nan")
        print(f"| {n} | {label} | {len(R4)} | {k} | {int(capped.sum())} | {unres} | {s4:.3f} | {s0:.3f} | {s4 - s0:+.3f} |  ({time.time() - t0:.0f} s)")
        if ft is None and n in (560, 764) and not s4 >= 0.90:
            stop = True; print(f"   STOP (a): {n} default problem {s4:.3f} < 0.90")
        if k >= 10 and s4 < s0 - 0.02:
            stop = True; print(f"   STOP (b): {n} {label} R4 {s4:.3f} more than 0.02 below R0 {s0:.3f}")
        if ft is None:
            steps = r["L_extrap_efpd"][ext] / (m.dE * m.efpd_per_gwdt)
            pooled_default.append((steps, (R4 - res)[ext]))
steps = np.concatenate([p[0] for p in pooled_default]); err = np.concatenate([p[1] for p in pooled_default])
print("\nError R4 - resolved (EFPD), default problem, all three cores, by distance past the last state (steps)")
print("| band | rows | median error | median abs | 95th pct abs | largest abs |")
print("|---|---|---|---|---|---|")
for lo, hi in bands:
    s = (steps >= lo) & (steps < hi)
    if s.any():
        e = err[s]
        print(f"| {lo} to {hi} | {int(s.sum())} | {np.median(e):+.0f} | {np.median(abs(e)):.0f} | {np.percentile(abs(e), 95):.0f} | {np.max(abs(e)):.0f} |")
print("GUARD", "STOP" if stop else "PASS")
sys.exit(1 if stop else 0)
