---
id: NOTE-T-M4.13-6
type: build-note
author_role: engineer
milestone: M4.13
version: 1
status: in-review
owner: team
inputs: [D-0035 (T-M4.13-6), SPEC-COMP-M4.13-CELLS v1, SPEC-TECH-001 v7.18, "log/decisions.md rows 18 to 20", build/prototypes/cells/, release/team-branch.md]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Build note T-M4.13-6: commit A of `2.0.0-dev.2`

## Commit

| Item | Value |
|---|---|
| Commit | `37be9f9eae49e1d448be83e3d9edf4ef9eb477b4` on `toybwr-hardening`, parent `25ca531` |
| Files | `toybwr/model.py` (+45 −15), `toybwr/version.py` (+1 −1); 2 files changed, 46 insertions, 16 deletions |
| Message | `build/logs/T-M4.13-6/msgA.txt` |
| Pushed | no |

- Before the commit, `git status --short` showed only the two files.
- No data file, no other product file and no `.devteam` file is in the commit.

## What changed (SPEC-COMP-M4.13-CELLS 3 and 4)

**Cell rule.** Block = `(i + cs // 2) // cs` in each direction. A cell is bladed when its full-core count is cs × cs.

| core | cells | bladed cells | rod groups | unrodded nodes |
|---|---|---|---|---|
| 240 | 22 | 17 | 10 | 11 |
| 560 | 44 | 39 | 22 | 11 |
| 764 | 62 | 52 | 29 | 14 |

**Attributes.**
- `cell` and `n_cells` follow the new cells.
- `cell_bladed` is new: bool, shape (n_cells,).
- `cell_group` is −1 on unbladed cells.
- `group_onehot` has zero rows for unbladed cells.
- The private attributes are `_node_bladed` and `_cell_assemblies`.
- The constructor asserts that `cell_bladed` agrees on a cell and its diagonal mirror.

**The four places where unrodded nodes stay unrodded.**
1. `rod_fraction` multiplies by `_node_bladed`.
2. The group keys of `critical_search` leave unbladed nodes out, through the zero rows of `group_onehot`.
3. The cold map is `kc - W_cold * _node_bladed`.
4. The stuck-rod score is −inf on unbladed cells.

**Other changes.**
- Node weighting is unchanged.
- The docstrings of the module, the class, `rod_fraction` and `critical_search`, and the cold-SDM comment, are updated.
- `MODEL_VERSION` is `2.0.0-dev.2`. The identifier is `bwr-toy-2.0.0-dev.2+data.4b40e548443b` (240), with the data hashes unchanged.

## Check against the prototype

I evaluated every regression loading of the three cores (`inputs/c<core>_patterns`) on commit A and on the T-M4.13-3 prototype export. All 66 result arrays are bit-identical. So every number in CALC-016 holds for commit A.

## Test runs on a clean export of `37be9f9` (no `BWR_*` set, one BLAS thread by the conftest)

**Overall counts.**

| Run | Result |
|---|---|
| `python -m pytest toybwr/tests` | stops at collection: `test_regression.py` raises `LookupError`, because there is no `_2.0.0-dev.2` baseline (by design) |
| `python -m pytest toybwr/tests --ignore=toybwr/tests/test_regression.py` | 30 failed, 342 passed, 13 skipped |
| `python -m pytest tests` | 9 failed, 200 passed, 1 skipped, 19 errors |
| `python -m pytest tests/test_bwr_toy.py` (TB, B-2.3) | 15 passed, unchanged |

**Failing tests and why.**

| Test(s) | Count | Why | Handled by |
|---|---|---|---|
| `toybwr/tests/test_regression.py` (collection) | 1 | no `_2.0.0-dev.2` baseline | commit B (baseline) |
| `toybwr/tests/test_version.py`: `test_baseline_tag` (6), `test_baseline_tag_fails_without_file` (3), `test_baseline_tag_one_file_of_the_pair_is_not_enough`, `test_metadata_check_names_both` (9), `test_running_version_selects_a_baseline_with_matching_metadata` | 20 | each one imports the lock reader, whose module-level baseline lookup raises `LookupError` for `2.0.0-dev.2` | commit B (baseline) |
| `toybwr/tests/test_cli.py`: `test_random_table_equals_version_baseline` (3 cores), `test_cli_baseline_follows_running_version`, `test_module_entry_point` | 5 | no `_2.0.0-dev.2` baseline | commit B (baseline) |
| `toybwr/tests/test_physics.py::test_v13a_fast_subset_of_adversarial_set` (c240, c560, c764) | 3 | the test rebuilds the cold maps by the old rule: rod worth on every node, any cell stuck. It differs from the model's cold k-eff at set 310: 0.98801 against 0.98604 (240), 0.99707 against 0.97121 (560), 0.99816 against 0.98629 (764) | commit B (cold-map rebuild from the model, CELLS 7) |
| `toybwr/tests/test_physics.py::test_v13b_seam_fast_subset[c764]` | 1 | the new 764 slow maps exceed the stored record: warm 331 1.2594e-4, flat 331 1.2543e-4, warm 340 1.3416e-4. These are the decision #20 values (CELLS 8) | commit B (`V13_MAP_RECORD`, `V13_FAST_SET`) |
| `toybwr/tests/test_cycle.py::test_diagnostics_on_lock_control_variants[mode-sequence]` | 1 | one 240 sequence-mode state (loading 17, state 2) misses `search_tol_dk` by 5.4e-5; `search_converged` flags it correctly. **Not on CELLS 7's list of test changes** | **F-0385** (Team Lead) |
| `tests/test_bwr_toy_regression.py` (all 19, errors at setup) | 19 | no `_2.0.0-dev.2` baseline | commit B (baseline) |
| `tests/test_bwr_toy_adapter.py`: `test_cli_equivalence` (7), `test_cli_baseline_follows_running_version` | 8 | no `_2.0.0-dev.2` baseline | commit B (baseline) |
| `tests/test_toybwr_suite.py::test_toybwr_suite_passes_in_own_process` | 1 | it runs the model suite, which stops at collection (first row) | follows the model suite |

Every failure except F-0385 comes from the missing step baseline or from the two test changes that CELLS 7 lists for commit B.

## Logs

All are in `build/logs/T-M4.13-6/`:
- `A-toybwr.log`
- `A-toybwr-noreg.log`
- `A-tests.log`
- `msgA.txt`
