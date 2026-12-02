"""Review tests for F-0335: the model-side lock's failure explanation (Test Engineer, D-0028 item 2; v2, D-0029; v3, D-0030).

What it checks
    ``explain_difference`` in ``toybwr/tests/test_regression.py`` and the one source
    ``toybwr/tests/lock_limits.py``, on hand-made arrays: the boundary of "within" (equal to the bound),
    just above it, a shape change, equal values with different bytes, NaN on one side, a 0-d value,
    the diagnostics, ``solve_core`` outputs and a new key with no bounds. It also checks that the
    explanation's "lock tolerance ... within/exceeded" verdict agrees with the whole-suite lock's pass
    rule (``diff <= tol`` passes), that the whole-suite lock reads the same tables, and (v2) that the
    reproducibility limits equal SPEC-TECH-001 v7.14 7.4 (F-0343) while the batch-dependence bound
    stays the B-8.2 ceiling without the diagnostics.

Traces to
    F-0335 (Team Lead's ruling, D-0028, option 1): report the largest difference per output and compare
    it with the lock tolerance and the reproducibility limit, reusing the whole-suite lock's tolerances
    (one source); change no pass rule. SPEC-TECH-001 7.4 v7.14 (lock tolerances, B-8.2 ceiling, the
    reproducibility limits of the diagnostics and the ``solve_core`` outputs; F-0343).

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


@pytest.mark.parametrize("key", ["search_converged", "n_solve_unconverged"])
def test_diagnostics_must_be_identical(key):
    """v7.14 7.4 (F-0343): the diagnostics have lock tolerance 0 and reproducibility limit 0 ("equal")."""
    text = _explain("result", key, np.array([1, 1]), np.array([1, 0]))
    assert "lock tolerance 0: exceeded; reproducibility limit 0: exceeded" in text


def test_solve_core_uses_its_own_tolerances_and_limits():
    """``solve_core`` outputs use their own lock tolerances and (v7.14) limits, and say "at map"."""
    text = _explain("solve_core", "power_map", np.zeros((2, 3)), np.array([[0, 0, 0], [0, 2e-8, 0]]))
    assert text == ("largest difference 2.000e-08 at map 1; lock tolerance 1e-08: exceeded; "
                    "reproducibility limit 0.0001: within")
    text = _explain("solve_core", "flux_map", np.zeros((3, 2)), np.array([[0, 0], [0, 0], [2e-4, 0]]))
    assert text.endswith("at map 2; lock tolerance 1e-08: exceeded; reproducibility limit 0.0001: exceeded")
    text = _explain("solve_core", "keff", np.zeros(2), np.array([0.0, 1e-5]))
    assert text.endswith("lock tolerance 1e-09: exceeded; reproducibility limit 1e-05: within")


def test_new_key_has_no_bounds():
    """A key with no entry (a new key) is described as "none set", not an error."""
    text = _explain("result", "new_key", [1.0], [1.5])
    assert text.endswith("lock tolerance: none set for this output; "
                         "reproducibility limit: none set for this output")


def test_limits_match_v7_14():
    """SPEC-TECH-001 v7.14 7.4: every locked output has a limit; the five new ones have the table's values."""
    assert set(lock_limits.REPRODUCIBILITY_LIMITS) == set(lock_limits.TOLERANCES)
    assert set(lock_limits.SOLVE_CORE_REPRODUCIBILITY_LIMITS) == set(lock_limits.SOLVE_CORE_TOLERANCES)
    assert lock_limits.SOLVE_CORE_REPRODUCIBILITY_LIMITS == {"keff": 1e-5, "power_map": 1e-4, "flux_map": 1e-4}
    assert lock_limits.REPRODUCIBILITY_LIMITS["n_solve_unconverged"] == 0
    assert lock_limits.REPRODUCIBILITY_LIMITS["search_converged"] == 0
    for key, tol in lock_limits.TOLERANCES.items():            # 7.4: the lock tolerance stays at or below
        assert tol <= lock_limits.REPRODUCIBILITY_LIMITS[key]  # the ceiling
    for key, tol in lock_limits.SOLVE_CORE_TOLERANCES.items():
        assert tol <= lock_limits.SOLVE_CORE_REPRODUCIBILITY_LIMITS[key]


def test_batch_dependence_bound_unchanged():
    """The batch-dependence test's bound is the B-8.2 ceiling without the diagnostics (its pass rule)."""
    batch = importlib.import_module("toybwr.tests.test_batch_dependence")
    assert batch.CEILING is lock_limits.B82_CEILING
    assert "n_solve_unconverged" not in batch.CEILING and "search_converged" not in batch.CEILING
    extra = set(lock_limits.REPRODUCIBILITY_LIMITS) - set(lock_limits.B82_CEILING)
    assert extra == {"n_solve_unconverged", "search_converged"}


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


#: Internal terms a model-only message must not use (F-0335 ruling; F-0344; v3: F-0351).
_INTERNAL = ("SPEC-", "STAMP", "B0", "-dev.", "check 1", "GA glue", "test_bwr_toy_regression.py",
             "CALC-", "MAJOR", "M4.")


def _message_strings(path, only_function=None):
    """Return the string pieces of every skip, fail, raise and assert message in one file.

    Args:
        path: a Python file of the export.
        only_function: if given, only that top-level function is scanned.

    Returns:
        A list of ``(line, text)`` pairs. Docstrings and comments are not messages, so they are left out.
    """
    tree = ast.parse(open(path, encoding="utf-8").read())
    if only_function:
        tree = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == only_function)
    out = []
    for node in ast.walk(tree):
        msg = None
        if isinstance(node, ast.Call):
            name = getattr(node.func, "attr", getattr(node.func, "id", ""))
            if name in ("skip", "fail") or name.endswith("Error"):
                msg = node
        elif isinstance(node, ast.Assert) and node.msg is not None:
            msg = node.msg
        elif isinstance(node, ast.Return) and node.value is not None:
            msg = node.value                      # _metadata_mismatch returns its message
        if msg is not None:
            out += [(c.lineno, c.value) for c in ast.walk(msg)
                    if isinstance(c, ast.Constant) and isinstance(c.value, str)]
    return out


@pytest.mark.parametrize("rel,func", [
    ("toybwr/tests/test_regression.py", None),
    ("toybwr/tests/conftest.py", None),
    ("toybwr/tests/test_isolation.py", "test_ga_package_is_importable_from_parent"),
    ("tests/test_bwr_toy_regression.py", "_baseline_tag"),
    ("tests/test_bwr_toy_regression.py", "_metadata_mismatch"),
    # v3 (D-0030): the three messages of F-0351
    ("toybwr/tests/test_cli.py", "test_cli_baseline_follows_running_version"),
    ("tests/test_bwr_toy_adapter.py", "test_cli_baseline_follows_running_version"),
    ("toybwr/tests/test_physics.py", "_v13_picks"),
    ("toybwr/tests/test_physics.py", "test_v13b_seam_fast_subset"),
])
def test_f0344_no_internal_terms_in_messages(rel, func):
    """F-0344 and F-0351 regression: the lock, baseline, blocker, precondition and three later messages use user terms."""
    bad = [(line, text) for line, text in _message_strings(os.path.join(EXPORT, rel), func)
           if any(term in text for term in _INTERNAL)]
    assert not bad, f"{rel}: internal terms in messages: {bad}"


def test_f0351_cli_message_names_both_baselines():
    """F-0351: the CLI-baseline message names this version's baseline and _v0 (the old "B0"), on both sides."""
    # The literal pieces of f"_{tag}, the baseline of this model version, ... original model"
    want = ("_, the baseline of this model version, holds the same command-line text as _v0, "
            "the baseline of the original model")
    for rel in ("toybwr/tests/test_cli.py", "tests/test_bwr_toy_adapter.py"):
        texts = "".join(t for _, t in _message_strings(os.path.join(EXPORT, rel),
                                                          "test_cli_baseline_follows_running_version"))
        assert texts == want, (rel, texts)


def test_f0344_precondition_does_not_skip():
    """F-0344 regression: the isolation precondition no longer calls pytest.skip (no skip line in a model-only run)."""
    calls = [s for _, s in _message_strings(os.path.join(EXPORT, "toybwr/tests/test_isolation.py"),
                                            "test_ga_package_is_importable_from_parent")]
    src = open(os.path.join(EXPORT, "toybwr/tests/test_isolation.py"), encoding="utf-8").read()
    func = next(n for n in ast.parse(src).body
                if isinstance(n, ast.FunctionDef) and n.name == "test_ga_package_is_importable_from_parent")
    assert not any(isinstance(n, ast.Attribute) and n.attr == "skip" for n in ast.walk(func)), calls


@pytest.mark.xfail(strict=True, reason="F-0355 open: V-13 and B-8.2 ids remain in three failure messages")
@pytest.mark.parametrize("rel,func", [
    ("toybwr/tests/test_physics.py", "test_v13a_fast_subset_of_adversarial_set"),
    ("toybwr/tests/test_physics.py", "test_v13b_seam_fast_subset"),
    ("toybwr/tests/test_batch_dependence.py", "test_in_batch_within_b82_ceiling"),
])
def test_f0355_verification_failure_messages(rel, func):
    """F-0355 (open): verification failure messages a model-only user can meet still name spec ids.

    Strict xfail: when F-0355 is fixed this test passes, pytest reports XPASS as a failure, and the
    marker must be removed so that the test then guards the fix.
    """
    import re
    bad = [(line, text) for line, text in _message_strings(os.path.join(EXPORT, rel), func)
           if re.search(r"\bV-\d+|\bB-\d|CALC-|\(6\.6", text)]
    assert not bad, f"{rel}: internal ids in messages: {bad}"
