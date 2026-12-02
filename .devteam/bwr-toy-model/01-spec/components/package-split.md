---
id: SPEC-COMP-M4.10-SPLIT
type: component
author_role: architect
milestone: M4.10
version: 1
status: in-review
owner: team
inputs: ["D-0018 (T-M4.10-2)", "SPEC-TECH-001 (v7.3; 2.1, 5.6, 9, 10)", "SPEC-BEH-001 (v5 draft)", "build/prototypes/split/ (COMMIT.txt, split.patch, bit-identity.md, callers-check.md, optimizer-neutral-review.md v1.1, full-suite.log, neutral-review.log)", "R-M3.5-6 (build/prototypes/split/review-qa.md)", "R-M3.5-9 (build/prototypes/split/review-optimizer-neutral.md)", "QA-REVIEW-M4.1-lock (reviews/)", REL-BRANCH-001]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Component note: the package split on the team branch (T-M4.10-2)

## 1. What this note is

This note tells the Engineer how to land the package split of SPEC-TECH-001 section 9 on the team branch `toybwr-hardening`, and tells the Test Engineer, QA Reviewer and Writer what to check. It is short on purpose. The design is section 9 of the spec. The proof is the M3.5 prototype in `build/prototypes/split/` and its QA records. This note does not change the design.

**Terms.**
- **Package split:** moving the model code out of `ssga/bwr_toy.py` into the top-level package `toybwr/`, with no change to any number.
- **Adapter:** the new `ssga/bwr_toy.py`. It re-exports the model's objects under their old names and keeps the GA glue (9.3).
- **Re-export:** a name in the adapter that is the very same object as the name in `toybwr` (`ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`).
- **GA glue:** the code that exists only to serve the GA harness: `_MODEL`, `model()`, `_f_cost`, `_f_margin`, `make_problems`, `BWR_PROBLEMS`, `register`.
- **Frozen name:** a name that existing GA code already uses. It must keep working unchanged (AC-2, B-2.1).
- **Bit-identical:** every output array equal with `np.array_equal`, with the same dtype, shape and raw bytes; every command-line text equal byte for byte.

## 2. The decisions this note carries out

1. **F-0125 option A** (decision #13). The model lives in the folder `toybwr/` in this repository, under the import name `toybwr`. There is no install file and no separate repository. `toybwr` imports nothing from `ssga`, directly or indirectly (9.1, 9.8).
2. **F-0126 option A** (decision #13). `ssga/bwr_toy.py` stays for good as a thin adapter. It emits no warning, wraps nothing and copies nothing (9.3, "must not" list). Every frozen name keeps working through it (9.4).
3. **The 9.11 neutral-text rule** (decision #12 (3), B-12.10, B-12.11). New names, docstrings and messages in `toybwr` are free of GA-only assumptions: no GA words (population, genome, fitness, generation), no GA state or caches, and no assumption of generational batches. Frozen names stay as they are. Section 6 lists what M4.10 must apply.

## 3. The prototype I cite

| Record | What it shows |
|---|---|
| `build/prototypes/split/COMMIT.txt` | The prototype is a `git archive` export of commit `2de313f9` (the B0 commit, which is also the base of the team branch) with `split.patch` applied. The patch adds the two B0 baseline copies (F-0174). |
| `build/prototypes/split/split.patch` | The full change: 17 files (section 4). SHA-256 of the patch file today: `e14189d32ec8bd5d47570ca1974ff9da97f5e0c2fda2e97b9f107f2899d2aa1f`. |
| `bit-identity.md` (T-M3.5-4) | All 200 B0 arrays bit-identical on four routes (`ssga` or `toybwr` names, `ssga/data/` or `toybwr/data/` files). Both command lines print the B0 text byte for byte. |
| `callers-check.md` (T-M3.5-5) | 35 of 35 checks pass: the four existing test files, pool workers under fork and `spawn`, the reference GA, the CPGA branch's own code and tests, pickling, and the `toybwr` suite with `ssga` blocked and on a lifted copy of `toybwr/`. |
| `optimizer-neutral-review.md` v1.1 (Engineer) and `neutral-review.log` | 9.11 met for M3.5. 0 GA terms in `toybwr` text. Gaps carried to M4.10 (docstrings) and to M4.3/M4.4 (1.0.0 items). |
| `review-qa.md` (R-M3.5-6, QA) | Pass with fixes. The code moved without change; the adapter meets 9.3; every 9.4 row has a test. Findings F-0173 (test weak points) and F-0174 (records). |
| `review-optimizer-neutral.md` (R-M3.5-9, QA) | Pass with fixes. Confirms the 9.11 rows and the carried items. |
| `full-suite.log` | `python -m pytest tests`: 121 passed, 8 skipped. |

The two M3.5 QA records sit in `build/prototypes/split/`, not in `reviews/`. `reviews/` holds the M4.1 lock review (QA-REVIEW-M4.1-lock), which I use in section 5.

## 4. File list (as `split.patch` has it)

One modified file and sixteen new files.

| # | Path | Kind | What it holds |
|---|---|---|---|
| 1 | `ssga/bwr_toy.py` | modified | The adapter (section 4.1). Pre-image blob `486bab0` (v0), post-image `be4064d`. |
| 2 | `toybwr/__init__.py` | new | The public names, re-exported from `toybwr.model` and `toybwr.cli`. |
| 3 | `toybwr/__main__.py` | new | `sys.exit(main())` for `python -m toybwr`. |
| 4 | `toybwr/cli.py` | new | `main(argv=None, *, default_data=None)`: v0's command line, with `prog` and the `--data` default as the only changes (9.7). |
| 5 | `toybwr/model.py` | new | v0 `ssga/bwr_toy.py` lines 34 to 611, unchanged, under a new neutral module docstring and an import block (`json`, `os`, `numpy`). |
| 6 to 8 | `toybwr/data/bwr_toy_data.json`, `_560.json`, `_764.json` | new | The canonical data files, byte copies of `ssga/data/` (9.2). |
| 9 | `toybwr/tests/__init__.py` | new | Package marker. |
| 10 | `toybwr/tests/conftest.py` | new | Puts the parent of `toybwr/` on `sys.path`, blocks `ssga`, and stops the run if `ssga` is already imported (10.1). |
| 11 | `toybwr/tests/test_isolation.py` | new | 9.8 checks 1 to 3. |
| 12 | `toybwr/tests/test_regression.py` | new | The model-side reader of 7.3, at bit-identity. |
| 13 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | new | B0 copy. SHA-256 `1526c534…5e115a9e`. |
| 14 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | new | B0 copy. SHA-256 `16462e6a…9f55b999`. |
| 15 | `tests/test_bwr_toy_adapter.py` | new | The 9.4 rows and the rest of the adapter tests (section 4.2). |
| 16 | `tests/test_bwr_toy_data_copies.py` | new | The 9.2 guard. |
| 17 | `tests/test_toybwr_suite.py` | new | Runs `python -m pytest -q toybwr/tests` in its own process (10.2). |

`ssga/data/` and the four existing test files are not touched.

### 4.1 Adapter contents

In order, as in the prototype and as 9.3 requires:
1. A module docstring: the GA's way in to `toybwr`; holds the GA glue; rebinding a model name here does not reach the model (9.5). The v0 harness paragraph moved here.
2. `import json` (kept with a `noqa` comment that says why), `import os`, `import numpy as np`.
3. Re-exports from `toybwr.model`, as the same objects: `ToyBWR`, `kinf_two_mode`, `build_operator`, `dominance_estimate`, `power_iteration`, `solve_core`, `_albedo_coeff`. (`core_data_path`, `ToyBWRInputError`, `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256` and `data_sha256` join at M4.3 and M4.4.)
4. `from .problems import Problem`.
5. `DATA_PATH`, the same line as v0 (`ssga/data/bwr_toy_data.json`).
6. The GA glue, unchanged except one line: `model()` builds `ToyBWR(DATA_PATH)` instead of `ToyBWR()`.
7. `main(argv=None)`: `return toybwr.cli.main(argv, default_data=DATA_PATH)`, with v0's first docstring line.
8. `if __name__ == "__main__": sys.exit(main())`.

It holds no model code and no wrapper, copies nothing, warns about nothing, and reads data only through `model()` (R-M3.5-6 section 2).

### 4.2 Test list

| File | Tests (functions) | Covers |
|---|---|---|
| `tests/test_bwr_toy_adapter.py` | 26: `test_row_toybwr_is_identical`, `test_row_physics_functions_are_identical`, `test_row_albedo_coeff_is_identical`, `test_row_core_data_path_and_data_sha256`, `test_row_toybwr_input_error`, `test_row_model_version`, `test_row_released_data_sha256`, `test_row_data_path_keeps_frozen_value`, `test_row_main_is_adapter_function`, `test_row_ga_glue_only_in_adapter`, `test_row_ga_glue_module`, `test_row_problem_is_relative_import`, `test_row_module_imports`, `test_row_one_class_attributes_methods_keys`, `test_row_default_path_of_toybwr`, `test_row_data_copies_give_identical_models`, `test_completeness_every_v0_name_exists`, `test_model_rule`, `test_adapter_holds_no_model_code`, `test_adapter_emits_no_warning_in_fresh_process`, `test_objectives_equal_result_keys_bit_for_bit`, `test_rebinding_through_adapter_does_not_reach_model`, `test_pickle_round_trips`, `test_cli_equivalence`, `test_cli_missing_data_file`, `test_cli_new_options` | 9.3, 9.4 (every row), 9.5, 9.6, 9.7, 9.11 objective keys, F-0126 A (no warning) |
| `tests/test_bwr_toy_data_copies.py` | 4: `test_copy_is_byte_identical`, `test_folders_hold_the_same_file_names`, `test_message_names_both_files`, `test_released_hashes` | 9.2 |
| `tests/test_toybwr_suite.py` | 1: `test_toybwr_suite_passes_in_own_process` | 9.8 check 4, 10.2 |
| `toybwr/tests/test_isolation.py` | 6: `test_ga_package_is_importable_from_parent`, `test_fresh_process_imports_no_ga_module`, `test_command_line_imports_no_ga_module`, `test_command_line_version_imports_no_ga_module`, `test_static_scan_finds_no_ga_reference`, `test_static_scan_catches_planted_violations` | 9.8 checks 1 to 3, F-0125 A |
| `toybwr/tests/test_regression.py` | 4: `test_data_files_match_baseline`, `test_inputs_bit_identical`, `test_case_bit_identical`, `test_cli_text_bit_identical` | 7.3 model side, at bit-identity |

Some functions are parametrized, so pytest counts more items: on the prototype, `tests` gives 121 passed and 8 skipped (57 of them from the four existing files), and `toybwr/tests` gives 22 passed and 3 skipped. Every skip names a 1.0.0 item and its milestone (M4.3 or M4.4).

## 5. How the patch meets the team branch

The team branch is `toybwr-hardening` in `/home/user/ga-team` (REL-BRANCH-001). Its base is `2de313f9`, the same commit the patch was made against. It holds one commit on top, the M4.1 lock, `ed029b86` ("T-M4.1-7"). QA-REVIEW-M4.1-lock (2.3, 2.4) lists exactly seven files in it:

| Path | SHA-256 | Also in the patch? |
|---|---|---|
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | `16462e6a3f1b18b1b5acf1cefa7f01e6d891ed7c03637eca58a419649f55b999` | **yes, as a new file, same bytes** |
| `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | `1526c53446ae3ff01557b9e6a380d3610e53154b4a7884b73acc771e5e115a9e` | **yes, as a new file, same bytes** |
| `toybwr/tests/data/bwr_toy_adversarial_set.npz` | `a746c233b8d26ba7866883beadfd67e36ce30994b1533c1f00393def175bc5ff` | no |
| `toybwr/tests/data/bwr_toy_batch_set.json` | `c026c66f01761a182cbd44128f65f106f1582b896533e33d303778eac9289e87` | no |
| `tests/make_bwr_regression_baseline.py` | `dbb46c7ff3d768a4f681b14ab10a9318e3b261e021feaac3ca8ae0b41ebb668b` | no |
| `tests/make_bwr_adversarial_set.py` | `899bd686d55e88ebac86a86c946faa2ba444be3413cea43523826f7210a9a86e` | no |
| `tests/test_bwr_toy_regression.py` | `87237e342770a77ac3e207dffdba3b7150de24f8887330f2d358b98c7cec8635` | no |

**`toybwr/tests/data/` holds four data files on the branch, not three.** The D-0018 assignment says three. QA-REVIEW-M4.1-lock 2.3 and 2.4 say four (the two B0 files, the adversarial set and the batch set), and I go by the QA record. The difference does not change what to do.

### 5.1 The one overlap: the two B0 copies

The patch creates `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` and `.npz` as new files. The branch already has both, with the same SHA-256 (COMMIT.txt and QA-REVIEW-M4.1-lock agree). `git apply` refuses a new-file entry whose path already exists ("already exists in working directory"), and then applies nothing. I confirmed this behaviour on a small scratch repository.

**Rule.** Apply the patch without those two entries, and keep the branch's files:

```
git -C /home/user/ga-team apply \
  --exclude=toybwr/tests/data/bwr_toy_regression_baseline_v0.json \
  --exclude=toybwr/tests/data/bwr_toy_regression_baseline_v0.npz \
  /home/user/ga/.devteam/bwr-toy-model/build/prototypes/split/split.patch
```

Then check:
1. `git status --short` shows exactly 15 paths: `M ssga/bwr_toy.py` and 14 new files (rows 2 to 12 and 15 to 17 of section 4).
2. `git hash-object` of each of the 15 files equals the post-image in the patch's `index` line (the check R-M3.5-6 made).
3. `sha256sum` of the two branch B0 files still gives the hashes in section 5. Nothing touched them.
4. The four M4.1 data files are the only files in `toybwr/tests/data/`, and `git diff ed029b86 -- toybwr/tests/data tests/make_bwr_regression_baseline.py tests/make_bwr_adversarial_set.py tests/test_bwr_toy_regression.py` is empty.

Do not regenerate the B0 files and do not copy the prototype's copies over them. The M4.1 files are the lock of record (7.3, 10.3: "the baseline files ... never move").

### 5.2 No other overlap

- The patch's base blob for `ssga/bwr_toy.py` is `486bab0`, the v0 file. The M4.1 commit did not touch it, so the hunk applies as it is.
- The patch adds `tests/test_bwr_toy_adapter.py`, `test_bwr_toy_data_copies.py` and `test_toybwr_suite.py`. The branch's `tests/` files are different names. No file in `tests/` is changed.
- The patch adds `toybwr/__init__.py` and `toybwr/tests/__init__.py`. Before this, `toybwr/` held only data (QA-REVIEW-M4.1-lock 2.4: "no `__init__.py` and no product code"). This is the first product change (5.6), as planned.
- The prototype's tests read the B0 copy by path (`toybwr/tests/data/bwr_toy_regression_baseline_v0.*`), so they read the branch's files. Nothing in the patch lists the folder, so the adversarial set and the batch set do not disturb any test. They are read later by `test_physics.py` and `test_batch_dependence.py` (10.1), which are not part of M4.10's patch.
- The GA-side lock `tests/test_bwr_toy_regression.py` checks `ssga/data/` and, once it exists, `toybwr/data/` (QA-REVIEW-M4.1-lock 2.1). After the patch, `toybwr/data/` exists and holds byte copies, so the lock checks both folders. The M3.5 run of the lock on the split gave 19 passed (callers-check row 6). The branch run is the proof that counts.

### 5.3 Commits

I recommend two commits, so each can be reviewed on its own:
1. **The move.** `split.patch` applied as in 5.1, with no other edit. Its review repeats R-M3.5-6's line `diff` (v0 lines 34 to 611 against `toybwr/model.py` from `DATA_PATH =` to the end gives no output).
2. **The M4.10 text and test fixes.** The docstring items of section 6 and the test items of section 7. No code line outside docstrings and tests changes. Its review compares the two versions of `toybwr/model.py` with `ast` after stripping docstrings: equal.

## 6. The 9.11 neutral-text rule at M4.10

The prototype already meets 9.11 for M3.5: the module docstring of `toybwr/model.py` is neutral, the GA-glue names are only in the adapter, `import toybwr` opens no data file, and the scan finds 0 GA terms. M4.10 adds the two items 9.11 leaves to it (optimizer-neutral-review.md, "Gaps", items 1 and 2):
1. **`decode`, `encode`, `reference_keys`:** the docstrings describe the keys as "an encoding of a loading as a real vector, for optimizers that search a continuous space". The method names stay (frozen).
2. **P:** every method docstring that uses P defines it as "the number of loadings in the batch, 1 or more".

Unchanged on purpose: the command-line description ("random-key vectors"), the table header ("pattern …") and every frozen name (9.11 row "Command line"; R-M3.5-9, "Frozen names"). The adapter's docstring may name the GA; it is GA-side code.

Not M4.10: 1D input to `evaluate_loading` and to `decode` (F-0022 A, `ToyBWRInputError`, `core_data_path`) arrive at M4.3; `MODEL_VERSION`, `__version__`, `RELEASED_DATA_SHA256`, `data_sha256`, `--version`, `--reference` and the `model:` line arrive at M4.4.

## 7. Test items carried from M3.5 QA (F-0173)

R-M3.5-6 raised F-0173. The prototype files still show its items, so I fold them into commit 2, unless the Team Lead has ruled otherwise on F-0173:
1. The three skips without a condition (`test_cli_new_options`, `test_command_line_version_imports_no_ga_module`, `test_released_hashes`) skip only while the 1.0.0 name is missing, like the other 1.0.0 rows. Then they start to run by themselves at M4.4.
2. The 9.4 exception-name row also gets a `ValueError` case (for example a bad `--keys`).
3. The `model` row of the GA-glue test also checks that `toybwr.model` has no `model` attribute and holds no `ToyBWR` instance.
4. `_b0_cli()` fails, rather than returns `{}`, when the B0 file is missing, so the B0 comparison cannot skip silently.
5. The comment on `FRESH_SCRIPT` in `toybwr/tests/test_isolation.py` cites the right finding.

## 8. What the build must show (done when)

The D-0018 assignment points to the task plan's 6.2 for the done-when. I was not given the task plan, so I state the checks the spec and the records require. If 6.2 says more, 6.2 wins.

1. Section 5.1's four checks pass.
2. `python -m pytest tests` on the branch passes, with every skip naming a 1.0.0 item and its milestone. From the records I expect 140 passed and 8 skipped after commit 1 (the prototype's 121 and 8, plus the lock's 19); commit 2 may add one test (7, item 2).
3. `python -m pytest toybwr/tests` passes with `ssga` blocked (prototype: 22 passed, 3 skipped).
4. The lock `tests/test_bwr_toy_regression.py` passes, 19 of 19, and `toybwr/tests/test_regression.py` passes at bit-identity (10.3).
5. `run_bit_identity.py` and `run_callers_check.py`, pointed at an export of the branch, give the same results as `bit-identity.md` (four routes, 200 of 200 arrays, both command lines) and `callers-check.md` (35 of 35). The scripts are in `build/prototypes/split/`.
6. `run_neutral_review.py` on the branch shows 0 GA terms, and the two docstring items of section 6 are in place.
7. All writes are on `toybwr-hardening` in `/home/user/ga-team`, nothing is pushed, and the main checkout is unchanged (REL-BRANCH-001).

## 9. Riskiest assumption

That the split, applied to the branch rather than to a fresh export, still changes no number and breaks no caller. The M3.5 prototype tested the split itself (9.9). What is new here is only the meeting with the M4.1 commit, and section 5 shows the only overlap is two byte-identical files. Check 8.5 tests the assumption on the branch.

## 10. Proposed glossary entries

- **Adapter (`ssga.bwr_toy`):** the GA-side module that re-exports the model's names and holds the GA glue.
- **Re-export:** a name in one module that is the same object as a name defined in another.
- **GA glue:** the code that exists only to serve the GA harness (`model()`, `_f_cost`, `_f_margin`, `BWR_PROBLEMS`, `register` and their helpers).
- **Liftable folder:** a package folder that works when copied alone into another repository (9.12).
