# Appendix E. `toybwr/cli.py`

- Version 2.2.0, commit `576c314` (`576c314f2d1a644bb950e01d6f88c56221a1fa87`).
- SHA-256 of the whole file `toybwr/cli.py` at the commit: `9a5effaaf071ee1412cca1f9019a295d4f9a68e8bedc28fb02744f7e11d67222`.
- Lines 1 to 104 of 104.

This listing is exact for version 2.2.0 (commit `576c314`).  It is generated from that commit by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

````{.listing}
  1  """Command line of the toy BWR model: ``python -m toybwr`` (SPEC-TECH-001 3.6, 9.7).
  2  
  3  A caller's adapter may run the same function with its own default data file, so every command line
  4  built on it runs one parser and one piece of code. The body of ``main`` is the former module-level
  5  ``main`` moved without change, except that the default ``--data`` and the program name are
  6  arguments (SPEC-TECH-001 9.7).
  7  """
  8  import os
  9  
 10  import numpy as np
 11  
 12  from .checks import ToyBWRInputError
 13  from .model import DATA_PATH, ToyBWR
 14  
 15  
 16  def main(argv=None, *, default_data=None):
 17      """Evaluate random-key vectors with the toy model and print one line per pattern.
 18  
 19      Usage:  python -m toybwr [--data FILE.json] [--fresh-types SPEC] (--keys FILE.csv | --random N [--seed S] | --reference)
 20              python -m toybwr --version [--data FILE.json] [--fresh-types SPEC]
 21      FILE.csv holds one key vector per row (n_cand comma-separated values in [0, 1]).
 22      ``--reference`` evaluates the data file's reference pattern; ``--version`` prints the model's
 23      identifier and exits (SPEC-TECH-001 3.6). A table run prints ``model: <identifier>`` on standard
 24      error before the table; standard output holds the table only. ``--fresh-types`` (``all`` or
 25      comma-separated fuel-type names) builds the model with that choice of fresh types
 26      (SPEC-COMP-MC01-FUELLIB 3.5); it cannot be combined with ``--reference``.
 27  
 28      Args:
 29          argv: the argument list without the program name; None reads ``sys.argv[1:]``.
 30          default_data: the data file used when ``--data`` is not given. None means
 31              ``toybwr.DATA_PATH``, the model's own 240-assembly file; the adapter passes its own
 32              frozen path.
 33  
 34      Returns:
 35          The process exit code: 0 on success, 2 when the data file or the keys cannot be used
 36          (the message goes to standard error as ``error: <ExceptionType>: <message>``; the checks of
 37          SPEC-TECH-001 4.4 raise ``ToyBWRInputError``, so the type reads ``ToyBWRInputError``).
 38  
 39      Raises:
 40          SystemExit: from argparse, for unknown options or ``--help`` (as before the split).
 41      """
 42      import argparse
 43      import sys
 44      import warnings
 45      warnings.filterwarnings("ignore", message="loadtxt: input contained no data")
 46      # Usage text is not frozen (9.7). Under the model's own command line the program name is fixed;
 47      # under the adapter argparse keeps taking it from sys.argv[0], as before the split.
 48      prog = "python -m toybwr" if default_data is None else None
 49      ap = argparse.ArgumentParser(prog=prog, description=main.__doc__.splitlines()[0])
 50      ap.add_argument("--data", default=DATA_PATH if default_data is None else default_data)
 51      src = ap.add_mutually_exclusive_group()
 52      src.add_argument("--keys")
 53      src.add_argument("--random", type=int)
 54      src.add_argument("--reference", action="store_true", help="evaluate the data file's reference pattern")
 55      ap.add_argument("--seed", type=int, default=0)
 56      ap.add_argument("--version", action="store_true", help="print the model identifier for --data and exit")
 57      ap.add_argument("--fresh-types", metavar="SPEC",
 58                      help="'all' or comma-separated fuel-type names that may be loaded fresh")
 59      a = ap.parse_args(argv)
 60      try:
 61          sel = None
 62          if a.fresh_types is not None:
 63              # the two command-line-only checks (SPEC-COMP-MC01-FUELLIB 3.5); the rest is E-L18
 64              names = [n.strip() for n in a.fresh_types.split(",")]
 65              if not all(names):
 66                  raise ToyBWRInputError("--fresh-types has an empty name; give 'all' or names separated by commas")
 67              if a.reference:
 68                  raise ToyBWRInputError("--reference evaluates the data file's own inventory; it cannot be "
 69                                         "combined with --fresh-types")
 70              sel = "all" if names == ["all"] else names
 71          m = ToyBWR(a.data, fresh_types=sel)
 72          if a.version:
 73              # handled before any evaluation; options other than --data and --fresh-types are ignored (STAMP 3.4; SPEC-COMP-MC01-FUELLIB 3.5)
 74              print(m.version)
 75              return 0
 76          if a.reference:
 77              if m.reference_pattern is None:
 78                  raise ToyBWRInputError(f"{os.path.basename(a.data)} has no reference_pattern")
 79              pat = m.reference_pattern[None, :]
 80          elif a.keys:
 81              X = np.loadtxt(a.keys, delimiter=",", ndmin=2)
 82              # command-line checks (SPEC-TECH-001 4.4): v0 wording, type ToyBWRInputError
 83              if X.size == 0 or X.shape[1] != m.n_cand:
 84                  raise ToyBWRInputError(f"each key row needs {m.n_cand} values; got shape {X.shape}")
 85              if not np.all(np.isfinite(X)) or X.min() < 0 or X.max() > 1:
 86                  raise ToyBWRInputError("keys must be finite numbers in [0, 1]")
 87          else:
 88              if a.random is not None and a.random < 0:
 89                  raise ToyBWRInputError("--random must not be negative")
 90              # --random absent or 0 gives 5 vectors (frozen quirk, SPEC-TECH-001 3.8)
 91              X = np.random.default_rng(a.seed).random((a.random or 5, m.n_cand))
 92          if not a.reference:
 93              pat = m.decode(X)
 94      except (OSError, ValueError, KeyError, TypeError) as e:
 95          print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
 96          return 2
 97      r = m.evaluate_patterns(pat)
 98      # the identifier goes to standard error, so standard output stays the B0 table (3.6)
 99      print(f"model: {r['model_version']}", file=sys.stderr)
100      print("pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv")
101      for i in range(len(pat)):
102          print(f"{i:7d} {r['L_efpd'][i]:7.1f} {r['shortfall'][i]:9.1f} {r['n_fresh'][i]:8d} {r['cost'][i]:8.2f} "
103                f"{r['pbpr'][i]:7.3f} {r['rpf_max'][i]:7.3f} {r['sdm'][i]:7.4f} {r['cv'][i]:6.3f}")
104      return 0
````
