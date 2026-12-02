"""Regression lock of the model, model-side reader (SPEC-TECH-001 7.3, 7.4, 7.6, 10.1, 10.3; v7.5).

What it does
    Re-evaluates every case of SPEC-TECH-001 7.1 through ``toybwr`` only, from the data files in
    ``toybwr/data/``, and compares each output with the baseline in ``toybwr/tests/data/`` that the
    running ``toybwr.MODEL_VERSION`` selects (7.6; ``_baseline_tag``): at 1.x without its own file,
    B0 (``bwr_toy_regression_baseline_v0.npz`` and ``.json``). The criterion is
    **bit-identity** (SPEC-TECH-001 9.9): same dtype, same shape and the same raw bytes, which is
    stricter than ``np.array_equal`` (it also tells -0.0 from 0.0 and compares NaN bit patterns). The
    split moves code without change (9.9), so bit-identity holds on the branch until the first
    number-moving step; it implies the lock tolerances of 7.4.

    1. Data-hash check first (B-5.6): the canonical hash (5.3) of each file in ``toybwr/data/`` must
       equal the hash in the baseline metadata.
    2. Every output array of every result and ``solve_core`` case, and the stored inputs.
    3. The problem triples are GA glue and are skipped by name (7.3).
    4. The command-line text: ``python -m toybwr --random 5 --seed 0 --data toybwr/data/<file>`` must
       equal the baseline's text byte for byte.

    When an output is not bit-identical (F-0335), the failure message also gives the largest
    difference, the loading where it occurs, and whether it is within the lock tolerance (7.4) and
    within the reproducibility limit (the B-8.2 ceiling, 7.4). Both come from ``lock_limits.py``, the
    one source the whole-suite lock ``tests/test_bwr_toy_regression.py`` also reads. This only explains
    a failure: the pass rule is still bit-identity. User-facing messages name the baseline by its file
    tag (for example ``_2.0.0``) and use no internal document ids.

Assumptions
    One BLAS thread, as for B0. ``conftest.py`` pins it for the in-process cases and sets the thread
    variables for the command-line runs (F-0274); the failure message names the thread setting.
"""
import hashlib
import json
import os
import subprocess
import sys

import numpy as np
import pytest

import toybwr
from toybwr.tests import lock_limits

HERE = os.path.dirname(os.path.abspath(__file__))
#: The commit of B0, recorded in the ``_v0`` metadata (7.3).
B0_COMMIT = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"


def _baseline_tag(model_version, data_dir):
    """Return the tag of the baseline a reader uses for ``model_version`` (SPEC-TECH-001 7.6;
    SPEC-COMP-M4.4-STAMP 7.1). The GA-side lock has its own copy of this rule (7.2).

    Args:
        model_version: the running ``MODEL_VERSION``, or None on main (v0).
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
    # User terms (F-0344); the GA-side copy has the same text (7.2)
    raise LookupError(f"no regression baseline for model version {model_version}: toybwr/tests/data/ has no "
                      f"bwr_toy_regression_baseline_{model_version}.npz and .json; the full repository, "
                      f"with the GA code, makes them with its baseline generator")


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
            return (f"baseline _v0 names commit {meta.get('commit')}, not {B0_COMMIT}, the commit of the "
                    f"original model that _v0 was made from")
        return None
    ident = meta.get("identifier") or meta.get("model_version") or ""
    if not (str(ident).startswith(f"bwr-toy-{model_version}+data.") or meta.get("model_version") == model_version):
        return f"baseline _{tag} belongs to {ident!r}, not to model version {model_version}"
    return None


TAG = _baseline_tag(getattr(toybwr, "MODEL_VERSION", None), os.path.join(HERE, "data"))
BASELINE = os.path.join(HERE, "data", f"bwr_toy_regression_baseline_{TAG}")
DATA_DIR = os.path.dirname(toybwr.DATA_PATH)
PARENT = os.path.dirname(os.path.dirname(HERE))

#: The cores of 7.1: label, data file, loading seed, random loadings, solve_core seed.
CORES = (("c240", "bwr_toy_data.json", 1240, 20, 2240),
         ("c560", "bwr_toy_data_560.json", 1560, 10, 2560),
         ("c764", "bwr_toy_data_764.json", 1764, 10, 2764))
#: Control variants on the 240 core (7.1).
CTL_VARIANTS = (("mode_sequence", "mode", "sequence"), ("rank_power", "rank_by", "power"),
                ("rank_kinf", "rank_by", "kinf"), ("rods_off", "enabled", False), ("pc_off", "pc", False))
N_SOLVE_MAPS = 5

with open(BASELINE + ".json", encoding="utf-8") as _f:
    META = json.load(_f)
CASES = sorted(META["cases"])
CLI_CORES = sorted(META["cli"])


def canonical_sha256(path):
    """Return the canonical data hash of SPEC-TECH-001 5.3 (``about`` removed, sorted keys, compact).

    Raises:
        OSError, ValueError: if the file cannot be read or is not valid JSON.
    """
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    d.pop("about", None)
    text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def _result(arrays, case, r):
    """Store every non-None result value under ``<case>/<key>`` (``model_version`` excluded, 7.2)."""
    for k, v in r.items():
        if v is not None and k != "model_version":
            arrays[f"{case}/{k}"] = np.asarray(v)


def compute_cases():
    """Evaluate the result and ``solve_core`` cases of 7.1 through ``toybwr`` from ``toybwr/data/``.

    Returns:
        {"<case>/<key>" or "inputs/<name>": ndarray}, in the naming of the B0 file.
    """
    arrays = {}
    path = {label: os.path.join(DATA_DIR, name) for label, name, *_ in CORES}
    for label, name, seed, n_rand, _ in CORES:
        m = toybwr.ToyBWR(path[label])
        keys = np.random.default_rng(seed).random((n_rand, m.n_cand))
        pat = np.vstack([m.reference_pattern[None, :], m.decode(keys)])
        arrays[f"inputs/{label}_patterns"] = pat
        _result(arrays, f"{label}_base", m.evaluate_patterns(pat))
    pat240 = arrays["inputs/c240_patterns"]
    for suffix, field, value in CTL_VARIANTS:
        m = toybwr.ToyBWR(path["c240"])
        m.ctl[field] = value
        _result(arrays, f"c240_{suffix}", m.evaluate_patterns(pat240))
    m = toybwr.ToyBWR(path["c240"])
    ref = m.reference_pattern[None, :]
    _result(arrays, "c240_fresh_given", m.evaluate_loading(m.cand_type[ref], m.cand_E0[ref], fresh=m.cand_fresh[ref]))
    for label, name, _, _, sseed in CORES:
        m = toybwr.ToyBWR(path[label])
        maps = np.random.default_rng(sseed).uniform(0.95, 1.20, size=(N_SOLVE_MAPS,) + m.mask.shape)
        maps[:, ~m.mask] = np.nan
        arrays[f"inputs/{label}_solve_core_kinf"] = maps
        res = [toybwr.solve_core(maps[i], m.hot) for i in range(N_SOLVE_MAPS)]
        arrays[f"{label}_solve_core/keff"] = np.array([float(x[0]) for x in res])
        arrays[f"{label}_solve_core/flux_map"] = np.stack([x[1] for x in res])
        arrays[f"{label}_solve_core/power_map"] = np.stack([x[2] for x in res])
    m = toybwr.ToyBWR(path["c240"])
    arrays["inputs/problem_keys"] = np.vstack([m.reference_keys()[None, :],
                                               np.random.default_rng(1240).random((20, m.n_cand))])
    return arrays


def bit_identical(a, b):
    """Return True when two arrays have the same dtype, shape and raw bytes."""
    a, b = np.asarray(a), np.asarray(b)
    return a.dtype == b.dtype and a.shape == b.shape and a.tobytes() == b.tobytes()


def _limit_text(diff, bound, name):
    """Return "<name> <bound>: within" or "<name> <bound>: exceeded", or "<name>: none set".

    Args:
        diff: the largest absolute difference.
        bound: the bound, or None when none is set for the output.
        name: "lock tolerance" or "reproducibility limit".

    Returns:
        A short phrase for the failure message. "Within" means ``diff <= bound``, the whole-suite
        lock's rule for the lock tolerance.
    """
    if bound is None:
        return f"{name}: none set for this output"
    return f"{name} {bound:g}: {'within' if diff <= bound else 'exceeded'}"


def explain_difference(kind, key, base_arr, new_arr):
    """Describe how far one output that is not bit-identical is from the baseline (F-0335).

    Uses the whole-suite lock's comparison and tolerances (``lock_limits``, one source) and the
    reproducibility limits (the B-8.2 ceiling). It only describes; it decides no pass or fail.

    Args:
        kind: the case kind in the baseline metadata, "result" or "solve_core".
        key: the output key, for example ``keff``.
        base_arr: the baseline array.
        new_arr: this run's array.

    Returns:
        One phrase, for example ``largest difference 2.000e-09 at loading 3; lock tolerance 1e-07:
        within; reproducibility limit 1e-05: within``.

    Assumptions:
        Every locked output has a reproducibility limit (SPEC-TECH-001 7.4 v7.14, F-0343). A key with
        none, which would be a new key, is reported as "none set" rather than failing here.
    """
    b, n = np.asarray(base_arr), np.asarray(new_arr)
    if b.shape != n.shape:
        return f"shape {n.shape}, baseline shape {b.shape}, so no difference can be computed"
    diff, idx = lock_limits.largest_difference(b, n)
    where = "" if idx is None else f" at loading {idx}"
    if kind == "solve_core":
        tol, lim = lock_limits.SOLVE_CORE_TOLERANCES.get(key), lock_limits.SOLVE_CORE_REPRODUCIBILITY_LIMITS.get(key)
        where = "" if idx is None else f" at map {idx}"
    else:
        tol, lim = lock_limits.TOLERANCES.get(key), lock_limits.REPRODUCIBILITY_LIMITS.get(key)
    text = (f"largest difference {diff:.3e}{where}; {_limit_text(diff, tol, 'lock tolerance')}; "
            f"{_limit_text(diff, lim, 'reproducibility limit')}")
    if diff == 0:
        # Equal values whose bytes differ: a data type change, -0.0 against 0.0, or another NaN pattern
        text += f" (the values are equal; data type {n.dtype}, baseline {b.dtype})"
    return text


@pytest.fixture(scope="module")
def base():
    """The baseline arrays (the tag ``TAG`` chose)."""
    with np.load(BASELINE + ".npz") as z:
        return {k: z[k] for k in z.files}


@pytest.fixture(scope="module")
def current():
    """Every model-side case, evaluated once per module."""
    return compute_cases()


def test_baseline_metadata_matches_version():
    """SPEC-TECH-001 7.6: the selected baseline belongs to the running model version."""
    msg = _metadata_mismatch(TAG, META, getattr(toybwr, "MODEL_VERSION", None))
    assert msg is None, msg


def test_data_files_match_baseline():
    """SPEC-TECH-001 7.3 data-hash check, B-5.6: each file in ``toybwr/data/`` has the B0 canonical hash."""
    bad = []
    for name, rec in sorted(META["data_files"].items()):
        p = os.path.join(DATA_DIR, name)
        if canonical_sha256(p) != rec["sha256_canonical"]:
            bad.append(f"{p} differs from the released data file used for the baseline _{TAG}; "
                       "regenerate the baseline only with an approved MAJOR version change")
    assert not bad, "\n".join(bad)


def test_inputs_bit_identical(base, current):
    """SPEC-TECH-001 7.1: the decoded loadings, ``solve_core`` maps and key vectors equal B0 bit for bit."""
    names = [k for k in base if k.startswith("inputs/")]
    bad = [k for k in names if k not in current or not bit_identical(base[k], current[k])]
    assert not bad, f"inputs differ from the baseline _{TAG}: {bad}"


@pytest.mark.parametrize("case", CASES)
def test_case_bit_identical(case, base, current):
    """SPEC-TECH-001 9.9, 7.2: every output of one case is bit-identical to B0 (problem triples skipped, 7.3)."""
    info = META["cases"][case]
    if info["kind"] == "problem":
        # The problem triples are GA glue (7.3); the reason is in user terms (F-0335)
        pytest.skip(f"{case}: this case needs the GA code, which is not part of the model; the "
                    "repository's full test suite, with the GA code, checks it")
    msgs = []
    for k in info["keys"]:
        name = f"{case}/{k}"
        if name not in current:
            msgs.append(f"{name}: missing from this run")
        elif not bit_identical(base[name], current[name]):
            msgs.append(f"{name}: not bit-identical to the baseline _{TAG}; "
                        f"{explain_difference(info['kind'], k, base[name], current[name])}; "
                        f"numpy {META['numpy']} for the baseline, {np.__version__} now; the baseline used one "
                        f"BLAS thread, OPENBLAS_NUM_THREADS={os.environ.get('OPENBLAS_NUM_THREADS')} now")
    for k in info["none_keys"]:
        if f"{case}/{k}" in current:
            msgs.append(f"{case}/{k}: the baseline _{TAG} has None, this run has an array")
    assert not msgs, "\n".join(msgs)


@pytest.mark.parametrize("core", CLI_CORES)
def test_cli_text_bit_identical(core, tmp_path):
    """SPEC-TECH-001 7.3 (model-side CLI case), 9.7, B-3.8: ``python -m toybwr --random 5 --seed 0
    --data toybwr/data/<file>`` prints the B0 text byte for byte."""
    rec = META["cli"][core]
    data = os.path.join(DATA_DIR, rec["argv"][-1])
    env = dict(os.environ, PYTHONPATH=PARENT, OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1")
    p = subprocess.run([sys.executable, "-m", "toybwr", "--random", "5", "--seed", "0", "--data", data],
                       cwd=str(tmp_path), env=env, capture_output=True, timeout=600)
    assert p.returncode == rec["returncode"] == 0, p.stderr.decode()[-2000:]
    assert p.stdout == rec["stdout"].encode("utf-8"), f"standard output differs from the baseline _{TAG}"
