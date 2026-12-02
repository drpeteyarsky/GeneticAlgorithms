---
id: SPEC-COMP-M4.4-STAMP
type: component
author_role: architect
milestone: M4.4
version: 1.1
status: in-review
owner: team
inputs: ["D-0020 (the Team Lead's rulings on F-0279 and F-0281)", "findings/F-0279", "findings/F-0281", "SPEC-TECH-001 (v7.5)", "D-0019 (T-M4.4-2)", "SPEC-TECH-001 (v7.4: 2.4, 3, 4, 5, 9.2, 9.3, 7.6, 10)", "SPEC-COMP-M4.10-SPLIT (v1)", "SPEC-COMP-M4.1-LOCK (v1.1)", "findings/F-0266 (as the D-0019 assignment quotes it; the file itself was not visible to my role)", "log/decisions.md (rows 12, 13, 14, 16)", "repository /home/user/ga at commit 2de313f9 (read only): ssga/bwr_toy.py, ssga/metrics.py, ssga/algorithms.py, ssga/problems.py, benchmarks/run_benchmark.py, benchmarks/run_bwr_benchmark.py, benchmarks/analyze.py, benchmarks/run_reference_ga.py, tests/*.py"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Component note: version stamp, solver seam and diagnostics (T-M4.4-2)

## 0. Change note

**v1.1 (dispatch D-0020, 2026-12-02).** I wrote in the Team Lead's D-0020 rulings on F-0279 and F-0281. No behaviour, number or design changes; SPEC-TECH-001 v7.5 carries the same rulings.

| Section | Change | Basis |
|---|---|---|
| 4.1 | The private table of methods is named `_SOLVERS`, and the call form of its entries is fixed, so that a test can add one | F-0279, F-0281 item 3 |
| 4.4, 4.5 | The test lever for `n_solve_unconverged`: a test sets the instance's `_solver` to a method that stops after one iteration | F-0281 item 3; Team Lead's ruling (D-0020) |
| 6.3 item 1 | Population 6, not 4, with the reason | F-0281 item 1; Team Lead's ruling (D-0020) |
| 7.3 item 2 | Corrected: today NaN on both sides counts as equal and NaN on one side fails; F-0266 keeps both | F-0281 item 4; Team Lead's ruling (D-0020) |
| 9 | Items 9 and 10 added: the rebinding test at the seam commit, and the positive test of `n_solve_unconverged` | F-0279, F-0281 item 3 |

## 1. What this note is

This note tells the Engineer how to build the M4.4 items of 1.0.0 in `toybwr` and on the GA side, and tells the Test Engineer, QA Reviewer and Writer what to check and describe. The design is in SPEC-TECH-001 v7.4 sections 2.4, 3, 5 and 7.6. This note places every name, fixes the details the spec leaves open, records the two checks that 5.7 asks for, and folds in F-0266. It changes no behaviour and no number.

M4.4 builds on the package split (SPEC-COMP-M4.10-SPLIT) and the input checks of M4.3 (SPEC-COMP-M4.3-CHECKS). Everything here lands on the team branch `toybwr-hardening` and is part of 1.0.0 (5.6 step 1).

**Terms.**
- **Model version (`MODEL_VERSION`):** the code-and-physics version string, for example `"1.0.0"` (5.1).
- **Identifier:** the full version stamp of one model, `bwr-toy-<MODEL_VERSION>+data.<12 hex>[.local][.modified]` (5.1).
- **Data hash:** SHA-256 of the canonical JSON of a loaded data file without its `about` key (5.3).
- **Released data file:** a data file whose data hash is one of the values of `RELEASED_DATA_SHA256`, whatever its name or folder.
- **Solver seam:** the one private method `ToyBWR._solve` through which every eigenvalue solve of an evaluation goes (2.4).
- **Iteration cap:** the largest number of iterations one solve may make. The GA-path solves use 5000, the default of `power_iteration`.
- **Diagnostic keys:** the two result keys of F-0023 option B, `n_solve_unconverged` and `search_converged` (3.4).
- **Baseline tag:** the part of a baseline file name after `bwr_toy_regression_baseline_`, for example `v0` or `2.0.0-dev.1` (7.6).

## 2. The decisions this note carries out

1. **Decision #13.** F-0023 option B (report solves at their cap and rod searches that did not converge) and a version stamp in every saved GA result.
2. **Decision #16.** The version sequence is **1.0.0 → `2.0.0-dev.1` → 2.0.0**. There is no `2.0.0-dev.2` and no solver step. 1.0.0 and `2.0.0-dev.1` are internal; 2.0.0 is the first version GA users meet (decision #12 (2)).
3. **F-0266**, deferred to this change by the Team Lead: the lock's spec citation and its handling of equal infinities (section 7.3).

## 3. Names and places (5.2)

Every object is defined in `toybwr`. The adapter `ssga/bwr_toy.py` only re-exports; it defines none of its own (9.3).

| Place | Name | What it is |
|---|---|---|
| `toybwr/version.py` (new) | `MODEL_VERSION` | `"1.0.0"` at M4.4 |
| `toybwr/version.py` | `__version__` | `__version__ = MODEL_VERSION` (the same object) |
| `toybwr/version.py` | `RELEASED_DATA_SHA256` | a literal dict {base name: 64-hex str} for the three shipped files (3.1 below) |
| `toybwr/version.py` | `data_sha256(data)` | the canonical hash of a loaded data dict (5.3) |
| `toybwr/version.py` | `_identifier(sha, released)` (private) | builds `bwr-toy-<MODEL_VERSION>+data.<sha[:12]>` plus `.local` when not released |
| `toybwr/__init__.py` | `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256`, `data_sha256` | imported from `.version` and listed in `__all__` |
| `ssga/bwr_toy.py` (adapter, 9.3 item 3) | the same four names | `from toybwr.version import MODEL_VERSION, RELEASED_DATA_SHA256, data_sha256` and `__version__ = MODEL_VERSION` |
| `toybwr/model.py`, class `ToyBWR` | `data_path`, `data_sha256`, `data_is_released`, `version` | public attributes set in `__init__` (3.2 below) |
| `toybwr/model.py`, class `ToyBWR` | `_ctl0`, `_lim0` (private) | deep copies of `ctl` and `lim` taken at load (5.4) |
| result dict of `evaluate_loading` and `evaluate_patterns` | `model_version` | str (3.3 below) |
| `toybwr/cli.py` | `--version`, `--reference`, the `model:` line | 3.4 below |

The identity rules of 9.4 apply to every re-export: `ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`, and the same for `__version__`, `RELEASED_DATA_SHA256` and `data_sha256`. The tests of the M4.10 prototype that skip while a 1.0.0 name is missing (SPEC-COMP-M4.10-SPLIT 4.2 and 7, item 1) start to run by themselves when the name lands: at M4.4, `test_row_model_version`, `test_row_released_data_sha256`, the `data_sha256` part of `test_row_core_data_path_and_data_sha256`, `test_cli_new_options`, `test_command_line_version_imports_no_ga_module` and `test_released_hashes`. If any of them still skips after the M4.4 commits, the build is not done (9).

`import toybwr` still reads no data file and builds no model: `RELEASED_DATA_SHA256` is a literal, not computed at import (9.3).

### 3.1 `RELEASED_DATA_SHA256` at 1.0.0

1.0.0 does not change any data file, so the dict holds the hashes of the three files as they are at the B0 commit `2de313f9`. I computed them by the 5.3 rule, as a cross-check for the Engineer:

| Base name | Data hash (5.3) | First 12 hex, as in the identifier |
|---|---|---|
| `bwr_toy_data.json` | `45cbb63666ac2dfa8dfaa213f3720783686c09723f1056d770aa7106314cc8b1` | `45cbb63666ac` |
| `bwr_toy_data_560.json` | `fc2c1902f102b3c06c391e7c22d27df68888094b851a74d5061b5bf921f139b4` | `fc2c1902f102` |
| `bwr_toy_data_764.json` | `4aca1f6e37756e1b3192c86b124504c732fdbb8af2e9223db6c219c99ab2dfc7` | `4aca1f6e3775` |

So the 240-core identifier of 1.0.0 is `bwr-toy-1.0.0+data.45cbb63666ac`. These are data hashes, not file hashes: the SHA-256 of the file bytes is different (for example `5d7719ef…` for `bwr_toy_data.json`). The Engineer computes the literal with `data_sha256` from the files in `toybwr/data/`. If it differs from this table, the Engineer stops and reports it, because then the files are not the B0 files.

At `2.0.0-dev.1` (M4.5) the dict is **replaced**, not extended, by the hashes of the three hot-worth files. It always holds the files of the running version (7.6). A model built from a 1.0.0 file under `2.0.0-dev.1` therefore reports `.local`, which is intended.

### 3.2 What `ToyBWR.__init__` sets, and in which order

1. Open and load the JSON (E-L01, E-L02), then run the M4.3 load-time checks E-L03 to E-L12 (SPEC-COMP-M4.3-CHECKS 3).
2. Build the derived values as today, then `_validate()` (E-L13 to E-L15).
3. Only then, in this order:
   - `self.data_path = os.path.abspath(path)`, the path as given or defaulted;
   - `self.data_sha256 = data_sha256(self.data)`;
   - `self.data_is_released = self.data_sha256 in RELEASED_DATA_SHA256.values()`;
   - `self.version = _identifier(self.data_sha256, self.data_is_released)`;
   - `self._ctl0 = copy.deepcopy(self.ctl)` and `self._lim0 = copy.deepcopy(self.lim)`.

*Why the hash comes after the checks.* `json.dumps(..., allow_nan=False)` raises a bare `ValueError` on a NaN or infinity. The checks reject those first with a `ToyBWRInputError` that names the key (E-L05).

`data_sha256(data)` works on a shallow copy without the top-level `about` key; it never changes its argument. Because `lim` is the same object as `data["limits"]` (3.2 of the spec), a later change to `m.lim` changes `m.data`, so `data_sha256(m.data)` called later can differ from `m.data_sha256`. The attribute is the hash at load, which is what the identifier needs. The docstring says so.

### 3.3 The result key `model_version`

`evaluate_loading` adds one key, `model_version`, a Python `str`, one per call (not per loading): `self.version`, plus the suffix `.modified` when `self.ctl != self._ctl0` or `self.lim != self._lim0` (5.4). The evaluation does not change either, so it does not matter when in the call the comparison runs; it runs at the end, in `_finish_diagnostics` (5). The comparison is a dict comparison, a few microseconds. Changes made by hand to other attributes (fuel tables and so on) are not tracked; the docstring says so. `evaluate_patterns` returns the same key, because it returns the result of the same evaluation.

### 3.4 Command line (`toybwr/cli.py`; 3.6, 4.4)

- **`--version`:** build `ToyBWR(--data)`, print `m.version` on standard output, return 0. It is handled before any evaluation, and the other options apart from `--data` are ignored. A data file that fails to load gives the usual `error: <Type>: <message>` and exit code 2.
- **`--reference`:** evaluate the data file's reference pattern (B-3.1). It is in an argparse mutually exclusive group with `--keys` and `--random`, so a combination is an argparse error (exit code 2). A data file with no reference pattern gives `error: ToyBWRInputError: <file> has no reference_pattern`, exit code 2. The error rules are placed in SPEC-COMP-M4.3-CHECKS 6.
- **The `model:` line:** after the evaluation and before the table, print `model: <result["model_version"]>` on standard error. Standard output stays byte-identical to B0 (3.6).
- `python -m ssga.bwr_toy` gets all three through `toybwr.cli.main(argv, default_data=DATA_PATH)` (9.7). Nothing changes in the adapter's `main`.

**Check for the Test Engineer before the commit.** The lock compares three command-line texts with B0 (SPEC-COMP-M4.1-LOCK 2). If the lock compares standard error as well as standard output, the new `model:` line breaks it. I did not read the lock. If it does compare standard error, raise a finding before the commit lands; do not change B0.

### 3.5 The identifier grammar in tests

`toybwr/tests/test_version.py` parses every identifier and `MODEL_VERSION` with these patterns (5.1, v4 grammar):

```
MODEL_VERSION:  ^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-dev\.[1-9]\d*)?$
identifier:     ^bwr-toy-(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)(-dev\.[1-9]\d*)?\+data\.[0-9a-f]{12}(\.local)?(\.modified)?$
```

It also checks the table of 5.2 for the 240 core: `toybwr.ToyBWR()`, `ssga.bwr_toy.ToyBWR()`, `ssga.bwr_toy.model()` and both `--version` commands give the same identifier, `data_is_released` is True for all of them, and `data_path` differs only between the two folders. The 5.2 rows that need the adapter (`ssga.bwr_toy...`) go in `tests/test_bwr_toy_adapter.py`, because the model-side tests block `ssga` (10.1).

## 4. The solver seam (2.4)

### 4.1 Contract

```
ToyBWR._solve(which, kin, phi0=None, tol=1e-6, *, rows=None)  ->  (keff (P,), phi (P, n_pos))
```

- `which`: `"hot"` or `"cold"`. It selects `Ainv_hot` and `beta_hot`, or `Ainv_cold` and `beta_cold`.
- `kin`: (P, n_pos) float, the nodal k-inf of the rows to solve. `phi0`: optional (P, n_pos) warm start of the same rows.
- Returns k-eff (P,) and a flux normalised to mean 1 per row, exactly as `power_iteration` does.
- `rows` (keyword only, private): an int array (P,) that maps the rows of this call to the rows of the evaluation, used only to count solves at their cap (4.4). `None` means rows 0 to P − 1. This is the one addition to the 2.4 signature. It is private and keyword only, so the positional contract of 2.4 is unchanged.
- The method is chosen by the private module constant `_SOLVER = "cheb-v0"` in `toybwr/model.py`. `__init__` copies it to `self._solver`, so a test or notebook can switch one instance. At each call, `_solve` looks the name up in the private module table `_SOLVERS = {"cheb-v0": <function>}` in `toybwr/model.py` (v1.1: named, F-0279); an unknown name raises `ValueError` that lists the known names. Because the lookup happens at each call, a patch of `toybwr.ToyBWR._solve` or of `toybwr.model._SOLVERS["cheb-v0"]` reaches every seam call site (SPEC-TECH-001 9.5).
- **The call form of a table entry (v1.1, F-0281 item 3).** Each entry is called as `f(Ainv, kin, phi0, tol, beta)` and returns `(keff, phi, at_cap)`, where `at_cap` is a bool (P,) array that marks the rows at their cap by the rule of 4.4 (all False when the solve stopped on its stop test). `_solve` picks `Ainv` and `beta` by `which`, calls the entry, and does the counting of 4.4 itself. The `"cheb-v0"` entry is the private copy of 4.2 with its cap as a keyword argument, `max_iter=5000` by default. If the build already uses another call form, it may keep it, as long as a test can add an entry that runs the `"cheb-v0"` arithmetic with a smaller cap and reports its rows at the cap the same way (4.5).
- `_solve` has no input checks (it is on the hot path, 4.5 of the spec).

### 4.2 Method `"cheb-v0"`

It is a private copy of the Chebyshev branch of today's `power_iteration`, called with `max_iter=5000` and `beta` of `which`. Every operation is in the same order, so its results are bit-identical to `power_iteration(Ainv, kin, phi0=phi0, tol=tol, beta=beta)`. It carries its own copy only so that it can report the cap (2.4, "First step"). Public `power_iteration` keeps its own arithmetic, signature and defaults, and stays the reference.

### 4.3 The five call sites (8.9 of the spec), and what each passes

| Call site | Call today (v0) | Through the seam |
|---|---|---|
| `haling_shape`, each iteration | `power_iteration(self.Ainv_hot, kin, phi0=phi, tol=1e-6, beta=self.beta_hot)` | `self._solve("hot", kin, phi0=phi)` |
| `state_solve`, all-rods-out (also the predictor solves, which call `state_solve`) | `power_iteration(self.Ainv_hot, kin, phi0=phi0, tol=1e-6, beta=self.beta_hot)` | `self._solve("hot", kin, phi0=phi0)` |
| `critical_search`, each step | `power_iteration(self.Ainv_hot, kin[rows] - W * ..., phi0=ph[todo], tol=1e-6, beta=self.beta_hot)` with `rows = act[todo]` | `self._solve("hot", kin[rows] - W * ..., phi0=ph[todo], rows=rows)` |
| `evaluate_loading`, the two cold stuck-rod solves | `power_iteration(self.Ainv_cold, ..., tol=1e-6, beta=self.beta_cold)` | `self._solve("cold", ...)` |

No public signature changes. Not through the seam, and unchanged: public `power_iteration`, `solve_core` (plain, tol 1e-10, max_iter 20000) and the importance solve in `__init__` (plain, tol 1e-12).

### 4.4 Recording solves at their cap

- **A row is at its cap** when the solve stopped because it reached `max_iter`, not because the stop test held, **and** that row's own last flux change, `abs(x - xold).max(axis=1) * n`, is not below `tol`. The stop test of v0 is over the whole batch, so a batch can reach its cap while some of its rows have already converged; those rows are not counted.
- **The count.** `_evaluate_loading` (the unchecked core of `evaluate_loading`, SPEC-COMP-M4.3-CHECKS 4) sets `self._cap_count = np.zeros(P, np.int64)` at the start of each evaluation and sets it back to `None` in a `finally` block at the end. While it is not `None`, `_solve` adds 1 at `rows[at_cap]` (with `np.add.at`). When it is `None`, for example when a test calls `haling_shape` directly, nothing is counted.
- The per-row test runs only when a solve reaches its cap, so a normal evaluation pays one comparison per solve.
- **No public input reaches the cap** (F-0281 item 3): no shipped or test loading needs 5000 iterations. So the count has a positive test only through the private lever of 4.5.
- *Assumption.* One `ToyBWR` instance is not used by two threads at once. The GA harness uses processes, not threads (3.11 of the spec). The class docstring says so.

### 4.5 Instrumenting the seam

Notebooks and tests instrument the seam by wrapping it on the instance (`m._solve = recorder(m._solve)`), because the call sites call `self._solve`, or on the class `toybwr.ToyBWR`. Rebinding a name on `ssga.bwr_toy` does not reach the model (9.5). CALC-006 v3 and v4 (V-13 (b)), CALC-009 (7.7 item 9) and CALC-012 reruns use this.

**The test lever for `n_solve_unconverged` (v1.1; F-0281 item 3, the Team Lead's ruling in D-0020).** A test sets the instance's `_solver` to a method that stops after one iteration. In `toybwr/tests/test_cycle.py`:
1. Add a test-only entry to the table for the length of the test, for example `monkeypatch.setitem(toybwr.model._SOLVERS, "test-cap-1", functools.partial(toybwr.model._SOLVERS["cheb-v0"], max_iter=1))`, and set `m._solver = "test-cap-1"` on one fresh instance.
2. Evaluate the 7.1 loadings through `evaluate_patterns`. One iteration from a flat start cannot meet tol 1e-6, so every loading has at least one solve at its cap.
3. Assert that `r["n_solve_unconverged"]` is greater than 0 for every loading, with dtype int64 and shape (P,). Do not assert any other output: the numbers rest on unconverged solves, which is the point.
4. On a second fresh instance with `"cheb-v0"`, the same loadings give 0 (the existing check).

This is private, like every other use of this section. It is not a user interface, and the user guide does not mention it.

### 4.6 What a later method must keep

Every rule of 2.4, "What a new method must keep", applies unchanged, including V-13 outright on the adversarial set (decision #14). Under decision #16 no new method lands in 2.0.0; the seam exists so that one can be added later behind `_SOLVER` without touching a call site.

## 5. The F-0023 B keys (3.4)

| Key | Type, shape | Meaning | How it is computed |
|---|---|---|---|
| `n_solve_unconverged` | int64 (P,) | for each loading, the number of its eigenvalue solves in this evaluation that stopped at the iteration cap (4.4) | `self._cap_count` at the end of the evaluation; it counts every seam solve: Haling, all-rods-out, rod search, predictor and cold stuck-rod |
| `search_converged` | bool (P, S+1) | for each loading and state, whether the critical rod search of that state ended within `search_tol_dk` of `k_crit` | `(keff[:, s] <= kc + tol) \| (abs(keff_rod[:, s] - kc) <= tol)` per state, with `kc = ctl["k_crit"]` and `tol = ctl["search_tol_dk"]` as they are during the call. With control disabled, all True (no search runs) |

- The first condition of `search_converged` covers loadings that need no rods (they never enter the search). The second covers a search that met its tolerance. A search that ran out of iterations, or reached full insertion with k-eff still above `k_crit` by more than the tolerance, gives False.
- `search_converged` covers the main search of each state only, not the predictor's. The predictor's solves are counted in `n_solve_unconverged`.
- Both keys are computed from values the evaluation already has. They change no number and no other key; the lock proves it.
- The work done once at the end of each evaluation (`search_converged` and the `.modified` comparison of 3.3) sits in one private method, `ToyBWR._finish_diagnostics`, so that CALC-004 v2 can time it alone (SPEC-COMP-M4.3-CHECKS 8.4).
- I designed these definitions from spec 2.4 and 3.4. F-0023 itself was not in my inputs. If F-0023's option B text defines either key differently, it wins, and the Engineer tells me.
- **For the Writer (B-11.8).** The quick start tells users to check both keys: a loading with `n_solve_unconverged > 0` or any False in `search_converged` has numbers that rest on an unconverged solve or search.

## 6. The identifier in saved GA results (5.7)

### 6.1 The two checks of 5.7, done

I read the files at the B0 commit `2de313f9`, the base of the team branch (main's checkout at `/home/user/ga` has a different history, so I used `git show 2de313f9:<path>`).

1. **No key of `ssga.run`'s summary is named `model_version`.** `ssga.algorithms.run` returns `summarize(problem, c, s, cv, X=X)` from `ssga/metrics.py`. Its keys are `best_c`, `s_acc`, `s_rel`, `acc_frac`, `hv` and `diversity`. `run_benchmark.job` adds `problem`, `algorithm`, `seed` and `trace`. None is `model_version`. **Passes.**
2. **`tests/test_reference_ga.py` pins neither the RRG text report nor the key set of its JSON files.** It imports only `ssga.bwr_toy` and `ssga.reference_ga`. It never imports `benchmarks/run_reference_ga.py` and reads no file it writes. I also checked the other test files at `2de313f9`: `test_bwr_toy.py`, `test_cpga.py` and `test_ssga.py` do not import or read RRG either. `test_ssga.py` imports only `a12` and `holm` from `benchmarks/analyze.py`. **Passes.**

So the stamp goes into the keys and lines that 5.7 names. Nothing moves.

### 6.2 Changes per script

Every change is additive. `ssga/reference_ga.py`, `ssga/problems.py` and `ssga/algorithms.py` do not change (B-0.4).

| Script | Change |
|---|---|
| `ssga/bwr_toy.py` (adapter, GA glue) | In `make_problems`, after building each `Problem`: `p.model_version = m.version`, with `m = model()`. It is an instance attribute, not a dataclass field, so `Problem`'s fields, `==`, `repr` and `asdict` are unchanged, and it pickles with the instance (3.11). |
| `benchmarks/run_benchmark.py` | In `job()`: build the row as today without `trace`; then `mv = getattr(PROBLEMS[prob], "model_version", None)`; if `mv is not None`, `row["model_version"] = mv`; then add `trace`. The worker that scored the run stamps it. In `main()`: add the top-level key `"model_versions": {p: PROBLEMS[p].model_version for p in a.problems if getattr(PROBLEMS[p], "model_version", None) is not None}` next to `config` and `rows`. `config` is unchanged. Also give `main` an optional `argv=None` passed to `ap.parse_args(argv)`, so tests can call it; called with no argument it reads `sys.argv` as today. |
| `benchmarks/run_bwr_benchmark.py` | No change. The stamp comes with the problems that `register()` adds. |
| `benchmarks/analyze.py` | `main(argv=None)` as above. Right after loading `rows` and before anything is written: group by problem; take each row's `model_version`, or `"not recorded"` when the key is missing. If a problem has more than one value and `--allow-mixed-models` is not given, print the 5.7 error text on standard error and `sys.exit(2)`. With the option, `results.md` starts with one line per mixed problem naming its identifiers. Write `model_versions.json` in `--out`: {problem: {identifier: run count}}. Under each `## <problem>` heading of the median table, add `Model version: <identifier> (<n> runs)` when that problem's rows carry an identifier. `significance.json` and the figures are unchanged. A raw file with no stamps gives exactly today's `results.md` text. |
| `benchmarks/run_reference_ga.py` | In `one_run`: `mv = m.version` of the model it builds. The run JSON gains the top-level key `model_version`; the summary row it returns gains `model_version`; the run text gains a last line `model: <mv>`. In `main`, the multi-seed text summary gains a last line `model: <id>` and each row of `multiseed_summary*.json` carries `model_version`. The run text is printed to standard output, so that output gains the same last line. RG reads `m.lim` but never changes `m.ctl` or `m.lim`, so `m.version` is the right value (no `.modified`). |

**One file 5.7 does not list.** At `2de313f9`, `run_reference_ga.py` has a `--log-pairs` option that writes `pairs_seed<s>[_relax].json` with the content of `ssga/pairlog.py`'s `PairLogger.as_dict()`. That content is CPGA-thread code (B-0.4), so I leave the file unchanged. The run JSON of the same seed, written next to it, carries the stamp. 5.8 already asks the CPGA thread to stamp its pair logs.

### 6.3 Tests: `tests/test_saved_results_stamp.py` (budget 5 s, SPEC-COMP-M4.1-LOCK 4.2)

1. `run_benchmark.job(("BWR-cost", "GA", 0, 6, 1, None))` gives a row whose `model_version` equals `ssga.bwr_toy.model().version`; `job(("T1", "GA", 0, 6, 1, None))` gives a row without the key. *Why population 6 (v1.1, F-0281 item 1):* on v0, the GA with population 4 and one generation sends an empty batch to the model on BWR-cost and stops with a `ValueError` (zero-size array), before any stamp code runs. That comes from GA code, which is outside this project (B-0.4).
2. `analyze.main` on a small synthetic raw file with no stamps writes the same `results.md` text as the code at `2de313f9` does on that file, plus `model_versions.json` with `"not recorded"`. The test builds the file in a temporary folder and keeps the expected text as a literal.
3. `analyze.main` on a raw file with two identifiers for one problem exits with code 2 and the 5.7 message; with `--allow-mixed-models` it writes the warning line at the top of `results.md`.
4. `run_reference_ga.main(["--pop", "2", "--gen", "0", "--cycles", "2", "--out", <tmp>])` writes `run_seed0.json` with `model_version` equal to `ToyBWR(<default data>).version`, and the text file ends with the `model:` line.
5. Each BWR `Problem` has `model_version == ssga.bwr_toy.model().version`; T1 to T4 have no such attribute (this row goes in `tests/test_bwr_toy_adapter.py`, 10.2).

## 7. The lock: baseline selection by `MODEL_VERSION` (7.6), with F-0266

### 7.1 Which baseline a reader uses

Both readers use one rule: the GA-side lock `tests/test_bwr_toy_regression.py` (lock of record) and the model-side reader `toybwr/tests/test_regression.py`. The GA side reads the version through `ssga.bwr_toy`; the model side reads `toybwr.MODEL_VERSION`.

1. `v = getattr(<module>, "MODEL_VERSION", None)`. On main (v0) there is no such name, so `v` is `None`.
2. If `v` is `None`, the tag is `v0`.
3. Else, if `bwr_toy_regression_baseline_<v>.npz` and `.json` exist in `toybwr/tests/data/`, the tag is `v`.
4. Else, if `v`'s MAJOR part is 1 (1.0.0 or a 1.x without its own file), the tag is `v0`.
5. Else the reader **fails** with: `no regression baseline for model version <v>: generate toybwr/tests/data/bwr_toy_regression_baseline_<v>.npz and .json with tests/make_bwr_regression_baseline.py (SPEC-TECH-001 7.6)`. It never falls back to `_v0` for a 2.x version, because the hot worth moves numbers, and a fallback would turn the lock into a failure with the wrong cause, or hide a missing step baseline.

Then the reader checks the chosen baseline's metadata (`.json`): for tag `v0`, the commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`; for any other tag, a version identifier whose `MODEL_VERSION` part equals `v`. On a mismatch it fails and names both. The B-5.6 data-hash message uses the data hashes in that metadata, so it can name the version a file belongs to (7.6).

Under decision #16 this gives: 1.0.0 reads `_v0`; `2.0.0-dev.1` reads `_2.0.0-dev.1`; 2.0.0 reads `_2.0.0`. `toybwr/tests/test_version.py` checks the rule with the running version and with a patched one (1.3.0 → `v0`, `2.0.0-dev.1` with the file → that file, `2.5.0` without a file → the failure message). The rule must land at M4.4, before `2.0.0-dev.1` (M4.5) needs it.

The lock still runs unchanged on main, where step 2 applies (10.3).

### 7.2 Where the rule lives

One small private function, `_baseline_tag(model_version, data_dir)`, written once in each reader. The two readers must not import each other: the GA side may not be imported by the model tests, and the lock imports only the generator from its own folder (SPEC-COMP-M4.1-LOCK 3). The test of 7.1 covers both copies.

### 7.3 F-0266, folded in (Team Lead's ruling)

F-0266 came from the QA review of the lock. Its file was not visible to my role; I use its content as the D-0019 assignment states it.

1. **The spec citation.** The lock's module docstring and its tolerance comment cite "SPEC-TECH-001 v5". Replace both with the sections they rely on, **SPEC-TECH-001 7.3, 7.4 and 7.6**, and the spec version current when the commit lands (v7.4 when I write this). Do not cite v5 anywhere in the lock. The same applies to `toybwr/tests/test_regression.py` if it carries the same citation.
2. **Equal values give a difference of 0, equal infinities included.** The comparison helper is `largest_difference` in `tests/test_bwr_toy_regression.py`. Today it takes `abs(a - b)`, counts NaN on both sides as equal (difference 0), and turns any other NaN difference into an infinite one, so NaN on one side fails. Its one gap: for two equal infinities, `inf - inf` is NaN, which the helper turns into an infinite difference, so two identical arrays can fail. The difference becomes:

   ```
   with np.errstate(invalid="ignore"):
       same = (a == b) | (np.isnan(a) & np.isnan(b))
       d = np.where(same, 0.0, np.abs(a - b))
       d = np.where(np.isnan(d), np.inf, d)
   ```

   - Equal values, including `+inf` with `+inf` and `-inf` with `-inf`, give 0, so they pass at any tolerance, exact keys included.
   - `+inf` against `-inf`, or an infinity against a finite value, gives `inf`, so it fails with the B-5.7 message.
   - **NaN (corrected in v1.1, F-0281 item 4).** Today NaN on both sides counts as equal, and NaN on one side fails. F-0266 keeps both. v1 said wrongly that a NaN on either side gives NaN and fails.
   - A unit test of the comparison helper covers the four cases of the ruling: equal finite, equal infinities of each sign, opposite infinities, infinity against finite. It also covers the two NaN cases (both sides: passes; one side: fails), so the rule that F-0266 keeps is tested.
   - It changes no verdict on B0's current numbers unless B0 holds infinities; the lock must still pass 19 of 19.

I did not read the lock file (it is on the team branch, not in my inputs). The Engineer applies items 1 and 2 at the places F-0266 names.

## 8. Commits

I recommend four commits on `toybwr-hardening`, each with the lock passing and the B0 bit-identity check of M3.5 (10.3):

1. `toybwr/version.py`, the `ToyBWR` attributes, the result key, the adapter re-exports and the command-line options (sections 3).
2. The seam and the diagnostic keys (sections 4 and 5). The review checks the bit-identity test of 9.
3. The GA-side scripts and `tests/test_saved_results_stamp.py` (section 6).
4. The lock's baseline selection and F-0266 (section 7).

## 9. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. `python -m pytest tests` and `python -m pytest toybwr/tests` pass, with no skip left that names an M4.4 item.
2. The lock passes 19 of 19 through both readers, and the B0 bit-identity check of M3.5 gives 200 of 200 arrays and both command-line texts byte for byte.
3. **Seam identity test** (in `toybwr/tests/test_physics.py`): for the reference loading of each core and a random batch of P = 75, `m._solve("hot", kin, phi0)` and `m._solve("cold", kin)` equal `power_iteration(...)` with the matching β and tol 1e-6 under `np.array_equal`, flat and warm started.
4. On B0's cases, `n_solve_unconverged` is all 0 and `search_converged` all True, unless CALC-006 or CALC-002 records a cap hit on one of them; the Test Engineer reports the counts.
5. The identifier table of 5.2 holds through both names and both commands (3.5).
6. `tests/test_saved_results_stamp.py` passes (6.3).
7. `toybwr/tests/test_version.py` passes, including the baseline rule of 7.1.
8. CALC-004 v2 (window WT-d, with the information series in WT-d2) times the hardened 1.0.0 with the stamp and the diagnostics in place (SPEC-COMP-M4.3-CHECKS 8).
9. **The rebinding test follows the seam (v1.1, F-0279).** In the seam commit (commit 2 of section 8), `tests/test_bwr_toy_adapter.py::test_rebinding_through_adapter_does_not_reach_model` patches a name the seam looks up at each call: the class attribute `toybwr.ToyBWR._solve`, or `toybwr.model._SOLVERS["cheb-v0"]` (4.1, 4.5). It keeps its two assertions. Until it changes, it fails and item 1 is not met (SPEC-TECH-001 9.5).
10. **`n_solve_unconverged` has a positive test (v1.1, F-0281 item 3):** the lever of 4.5 in `toybwr/tests/test_cycle.py` gives a count above 0 for every loading.

## 10. Riskiest assumption

That the seam's private copy of the arithmetic, and the bookkeeping beside it, give results bit-identical to v0 at every call site. The test: item 9.3 at the unit level, then the lock and the M3.5 bit-identity check on the branch.

## 11. For the Writer

- User guide: save `result["model_version"]` with every saved result, or `model.version` once per run when settings are not changed (5.7). Explain `.local` (a data file that is not a released one) and `.modified` (settings changed after loading).
- User guide: `python -m toybwr --version [--data PATH]`; `--reference`; the `model:` line on standard error.
- User guide quick start: check `n_solve_unconverged` and `search_converged` (B-11.8).
- Benchmark docs: `analyze.py` refuses mixed model versions unless `--allow-mixed-models` is given, and writes `model_versions.json`.
- Release notes of 2.0.0: GA results scored before 2.0.0 carry no stamp or a 1.x or `-dev` stamp; rerun once on 2.0.0 (decision #12 (1)).

## 12. Proposed glossary entries

- **Model version (`MODEL_VERSION`):** the code-and-physics version of the toy model, in semantic-versioning form.
- **Identifier (version stamp):** `bwr-toy-<MODEL_VERSION>+data.<12 hex of the data hash>`, with `.local` for a data file that is not released and `.modified` for settings changed after loading.
- **Data hash:** SHA-256 of the canonical JSON of a loaded data file without its `about` key.
- **Released data file:** a data file whose data hash is listed in `RELEASED_DATA_SHA256` for the running version.
- **Solver seam:** the one private method through which every eigenvalue solve of an evaluation passes.
- **Iteration cap:** the largest number of iterations one solve may make (5000 on the GA path).
- **Unconverged solve:** a solve that stopped at its iteration cap while its own flux change was still at or above the tolerance.
- **Baseline tag:** the version name in a regression baseline file name; the lock picks it from the running model version.
- **Test lever:** a private hook that lets a test reach a state that no public input reaches, such as a solve at its iteration cap.
