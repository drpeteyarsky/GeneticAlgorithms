---
id: TEST-PLAN-D-0023
type: test-plan
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [D-0023, F-0304 (with the Team Lead's D-0023 ruling), F-0305, F-0299, F-0300, "SPEC-TECH-001 v7.8 (6.4 V-13, 6.6, 6.6.1, 7.4, 7.6)", "SPEC-COMP-M4.5-HOTWORTH v1.1", "SPEC-COMP-M4.12-FINAL v1.1 (section 3, for F-0305)", "SPEC-COMP-M4.2-VERIF v1.2", "CALC-006 v4.2", REL-BRANCH-001]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test plan D-0023: F-0304 (a) to (c) and the per-map V-13 bounds on 2.x

## Scope

I changed tests only, on the team branch `toybwr-hardening` (worktree `/home/user/ga-team`), after `c0402b6`. No code, data, generator or baseline changes. The Team Lead's D-0023 ruling on F-0304 grants the exception to SPEC-COMP-M4.5-HOTWORTH 7 and 8 for these changes. The per-map bounds follow decision #17 option (0), which is **provisional** until Pete answers.

**Terms.**
- **Fast V-13 set:** the few adversarial loadings per core that `toybwr/tests/test_physics.py` solves for V-13 in every suite run (SPEC-COMP-M4.2-VERIF 5).
- **Per-map bound:** the max |Δφ| a named state-0 hot rodded map may reach, by start type (flat or warm), instead of the 1e-4 rule (SPEC-TECH-001 v7.8 6.6.1).
- **Half-unit bound:** a recorded value plus half a unit of its last recorded digit, so that the test compares at the precision CALC-006 records (1.008e-4 gives 1.0085e-4).

## Commits

| Commit | Item | Files |
|---|---|---|
| `6fbda29` | F-0304 (a) | `tests/test_bwr_toy_regression.py`, `tests/test_bwr_toy_adapter.py` |
| `9eacede` | F-0304 (b) | `toybwr/tests/test_cli.py`, `tests/test_bwr_toy_adapter.py` |
| `52232a0` | F-0304 (c) | `toybwr/tests/test_physics.py` |
| `94cc5e7` | per-map bounds, decision #17 option (0) (provisional) | `toybwr/tests/test_physics.py` |

# Test plan D-0023

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| T1 GA-side lock, every case | SPEC-TECH-001 7.4 (v7.8), 7.6; F-0304 (a) | auto | `python -m pytest -q tests/test_bwr_toy_regression.py` | 19 passed against `_2.0.0-dev.1`; no KeyError on `n_solve_unconverged` or `search_converged` |
| T2 diagnostics are exact in the reader | 7.4 (v7.8); F-0304 (a) regression test | auto | `tests/test_bwr_toy_adapter.py::test_lock_diagnostic_keys_are_exact` (2 cases) | `tolerance` gives 0 for both keys; equal arrays give 0; one changed count or flag exceeds it |
| T3 model-side lock | 7.3, 7.6, 9.9 | auto | `python -m pytest -q toybwr/tests/test_regression.py`, separate process | 18 passed, 2 skipped (the problem triples, GA glue) |
| T4 CLI table equals the running version's baseline | 7.6 (v7.8); B-3.1, B-3.2; F-0304 (b) | auto | `toybwr/tests/test_cli.py::test_random_table_equals_version_baseline` (3 cores), `::test_module_entry_point` | at `2.0.0-dev.1` the `_2.0.0-dev.1` text, byte for byte |
| T5 CLI equivalence of both commands against that baseline | 9.7; 7.6; F-0304 (b) | auto | `tests/test_bwr_toy_adapter.py::test_cli_equivalence` (7 cases) | same bytes from `python -m ssga.bwr_toy` and `python -m toybwr`, equal to the running version's baseline text |
| T6 baseline selection of the CLI tests | 7.6; F-0304 (b) regression test | auto | `test_cli_baseline_follows_running_version`, both sides | tag `v0` with no version or at MAJOR 1, the version's own otherwise; at 2.x the text is not B0's |
| T7 B0 text still pinned | 7.6 ("all baseline files stay"); F-0173 item 4 | auto | `tests/test_bwr_toy_adapter.py::test_b0_cli_fails_when_baseline_missing` | B0 holds CLI text; a missing B0 file fails |
| T8 fast set re-picked on the version under test | SPEC-TECH-001 v7.8 6.6.1; SPEC-COMP-M4.2-VERIF 5; F-0304 (c) regression test | auto | `test_physics.py::test_v13_picks_dr_matches_loading_alone` (3 cores) | the top-DR loading of each solve type on this version is in the set; the batch-ranked hot rodded DR equals the DR of that loading alone to 1e-8 |
| T9 per-map rule | 6.4 V-13, 6.6.1 rules 1 to 3 and 6 (v7.8); D-0023 item 2 | auto | `test_physics.py::test_v13_map_record_rule` | 1.x lists only set 330 (1.008e-4 flat, 1.0296e-4 warm); 2.x lists exactly 330 to 335, 339, 340; bounds are half-unit bounds, never below 1e-4; every other map keeps 1e-4 for both start types |
| T10 V-13 (a), fast | 6.4 V-13; 6.6.1; VERIF 5 assertions 1 to 4 | auto | `test_v13a_fast_subset_of_adversarial_set` (3 cores) | \|Δk\| ≤ 1e-6, fewer than 5,000 iterations, references valid; max \|Δφ\| ≤ 1e-4 except the listed maps, which meet their own flat bound; ARO and cold DRs equal the stored ones |
| T11 V-13 (b), fast | 6.4 V-13; 6.6.1; VERIF 5 | auto | `test_v13b_seam_fast_subset` (3 cores) | as T10 on the seam; a listed map's rod-search solves meet its warm bound if warm started, its flat bound if not; `n_solve_unconverged` = 0 |
| T12 full suites | HOTWORTH 8 item 4 (with the F-0304 exception) | auto | `python -m pytest -q toybwr/tests`; `python -m pytest -q tests` (separate processes) | all pass at the head |
| T13 slow V-13 and the per-map record | 6.4, 6.6, 6.6.1; VERIF 6 | auto (notebook) | CALC-006 v4.3, `CALC006_COMMIT=<head>` | every check passes; the maps above 1e-4 are exactly the listed eight; the (b) values equal the record at 5 significant figures |
| T14 branch rule | F-0264 | auto | `git diff --quiet 2de313f9..HEAD -- .devteam/bwr-toy-model .devteam/sexual-selection-ga` | empty |
| T15 F-0305 confirmation | FINAL 3 (v1.1); HOTWORTH 2 (v1.1); F-0305 | manual | read FINAL v1.1 section 3 and HOTWORTH v1.1 section 2 against the generator's metadata keys (the `_v0` and `_2.0.0-dev.1` JSON files) and `build/calcs/` | FINAL 3 names every field that always differs (`identifier`, `model_version`, `date_utc`, `commit`, `decision`) and the run-filled fields, and asks for byte-identical arrays; HOTWORTH 2 names `CALC-009-before-after-hot-worth.ipynb`, which exists |

## Notes on the form of the per-map tests

- The record is in `V13_MAP_RECORD` (test) and `MAP_RECORD` (CALC-006 v4.3), the same table. CALC-006 v4.3 asserts that the (b) values it measures equal the record at 5 significant figures, so the two cannot drift silently.
- **One 1.x change in form.** The (b) flat bound of set 330 at 1.x is now the half-unit bound 1.0085e-4, as V-13 (a) and CALC-006 already applied it. Before, (b) compared with 1.008e-4 itself. The measured value at 1.0.0 is 1.0076e-4, so no verdict changes.
- On a rod search, only the rodded rows of a listed map get its own bound; the all-rods-out rows keep 1e-4.
