---
id: TEST-PLAN-M4
type: test-plan
author_role: test-engineer
milestone: M4.1
version: 1
status: in-review
owner: team
inputs: ["SPEC-BEH-001 (v4 as assigned; the staged copy is the v5 draft, see 1.3)", "SPEC-TECH-001 (v7.1: sections 3 to 7, 9, 10)", "SPEC-COMP-M4.1-LOCK (the T-M4.1-2 note, v1)", "build/prototypes/regression/", "build/prototypes/split/", "CALC-SUITE-TIMING-M4.1 (build/prototypes/suite-timing.md)", F-0260]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Test plan M4: every testable B-item mapped to a test file (T-M4.1-6)

## 1. What this plan covers

### 1.1 Purpose
This plan maps every behaviour item (B-item) of SPEC-BEH-001 that a test can check to the test file that checks it. Each file is either on the **model side** (`toybwr/tests/`, which imports only `toybwr`) or on the **GA side** (`tests/`). The file layout is SPEC-TECH-001 v7.1 section 10, as the T-M4.1-2 note fixes it. I do not change it. Items that no pytest test can check (documents, notebooks, process) are listed in section 4, with where each is verified. So every B-item appears once in this plan.

### 1.2 Terms
- **Model side:** the tests in `toybwr/tests/`. They run alone with `python -m pytest toybwr/tests`, and inside the full suite through one subprocess (`tests/test_toybwr_suite.py`). Their `conftest.py` blocks every `ssga` import (10.1).
- **GA side:** the tests in `tests/`. They reach the model through `ssga.bwr_toy`.
- **Lock (regression lock):** the test that re-evaluates the cases of 7.1 and compares each output with the stored baseline within its lock tolerance (7.4). The GA-side lock, `tests/test_bwr_toy_regression.py`, is the lock of record.
- **B0:** the regression baseline made on main before any hardening change (7.3, 7.6).
- **Fast subset:** a part of a notebook check, small enough to run in pytest (6.1, 6.9 item 6). The full check stays in its notebook (10.4).
- **Existing tests:** the GA-side test files on main at the B0 commit. They must pass unchanged in every model version (B-2.3).

### 1.3 Inputs I used, and one version note
- **Behaviour spec version.** My assignment names SPEC-BEH-001 v4. The staged copy is "Version 5, draft for review". Its change notes say v5 only rewords B-1.9 item 3, B-8.0, B-8.3 and B-10.4 (decisions #14 and #15). None of those changes moves a test file or adds a test. B-1.9 item 3 changes which rule judges per-loading convergence, not the pytest bound of 6.9 item 6. So this mapping holds for v4 and for the v5 draft.
- **Test file names** are those of SPEC-TECH-001 v7.1 10.1 and 10.2. Where a file exists as a prototype, I read it in `build/prototypes/split/` or `build/prototypes/regression/`.
- **Benchmarks.** `research/benchmarks.md` was not in my inputs. I trace the physics checks to the benchmark IDs that SPEC-TECH-001 6.4 names, with expected values from CALC-001 (v3).

### 1.4 Files and when they land

| Side | File | Lands | Exists as prototype | Runtime budget (s), note 4 |
|---|---|---|---|---|
| Model | `toybwr/tests/conftest.py`, `__init__.py` | M4.10 | Yes (split) | 5 |
| Model | `toybwr/tests/test_physics.py` | M4.10 | No | 45 |
| Model | `toybwr/tests/test_cycle.py` | M4.10 | No | 15 |
| Model | `toybwr/tests/test_errors.py` | M4.10 | No | 10 |
| Model | `toybwr/tests/test_version.py` | M4.10 | No | 5 |
| Model | `toybwr/tests/test_data_files.py` | M4.10 | No | 5 |
| Model | `toybwr/tests/test_regression.py` | M4.10 | Yes (split; bit-identity form) | 10 |
| Model | `toybwr/tests/test_batch_dependence.py` | M4.10 | No | 5 |
| Model | `toybwr/tests/test_isolation.py` | M4.10 | Yes (split) | 10 |
| Model | `toybwr/tests/test_cli.py` | M4.10 | No | 10 |
| GA | `tests/test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py` | exist | Yes (B0 commit) | 25 together |
| GA | `tests/test_cpga.py` | exists | Yes (B0 commit) | none (F-0260) |
| GA | `tests/test_bwr_toy_regression.py` (the lock) | **M4.1** | Yes (regression) | 10 |
| GA | `tests/test_bwr_toy_adapter.py` | M4.10 | Yes (split) | 10 |
| GA | `tests/test_saved_results_stamp.py` | M4.4 | No | 5 |
| GA | `tests/test_bwr_toy_data_copies.py` | M4.10 | Yes (split) | 2 |
| GA | `tests/test_toybwr_suite.py` | M4.10 | Yes (split) | the model side, 120 |
| GA | Integration shim test (M4.9) | M4.9 | No | 5 |

Generators (`tests/make_bwr_regression_baseline.py`, `tests/make_bwr_adversarial_set.py`) are not test files. pytest does not collect them.

## 2. Coverage rules I applied
- Every row traces to a B-item, and to the SPEC-TECH-001 section that says how the item is met.
- For each item I cover the normal case, and where the item allows it, a boundary, invalid input and the error behaviour.
- Checks that are too slow for pytest stay in the notebooks (10.4). The row then names the fast subset that runs in pytest, and the notebook that holds the full check.
- A failure raises a defect finding that cites the B-item. A failure that comes from an unclear spec raises a spec-gap finding.

## 3. Test plan (C11)

"Auto" means pytest runs it. "Manual" means a person runs the step as written. Model-side files are under `toybwr/tests/`, and GA-side files are under `tests/`.

| Test | Traces to | Kind | Steps / file | Expected |
|---|---|---|---|---|
| TP-01 | B-0.1, B-8.2; 7.1 to 7.4 | auto | GA: `test_bwr_toy_regression.py` (lock of record, from M4.1). Model: `test_regression.py` (from M4.10) | Every output of every 7.1 case within its lock tolerance (7.4), against B0 or the running version's baseline (7.6) |
| TP-02 | B-0.2 | auto | GA: `test_bwr_toy.py` (reference pattern 40% reload and burned periphery; Haling-target rod order; rod octant symmetry). Model: `test_cycle.py` (thermal limit 9.0 MWt on peak bundle power; octant-symmetric insertion). Plus TP-01 | The listed physics choices hold; the lock shows no value moved |
| TP-03 | B-0.3 | auto | Model: `test_isolation.py`, added assertion in the 9.8 check 3 `ast` scan: every import under `toybwr/` is from the standard library, `numpy` or `scipy` | The scan lists no other top-level package |
| TP-04 | B-0.5, B-12.4 | auto | GA: `test_cpga.py` (unchanged, F-0260), `test_bwr_toy_adapter.py` (every row of 9.4; completeness list), integration shim test (M4.9: the CPGA usage of EXT-CPGA-001 through `ssga.bwr_toy`) | All pass with no change to the CPGA code or its tests |
| TP-05 | B-0.6, B-12.1 | auto | Model: `conftest.py` blocker; `test_isolation.py` checks 1 to 3 of 9.8 (fresh-process import, build, evaluate and `solve_core` load no `ssga` module; `python -m toybwr` loads none; static scan clean, and its self-test catches planted violations) | No `ssga` module is loaded; the scan is clean |
| TP-06 | B-1.1 | auto | GA: `test_bwr_toy_adapter.py` (row `ToyBWR` identity; default path of `toybwr.ToyBWR` equals `toybwr.DATA_PATH`; adapter `DATA_PATH` keeps `ssga/data/...`). Model: `test_data_files.py` (`ToyBWR()` loads the 240-assembly file; `ToyBWR(path)` loads each shipped file) | One class through both names; with no argument, the 240 core is used |
| TP-07 | B-1.2 | auto | GA: `test_bwr_toy.py` (decode and encode round trip). Model: `test_cycle.py` (a (P × 78) key array decodes to (P × 60) on the 240 core; P = 1, 21, 75) | Shapes as stated; each loading holds distinct candidates |
| TP-08 | B-1.3 | auto | GA: `test_reference_ga.py` (`evaluate_loading` equals `evaluate_patterns`). Lock case `evaluate_loading` with `fresh` (TP-01). Model: `test_cycle.py` (fuel type and exposure (P × 60), with and without `fresh`) | Results agree; `fresh` is optional |
| TP-09 | B-1.4 | auto | Model: `test_cycle.py`. Evaluate a batch, then the same batch permuted | One entry per loading; the results permute with the input, within B-8.2 (batch dependence, see TP-13) |
| TP-10 | B-1.5, B-6.1, B-6.2, B-6.3 | auto | Model: `test_cycle.py` (every scoring key and detail key of 3.4 present, with the shape of 3.4; `n_lim` equals the count of states up to and including the first at or past the target exposure; `nodes` maps each bundle result to (row, column) in the quarter core) | Keys, shapes and counts as 3.4 states; the values are locked by TP-01 |
| TP-11 | B-1.6 | auto | Model: `test_cycle.py` (fuel type and exposure with no `fresh` mask) | `cost` and `n_fresh` are zero for every loading |
| TP-12 | B-1.7, B-4.5 | auto | GA: `test_bwr_toy.py` (problem interface: finite (c, s, cv), c ≥ 0, cv ≥ 0). `test_bwr_toy_adapter.py` (GA glue defined only in the adapter; `_f_cost` and `_f_margin` equal the result keys bit for bit; `model()` built from the adapter's `DATA_PATH`, the 240 core). Lock: problem triples (TP-01) | Three arrays of length P; the 240 core only |
| TP-13 | B-1.9, B-10.7 (fast subset); 6.9 item 6 | auto | Model: `test_batch_dependence.py`. 240 core: stored seeds and the first stored batch (from `bwr_toy_batch_set.json`), as built and reversed, against each seed alone | Per key, \|in-batch − alone\| within the running version's bound: the B-8.2 ceiling up to `2.0.0-dev.1`, the lock tolerance from `2.0.0-dev.2` (M4.11). Full check: CALC-012 |
| TP-14 | B-1.10, B-12.11 | auto | Model: `test_cycle.py` (a 1D key array, 1D candidate ids, and 1D fuel type and exposure each give a leading dimension of 1, with the full result set). `test_errors.py` (a 1D array of the wrong length stops with a message that gives the expected length) | Batch of one everywhere; the error message states the length |
| TP-15 | B-1.8, B-10.6 | auto | Model: `test_cycle.py`. Evaluate the same batch twice in one process; and P = 1 twice | Identical numbers (`np.array_equal`, bit for bit) |
| TP-16 | B-2.1, B-2.2, B-2.4, B-2.7 | auto | GA: `test_bwr_toy_adapter.py` (completeness: every top-level name of v0's `ssga/bwr_toy.py` exists; one class, so the same attributes, methods and result keys; `main(argv=None)` signature). Existing tests (TP-17). Lock (TP-01: every v0 result key keeps its value, shape and unit) | All v0 names, defaults and keys present and unchanged |
| TP-17 | B-2.3 | auto + manual | Auto: `test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py`, `test_cpga.py` run in every model version. Manual, at each step's review: `git diff <B0 commit> -- tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py tests/test_cpga.py` | All pass; the diff is empty |
| TP-18 | B-2.5 | auto | Model: `test_errors.py` (every error of section 4 is a `ToyBWRInputError`, a subclass of `ValueError`). GA: `test_bwr_toy_adapter.py` row `ToyBWRInputError` (from M4.3) | `except ValueError` catches each one |
| TP-19 | B-2.6, B-12.2 | auto | GA: `test_bwr_toy_adapter.py` (each model name `is` the `toybwr` object; GA glue absent from `toybwr`; the adapter holds no model code; a fresh process that imports and uses each re-exported name shows no warning). Model: `test_isolation.py` (TP-05) | Same objects; no warning; nothing GA-specific in `toybwr` |
| TP-20 | B-3.1, B-3.2, B-3.3 | auto | Model: `test_cli.py` (`--reference`, `--random N --seed S`, `--keys FILE.csv`, `--data PATH` on each core: table columns as B-3.1, exit 0). Lock: CLI text of `--random 5 --seed 0 --data <core>` (TP-01). GA: `test_bwr_toy_adapter.py` (CLI equivalence, `--reference` from M4) | Same table on standard output as B0; exit 0 |
| TP-21 | B-3.4, B-3.5 | auto | Model: `test_cli.py` (`--version [--data]` prints the identifier and stops; every table run writes the identifier to the error stream; standard output equals the B0 text). GA: `test_bwr_toy_adapter.py` (`--version` through both commands, from M4.4). Model: `test_isolation.py` (`--version` loads no GA code) | As stated; standard output unchanged |
| TP-22 | B-3.6 | auto | Model: `test_cli.py` (missing data file, invalid data file, missing key file, key file of the wrong shape, keys outside [0, 1]). GA: `test_bwr_toy_adapter.py` (missing `--data` gives the same `error:` line through both commands) | One line starting `error:` that names the file and the fault; exit code 2 |
| TP-23 | B-3.8 | auto | GA: `test_bwr_toy_adapter.py` (CLI equivalence: byte-identical output, error lines and exit codes). Model: `test_regression.py` (CLI case: `python -m toybwr` equals the baseline's `python -m ssga.bwr_toy` text byte for byte); `test_cli.py` (no `--data` uses `toybwr/data/bwr_toy_data.json`); `test_isolation.py` (no GA code loaded) | Same table, version line, errors and exit codes |
| TP-24 | B-4.1, B-4.3, B-12.6 | auto | GA: `test_bwr_toy.py` (core size variants: positions, evaluation). `test_bwr_toy_adapter.py` (each `ssga/data/` copy gives an identical model). Model: `test_data_files.py` (all six paths load); `test_cycle.py` (keys and results sized 182/140 and 247/191 for 560 and 764) | Either set of paths works; sizes as stated |
| TP-25 | B-4.2 | auto | Model: `test_data_files.py` (`core_data_path(size)` for 240, 560 and 764 gives the three shipped files). `test_errors.py` (any other size, for example 300, stops with a message that lists 240, 560, 764) | As stated |
| TP-26 | B-4.4, B-9.6, B-9.7 | auto | Model: `test_errors.py` (240-core keys on a 560 model and the reverse; non-finite keys; loadings of the wrong shape; candidate id out of range; the same candidate twice) | Message names the data file, the expected and the received shape, and for loadings the loading and position |
| TP-27 | B-5.1, B-12.3 | auto + manual | Auto: GA: `test_toybwr_suite.py` (runs `python -m pytest -q toybwr/tests` in a fresh subprocess; exit 0). Model: `conftest.py` (stops if `ssga` is already imported). Manual at M4.10 and T-M4.1-8: (1) run `python -m pytest tests` on one core (`taskset -c 0`, one BLAS thread) and record the wall time and load; (2) copy `toybwr/` alone to an empty folder and run `python -m pytest toybwr/tests` there | Whole suite passes in ≤ 300 s, target 180 s (estimate: about 55 s, suite-timing.md); the model suite passes with no GA code present |
| TP-28 | B-5.2 | manual | Review of this plan at M4.10: physics (TP-36), rod search, depletion, cycle length, thermal limit, SDM, symmetry, determinism (TP-10, TP-15, TP-02), bad inputs (TP-26, TP-37), regression lock (TP-01) each have a row | Every listed area has a test |
| TP-29 | B-5.3, B-12.9 | auto | Model: `test_version.py` (`toybwr.MODEL_VERSION`, the built model's identifier, each result's `model_version`, and `--version` all agree). GA: `test_bwr_toy_adapter.py` row `MODEL_VERSION` (`ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`) | One identifier through every route and both names |
| TP-30 | B-5.4, B-5.5 | auto | Model: `test_version.py` (the identifier parses under the 5.1 grammar; `RELEASED_DATA_SHA256` matches `toybwr/data/`; a copy of a data file with one value changed, in `tmp_path`, gives a different identifier and is reported as not released) | As stated |
| TP-31 | B-5.6 | auto + manual | Auto: lock and `test_regression.py` data-hash check (passes on shipped files). `test_bwr_toy_data_copies.py` (copies byte-equal; failure message names both files; released hashes from M4.4). Manual, at T-M4.1-8 and M4.10: the M3.1 lock-sensitivity run (`run_lock_sensitivity.py`, data edit case) on the branch | Shipped files pass. An edited file fails with `<path> differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change` |
| TP-32 | B-5.7 | auto + manual | Auto: the lock's failure message format (case, key, loading index, largest difference, both numpy versions). Manual: the lock-sensitivity run, tolerance case (solve tol 1e-6 → 1e-5) | The lock fails and names the output, core, loading and both numpy versions |
| TP-33 | B-5.8 | auto | Model: `test_version.py` (change a control or limit setting on a built model; evaluate) | Each result's identifier shows the settings were modified |
| TP-34 | B-5.9 | auto | GA: `test_saved_results_stamp.py` (M4.4): short benchmark and reference GA runs save the identifier; a file saved before the change still loads and analyses; the analysis names its identifier; mixed identifiers stop with a message naming them, unless asked to go on, when the report says so at the top | As stated |
| TP-35 | B-6.5, B-10.5 | auto | Model: `test_cycle.py` (diagnostic keys present; zero unconverged solves and rod searches on the 7.1 loadings; with `max_iter` forced low on a copy of the settings, the count is positive). `test_physics.py` (fast V-13: no solve hits its cap on the fast adversarial subset) | Keys added, no existing number changed (TP-01); counts as stated |
| TP-36 | B-8.0 (fast subset); 6.4 | auto | Model: `test_physics.py`. V-01 (BM-01), V-02 (BM-02 to BM-04), V-03 (BM-05 and the albedo range), V-04 (BM-06), V-05 (BM-07-2D), V-06 (BM-08), V-07, V-08, V-09 at m ≤ 4; V-11 (BM-09); a fast V-13 on a fast subset of `bwr_toy_adversarial_set.npz` (v0's one documented miss reported as the known exception, decision #14); V-14 (a). Expected values from CALC-001 v3 | Each check within its 6.4 tolerance. Full checks, m = 8 and the full adversarial set: CALC-006 |
| TP-37 | B-9.1 to B-9.5, B-9.8, B-9.9 | auto | Model: `test_errors.py`, one case per rule of section 4 (4.2 load-time, 4.3 evaluation-time): missing file (OS message with the path); invalid JSON (file, line, column); missing key (for example `cycle.k_target`); wrong kind or out of range (negative D, albedo above 1, zero power limit, undefined fuel type, outline not symmetric); fuel index not whole, out of range or negative; exposure negative, non-finite or too large (MWd/t hint) | One message that names the place, the fault, the value or shape, and what is allowed, word for word as section 4 |
| TP-38 | B-9.10 | auto | Model: `test_errors.py`. Patch `toybwr.model.power_iteration` to raise a sentinel error, then make each bad call | Each bad call raises the input error, not the sentinel, so no physics ran |
| TP-39 | B-9.11 | auto | Model: `test_errors.py` (exposures above 70 GWd/t; repeated fuel types and exposures; keys slightly outside [0, 1] in Python, for example −0.01 and 1.01). `test_cli.py` (a key file with values outside [0, 1] is still refused) | Python calls succeed; the command line keeps its rule |
| TP-40 | B-8.5, B-8.8; 5.1, 7.6 | auto | Model: `test_version.py` (step identifiers carry the `-dev.N` marker of 5.1; each baseline file of 7.6 exists and its metadata names its version and decision; the reader picks the baseline of the running version) | As stated |
| TP-41 | B-7.5 | auto | Model: `test_data_files.py`, from the hot-worth step (`2.0.0-dev.1`) on: the shipped hot blade worth is 0.22 and the cold worth 0.16 in all three files | Values as stated |
| TP-42 | B-12.5 | auto + manual | Auto: TP-01 on both sides, and `test_bwr_toy_adapter.py` (objectives bit for bit; same identifier through both names). Manual, M4.10 review: the bit-identity check of M3.5 (`run_bit_identity.py`, 9.9) | No number changes; bit-identical on the measuring machine |
| TP-43 | B-12.10 | auto | Model: `test_cycle.py` (evaluate A, then B, then A: the second A equals the first; no state between calls). `test_isolation.py`, added assertion in the static scan: new public names and new message texts under `toybwr/` contain no "population", "genome", "fitness" or "generation"; names frozen in section 3 are exempt (B-2.1) | As stated |

## 4. B-items with no pytest test, and where they are verified

| B-item | Why no pytest test | Where it is verified |
|---|---|---|
| B-0.4 | Absence of new physics is a design property | Code review at each step; TP-01 shows no value moved |
| B-1.9 items 1, 2 and 4 | Measurement and reporting | CALC-012 (6.9), every rerun of 6.9 item 5; fast subset TP-13 |
| B-3.7, B-6.4, B-11.1 to B-11.8, B-12.8 | Documentation | Writer's documentation and QA review |
| B-3.1 "the numbers match those quoted in the manual" | The manual is a document | Documentation review against `--reference` output (TP-20) |
| B-7.1 to B-7.4 | Manual content | Documentation review; CALC-005 (F-0040) for the hot worth |
| B-8.0 (full), B-8.1 | Too slow for pytest (10.4) | CALC-006 (V-01 to V-15); fast subset TP-36 |
| B-8.3, B-8.4, B-8.9 | Process | Decision log and the Team Lead's review; TP-40 checks each step's baseline and metadata |
| B-8.6, B-8.7, B-8.10 | Reports for Pete | CALC-009, CALC-013, CALC-014 (7.7) |
| B-10.1 to B-10.3, B-10.8 | Timing stays in the notebooks (10.4) | CALC-007, CALC-004 |
| B-10.4 | Accuracy of a new method on the difficult set; no new method lands (v7) | CALC-006 V-13, CALC-007; fast V-13 in TP-36 for the method in use |
| B-12.7 | Repository layout and delivery | Release review; TP-05 and TP-27 run from `toybwr/` |

## 5. Benchmark traceability

| Benchmark | Check (6.4) | Test |
|---|---|---|
| BM-01 | V-01 | TP-36 |
| BM-02, BM-03, BM-04 | V-02 | TP-36 |
| BM-05 | V-03 | TP-36 |
| BM-06 | V-04 (m ≤ 4 in pytest; m = 8 in CALC-006) | TP-36 |
| BM-07-2D | V-05 (m ≤ 4 in pytest; R(4, 8) in CALC-006) | TP-36 |
| BM-08 | V-06 | TP-36 |
| BM-09 | V-11 | TP-36 |

V-05's pass rule (2) needs the code's m = 8 value for R(4, 8). At m ≤ 4, pytest checks rule (1) for m = 1, 2, 4 and rule (3) on those orders. The Richardson check stays in CALC-006.

## 6. Open points
- **F-0260.** `tests/test_cpga.py` exists on main but is not in 10.2 or the runtime budgets. I treat it as an existing test under B-2.3 and B-0.5 (TP-04, TP-17).
- **Files I could not check.** The note's files 3, 4 and 6 (`bwr_toy_adversarial_set.npz`, `bwr_toy_batch_set.json`, `make_bwr_adversarial_set.py`) come from `build/prototypes/adversarial/` and `build/prototypes/batch/`, which were not in my inputs. TP-13 and TP-36 depend on them. The note asks the Test Engineer to raise a finding if they are missing; I could not look.
- **Added assertions (TP-03, TP-43).** These extend the 9.8 check 3 scan in `test_isolation.py`. They add no new file. The Architect may prefer them in another model-side file.
