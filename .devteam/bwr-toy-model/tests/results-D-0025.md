---
id: TEST-RESULTS-D-0025
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [TEST-PLAN-D-0025, D-0025, F-0311, F-0314, SPEC-COMP-M4.12-FINAL v1.1, EXT-CPGA-001, CALC-006 v4.5, tests/note-T-M4.9-3.md]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Results D-0025

Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64, no `BWR_*` variables set.

## Commit

| Commit | What | Files |
|---|---|---|
| `c477d3b769c110826707e58f1c3e891a25f1bb75` on `toybwr-hardening` (parent `5bba80a`) | F-0311 item 2: pin the final baseline `_2.0.0` metadata | `toybwr/tests/test_final_baseline_metadata.py` (new, 7 tests) |

Not pushed, no tag, no other file. Tests only; no number moves.

## Counts in `/home/user/ga-team`

| Run | Before (`5bba80a`) | After (`c477d3b`) |
|---|---|---|
| `python -m pytest -q toybwr/tests` | 390 passed, 8 skipped | **397 passed, 8 skipped** |
| `python -m pytest -q tests` | 198 passed, 1 skipped | not rerun in the worktree (the commit changes `toybwr/tests` only). In the export of `c477d3b` with the draft added: 224 passed, 1 skipped, which is the 198 and 1 skip above plus the draft's 26 |

The eight skips are unchanged (F-0314 item 4). The new file adds no skip at 2.0.0.

# Results D-0025
| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| D25-1a | Pass | 7 passed in `test_final_baseline_metadata.py` at `c477d3b` | — |
| D25-1b | Pass | identifier `bwr-toy-2.0.0+data.4b40e548443b` | — |
| D25-1c | Pass | `commit` `7975a4e1…` | — |
| D25-1d | Pass | `decision` begins "#16 (log/decisions.md row 16 …), with #12 (1) …"; no `#3` | — (assignment said "#3"; see the test plan) |
| D25-1e | Pass | hashes `4b40e548…`, `563ac062…`, `7aee4f65…` | — |
| D25-1f | Pass | fields that differ from `_2.0.0-dev.1`: commit, date_utc, decision, identifier, model_version | — |
| D25-1g | Pass | `ToyBWR().version` = baseline identifier | — |
| D25-1h | Pass | gate: 1.0.0 F, 2.0.0-dev.1 F, 2.0.0 T, 2.0.1 T, 3.0.0-dev.1 T, None F | — |
| D25-1i | Pass | tampered copy: 3 failed (commit, decision, allowed fields), 4 passed | — |
| D25-1j | Pass | 397 passed, 8 skipped | — |
| D25-2a | Pass | CALC-006 v4.5 at `c477d3b`: 165 of 165; cell-by-cell output diff against v4.4: only Setup (folder, commit, version, identifiers), run times and the `V13B_LINE` label differ; 467 s | — |
| D25-2b | Pass | Results cell: "removed the temporary export /tmp/calc006-ybgad0we"; `/tmp/calc006-*` list identical before and after (14 older folders, not mine to remove) | — |
| D25-3a | Pass | 26 passed on 2.0.0 | — |
| D25-3b | Pass | at `2.0.0-dev.1`: 25 passed, 1 failed (`test_running_version_and_identifier` only) | — |
| D25-3c | Pass | 30 passed | — |
| D25-3d | Pass | short 1.8 s; seed 0 52 s; five seeds 212 s on 2 workers; all end normally | F-0317 (results carry no identifier) |
| D25-3e | Pass | rerun equals the recorded `run_seed0.json`, except one history key (`best_dmax`) the recorded file lacks | — |
| D25-3f | Pass | 224 passed, 1 skipped | — |

## F-0311 item 2 and F-0314 item 2: confirmation status

- **F-0311 item 2:** done in `c477d3b`. The triage note says QA confirms; I leave the status to QA.
- **F-0314 item 2:** done in CALC-006 v4.5. The finder (QA) confirms.

## Notes

- **CPGA commit integrated against:** `8f657667efee7e564e8d437bc19a70f54c65aa90`. I was not given T-M4.9-11, so I took it from `build/prototypes/cpga/COMMIT.txt` and confirmed with `git ls-remote origin` that it is still the branch tip and `refs/pull/10/head`. Details in `tests/note-T-M4.9-3.md`.
- **Input not found:** `01-spec/components/integration.md` does not exist at the repository root (`/home/user/ga/01-spec` does not exist) or in the workspace's `01-spec/components/`. I worked without it.
