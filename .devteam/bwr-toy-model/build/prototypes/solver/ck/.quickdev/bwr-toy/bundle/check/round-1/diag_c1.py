"""Diagnostic (not a check): C1 evaluation count. Times SSGA on BWR-cost with gens=211 (100 + 211*95 = 20,145
actual evaluations, at least 20,000), one core, seeds 5-7. Run from the copy root:
taskset -c 0 python3 check/round-1/diag_c1.py"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import sys, time, dataclasses
sys.path.insert(0, "src")
import bwr_toy as b
from ssga import run
P0 = b.BWR_PROBLEMS["BWR-cost"]; count = [0]
def f(X):
    count[0] += len(X); return P0.func(X)
P = dataclasses.replace(P0, func=f)
for seed in (5, 6, 7):
    count[0] = 0; t = time.perf_counter(); run(P, "SSGA", seed=seed, pop=100, gens=211); dt = time.perf_counter() - t
    print(f"seed {seed}: gens 211, {dt:.2f} s, evaluations {count[0]}")
