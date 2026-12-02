"""Review tests for F-0335: the model-side lock's failure explanation (Test Engineer, D-0028 item 2).

What it checks
    ``explain_difference`` in ``toybwr/tests/test_regression.py`` and the one source
    ``toybwr/tests/lock_limits.py``, on hand-made arrays: the boundary of "within" (equal to the bound),
    just above it, a shape change, equal values with different bytes, NaN on one side, a 0-d value,
    a key with no reproducibility limit, and a ``solve_core`` output. It also checks that the
    explanation's "lock tolerance ... within/exceeded" verdict agrees with the whole-suite lock's pass
    rule (``diff <= tol`` passes) and that the whole-suite lock reads the same tables.

Traces to
    F-0335 (Team Lead's ruling, D-0028, option 1): report the largest difference per output and compare
    it with the lock tolerance and the reproducibility limit, reusing the whole-suite lock's tolerances
    (one source); change no pass rule. SPEC-TECH-001 7.4 (lock tolerances, B-8.2 ceiling).

How to run
    Make an export of ``c477d3b`` with ``F-0335.patch`` applied, then from any folder::

        F0335_EXPORT=<export root> python -m pytest -q -p no:cacheprovider <this file>

Assumptions
    The export holds the ``_2.0.0`` baseline (importing ``test_regression`` reads it). This file is a
    review aid: it is not part of the product's suite and is not to be committed with F-0335.
"""
import ast
import importlib
import os
import sys

import numpy as np
import pytest

EXPORT = os.environ.get("F0335_EXPORT")
if not EXPORT:
    pytest.skip("set F0335_EXPORT to a patched c477d3b export", allow_module_level=True)
sys.path.insert(0, EXPORT)

reg = importlib.import_module("toybwr.tests.test_regression")
lock_limits = importlib.import_module("toybwr.tests.lock_limits")


def _explain(kind, key, base, new):
    """Call the helper under review with numpy arrays.

    Args:
        kind: "result" or "solve_core".
        key: the output key.
        base: baseline values (anything ``np.asarray`` accepts).
        new: this run's values.

    Returns:
        The explanation phrase.
    """
    return reg.explain_difference(kind, key, np.asarray(base), np.asarray(new))


def test_within_at_the_bound():
    """A difference equal to the lock tolerance is "within", as the whole-suite rule ``diff <= tol``."""
    text = _explain("result", "keff", [0.0, 0.0], [0.0, 1e-7])
    assert text.startswith("largest difference 1.000e-07 at loading 1; lock tolerance 1e-07: within;")
    assert "reproducibility limit 1e-05: within" in text


def test_exceeded_just_above_the_bound():
    """A difference above the lock tolerance is "exceeded"; the reproducibility limit is judged apart."""
    text = _explain("result", "keff", [0.0], [2e-7])
    assert "lock tolerance 1e-07: exceeded" in text and "reproducibility limit 1e-05: within" in text


def test_shape_change():
    """Different shapes give no difference, only both shapes."""
    text = _explain("result", "keff", [0.0, 0.0], [0.0, 0.0, 0.0])
    assert text == "shape (3,), baseline shape (2,), so no difference can be computed"


@pytest.mark.parametrize("base,new,dtype_note", [
    (np.array([1, 2], dtype=np.int64), np.array([1.0, 2.0]), "data type float64, baseline int64"),
    (np.array([0.0]), np.array([-0.0]), "data type float64, baseline float64"),
])
def test_equal_values_different_bytes(base, new, dtype_note):
    """Equal values whose bytes differ give difference 0 and name both data types."""
    text = reg.explain_difference("result", "n_fresh", base, new)
    assert "largest difference 0.000e+00" in text
    assert text.endswith(f"(the values are equal; {dtype_note})")


def test_nan_on_one_side():
    """NaN on one side only is an infinite difference, beyond both bounds."""
    text = _explain("result", "L_efpd", [1.0, 2.0], [1.0, np.nan])
    assert text.startswith("largest difference inf at loading 1; lock tolerance 0.001: exceeded;")
    assert "reproducibility limit 0.1: exceeded" in text


def test_zero_d_value_has_no_position():
    """A 0-d value gives no "at loading" part."""
    text = _explain("result", "cost", np.float64(1.0), np.float64(1.5))
    assert text.startswith("largest difference 5.000e-01; lock tolerance 0: exceeded;")


def test_diagnostic_has_no_reproducibility_limit():
    """The diagnostics have a lock tolerance (0) but no reproducibility limit (F-0343)."""
    text = _explain("result", "search_converged", np.array([True, True]), np.array([True, False]))
    assert "lock tolerance 0: exceeded" in text
    assert "reproducibility limit: none set for this output" in text


def test_solve_core_uses_its_own_tolerances():
    """``solve_core`` outputs use SOLVE_CORE_TOLERANCES, say "at map" and have no reproducibility limit."""
    text = _explain("solve_core", "power_map", np.zeros((2, 3)), np.array([[0, 0, 0], [0, 2e-8, 0]]))
    assert text.startswith("largest difference 2.000e-08 at map 1; lock tolerance 1e-08: exceeded;")
    assert text.endswith("reproducibility limit: none set for this output")


@pytest.mark.parametrize("diff", [0.0, 5e-8, 1e-7, 1.5e-7, 1e-3])
def test_verdict_agrees_with_whole_suite_rule(diff):
    """The "lock tolerance" verdict is "within" exactly when the whole-suite lock passes (diff <= tol)."""
    base, new = np.array([0.0]), np.array([diff])
    d, _ = lock_limits.largest_difference(base, new)
    whole_suite_passes = not (d > lock_limits.TOLERANCES["keff"])   # compare_case fails on diff > tol
    text = reg.explain_difference("result", "keff", base, new)
    assert ("lock tolerance 1e-07: within" in text) == whole_suite_passes


def test_whole_suite_lock_reads_the_one_source():
    """The whole-suite lock defines no table of its own; it binds them from lock_limits.py by path."""
    path = os.path.join(EXPORT, "tests", "test_bwr_toy_regression.py")
    tree = ast.parse(open(path, encoding="utf-8").read())
    bound = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            bound[node.targets[0].id] = ast.unparse(node.value)
    assert bound["TOLERANCES"] == "_LIMITS.TOLERANCES"
    assert bound["SOLVE_CORE_TOLERANCES"] == "_LIMITS.SOLVE_CORE_TOLERANCES"
    assert bound["largest_difference"] == "_LIMITS.largest_difference"
    assert "lock_limits.py" in open(path, encoding="utf-8").read()
