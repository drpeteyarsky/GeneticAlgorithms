"""The GA's way in to the toy BWR model, and the GA glue (SPEC-TECH-001 9.3).

The model itself lives in the package ``toybwr``. This module re-exports the model's names as the
very objects defined there (``ssga.bwr_toy.ToyBWR is toybwr.ToyBWR``, and so on), and holds the
parts that exist only for the SSGA harness: the shared model ``model()``, the harness functions
``_f_cost`` and ``_f_margin``, the problems ``BWR_PROBLEMS`` and ``register()``. It also keeps the
command line ``python -m ssga.bwr_toy``, which runs ``toybwr.cli.main`` with this module's
``DATA_PATH`` as the default data file.

``evaluate`` of each problem returns (c, s, cv) as the harness expects: c = cycle-length shortfall
in EFPD, s = the nice-to-have (fresh-fuel cost in M$ for BWR-cost, peak bundle power ratio for
BWR-margin), cv = sum of normalized violations. Each is three result keys of one
``evaluate_patterns(decode(X))`` call.

``DATA_PATH`` keeps its value, ``ssga/data/bwr_toy_data.json``; the file there is a byte-identical
copy of ``toybwr/data/bwr_toy_data.json`` (SPEC-TECH-001 9.2). ``ToyBWR()`` with no argument loads
the ``toybwr`` copy; ``model()`` builds from this module's ``DATA_PATH``.

Rebinding a model name here (for example ``ssga.bwr_toy.power_iteration = wrapper``) changes only
later lookups through this module; the model keeps using ``toybwr.model.power_iteration``. To
change or instrument the model, patch ``toybwr.model.<name>`` or the class ``ToyBWR``
(SPEC-TECH-001 9.5).
"""
import json  # noqa: F401  (kept: every top-level name of the module before the split still exists)
import os

import numpy as np

import toybwr.cli
from toybwr.checks import ToyBWRInputError  # noqa: F401
from toybwr.version import MODEL_VERSION, RELEASED_DATA_SHA256, data_sha256  # noqa: F401
from toybwr.model import (ToyBWR, _albedo_coeff, build_operator, core_data_path,  # noqa: F401
                          dominance_estimate, kinf_two_mode, power_iteration, solve_core)

from .problems import Problem

__version__ = MODEL_VERSION

DATA_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "bwr_toy_data.json")


# ----------------------------------------------------------------------------
# Harness problems
# ----------------------------------------------------------------------------

_MODEL = None


def model():
    """Return the shared ToyBWR instance (built once per process)."""
    global _MODEL
    if _MODEL is None:
        _MODEL = ToyBWR(DATA_PATH)
    return _MODEL


def _f_cost(X):
    """Harness function for BWR-cost: c = EFPD shortfall, s = fresh-fuel cost (M$), cv."""
    m = model()
    r = m.evaluate_patterns(m.decode(X))
    return r["shortfall"], r["cost"], r["cv"]


def _f_margin(X):
    """Harness function for BWR-margin: c = EFPD shortfall, s = peak bundle power ratio, cv."""
    m = model()
    r = m.evaluate_patterns(m.decode(X))
    return r["shortfall"], r["pbpr"], r["cv"]


def make_problems():
    """Return {"BWR-cost": Problem, "BWR-margin": Problem} on random keys in [0, 1]^n_cand.

    Each Problem also carries ``model_version``, the shared model's ``version`` (SPEC-TECH-001 5.7):
    the harness never re-configures that model, so the identifier has no ``.modified`` suffix.
    """
    m = model()
    n = m.n_cand
    lo, hi = np.zeros(n), np.ones(n)
    probs = {
        "BWR-cost": Problem(
            "BWR-cost", "Toy BWR reload: cycle-length shortfall in EFPD with bundle power and SDM constraints "
            "(critical) + fresh-fuel cost in M$ (nice-to-have)",
            lo, hi, _f_cost, c_star=0.0, tol=5.0, s_best_acceptable=float("nan"),
            hv_ref=(150.0, 50.0), hv_ideal=(0.0, 0.0), weight=0.5),
        "BWR-margin": Problem(
            "BWR-margin", "Toy BWR reload: cycle-length shortfall in EFPD with bundle power and SDM constraints "
            "(critical) + peak bundle power ratio (nice-to-have)",
            lo, hi, _f_margin, c_star=0.0, tol=5.0, s_best_acceptable=float("nan"),
            hv_ref=(150.0, 1.0), hv_ideal=(0.0, 0.7), weight=10.0),
    }
    for p in probs.values():
        p.model_version = m.version
    return probs


BWR_PROBLEMS = make_problems()


def register():
    """Add the toy BWR problems to ssga.PROBLEMS (the harness's registry) and return it."""
    from . import PROBLEMS
    PROBLEMS.update(BWR_PROBLEMS)
    return PROBLEMS


# ----------------------------------------------------------------------------
# Command line: evaluate loading patterns given as random keys
# ----------------------------------------------------------------------------

def main(argv=None):
    """Evaluate random-key vectors with the toy model and print one line per pattern.

    Usage:  python3 -m ssga.bwr_toy [--data ssga/data/bwr_toy_data.json] (--keys FILE.csv | --random N [--seed S])
    FILE.csv holds one key vector per row (n_cand comma-separated values in [0, 1]).
    Returns the process exit code (0 = success).

    Runs ``toybwr.cli.main`` with this module's ``DATA_PATH`` as the default ``--data``
    (SPEC-TECH-001 9.7), so the default data file stays ``ssga/data/bwr_toy_data.json``.
    """
    return toybwr.cli.main(argv, default_data=DATA_PATH)


if __name__ == "__main__":
    import sys
    sys.exit(main())
