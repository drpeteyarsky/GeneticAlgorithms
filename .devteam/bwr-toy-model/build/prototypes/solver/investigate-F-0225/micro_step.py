"""F-0225: per-step cost of v0 power_iteration vs _solvers.chebyshev (batch-wide and rowstop) on the same solve.
Usage: python3 -B micro_step.py EXPORT_WITH__solvers"""
import os, sys, time, numpy as np
sys.path.insert(0, os.path.abspath(sys.argv[1]))
from ssga import bwr_toy as bt, _solvers as S
m = bt.ToyBWR(os.path.join(sys.argv[1], "ssga", "data", "bwr_toy_data.json"))
rng = np.random.default_rng(1)
n = m.n_pos
for P in (1, 75):
    kin = 1.0 + 0.3 * rng.random((P, n))
    def best(f, reps=30):
        ts = []
        for _ in range(reps):
            t0 = time.perf_counter(); f(); ts.append(time.perf_counter() - t0)
        return min(ts)
    _, _, inf = S.chebyshev(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot)
    it = int(inf["iterations"].max())
    a = best(lambda: bt.power_iteration(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot))
    b = best(lambda: S.chebyshev(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot))
    c = best(lambda: S.chebyshev(m.Ainv_hot, kin, tol=1e-6, beta=m.beta_hot, rowstop=True))
    print(f"P={P:3d} n={n} iterations={it}: power_iteration {a*1e6/it:6.1f} us/step, chebyshev batch {b*1e6/it:6.1f} us/step, "
          f"chebyshev rowstop {c*1e6/it:6.1f} us/step; ratio power/cheb {a/b:.2f}, power/rowstop {a/c:.2f}")
