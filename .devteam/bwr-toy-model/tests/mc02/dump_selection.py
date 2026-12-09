"""Dump every result array of a fixed set of problems for selection identity (TEST-PLAN-MC02, MC2-P3).

Usage (run in its own process, one per tree):
    python -I dump_selection.py <tree> <out.npz>

The tree is a git worktree of one commit (b1a28ca, L, X or M). The script imports
``toybwr`` from that tree only and evaluates, on each of the 240, 560 and 764 cores:

- the default problem: the reference keys, then 20 seeded random key vectors;
- ``["A", "B"]``, ``["E45G4"]`` (library only) and ``"all"``: 20 seeded random key vectors each.

Seeds: ``np.random.default_rng(20261209 + n_assemblies + 7 * j)`` with j the problem index, so
every tree gets the same keys. Each problem is one batch (``decode`` then
``evaluate_patterns``). Every array of the result dict is saved under
``c<n>/<problem>/<key>``; scalars of the model (``n_steps``, ``dE``, ``k_target``,
``lin_slope``, ``efpd_per_gwdt``) under ``.../_model/<name>``, and the identifier as a
string array under ``.../_model/version``.

Returns nothing; writes ``out.npz``. Raises whatever the model raises.
Assumption: one BLAS thread (the caller sets ``OMP_NUM_THREADS`` and the like to 1).
"""
import sys

import numpy as np

tree, out = sys.argv[1], sys.argv[2]
sys.path.insert(0, tree)
import toybwr  # noqa: E402
from toybwr import ToyBWR, core_data_path  # noqa: E402

assert toybwr.__file__.startswith(tree), toybwr.__file__

PROBLEMS = [("default", None), ("AB", ["A", "B"]), ("E45G4", ["E45G4"]), ("all", "all")]
arrays = {}
for n in (240, 560, 764):
    for j, (name, ft) in enumerate(PROBLEMS):
        m = ToyBWR(core_data_path(n)) if ft is None else ToyBWR(core_data_path(n), fresh_types=ft)
        rng = np.random.default_rng(20261209 + n + 7 * j)
        keys = rng.random((20, m.n_cand))
        if ft is None:
            keys = np.vstack([m.reference_keys()[None, :], keys])
        res = m.evaluate_patterns(m.decode(keys))
        p = f"c{n}/{name}"
        arrays[f"{p}/_inputs/keys"] = keys
        for k, v in res.items():
            if v is None:
                continue
            arrays[f"{p}/{k}"] = np.asarray(v)
        for a in ("n_steps", "dE", "k_target", "lin_slope", "efpd_per_gwdt"):
            arrays[f"{p}/_model/{a}"] = np.asarray(getattr(m, a))
        arrays[f"{p}/_model/version"] = np.asarray(str(m.version))
np.savez(out, **arrays)
print(f"{tree}: {len(arrays)} arrays -> {out}")
