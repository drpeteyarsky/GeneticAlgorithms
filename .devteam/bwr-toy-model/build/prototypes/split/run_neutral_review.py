#!/usr/bin/env python3
"""Evidence for the optimizer-neutral review of ``toybwr`` (SPEC-TECH-001 9.11; B-12.10, B-12.11).

What it does, in a fresh process with ``ssga`` blocked:
    1. Lists every public name of ``toybwr`` (``dir`` without leading underscore) with its kind and
       defining module, and the public methods of ``ToyBWR``.
    2. Imports ``toybwr`` under a ``sys.addaudithook`` hook and lists every file opened during the
       import (9.3: importing builds no model and reads no data file).
    3. Scans every string literal and comment of the package's non-test modules for GA terms
       (population, genome, fitness, generation, GA, harness, chromosome, crossover, mutation, elitism,
       individual) and prints each hit with file and line.
    4. Checks the one-loading path: a batch of one through ``evaluate_patterns`` and ``evaluate_loading``
       gives the full key set, and evaluating it twice gives bit-identical numbers (B-1.8, B-12.11).
    5. Checks that no objective function, shared model, registry or problem object is in ``toybwr``.

Usage: python run_neutral_review.py   (prints the evidence; exit 0)
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PROBE = r'''
import importlib.abc, io, os, re, sys, tokenize
class Block(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "ssga" or fullname.startswith("ssga."):
            raise ModuleNotFoundError("blocked: " + fullname)
        return None
sys.meta_path.insert(0, Block())
sys.path.insert(0, sys.argv[1])
import numpy as np                       # imported before the hook so its own files are not listed
opened = []
def hook(event, args):
    if event == "open" and isinstance(args[0], str) and not args[0].endswith((".pyc", ".py")) and "__pycache__" not in args[0]:
        opened.append(args[0])
sys.addaudithook(hook)
import toybwr
n_open_at_import = len(opened)
print("1. public names of toybwr:")
for n in sorted(x for x in dir(toybwr) if not x.startswith("_")):
    v = getattr(toybwr, n)
    kind = type(v).__name__
    print(f"   {n:20s} {kind:10s} {getattr(v, '__module__', '') or ''}")
print("   public methods of ToyBWR:", ", ".join(sorted(n for n in vars(toybwr.ToyBWR) if not n.startswith("_"))))
print("   toybwr.cli.main signature:", __import__("inspect").signature(toybwr.cli.main))
print(f"2. files opened while importing toybwr (other than .py/.pyc): {opened[:n_open_at_import] or 'none'}")
terms = re.compile(r"\b(population|genome|fitness|generations?|GA|harness|chromosome|crossover|mutation|elitism|individuals?)\b", re.I)
print("3. GA terms in string literals and comments of toybwr (non-test modules):")
hits = 0
pkg = os.path.dirname(toybwr.__file__)
for f in sorted(os.listdir(pkg)):
    if not f.endswith(".py"):
        continue
    with open(os.path.join(pkg, f), encoding="utf-8") as fh:
        for tok in tokenize.generate_tokens(fh.readline):
            if tok.type in (tokenize.STRING, tokenize.COMMENT):
                for i, line in enumerate(tok.string.splitlines()):
                    for m in terms.finditer(line):
                        hits += 1
                        print(f"   toybwr/{f}:{tok.start[0] + i}: {m.group(0)!r} in: {line.strip()[:110]}")
print(f"   {hits} hit(s)")
m = toybwr.ToyBWR()
ref = m.reference_pattern
r1 = m.evaluate_patterns(ref[None, :]); r2 = m.evaluate_patterns(ref[None, :])
same = all((r1[k] is None and r2[k] is None) or np.asarray(r1[k]).tobytes() == np.asarray(r2[k]).tobytes() for k in r1)
fr = (m.cand_batch[ref] == "fresh")[None]
l1 = m.evaluate_loading(m.cand_type[ref][None], m.cand_E0[ref][None], fresh=fr)
l2 = m.evaluate_loading(m.cand_type[ref][None], m.cand_E0[ref][None], fresh=fr)
same_l = all((l1[k] is None and l2[k] is None) or np.asarray(l1[k]).tobytes() == np.asarray(l2[k]).tobytes() for k in l1)
r1d = m.evaluate_patterns(ref)   # 1D input (atleast_2d today)
print(f"4. batch of one: evaluate_patterns keys {len(r1)}, repeat bit-identical {same}; evaluate_loading keys "
      f"{len(l1)}, repeat bit-identical {same_l}; 1D evaluate_patterns gives L_efpd shape {r1d['L_efpd'].shape}")
glue = [n for n in ("model", "_MODEL", "_f_cost", "_f_margin", "make_problems", "BWR_PROBLEMS", "register",
                    "PROBLEMS", "Problem", "cost_objective", "margin_objective")
        if hasattr(toybwr, n) and not (n == "model" and type(getattr(toybwr, n)).__name__ == "module")]
print(f"5. GA glue or objective names in toybwr (the submodule toybwr.model excepted): {glue or 'none'}")
print("   GA modules imported:", sorted(n for n in sys.modules if n == "ssga" or n.startswith("ssga.")) or "none")
'''


def main():
    """Run the probe in a fresh process with one BLAS thread and print its output."""
    env = dict(os.environ, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    env.pop("PYTHONPATH", None)
    p = subprocess.run([sys.executable, "-c", PROBE, HERE], capture_output=True, text=True, env=env, cwd="/")
    print(p.stdout + p.stderr)
    return p.returncode


if __name__ == "__main__":
    sys.exit(main())
