# Appendix E. `toybwr/cli.py`

- Tag `2.0.0`, commit `dbafa59` (`dbafa5964614b95a5d227829987c99d0d2407fb8`).
- SHA-256 of the whole file `toybwr/cli.py` at the tag: `e5c30b043d6fb294ebc72d20300942a6104fcc0c15be756e65c42251392ee36d`.
- Lines 1 to 90 of 90.

This listing is exact for version 2.0.0.  It is generated from the tag by `make_listings.py` and is regenerated for any later version; do not edit it by hand.  Comments in the source cite the developers' internal design records by identifier; those records are not part of this document.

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
19      Usage:  python -m toybwr [--data FILE.json] (--keys FILE.csv | --random N [--seed S] | --reference)
20              python -m toybwr --version [--data FILE.json]
21      FILE.csv holds one key vector per row (n_cand comma-separated values in [0, 1]).
22      ``--reference`` evaluates the data file's reference pattern; ``--version`` prints the model's
23      identifier and exits (SPEC-TECH-001 3.6). A table run prints ``model: <identifier>`` on standard
24      error before the table; standard output holds the table only.
25  
26      Args:
27          argv: the argument list without the program name; None reads ``sys.argv[1:]``.
28          default_data: the data file used when ``--data`` is not given. None means
29              ``toybwr.DATA_PATH``, the model's own 240-assembly file; the adapter passes its own
30              frozen path.
31  
32      Returns:
33          The process exit code: 0 on success, 2 when the data file or the keys cannot be used
34          (the message goes to standard error as ``error: <ExceptionType>: <message>``; the checks of
35          SPEC-TECH-001 4.4 raise ``ToyBWRInputError``, so the type reads ``ToyBWRInputError``).
36  
37      Raises:
38          SystemExit: from argparse, for unknown options or ``--help`` (as before the split).
39      """
40      import argparse
41      import sys
42      import warnings
43      warnings.filterwarnings("ignore", message="loadtxt: input contained no data")
44      # Usage text is not frozen (9.7). Under the model's own command line the program name is fixed;
45      # under the adapter argparse keeps taking it from sys.argv[0], as before the split.
46      prog = "python -m toybwr" if default_data is None else None
47      ap = argparse.ArgumentParser(prog=prog, description=main.__doc__.splitlines()[0])
48      ap.add_argument("--data", default=DATA_PATH if default_data is None else default_data)
49      src = ap.add_mutually_exclusive_group()
50      src.add_argument("--keys")
51      src.add_argument("--random", type=int)
52      src.add_argument("--reference", action="store_true", help="evaluate the data file's reference pattern")
53      ap.add_argument("--seed", type=int, default=0)
54      ap.add_argument("--version", action="store_true", help="print the model identifier for --data and exit")
55      a = ap.parse_args(argv)
56      try:
57          m = ToyBWR(a.data)
58          if a.version:
59              # handled before any evaluation; options other than --data are ignored (STAMP 3.4)
60              print(m.version)
61              return 0
62          if a.reference:
63              if m.reference_pattern is None:
64                  raise ToyBWRInputError(f"{os.path.basename(a.data)} has no reference_pattern")
65              pat = m.reference_pattern[None, :]
66          elif a.keys:
67              X = np.loadtxt(a.keys, delimiter=",", ndmin=2)
68              # command-line checks (SPEC-TECH-001 4.4): v0 wording, type ToyBWRInputError
69              if X.size == 0 or X.shape[1] != m.n_cand:
70                  raise ToyBWRInputError(f"each key row needs {m.n_cand} values; got shape {X.shape}")
71              if not np.all(np.isfinite(X)) or X.min() < 0 or X.max() > 1:
72                  raise ToyBWRInputError("keys must be finite numbers in [0, 1]")
73          else:
74              if a.random is not None and a.random < 0:
75                  raise ToyBWRInputError("--random must not be negative")
76              # --random absent or 0 gives 5 vectors (frozen quirk, SPEC-TECH-001 3.8)
77              X = np.random.default_rng(a.seed).random((a.random or 5, m.n_cand))
78          if not a.reference:
79              pat = m.decode(X)
80      except (OSError, ValueError, KeyError, TypeError) as e:
81          print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
82          return 2
83      r = m.evaluate_patterns(pat)
84      # the identifier goes to standard error, so standard output stays the B0 table (3.6)
85      print(f"model: {r['model_version']}", file=sys.stderr)
86      print("pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv")
87      for i in range(len(pat)):
88          print(f"{i:7d} {r['L_efpd'][i]:7.1f} {r['shortfall'][i]:9.1f} {r['n_fresh'][i]:8d} {r['cost'][i]:8.2f} "
89                f"{r['pbpr'][i]:7.3f} {r['rpf_max'][i]:7.3f} {r['sdm'][i]:7.4f} {r['cv'][i]:6.3f}")
90      return 0
````
