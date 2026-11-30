"""Thin wrapper: run the repository's benchmark scripts (vendored unchanged in src/benchmarks/)
on the toy BWR instances.

It adds BWR-cost and BWR-margin to ssga.PROBLEMS, then calls the unchanged
run_benchmark.main() or analyze.main() with the given arguments.

Usage (from the bundle root):
  python3 src/run_bwr_benchmark.py run --seeds 10 --problems BWR-cost BWR-margin --out out/bench/raw.json.gz
  python3 src/run_bwr_benchmark.py analyze --raw out/bench/raw.json.gz --out out/bench
"""
import os
import sys

# one BLAS thread per worker process: the matrices are tiny and the pool already uses every core
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import bwr_toy  # noqa: E402

bwr_toy.register()  # at import time, so worker processes see the toy problems too


def main():
    """Dispatch to the vendored run_benchmark or analyze script; returns nothing."""
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "analyze"):
        sys.exit(__doc__)
    cmd = sys.argv[1]
    sys.argv = [f"{cmd}"] + sys.argv[2:]
    if cmd == "run":
        from benchmarks import run_benchmark
        run_benchmark.main()
    else:
        from benchmarks import analyze
        analyze.main()


if __name__ == "__main__":
    main()
