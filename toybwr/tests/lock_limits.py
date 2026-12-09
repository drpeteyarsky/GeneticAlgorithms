"""Lock tolerances, reproducibility limits and the lock's comparison helper, in one place (F-0335).

What it holds
    ``TOLERANCES`` and ``SOLVE_CORE_TOLERANCES``: the lock tolerances of SPEC-TECH-001 7.4 (absolute).
    ``B82_CEILING``: the B-8.2 ceiling per physics result key (SPEC-TECH-001 7.4), the bound of the
    batch-dependence test.
    ``REPRODUCIBILITY_LIMITS`` and ``SOLVE_CORE_REPRODUCIBILITY_LIMITS``: the reproducibility limit of
    every locked output, the largest difference the model allows between two evaluations of the same
    input. They are the B-8.2 ceiling, plus the limits that SPEC-TECH-001 7.4 v7.14 sets from B-8.2's
    own classes for the two diagnostics and the ``solve_core`` outputs (F-0343).
    ``largest_difference``: the comparison the whole-suite lock uses (F-0266).

Who uses it
    The whole-suite lock ``tests/test_bwr_toy_regression.py`` (it loads this file by path from its own
    checkout), the model-side lock ``toybwr/tests/test_regression.py`` (to explain a bit-identity
    failure) and ``toybwr/tests/test_batch_dependence.py`` (the B-8.2 ceiling). Before F-0335 the
    tolerances lived in the whole-suite lock and the ceiling in the batch-dependence test. They live
    here so that both locks read one source, and so that a user who has the model without the GA code
    still has them.

Assumptions
    This module imports only numpy, never the model package or the GA package: the whole-suite lock
    loads it next to another checkout's model (``BWR_REGRESSION_REPO``), and the model's own tests must
    not import GA code (SPEC-TECH-001 9.8; ``test_isolation.py`` checks that no file here names the GA
    package). It is not a test module, so pytest does not collect it.
"""
import numpy as np

#: Lock tolerances (absolute), SPEC-TECH-001 7.4 (v7.5; v7.8 adds the two diagnostics, F-0304 (a)).
#: Each final value is max(starting value, 10 x measured spread); CALC-003
#: (build/calcs/CALC-003-regression-noise-floor.ipynb) measured spreads of 1e-12 or less, so every
#: starting value stands. 0 means exact equality. `cost` (and BWR-cost `s`, the same number) is exact
#: (7.4, F-0150): B-8.2 says costs are identical, and CALC-003 measured a spread of exactly 0 for it in
#: every variant.
TOLERANCES = {
    # k-type, delta-k
    "keff": 1e-7, "keff_rod": 1e-7, "k_stuck": 1e-7, "R": 1e-7, "sdm": 1e-7,
    # relative powers and ratios
    "rpf_boc": 1e-6, "rpf_states": 1e-6, "p_haling": 1e-6, "pbpr": 1e-6, "rpf_max": 1e-6,
    "rod_x": 1e-5,
    # exposures, GWd/t
    "E_states": 1e-5, "E_target": 1e-5,
    # EFPD
    "L_efpd": 1e-3, "shortfall": 1e-3,
    "violations": 1e-5, "cv": 1e-5,
    "cost": 0,
    "n_fresh": 0, "n_lim": 0,
    # Diagnostics of 1.0.0 (SPEC-COMP-M4.4-STAMP 5): a count and a flag, exact like n_fresh (F-0304 (a),
    # the Team Lead's D-0023 ruling; SPEC-TECH-001 7.4 from v7.8). B0 has neither key; every baseline
    # made from 1.0.0 or later has both.
    "n_solve_unconverged": 0, "search_converged": 0,
    # 2.2.0, the extrapolation's keys (SPEC-TECH-001 7.4 v7.24; SPEC-COMP-MC02-EXTRAP 5 item 2): the
    # distance like L_efpd, the flag exact
    "L_extrap_efpd": 1e-3, "L_extrapolated": 0,
}
#: solve_core outputs (7.4: k 1e-9, maps 1e-8).
SOLVE_CORE_TOLERANCES = {"keff": 1e-9, "flux_map": 1e-8, "power_map": 1e-8}

#: B-8.2 ceiling per physics result key (SPEC-TECH-001 7.4): k-type 1e-5; powers 1e-4; exposures and
#: rod_x 1e-3 (GWd/t); cycle length 0.1 EFPD; violations 1e-4; counts and costs identical (0). This is
#: exactly the bound ``test_batch_dependence.py`` asserts; the diagnostics are added only below, so that
#: test's pass rule does not change.
B82_CEILING = {
    "keff": 1e-5, "keff_rod": 1e-5, "k_stuck": 1e-5, "R": 1e-5, "sdm": 1e-5,
    "pbpr": 1e-4, "rpf_max": 1e-4, "rpf_boc": 1e-4, "rpf_states": 1e-4, "p_haling": 1e-4,
    "E_states": 1e-3, "E_target": 1e-3, "rod_x": 1e-3,
    "L_efpd": 0.1, "shortfall": 0.1,
    "violations": 1e-4, "cv": 1e-4,
    "cost": 0.0, "n_fresh": 0.0, "n_lim": 0.0,
    # 2.2.0 (SPEC-TECH-001 7.4 v7.24): the distance a cycle length, the flag identical
    "L_extrap_efpd": 0.1, "L_extrapolated": 0.0,
}

#: Reproducibility limit per result key: the B-8.2 ceiling, plus the two 1.0.0 diagnostics, identical
#: (B-8.2: counts and flags identical; SPEC-TECH-001 7.4 v7.14; the Team Lead's D-0029 ruling on F-0343).
REPRODUCIBILITY_LIMITS = {**B82_CEILING, "n_solve_unconverged": 0.0, "search_converged": 0.0}

#: Reproducibility limit per solve_core output (SPEC-TECH-001 7.4 v7.14; D-0029 ruling on F-0343):
#: keff k-type 1e-5; power_map relative powers 1e-4; flux_map 1e-4, V-12's per-solve bound on the
#: normalised flux.
SOLVE_CORE_REPRODUCIBILITY_LIMITS = {"keff": 1e-5, "flux_map": 1e-4, "power_map": 1e-4}


def largest_difference(base, new):
    """Return ``(largest absolute difference, loading index or None)`` between two arrays.

    Exactly equal values, equal infinities of the same sign included, give 0 (F-0266; SPEC-COMP-M4.4-
    STAMP 7.3). NaN counts as equal only where both arrays hold NaN; NaN on one side only, opposite
    infinities and an infinity against a finite value are an infinite difference.

    Args:
        base: the baseline array.
        new: this run's array, of the same shape.

    Returns:
        The largest absolute difference as a float, and the index on the first axis (the loading
        axis) where it occurs; the index is None for 0-d arrays.

    Raises:
        ValueError: if the shapes cannot be broadcast together (callers check the shapes first).
    """
    b = np.asarray(base, dtype=float)
    n = np.asarray(new, dtype=float)
    with np.errstate(invalid="ignore"):          # inf - inf is NaN; it is replaced below
        same = (b == n) | (np.isnan(b) & np.isnan(n))
        d = np.where(same, 0.0, np.abs(b - n))
    d = np.where(np.isnan(d), np.inf, d)
    if d.ndim == 0:
        return float(d), None
    flat = int(np.argmax(d))
    return float(d.flat[flat]), int(np.unravel_index(flat, d.shape)[0])
