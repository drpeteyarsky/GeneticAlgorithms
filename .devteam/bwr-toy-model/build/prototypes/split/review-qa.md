---
id: R-M3.5-6
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v5 (2.1, 9), SPEC-BEH-001 v4 (B-12.10, B-12.11), F-0158, build/prototypes/split/]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---

# QA review R-M3.5-6 of the split prototype: `split.patch` and the split tests (T-M3.5-6)
Verdict: pass with fixes

The patch moves the model code without change, the adapter meets 9.3 including its "must not" list, and the tests have a test for every 9.4 row. I reran the tests: they pass. The fixes are two minor findings on test strength and on the records (F-0173, F-0174). None of them changes a number or blocks M3.5.

**Spec version.** The assignment names SPEC-TECH-001 v4. The copy I was given is v5. In 2.1 and 9, v5 differs from v4 only in the F-0158 wording of 9.3 and 9.4. I reviewed against v5 and say below where this matters.

## 1. The patch moves code without change

I checked this myself and did not rely on the Engineer's notes.

| Check | How | Result |
|---|---|---|
| The patch matches the folder | `git hash-object` of each of the 15 files in the folder, compared with the `index` line of the patch | all 15 equal |
| Rebuilt v0 is the committed file | I applied the `ssga/bwr_toy.py` hunk of `split.patch` in reverse to a scratch copy of the adapter, then hashed the result | `486bab0…`, the pre-image hash the patch names |
| Model code moved without change | `diff` of lines 34 to 611 of the rebuilt v0 against `toybwr/model.py` from `DATA_PATH =` to the end | no difference |
| Only the header of `toybwr/model.py` is new | read it | new docstring and `import json`, `os`, `numpy`. Nothing else |
| CLI moved without change | compared the rebuilt v0 `main` with `toybwr/cli.py::main` | the body is the same except for two lines: `prog` and the `--data` default. 9.7 allows both |
| GA glue unchanged except one line | compared the rebuilt v0 glue with the adapter | the only change is `model()`, which now calls `ToyBWR(DATA_PATH)` instead of `ToyBWR()`. 9.3 item 6 asks for exactly this |
| Data copies | `cmp` of each `ssga/data/` file with its `toybwr/data/` copy | byte-identical (3 of 3) |

One gap in the record: `split.patch` does not hold the two baseline files in `toybwr/tests/data/`. `COMMIT.txt` does not list them either. The export plus the patch therefore does not rebuild a folder in which the tests pass (F-0174).

## 2. The adapter against 9.3

| 9.3 item | What I found | OK? |
|---|---|---|
| 1 Docstring | Says that it is the GA's way in and holds the GA glue. Says that rebinding a model name here does not reach the model (9.5). The harness paragraph moved here from v0 | yes |
| 2 `json`, `os`, `np` | All present. `json` is kept with a `noqa` comment that says why | yes |
| 3 Re-exports | `ToyBWR`, the five physics functions and `_albedo_coeff` come from `toybwr.model`, as the same objects. `core_data_path`, `ToyBWRInputError` and the version names are 1.0.0 items, which 9.3 item 3 places at M4.3 and M4.4 | yes, for M3.5 |
| 4 `Problem` relative import | `from .problems import Problem` | yes |
| 5 `DATA_PATH` | Same line as v0 | yes |
| 6 GA glue | Unchanged except `model()` → `ToyBWR(DATA_PATH)` | yes |
| 7 `main` | `return toybwr.cli.main(argv, default_data=DATA_PATH)`. Same first docstring line as v0 | yes |
| 8 `__main__` block | Same as v0 | yes |
| Decision on `model()` | One cache in the adapter. `toybwr` has no `model()` function, no `_MODEL` and no module-level `ToyBWR` instance (I checked `vars(toybwr.model)`). `toybwr.model` is the submodule | yes (see section 4 on F-0158) |
| Import-time side effects | `import toybwr` opens no data file (I reran `run_neutral_review.py`, and its output equals `neutral-review.log`). `import ssga.bwr_toy` builds the shared model, as v0 does | yes |

**The "must not" list:**
- **Hold model code.** It holds none. The adapter defines only `model`, `_f_cost`, `_f_margin`, `make_problems`, `register` and `main`.
- **Wrap a model function or class.** It wraps none. Every model name is the `toybwr` object itself, which the identity tests prove.
- **Copy an object.** It copies none.
- **Emit a warning.** It emits none. The fresh-process test sees 0 warnings.
- **Read a data file other than through `model()`.** Its only file read is through `model()`. `main` passes the path to `toybwr.cli.main`, as 9.3 item 7 designs.

One observation, not a finding. `import toybwr.cli` leaves a new top-level name, `toybwr`, in `ssga.bwr_toy`. 9.3 does not forbid it, and the completeness rule only asks that v0's names exist.

## 3. The tests against every 9.4 row

All tests are in `tests/test_bwr_toy_adapter.py` unless I name another file.

| 9.4 row | Test | Covered? |
|---|---|---|
| `ToyBWR` | `test_row_toybwr_is_identical` | yes |
| Five physics functions | `test_row_physics_functions_are_identical` | yes |
| `_albedo_coeff` | `test_row_albedo_coeff_is_identical` | yes |
| `core_data_path`, `data_sha256` | `test_row_core_data_path_and_data_sha256` | skips until `toybwr` has the name (M4.3/M4.4); the skip is conditional |
| `ToyBWRInputError` | `test_row_toybwr_input_error` | conditional skip (M4.3) |
| `MODEL_VERSION`, `__version__` | `test_row_model_version` | conditional skip (M4.4) |
| `RELEASED_DATA_SHA256` | `test_row_released_data_sha256` | conditional skip (M4.4). "Nothing may change it at run time" is not tested; M4.4 work |
| `DATA_PATH` | `test_row_data_path_keeps_frozen_value` | yes |
| `main` | `test_row_main_is_adapter_function`, plus the CLI tests | yes |
| GA glue | `test_row_ga_glue_only_in_adapter`, `test_row_ga_glue_module`, `test_model_rule` | yes, on intent (section 4). It is weaker than it could be for `model` (F-0173 item 3) |
| `Problem` | `test_row_problem_is_relative_import` | yes |
| `json`, `os`, `np` | `test_row_module_imports` | yes |
| Attributes, methods, result keys | `test_row_one_class_attributes_methods_keys` | yes |
| Default of `ToyBWR(path=...)` | `test_row_default_path_of_toybwr` | yes |
| `ssga/data/...` copies | `test_row_data_copies_give_identical_models`; `tests/test_bwr_toy_data_copies.py` | yes |
| CLI `python -m ssga.bwr_toy` | `test_cli_equivalence` (7 cases), `test_cli_missing_data_file` | yes. `--version` and `--reference` skip **unconditionally** (F-0173 item 1) |
| Exception type names in the CLI error line | `test_cli_missing_data_file` | partly: only `FileNotFoundError`. There is no `ValueError` case, such as bad `--keys` (F-0173 item 2) |
| Completeness rule (20 v0 names) | `test_completeness_every_v0_name_exists` | yes. The list matches 9.4 word for word |

Other spec items the tests cover: 9.5 rebinding (`test_rebinding_through_adapter_does_not_reach_model`); 9.6 pickling (`test_pickle_round_trips`, including a v0-style `ssga.bwr_toy.ToyBWR` pickle); the 9.11 objective keys (`test_objectives_equal_result_keys_bit_for_bit`); 9.8 checks 1 to 4 (`toybwr/tests/test_isolation.py`, `conftest.py`, `tests/test_toybwr_suite.py`); and the model-side lock at bit-identity (`toybwr/tests/test_regression.py`). The static-scan test also checks that the scan catches violations planted on purpose, which is good practice.

**Weak points (F-0173):**
1. Three tests skip without a condition: `test_cli_new_options` (`--version` and `--reference`), `test_command_line_version_imports_no_ga_module`, and `test_released_hashes`. When the items arrive at M4.4, these tests stay skipped without anyone noticing. The other 1.0.0 rows skip only while the name is missing, which is the right pattern.
2. The 9.4 exception-name row is tested for one exception type only.
3. For `model`, the GA-glue row checks only `inspect.ismodule(toybwr.model)`. Nothing would catch a later `toybwr.model.model()` function or a module-level `ToyBWR` instance (a "cached model"). For the other glue names, the test also checks the submodule. Today both are absent (I checked).
4. `_b0_cli()` returns `{}` when the baseline file is missing, so `test_cli_equivalence` then skips its B0 comparison silently. Together with F-0174, a checkout made from the export plus the patch would hide the comparison.
5. A comment in `toybwr/tests/test_isolation.py` (on `FRESH_SCRIPT`) cites "finding F-0158" for the missing `core_data_path`. F-0158 is about `toybwr.model`. Someone reading the comment would follow the wrong finding.

## 4. F-0158: the "no attribute `model`" row, judged on intent

The test does not check `hasattr(toybwr, "model") is False`, and that is right. On the 2.1 layout, that check cannot pass. The intent of 9.3 and 9.4 is that `toybwr` holds no shared model and no `model()` function. I judge the test on that intent.

- `test_row_ga_glue_only_in_adapter[model]` asserts `inspect.ismodule(toybwr.model)`.
- `test_model_rule` asserts that `toybwr` has no `_MODEL`.
- The other six glue names are checked with `hasattr(toybwr, name) is False`, and also on the submodule.

This meets the intent, and it also meets the v5 wording of the row word for word. I confirmed by hand that `toybwr.model.__name__ == "toybwr.model"`, that the submodule has no `model` attribute, and that it holds no `ToyBWR` instance. The test could guard this better (F-0173 item 3). Confirming F-0158 itself is the Engineer's step (D-0009 group E), not mine.

## 5. Rerun

I ran on Python 3.13.18 and numpy 2.5.3, with one BLAS thread. I set `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`, so nothing was written into the folder. No timing window was open.

| Command (from `build/prototypes/split/`) | Result | Engineer's record |
|---|---|---|
| `python -m pytest -rs tests` | 121 passed, 8 skipped, 31 s | 121 passed, 8 skipped (`full-suite.log`) |
| `python -m pytest -rs toybwr/tests` | 22 passed, 3 skipped, 4 s | 22 passed, 3 skipped |
| `python run_neutral_review.py` | output equal to `neutral-review.log` | — |

Every skip names a 1.0.0 item and its milestone, or a GA-glue case that the GA-side reader checks. The whole suite stays far inside the B-5.1 budget.

I did not rerun `run_bit_identity.py` or `run_callers_check.py`. They read B0 and the CPGA export, which are outside my inputs. The bit-identity claim is covered here by the model-side lock (`toybwr/tests/test_regression.py`, every result, `solve_core` and CLI case byte-equal to the B0 copy), and by my own `diff` of the moved lines.

## 6. House standards

- **Docstrings.** Every module, class and function in the new files has a docstring. `toybwr/cli.py::main` has Args, Returns and Raises.
- **Comments.** They say why, for example on `prog`, the `json` import and the conftest blocker.
- **Voice.** The records are in plain language. One comment cites the wrong finding (F-0173 item 5).

## Findings raised

- **F-0173** (minor, routed to the Engineer): five weak points in the tests (section 3).
- **F-0174** (minor, routed to the Engineer): two gaps in the records. `split.patch` leaves out the baseline files, and the neutral review's M4.3 list leaves out 1D input to `decode`.
