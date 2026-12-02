#!/usr/bin/env python3
"""Generate the regression baseline of the toy BWR model (SPEC-TECH-001 7.1 to 7.3 and 7.6; v7.5).

What it does
    Evaluates every regression case of SPEC-TECH-001 7.1 through the public names that exist on main
    before any hardening change, and writes two files into ``--out``:

    * ``bwr_toy_regression_baseline_<tag>.npz``: one array per output, named ``<case>/<key>``
      (section 7.3). Inputs that the cases are built from are stored under ``inputs/<name>``, so a
      reader can also confirm that the loadings themselves have not changed.
    * ``bwr_toy_regression_baseline_<tag>.json``: the metadata of section 7.3 (commit, date, Python,
      numpy, scipy, platform, ``MODEL_VERSION``, data hashes per section 5.3, seeds, case list) and
      the command-line text of ``python -m ssga.bwr_toy --random 5 --seed 0`` for each core.

Names it uses (and nothing else from the model)
    ``ssga.bwr_toy.ToyBWR``, ``ssga.bwr_toy.DATA_PATH``, ``ssga.bwr_toy.BWR_PROBLEMS`` and the
    command ``python -m ssga.bwr_toy``. It also calls the public methods and attributes of
    ``ToyBWR`` (``decode``, ``reference_keys``, ``evaluate_patterns``, ``evaluate_loading``,
    ``reference_pattern``, ``cand_type``, ``cand_E0``, ``cand_fresh``, ``mask``, ``hot``, ``ctl``)
    and the module function ``solve_core``, which SPEC-TECH-001 3.1 to 3.3 freeze. The data files
    of the 560 and 764 cores are found next to ``DATA_PATH``, where they are on main and where the
    adapter keeps them after the package split (SPEC-TECH-001 9.2).

Usage
    python make_bwr_regression_baseline.py [--repo DIR] [--out DIR] [--tag TAG] [--decision TEXT]
                                           [--commit HASH]

    ``--repo`` is the checkout (or ``git archive`` export) whose ``ssga`` package is evaluated; the
    default is the parent of this script's folder, which is the repository root once the script is
    at ``tests/make_bwr_regression_baseline.py``. ``--out`` defaults to ``<repo>/toybwr/tests/data``.

Baselines per model version (SPEC-TECH-001 7.3 and 7.6, v7.5; fixed for F-0155)
    * **File tag.** ``v0`` when the module has no ``MODEL_VERSION`` (B0, from main). Otherwise the
      tag is ``MODEL_VERSION`` itself, for example ``2.0.0-dev.1`` or ``2.0.0``, so that each step's
      baseline has its own file and a second step cannot overwrite the first.
    * **No default 1.x baseline.** 1.0.0 uses ``_v0`` (7.6), and a 1.x baseline exists only under
      7.3 (b). So the script refuses a plain ``1.x.y`` ``MODEL_VERSION`` unless ``--tag`` is given.
    * **Identifier and decision.** For every tag other than ``v0`` the metadata records
      ``identifier`` (``ToyBWR(DATA_PATH).version`` when the class has that attribute, else None)
      and ``decision`` (the required ``--decision`` text, for example the ``log/decisions.md`` entry
      that approved the step). B0's metadata has neither field, as 7.3 lists it.
    * **Commit.** ``git rev-parse HEAD`` is used only when ``git rev-parse --show-toplevel`` of
      ``--repo`` is ``--repo`` itself. This works in a git worktree (where ``.git`` is a file) and
      still keeps an export inside the workspace from taking the workspace repository's commit; the
      export's ``COMMIT.txt`` is used instead.

Assumptions
    * BLAS threads: unless the caller has set them, the script sets ``OMP_NUM_THREADS``,
      ``OPENBLAS_NUM_THREADS`` and ``MKL_NUM_THREADS`` to 1 before numpy is imported, so a baseline is
      made the way the timing rules of SPEC-TECH-001 11.1 run the model. The metadata records the
      variables and the thread count OpenBLAS reports.
    * **No bytecode in the export (F-0184).** ``import_model`` sets ``sys.dont_write_bytecode`` before
      it imports ``ssga``, and ``run_cli`` starts each child with ``PYTHONDONTWRITEBYTECODE=1``, so a
      plain run leaves no ``__pycache__`` in ``--repo`` (an export holds only the commit's files).
    * ``--reverse-batch`` is for the noise-floor study (CALC-003) only: it evaluates every batch in
      reversed loading order and puts the outputs back in the forward order. A baseline is never made
      with it; the metadata records the order.

Errors
    Exits with status 2 and a message on standard error when the repository has no ``ssga`` package,
    a result key of SPEC-TECH-001 3.4 is missing, the command line fails, the tag would be a plain
    1.x baseline without ``--tag``, or a tag other than ``v0`` has no ``--decision``.
"""
import os

# Pin BLAS threads before numpy is imported (see Assumptions). setdefault keeps a caller's choice,
# which CALC-003 uses to run with 4 threads.
_THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS")
for _v in _THREAD_VARS:
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import datetime  # noqa: E402
import glob  # noqa: E402
import hashlib  # noqa: E402
import importlib  # noqa: E402
import json  # noqa: E402
import platform  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402

import numpy as np  # noqa: E402

#: Result keys of SPEC-TECH-001 3.4 that every evaluation case must return (7.2).
RESULT_KEYS = ("keff", "keff_rod", "rod_x", "L_efpd", "shortfall", "pbpr", "rpf_max", "sdm", "R", "k_stuck",
               "cost", "n_fresh", "violations", "cv", "p_haling", "rpf_boc", "rpf_states", "n_lim",
               "E_states", "E_target")
#: Result keys that are not stored (7.2: the new ``model_version`` key is excluded).
EXCLUDED_KEYS = ("model_version",)
#: Keys whose first axis is not the loading axis.
SCALAR_KEYS = ("n_lim",)

#: The three cores of SPEC-TECH-001 7.1: label, data file, loading seed, number of random loadings,
#: solve_core seed.
CORES = (
    ("c240", "bwr_toy_data.json", 1240, 20, 2240),
    ("c560", "bwr_toy_data_560.json", 1560, 10, 2560),
    ("c764", "bwr_toy_data_764.json", 1764, 10, 2764),
)
#: Control variants on the 240 core (7.1): case suffix, ctl field, value.
CTL_VARIANTS = (
    ("mode_sequence", "mode", "sequence"),
    ("rank_power", "rank_by", "power"),
    ("rank_kinf", "rank_by", "kinf"),
    ("rods_off", "enabled", False),
    ("pc_off", "pc", False),
)
N_SOLVE_MAPS = 5
SOLVE_KINF_RANGE = (0.95, 1.20)
CLI_ARGS = ("--random", "5", "--seed", "0")
PROBLEM_NAMES = ("BWR-cost", "BWR-margin")
PROBLEM_OUTPUTS = ("c", "s", "cv")


class GeneratorError(RuntimeError):
    """Raised when the baseline cannot be produced as SPEC-TECH-001 7.1 and 7.2 require."""


def canonical_data_sha256(path):
    """Return the canonical data hash of SPEC-TECH-001 5.3 for one data file.

    Args:
        path: path of a JSON data file.

    Returns:
        64-character hex SHA-256 of the canonical JSON of the file with the top-level ``about`` key
        removed (``sort_keys=True``, separators ``(",", ":")``, ``ensure_ascii=True``,
        ``allow_nan=False``), encoded as UTF-8.

    Raises:
        OSError, ValueError: if the file cannot be read or is not valid JSON, or holds NaN.
    """
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    d.pop("about", None)
    text = json.dumps(d, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def file_sha256(path):
    """Return the SHA-256 of a file's bytes (for information; the lock uses the canonical hash)."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def import_model(repo):
    """Import ``ssga.bwr_toy`` from the checkout at ``repo``.

    Args:
        repo: path of a repository checkout or export that holds the ``ssga`` package.

    Returns:
        The imported module ``ssga.bwr_toy``.

    Raises:
        GeneratorError: if ``repo`` has no ``ssga`` package, or another ``ssga`` was already imported
            from a different place.

    Side effect: sets ``sys.dont_write_bytecode`` to True for the rest of the process (F-0184).
    """
    repo = os.path.abspath(repo)
    if not os.path.isfile(os.path.join(repo, "ssga", "bwr_toy.py")):
        raise GeneratorError(f"{repo} has no ssga/bwr_toy.py")
    if repo not in sys.path:
        sys.path.insert(0, repo)
    # Never write bytecode into the checkout or export being read (F-0184): an export must hold only
    # the commit's files (COMMIT.txt). This holds for every later import in this process too.
    sys.dont_write_bytecode = True
    bt = importlib.import_module("ssga.bwr_toy")
    where = os.path.dirname(os.path.dirname(os.path.abspath(bt.__file__)))
    if os.path.realpath(where) != os.path.realpath(repo):
        raise GeneratorError(f"ssga was imported from {where}, not from {repo}")
    return bt


def core_paths(bt):
    """Return {core label: absolute data-file path}, with every file next to ``bt.DATA_PATH``."""
    folder = os.path.dirname(bt.DATA_PATH)
    return {label: os.path.join(folder, name) for label, name, *_ in CORES}


def _evaluate_batch(fn, inputs, reverse):
    """Evaluate one batch, optionally in reversed loading order, and return outputs in forward order.

    Args:
        fn: callable taking the batch inputs (each with the loading axis first) and returning a dict.
        inputs: tuple of arrays, loading axis first.
        reverse: if True, the batch is evaluated with the loading order reversed (CALC-003 only).

    Returns:
        The result dict with every per-loading array in the forward loading order.
    """
    if not reverse:
        return fn(*inputs)
    r = fn(*[a[::-1] for a in inputs])
    out = {}
    for k, v in r.items():
        if v is None or k in SCALAR_KEYS or np.ndim(v) == 0:
            out[k] = v
        else:
            out[k] = np.ascontiguousarray(np.asarray(v)[::-1])
    return out


def _store_result(arrays, cases, case, r, description, core, n):
    """Copy one result dict into ``arrays`` under ``<case>/<key>`` and describe the case.

    Raises:
        GeneratorError: if a key of SPEC-TECH-001 3.4 is missing from the result.
    """
    missing = [k for k in RESULT_KEYS if k not in r]
    if missing:
        raise GeneratorError(f"case {case}: result lacks keys {missing} (SPEC-TECH-001 3.4)")
    keys, none_keys = [], []
    for k, v in r.items():
        if k in EXCLUDED_KEYS:
            continue
        if v is None:
            none_keys.append(k)   # e.g. p_haling when rank_by is not "haling"
            continue
        arrays[f"{case}/{k}"] = np.asarray(v)
        keys.append(k)
    cases[case] = dict(description=description, core=core, n_loadings=n, kind="result",
                       keys=sorted(keys), none_keys=sorted(none_keys))


def compute_cases(bt, reverse=False):
    """Evaluate every case of SPEC-TECH-001 7.1.

    Args:
        bt: the module ``ssga.bwr_toy`` (from ``import_model``).
        reverse: evaluate each batch in reversed loading order (CALC-003 only).

    Returns:
        ``(arrays, cases, seeds)``: arrays is {"<case>/<key>" or "inputs/<name>": ndarray}; cases is
        {case: description dict}; seeds records every seed and how it is used.
    """
    arrays, cases, seeds = {}, {}, {}
    paths = core_paths(bt)

    # 1. Each core: reference loading first, then the seeded random-key loadings, as one batch.
    for label, name, seed, n_rand, _ in CORES:
        m = bt.ToyBWR(paths[label])
        keys = np.random.default_rng(seed).random((n_rand, m.n_cand))
        pat = np.vstack([m.reference_pattern[None, :], m.decode(keys)])
        arrays[f"inputs/{label}_patterns"] = pat
        seeds[f"{label}_loadings"] = dict(seed=seed, expr=f"np.random.default_rng({seed}).random(({n_rand}, {m.n_cand}))",
                                          use="decoded with ToyBWR.decode; batch = reference pattern, then these")
        r = _evaluate_batch(m.evaluate_patterns, (pat,), reverse)
        _store_result(arrays, cases, f"{label}_base", r,
                      f"{name}: reference pattern + {n_rand} random-key loadings, shipped control settings",
                      label, len(pat))

    # 2. Control variants on the 240 core, the same 21 loadings; a fresh model per variant so that
    #    no setting leaks between cases.
    pat240 = arrays["inputs/c240_patterns"]
    for suffix, field, value in CTL_VARIANTS:
        m = bt.ToyBWR(paths["c240"])
        m.ctl[field] = value
        r = _evaluate_batch(m.evaluate_patterns, (pat240,), reverse)
        _store_result(arrays, cases, f"c240_{suffix}", r,
                      f"240 core, same 21 loadings as c240_base, ctl[{field!r}] = {value!r}", "c240", len(pat240))

    # 3. evaluate_loading on the 240 reference loading with `fresh` given (cost and n_fresh from fresh).
    m = bt.ToyBWR(paths["c240"])
    ref = m.reference_pattern[None, :]
    r = m.evaluate_loading(m.cand_type[ref], m.cand_E0[ref], fresh=m.cand_fresh[ref])
    _store_result(arrays, cases, "c240_fresh_given", r,
                  "240 core, evaluate_loading(t, E0, fresh=...) on the reference loading", "c240", 1)

    # 4. solve_core on 5 seeded k-inf maps per core, one 2D call per map (scalar k-eff per map).
    for label, name, _, _, sseed in CORES:
        m = bt.ToyBWR(paths[label])
        rng = np.random.default_rng(sseed)
        maps = rng.uniform(SOLVE_KINF_RANGE[0], SOLVE_KINF_RANGE[1], size=(N_SOLVE_MAPS,) + m.mask.shape)
        maps[:, ~m.mask] = np.nan
        arrays[f"inputs/{label}_solve_core_kinf"] = maps
        seeds[f"{label}_solve_core"] = dict(
            seed=sseed, expr=f"np.random.default_rng({sseed}).uniform(0.95, 1.20, size=({N_SOLVE_MAPS},) + mask.shape)",
            use="NaN outside the fuel mask; solve_core(map, model.hot) once per map")
        order = range(N_SOLVE_MAPS - 1, -1, -1) if reverse else range(N_SOLVE_MAPS)
        res = {}
        for i in order:
            res[i] = bt.solve_core(maps[i], m.hot)
        case = f"{label}_solve_core"
        arrays[f"{case}/keff"] = np.array([float(res[i][0]) for i in range(N_SOLVE_MAPS)])
        arrays[f"{case}/flux_map"] = np.stack([res[i][1] for i in range(N_SOLVE_MAPS)])
        arrays[f"{case}/power_map"] = np.stack([res[i][2] for i in range(N_SOLVE_MAPS)])
        cases[case] = dict(description=f"{name}: solve_core on {N_SOLVE_MAPS} seeded k-inf maps, params = model.hot",
                           core=label, n_loadings=N_SOLVE_MAPS, kind="solve_core",
                           keys=["flux_map", "keff", "power_map"], none_keys=[])

    # 5. BWR-cost and BWR-margin (c, s, cv) for the 21 base-core key vectors (reference keys first).
    m = bt.ToyBWR(paths["c240"])
    X = np.vstack([m.reference_keys()[None, :], np.random.default_rng(1240).random((20, m.n_cand))])
    arrays["inputs/problem_keys"] = X
    seeds["problem_keys"] = dict(seed=1240, use="reference_keys() then np.random.default_rng(1240).random((20, 78))")
    for pname in PROBLEM_NAMES:
        prob = bt.BWR_PROBLEMS[pname]

        def fn(x, prob=prob):
            return dict(zip(PROBLEM_OUTPUTS, prob.evaluate(x)))
        r = _evaluate_batch(fn, (X,), reverse)
        case = f"problem_{pname}"
        for k in PROBLEM_OUTPUTS:
            arrays[f"{case}/{k}"] = np.asarray(r[k])
        cases[case] = dict(description=f"BWR_PROBLEMS[{pname!r}].evaluate on the 21 base-core key vectors",
                           core="c240", n_loadings=len(X), kind="problem", keys=list(PROBLEM_OUTPUTS), none_keys=[])
    return arrays, cases, seeds


def run_cli(repo, bt):
    """Run ``python -m ssga.bwr_toy --random 5 --seed 0 --data <file>`` for each core.

    Returns:
        {core label: {"argv": list, "returncode": int, "stdout": str}}. The ``--data`` value is
        recorded as the file's base name, since the folder differs between checkouts.

    Raises:
        GeneratorError: if a run exits with a non-zero status.
    """
    env = dict(os.environ)
    env["PYTHONDONTWRITEBYTECODE"] = "1"     # the child must not write __pycache__ into the export (F-0184)
    env["PYTHONPATH"] = os.path.abspath(repo) + (os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else "")
    out = {}
    for label, path in core_paths(bt).items():
        argv = [sys.executable, "-m", "ssga.bwr_toy", *CLI_ARGS, "--data", path]
        p = subprocess.run(argv, cwd=os.path.abspath(repo), env=env, capture_output=True, text=True)
        if p.returncode != 0:
            raise GeneratorError(f"CLI for {label} exited {p.returncode}: {p.stderr.strip()}")
        out[label] = dict(argv=["python", "-m", "ssga.bwr_toy", *CLI_ARGS, "--data", os.path.basename(path)],
                          returncode=p.returncode, stdout=p.stdout)
    return out


def blas_info():
    """Return the BLAS thread settings: the environment variables and OpenBLAS's own thread count.

    The OpenBLAS count is read with ctypes from the library that numpy wheels bundle; it is None when
    that library cannot be found.
    """
    info = {v: os.environ.get(v) for v in _THREAD_VARS}
    count = None
    libdir = os.path.join(os.path.dirname(np.__file__), "..", "numpy.libs")
    for lib in glob.glob(os.path.join(libdir, "*openblas*.so*")):
        try:
            import ctypes
            handle = ctypes.CDLL(lib)
        except OSError:
            continue
        for sym in ("scipy_openblas_get_num_threads64_", "openblas_get_num_threads64_", "openblas_get_num_threads"):
            if hasattr(handle, sym):
                count = int(getattr(handle, sym)())
                break
    info["openblas_threads"] = count
    return info


def find_commit(repo, given=None):
    """Return ``(commit, source)`` for the checkout at ``repo``.

    Order: the ``--commit`` value; ``git rev-parse HEAD`` if ``repo`` is the top level of a git
    work tree (a main checkout or a worktree); the ``commit:`` line of ``COMMIT.txt`` that a
    workspace export carries (T-M3.1-1). Returns ``(None, "unknown")`` if none works.

    Why the top-level test (F-0155 item 3): an export such as ``build/prototypes/v0/`` lies inside
    the workspace repository, so plain ``git -C <export> rev-parse HEAD`` succeeds there and would
    give the workspace's commit, not the export's. Comparing ``--show-toplevel`` with ``repo`` rejects
    that case. Testing for a ``.git`` directory (the earlier rule) also rejected git worktrees, whose
    ``.git`` is a file.

    Args:
        repo: path of the checkout or export.
        given: the ``--commit`` value, or None.

    Returns:
        ``(commit hash or None, source)``, source one of ``--commit``, ``git rev-parse HEAD``,
        ``COMMIT.txt`` or ``unknown``.
    """
    if given:
        return given, "--commit"
    try:
        top = subprocess.run(["git", "-C", repo, "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                             timeout=30)
        if top.returncode == 0 and os.path.realpath(top.stdout.strip()) == os.path.realpath(repo):
            p = subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
            if p.returncode == 0:
                return p.stdout.strip(), "git rev-parse HEAD"
    except (OSError, subprocess.SubprocessError):
        pass
    txt = os.path.join(repo, "COMMIT.txt")
    if os.path.isfile(txt):
        with open(txt, encoding="utf-8") as f:
            for line in f:
                if line.startswith("commit:"):
                    return line.split(":", 1)[1].strip(), "COMMIT.txt"
    return None, "unknown"


def build_metadata(bt, repo, cases, seeds, cli, commit, commit_source, reverse):
    """Return the metadata dict of SPEC-TECH-001 7.3."""
    import scipy
    data = {}
    for label, path in core_paths(bt).items():
        data[os.path.basename(path)] = dict(core=label, sha256_canonical=canonical_data_sha256(path),
                                            sha256_bytes=file_sha256(path))
    return dict(
        spec="SPEC-TECH-001 v3 sections 7.1 to 7.3",
        generator="make_bwr_regression_baseline.py",
        commit=commit, commit_source=commit_source,
        date_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        python=platform.python_version(), numpy=np.__version__, scipy=scipy.__version__,
        platform=platform.platform(), machine=platform.machine(),
        blas=blas_info(),
        model_version=getattr(bt, "MODEL_VERSION", None),
        data_hash_rule="SPEC-TECH-001 5.3, computed by this script",
        data_files=data,
        batch_order="reversed (noise study only, not a baseline)" if reverse else "forward",
        seeds=seeds,
        tolerances_spec="SPEC-TECH-001 7.4 (the lock applies them; not stored here)",
        cases=cases,
        cli=cli,
    )


def default_tag(bt):
    """Return the default file tag: ``v0`` on main (no ``MODEL_VERSION``), else ``MODEL_VERSION``.

    SPEC-TECH-001 7.6 (v7.5) names baselines by the full version (``_v0``, ``_1.1.0``,
    ``_2.0.0-dev.N``, ``_2.0.0``). Whether a 1.x tag may be written at all is decided by
    ``check_tag``, not here.

    Args:
        bt: the model module (only its optional ``MODEL_VERSION`` is read).

    Returns:
        The tag string.
    """
    mv = getattr(bt, "MODEL_VERSION", None)
    return "v0" if not mv else str(mv)


def is_plain_1x(version):
    """Return True when ``version`` is a plain 1.x release such as ``1.0.0`` or ``1.1.0``.

    A pre-release such as ``1.1.0-dev.1`` is not plain. ``None`` (main) is not 1.x.
    """
    if not version:
        return False
    v = str(version)
    return v.split(".")[0] == "1" and "-" not in v and "+" not in v


def check_tag(bt, tag_given, decision):
    """Check that the run may write a baseline, and return the tag to use.

    Rules (SPEC-TECH-001 7.3 and 7.6, v7.5; F-0155):
      * a plain 1.x ``MODEL_VERSION`` needs an explicit ``--tag``: 1.0.0 reads ``_v0``, and a 1.x
        baseline is made only under 7.3 (b), with the Team Lead's approval;
      * every tag other than ``v0`` needs ``--decision``, which the metadata records.

    Args:
        bt: the model module.
        tag_given: the ``--tag`` value, or None.
        decision: the ``--decision`` value, or None.

    Returns:
        The tag.

    Raises:
        GeneratorError: when either rule is broken.
    """
    mv = getattr(bt, "MODEL_VERSION", None)
    if tag_given is None and is_plain_1x(mv):
        if str(mv) == "1.0.0":
            raise GeneratorError("MODEL_VERSION 1.0.0 uses the _v0 baseline (SPEC-TECH-001 7.6); no new file is "
                                 "written. A 1.x baseline is made only under 7.3 (b): pass --tag and --decision.")
        raise GeneratorError(f"MODEL_VERSION {mv} is a plain 1.x version; a 1.x baseline is made only under "
                             "SPEC-TECH-001 7.3 (b): pass --tag and --decision.")
    tag = tag_given or default_tag(bt)
    if tag != "v0" and not decision:
        raise GeneratorError(f"tag {tag!r} is not v0: pass --decision with the approving decision "
                             "(SPEC-TECH-001 7.3 (a) or (b), 7.6)")
    return tag


def model_identifier(bt):
    """Return ``ToyBWR(DATA_PATH).version`` (SPEC-TECH-001 5.1) when the class has it, else None.

    The attribute arrives at M4.4; on main and on early steps the result is None. It may be an
    instance attribute set in ``__init__``, so one model is built to read it.

    Raises:
        GeneratorError: if the model cannot be built from ``DATA_PATH``.
    """
    try:
        return getattr(bt.ToyBWR(bt.DATA_PATH), "version", None)
    except (OSError, ValueError, KeyError) as e:
        raise GeneratorError(f"cannot build ToyBWR(DATA_PATH) to read its version: {e}") from e


def main(argv=None):
    """Command-line entry point; returns the exit status (0 success, 2 failure)."""
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--repo", default=os.path.dirname(here),
                    help="checkout or export holding the ssga package (default: parent of this script's folder)")
    ap.add_argument("--out", default=None, help="output folder (default: <repo>/toybwr/tests/data)")
    ap.add_argument("--tag", default=None,
                    help="file tag (default: v0 on main, else MODEL_VERSION; a plain 1.x version needs --tag)")
    ap.add_argument("--decision", default=None,
                    help="the decision that approves this baseline (required for every tag other than v0)")
    ap.add_argument("--commit", default=None, help="commit hash to record (default: git, then COMMIT.txt)")
    ap.add_argument("--reverse-batch", action="store_true", help="CALC-003 noise study only; never for a baseline")
    ap.add_argument("--no-cli", action="store_true", help="skip the command-line cases (CALC-003 only)")
    a = ap.parse_args(argv)
    try:
        repo = os.path.abspath(a.repo)
        bt = import_model(repo)
        out = os.path.abspath(a.out or os.path.join(repo, "toybwr", "tests", "data"))
        tag = check_tag(bt, a.tag, a.decision)
        arrays, cases, seeds = compute_cases(bt, reverse=a.reverse_batch)
        cli = {} if a.no_cli else run_cli(repo, bt)
        commit, src = find_commit(repo, a.commit)
        meta = build_metadata(bt, repo, cases, seeds, cli, commit, src, a.reverse_batch)
        if tag != "v0":
            # 7.3 (a) and 7.6: a step baseline records the version identifier and cites the decision.
            # B0 (tag v0) has neither field, so a regenerated B0 keeps B0's metadata layout.
            meta["identifier"] = model_identifier(bt)
            meta["decision"] = a.decision
        meta["array_names"] = sorted(arrays)
        os.makedirs(out, exist_ok=True)
        stem = os.path.join(out, f"bwr_toy_regression_baseline_{tag}")
        np.savez(stem + ".npz", **arrays)
        with open(stem + ".json", "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=1, sort_keys=True)
            f.write("\n")
    except (GeneratorError, OSError, ValueError, KeyError) as e:
        print(f"error: {type(e).__name__}: {e}", file=sys.stderr)
        return 2
    print(f"wrote {stem}.npz ({len(arrays)} arrays) and {stem}.json ({len(cases)} cases, {len(cli)} CLI runs)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
