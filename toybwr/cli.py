"""Command line of the toy BWR model: ``python -m toybwr`` (SPEC-TECH-001 3.6, 9.7).

A caller's adapter may run the same function with its own default data file, so every command line
built on it runs one parser and one piece of code. The body of ``main`` is the former module-level
``main`` moved without change, except that the default ``--data`` and the program name are
arguments (SPEC-TECH-001 9.7).
"""
import numpy as np

from .checks import ToyBWRInputError
from .model import DATA_PATH, ToyBWR


def main(argv=None, *, default_data=None):
    """Evaluate random-key vectors with the toy model and print one line per pattern.

    Usage:  python -m toybwr [--data FILE.json] (--keys FILE.csv | --random N [--seed S])
    FILE.csv holds one key vector per row (n_cand comma-separated values in [0, 1]).

    Args:
        argv: the argument list without the program name; None reads ``sys.argv[1:]``.
        default_data: the data file used when ``--data`` is not given. None means
            ``toybwr.DATA_PATH``, the model's own 240-assembly file; the adapter passes its own
            frozen path.

    Returns:
        The process exit code: 0 on success, 2 when the data file or the keys cannot be used
        (the message goes to standard error as ``error: <ExceptionType>: <message>``; the checks of
        SPEC-TECH-001 4.4 raise ``ToyBWRInputError``, so the type reads ``ToyBWRInputError``).

    Raises:
        SystemExit: from argparse, for unknown options or ``--help`` (as before the split).
    """
    import argparse
    import sys
    import warnings
    warnings.filterwarnings("ignore", message="loadtxt: input contained no data")
    # Usage text is not frozen (9.7). Under the model's own command line the program name is fixed;
    # under the adapter argparse keeps taking it from sys.argv[0], as before the split.
    prog = "python -m toybwr" if default_data is None else None
    ap = argparse.ArgumentParser(prog=prog, description=main.__doc__.splitlines()[0])
    ap.add_argument("--data", default=DATA_PATH if default_data is None else default_data)
    ap.add_argument("--keys")
    ap.add_argument("--random", type=int)
    ap.add_argument("--seed", type=int, default=0)
    a = ap.parse_args(argv)
    try:
        m = ToyBWR(a.data)
        if a.keys:
            X = np.loadtxt(a.keys, delimiter=",", ndmin=2)
            # command-line checks (SPEC-TECH-001 4.4): v0 wording, type ToyBWRInputError
            if X.size == 0 or X.shape[1] != m.n_cand:
                raise ToyBWRInputError(f"each key row needs {m.n_cand} values; got shape {X.shape}")
            if not np.all(np.isfinite(X)) or X.min() < 0 or X.max() > 1:
                raise ToyBWRInputError("keys must be finite numbers in [0, 1]")
        else:
            if a.random is not None and a.random < 0:
                raise ToyBWRInputError("--random must not be negative")
            # --random absent or 0 gives 5 vectors (frozen quirk, SPEC-TECH-001 3.8)
            X = np.random.default_rng(a.seed).random((a.random or 5, m.n_cand))
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    r = m.evaluate_patterns(m.decode(X))
    print("pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv")
    for i in range(len(X)):
        print(f"{i:7d} {r['L_efpd'][i]:7.1f} {r['shortfall'][i]:9.1f} {r['n_fresh'][i]:8d} {r['cost'][i]:8.2f} "
              f"{r['pbpr'][i]:7.3f} {r['rpf_max'][i]:7.3f} {r['sdm'][i]:7.4f} {r['cv'][i]:6.3f}")
    return 0
