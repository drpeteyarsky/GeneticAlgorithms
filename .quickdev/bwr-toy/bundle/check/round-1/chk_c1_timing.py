"""Checker probe C1: time SSGA on BWR-cost at harness defaults, one thread; count evaluations.
Run from the copy root, pinned to one core:  taskset -c 0 python3 check/round-1/chk_c1_timing.py"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import sys, time, dataclasses
sys.path.insert(0, "src")
import bwr_toy as b
from ssga import run
P0 = b.BWR_PROBLEMS["BWR-cost"]
count = [0]
def f(X):
    count[0] += len(X)
    return P0.func(X)
P = dataclasses.replace(P0, func=f)
print("affinity:", sorted(os.sched_getaffinity(0)))
for seed in (5, 6, 7):
    count[0] = 0
    t = time.perf_counter()
    summ, _, _ = run(P, "SSGA", seed=seed, pop=100, gens=200)
    dt = time.perf_counter() - t
    print(f"seed {seed}: {dt:.2f} s, evaluations {count[0]}, best_c {summ['best_c']:.2f}, pass {dt <= 60 and 20000 <= count[0] <= 20100}")
