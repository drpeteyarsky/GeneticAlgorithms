---
id: TEST-PLAN-D-0024
type: test-plan
author_role: test-engineer
milestone: M4.12
version: 1
status: in-review
owner: team
inputs: [D-0024, F-0302 (items 1, 4, 5), F-0306 (with the D-0024 triage note and the Architect's resolution), "SPEC-TECH-001 v7.8 and v7.9 (6.6.1, 6.9, 7.3, 7.4, 7.6)", "SPEC-COMP-M4.12-FINAL v1.1", "SPEC-COMP-M4.2-VERIF v1.2 and v1.3 (5)", "CALC-006 v4.3", "CALC-012 v3", REL-BRANCH-001]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test plan D-0024: F-0302 items 1, 4, 5; F-0306; the final baseline and the M4.12 checks

## Scope

I work on the team branch `toybwr-hardening` (worktree `/home/user/ga-team`) and in the workspace notebooks. My repository changes are tests (commit `d9dfba5`) and the final baseline files (commit B, `4871a68`). The Engineer's commit A (`7975a4e`, `MODEL_VERSION` 2.0.0) lies between them.

**Terms.**
- **Commit A / commit B:** the two commits of the final version (SPEC-COMP-M4.12-FINAL 4). A changes `MODEL_VERSION` only, and the lock stops there by design with the rule-5 message. B adds the final baseline `_2.0.0`.
- **Rule-5 message:** the `LookupError` text of `_baseline_tag` for a version with no baseline of its own ("no regression baseline for model version …"; SPEC-COMP-M4.4-STAMP 7.1 rule 5).
- **Fast V-13 set:** the adversarial loadings that `test_physics.py` solves for V-13 (SPEC-COMP-M4.2-VERIF 5). Since F-0306 it is a stored list per MAJOR version, picked by CALC-006.
- **Byte-identical:** same keys, and for each array the same shape, dtype and raw bytes (`tobytes()`).

## Commits and outputs

| Item | Where |
|---|---|
| F-0302 items 4, 5; F-0306 | commit `d9dfba5`: `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py`, `tests/test_bwr_toy_adapter.py` |
| F-0302 item 1; F-0306 record | `build/calcs/CALC-006-diffusion-verification.ipynb` v4.4 (workspace) |
| T-M4.12-6 | commit B `4871a68`: `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json`; check script `tests/check_final_baseline.py` and its output `tests/check_final_baseline-D-0024.out` (workspace) |
| T-M4.12-7 | `build/calcs/CALC-012-batch-dependence.ipynb` v4 (workspace), Part C |
| T-M4.12-10 | `tests/check_calc014.py` and its output `tests/check_calc014-D-0024.out` (workspace), against CALC-014 v1 |

# Test plan D-0024

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| T1 CLI module collects on a version with no baseline | F-0302 item 4; SPEC-COMP-M4.4-STAMP 7.1 rule 5; SPEC-COMP-M4.5-HOTWORTH 4 | auto | `git archive 7ec93ef` (and `7975a4e`) into a temporary folder, copy in the new `test_cli.py`, `python -m pytest -q toybwr/tests/test_cli.py` | no collection error; only the 5 baseline tests fail, each with the rule-5 message; the other 14 pass |
| T2 lazy lookup regression test | F-0302 item 4 | auto | `toybwr/tests/test_cli.py::test_baseline_lookup_is_lazy` | a fake version gives `pytest.fail` with the rule-5 message |
| T3 B0 check on both sides | F-0302 item 5; SPEC-TECH-001 7.6 (F-0304 (b)) | auto | `toybwr/tests/test_cli.py::test_cli_baseline_follows_running_version`, `tests/test_bwr_toy_adapter.py::test_cli_baseline_follows_running_version` | non-`v0` baseline: every core's CLI text differs from B0's, on both sides |
| T4 `_baseline_cli` reuses `_lock()` | F-0302 item 5 | auto | `tests/test_bwr_toy_adapter.py` (whole file) | passes; `tests/` is added to `sys.path` once |
| T5 stored fast V-13 set | F-0306 item 3; SPEC-TECH-001 v7.9 6.6.1 "The fast V-13 set"; VERIF v1.3 5 | auto | `toybwr/tests/test_physics.py::test_v13_fast_set_record` (3 cores); `_v13_picks` raises with a message naming CALC-006 for a MAJOR with no list | the list holds the first loadings, the reference loading, the recorded maps and the ARO and cold `v0_dr` maxima (and on 1.x the hot rodded one) |
| T6 `test_physics.py` time | SPEC-COMP-M4.1-LOCK 4.2 (45 s); F-0306 item 3 | auto | `time python -m pytest -q toybwr/tests/test_physics.py` at `d9dfba5` (2.x) and on an archive of `b1f1c6f` with the new file (1.x) | 56 passed, well inside 45 s |
| T7 CALC-006 v4.4 records and checks the fast set | F-0306; 6.6.1 "The fast V-13 set" items 1 to 3; F-0302 item 1 | auto (notebook) | `CALC006_REPO=/home/user/ga-team CALC006_COMMIT=d9dfba5 jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-006-diffusion-verification.ipynb` | every measured check passes, the 8 "V-13 set" checks included; the 2.x pick equals 6.6.1 item 5 |
| T8 CALC-006 at 2.0.0 repeats `2.0.0-dev.1` | SPEC-TECH-001 6.6.1 rule 7 | auto (notebook copy) | the same command on a scratch copy with `CALC006_COMMIT=4871a68`; compare every printed line except Setup's identifiers, commit, version and run time | every check passes; every number equal |
| T9 four pre-hardening test files unchanged and passing | B-2.3; SPEC-TECH-001 5.6 "Risks to check at each step" | auto | `git diff --quiet 2de313f9 HEAD -- tests/test_bwr_toy.py tests/test_cpga.py tests/test_reference_ga.py tests/test_ssga.py`; `python -m pytest -q` on the four | no difference; all pass |
| T10 final baseline equals the step baseline | SPEC-COMP-M4.12-FINAL 3; SPEC-TECH-001 7.6 | auto | generate `_2.0.0` from `git archive 7975a4e` with the unchanged generator; `python tests/check_final_baseline.py <new dir> toybwr/tests/data` | every array byte-identical; only `identifier`, `model_version`, `date_utc`, `commit`, `decision` differ (environment fields printed if they differ); same `+data` part |
| T11 lock through both readers at B | FINAL 4, 7 item 3; SPEC-TECH-001 7.3 | auto | at `4871a68`: `python -m pytest -q toybwr/tests/test_regression.py`; `python -m pytest -q tests/test_bwr_toy_regression.py` (separate processes) | 18 passed, 2 skipped (problem triples); 19 passed |
| T12 full suites at B | FINAL 7 item 3; 5.6 | auto | `python -m pytest -q toybwr/tests`; `python -m pytest -q tests` | all pass |
| T13 earlier baselines kept | 7.6 "All baseline files stay"; FINAL 3, 6 | auto | `git diff --quiet 1.0.0 HEAD -- …_v0.*`; `git diff --quiet 74505f6 HEAD -- …_2.0.0-dev.1.*` | no difference |
| T14 identifier through both names and both `--version` | FINAL 7 item 4; 5.2 | auto | at B: `toybwr.ToyBWR().version`, `ssga.bwr_toy.model().version`, `python -m toybwr --version`, `python -m ssga.bwr_toy --version` | `bwr-toy-2.0.0+data.4b40e548443b` four times |
| T15 CALC-012 on 2.0.0 | SPEC-TECH-001 6.9 items 3 and 5, 12 (option C); FINAL 5 item 9; decision #16 | auto (notebook) | `CALC012_FINAL=4871a68 CALC012_WORKERS=3 BWR_WORKSPACE=<workspace> jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-012-batch-dependence.ipynb` | sanity checks pass on the final export (counter changes nothing); Part A and B repeat v3; Part C gives the 6.9 item 3 tables and the option C numbers for 2.0.0 |
| T16 CALC-014 check | FINAL 5 (Engineer, checked by the Test Engineer); 7.7 | manual + script | recompute the reference-loading table (7.7 item 2) and the step contribution (FINAL 5 item 8) independently, once CALC-014 exists | equal to CALC-014's printed values |

## Not covered here

- Decision #17 is still provisional on option (0); the per-map bounds and the stored 2.x fast set follow it.
- Tagging 2.0.0 is the Release Manager's task.
