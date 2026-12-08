#!/usr/bin/env python3
"""Micro-step table of D-0012: per-step cost of each solve path, D-0009 against lean (F-0225). Not a judged timing.

What it does
    Repeats the F-0225 micro-step measurement (``../investigate-F-0225/micro_step.py``) for every
    path a lean export changes. On the 240 core's hot operator, with the same loadings as F-0225
    (``default_rng(1)``, k-inf = 1 + 0.3 U(0, 1), P = 1 then P = 75, flat start, tol 1e-6), it times
    one solve of each path, takes the minimum of ``--reps`` calls, and divides by that solve's
    largest per-row iteration count (operator applications; for C4, Lanczos products):

    * v0 ``power_iteration`` (from the ``v0`` export) - the reference;
    * ``chebyshev`` batch-wide float64 (C1's path), D-0009 and lean;
    * ``chebyshev`` per-row stopping (PL on v0's method and on C1), D-0009 and lean;
    * ``chebyshev`` with the float32 copy (C1b's path), D-0009 and lean;
    * ``lanczos`` (C4), D-0009 and lean.

    It also checks that D-0009 and lean return bit-identical results for each Chebyshev path and
    the same iteration counts for C4, and prints the 1-minute load average before and after.

Usage
    OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B micro_step_lean.py [--reps 30] [--json OUT]

Assumptions
    The exports ``v0``, ``c1`` (D-0009 ``_solvers``) and ``L1`` (lean ``_solvers``) sit next to this
    folder; one BLAS thread is set by the caller. Wall times are machine-specific and are reported
    for the micro-step table only (SPEC-TECH-001 11.1 rule 7).
"""
import argparse
import importlib.util
import json
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SOLVER_DIR = os.path.dirname(HERE)


def _load(name, path):
    """Import the module file ``path`` under the name ``name`` and return it."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def best(f, reps):
    """Return the minimum wall time (s) of ``reps`` calls of ``f``."""
    ts = []
    for _ in range(reps):
        t0 = time.perf_counter()
        f()
        ts.append(time.perf_counter() - t0)
    return min(ts)


def main(argv=None):
    """Measure and print the micro-step table (see module docstring)."""
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--reps", type=int, default=30)
    ap.add_argument("--json")
    a = ap.parse_args(argv)
    sys.path.insert(0, os.path.join(SOLVER_DIR, "v0"))
    import numpy as np
    from ssga import bwr_toy as bt                       # v0: power_iteration and the model
    old = _load("solvers_d0009", os.path.join(SOLVER_DIR, "c1", "ssga", "_solvers.py"))
    new = _load("solvers_lean", os.path.join(SOLVER_DIR, "L1", "ssga", "_solvers.py"))
    m = bt.ToyBWR(os.path.join(SOLVER_DIR, "v0", "ssga", "data", "bwr_toy_data.json"))
    A, beta, n = m.Ainv_hot, m.beta_hot, m.n_pos
    A32 = A.astype(np.float32)
    rng = np.random.default_rng(1)
    load0 = os.getloadavg()[0]
    rows = []
    for P in (1, 75):
        kin = 1.0 + 0.3 * rng.random((P, n))
        paths = {
            "batch": dict(),
            "rowstop": dict(rowstop=True),
            "float32": dict(Ainv32=A32),
        }
        rec = dict(P=P)
        t = best(lambda: bt.power_iteration(A, kin, tol=1e-6, beta=beta), a.reps)
        it = int(new.chebyshev(A, kin, tol=1e-6, beta=beta)[2]["iterations"].max())
        rec["power_iteration"] = dict(us_step=t * 1e6 / it, steps=it)
        for name, kw in paths.items():
            ro = old.chebyshev(A, kin, tol=1e-6, beta=beta, **kw)
            rn = new.chebyshev(A, kin, tol=1e-6, beta=beta, **kw)
            same = (np.array_equal(ro[0], rn[0]) and np.array_equal(ro[1], rn[1])
                    and all(np.array_equal(ro[2][k], rn[2][k]) for k in ro[2]) and ro[2].keys() == rn[2].keys())
            it = int(rn[2]["iterations"].max())
            to = best(lambda: old.chebyshev(A, kin, tol=1e-6, beta=beta, **kw), a.reps)
            tn = best(lambda: new.chebyshev(A, kin, tol=1e-6, beta=beta, **kw), a.reps)
            rec[name] = dict(steps=it, d0009_us_step=to * 1e6 / it, lean_us_step=tn * 1e6 / it, bit_identical=bool(same))
        lo, ln = old.lanczos(A, kin, tol=1e-6), new.lanczos(A, kin, tol=1e-6)
        it = int(ln[2]["iterations"].max())
        to = best(lambda: old.lanczos(A, kin, tol=1e-6), a.reps)
        tn = best(lambda: new.lanczos(A, kin, tol=1e-6), a.reps)
        rec["lanczos"] = dict(steps=it, d0009_us_step=to * 1e6 / it, lean_us_step=tn * 1e6 / it,
                              same_iterations=bool(np.array_equal(lo[2]["iterations"], ln[2]["iterations"])),
                              max_dk=float(np.abs(lo[0] - ln[0]).max()), max_dphi=float(np.abs(lo[1] - ln[1]).max()))
        rows.append(rec)
    load1 = os.getloadavg()[0]
    print(f"micro-step, 240 core hot, flat start, tol 1e-6, min of {a.reps}; numpy {np.__version__}; "
          f"1-min load average {load0:.2f} before, {load1:.2f} after")
    for r in rows:
        pi = r["power_iteration"]
        print(f"P={r['P']:3d}  power_iteration {pi['us_step']:6.1f} us/step ({pi['steps']} steps)")
        for name in ("batch", "rowstop", "float32", "lanczos"):
            x = r[name]
            extra = (f"bit-identical {x['bit_identical']}" if "bit_identical" in x else
                     f"same iterations {x['same_iterations']}, max|dk| {x['max_dk']:.1e}, max|dphi| {x['max_dphi']:.1e}")
            print(f"       {name:8s} D-0009 {x['d0009_us_step']:7.1f}  lean {x['lean_us_step']:7.1f} us/step "
                  f"({x['steps']} steps; lean/D-0009 {x['lean_us_step'] / x['d0009_us_step']:.2f}; "
                  f"power_iteration/lean {pi['us_step'] / x['lean_us_step']:.2f}); {extra}")
    if a.json:
        with open(a.json, "w") as f:
            json.dump(dict(reps=a.reps, numpy=np.__version__, load_before=load0, load_after=load1, rows=rows), f, indent=1)


if __name__ == "__main__":
    main()
