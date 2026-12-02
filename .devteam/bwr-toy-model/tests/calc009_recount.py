"""Independent recount of CALC-009's solve and iteration counts at one SPEC-TECH-001 11.2 entry point
(T-M4.5-8, dispatch D-0022 item 4; SPEC-TECH-001 7.7 item 9; SPEC-COMP-M4.5-HOTWORTH 6).

What it does
    In the export given on the command line, it evaluates ``evaluate_patterns`` on the 240 core at
    P = 75 (keys ``default_rng(2026).random((300, n_cand))[:75]``, decoded, one batch: CALC-009's
    inputs for this entry point) and counts, per call site of 8.9, the seam calls, the rows solved and
    the iterations. It also prints the reference loading's scalar results of each core.

How it differs from CALC-009's recorder (so the check is independent)
    * **Call site.** CALC-009 reads the calling frame and the predictor's source line. Here, pass-through
      wrappers on the instance's ``haling_shape``, ``state_solve`` and ``critical_search`` set a label
      while they run; ``state_solve`` calls alternate main, predictor, main, ... inside one
      ``_cycle`` (SPEC-TECH-001 8.6: a predictor follows every state but the last when ``pc`` is on).
      A seam call with no label is a cold stuck-rod solve.
    * **Iterations.** CALC-009 counts matrix products. Here, each recorded call is replayed through
      the seam's method entry ``_SOLVERS[m._solver](Ainv, kin, phi0, tol, beta, max_iter)``
      (SPEC-TECH-001 4.5) and the iteration count is the smallest ``max_iter`` that reproduces the
      call's ``(k, phi)`` bit for bit, found by bisection. Because ``cheb-v0`` iterates in blocks of
      4 after one first step (``toybwr/model.py``, ``_cheb_v0``), the iterations are that cap + 3;
      the cap must be 2 mod 4, which the script asserts.

Usage
    python -I calc009_recount.py <export root>     (prints one JSON line)

Returns
    Nothing; prints ``{"version": ..., "counts": {site: [solves, row solves, iterations,
    row iterations]}, "replay_ok": bool, "reference": {...}}``.

Raises
    AssertionError: the import came from the wrong folder, a replay did not reproduce the call at the
        seam cap, or the wrappers changed the result.

Assumptions
    One BLAS thread. The replay assumes a call that stops at iteration n returns the same bytes for
    every ``max_iter`` >= n, and different bytes for ``max_iter`` < n (checked at n - 1 for every call).
"""
import json
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
ROOT = os.path.abspath(sys.argv[1])
sys.path.insert(0, ROOT)

import numpy as np  # noqa: E402
import toybwr  # noqa: E402
from toybwr import model as tm  # noqa: E402

assert os.path.dirname(os.path.dirname(toybwr.__file__)) == ROOT, toybwr.__file__
SITES = ("haling", "aro", "search", "pred_aro", "pred_search", "cold")
SCALARS = ("L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "k_stuck", "R", "cost", "n_fresh", "cv")


def iterations(method, Ainv, kin, phi0, tol, beta, k, phi, cap):
    """Return the smallest ``max_iter`` whose replay equals ``(k, phi)`` bit for bit (bisection)."""
    def same(n):
        k2, p2, _ = method(Ainv, kin, phi0, tol, beta, n)
        return k2.tobytes() == k.tobytes() and p2.tobytes() == phi.tobytes()
    assert same(cap), "the replay at the seam cap does not reproduce the call"
    lo, hi = 0, cap                       # same(hi) is True; same(lo) is taken as False
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if same(mid):
            hi = mid
        else:
            lo = mid
    # ``cheb-v0`` takes one step, then blocks of 4 while ``it < max_iter``, and tests convergence after
    # each block, so a call that stops with ``it`` = 1 + 4b needs max_iter >= it - 3 = 4b - 2. The
    # smallest reproducing cap is therefore it - 3, and it must be 2 mod 4.
    assert hi % 4 == 2, hi
    return hi + 3


def recount(m, pat):
    """Evaluate ``pat`` with the labelling wrappers and replay every seam call; return the counts."""
    label = [None]
    n_ss = [0]
    calls = []
    real_solve = m._solve
    hs, ss, cs = type(m).haling_shape, type(m).state_solve, type(m).critical_search

    def w_hs(*a, **kw):
        prev, label[0] = label[0], "haling"
        try:
            return hs(m, *a, **kw)
        finally:
            label[0] = prev

    def w_ss(*a, **kw):
        pred = n_ss[0] % 2 == 1 and bool(m.ctl["pc"]) and bool(m.ctl["enabled"])
        n_ss[0] += 1
        prev, label[0] = label[0], ("pred_aro" if pred else "aro")
        try:
            return ss(m, *a, **kw)
        finally:
            label[0] = prev

    def w_cs(*a, **kw):
        prev = label[0]
        label[0] = "pred_search" if prev == "pred_aro" else "search"
        try:
            return cs(m, *a, **kw)
        finally:
            label[0] = prev

    def w_solve(which, kin, phi0=None, tol=1e-6, **kw):
        k, phi = real_solve(which, kin, phi0, tol, **kw)
        calls.append((label[0] or "cold", which, np.array(kin), None if phi0 is None else np.array(phi0),
                      tol, np.array(k), np.array(phi)))
        return k, phi

    m.haling_shape, m.state_solve, m.critical_search, m._solve = w_hs, w_ss, w_cs, w_solve
    try:
        r = m.evaluate_patterns(pat)
    finally:
        del m.haling_shape, m.state_solve, m.critical_search, m._solve
    plain = m.evaluate_patterns(pat)
    for key in plain:
        if key != "model_version":
            assert np.array_equal(np.asarray(plain[key]), np.asarray(r[key]), equal_nan=True), key
    method = tm._SOLVERS[m._solver]
    cap = tm._SEAM_MAX_ITER
    counts = {s: [0, 0, 0, 0] for s in SITES}
    for site, which, kin, phi0, tol, k, phi in calls:
        Ainv, beta = (m.Ainv_hot, m.beta_hot) if which == "hot" else (m.Ainv_cold, m.beta_cold)
        it = iterations(method, Ainv, kin, phi0, tol, beta, k, phi, cap)
        c = counts[site]
        c[0] += 1
        c[1] += len(kin)
        c[2] += it
        c[3] += it * len(kin)
    return counts


def main():
    """Recount the 240 / P = 75 entry point and print the reference loading of each core."""
    m = toybwr.ToyBWR(tm.core_data_path(240))
    X = np.random.default_rng(2026).random((300, m.n_cand))[:75]
    counts = recount(m, m.decode(X))
    ref = {}
    for core in (240, 560, 764):
        mc = toybwr.ToyBWR(tm.core_data_path(core))
        r = mc.evaluate_patterns(mc.reference_pattern[None])
        ref[core] = {k: np.asarray(r[k])[0].tolist() for k in SCALARS + ("keff", "rod_x")}
    print(json.dumps(dict(version=toybwr.MODEL_VERSION, counts=counts, reference=ref)))


if __name__ == "__main__":
    main()
