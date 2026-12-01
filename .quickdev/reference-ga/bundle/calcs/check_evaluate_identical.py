"""Check that evaluate_patterns gives bit-identical results before and after my change to bwr_toy.py.

Purpose: I split ToyBWR.evaluate_patterns into a thin wrapper and a new per-position entry point
(evaluate_loading).  This script shows that every result key the original returned is bit-identical.
Inputs:  data/bwr_toy.py, data/problems.py, data/bwr_toy_data.json (copies of the user originals,
         i.e. the unchanged toy model) and src/ssga/bwr_toy.py (my changed copy).
Assumptions: none beyond both files using the same data file.  The original module is loaded from a
         throw-away package built in out/_orig_pkg/ so that its default data path resolves.
How to run (from the bundle root):  python3 calcs/check_evaluate_identical.py
Prints one line per result key and exits 0 when all are identical, 1 otherwise.
"""
import importlib
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
BUNDLE = os.path.dirname(HERE)


def load_original():
    """Build out/_orig_pkg/ssga_orig from the data/ copies and import its bwr_toy module."""
    root = os.path.join(BUNDLE, "out", "_orig_pkg")
    pkg = os.path.join(root, "ssga_orig")
    os.makedirs(os.path.join(pkg, "data"), exist_ok=True)
    open(os.path.join(pkg, "__init__.py"), "w").close()
    shutil.copy(os.path.join(BUNDLE, "data", "bwr_toy.py"), pkg)
    shutil.copy(os.path.join(BUNDLE, "data", "problems.py"), pkg)
    shutil.copy(os.path.join(BUNDLE, "data", "bwr_toy_data.json"), os.path.join(pkg, "data"))
    sys.path.insert(0, root)
    return importlib.import_module("ssga_orig.bwr_toy")


def main():
    """Compare the original and changed evaluate_patterns on 75 random patterns and the reference."""
    orig = load_original()
    sys.path.insert(0, os.path.join(BUNDLE, "src"))
    from ssga import bwr_toy as new
    mo, mn = orig.ToyBWR(), new.ToyBWR(os.path.join(BUNDLE, "data", "bwr_toy_data.json"))
    X = np.random.default_rng(123).random((75, mo.n_cand))
    pats = [mo.decode(X), mo.reference_pattern[None]]
    ok = True
    for pat in pats:
        ro, rn = mo.evaluate_patterns(pat), mn.evaluate_patterns(pat)
        for k, v in ro.items():
            same = (v is None and rn[k] is None) or np.array_equal(np.asarray(v), np.asarray(rn[k]))
            ok &= bool(same)
            print(f"P={len(pat):3d} {k:12s} identical={same}")
    print("ALL IDENTICAL" if ok else "DIFFERENCES FOUND")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
