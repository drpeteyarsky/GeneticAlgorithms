"""Shared helpers for the Checker's probes (run from the copy root with PYTHONPATH=src)."""
import json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
COMBOS = ["ref", "cp", "af", "ss", "cp+spe", "cp+af", "cp+ss", "af+ss", "cp+af+ss", "cp+af+spe", "cp+ss+spe", "cp+af+ss+spe"]
SHORT = ["--set", "ga.pop_size=10", "--set", "ga.n_gen=3", "--set", "ga.n_cycles=2"]
ENV = dict(os.environ, PYTHONPATH="src")

def gatool(args):
    """Run python3 -m gatool <args>; return (exit code, combined output)."""
    p = subprocess.run([sys.executable, "-m", "gatool"] + args, capture_output=True, text=True, env=ENV)
    return p.returncode, p.stdout + p.stderr

def short_args(variant):
    a = ["--variant", variant, "--seeds", "0"] + SHORT
    if "spe" in variant:
        a += ["--set", "spe.debuts=[2]"]
    return a

def pmap(f, items, n=4):
    with ThreadPoolExecutor(n) as ex:
        return list(ex.map(f, items))

def load(p):
    with open(p) as f:
        return json.load(f)
