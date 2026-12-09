"""Command line of the toy BWR model: ``python -m toybwr`` (SPEC-TECH-001 3.6, 9.7).

A caller's adapter may run the same function with its own default data file, so every command line
built on it runs one parser and one piece of code. The body of ``main`` is the former module-level
``main`` moved without change, except that the default ``--data`` and the program name are
arguments (SPEC-TECH-001 9.7).
"""
import os

import numpy as np

from .checks import ToyBWRInputError
from .model import DATA_PATH, ToyBWR


def main(argv=None, *, default_data=None):
    """Evaluate random-key vectors with the toy model and print one line per pattern.

    Usage:  python -m toybwr [--data FILE.json] [--fresh-types SPEC] (--keys FILE.csv | --random N [--seed S] | --reference)
            python -m toybwr --version [--data FILE.json] [--fresh-types SPEC]
    FILE.csv holds one key vector per row (n_cand comma-separated values in [0, 1]).
    ``--reference`` evaluates the data file's reference pattern; ``--version`` prints the model's
    identifier and exits (SPEC-TECH-001 3.6). A table run prints ``model: <identifier>`` on standard
    error before the table; standard output holds the table only. ``--fresh-types`` (``all`` or
    comma-separated fuel-type names) builds the model with that choice of fresh types
    (SPEC-COMP-MC01-FUELLIB 3.5); it cannot be combined with ``--reference``.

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
    src = ap.add_mutually_exclusive_group()
    src.add_argument("--keys")
    src.add_argument("--random", type=int)
    src.add_argument("--reference", action="store_true", help="evaluate the data file's reference pattern")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--version", action="store_true", help="print the model identifier for --data and exit")
    ap.add_argument("--fresh-types", metavar="SPEC",
                    help="'all' or comma-separated fuel-type names that may be loaded fresh")
    a = ap.parse_args(argv)
    try:
        sel = None
        if a.fresh_types is not None:
            # the two command-line-only checks (SPEC-COMP-MC01-FUELLIB 3.5); the rest is E-L18
            names = [n.strip() for n in a.fresh_types.split(",")]
            if not all(names):
                raise ToyBWRInputError("--fresh-types has an empty name; give 'all' or names separated by commas")
            if a.reference:
                raise ToyBWRInputError("--reference evaluates the data file's own inventory; it cannot be "
                                       "combined with --fresh-types")
            sel = "all" if names == ["all"] else names
        m = ToyBWR(a.data, fresh_types=sel)
        if a.version:
            # handled before any evaluation; options other than --data and --fresh-types are ignored (STAMP 3.4; SPEC-COMP-MC01-FUELLIB 3.5)
            print(m.version)
            return 0
        if a.reference:
            if m.reference_pattern is None:
                raise ToyBWRInputError(f"{os.path.basename(a.data)} has no reference_pattern")
            pat = m.reference_pattern[None, :]
        elif a.keys:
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
        if not a.reference:
            pat = m.decode(X)
    except (OSError, ValueError, KeyError, TypeError) as e:
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    r = m.evaluate_patterns(pat)
    # the identifier goes to standard error, so standard output stays the B0 table (3.6)
    print(f"model: {r['model_version']}", file=sys.stderr)
    print("pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv")
    for i in range(len(pat)):
        print(f"{i:7d} {r['L_efpd'][i]:7.1f} {r['shortfall'][i]:9.1f} {r['n_fresh'][i]:8d} {r['cost'][i]:8.2f} "
              f"{r['pbpr'][i]:7.3f} {r['rpf_max'][i]:7.3f} {r['sdm'][i]:7.4f} {r['cv'][i]:6.3f}")
    return 0
