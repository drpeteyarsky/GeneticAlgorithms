"""gatool: one configurable tool for the GA variants on the toy BWR model (spec docs/gatool/spec.md, rev. 2).

Python interface:
    import gatool
    cfg = gatool.config(variant="cp+ss+spe", core=560, seeds=[0], ss={"top_k_elite": 5})
    rows = gatool.run(cfg)       # validates first; returns one summary row per seed
Command line: python -m gatool {list, check, run, compare} (see gatool/cli.py).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # one BLAS thread per process; seeds run in parallel processes

__version__ = "1.0.0.dev0"          # 1.0.0 at release (M7)

from .settings import ConfigError, config  # noqa: E402
from .runner import run  # noqa: E402

__all__ = ["config", "run", "ConfigError", "__version__"]
