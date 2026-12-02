---
id: K5-build-details
type: build-note
author_role: engineer
milestone: M4.4
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 (v7.5: 3, 4, 5, 7.6), SPEC-COMP-M4.3-CHECKS, SPEC-COMP-M4.4-STAMP (v1.1), F-0266, F-0281, D-0020, Liaison note of D-0020 on STAMP 4.1]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---

# Build note K5: details the Test Engineer's open tests assumed, as built

Branch `toybwr-hardening` in `/home/user/ga-team`. Commits: `c71a8e9` (T-M4.3-5, checks), `d1c39b0` (T-M4.4-5, STAMP), `bb20f51` (T-M4.4-13, saved GA results). The lock `tests/test_bwr_toy_regression.py` passes against B0 at each commit (19 passed).

## 1. The seam and its call sites

- `ToyBWR._solve(which, kin, phi0=None, tol=1e-6, *, rows=None)` returns `(keff, phi)`. `which` is `"hot"` (`Ainv_hot`, `beta_hot`) or `"cold"` (`Ainv_cold`, `beta_cold`).
- At each call it looks up `toybwr.model._SOLVERS[self._solver]`. `self._solver` is set from the module constant `_SOLVER = "cheb-v0"` in `__init__`. An unknown name raises `ValueError` that lists the known names.
- The four call sites of the GA path go through `self._solve`: the Haling shape (`haling_shape`), the state solve (`state_solve`), the critical rod search (`critical_search`, with `rows=`) and the cold stuck-rod solve. `power_iteration` and `solve_core` (public) check their inputs and call the unchecked `_power_iteration`; they do not go through the seam.
- A call-site test can count calls by wrapping `ToyBWR._solve` (monkeypatch on the class or the instance), or by replacing the `_SOLVERS` entry the instance names.

## 2. The `_SOLVERS` form (Liaison's question on STAMP 4.1)

- I used the STAMP 4.1 form: `_SOLVERS = {"cheb-v0": _cheb_v0}`, with `_cheb_v0(Ainv, kinf, phi0, tol, beta, max_iter=_SEAM_MAX_ITER) -> (keff, phi, at_cap)`. `_SEAM_MAX_ITER = 5000`. `at_cap` is a bool (P,) array, True for the rows that stopped at the cap.
- `_solve` adds `at_cap` to the evaluation's cap counter (`np.add.at` on the rows given). `_finish_diagnostics(keff, keff_rod, cap_count)` turns the counter into `n_solve_unconverged`.
- **max_iter = 1 lever:** with `_SOLVERS["cap1"] = functools.partial(_SOLVERS["cheb-v0"], max_iter=1)` and `m._solver = "cap1"`, `m.evaluate_patterns(np.stack([m.reference_pattern] * 3))` on the 240 core runs to the end without an exception. It returns `n_solve_unconverged = [126, 126, 126]`, finite `keff`, and `model_version = bwr-toy-1.0.0+data.45cbb63666ac`.

## 3. `cli_reference` with one row

- `python -m toybwr --reference [--data PATH]` evaluates `m.reference_pattern[None, :]`, a batch of one row. The table has one row, labelled `0`.
- `--keys`, `--random` and `--reference` are a mutually exclusive group. A data file with no `reference_pattern` gives `ToyBWRInputError("<data file base name> has no reference_pattern")`, exit 2.

## 4. The `model:` line on standard error

- After the evaluation and before the table, the CLI prints `model: <identifier>` to standard error. The identifier is `r["model_version"]` from that evaluation. The table goes to standard output, so standard output is unchanged apart from the row count.
- `python -m toybwr --version [--data PATH]` prints `m.version` to standard output and exits 0.

## 5. The first line of `--allow-mixed-models`

- `benchmarks/analyze.py` writes this as the first line of `results.md`, followed by one blank line, then `# Benchmark results`:
  `Warning: results combine more than one model version (--allow-mixed-models): T1: <id1> (<n1> runs), <id2> (<n2> runs)`
- Mixed problems are listed in sorted order, separated by `; `. Identifiers come in the order they first appear in the raw rows. Problems with one value are not named.
- Without the option, each mixed problem gets one line on standard error, `error: results for <problem> come from more than one model version: <id1> (<n1> runs), <id2> (<n2> runs); analyse them separately, or pass --allow-mixed-models to combine them`. Then the script exits with code 2 before it writes anything.
- The per-problem line `Model version: <id> (<n> runs)` goes between `## <problem>` and the table, with one blank line after it. It is written only when the problem's values are not all "not recorded". `model_versions.json` is always written.

## 6. The `_baseline_tag` failures

- Both readers have their own copy of `_baseline_tag(model_version, data_dir)`, with the STAMP 7.1 rule. For a version that is not MAJOR 1 and has no own pair, the reader raises `LookupError` with the exact 7.6 message: `no regression baseline for model version <v>: generate toybwr/tests/data/bwr_toy_regression_baseline_<v>.npz and .json with tests/make_bwr_regression_baseline.py (SPEC-TECH-001 7.6)`.
- **GA side** (`tests/test_bwr_toy_regression.py`): it reads `MODEL_VERSION` through `gen.import_model(REPO)` at import. A `LookupError` (or `GeneratorError`) is stored, not raised. The `meta` fixture then calls `pytest.fail(<message>, pytrace=False)`, so every lock test fails with the message. When `BWR_REGRESSION_BASELINE` is set, no tag is chosen and no metadata check is made.
- **Model side** (`toybwr/tests/test_regression.py`): `TAG = _baseline_tag(...)` runs at import, so a `LookupError` is an error when pytest collects the module.
- **Metadata check** (`_metadata_mismatch(tag, meta, model_version)`): for `v0`, `meta["commit"]` must be `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`. For any other tag, `meta["identifier"]` (or `meta["model_version"]`) must start with `bwr-toy-<v>+data.`, or `meta["model_version"]` must equal `<v>`. On a mismatch the GA side calls `pytest.fail` in `meta`, and the model side fails `test_baseline_metadata_matches_version`.
- F-0266 is folded into `largest_difference` on the GA side: equal values (equal infinities of the same sign included) and NaN on both sides give 0. NaN on one side only, opposite infinities, and an infinity against a finite value give `inf`.

## 7. The E-E03 to E-E07 form

- Every evaluation-time message has the form `ToyBWR.<method>(<argument>) [<data file base name>]: <what> must be <rule>; got <value>` (D-0020 ruling on F-0281 item 2). Examples:
  - `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: pat must have shape (P, 60) or (60,); got (2, 61)`
  - `ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposures must be >= 0 GWd/t; got -1 at loading 0, position 0`
- The context comes from `ToyBWR._ctx(call)`. `_ctx` returns `f"ToyBWR.{call} [{self._data_name}]"`, and `_data_name` is `os.path.basename(path)`. Values are printed with numpy scalars unwrapped (`-1`, not `np.float64(-1.0)`).

## 8. Test state (at `cc2d5bc`, then at `500046e`)

- `toybwr/tests`: 367 passed, 2 skipped, 1 failed: `test_physics.py::test_v13b_seam_fast_subset[c764]` (F-0286 item 1).
- `tests` (lock excluded from this count): 1 failed, `test_saved_results_stamp.py::test_rb_job_stamps_bwr_row_only`, with `KeyError: 'BWR-cost'` (F-0286 item 2). `test_toybwr_suite.py` fails as a consequence of the `toybwr/tests` failure.
- With `ssga.bwr_toy.register()` called before the test, `tests/test_saved_results_stamp.py` gives 8 passed. The Test Engineer added the call in `9f31095`.
- At `500046e` (after the Test Engineer's `9f31095` and `500046e`): lock 19 passed; `toybwr/tests` 367 passed, 2 skipped, 1 failed (F-0286 item 1); `tests` 186 passed, 1 failed (`test_toybwr_suite.py`, because of F-0286 item 1).
