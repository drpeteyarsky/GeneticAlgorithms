---
id: TEST-PLAN-D-0022
type: test-plan
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [REL-BRANCH-001 v2, SPEC-TECH-001 v7.6, SPEC-COMP-M4.5-HOTWORTH v1, SPEC-COMP-M4.12-FINAL v1, CALC-006 v4.1, DOCS-FRAG-M4.8-UC-001 v1, F-0287, F-0296]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, release-manager, liaison, writer]
---

# Test plan D-0022 (hot worth step `2.0.0-dev.1`, final-version prototype, UC-001 snippets)

I wrote this plan for dispatch D-0022. Each row traces to a spec section or an assignment item. Results are in `tests/results-D-0022.md`, and the three prototype notes are in `tests/notes-D-0022-prototypes.md`.

**Terms.**
- **TB, TR:** the frozen GA-side tests `tests/test_bwr_toy.py` and `tests/test_reference_ga.py` (SPEC-TECH-001 5.6, "Risks to check at each step").
- **Commit A, commit B:** the two commits of the hot worth step (SPEC-COMP-M4.5-HOTWORTH 4). A changes data and version; B adds the step baseline.
- **Workspace export:** a `git archive` of a team-branch commit, unpacked outside the repository, so a run cannot touch the repository.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| T1 Prototype: TB and TR on 0.22 | SPEC-TECH-001 5.6 (risks), HOTWORTH 2 changes 1 and 2, 9; T-M4.5-3 | auto | Export `b1f1c6f`; set `control.rod_worth_hot_dk_inf` 0.16 → 0.22 in the six data files (no other edit); `python -m pytest tests/test_bwr_toy.py tests/test_reference_ga.py` in the export | TB and TR files byte-identical to the branch; all pass; the CLI table shows the numbers moved |
| T2 Step baseline generated from commit A | SPEC-TECH-001 7.3 (a), 7.6; HOTWORTH 3, 4 | auto | Export commit A; run the unchanged generator with `--commit <A>` and `--decision` citing #3 (with #16) | `_2.0.0-dev.1.npz` and `.json`; identifier `bwr-toy-2.0.0-dev.1+data.<12 hex>`; B0 unchanged |
| T3 Baseline-metadata test | 7.3 (a), 7.6; HOTWORTH 2, 3 | auto | `toybwr/tests/test_step_baseline_metadata.py` (new) | version, identifier, 40-hex commit, decision #3 and #16, data hashes, B0 bytes unchanged |
| T4 Both lock readers on `_2.0.0-dev.1` | 7.3 "Two readers", 7.6; HOTWORTH 8 item 4 | auto | At commit B, separate processes: `python -m pytest toybwr/tests/test_regression.py`, then `python -m pytest tests/test_bwr_toy_regression.py` | model side 18 passed, 2 skipped; GA side 19 passed |
| T5 Full suites at B | HOTWORTH 8 item 4; done_when of D-0022 | auto | `python -m pytest toybwr/tests`; `python -m pytest tests` | all pass |
| T6 Diagnostics on the B0 cases at `2.0.0-dev.1` | HOTWORTH 8 item 5 | auto | Read `n_solve_unconverged` and `search_converged` arrays of the step baseline | all 0 and all True; counts reported |
| T7 V-13 (b) at `2.0.0-dev.1` | SPEC-TECH-001 6.4 V-13, 6.6; F-0287 option 1 (PROVISIONAL); D-0022 item 3 | auto (notebook) | CALC-006 v4.2 at commit B, all 370 loadings per core | the known exception (764, set 330, hot rodded) and the worst other solve measured and recorded; under option 1 the warm-start bound is the value measured on the version under test |
| T8 Fast V-13 tests at `2.0.0-dev.1` | 6.4 V-13; `toybwr/tests/test_physics.py` | auto | `test_v13a_fast_subset_of_adversarial_set`, `test_v13b_seam_fast_subset` | pass with the bounds that hold for the version under test |
| T9 CALC-009 independent check | SPEC-TECH-001 7.7 items 2 and 9; HOTWORTH 5, 6; T-M4.5-8 | auto (own script) | Recompute the reference-loading table and a sample of differences from both tags; recount solves and iterations at one 11.2 entry point | equal to CALC-009 |
| T10 Final-baseline prototype (P1) | SPEC-TECH-001 7.6 (`_2.0.0`); FINAL 3, 8; T-M4.12-3 | auto | Export commit B; set `MODEL_VERSION` to `2.0.0` only; run the generator; compare every array with `_2.0.0-dev.1` and diff the metadata | every array equal (dtype, shape, bytes); only metadata differs |
| T11 UC-001 snippets | SPEC-BEH-001 UC-001 (B-1.1 to B-1.10) as quoted in the draft; T-M4.8-3 | manual, scripted | Export commit B; run every `python` block of `docs/fragments/M4.8-UC-001.md` in order in one session from the export root (`python - < blocks`); trigger the three error rows of "Common mistakes" | every block runs; each "You should see" holds |
| T12 F-0296 item 4 | F-0296 item 4; SPEC-COMP-M4.4-STAMP 7.1 | auto | `tests/test_bwr_toy_adapter.py::test_lock_metadata_check_names_both` (9 cases), `::test_lock_cites_no_v5` (reads the generator too); mutation: append "SPEC-TECH-001 v5" to the generator in an export | pass; the mutation fails the test |
