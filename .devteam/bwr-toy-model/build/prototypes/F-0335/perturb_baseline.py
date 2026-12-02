"""Write a perturbed copy of a regression baseline .npz, for the F-0335 forced-difference run only.

Usage: python perturb_baseline.py <baseline.npz>   (overwrites that file; run it on a scratch copy only)

Each perturbation is added to one value of the baseline, so the lock sees this run differ from the
baseline by exactly that amount. The sizes are chosen to land in each message case:
within the lock tolerance; above the lock tolerance but within the reproducibility limit; above both;
two solve_core outputs and one diagnostic count, which have reproducibility limits from v2 of this
script on (SPEC-TECH-001 7.4 v7.14, F-0343).
"""
import sys

import numpy as np

#: (array name, index on the first axis, added amount, why)
PERTURB = [
    ("c240_base/keff", 3, 2e-9, "within the lock tolerance 1e-7"),
    ("c240_base/pbpr", 5, 3e-6, "above the lock tolerance 1e-6, within the reproducibility limit 1e-4"),
    ("c560_base/L_efpd", 2, 0.5, "above the lock tolerance 1e-3 and the reproducibility limit 0.1"),
    ("c764_solve_core/keff", 1, 5e-9, "above the solve_core lock tolerance 1e-9, within its reproducibility limit 1e-5"),
    ("c560_solve_core/flux_map", 2, 3e-4, "above the solve_core lock tolerance 1e-8 and the reproducibility limit 1e-4"),
    ("c764_base/n_solve_unconverged", 4, 1, "a diagnostic count: lock tolerance and reproducibility limit both 0"),
]


def main(path):
    """Load ``path``, add each perturbation of ``PERTURB`` and save it back in place.

    Args:
        path: a baseline ``.npz`` file (a scratch copy).

    Raises:
        KeyError: if an array of ``PERTURB`` is not in the file.
    """
    with np.load(path) as z:
        arrays = {k: z[k].copy() for k in z.files}
    for name, i, amount, why in PERTURB:
        a = arrays[name]
        a[i] = a[i] + amount   # first axis: the loading (or map) index
        print(f"{name}[{i}] += {amount:g}  ({why})")
    np.savez(path, **arrays)


if __name__ == "__main__":
    main(sys.argv[1])
