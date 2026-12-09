"""Evaluate the T-MC01-3i identity cases with the toybwr package found at a given source tree.

Usage: python identity_worker.py <source tree> <out.npz>

For each core (240, 560, 764) and each problem (default, ["A","B"], ["A"], ["B"]) it decodes 300
random key vectors (numpy.random.default_rng(20261208), one generator per case) and evaluates them
with ``evaluate_patterns``; on the default problem it also evaluates the reference loading. Every
output key is saved as an array named ``<core>|<problem>|<what>|<key>``; ``model_version`` and
``n_steps`` are saved as strings/ints. One BLAS thread (set before numpy is imported).

Assumes the source tree holds a ``toybwr`` package with the 2.1.0 interface (``fresh_types``).
"""
import os
import sys
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[v] = "1"
src, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, src)
import numpy as np        # noqa: E402
import toybwr             # noqa: E402

assert os.path.dirname(os.path.dirname(os.path.abspath(toybwr.__file__))) == os.path.abspath(src)
SEED = 20261208
res = {}
for core in (240, 560, 764):
    for sel in (None, ["A", "B"], ["A"], ["B"]):
        m = toybwr.ToyBWR(toybwr.core_data_path(core), fresh_types=sel)
        lab = "default" if sel is None else "+".join(sel)
        runs = {"random300": m.decode(np.random.default_rng(SEED).random((300, m.n_cand)))}
        if sel is None:
            runs["reference"] = m.reference_pattern
        for what, pat in runs.items():
            r = m.evaluate_patterns(pat)
            for k, v in r.items():
                res[f"{core}|{lab}|{what}|{k}"] = np.asarray(v if v is not None else "None")
        res[f"{core}|{lab}|meta|n_steps"] = np.asarray(m.n_steps)
        res[f"{core}|{lab}|meta|version"] = np.asarray(m.version)
np.savez(out, **res)
print("wrote", out, len(res), "arrays; toybwr from", src)
