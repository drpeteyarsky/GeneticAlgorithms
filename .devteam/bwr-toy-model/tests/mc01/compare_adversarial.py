"""MC-R2f (v1.3): compare a freshly generated adversarial set with the committed v0 record.

The committed set ``toybwr/tests/data/bwr_toy_adversarial_set.npz`` is the record made at ``2de313f``
under the v0 model and is not regenerated (its fast-set records index it by position). A fresh run of
``tests/make_bwr_adversarial_set.py`` under the current model must equal it on set indexes 0 to 329 of
every core (300 random loadings, the reference loading, the designed loadings, the hot ARO search
loadings). Indexes 330 to 369 (hot rodded and cold search loadings) are expected to differ.

Pass criterion, per core, bit for bit (dtype, shape, bytes):
  * ``patterns``, ``label`` and ``kind`` rows 0 to 329;
  * ``random_keys`` (all 300 rows);
  * ``v0_dr[:, 0]`` (hot all-rods-out dominance ratio) rows 0 to 329;
  * ``search_hot_aro_keys`` and ``search_hot_aro_sample_dr``.
Reported for information only (the v0 model's hot rodded and cold values are not expected to hold):
``v0_dr`` columns 1 and 2, ``v0_dr_cold_maps``, ``v0_iters``, ``found_by`` rows 0 to 329, and the count of
differing loadings at 330 to 369.

Usage: python -I compare_adversarial.py <scratch .npz> <committed .npz>
Returns exit 0 when every pass item holds on all three cores, else 1.
"""
import sys

import numpy as np


def same(a, b):
    """Return True when two arrays have equal dtype, shape and bytes."""
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def main():
    """Compare the two files core by core and print one block per core."""
    s, c = np.load(sys.argv[1]), np.load(sys.argv[2])
    ok = True
    for core in ("c240", "c560", "c764"):
        g = lambda z, k: z[f"{core}/{k}"]  # noqa: E731
        checks = {
            "patterns 0-329": same(g(s, "patterns")[:330], g(c, "patterns")[:330]),
            "label 0-329": same(g(s, "label")[:330], g(c, "label")[:330]),
            "kind 0-329": same(g(s, "kind")[:330], g(c, "kind")[:330]),
            "random_keys": same(g(s, "random_keys"), g(c, "random_keys")),
            "v0_dr hot ARO 0-329": same(g(s, "v0_dr")[:330, 0].copy(), g(c, "v0_dr")[:330, 0].copy()),
            "search_hot_aro_keys": same(g(s, "search_hot_aro_keys"), g(c, "search_hot_aro_keys")),
            "search_hot_aro_sample_dr": same(g(s, "search_hot_aro_sample_dr"), g(c, "search_hot_aro_sample_dr")),
        }
        info = {
            "v0_dr hot rod 0-329": same(g(s, "v0_dr")[:330, 1].copy(), g(c, "v0_dr")[:330, 1].copy()),
            "v0_dr cold 0-329": same(g(s, "v0_dr")[:330, 2].copy(), g(c, "v0_dr")[:330, 2].copy()),
            "v0_dr_cold_maps 0-329": same(g(s, "v0_dr_cold_maps")[:330], g(c, "v0_dr_cold_maps")[:330]),
            "v0_iters 0-329": same(g(s, "v0_iters")[:330], g(c, "v0_iters")[:330]),
            "found_by 0-329": same(g(s, "found_by")[:330], g(c, "found_by")[:330]),
        }
        n_s, n_c = len(g(s, "patterns")), len(g(c, "patterns"))
        diff = int((g(s, "patterns")[330:] != g(c, "patterns")[330:]).any(axis=1).sum()) if n_s == n_c else -1
        print(f"{core}: loadings scratch {n_s} committed {n_c}")
        for k, v in checks.items():
            print(f"  PASS-ITEM {k}: {'equal' if v else 'DIFFERENT'}")
            ok &= v
        for k, v in info.items():
            print(f"  info {k}: {'equal' if v else 'different'}")
        print(f"  info loadings differing at 330-369: {diff} of {n_c - 330}")
    print("RESULT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
