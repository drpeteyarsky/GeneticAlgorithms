---
id: TEST-PLAN-D-0025
type: test-plan
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [D-0025, F-0311 (item 2), F-0314 (item 2), SPEC-COMP-M4.12-FINAL v1.1, EXT-CPGA-001, REL-BRANCH-001 v3, CALC-006 v4.4, build/prototypes/cpga/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test plan D-0025

Three items: the `_2.0.0` metadata pin (F-0311 item 2), the CALC-006 export cleanup (F-0314 item 2), and the T-M4.9-3 prototype (the CPGA on 2.0.0).

**Assignment wording.** D-0025 item 1 says the test pins "decision #3". SPEC-COMP-M4.12-FINAL 3 says the final baseline cites **decision #16** (with #12 (1)), and F-0311 item 2 says the same; `_2.0.0.json` cites #16 and not #3 (#3 is the hot worth step's decision, in `_2.0.0-dev.1.json`). I followed the spec: the test pins #16 and checks that #3 is not cited. If the Team Lead meant something else by "#3", the test's `test_final_baseline_cites_decision_16` is the one to change.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| D25-1a pair present | FINAL 2 change 2; SPEC-TECH-001 7.6 | auto | `toybwr/tests/test_final_baseline_metadata.py::test_final_baseline_pair_present` | both `_2.0.0` files present from 2.0.0 on |
| D25-1b version and identifier | FINAL 2, 3 | auto | `…::test_final_baseline_version_and_identifier` | `model_version` 2.0.0; identifier `bwr-toy-2.0.0+data.4b40e548443b`; same `+data` part as `_2.0.0-dev.1` |
| D25-1c commit A | FINAL 3, 4 | auto | `…::test_final_baseline_commit_is_commit_a` | `commit` = `7975a4e194021b4c296273541dad18dfcca37a90` (40 hex, not B0) |
| D25-1d decision | FINAL 3 | auto | `…::test_final_baseline_cites_decision_16` | starts with `#16`, cites `#12 (1)`, does not cite `#3` |
| D25-1e data hashes | FINAL 2 ("No data file changes") | auto | `…::test_final_baseline_data_hashes` | the three canonical hashes of the hot worth step |
| D25-1f only allowed fields differ | FINAL 3 (v1.1, F-0305 item 1) | auto | `…::test_final_baseline_only_allowed_fields_differ` | same field set as `_2.0.0-dev.1`; differing fields ⊆ {identifier, model_version, date_utc, commit, decision, environment fields} |
| D25-1g running version | SPEC-TECH-001 7.6 | auto | `…::test_final_baseline_matches_running_version` | at 2.0.0: `ToyBWR().version` = the baseline's identifier; `RELEASED_DATA_SHA256` unchanged |
| D25-1h boundary: before 2.0.0 | FINAL 4 (the file lands at B) | auto | version gate `_at_least_final` | `1.0.0`, `2.0.0-dev.1`, missing version → skip; `2.0.0`, `2.0.1`, `3.0.0-dev.1` → run |
| D25-1i invalid: tampered metadata | FINAL 3 | manual (scratch export) | in an export of HEAD, set `decision` to `#3 hot worth`, `commit` to 40 zeros, `seeds` to `{}`; run the file | 1c, 1d and 1f fail; the rest pass |
| D25-1j suite | FINAL 7 item 3 | auto | `python -m pytest -q toybwr/tests` | all pass; no new skip |
| D25-2a CALC-006 v4.5 numbers | F-0314 item 2 ("No number changes") | manual (notebook) | `CALC006_REPO=/home/user/ga-team CALC006_COMMIT=c477d3b jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 CALC-006-diffusion-verification.ipynb`; diff every code cell's output with v4.4's | 165 of 165 pass; only Setup lines, run times and the version label differ |
| D25-2b CALC-006 export removed | F-0314 item 2 | manual | list `/tmp/calc006-*` before and after the run | no new folder after the run; Results cell prints the folder it removed |
| D25-3a shim draft on 2.0.0 | EXT-CPGA-001 (every line); T-M4.9-3 | auto (draft) | `tests/draft-T-M4.9-3/test_cpga_usage_shim.py`, run in a fresh export of `c477d3b` with the CPGA files of `8f657667efee` | 26 passed |
| D25-3b shim draft control at `2.0.0-dev.1` | T-M4.9-3 (version check is the gate) | auto (draft) | the same file in an export of tag `2.0.0-dev.1` | only the version test fails |
| D25-3c CPGA's own tests on 2.0.0 | EXT-CPGA-001; T-M4.9-3 | auto | `tests/test_cpga.py tests/test_reference_ga.py` in the same export | all pass |
| D25-3d CPGA real runs on 2.0.0 | T-M4.9-3 | manual | `benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3`; `--seed 0`; `--seeds 0 1 2 3 4 --workers 2` | each runs to the end; rewrite/re-decode True |
| D25-3e control: CPGA on its own commit | T-M4.9-3 (method check) | manual | `benchmarks/run_cpga.py --seed 0` in the export of `8f657667efee` | equals the branch's recorded `results/cpga/run_seed0.json` |
| D25-3f GA side with the draft | SPEC-TECH-001 9.8 | auto | `python -m pytest -q tests` in the same export | all pass |
