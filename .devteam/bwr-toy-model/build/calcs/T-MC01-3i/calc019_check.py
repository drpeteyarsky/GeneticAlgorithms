"""T-MC01-3i item 3: reproduce CALC-019's rule (a) column with the built package (no patching).

Usage: python -I calc019_check.py <repository root>

For each CALC-019 case it builds ``ToyBWR(core, fresh_types=choice)`` from the repository's
``toybwr`` (commit G), so the window is the one ``__init__`` sets (11 on a choice with a library
type, 7 on the default problem). It decodes 300 key vectors (``default_rng(20261208)``, one
generator per case, as CALC-019 cell 12), evaluates them, and prints the share at the cap
(|L_efpd - (N + 2) dE EFPD/GWd/t| < 0.005 EFPD), the share extrapolated (k-eff ARO at the last
state >= k_target), and the L_efpd min / median / max and IQR, in CALC-019's rounding (cell 14).
It compares each printed figure with CALC-019's (cell 14 rows at N = 11 for a choice, N = 7 for a
default problem; build/calcs/CALC-019-depletion-window-prototype.ipynb) and exits 1 on any
difference. It also prints the time per loading (one BLAS thread, median of three runs) and the
ratio against the same loadings on the default problem of that core.
"""
import os
import sys
import time
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
sys.path.insert(0, os.path.abspath(sys.argv[1]))
import numpy as np        # noqa: E402
import toybwr             # noqa: E402

SEED, N_KEYS = 20261208, 300
# CALC-019 cell 14 output: (N, at cap, extrapolated, "min / med / max (IQR)")
EXPECTED = {
    (240, None): (7, "0.0%", "0.3%", "357 / 530 / 703 (76)"),
    (240, ("E45G4", "E46G4")): (11, "0.0%", "0.7%", "704 / 891 / 1085 (101)"),
    (240, "all"): (11, "100.0%", "100.0%", "1272 / 1272 / 1272 (0)"),
    (560, None): (7, "2.3%", "18.3%", "484 / 643 / 880 (50)"),
    (560, ("E45G4",)): (11, "0.0%", "0.0%", "559 / 751 / 910 (63)"),
    (560, "all"): (11, "100.0%", "100.0%", "1272 / 1272 / 1272 (0)"),
    (764, None): (7, "15.0%", "63.7%", "578 / 715 / 880 (129)"),
    (764, ("E45G4", "E46G4")): (11, "0.3%", "11.0%", "903 / 1027 / 1272 (48)"),
    (764, "all"): (11, "100.0%", "100.0%", "1272 / 1272 / 1272 (0)"),
}


def timed(m, pat):
    """Evaluate ``pat`` three times; return (last result, median seconds per loading)."""
    ts = []
    for _ in range(3):
        t0 = time.perf_counter()
        r = m.evaluate_patterns(pat)
        ts.append(time.perf_counter() - t0)
    return r, float(np.median(ts)) / len(pat)


print("toybwr", toybwr.MODEL_VERSION, "from", os.path.dirname(toybwr.__file__), "| numpy", np.__version__)
print("| Core | Choice | N | At cap | Extrapolated | L_efpd min / med / max (IQR) | CALC-019 | match | ms/loading | ratio to default |")
print("|" + "---|" * 10)
bad = 0
t_default = {}
for (core, choice), (n_exp, cap_exp, ex_exp, l_exp) in EXPECTED.items():
    sel = list(choice) if isinstance(choice, tuple) else choice
    m = toybwr.ToyBWR(toybwr.core_data_path(core), fresh_types=sel)
    pat = m.decode(np.random.default_rng(SEED).random((N_KEYS, m.n_cand)))
    r, t_per = timed(m, pat)
    L = r["L_efpd"]
    cap = (m.n_steps + 2) * m.dE * m.efpd_per_gwdt
    q1, q3 = np.percentile(L, [25, 75])
    got = (m.n_steps, f"{np.mean(np.abs(L - cap) < 0.005):.1%}", f"{np.mean(r['keff'][:, -1] >= m.k_target):.1%}",
           f"{L.min():.0f} / {np.median(L):.0f} / {L.max():.0f} ({q3 - q1:.0f})")
    ok = got == (n_exp, cap_exp, ex_exp, l_exp)
    bad += not ok
    if choice is None:
        t_default[core] = t_per
    lab = "default" if choice is None else choice if isinstance(choice, str) else "+".join(choice)
    print(f"| {core} | {lab} | {got[0]} | {got[1]} | {got[2]} | {got[3]} | {n_exp}, {cap_exp}, {ex_exp}, {l_exp} "
          f"| {'yes' if ok else 'NO'} | {1000 * t_per:.2f} | {t_per / t_default[core]:.2f} |")
print("RESULT:", "PASS, every figure equals CALC-019" if not bad else f"FAIL, {bad} case(s) differ")
sys.exit(1 if bad else 0)
