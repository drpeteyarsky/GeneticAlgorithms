"""Checks of the M4.4 seam prototype (T-M4.4-3; SPEC-COMP-M4.4-STAMP 4 and 9 items 3, 4 and 10).

What it does
    Imports ``toybwr`` from the workspace export ``seam-M4.4/`` (the team branch at 7038417 plus the
    seam port) and runs three checks, printing one line per result:

    1. Seam identity (note 9.3): on each core, for the reference loading and for a random batch of
       P = 75 loadings, ``m._solve(which, kin, phi0)`` equals ``power_iteration(Ainv, kin, phi0=phi0,
       tol=1e-6, beta=beta)`` under ``np.array_equal`` for keff and phi, hot and cold, flat start
       and warm start.
    2. Cap counts on the lock's loadings (note 9.4): the reference loading and the first 75 rows of
       ``default_rng(2026).random((300, n_cand))`` decoded, on each core; every count must be 0.
    3. Cap reporting works (riskiest-assumption support): with the seam's cap lowered to 9
       iterations on one instance's module, an evaluation of 5 loadings reports, per loading, the
       number of seam solves that stopped at the cap with their own flux change not below tol; and
       a direct ``_solve`` with a batch of one converged row and one unconverged row flags only the
       unconverged one.

Usage
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B seam-M4.4-check.py

Returns exit code 0 when checks 1 and 2 pass and check 3 behaves as stated, else 1.

Assumptions
    One BLAS thread (set in the environment before numpy loads), as the lock's baseline was made.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "seam-M4.4"))

import numpy as np  # noqa: E402
import toybwr  # noqa: E402
import toybwr.model as tm  # noqa: E402

CORES = {240: "bwr_toy_data.json", 560: "bwr_toy_data_560.json", 764: "bwr_toy_data_764.json"}
ok = True


def check(label, cond):
    """Print one result line and record a failure."""
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'}  {label}")


assert os.path.dirname(toybwr.__file__).startswith(os.path.join(HERE, "seam-M4.4")), toybwr.__file__
print("toybwr from", os.path.dirname(toybwr.__file__))

for core, fname in CORES.items():
    m = toybwr.ToyBWR(os.path.join(os.path.dirname(toybwr.__file__), "data", fname))
    X = np.random.default_rng(2026).random((300, m.n_cand))
    pats = {"reference": m.reference_pattern[None, :], "P=75": m.decode(X[:75])}
    for name, pat in pats.items():
        t, E0 = m.cand_type[pat], m.cand_E0[pat]
        for which, kin, Ainv, beta in (("hot", m.kinf_hot(t, E0), m.Ainv_hot, m.beta_hot),
                                       ("cold", m.kinf_cold(t, E0) - m.lim["rod_worth_dk_inf"] * 0.5,
                                        m.Ainv_cold, m.beta_cold)):
            # warm start: the flux of a slightly different k-inf map of the same loadings
            _, warm = tm.power_iteration(Ainv, kin * 1.01, tol=1e-6, beta=beta)
            for start, phi0 in (("flat", None), ("warm", warm)):
                k1, p1 = m._solve(which, kin, phi0)
                k0, p0 = tm.power_iteration(Ainv, kin, phi0=phi0, tol=1e-6, beta=beta)
                check(f"identity {core} {name:9s} {which:4s} {start}", np.array_equal(k1, k0) and np.array_equal(p1, p0)
                      and k1.dtype == k0.dtype and p1.shape == p0.shape)
    for name, pat in pats.items():
        m.evaluate_patterns(pat)
        c = m._last_cap_count
        check(f"cap counts {core} {name}: all 0 (sum {int(c.sum())}, P {len(c)})", c.shape == (len(pat),) and not c.any())
    check(f"counter off after evaluation {core}", m._cap_count is None)

# 3. cap reporting works
m = toybwr.ToyBWR()
X = np.random.default_rng(7).random((5, m.n_cand))
old = tm._SEAM_MAX_ITER
tm._SEAM_MAX_ITER = 9
try:
    m.evaluate_patterns(m.decode(X))
    c = m._last_cap_count
    print("cap 9: per-loading counts", c.tolist())
    check("cap 9: every loading has capped solves", (c > 0).all())
    # one converged row (warm-started at its own solution) and one flat-start row in one batch
    t, E0 = m.cand_type[m.reference_pattern][None, :], m.cand_E0[m.reference_pattern][None, :]
    kin1 = m.kinf_hot(t, E0)
    _, sol = tm.power_iteration(m.Ainv_hot, kin1, tol=1e-12, max_iter=20000, beta=m.beta_hot)
    kin = np.vstack([kin1, m.kinf_hot(m.cand_type[m.decode(X[:1])], m.cand_E0[m.decode(X[:1])])])
    phi0 = np.vstack([sol, np.ones_like(sol)])
    m._cap_count = np.zeros(2, np.int64)
    m._solve("hot", kin, phi0)
    print("cap 9: two-row batch counts", m._cap_count.tolist())
    check("cap 9: converged row not counted, unconverged row counted", m._cap_count.tolist() == [0, 1])
    m._cap_count = np.zeros(4, np.int64)
    m._solve("hot", kin, phi0, rows=np.array([3, 1]))
    check("cap 9: rows maps the count to evaluation rows", m._cap_count.tolist() == [0, 1, 0, 0])
    m._cap_count = None
finally:
    tm._SEAM_MAX_ITER = old
m.evaluate_patterns(m.decode(X))
check("cap restored to 5000: counts all 0", not m._last_cap_count.any())
try:
    m._solver = "nope"
    m._solve("hot", kin)
    check("unknown solver raises ValueError", False)
except ValueError as e:
    check(f"unknown solver raises ValueError ({e})", "cheb-v0" in str(e))
print("ALL PASS" if ok else "SOME CHECKS FAILED")
sys.exit(0 if ok else 1)
