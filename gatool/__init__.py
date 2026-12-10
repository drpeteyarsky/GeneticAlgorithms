"""gatool: one configurable tool for the GA variants on the toy BWR model (spec docs/gatool/spec.md, rev. 2).

Python interface:
    import gatool
    cfg = gatool.config(variant="cp+ss+spe", core=560, seeds=[0], ss={"top_k_elite": 5})
    rows = gatool.run(cfg)       # validates first; returns one summary row per seed
Command line: python -m gatool {list, check, run, compare} (see gatool/cli.py).

One BLAS thread per process: importing gatool sets OMP_NUM_THREADS, OPENBLAS_NUM_THREADS and
MKL_NUM_THREADS to 1 unless they are set already, and records in ``_NUMPY_FIRST`` whether numpy was
loaded before gatool.  A script that imports numpy first and runs with more than one worker gets spawned
workers, so it must guard its run with ``if __name__ == "__main__":`` (technical spec Section 3.6).
"""
import sys

# Whether numpy was loaded before gatool (technical Section 3.6, F-0063).  It must be read before anything
# below imports numpy: if numpy came first, its BLAS has already read its thread count, so the variables set
# here do not reach it, and runner.run starts its workers with spawn (new interpreters that inherit the
# variables) instead of fork.
_NUMPY_FIRST = "numpy" in sys.modules

import os  # noqa: E402

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # one BLAS thread per process; seeds run in parallel processes

__version__ = "1.0.0"               # first release; the M4.5 runs (73bf5bc) recorded "1.0.0.dev0" (F-0252)

from .settings import ConfigError, config  # noqa: E402
from .runner import run  # noqa: E402

__all__ = ["config", "run", "ConfigError", "__version__"]
