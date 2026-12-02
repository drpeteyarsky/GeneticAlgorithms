"""Perturb the exact-zero outputs in a scratch copy of the _2.0.0 baseline (B3, "0 in messages" check).

Usage: python zero_keys.py <baseline.npz>   (overwrites it; scratch copies only)

Changes one value of each output the guide's table says "must be identical (0 in messages)":
cost, n_fresh, n_lim (and the two diagnostics), so the model-side lock prints its message for each.
"""
import sys

import numpy as np

#: (array name, flat index or None for a single value); each value is changed by +1 (a flag is flipped)
KEYS = [("c240_base/cost", 0), ("c240_base/n_fresh", 1), ("c240_base/n_lim", None),
        ("c560_base/n_solve_unconverged", 0), ("c560_base/search_converged", 0)]


def main(path):
    """Load ``path``, change each value of ``KEYS`` and save the file in place.

    Args:
        path: a scratch copy of a baseline ``.npz``.

    Raises:
        KeyError: if a name of ``KEYS`` is not in the file.
    """
    with np.load(path) as z:
        arrays = {k: z[k].copy() for k in z.files}
    for name, i in KEYS:
        a = arrays[name]
        flat = a.reshape(-1)                                  # a view: 0-d arrays become one element
        j = 0 if i is None else i
        flat[j] = (not flat[j]) if a.dtype == bool else flat[j] + 1   # +1 changes a count or a cost visibly
        print(f"{name}[{i}] changed ({a.dtype})")
    np.savez(path, **arrays)


if __name__ == "__main__":
    main(sys.argv[1])
