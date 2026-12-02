"""Tests of the adapter ``ssga.bwr_toy`` after the package split (SPEC-TECH-001 9.3 to 9.7, 9.11, 10.2).

Every row of the 9.4 table has a test here; each test names the row or item it checks. Rows whose
names are 1.0.0 items (``core_data_path``, ``data_sha256``, ``ToyBWRInputError``, ``MODEL_VERSION``,
``__version__``, ``RELEASED_DATA_SHA256``, and the ``--version`` and ``--reference`` options) are
skipped with the milestone that brings them (9.3 item 3: they appear when ``toybwr`` gains them at
M4.3 and M4.4).

Assumption: run from the repository (or the split export) with ``python -m pytest tests``; the model
package ``toybwr`` sits next to ``ssga``.
"""
import ast
import inspect
import json as json_module
import os
import pickle
import subprocess
import sys

import numpy as np
import pytest

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, ROOT)
import toybwr  # noqa: E402
import toybwr.cli  # noqa: E402
import toybwr.model  # noqa: E402
import ssga.problems  # noqa: E402
from ssga import bwr_toy as b  # noqa: E402

#: SPEC-TECH-001 9.4 completeness rule: every top-level name of v0's ssga/bwr_toy.py, listed literally.
V0_TOP_LEVEL_NAMES = ("json", "os", "np", "Problem", "DATA_PATH", "kinf_two_mode", "_albedo_coeff",
                      "build_operator", "dominance_estimate", "power_iteration", "solve_core", "ToyBWR",
                      "_MODEL", "model", "_f_cost", "_f_margin", "make_problems", "BWR_PROBLEMS", "register",
                      "main")
#: Re-exported physics functions (9.4 row 2).
PHYSICS = ("kinf_two_mode", "build_operator", "dominance_estimate", "power_iteration", "solve_core")
#: GA glue, defined only in the adapter (9.4).
GLUE = ("model", "_MODEL", "_f_cost", "_f_margin", "make_problems", "BWR_PROBLEMS", "register")
DATA_NAMES = ("bwr_toy_data.json", "bwr_toy_data_560.json", "bwr_toy_data_764.json")
BASELINE_JSON = os.path.join(ROOT, "toybwr", "tests", "data", "bwr_toy_regression_baseline_v0.json")
M4_SKIP = "1.0.0 item: arrives in toybwr at {} (SPEC-TECH-001 9.3 item 3); not yet on the branch"


def _env():
    """Environment for command-line subprocesses: the repository on PYTHONPATH, one BLAS thread."""
    env = dict(os.environ, PYTHONPATH=ROOT)
    for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[v] = "1"
    return env


# ---------------------------------------------------------------- 9.4 rows: identity

def test_row_toybwr_is_identical():
    """9.4 row ``ToyBWR``: ``ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`` (and it is defined in ``toybwr.model``)."""
    assert b.ToyBWR is toybwr.ToyBWR is toybwr.model.ToyBWR
    assert b.ToyBWR.__module__ == "toybwr.model"


@pytest.mark.parametrize("name", PHYSICS)
def test_row_physics_functions_are_identical(name):
    """9.4 row ``kinf_two_mode`` ... ``solve_core``: each ``is`` the ``toybwr`` object of the same name."""
    assert getattr(b, name) is getattr(toybwr, name) is getattr(toybwr.model, name)


def test_row_albedo_coeff_is_identical():
    """9.4 row ``_albedo_coeff``: ``is toybwr.model._albedo_coeff``."""
    assert b._albedo_coeff is toybwr.model._albedo_coeff


@pytest.mark.parametrize("name, when", [("core_data_path", "M4.3/M4.4"), ("data_sha256", "M4.4")])
def test_row_core_data_path_and_data_sha256(name, when):
    """9.4 row ``core_data_path``, ``data_sha256``: re-export, ``is`` the ``toybwr`` object."""
    if not hasattr(toybwr, name):
        pytest.skip(M4_SKIP.format(when))
    assert getattr(b, name) is getattr(toybwr, name)


def test_row_toybwr_input_error():
    """9.4 row ``ToyBWRInputError``: ``is toybwr.ToyBWRInputError``; subclass of ``ValueError``."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip(M4_SKIP.format("M4.3"))
    assert b.ToyBWRInputError is toybwr.ToyBWRInputError and issubclass(b.ToyBWRInputError, ValueError)


def test_row_model_version():
    """9.4 row ``MODEL_VERSION``, ``__version__``: the same objects through both names."""
    if not hasattr(toybwr, "MODEL_VERSION"):
        pytest.skip(M4_SKIP.format("M4.4"))
    assert b.MODEL_VERSION is toybwr.MODEL_VERSION
    assert b.__version__ is toybwr.__version__ is toybwr.MODEL_VERSION


def test_row_released_data_sha256():
    """9.4 row ``RELEASED_DATA_SHA256``: ``is toybwr.RELEASED_DATA_SHA256``."""
    if not hasattr(toybwr, "RELEASED_DATA_SHA256"):
        pytest.skip(M4_SKIP.format("M4.4"))
    assert b.RELEASED_DATA_SHA256 is toybwr.RELEASED_DATA_SHA256


# ---------------------------------------------------------------- 9.4 rows: not identical by design

def test_row_data_path_keeps_frozen_value():
    """9.4 row ``DATA_PATH`` (and 9.2): the adapter keeps ``ssga/data/bwr_toy_data.json``; ``toybwr``
    names its own copy; same base name; byte-identical files."""
    assert b.DATA_PATH == os.path.join(ROOT, "ssga", "data", "bwr_toy_data.json")
    assert toybwr.DATA_PATH == os.path.join(ROOT, "toybwr", "data", "bwr_toy_data.json")
    assert b.DATA_PATH != toybwr.DATA_PATH
    assert os.path.basename(b.DATA_PATH) == os.path.basename(toybwr.DATA_PATH)
    with open(b.DATA_PATH, "rb") as f1, open(toybwr.DATA_PATH, "rb") as f2:
        assert f1.read() == f2.read()


def test_row_main_is_adapter_function():
    """9.4 row ``main``: ``ssga.bwr_toy.main is not toybwr.main``; signature ``(argv=None)`` as on v0;
    the same first docstring line (argparse's description, 9.3 item 7)."""
    assert b.main is not toybwr.main
    assert toybwr.main is toybwr.cli.main
    assert str(inspect.signature(b.main)) == "(argv=None)"
    assert b.main.__doc__.splitlines()[0] == toybwr.cli.main.__doc__.splitlines()[0]


@pytest.mark.parametrize("name", GLUE)
def test_row_ga_glue_only_in_adapter(name):
    """9.4 row GA glue: defined only in the adapter; ``hasattr(toybwr, name)`` is False.

    Exception (SPEC-TECH-001 9.3, v5 F-0158): ``toybwr.model`` is the submodule ``toybwr/model.py``
    (2.1), which Python binds as a package attribute. For ``model`` the test checks that it is that
    module and not a ``model()`` function or a cached model (F-0173 item 3): its ``__name__`` is
    ``"toybwr.model"``, it has no attribute ``model``, and no module-level value of ``toybwr`` or
    ``toybwr.model`` is a ``ToyBWR`` instance."""
    assert hasattr(b, name)
    if name == "model":
        assert inspect.ismodule(getattr(toybwr, "model", None)), "toybwr.model must be the submodule only"
        assert toybwr.model.__name__ == "toybwr.model"
        assert not hasattr(toybwr.model, "model"), "toybwr.model must not define a model() function"
        cached = [f"{mod.__name__}.{k}" for mod in (toybwr, toybwr.model) for k, v in vars(mod).items()
                  if isinstance(v, toybwr.ToyBWR)]
        assert not cached, f"module-level ToyBWR instances (a cached model) in toybwr: {cached}"
    else:
        assert not hasattr(toybwr, name)
        assert not hasattr(toybwr.model, name)


def test_row_ga_glue_module():
    """9.4 row GA glue: ``_f_cost.__module__ == _f_margin.__module__ == "ssga.bwr_toy"``."""
    assert b._f_cost.__module__ == b._f_margin.__module__ == "ssga.bwr_toy"
    for p in b.BWR_PROBLEMS.values():
        assert p.func.__module__ == "ssga.bwr_toy"


def test_row_problem_is_relative_import():
    """9.4 row ``Problem``: ``ssga.bwr_toy.Problem is ssga.problems.Problem``."""
    assert b.Problem is ssga.problems.Problem


def test_row_module_imports():
    """9.4 row ``json``, ``os``, ``np``: the adapter's imports are the standard modules."""
    assert b.json is json_module and b.os is os and b.np is np


def test_row_one_class_attributes_methods_keys():
    """9.4 row attributes, methods, result keys: one class, so the same through both names; a model
    built through each name has the same attribute names and gives bit-identical results."""
    for meth in ("decode", "encode", "reference_keys", "kinf_hot", "kinf_cold", "rod_fraction", "haling_shape",
                 "critical_search", "state_solve", "evaluate_patterns", "evaluate_loading"):
        assert getattr(b.ToyBWR, meth) is getattr(toybwr.ToyBWR, meth)
    m1, m2 = b.ToyBWR(b.DATA_PATH), toybwr.ToyBWR(toybwr.DATA_PATH)
    assert sorted(vars(m1)) == sorted(vars(m2))
    pat = np.vstack([m1.reference_pattern[None, :], m1.decode(np.random.default_rng(5).random((2, m1.n_cand)))])
    r1, r2 = m1.evaluate_patterns(pat), m2.evaluate_patterns(pat)
    assert sorted(r1) == sorted(r2)
    for k in r1:
        if r1[k] is None:
            assert r2[k] is None
        else:
            assert np.asarray(r1[k]).tobytes() == np.asarray(r2[k]).tobytes(), k


def test_row_default_path_of_toybwr():
    """9.4 row default of ``ToyBWR(path=...)``: equals ``toybwr.DATA_PATH``."""
    assert inspect.signature(b.ToyBWR).parameters["path"].default == toybwr.DATA_PATH


@pytest.mark.parametrize("name", DATA_NAMES)
def test_row_data_copies_give_identical_models(name):
    """9.4 row ``ssga/data/...`` copies: byte-equal to ``toybwr/data/`` and ``ToyBWR(path)`` from
    either copy gives bit-identical results (a short check; the full B0 check is bit-identity.md)."""
    ga = os.path.join(ROOT, "ssga", "data", name)
    mo = os.path.join(ROOT, "toybwr", "data", name)
    with open(ga, "rb") as f1, open(mo, "rb") as f2:
        assert f1.read() == f2.read()
    m1, m2 = b.ToyBWR(ga), toybwr.ToyBWR(mo)
    pat = m1.decode(np.random.default_rng(7).random((2, m1.n_cand)))
    r1, r2 = m1.evaluate_patterns(pat), m2.evaluate_patterns(pat)
    for k in ("keff", "keff_rod", "L_efpd", "pbpr", "sdm", "cost", "rpf_states", "E_target"):
        assert r1[k].tobytes() == r2[k].tobytes(), k


# ---------------------------------------------------------------- 9.4 completeness, 9.3 rules

@pytest.mark.parametrize("name", V0_TOP_LEVEL_NAMES)
def test_completeness_every_v0_name_exists(name):
    """9.4 completeness rule: every top-level name of v0's ``ssga/bwr_toy.py`` exists in the adapter."""
    assert hasattr(b, name)


def test_model_rule():
    """9.3 decision on ``model()``: one cache in the adapter, built from the adapter's ``DATA_PATH``;
    ``model() is model()``; ``type(model()) is toybwr.ToyBWR``; ``toybwr`` has no ``model()`` function
    and no ``_MODEL``; ``model().data_path`` is checked from M4.4."""
    m = b.model()
    assert m is b.model() is b._MODEL
    assert type(m) is toybwr.ToyBWR
    assert inspect.ismodule(toybwr.model) and not hasattr(toybwr, "_MODEL")
    src = inspect.getsource(b.model)
    assert "ToyBWR(DATA_PATH)" in src
    ref = b.ToyBWR(b.DATA_PATH)
    assert m.data == ref.data
    if hasattr(m, "data_path"):
        assert m.data_path == b.DATA_PATH


def test_adapter_holds_no_model_code():
    """9.3 "must not": the adapter defines only the GA glue and ``main``; every model name in it is the
    object from ``toybwr``; it reads no data file except through ``model()``."""
    own = sorted(n for n, v in vars(b).items()
                 if (inspect.isfunction(v) or inspect.isclass(v)) and v.__module__ == "ssga.bwr_toy")
    assert own == sorted(["_f_cost", "_f_margin", "main", "make_problems", "model", "register"])
    tree = ast.parse(inspect.getsource(b))
    calls = {n.func.id if isinstance(n.func, ast.Name) else getattr(n.func, "attr", "")
             for n in ast.walk(tree) if isinstance(n, ast.Call)}
    assert not ({"open", "load", "loads", "loadtxt"} & calls), calls


def test_adapter_emits_no_warning_in_fresh_process():
    """10.2 and 9.3 "must not" (F-0126 A, B-12.4): ``import ssga.bwr_toy`` and a use of each re-exported
    name raise no warning, in a fresh process with every warning shown."""
    script = r"""
import warnings
warnings.simplefilter("always")
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    import numpy as np
    from ssga import bwr_toy as b
    m = b.ToyBWR()
    b.kinf_two_mode(np.array([1.0]), 1.0, 10.0, 1.2, 0.01)
    A, nodes = b.build_operator(m.mask, m.hot)
    b.dominance_estimate(m.Ainv_hot)
    b.power_iteration(m.Ainv_hot, np.ones((1, m.n_pos)) * 1.05)
    km = np.where(m.mask, 1.05, np.nan)
    b.solve_core(km, m.hot)
    b._albedo_coeff(1.3, 0.013, 15.24, 0.85)
    b.model(); b.register(); b.BWR_PROBLEMS["BWR-cost"].evaluate(np.random.default_rng(0).random((1, m.n_cand)))
print("WARNINGS=%d" % len(w))
for x in w:
    print("W:", x.category.__name__, x.message)
"""
    p = subprocess.run([sys.executable, "-c", script], cwd=ROOT, env=_env(), capture_output=True, text=True,
                       timeout=600)
    assert p.returncode == 0, p.stderr[-2000:]
    assert "WARNINGS=0" in p.stdout, p.stdout


# ---------------------------------------------------------------- 9.11 objective scalars

def test_objectives_equal_result_keys_bit_for_bit():
    """9.11 and 10.2: ``_f_cost(X)`` and ``_f_margin(X)`` equal (``shortfall``, ``cost``, ``cv``) and
    (``shortfall``, ``pbpr``, ``cv``) of ``toybwr.ToyBWR(ssga.bwr_toy.DATA_PATH).evaluate_patterns(decode(X))``
    bit for bit. The from-M4.4 check ``Problem.model_version == model().version`` is not in M3.5."""
    m = toybwr.ToyBWR(b.DATA_PATH)
    X = np.vstack([m.reference_keys()[None, :], np.random.default_rng(1240).random((20, m.n_cand))])
    r = m.evaluate_patterns(m.decode(X))
    for got, keys in ((b._f_cost(X), ("shortfall", "cost", "cv")), (b._f_margin(X), ("shortfall", "pbpr", "cv"))):
        for g, k in zip(got, keys):
            assert np.asarray(g).tobytes() == r[k].tobytes(), k


# ---------------------------------------------------------------- 9.5 rebinding rule

def _model_solver_name():
    """The name the model calls for its GA-path solves at this stage (SPEC-TECH-001 v7.5 9.5 "Fact";
    F-0279), as (owner, key, label) for a patch.

    - After M4.4: the seam looks the method up at each call in ``toybwr.model._SOLVERS`` under
      ``"cheb-v0"`` (SPEC-COMP-M4.4-STAMP v1.1 4.1, 4.5), so the table entry is patched.
    - After M4.3: the unchecked core ``toybwr.model._power_iteration`` (SPEC-COMP-M4.3-CHECKS v1.1 9
      item 5).
    - On the split (M4.10): ``toybwr.model.power_iteration``.
    """
    if hasattr(toybwr.model, "_SOLVERS"):
        return toybwr.model._SOLVERS, "cheb-v0", 'toybwr.model._SOLVERS["cheb-v0"]'
    if hasattr(toybwr.model, "_power_iteration"):
        return toybwr.model, "_power_iteration", "toybwr.model._power_iteration"
    return toybwr.model, "power_iteration", "toybwr.model.power_iteration"


def test_rebinding_through_adapter_does_not_reach_model(monkeypatch):
    """9.5 fact and rule 1 (v7.5, F-0279): rebinding ``ssga.bwr_toy.power_iteration`` does not reach
    the model; patching the name the model calls, where it is defined, does (the one class sees it
    through both names). The patched name follows the stage (``_model_solver_name``). Two assertions,
    as before F-0279."""
    m = b.ToyBWR(b.DATA_PATH)
    t = m.cand_type[m.reference_pattern][None, :]
    E0 = m.cand_E0[m.reference_pattern][None, :]
    calls = []
    owner, key, label = _model_solver_name()
    real = owner[key] if isinstance(owner, dict) else getattr(owner, key)

    def counting(*a, **k):
        """Count one call and pass it on unchanged."""
        calls.append(1)
        return real(*a, **k)
    monkeypatch.setattr(b, "power_iteration", counting)
    m.haling_shape(t, E0, n_iter=2)
    assert calls == [], "rebinding through ssga.bwr_toy reached the model"
    if isinstance(owner, dict):
        monkeypatch.setitem(owner, key, counting)
    else:
        monkeypatch.setattr(owner, key, counting)
    m.haling_shape(t, E0, n_iter=2)
    assert calls, f"patching {label} did not reach the model"


# ---------------------------------------------------------------- 9.6 pickling

def test_pickle_round_trips():
    """9.6: a ``ToyBWR`` instance, ``BWR_PROBLEMS["BWR-cost"]`` and (from M4.3) a ``ToyBWRInputError``
    survive a pickle round trip; the class is recorded as ``toybwr.model.ToyBWR``; a v0-style reference
    ``ssga.bwr_toy.ToyBWR`` still loads as the same class."""
    m = b.ToyBWR(b.DATA_PATH)
    blob = pickle.dumps(m)
    assert b"toybwr.model" in blob
    m2 = pickle.loads(blob)
    assert type(m2) is toybwr.ToyBWR
    pat = m.decode(np.random.default_rng(3).random((2, m.n_cand)))
    assert m2.evaluate_patterns(pat)["L_efpd"].tobytes() == m.evaluate_patterns(pat)["L_efpd"].tobytes()
    p = pickle.loads(pickle.dumps(b.BWR_PROBLEMS["BWR-cost"]))
    assert p.func is b._f_cost and p.name == "BWR-cost"
    X = np.random.default_rng(4).random((2, m.n_cand))
    for g, w in zip(p.evaluate(X), b.BWR_PROBLEMS["BWR-cost"].evaluate(X)):
        assert np.asarray(g).tobytes() == np.asarray(w).tobytes()
    # A pickle made on v0 names the class as ssga.bwr_toy.ToyBWR; it must load as the same class.
    v0_blob = pickle.dumps(m, protocol=2).replace(b"toybwr.model", b"ssga.bwr_toy")
    assert type(pickle.loads(v0_blob)) is toybwr.ToyBWR
    if hasattr(toybwr, "ToyBWRInputError"):
        e = pickle.loads(pickle.dumps(toybwr.ToyBWRInputError("x")))
        assert type(e) is toybwr.ToyBWRInputError and str(e) == "x"


# ---------------------------------------------------------------- 9.7 command lines

def _cli(module, args):
    """Run ``python -m <module> <args>`` from the repository root; return (exit code, stdout bytes, stderr)."""
    p = subprocess.run([sys.executable, "-m", module, *args], cwd=ROOT, env=_env(), capture_output=True,
                       timeout=600)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace")


def _b0_cli():
    """The B0 command-line text per data-file base name (F-0173 item 4).

    Raises:
        AssertionError: when the B0 file is missing. It is committed on the team branch (M4.1), so
            the B0 comparison must never be skipped silently.
    """
    assert os.path.isfile(BASELINE_JSON), f"B0 baseline missing: {BASELINE_JSON} (committed at M4.1)"
    with open(BASELINE_JSON, encoding="utf-8") as f:
        meta = json_module.load(f)
    return {rec["argv"][-1]: rec["stdout"] for rec in meta["cli"].values()}


CLI_CASES = ([(f"{folder}/{name}", ["--random", "5", "--seed", "0", "--data", os.path.join(ROOT, folder, "data", name)])
              for folder in ("ssga", "toybwr") for name in DATA_NAMES]
             + [("no-data", ["--random", "5", "--seed", "0"])])


@pytest.mark.parametrize("case, args", CLI_CASES, ids=[c for c, _ in CLI_CASES])
def test_cli_equivalence(case, args):
    """9.7 and 9.4 row ``main``/CLI: ``python -m ssga.bwr_toy`` and ``python -m toybwr`` give byte-identical
    standard output, equal to the running version's baseline text where the baseline has it (B0 on
    v0 and 1.x; F-0304 (b), the Team Lead's D-0023 ruling), the same error stream and exit code 0.
    (The ``model:`` line arrives with the version stamp at M4.4; until then neither command prints
    one.)"""
    rc1, out1, err1 = _cli("ssga.bwr_toy", args)
    rc2, out2, err2 = _cli("toybwr", args)
    assert rc1 == rc2 == 0, (err1[-800:], err2[-800:])
    assert out1 == out2
    assert [ln for ln in err1.splitlines() if ln.startswith(("model:", "error:"))] == \
           [ln for ln in err2.splitlines() if ln.startswith(("model:", "error:"))]
    name = os.path.basename(args[-1]) if "--data" in args else "bwr_toy_data.json"
    tag, want = _baseline_cli()
    if name in want:
        assert out1 == want[name].encode("utf-8"), f"differs from the _{tag} baseline text"


def test_cli_missing_data_file():
    """9.7 and 9.4 row exception type names: a missing ``--data`` file gives the same ``error:`` line
    (``error: FileNotFoundError: ...``), no standard output and exit code 2 from both commands."""
    missing = os.path.join(ROOT, "no_such_dir", "missing.json")
    rc1, out1, err1 = _cli("ssga.bwr_toy", ["--data", missing])
    rc2, out2, err2 = _cli("toybwr", ["--data", missing])
    assert rc1 == rc2 == 2
    assert out1 == out2 == b""
    e1 = [ln for ln in err1.splitlines() if ln.startswith("error:")]
    e2 = [ln for ln in err2.splitlines() if ln.startswith("error:")]
    assert e1 == e2 and len(e1) == 1 and e1[0].startswith("error: FileNotFoundError: ")


def test_b0_cli_fails_when_baseline_missing(monkeypatch, tmp_path):
    """F-0173 item 4: with the B0 file missing, ``_b0_cli`` fails (it no longer returns {}), so a B0
    comparison cannot be skipped silently. Since F-0304 (b) ``test_cli_equivalence`` compares with the
    running version's baseline (``_baseline_cli``); this test still pins that B0, which stays in the
    repository (SPEC-TECH-001 7.6), holds the command-line text."""
    monkeypatch.setattr(sys.modules[__name__], "BASELINE_JSON", str(tmp_path / "missing.json"))
    with pytest.raises(AssertionError, match="B0 baseline missing"):
        _b0_cli()
    monkeypatch.undo()
    assert _b0_cli(), "the committed B0 file holds no command-line text"


def _baseline_cli():
    """The command-line text per data-file base name from the baseline of the running version
    (F-0304 (b); SPEC-TECH-001 7.6, the GA-side lock's ``_baseline_tag``): B0 on v0 and 1.x,
    ``_2.0.0-dev.1`` on the hot worth step.

    Returns:
        (tag, {data-file base name: stdout text}).

    Raises:
        LookupError: a version with no baseline of its own (from ``_baseline_tag``).
        AssertionError: the chosen file is missing.

    The lock module comes from ``_lock()`` (F-0302 item 5), so ``sys.path`` is not extended again here.
    """
    lock = _lock()
    data = os.path.join(ROOT, "toybwr", "tests", "data")
    tag = lock._baseline_tag(getattr(b, "MODEL_VERSION", None), data)
    path = os.path.join(data, f"bwr_toy_regression_baseline_{tag}.json")
    assert os.path.isfile(path), f"baseline missing: {path}"
    with open(path, encoding="utf-8") as f:
        meta = json_module.load(f)
    return tag, {rec["argv"][-1]: rec["stdout"] for rec in meta["cli"].values()}


def test_cli_baseline_follows_running_version():
    """F-0304 (b) regression test (SPEC-TECH-001 7.6): ``_baseline_cli`` reads the baseline that the
    running ``MODEL_VERSION`` selects: ``v0`` with no version or at MAJOR 1, the version's own file
    otherwise. Where that is not B0, each core's text differs from B0's, so the CLI comparison really
    follows the version (at ``2.0.0-dev.1`` the hot worth changes the table). The model side's test of
    this name makes the same check (F-0302 item 5)."""
    v = getattr(b, "MODEL_VERSION", None)
    tag, want = _baseline_cli()
    assert tag == ("v0" if v is None or v.split(".")[0] == "1" else v)
    assert set(want) == set(DATA_NAMES)
    if tag != "v0":
        b0 = _b0_cli()
        # Same text as the model-side test of this name (F-0351)
        assert all(want[name] != b0[name] for name in DATA_NAMES), (
            f"_{tag}, the baseline of this model version, holds the same command-line text as _v0, "
            f"the baseline of the original model")


def _error_lines(err):
    """The ``error:`` lines of a standard-error text."""
    return [ln for ln in err.splitlines() if ln.startswith("error:")]


def test_cli_wrong_keys_value_error(tmp_path):
    """9.7 and 9.4 row exception type names, ``ValueError`` case (F-0173 item 2): a ``--keys`` file with
    the wrong number of columns gives the same ``error: ValueError: ...`` line, no standard output and
    exit code 2 from both commands. From M4.3 the type name in the line is ``ToyBWRInputError`` (a
    ``ValueError``; SPEC-TECH-001 4.4, SPEC-COMP-M4.3-CHECKS 6), with the v0 wording after it."""
    keys = tmp_path / "wrong_columns.csv"
    keys.write_text("0.1,0.2,0.3\n0.4,0.5,0.6\n")
    rc1, out1, err1 = _cli("ssga.bwr_toy", ["--keys", str(keys)])
    rc2, out2, err2 = _cli("toybwr", ["--keys", str(keys)])
    assert rc1 == rc2 == 2
    assert out1 == out2 == b""
    e1, e2 = _error_lines(err1), _error_lines(err2)
    kind = "ToyBWRInputError" if hasattr(toybwr, "ToyBWRInputError") else "ValueError"
    assert e1 == e2 and len(e1) == 1 and e1[0].startswith(f"error: {kind}: "), (e1, e2)
    assert e1[0].endswith("each key row needs 78 values; got shape (2, 3)"), e1


def _help_lists(option):
    """Return True when ``python -m toybwr --help`` lists ``option``."""
    rc, out, _ = _cli("toybwr", ["--help"])
    return rc == 0 and option.encode() in out


@pytest.mark.parametrize("option, when", [("--version", "M4.4"), ("--reference", "M4.4")])
def test_cli_new_options(option, when):
    """9.7: ``--version`` and ``--reference`` give equal standard output, ``model:`` and ``error:``
    lines and exit code 0 through both commands (F-0173 item 1). The check runs as soon as the
    option exists; until then it skips, naming the M4.4 task that brings it."""
    if not _help_lists(option):
        pytest.skip(f"{option} is a 1.0.0 option (SPEC-TECH-001 3.6, 9.3 item 3); it arrives at {when}")
    rc1, out1, err1 = _cli("ssga.bwr_toy", [option])
    rc2, out2, err2 = _cli("toybwr", [option])
    assert rc1 == rc2 == 0, (err1[-800:], err2[-800:])
    assert out1 == out2 and out1
    assert [ln for ln in err1.splitlines() if ln.startswith(("model:", "error:"))] == \
           [ln for ln in err2.splitlines() if ln.startswith(("model:", "error:"))]
    if option == "--version" and hasattr(toybwr, "MODEL_VERSION"):
        assert toybwr.MODEL_VERSION.encode() in out1


# ---------------------------------------------------------------- input checks through the adapter (M4.3)

def test_input_error_raised_through_adapter_pickles():
    """4.1, 9.4 row ``ToyBWRInputError``, 9.6 (T-M4.3-6): an error raised by a model reached through the
    adapter is a ``ToyBWRInputError`` (so a ``ValueError``), and it survives a pickle round trip with its
    class and message, as a worker process would send it back."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip(M4_SKIP.format("M4.3"))
    with pytest.raises(b.ToyBWRInputError) as e:
        b.model().decode(np.zeros((2, 77)))
    e2 = pickle.loads(pickle.dumps(e.value))
    assert type(e2) is toybwr.ToyBWRInputError and str(e2) == str(e.value)
    assert isinstance(e2, ValueError)


@pytest.mark.parametrize("name", sorted(b.BWR_PROBLEMS))
def test_ee11_problem_evaluate_wrong_width(name):
    """E-E11 (4.3; SPEC-COMP-M4.3-CHECKS 3): ``BWR_PROBLEMS[...].evaluate(X)`` with X of the wrong width
    reaches E-E01 through ``decode``; the message is the ``decode`` message of the 240 core."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip(M4_SKIP.format("M4.3"))
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        b.BWR_PROBLEMS[name].evaluate(np.full((3, 247), 0.5))
    assert str(e.value) == "ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (3, 247)"


@pytest.mark.parametrize("name", sorted(b.BWR_PROBLEMS))
def test_ee11_problem_evaluate_nan(name):
    """E-E11: a NaN key given to ``BWR_PROBLEMS[...].evaluate`` stops in the ``decode`` context."""
    if not hasattr(toybwr, "ToyBWRInputError"):
        pytest.skip(M4_SKIP.format("M4.3"))
    X = np.full((2, 78), 0.5)
    X[1, 3] = np.nan
    with pytest.raises(toybwr.ToyBWRInputError) as e:
        b.BWR_PROBLEMS[name].evaluate(X)
    assert str(e.value).startswith("ToyBWR.decode(keys) [bwr_toy_data.json]")


def test_47_ga_side_inputs_are_accepted():
    """4.7 (GA-side rows; SPEC-COMP-M4.3-CHECKS 7): the inputs the GA side passes stay accepted. Runs on
    v0 too.

    - Harness: ``Problem.evaluate(X)`` with X (P, 78) in [0, 1], for P = 1 (also a 1D row) and P = 4.
    - CPGA and RG: ``evaluate_loading(T, E0, fresh=FR)`` through ``ssga.bwr_toy.model()`` with (1, 60)
      and (P, 60) int types, fresh exposures 0.0, repeated (type, exposure) pairs and a bool ``fresh``.
    - ``kinf_hot`` with 1D (60,) arrays.
    """
    rng = np.random.default_rng(47)
    for name, prob in sorted(b.BWR_PROBLEMS.items()):
        for X in (rng.random(78), rng.random((1, 78)), rng.random((4, 78))):
            out = prob.evaluate(X)
            assert all(np.all(np.isfinite(np.asarray(o, float))) for o in out), name
    m = b.model()
    T = np.zeros((3, m.n_pos), dtype=int)
    T[:, ::2] = 1
    E0 = np.where(np.arange(m.n_pos) % 3 == 0, 0.0, 20.0) * np.ones((3, 1))
    FR = E0 == 0.0
    r = m.evaluate_loading(T, E0, fresh=FR)
    assert r["L_efpd"].shape == (3,) and np.all(np.isfinite(r["L_efpd"]))
    r1 = m.evaluate_loading(T[:1], E0[:1], fresh=FR[:1])
    assert r1["L_efpd"].shape == (1,) and np.isclose(r1["L_efpd"][0], r["L_efpd"][0], rtol=1e-12, atol=0)
    assert m.kinf_hot(T[0], E0[0]).shape == (m.n_pos,)


# ---------------------------------------------------------------- version stamp through the adapter (M4.4)

STAMP_SKIP = ("the version stamp arrives at M4.4 (SPEC-TECH-001 5.2, 9.3 item 3; "
              "SPEC-COMP-M4.4-STAMP 8, commit {})")


def test_52_identifier_table_through_both_names():
    """5.2 table "What each name reports" (SPEC-COMP-M4.4-STAMP 3.5): ``toybwr.ToyBWR()``,
    ``ssga.bwr_toy.ToyBWR()``, ``ssga.bwr_toy.model()`` and ``ToyBWR(ssga.bwr_toy.DATA_PATH)`` give the
    same ``data_sha256``, ``version`` and ``data_is_released`` (True); ``data_path`` is the file in
    ``toybwr/data/`` for the first two and in ``ssga/data/`` for the last two."""
    if not hasattr(toybwr, "MODEL_VERSION"):
        pytest.skip(STAMP_SKIP.format(1))
    built = {"toybwr.ToyBWR()": toybwr.ToyBWR(), "ssga.bwr_toy.ToyBWR()": b.ToyBWR(),
             "ssga.bwr_toy.model()": b.model(), "ToyBWR(ssga.bwr_toy.DATA_PATH)": toybwr.ToyBWR(b.DATA_PATH)}
    ref = built["toybwr.ToyBWR()"]
    assert ref.data_is_released is True
    for label, m in built.items():
        assert (m.data_sha256, m.version, m.data_is_released) == (ref.data_sha256, ref.version, True), label
    tdir, sdir = os.path.join(ROOT, "toybwr", "data"), os.path.join(ROOT, "ssga", "data")
    for label, folder in (("toybwr.ToyBWR()", tdir), ("ssga.bwr_toy.ToyBWR()", tdir),
                          ("ssga.bwr_toy.model()", sdir), ("ToyBWR(ssga.bwr_toy.DATA_PATH)", sdir)):
        assert os.path.samefile(built[label].data_path, os.path.join(folder, "bwr_toy_data.json")), label


@pytest.mark.parametrize("name", DATA_NAMES)
def test_52_version_commands_agree(name):
    """5.2 CLI rows: ``python -m toybwr --version`` and ``python -m ssga.bwr_toy --version`` print the same
    identifier, equal to ``ToyBWR(<file>).version``, for each file in either folder; exit code 0."""
    if not hasattr(toybwr, "MODEL_VERSION"):
        pytest.skip(STAMP_SKIP.format(1))
    want = toybwr.ToyBWR(os.path.join(ROOT, "toybwr", "data", name)).version
    for folder in ("toybwr", "ssga"):
        path = os.path.join(ROOT, folder, "data", name)
        for module in ("toybwr", "ssga.bwr_toy"):
            rc, out, err = _cli(module, ["--version", "--data", path])
            assert rc == 0 and out.decode() == want + "\n", (module, folder, err[-400:])


def test_52_model_line_through_both_commands():
    """5.2 CLI row "table runs of either command": ``model: <identifier>`` on standard error, the same
    through both commands, and nothing of it on standard output."""
    if not hasattr(toybwr, "MODEL_VERSION"):
        pytest.skip(STAMP_SKIP.format(1))
    want = f"model: {b.model().version}"
    for module in ("toybwr", "ssga.bwr_toy"):
        rc, out, err = _cli(module, ["--random", "2", "--seed", "0"])
        assert rc == 0 and [ln for ln in err.splitlines() if ln.startswith("model:")] == [want], module
        assert b"model:" not in out


def test_row_problem_model_version():
    """5.7, SPEC-COMP-M4.4-STAMP 6.2 and 6.3 item 5: each BWR ``Problem`` has ``model_version`` equal to
    ``ssga.bwr_toy.model().version``, as an instance attribute (not a dataclass field, so ``repr``,
    ``==`` and the field list are unchanged, and it survives a pickle); T1 to T4 have no such
    attribute."""
    if getattr(b.BWR_PROBLEMS["BWR-cost"], "model_version", None) is None:
        pytest.skip(STAMP_SKIP.format(3))
    import dataclasses
    for name, p in b.BWR_PROBLEMS.items():
        assert p.model_version == b.model().version, name
        assert "model_version" in vars(p)
        if dataclasses.is_dataclass(p):
            assert "model_version" not in {f.name for f in dataclasses.fields(p)}
            assert "model_version" not in repr(p)
        assert pickle.loads(pickle.dumps(p)).model_version == p.model_version
    for name in ("T1", "T2", "T3", "T4"):
        assert not hasattr(ssga.problems.PROBLEMS[name], "model_version"), name


# ---------------------------------------------------------------- lock reader, GA side (M4.4 commit 4)

def _lock():
    """The GA-side lock module, or skip (naming M4.4 commit 4) while it has no ``_baseline_tag``.

    ``tests/`` is put on ``sys.path`` once, not on every call (F-0302 item 5)."""
    tests_dir = os.path.join(ROOT, "tests")
    if tests_dir not in sys.path:
        sys.path.insert(0, tests_dir)
    import test_bwr_toy_regression as lock
    if not hasattr(lock, "_baseline_tag"):
        pytest.skip(STAMP_SKIP.format(4) + ": baseline selection and F-0266 in the lock")
    return lock


def _fake_baseline(folder, v):
    """Create empty ``bwr_toy_regression_baseline_<v>.npz`` and ``.json`` in ``folder``."""
    for ext in (".npz", ".json"):
        open(os.path.join(str(folder), f"bwr_toy_regression_baseline_{v}{ext}"), "w").close()


@pytest.mark.parametrize("v, files, tag", [(None, [], "v0"), ("1.0.0", [], "v0"), ("1.3.0", [], "v0"),
                                           ("1.0.0", ["1.0.0"], "1.0.0"),
                                           ("2.0.0-dev.1", ["2.0.0-dev.1"], "2.0.0-dev.1")])
def test_lock_baseline_tag(tmp_path, v, files, tag):
    """7.6, SPEC-COMP-M4.4-STAMP 7.1 and 7.2: the GA-side reader's copy of ``_baseline_tag`` gives the
    same tags as the rule (the model-side copy is tested in ``toybwr/tests/test_version.py``)."""
    lock = _lock()
    for f in files:
        _fake_baseline(tmp_path, f)
    assert lock._baseline_tag(v, str(tmp_path)) == tag


@pytest.mark.parametrize("v", ["2.5.0", "3.0.0"])
def test_lock_baseline_tag_fails_without_file(tmp_path, v):
    """SPEC-COMP-M4.4-STAMP 7.1 step 5, GA-side copy: the exact failure message, no fallback to v0."""
    lock = _lock()
    with pytest.raises(LookupError) as e:   # the built reader raises LookupError (d1c39b0)
        lock._baseline_tag(v, str(tmp_path))
    assert (f"no regression baseline for model version {v}: toybwr/tests/data/ has no "
            f"bwr_toy_regression_baseline_{v}.npz and .json; the full repository, with the GA code, makes "
            f"them with its baseline generator") in str(e.value)


def test_lock_running_version_uses_v0_at_1_x():
    """7.6: the GA-side reader, given ``ssga.bwr_toy.MODEL_VERSION`` and the committed data folder,
    selects ``v0`` at 1.x."""
    lock = _lock()
    v = getattr(b, "MODEL_VERSION", None)
    if v is not None and int(v.split(".")[0]) != 1:
        pytest.skip("at 2.x the tag is the version's own baseline")
    assert lock._baseline_tag(v, os.path.join(ROOT, "toybwr", "tests", "data")) == "v0"


#: The commit of B0 (SPEC-TECH-001 7.3), and a commit that is not it.
_B0 = "2de313f9fd1ecc6d00c83d6e9f746afc47066b52"
_OTHER = "0123456789abcdef0123456789abcdef01234567"


@pytest.mark.parametrize("tag, meta, v, names", [
    ("v0", {"commit": _B0}, "1.0.0", None),
    ("v0", {"commit": _OTHER}, "1.0.0", (_OTHER, _B0)),
    ("v0", {}, "1.0.0", ("None", _B0)),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.1+data.0123456789ab", "model_version": "2.0.0-dev.1"},
     "2.0.0-dev.1", None),
    ("2.0.0-dev.1", {"model_version": "2.0.0-dev.1"}, "2.0.0-dev.1", None),
    # identifier only, no model_version (F-0296 item 4; the model-side copy has this case)
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.1+data.0123456789ab"}, "2.0.0-dev.1", None),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.2+data.0123456789ab", "model_version": "2.0.0-dev.2"},
     "2.0.0-dev.1", ("bwr-toy-2.0.0-dev.2+data.0123456789ab", "2.0.0-dev.1")),
    ("2.0.0-dev.1", {"identifier": "bwr-toy-2.0.0-dev.10+data.0123456789ab", "model_version": "2.0.0-dev.10"},
     "2.0.0-dev.1", ("2.0.0-dev.10", "2.0.0-dev.1")),
    ("2.0.0", {"identifier": "bwr-toy-2.0.0-dev.3+data.0123456789ab", "model_version": "2.0.0-dev.3"},
     "2.0.0", ("2.0.0-dev.3", "2.0.0")),
])
def test_lock_metadata_check_names_both(tag, meta, v, names):
    """7.6, SPEC-COMP-M4.4-STAMP 7.1 and 7.2 (F-0289 item 2), GA-side reader: ``_metadata_mismatch``
    returns None when the baseline belongs to the running version, and otherwise a message naming both
    the baseline's value and the running one: a ``_v0`` with another commit (or none), and a step
    baseline of another version. The model-side copy has the same cases in
    ``toybwr/tests/test_version.py::test_metadata_check_names_both``."""
    lock = _lock()
    msg = lock._metadata_mismatch(tag, meta, v)
    if names is None:
        assert msg is None, msg
    else:
        assert isinstance(msg, str) and msg
        for s in names:
            assert s in msg, (s, msg)


@pytest.mark.parametrize("a, c, want", [
    ([1.0, 2.0], [1.0, 2.0], 0.0),                 # equal finite
    ([np.inf, 1.0], [np.inf, 1.0], 0.0),           # equal +inf
    ([-np.inf, 1.0], [-np.inf, 1.0], 0.0),         # equal -inf
    ([np.inf, 1.0], [-np.inf, 1.0], np.inf),       # opposite infinities
    ([np.inf, 1.0], [5.0, 1.0], np.inf),           # infinity against finite
    ([1.0, 2.0], [1.0, 2.5], 0.5),                 # an ordinary difference
    ([np.nan, 1.0], [np.nan, 1.0], 0.0),           # NaN on both sides: equal (kept, v1.1)
    ([np.nan, 1.0], [3.0, 1.0], np.inf),           # NaN on one side: fails (kept, v1.1)
])
def test_lock_comparison_f0266(a, c, want):
    """F-0266 (SPEC-COMP-M4.4-STAMP v1.1 7.3 item 2): the lock's comparison helper ``largest_difference``
    gives 0 for equal values, equal infinities of either sign included, and an infinite difference for
    opposite infinities and for an infinity against a finite value. The two NaN cases that F-0266 keeps
    (F-0281 item 4): NaN on both sides counts as equal (0), NaN on one side fails (infinite)."""
    lock = _lock()
    d, _ = lock.largest_difference(np.array(a), np.array(c))
    assert d == want


@pytest.mark.parametrize("key, base, new", [
    ("n_solve_unconverged", [0, 0, 0], [0, 1, 0]),
    ("search_converged", [[True, True], [True, True]], [[True, True], [True, False]]),
])
def test_lock_diagnostic_keys_are_exact(key, base, new):
    """F-0304 (a) (the Team Lead's D-0023 ruling; SPEC-TECH-001 7.4 from v7.8), GA-side reader: the
    1.0.0 diagnostics ``n_solve_unconverged`` (a count) and ``search_converged`` (a flag) have a lock
    tolerance, and it is exact (0), like ``n_fresh``. So ``tolerance`` no longer raises KeyError on a
    baseline made from 1.0.0 or later, equal arrays pass, and a change of one count or one flag fails."""
    lock = _lock()
    info = {"kind": "result"}
    assert lock.tolerance(info, "c240_base", key) == 0
    b0, n0 = np.array(base), np.array(new)
    assert lock.largest_difference(b0, b0)[0] == 0
    d, idx = lock.largest_difference(b0, n0)
    assert d > lock.tolerance(info, "c240_base", key) and idx == 1


def test_lock_cites_no_v5():
    """F-0266 item 1 (SPEC-COMP-M4.4-STAMP 7.3): neither lock reader cites "SPEC-TECH-001 v5"; both cite
    7.3, 7.4 and 7.6. F-0296 item 4: the generator ``tests/make_bwr_regression_baseline.py``, which the
    lock imports and which held the "v5" citations F-0289 item 6 found, is read too, for the "v5"
    string only."""
    _lock()
    for path in (os.path.join(ROOT, "tests", "test_bwr_toy_regression.py"),
                 os.path.join(ROOT, "toybwr", "tests", "test_regression.py")):
        with open(path, encoding="utf-8") as f:
            text = f.read()
        assert "SPEC-TECH-001 v5" not in text, path
        assert "7.6" in text, path
    gen = os.path.join(ROOT, "tests", "make_bwr_regression_baseline.py")
    with open(gen, encoding="utf-8") as f:
        assert "SPEC-TECH-001 v5" not in f.read(), gen
