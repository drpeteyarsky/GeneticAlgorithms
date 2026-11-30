"""Run the unchanged benchmark scripts on the toy BWR core-loading problems.

The wrapper adds BWR-cost and BWR-margin to ssga.PROBLEMS, then calls
run_benchmark.main() or analyze.main() with the given arguments.

Usage (from the repository root):
  python benchmarks/run_bwr_benchmark.py run --seeds 20 --problems BWR-cost BWR-margin --out results/bwr-toy/raw.json.gz
  python benchmarks/run_bwr_benchmark.py analyze --raw results/bwr-toy/raw.json.gz --out results/bwr-toy
"""
import os
import sys

# one BLAS thread per worker process: the matrices are tiny and the pool already uses every core
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, HERE)
from ssga import bwr_toy  # noqa: E402

bwr_toy.register()  # at import time, so worker processes see the toy problems too


def main():
    """Dispatch to run_benchmark.main() or analyze.main()."""
    if len(sys.argv) < 2 or sys.argv[1] not in ("run", "analyze"):
        sys.exit(__doc__)
    cmd = sys.argv[1]
    sys.argv = [cmd] + sys.argv[2:]
    if cmd == "run":
        import run_benchmark
        run_benchmark.main()
    else:
        import analyze
        analyze.main()


if __name__ == "__main__":
    main()
