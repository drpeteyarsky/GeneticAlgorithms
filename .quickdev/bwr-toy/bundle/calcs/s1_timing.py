"""How long does one SSGA run on BWR-cost take at the harness defaults, on one CPU core?

Purpose: time one SSGA run (population 100, 200 generations; nominal 20,000 evaluations, 19,100 actual
because the harness keeps 5 elites each generation) on the main
instance, with numerical libraries limited to one thread.
Inputs: data/bwr_toy_data.json through src/bwr_toy.py; SSGA from src/ssga (vendored, unchanged).
Assumptions: wall-clock time on this machine; thread limits set before numpy is imported.
How to run (from the bundle root):  python3 calcs/s1_timing.py
Writes out/s1_timing.json.
"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(ROOT, "src"))
import bwr_toy as b  # noqa: E402
from ssga import run  # noqa: E402

os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
times = []
for seed in range(3):
    t = time.perf_counter()
    summ, _, _ = run(b.BWR_PROBLEMS["BWR-cost"], "SSGA", seed=seed, pop=100, gens=200)
    times.append(time.perf_counter() - t)
    print(f"SSGA on BWR-cost, seed {seed}: {times[-1]:.2f} s  (best c = {summ['best_c']:.1f} EFPD, "
          f"cheapest acceptable cost = {summ['s_acc']:.2f} M$)")
print(f"max {max(times):.2f} s; limit 60 s; pass: {max(times) <= 60}")
json.dump(dict(seconds=times, limit=60, passed=max(times) <= 60),
          open(os.path.join(ROOT, "out", "s1_timing.json"), "w"), indent=1)
