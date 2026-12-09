"""Table H-1 / release-notes 'What moved' check (TEST-PLAN-MC02 MC2-D4, T-MC02-4b).

Usage: python -I moved.py <tree> <baseline_2.2.0.npz> <mc02 scripts dir>
For each core, the default-problem sample of EXTRAP 8 (b) (stored regression loadings plus 300 keys
from default_rng(3240/3560/3764)), R4 = L_efpd of the tree, R0 = the 2.1.0 line recomputed from keff
(extrap_rule.old_L_end; moved rows are those where R4 != R0). Prints rows, moved count,
min/median/max of moved R4 and the largest increase R4 - R0, plus the reference row.
"""
import sys
import numpy as np
tree, base, sd = sys.argv[1:4]
sys.path.insert(0, tree); sys.path.insert(0, sd)
from toybwr import ToyBWR, core_data_path
from extrap_rule import old_L_end
B = np.load(base)
for n, s in ((240, 3240), (560, 3560), (764, 3764)):
    m = ToyBWR(core_data_path(n))
    pat = np.vstack([B[f"inputs/c{n}_patterns"], m.decode(np.random.default_rng(s).random((300, m.n_cand)))])
    r = m.evaluate_patterns(pat)
    ext = r["L_extrapolated"]; R4 = r["L_efpd"]
    R0 = np.where(ext, old_L_end(r["keff"], m.dE, m.k_target) * m.efpd_per_gwdt, R4)
    mv = R4 != R0
    st = (f"{R4[mv].min():.1f} / {np.median(R4[mv]):.1f} / {R4[mv].max():.1f}; max increase {(R4-R0)[mv].max():.1f}") if mv.any() else "-"
    ref = m.evaluate_patterns(m.reference_pattern[None, :]) if hasattr(m, "reference_pattern") else None
    print(f"{n}: rows {len(R4)}, moved {mv.sum()}, {st}; reference L_efpd {ref['L_efpd'][0]!r}, L_extrap_efpd {ref['L_extrap_efpd'][0]!r}, flag {bool(ref['L_extrapolated'][0])}")
