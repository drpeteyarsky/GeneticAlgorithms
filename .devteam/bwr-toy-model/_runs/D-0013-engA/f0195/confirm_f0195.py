#!/usr/bin/env python3
"""Finder's confirmation of F-0195 against ``class_check.py`` v3 (D-0013). Untimed; reads only.

What it does
    Checks the four parts of the F-0195 fix in ``class_check.py`` v3, independently of the Test
    Engineer's tests:
      1. ``Tracer._solve_wrap`` reads the seam's per-row ``capped`` and ``iterations`` from
         ``_last_solve_info`` and charges a full-batch solve to every row;
      2. a solve made from a function named ``critical_search`` is charged to that frame's ``rows``;
      3. the flag is cleared before each solve, so a method that sets none is "not observable" and a
         stale flag from an earlier solve is never read;
      4. ``default_ga_solve`` (V-13) returns the seam flag, or None when the method sets none.
    Parts 1, 3 and 4 also run on the real lean export ``Lv`` (240 core): once as shipped (no cap
    hit), and once with the export's ``_solvers.chebyshev`` cap lowered to 9 in this process only,
    so the real engine raises real cap flags.

Args (command line)
    CLASS_CHECK: path to class_check.py; EXPORT: path to a seam export (``Lv``).

Assumptions
    Run with ``python3 -B`` and PYTHONDONTWRITEBYTECODE=1 so nothing is written into the export.
    Exits 1 if any check fails.
"""
import functools
import importlib.util
import os
import sys

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
sys.dont_write_bytecode = True
import numpy as np  # noqa: E402

CC_PATH, EXPORT = sys.argv[1], os.path.abspath(sys.argv[2])
spec = importlib.util.spec_from_file_location("class_check", CC_PATH)
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
FAILS = []


def check(name, cond):
    """Print one check line and remember a failure."""
    print(f"  {'ok  ' if cond else 'FAIL'}  {name}")
    if not cond:
        FAILS.append(name)


class FakeSeam:
    """A model with a seam ``_solve`` whose flags are set from ``plan`` (None: sets no flags)."""
    plan = None

    def __init__(self):
        """No model; only what the Tracer touches."""
        self.critical_search = lambda *a, **k: None

    def _solve(self, which, kin, phi0=None, tol=1e-6):
        """Return dummy results and set ``_last_solve_info`` from ``plan``, unless it is None."""
        n = np.atleast_2d(kin).shape[0]
        if self.plan is not None:
            capped, its = self.plan
            self._last_solve_info = dict(capped=np.array(capped, bool), iterations=np.array(its, np.int64))
        return np.ones(n), np.ones((n, 4))


def critical_search(m, rows):
    """Call the seam from a frame named ``critical_search`` with a local ``rows``, as the model does."""
    return m._solve("hot", np.ones((len(rows), 4)))


print("Part A: fake seam model")
m = FakeSeam()
tr = cc.Tracer(np, m, 5)
tr._steps = np.zeros(5, int)
with tr:
    FakeSeam.plan = ([0, 1, 0, 0, 1], [10, 5000, 7, 8, 5000])
    m._solve("hot", np.ones((5, 4)))                      # full batch: charged to rows 0..4
    FakeSeam.plan = ([1, 0], [5000, 3])
    critical_search(m, np.array([3, 0]))                  # search rows 3 and 0
check("1. full-batch flags charged to every row; 2. search flags charged to the frame's rows",
      tr.cap_hits.tolist() == [0, 1, 0, 1, 1] and tr.row_iterations.tolist() == [13, 5000, 7, 5008, 5000])
check("1. seam_solves 2, seam_row_solves 7, none unobserved, max iterations 5000",
      (tr.seam_solves, tr.seam_row_solves, tr.seam_unobserved, tr.max_iterations) == (2, 7, 0, 5000))
m2 = FakeSeam()
tr2 = cc.Tracer(np, m2, 3)
with tr2:
    FakeSeam.plan = ([1, 1, 1], [5000] * 3)
    m2._solve("hot", np.ones((3, 4)))
    FakeSeam.plan = None                                  # this solve sets no flags; the old dict stays
    m2._solve("hot", np.ones((3, 4)))
check("3. a solve that sets no flags is unobserved (stale flag not read); cap hits None",
      tr2.seam_unobserved == 1 and tr2.cap_hits is None and tr2.observable is False)
m3 = FakeSeam()
ga = cc.default_ga_solve(np, m3)
FakeSeam.plan = ([1], [5000])
c1 = ga("hot", np.ones((1, 4)))[2]
FakeSeam.plan = None
c2 = ga("hot", np.ones((1, 4)))[2]
FakeSeam.plan = ([0], [12])
c3 = ga("hot", np.ones((1, 4)))[2]
check("4. default_ga_solve: True / None (no flags, stale one cleared) / False", (c1, c2, c3) == (True, None, False))

print(f"Part B: real export {os.path.basename(EXPORT)}")
sys.path.insert(0, EXPORT)
from ssga import bwr_toy as bt, _solvers  # noqa: E402
assert os.path.dirname(bt.__file__).startswith(EXPORT)
model = bt.ToyBWR()
rng = np.random.default_rng(7)
kin = 1.05 + 0.1 * rng.random((6, model.n_pos))
direct_k, _ = model._solve("hot", kin)
direct = {k: np.array(v) for k, v in model._last_solve_info.items()}
trR = cc.Tracer(bt, model, 6)
with trR:
    k_tr, _ = model._solve("hot", kin)
check(f"1. real seam ({model._solver}): Tracer reads 6 rows' flags, no cap, iterations = the method's own",
      trR.cap_hits.tolist() == [0] * 6 and np.array_equal(trR.row_iterations, direct["iterations"])
      and trR.seam_unobserved == 0 and np.array_equal(k_tr, direct_k) and not direct["capped"].any())
orig = _solvers.chebyshev
_solvers.chebyshev = functools.partial(orig, max_iter=9)   # this process only: a cap the real engine can hit
try:
    trC = cc.Tracer(bt, model, 6)
    with trC:
        model._solve("hot", kin)
    capped_direct = np.array(model._last_solve_info["capped"])
    check("1. real seam, cap lowered to 9: every row capped, Tracer counts one cap hit per row",
          capped_direct.all() and trC.cap_hits.tolist() == [1] * 6)
    gas = cc.default_ga_solve(bt, model)
    check("4. default_ga_solve on the real seam with cap 9: True", gas("hot", kin[:1])[2] is True)
finally:
    _solvers.chebyshev = orig
gas = cc.default_ga_solve(bt, model)
check("4. default_ga_solve on the real seam as shipped: False", gas("hot", kin[:1])[2] is False)
model._solver = "cheb-v0"                                  # the method that sets no flags
trU = cc.Tracer(bt, model, 6)
with trU:
    model._solve("hot", kin)
check("3. real seam with method cheb-v0 (no flags): unobserved, cap hits None",
      trU.seam_unobserved == 1 and trU.cap_hits is None and gas("hot", kin[:1])[2] is None)
print("FAILED: " + "; ".join(FAILS) if FAILS else "all checks passed")
sys.exit(1 if FAILS else 0)
