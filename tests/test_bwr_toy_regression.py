"""Regression lock of the toy BWR model, GA-side reader (SPEC-TECH-001 7.3, 7.4 and 7.6; v7.5).

What it does
    Re-evaluates every case of SPEC-TECH-001 7.1 through ``ssga.bwr_toy`` and compares each output
    with the baseline that the running ``ssga.bwr_toy.MODEL_VERSION`` selects (7.6, ``_baseline_tag``;
    B0, ``bwr_toy_regression_baseline_v0.npz`` and ``.json``, on main and at 1.x). The chosen
    baseline's metadata must belong to that version (B0's commit for ``v0``):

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
    ``<repo>/toybwr/tests/data/bwr_toy_regression_baseline_<tag>``, the tag chosen by
    ``_baseline_tag``; when this variable is set, no tag is chosen and no metadata check is made).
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
DATA_DIR = os.path.join(REPO, "toybwr", "tests", "data")
sys.path.insert(0, HERE)
import make_bwr_regression_baseline as gen  # noqa: E402

#: The commit of B0, recorded in the ``_v0`` metadata (SPEC-TECH-001 7.3).
B0_COMMIT = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"


def _baseline_tag(model_version, data_dir):
    """Return the tag of the baseline the lock uses for ``model_version`` (SPEC-TECH-001 7.6;
    SPEC-COMP-M4.4-STAMP 7.1). ``toybwr/tests/test_regression.py`` has its own copy (7.2).

    Args:
        model_version: ``ssga.bwr_toy.MODEL_VERSION``, or None on main (v0).
        data_dir: the folder of the baseline files.

    Returns:
        "v0" when there is no version; the version itself when both
        ``bwr_toy_regression_baseline_<v>.npz`` and ``.json`` exist; "v0" for a MAJOR 1 version
        without its own pair.

    Raises:
        LookupError: any other version without its own pair (never a fallback to v0 for 2.x).
    """
    if model_version is None:
        return "v0"
    stem = os.path.join(data_dir, f"bwr_toy_regression_baseline_{model_version}")
    if os.path.isfile(stem + ".npz") and os.path.isfile(stem + ".json"):
        return str(model_version)
    if str(model_version).split(".")[0] == "1":
        return "v0"
    raise LookupError(f"no regression baseline for model version {model_version}: generate toybwr/tests/data/"
                      f"bwr_toy_regression_baseline_{model_version}.npz and .json with "
                      f"tests/make_bwr_regression_baseline.py (SPEC-TECH-001 7.6)")


def _metadata_mismatch(tag, meta, model_version):
    """Return a message when the chosen baseline's metadata does not belong to ``model_version``
    (7.6): ``v0`` must name commit 2de313f9; any other tag a version identifier of that version.

    The generator records the identifier under ``identifier`` and the bare version under
    ``model_version``; either one is accepted.

    Args:
        tag: the baseline tag ``_baseline_tag`` chose, for example ``v0`` or ``2.0.0-dev.1``.
        meta: the baseline's metadata (its parsed ``.json``).
        model_version: the running ``MODEL_VERSION``.

    Returns:
        None when the metadata belongs to ``model_version``; else a message that names both.
    """
    if tag == "v0":
        if meta.get("commit") != B0_COMMIT:
            return f"baseline _v0 names commit {meta.get('commit')}, not the B0 commit {B0_COMMIT}"
        return None
    ident = meta.get("identifier") or meta.get("model_version") or ""
    if not (str(ident).startswith(f"bwr-toy-{model_version}+data.") or meta.get("model_version") == model_version):
        return f"baseline _{tag} belongs to {ident!r}, not to model version {model_version}"
    return None


#: Baseline selection (7.6): the tag, the path without extension, and a failure message if any.
_TAG, _TAG_ERROR, _MODEL_VERSION = None, None, None
if "BWR_REGRESSION_BASELINE" in os.environ:
    BASELINE = os.environ["BWR_REGRESSION_BASELINE"]
else:
    try:
        _MODEL_VERSION = getattr(gen.import_model(REPO), "MODEL_VERSION", None)
        _TAG = _baseline_tag(_MODEL_VERSION, DATA_DIR)
    except (LookupError, gen.GeneratorError) as _e:
        _TAG_ERROR = str(_e)
    BASELINE = os.path.join(DATA_DIR, f"bwr_toy_regression_baseline_{_TAG or 'v0'}")

#: Lock tolerances (absolute), SPEC-TECH-001 7.4 (v7.5; v7.8 adds the two diagnostics, F-0304 (a)). Each final value is max(starting value, 10 x measured
#: spread); CALC-003 (build/calcs/CALC-003-regression-noise-floor.ipynb) measured spreads of 1e-12 or
#: less, so every starting value stands. 0 means exact equality. `cost` (and BWR-cost `s`, the same
#: number) is exact (7.4, F-0150): B-8.2 says costs are identical, and CALC-003 measured a spread of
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
    # Diagnostics of 1.0.0 (SPEC-COMP-M4.4-STAMP 5): a count and a flag, exact like n_fresh (F-0304 (a),
    # the Team Lead's D-0023 ruling; SPEC-TECH-001 7.4 from v7.8). B0 has neither key; every baseline
    # made from 1.0.0 or later has both.
    "n_solve_unconverged": 0, "search_converged": 0,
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

    Exactly equal values, equal infinities of the same sign included, give 0 (F-0266; SPEC-COMP-M4.4-
    STAMP 7.3). NaN counts as equal only where both arrays hold NaN; NaN on one side only, opposite
    infinities and an infinity against a finite value are an infinite difference. The loading index is the index on the first axis (the loading axis) of the largest
    difference; it is None for 0-d arrays. Shapes must already match.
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
    if _TAG_ERROR:
        pytest.fail(_TAG_ERROR, pytrace=False)
    if _META is None:
        pytest.fail(f"baseline {BASELINE}.json not found")
    if _TAG is not None:
        msg = _metadata_mismatch(_TAG, _META, _MODEL_VERSION)
        if msg:
            pytest.fail(msg, pytrace=False)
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
