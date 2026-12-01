"""Regression lock of the toy BWR model, GA-side reader (SPEC-TECH-001 v5 7.3 and 7.4).

What it does
    Re-evaluates every case of SPEC-TECH-001 7.1 through ``ssga.bwr_toy`` and compares each output
    with the B0 baseline (``bwr_toy_regression_baseline_v0.npz`` and ``.json``):

    1. **Data-hash check first (B-5.6).** The canonical hash (5.3) of each data file in ``ssga/data/``
       and, once it exists, ``toybwr/data/`` must equal the hash in the baseline metadata. On a
       mismatch every test fails with ``<path> differs from the released data file used for the
       baseline; regenerate the baseline only with an approved MAJOR version change``.
    2. **Outputs (B-5.7).** Each output must lie within its lock tolerance (``TOLERANCES``). A failure
       names the case (which names the core), the key, the loading index, the largest difference and
       the numpy versions of the baseline and of this run.
    3. **Command-line text.** ``python -m ssga.bwr_toy --random 5 --seed 0`` must print the same lines,
       with numbers equal at their printed precision (that is, the same text).

    The case list comes from the baseline metadata, so a case missing from the current run fails.

Where things are found
    ``BWR_REGRESSION_REPO``: the checkout to test (default: the parent of this file's folder, the
    repository root once this file is ``tests/test_bwr_toy_regression.py``).
    ``BWR_REGRESSION_BASELINE``: the baseline path without extension (default:
    ``<repo>/toybwr/tests/data/bwr_toy_regression_baseline_v0``).
    The case builder is ``make_bwr_regression_baseline.py``, imported from this file's folder, so the
    lock and the generator evaluate the cases the same way.

Assumptions
    The run uses one BLAS thread unless the caller sets the thread variables (the generator pins
    them to 1 before numpy is imported, as for B0).
"""
import json
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.environ.get("BWR_REGRESSION_REPO", os.path.dirname(HERE)))
BASELINE = os.environ.get("BWR_REGRESSION_BASELINE",
                          os.path.join(REPO, "toybwr", "tests", "data", "bwr_toy_regression_baseline_v0"))
sys.path.insert(0, HERE)
import make_bwr_regression_baseline as gen  # noqa: E402

#: Lock tolerances (absolute), SPEC-TECH-001 v5 7.4. Each final value is max(starting value, 10 x measured
#: spread); CALC-003 (build/calcs/CALC-003-regression-noise-floor.ipynb) measured spreads of 1e-12 or
#: less, so every starting value stands. 0 means exact equality. `cost` (and BWR-cost `s`, the same
#: number) is exact since v5 (F-0150): B-8.2 says costs are identical, and CALC-003 measured a spread of
#: exactly 0 for it in every variant.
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
}
#: solve_core outputs (7.4: k 1e-9, maps 1e-8).
SOLVE_CORE_TOLERANCES = {"keff": 1e-9, "flux_map": 1e-8, "power_map": 1e-8}
#: Problem triples: c is the shortfall; s is the cost (BWR-cost) or the PBPR (BWR-margin); cv.
PROBLEM_TOLERANCES = {
    "BWR-cost": {"c": TOLERANCES["shortfall"], "s": TOLERANCES["cost"], "cv": TOLERANCES["cv"]},
    "BWR-margin": {"c": TOLERANCES["shortfall"], "s": TOLERANCES["pbpr"], "cv": TOLERANCES["cv"]},
}

B56 = ("{path} differs from the released data file used for the baseline; "
       "regenerate the baseline only with an approved MAJOR version change")


def tolerance(case_info, case, key):
    """Return the lock tolerance of one output.

    Args:
        case_info: the case's entry in the baseline metadata (``kind`` is "result", "solve_core" or
            "problem").
        case: the case name, e.g. ``problem_BWR-cost``.
        key: the output key.

    Raises:
        KeyError: if no tolerance is defined for the key (a new key must get one before it is locked).
    """
    kind = case_info["kind"]
    if kind == "solve_core":
        return SOLVE_CORE_TOLERANCES[key]
    if kind == "problem":
        return PROBLEM_TOLERANCES[case[len("problem_"):]][key]
    return TOLERANCES[key]


def largest_difference(base, new):
    """Return ``(largest absolute difference, loading index or None)`` between two arrays.

    NaN counts as equal only where both arrays hold NaN; NaN on one side only is an infinite
    difference. The loading index is the index on the first axis (the loading axis) of the largest
    difference; it is None for 0-d arrays. Shapes must already match.
    """
    b = np.asarray(base, dtype=float)
    n = np.asarray(new, dtype=float)
    both_nan = np.isnan(b) & np.isnan(n)
    d = np.where(both_nan, 0.0, np.abs(b - n))
    d = np.where(np.isnan(d), np.inf, d)
    if d.ndim == 0:
        return float(d), None
    flat = int(np.argmax(d))
    return float(d.flat[flat]), int(np.unravel_index(flat, d.shape)[0])


def compare_case(meta, base, current, case):
    """Compare every output of one case and return a list of B-5.7 failure messages (empty if it passes)."""
    info = meta["cases"][case]
    arrays, cur_cases = current["arrays"], current["cases"]
    msgs = []
    if case not in cur_cases:
        return [f"case {case}: not produced by this run"]
    for k in info["none_keys"]:
        if k not in cur_cases[case]["none_keys"]:
            msgs.append(f"case {case}, key {k}: baseline value is None, this run gives an array")
    for k in info["keys"]:
        name = f"{case}/{k}"
        if name not in arrays:
            msgs.append(f"case {case}, key {k}: missing from this run")
            continue
        b, n = base[name], np.asarray(arrays[name])
        if b.shape != n.shape:
            msgs.append(f"case {case}, key {k}: shape {n.shape} differs from baseline shape {b.shape}")
            continue
        tol = tolerance(info, case, k)
        diff, idx = largest_difference(b, n)
        if diff > tol:
            where = "" if idx is None else f", loading {idx}"
            msgs.append(f"case {case} (core {info['core']}), key {k}{where}: largest difference {diff:.3e} "
                        f"exceeds the lock tolerance {tol:g}; numpy {meta['numpy']} for the baseline, "
                        f"numpy {np.__version__} for this run")
    return msgs


def _load_meta():
    with open(BASELINE + ".json", encoding="utf-8") as f:
        return json.load(f)


try:
    _META = _load_meta()
    _CASES = sorted(_META["cases"])
    _CLI = sorted(_META["cli"])
except OSError:          # no baseline: the fixture below reports it; collect one placeholder case
    _META, _CASES, _CLI = None, ["<no baseline>"], ["<no baseline>"]


@pytest.fixture(scope="module")
def bt():
    """The module ``ssga.bwr_toy`` of the checkout under test."""
    return gen.import_model(REPO)


@pytest.fixture(scope="module")
def meta():
    """The baseline metadata; fails if the baseline files are missing."""
    if _META is None:
        pytest.fail(f"baseline {BASELINE}.json not found")
    return _META


@pytest.fixture(scope="module")
def base(meta):
    """The baseline arrays, loaded into memory."""
    with np.load(BASELINE + ".npz") as z:
        return {k: z[k] for k in z.files}


def data_hash_failures(bt, meta):
    """Return B-5.6 messages for every data file whose canonical hash differs from the baseline's."""
    folders = [os.path.dirname(bt.DATA_PATH)]
    model_folder = os.path.join(REPO, "toybwr", "data")
    if os.path.isdir(model_folder):
        folders.append(model_folder)
    msgs = []
    for folder in folders:
        for name, rec in sorted(meta["data_files"].items()):
            path = os.path.join(folder, name)
            try:
                ok = gen.canonical_data_sha256(path) == rec["sha256_canonical"]
            except (OSError, ValueError):
                ok = False
            if not ok:
                msgs.append(B56.format(path=path))
    return msgs


@pytest.fixture(scope="module")
def data_ok(bt, meta):
    """Fail every dependent test with the B-5.6 message if any data file differs from the baseline's."""
    msgs = data_hash_failures(bt, meta)
    if msgs:
        pytest.fail("\n".join(msgs), pytrace=False)
    return True


@pytest.fixture(scope="module")
def current(bt, data_ok):
    """All cases of 7.1 evaluated on the checkout under test (once per module)."""
    arrays, cases, _ = gen.compute_cases(bt)
    return dict(arrays=arrays, cases=cases)


def test_data_files_match_baseline(bt, meta):
    """B-5.6, SPEC-TECH-001 7.3: every data file has the canonical hash recorded in the baseline."""
    msgs = data_hash_failures(bt, meta)
    assert not msgs, "\n".join(msgs)


def test_inputs_unchanged(meta, base, current):
    """SPEC-TECH-001 7.1: the decoded loadings, solve_core maps and key vectors equal the baseline's exactly."""
    names = [k for k in base if k.startswith("inputs/")]
    bad = []
    for k in names:
        n = current["arrays"].get(k)
        if n is None or n.shape != base[k].shape or largest_difference(base[k], n)[0] != 0:
            bad.append(k)
    assert not bad, f"inputs differ from the baseline: {bad}"


@pytest.mark.parametrize("case", _CASES)
def test_case_within_lock_tolerance(case, meta, base, current):
    """B-5.7, B-8.2, SPEC-TECH-001 7.2 and 7.4: every output of one case is within its lock tolerance."""
    msgs = compare_case(meta, base, current, case)
    if msgs:
        pytest.fail("\n".join(msgs), pytrace=False)


@pytest.fixture(scope="module")
def cli_now(bt, data_ok):
    """The command-line runs of 7.1 on the checkout under test (once per module)."""
    return gen.run_cli(REPO, bt)


@pytest.mark.parametrize("core", _CLI)
def test_cli_text(core, meta, cli_now):
    """SPEC-TECH-001 7.1, 7.4: the CLI text of --random 5 --seed 0 equals the baseline's, line by line."""
    cli = cli_now
    want, got = meta["cli"][core]["stdout"].splitlines(), cli[core]["stdout"].splitlines()
    diff = [f"line {i}: baseline {a!r}, this run {b!r}" for i, (a, b) in enumerate(zip(want, got)) if a != b]
    if len(want) != len(got):
        diff.append(f"{len(got)} lines, baseline has {len(want)}")
    if diff:
        pytest.fail(f"CLI text for {core} ({' '.join(meta['cli'][core]['argv'])}) differs; numpy {meta['numpy']} "
                    f"for the baseline, numpy {np.__version__} for this run:\n" + "\n".join(diff), pytrace=False)
