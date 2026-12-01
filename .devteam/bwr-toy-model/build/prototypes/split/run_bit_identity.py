#!/usr/bin/env python3
"""M3.5 bit-identity check (T-M3.5-4; SPEC-TECH-001 9.9, B-12.5, B-12.6).

What it does
    1. Evaluates every B0 case (SPEC-TECH-001 7.1) on this split export along four routes, each in its
       own fresh Python process:
         * ``ssga.bwr_toy`` names, data files from ``ssga/data/``;
         * ``ssga.bwr_toy`` names, data files from ``toybwr/data/``;
         * ``toybwr`` names, data files from ``toybwr/data/``, with ``ssga`` blocked;
         * ``toybwr`` names, data files from ``ssga/data/`` (read as plain files), with ``ssga`` blocked.
       The cases are built by B0's own generator (``build/prototypes/regression/
       make_bwr_regression_baseline.py``, function ``compute_cases``), given a small namespace that
       holds the route's ``ToyBWR``, ``solve_core``, ``DATA_PATH`` and problems. On the first route the
       problems are ``ssga.bwr_toy.BWR_PROBLEMS``. On the others they are built from the result keys
       of SPEC-TECH-001 9.11 (BWR-cost = shortfall, cost, cv; BWR-margin = shortfall, pbpr, cv) on a
       model of the route's own 240 data file, since the shared model of ``BWR_PROBLEMS`` is built
       from ``ssga/data/`` only.
    2. Compares every array with B0: same dtype, shape and raw bytes, and ``np.array_equal`` (with
       ``equal_nan=True``, since the ``solve_core`` maps hold NaN outside the fuel).
    3. Runs ``python -m ssga.bwr_toy`` and ``python -m toybwr`` with ``--random 5 --seed 0`` and
       ``--data`` pointing at each file in each folder, with no ``--data``, and with a missing file;
       compares standard output bytes between the commands and with the B0 text, and compares the
       ``model:``/``error:`` lines and exit codes.

Usage
    python run_bit_identity.py            (from anywhere; prints the report, exits 0 if all hold)

Assumptions
    One BLAS thread, as for B0 (the thread variables are set before numpy is imported, in every process).
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import json  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
REGRESSION = os.path.abspath(os.path.join(HERE, "..", "regression"))
B0 = os.path.join(REGRESSION, "bwr_toy_regression_baseline_v0")
DATA_NAMES = ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")
ROUTES = (("ssga-names/ssga-data", "ssga", "ssga"), ("ssga-names/toybwr-data", "ssga", "toybwr"),
          ("toybwr-names/toybwr-data", "toybwr", "toybwr"), ("toybwr-names/ssga-data", "toybwr", "ssga"))

#: Code run in a fresh process for one route. argv: names, data folder, output .npz path.
ROUTE_SCRIPT = r'''
import importlib.abc, os, sys, types
names, data, out, split, regression = sys.argv[1:6]
if names == "toybwr":
    class Block(importlib.abc.MetaPathFinder):
        """Refuse to import the GA package (the toybwr routes must not need it)."""
        def find_spec(self, fullname, path=None, target=None):
            if fullname == "ssga" or fullname.startswith("ssga."):
                raise ModuleNotFoundError("blocked: " + fullname)
            return None
    sys.meta_path.insert(0, Block())
sys.path.insert(0, split)
sys.path.insert(0, regression)
import numpy as np
import make_bwr_regression_baseline as gen
if names == "ssga":
    import ssga.bwr_toy as mod
else:
    import toybwr as mod
data_path = os.path.join(split, data, "data", "bwr_toy_data.json")


class KeyProblem:
    """BWR-cost / BWR-margin built from result keys (SPEC-TECH-001 9.11) on a model of data_path."""
    _m = None

    def __init__(self, s_key):
        self.s_key = s_key

    def evaluate(self, X):
        if KeyProblem._m is None:
            KeyProblem._m = mod.ToyBWR(data_path)
        m = KeyProblem._m
        r = m.evaluate_patterns(m.decode(np.atleast_2d(X)))
        return r["shortfall"], r[self.s_key], r["cv"]


if names == "ssga" and data == "ssga":
    problems = mod.BWR_PROBLEMS
else:
    problems = {"BWR-cost": KeyProblem("cost"), "BWR-margin": KeyProblem("pbpr")}
ns = types.SimpleNamespace(ToyBWR=mod.ToyBWR, solve_core=mod.solve_core, DATA_PATH=data_path, BWR_PROBLEMS=problems)
arrays, cases, seeds = gen.compute_cases(ns)
np.savez(out, **arrays)
ga = sorted(n for n in sys.modules if n == "ssga" or n.startswith("ssga."))
print("ROUTE_OK", names, data, len(arrays), "ga_modules=" + (",".join(ga) if ga else "none"),
      "ToyBWR_module=" + mod.ToyBWR.__module__)
'''


def byte_equal(a, b):
    """Return True when two arrays have the same dtype, shape and raw bytes."""
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def array_equal(a, b):
    """``np.array_equal``, with NaN equal to NaN for float arrays (the ``solve_core`` maps)."""
    import numpy as np
    return bool(np.array_equal(a, b, equal_nan=a.dtype.kind == "f" and b.dtype.kind == "f"))


def run_routes(tmp):
    """Run the four routes and compare each with B0. Returns (lines, all_ok)."""
    import numpy as np
    with np.load(B0 + ".npz") as z:
        base = {k: z[k] for k in z.files}
    lines, ok = [], True
    for label, names, data in ROUTES:
        out = os.path.join(tmp, label.replace("/", "_") + ".npz")
        p = subprocess.run([sys.executable, "-c", ROUTE_SCRIPT, names, data, out, HERE, REGRESSION],
                           capture_output=True, text=True, timeout=1800)
        if p.returncode != 0:
            lines.append(f"{label}: FAILED to run: {p.stderr.strip()[-1500:]}")
            ok = False
            continue
        lines.append(f"{label}: {p.stdout.strip()}")
        with np.load(out) as z:
            cur = {k: z[k] for k in z.files}
        missing = sorted(set(base) - set(cur))
        extra = sorted(set(cur) - set(base))
        not_bytes = [k for k in sorted(base) if k in cur and not byte_equal(base[k], cur[k])]
        not_eq = [k for k in sorted(base) if k in cur and not array_equal(base[k], cur[k])]
        lines.append(f"  arrays compared: {len(set(base) & set(cur))} of B0's {len(base)}; missing {missing}; "
                     f"extra {extra}")
        lines.append(f"  not np.array_equal: {len(not_eq)} {not_eq[:5]}")
        lines.append(f"  not byte-equal: {len(not_bytes)} {not_bytes[:5]}")
        ok &= not (missing or extra or not_bytes or not_eq)
    return lines, ok


def cli(module, args):
    """Run ``python -m <module> <args>`` with the split export on PYTHONPATH; return (rc, stdout bytes, stderr)."""
    env = dict(os.environ, PYTHONPATH=HERE)
    p = subprocess.run([sys.executable, "-m", module, *args], cwd=HERE, env=env, capture_output=True, timeout=600)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")


def run_cli_checks():
    """Run both command lines on every case of 9.7 that the prototype supports. Returns (lines, all_ok)."""
    with open(B0 + ".json", encoding="utf-8") as f:
        meta = json.load(f)
    b0 = {rec["argv"][-1]: rec["stdout"].encode("utf-8") for rec in meta["cli"].values()}
    cases = [(f"{folder}/data/{n}", ["--random", "5", "--seed", "0", "--data", os.path.join(HERE, folder, "data", n)], n)
             for folder in ("ssga", "toybwr") for n in DATA_NAMES]
    cases.append(("no --data", ["--random", "5", "--seed", "0"], "bwr_toy_data.json"))
    cases.append(("missing --data file", ["--data", os.path.join(HERE, "no_such_dir", "missing.json")], None))
    lines, ok = [], True
    for label, args, b0name in cases:
        r1, o1, e1 = cli("ssga.bwr_toy", args)
        r2, o2, e2 = cli("toybwr", args)
        tag1 = [ln for ln in e1.splitlines() if ln.startswith(("model:", "error:"))]
        tag2 = [ln for ln in e2.splitlines() if ln.startswith(("model:", "error:"))]
        same = o1 == o2 and r1 == r2 and tag1 == tag2
        vs_b0 = "n/a" if b0name is None else str(o1 == b0[b0name])
        lines.append(f"{label}: exit {r1}/{r2}; stdout identical {o1 == o2} ({len(o1)} bytes); equal to B0 {vs_b0}; "
                     f"model:/error: lines equal {tag1 == tag2} {tag1}")
        ok &= same and vs_b0 != "False"
    return lines, ok


def main():
    """Run both parts, print the report and return 0 when every check holds, 1 otherwise."""
    import tempfile
    import numpy as np
    import platform
    print(f"python {platform.python_version()}, numpy {np.__version__}, BLAS threads "
          f"{os.environ['OPENBLAS_NUM_THREADS']}, split export {HERE}")
    print(f"B0: {B0}.npz / .json")
    with tempfile.TemporaryDirectory() as tmp:
        lines1, ok1 = run_routes(tmp)
    print("\n# Every B0 case through both names and both data folders")
    print("\n".join(lines1))
    lines2, ok2 = run_cli_checks()
    print("\n# Command lines (SPEC-TECH-001 9.7)")
    print("\n".join(lines2))
    print(f"\nRESULT: routes {'PASS' if ok1 else 'FAIL'}; command lines {'PASS' if ok2 else 'FAIL'}")
    return 0 if ok1 and ok2 else 1


if __name__ == "__main__":
    sys.exit(main())
