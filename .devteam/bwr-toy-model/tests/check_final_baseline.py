#!/usr/bin/env python3
"""Check the final baseline against the step baseline (SPEC-COMP-M4.12-FINAL v1.1 section 3; T-M4.12-6).

What it does
    Compares ``bwr_toy_regression_baseline_2.0.0.{npz,json}`` with
    ``bwr_toy_regression_baseline_2.0.0-dev.1.{npz,json}`` and prints every verdict:

    * **Arrays.** The same set of keys; for each key the same shape, the same dtype and the same raw
      bytes (``a.tobytes() == b.tobytes()``). Byte identity also treats a NaN in the same place as
      equal, which ``np.array_equal`` does not.
    * **Metadata.** Only these fields may differ: ``identifier`` (same ``+data.<hash>`` part),
      ``model_version`` (``2.0.0`` against ``2.0.0-dev.1``), ``date_utc``, ``commit``, ``decision``,
      and the environment fields the generator fills from the run (``python``, ``numpy``, ``scipy``,
      ``platform``, ``machine``, ``blas``). An environment field that differs is printed but does not
      fail the check (section 3: the arrays decide). Every other field must be equal.

Usage
    python check_final_baseline.py NEW_DIR OLD_DIR

    NEW_DIR holds the ``_2.0.0`` pair; OLD_DIR holds the ``_2.0.0-dev.1`` pair.

Returns
    Exit status 0 when the check passes, 1 when it fails (an array differs, or a field outside the
    allowed list differs, or an identifier or version is not of the expected form).

Assumptions
    The generator is ``tests/make_bwr_regression_baseline.py`` unchanged since the step baseline; its
    field names are the ones listed above (checked: the two JSON files have the same key set).
"""
import json
import os
import sys

import numpy as np

#: Fields that may differ, from SPEC-COMP-M4.12-FINAL v1.1 section 3.
RUN_FIELDS = ("identifier", "model_version", "date_utc", "commit", "decision")
#: Environment fields: printed if they differ, never a failure (section 3).
ENV_FIELDS = ("python", "numpy", "scipy", "platform", "machine", "blas")


def load(folder, tag):
    """Return (arrays dict, metadata dict) of the baseline pair ``tag`` in ``folder``.

    Raises:
        OSError: a file of the pair is missing.
    """
    stem = os.path.join(folder, f"bwr_toy_regression_baseline_{tag}")
    with np.load(stem + ".npz", allow_pickle=False) as z:
        arrays = {k: z[k] for k in z.files}
    with open(stem + ".json", encoding="utf-8") as f:
        meta = json.load(f)
    return arrays, meta


def main(new_dir, old_dir):
    """Run the check and print the result. Returns 0 (pass) or 1 (fail)."""
    a_new, m_new = load(new_dir, "2.0.0")
    a_old, m_old = load(old_dir, "2.0.0-dev.1")
    ok = True

    # Arrays: same keys, then shape, dtype and bytes per key.
    keys_new, keys_old = set(a_new), set(a_old)
    if keys_new != keys_old:
        ok = False
        print(f"ARRAY KEYS DIFFER: only in _2.0.0 {sorted(keys_new - keys_old)}; "
              f"only in _2.0.0-dev.1 {sorted(keys_old - keys_new)}")
    n_same = 0
    for k in sorted(keys_new & keys_old):
        x, y = a_new[k], a_old[k]
        same = x.shape == y.shape and x.dtype == y.dtype and x.tobytes() == y.tobytes()
        n_same += same
        if not same:
            ok = False
        print(f"  array {k:40s} shape {str(x.shape):14s} dtype {str(x.dtype):8s} "
              f"{'byte-identical' if same else 'DIFFERS'}")
    print(f"arrays: {len(keys_new)} in _2.0.0, {len(keys_old)} in _2.0.0-dev.1; "
          f"{n_same} byte-identical, {len(keys_new & keys_old) - n_same} differ")

    # Metadata.
    if set(m_new) != set(m_old):
        ok = False
        print(f"METADATA FIELD SETS DIFFER: {sorted(set(m_new) ^ set(m_old))}")
    differing = sorted(f for f in set(m_new) | set(m_old) if m_new.get(f) != m_old.get(f))
    print(f"metadata fields allowed to differ (generator's names): {list(RUN_FIELDS)}; environment, "
          f"printed only: {list(ENV_FIELDS)}")
    for f in differing:
        if f in RUN_FIELDS:
            kind = "allowed"
        elif f in ENV_FIELDS:
            kind = "environment (printed, not a failure)"
        else:
            kind = "NOT ALLOWED"
            ok = False
        show = lambda v: (v if len(str(v)) <= 90 else str(v)[:87] + "...")
        print(f"  field {f!r} differs [{kind}]: _2.0.0 {show(m_new.get(f))!r} | _2.0.0-dev.1 {show(m_old.get(f))!r}")
    print(f"metadata: {len(m_new)} fields; equal: {sorted(set(m_new) - set(differing))}")

    # Form of the fields that change.
    i_new, i_old = str(m_new.get("identifier")), str(m_old.get("identifier"))
    form = (i_new.startswith("bwr-toy-2.0.0+data.") and i_old.startswith("bwr-toy-2.0.0-dev.1+data.")
            and i_new.split("+", 1)[1] == i_old.split("+", 1)[1]
            and m_new.get("model_version") == "2.0.0" and m_old.get("model_version") == "2.0.0-dev.1")
    ok &= form
    print(f"identifier {i_new} against {i_old}; same +data part and model versions 2.0.0 / 2.0.0-dev.1: "
          f"{'yes' if form else 'NO'}")
    print("CHECK", "PASSES" if ok else "FAILS")
    return 0 if ok else 1


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1], sys.argv[2]))
