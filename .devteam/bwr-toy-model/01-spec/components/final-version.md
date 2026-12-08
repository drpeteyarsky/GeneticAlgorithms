---
id: SPEC-COMP-M4.12-FINAL
type: component
author_role: architect
milestone: M4.12
version: 1.5
status: in-review
owner: team
inputs: ["D-0031 (the Team Lead's assignment to the Architect: decision #17 final text, option (0); FINAL v1.5)", "log/decisions.md (row 17, decision #17)", "SPEC-TECH-001 (v7.15: 6.4 V-13, 6.6.1, 12.1.2)", "SPEC-COMP-M4.2-VERIF (v1.4)", "D-0026 (the Team Lead's item 1: the validity rule with named paths; F-0315 closed, the tag on c477d3b)", "SPEC-COMP-M4.9-INTEG (v2: 7.2 item 1)", "QA-REVIEW-M4.9 (v1: 1, 7 item 1)", "D-0025 follow-up (the Team Lead's ruling on F-0315: option (A), relayed by the Liaison)", "findings/F-0315", "D-0025 (FINAL v1.2: F-0311 and F-0314 item 1, F-0314 item 4, F-0309, F-0310 item 4; decision #17 still unanswered)", "findings/F-0309 (with the D-0025 triage note)", "findings/F-0310 (item 4, with the D-0025 triage note)", "findings/F-0311 (with the D-0025 triage note)", "findings/F-0314 (with the D-0025 triage note)", "SPEC-TECH-001 (v7.9: 6.6.1, 6.10)", "SPEC-COMP-M4.2-VERIF (v1.3: 5)", "log/decisions.md (rows 1 to 16; no row 17)", "D-0023 (F-0304 ruling applied to M4.12, F-0305 item 1, decision #17 option (0) provisional)", "findings/F-0304 (with the Team Lead's D-0023 ruling)", "findings/F-0305", "findings/F-0299 (item 3)", "SPEC-TECH-001 (v7.8: 6.6.1, 7.3, 7.4, 7.6)", "SPEC-COMP-M4.5-HOTWORTH (v1.1)", "D-0022 (T-M4.12-2)", "SPEC-TECH-001 (v7.6: 5.5, 5.6, 7.6, 7.7, 9.2, 12)", "SPEC-COMP-M4.5-HOTWORTH (v1)", "SPEC-COMP-M4.4-STAMP (v1.1)", "findings/F-0255", "log/decisions.md (rows 3, 12, 14, 16)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager, liaison]
---

# Component note: the final version 2.0.0 (T-M4.12-2)

## 0. Change note

**v1.5 (dispatch D-0031, 2026-12-02). Decision #17 is recorded: option (0).** Pete chose option (0), "Accept measured, document it" (`log/decisions.md` row 17). The eight 764 maps (sets 330 to 335, 339 and 340) are held to their measured per-map bounds, every other map stays at 1e-4, and the manual and guide state the measured numbers. The provisional option (0) text becomes final. So I removed the "provisional on decision #17" marks. Text only: no change, number, bound, design or verdict of 2.0.0 changes.

| Section | Change | Basis |
|---|---|---|
| 6.1 (c) | The eight maps' bounds: final under decision #17 | decision #17 (row 17) |
| 7 item 3 | V-13 on 2.x: final under decision #17 | decision #17 |
| 9 | For the Writer: final; the manual and the user guide match the wording of SPEC-TECH-001 v7.15 12.1.2 | decision #17; D-0031 |

**What I read for v1.5.** FINAL v1.4, SPEC-TECH-001 v7.14 (6.4 V-13, 6.6.1, 12) and `log/decisions.md` row 17. The change notes of v1.1 to v1.4 stay as written, including their words "provisional" and "still unanswered".

**v1.4 (dispatch D-0026, 2026-12-02).** Text only. F-0315 is closed (option (A)), and T, the tag commit, is now named: `c477d3b`, the Test Engineer's last phase-1 commit. I wrote the Team Lead's validity rule, with its paths named, into 7 item 6. No change, number, design or verdict of 2.0.0 changes. B (`4871a68`) is still the lock switch.

| Section | Change | Basis |
|---|---|---|
| 4, 5, 6.3 | T is `c477d3b` | D-0026 item 1; F-0315 closed (A) |
| 7 item 1 | The B-to-tag diff names its commits: `4871a68` and `c477d3b` | D-0026 item 1 |
| 7 item 6 | Adds the validity rule: `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no exclusion. Any other tag commit goes to the Team Lead first | D-0026 item 1 |

**What I read for v1.4.** FINAL v1.3, SPEC-COMP-M4.9-INTEG v1, SPEC-TECH-001 v7.11, and QA-REVIEW-M4.9. The two names v1.3 said I was not given (the pin test's path and the figure scripts' paths) are still not given to me, so 6.3 keeps its wording.

**v1.3 (D-0025 follow-up, 2026-12-02).** I wrote in the Team Lead's ruling on F-0315: option (A). 2.0.0 is no longer tagged on B. It is tagged on a later commit, T, after the Test Engineer's phase-1 commits. Text only. No change, number, design or verdict of 2.0.0 changes, and the lock switch is still commit B.

| Section | Change | Basis |
|---|---|---|
| 4 | 2.0.0 is tagged on T, not on B. The "Open" paragraph of v1.2 is replaced by the ruling | F-0315 (A) |
| 5 | CALC-014's 2.0.0 side is the 2.0.0 tag (T). Its arrays and data are B's | F-0315 (A) |
| 6, 6.3 (new) | The only files that may change between B and T | F-0315 (A) |
| 7 items 1 and 3; 7 item 6 (new) | Item 1 adds the diff from B to T. Item 3 runs the suite at T. Item 6 is the Release Manager's tag-record check | F-0315 (A) |

**Two names I was not given.** The ruling names the pin test only as "the `_2.0.0` metadata pin test", and the scripts only as "the figure scripts, docs/bwr-toy/manual only" (`5bba80a`). So 6.3 allows that one test file and files under `docs/bwr-toy/manual/` only. The tag record names each file. If the Team Lead wants the exact paths written here, he tells me and I add them.

**v1.2 (dispatch D-0025, 2026-12-02).** I wrote in the Team Lead's D-0025 triage of F-0309, F-0310 item 4, F-0311 item 1 and F-0314 items 1 and 4. These are text changes only. No change, number, design or verdict of 2.0.0 changes.

| Section | Change | Basis |
|---|---|---|
| 2 | Change 3 takes CALC-014's built name, `build/calcs/CALC-014-final-version-report.ipynb`, the name SPEC-TECH-001 6.10 already gives | F-0310 item 4 |
| 4 | Records the commits as built (tag `2.0.0-dev.1` on `94cc5e7`; `d9dfba5`; A `7975a4e`; B `4871a68`). Points to F-0315: the new `_2.0.0` metadata test and where the tag goes | F-0311; F-0315 |
| 6, 6.1 (c) | (c) is the fast V-13 set **recorded per model version** by CALC-006 and read by the test, not a run-time pick | F-0309 item 1; the Team Lead's D-0024 ruling on F-0306 |
| 6.2 (new) | The three test files of `d9dfba5`, changed under the Team Lead's D-0024 rulings, before commit A | F-0311 item 1; F-0314 item 1 |
| 7 item 1 | The diff from the tag to B allows exactly those three test files, and names them | F-0311 item 1; F-0314 item 1 |
| 7 item 3 | The stored fast set; the one extra version-gated skip at 2.0.0, named | F-0309 item 1; F-0314 item 4 |

**Decision #17 is still unanswered** (`log/decisions.md` has no row 17). Every text marked "provisional on decision #17, option (0)" stays as v1.1 wrote it.

**What I read for v1.2.** FINAL v1.1, SPEC-TECH-001 v7.9 (6.6.1, 6.10 and what they cite), SPEC-COMP-M4.2-VERIF v1.3, F-0309, F-0310, F-0311 and F-0314 with their D-0025 triage notes, and `log/decisions.md`. I did not read the code, the tests, the task plan, REL-BRANCH-001 or CALC-014. The commit ids and file names in 4, 6.2 and 7 come from F-0311 and F-0314.

**v1.1 (dispatch D-0023, 2026-12-02).** I wrote in F-0305 item 1 and applied the Team Lead's F-0304 exception rule to M4.12. No change, number or design of 2.0.0 changes.

| Section | Change | Basis |
|---|---|---|
| 3 | Every metadata field that may differ is named (`identifier`, `model_version`, `date_utc`, `commit`, `decision`, and the other fields the generator writes per run). Every array must be byte-identical | F-0305 item 1 |
| 4 | The Team Lead accepted the two-commit design | D-0023 |
| 6, 6.1 (new) | The same exception as SPEC-COMP-M4.5-HOTWORTH v1.1 7.1, for M4.12 | F-0304; D-0023 |
| 7 | Items 1 and 3 follow 6.1; item 3 points V-13 to SPEC-TECH-001 v7.8 6.6.1 (provisional on decision #17) | F-0304; D-0023 |


## 1. What this note is

This note lists the changes that make the final version, `2.0.0`, and fixes the contents of CALC-014, the cumulative report from v0 to 2.0.0 (SPEC-TECH-001 5.6 step 4; 7.7). 2.0.0 is the first version GA users meet (decision #12 (2)). It carries the numbers of `2.0.0-dev.1`, the hot worth step (SPEC-COMP-M4.5-HOTWORTH), because that is the only number-moving step (decision #16).

**Terms.**
- **Final baseline:** the regression baseline pair `bwr_toy_regression_baseline_2.0.0.npz` and `.json` (7.6).
- **Lock switch:** the moment the regression lock starts to judge against the final baseline instead of the step baseline.
- **Step contribution:** how much each number-moving step changes each scoring output (7.7, CALC-014).

## 2. The changes (all of them)

| # | Where | Change |
|---|---|---|
| 1 | `toybwr/version.py`, `MODEL_VERSION` | `"2.0.0-dev.1"` → `"2.0.0"`. `__version__` follows (same object) |
| 2 | `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json` (new) | the final baseline, generated from 2.0.0 by the unchanged generator `tests/make_bwr_regression_baseline.py` |
| 3 | `build/calcs/CALC-014-final-version-report.ipynb` (new; v1.2, the built name, as SPEC-TECH-001 6.10) | the cumulative report (section 5). It is a workspace notebook, not a repository file |

No data file changes, so `RELEASED_DATA_SHA256` stays as `2.0.0-dev.1` set it, and the `+data.<hash>` part of the identifier stays the same. The 240-core identifier becomes `bwr-toy-2.0.0+data.<h1>`, where `<h1>` is the hash the hot worth step set (5.6, "Identifiers in landing order"). No code other than the version string changes.

## 3. The final baseline

- **Numbers (v1.1).** Every array in `_2.0.0.npz` is byte-identical to the same array in `_2.0.0-dev.1.npz`: the same set of keys, and for each key the same shape, the same dtype and the same bytes (`a.tobytes() == b.tobytes()`) (7.6). Byte identity also treats a NaN in the same place as equal, which `np.array_equal` does not.
- **Metadata (v1.1, F-0305 item 1).** These fields of `_2.0.0.json` may differ from `_2.0.0-dev.1.json`, and only these:
  - `identifier`: `bwr-toy-2.0.0+data.…` against `bwr-toy-2.0.0-dev.1+data.…`; the `+data.<hash>` part is the same;
  - `model_version`: `2.0.0` against `2.0.0-dev.1`;
  - `date_utc`: the time of the run;
  - `commit`: commit A of section 4;
  - `decision`: **#16** (the final version authorised at the M3 gate, with decision #12 (1): one final version for GA users), with its note if the format has one;
  - any other field that the generator fills from the run rather than from the model, the data or the case list: the environment fields of SPEC-TECH-001 7.3 (the Python, numpy and scipy versions and the platform). These should match when both baselines are made on the same machine; the check prints them if they do not, but does not stop on them, because the arrays decide.

  Every other field must be equal: in particular the data hashes, the seeds, the case list and the CLI text. If the generator uses other names for these fields, the check uses the generator's names and prints the list of fields it allowed to differ.
- **The check.** Before the lock switch, a short script (or a cell of CALC-014) compares the two pairs as above and prints the result: every array's verdict and every metadata field that differs. If any array differs, or any field outside the list above differs, the Engineer stops and reports it to the Team Lead. The final baseline is not committed until the check passes.
- **All three baselines stay** in the repository: `_v0`, `_2.0.0-dev.1` and `_2.0.0` (7.6).

## 4. The lock switch, and the commits

The readers choose the baseline by `MODEL_VERSION` (SPEC-COMP-M4.4-STAMP 7.1), so the switch needs no reader change. With `MODEL_VERSION` `2.0.0` and the `_2.0.0` files present, both readers take the tag `2.0.0` and check that the identifier's `MODEL_VERSION` part is `2.0.0`. Without the files they stop with the rule-5 message; they never fall back to `_2.0.0-dev.1` or `_v0`.

Two commits on `toybwr-hardening`, as for the hot worth step (SPEC-COMP-M4.5-HOTWORTH 4):

1. **Commit A:** change 1. The lock stops with the rule-5 message for `2.0.0`, by design. A is not tagged.
2. **Commit B:** change 2, generated from a clean checkout of A, after the check of section 3 passes. The lock passes 19 of 19 through both readers against `_2.0.0`. This is the lock switch. *(v1.3: `2.0.0` is no longer tagged on B. It is tagged on T, below.)*

CALC-014 (change 3) is a workspace notebook. It runs on the `2.0.0` tag (T), whose arrays and data are B's (v1.3).

**The Team Lead accepted this design (D-0023):** commit A fails the lock on purpose, and commit B is the lock switch. (v1.3: the tag moved from B to T under the Team Lead's ruling on F-0315.)

**As built (v1.2; F-0311, F-0314).** The tag `2.0.0-dev.1` is on `94cc5e7`. After it come three commits, in this order:
1. `d9dfba5`: the Test Engineer's D-0024 test commit (6.2);
2. `7975a4e`: commit A, `toybwr/version.py` only;
3. `4871a68`: commit B, the two `_2.0.0` baseline files only.

**The tag (v1.3; the Team Lead's ruling on F-0315, option (A)).** `2.0.0` is tagged on **T**, the commit that follows the Test Engineer's phase-1 commits. Between B and T there are only these:
- `5bba80a`: the figure scripts of the manual, under `docs/bwr-toy/manual/` only;
- the `_2.0.0` metadata pin test (F-0311 item 2): one new test file that checks that `_2.0.0.json` gives version 2.0.0, its identifier, a 40-hex commit and decision #16 (3).

Neither moves a number. B stays the lock switch: from B on, the lock passes against `_2.0.0`. T is not a new model version; `MODEL_VERSION` stays `2.0.0`. *(v1.2 left the tag open under F-0315.)*

**T is `c477d3b` (v1.4; D-0026).** T is the Test Engineer's last phase-1 commit, `c477d3b`: B plus `5bba80a` and the pin test. F-0315 is closed. A tag on any other commit goes to the Team Lead first (7 item 6).

## 5. CALC-014 contents

Template C13. v0 against `2.0.0`, on one machine. The v0 side is the v0 export of 7.3; the 2.0.0 side is the `2.0.0` tag (T, v1.3; `c477d3b`, v1.4), whose arrays and data are those of B (7 item 6). In this order:

1. **Change and versions:** decisions #3 (the hot worth), #12 (one final version, one pull request) and #16 (the build as authorised: v0's solver, hot worth 0.22, no per-loading convergence); what changed from v0 (the hardening of 1.0.0, which moves no number, and the hot worth); both identifiers (v0 has none: its commit `2de313f9`) and both commits.
2. **Reference loading, each core:** as 7.7 item 2, v0 / 2.0.0 / difference.
3. **Regression loadings and 300 random-key loadings per core:** as 7.7 item 3, same seeds.
4. **Rank agreement:** as 7.7 item 4.
5. **Core maps (240 core, reference loading):** as 7.7 item 5.
6. **For a solver change:** does not apply. One line: no solve method changed between v0 and 2.0.0 (decision #16).
7. **Comparability statement:** results scored by v0, 1.0.0 or `2.0.0-dev.1` are not mixed with 2.0.0 results in one comparison; the identifier (or its absence, on v0) tells them apart (5.7).
8. **Step contributions:** a table with **one step**, the hot worth step, from CALC-009: the largest and the median change of each scoring output (decision #16; there is no CALC-010 and no CALC-013). One sentence under it: 1.0.0 moves no number (the lock passes against B0), so the one step accounts for the whole v0 → 2.0.0 change.
9. **Batch dependence:** the CALC-012 result of the final version (the M4.12 rerun, 6.9 item 5). The manual quotes these numbers (12).
10. **What one rerun changes:** a short section for GA developers: which outputs move, by how much, how rankings move, and how to tell old results from new by the identifier (5.7).
11. **The final baseline check** of section 3, if it is run as a cell here.
12. **Attached:** CALC-009.

**No speed-up section** (the Team Lead's ruling on F-0251 item 5, D-0015; 7.7). No solver step landed, so CALC-014 times nothing and quotes no timing.

Engineer, checked by the Test Engineer (7.7).

## 6. What does not change

- Every data file, `RELEASED_DATA_SHA256`, every code path, test, message, generator and reader, except as 6.1, 6.2 and 6.3 allow.
- `_v0` and `_2.0.0-dev.1` stay in the repository, unchanged.

### 6.1 The exception rule applied to M4.12 (v1.1; F-0304, D-0023)

The Team Lead's exception for the hot worth step (SPEC-COMP-M4.5-HOTWORTH v1.1 7.1) applies to M4.12 in the same way, for the same three changes and nothing else:
- **(a) the reader tolerances:** `n_solve_unconverged` and `search_converged` exact (SPEC-TECH-001 v7.8 7.4);
- **(b) the CLI tests against the running version's baseline** (7.6), which at 2.0.0 is `_2.0.0`;
- **(c) the fast V-13 set of the version under test, recorded per model version (v1.2; F-0309 item 1; the Team Lead's D-0024 ruling on F-0306).** CALC-006 picks the set by the rule of SPEC-COMP-M4.2-VERIF v1.3 5 and records it as a list of set indexes per core, beside `MAP_RECORD`. `toybwr/tests/test_physics.py` stores the same list beside `V13_MAP_RECORD` and reads it. The test does not pick the set at run time. If no list is stored for the running version, it fails with a message that names CALC-006 (SPEC-TECH-001 v7.9 6.6.1, "The fast V-13 set"). 2.0.0 carries the numbers of `2.0.0-dev.1` (3), so the list recorded for 2.x holds for 2.0.0 (6.6.1 rule 7). On the 764 core that list holds the eight maps of 6.6.1, with their bounds (decision #17, option (0); final in v1.5).

These three land at M4.5; the stored list of (c) landed with `d9dfba5` (6.2). If they choose by `MODEL_VERSION` and by MAJOR version, as the spec rules say, 2.0.0 needs no test change. That includes the stored list of (c): if it is keyed to the string `2.0.0-dev.1` rather than to MAJOR 2, the key change below covers it. F-0311 found that at B every test passes with no 6.1 change. If a test keys a rule to the string `2.0.0-dev.1` rather than to MAJOR 2, the Test Engineer may change that key to cover 2.0.0, under this exception, in a commit of its own between A and B. Nothing else in a test, reader or generator changes.

*v1.1, superseded:* (c) read "the fast V-13 set picked on the version under test", a run-time pick. The Team Lead's D-0024 ruling on F-0306 replaced it with the recorded list (F-0309).

### 6.2 Test changes made before commit A under the Team Lead's D-0024 rulings (v1.2; F-0311 item 1, F-0314 item 1)

The Test Engineer's commit `d9dfba5` lies between the tag `2.0.0-dev.1` and commit A. It changes three test files and nothing else:
- `toybwr/tests/test_cli.py` and `tests/test_bwr_toy_adapter.py`: the F-0302 item 4 and item 5 fixes;
- `toybwr/tests/test_physics.py`: the stored fast V-13 set of F-0306 (6.1 (c)).

The Team Lead dispatched these changes in D-0024. They are not 6.1 changes, and they move no number: they change tests only, and the arrays of `_2.0.0` must still equal those of `_2.0.0-dev.1` byte for byte (3). No other commit may lie between the tag and A.

### 6.3 Changes between commit B and the tag (v1.3; the Team Lead's ruling on F-0315, option (A))

Between B (`4871a68`) and T (`c477d3b`, v1.4), the tagged commit, only these files may change:
- the `_2.0.0` metadata pin test: one new test file, added by the Test Engineer (F-0311 item 2);
- the manual's figure scripts, under `docs/bwr-toy/manual/` only (`5bba80a`).

Nothing else changes: no file under `toybwr/` or `ssga/` other than that one test file, no data file, no baseline, no reader, no generator and no other test. The Release Manager checks this in the tag record (7 item 6).

## 7. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. **The diff (v1.2; F-0311 item 1, F-0314 item 1).** `git diff --name-only 2.0.0-dev.1 B` lists exactly these six files, and no other:
   - from section 2: `toybwr/version.py` (change 1, commit A), and `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json` (change 2, commit B). CALC-014 (change 3) is a workspace notebook, so it is not in the diff;
   - from `d9dfba5` (6.2): `toybwr/tests/test_cli.py`, `toybwr/tests/test_physics.py` and `tests/test_bwr_toy_adapter.py`.

   A test file changed under 6.1 would also be allowed, in its own commit between A and B. None was needed (F-0311). As a cross-check, `git diff --name-only A^ B` lists only the three repository files of section 2 (and any 6.1 file). *(v1.1 allowed "only the files of section 2, and any test file changed under 6.1". That did not cover `d9dfba5`.)*

   **From B to the tag (v1.3; F-0315 (A)).** `git diff --name-only 4871a68 2.0.0` (v1.4: the tag is on `c477d3b`) lists exactly the files that 6.3 allows: the one `_2.0.0` metadata pin test file and the figure scripts under `docs/bwr-toy/manual/` (`5bba80a`). Nothing else.
2. The check of section 3 passes and its output is recorded.
3. At B and again at the `2.0.0` tag (T, v1.3), `python -m pytest tests` and `python -m pytest toybwr/tests` pass, and the lock passes 19 of 19 through both readers against `_2.0.0` (5.6, "Risks to check at each step"). V-13 is judged as SPEC-TECH-001 6.4 V-13 and 6.6.1 say for 2.x: decision #17, option (0) (v1.1; final in v1.5). The fast V-13 test reads the list stored for 2.x (6.1 (c)); it does not rank the 370 loadings at run time (v1.2, F-0309).
   - **Skips (v1.2; F-0314 item 4).** At B, `python -m pytest toybwr/tests` skips the version-gated tests that REL-BRANCH-001 records at `94cc5e7` (7 skips) and **one more**: `toybwr/tests/test_step_baseline_metadata.py::test_step_baseline_matches_running_version`. That test is keyed to `MODEL_VERSION == "2.0.0-dev.1"`, so at 2.0.0 it skips by design, with the reason "checked only while the running version is 2.0.0-dev.1". The step baseline's other metadata tests still run, and the lock readers check the identifier against `_2.0.0`. F-0314 measured 390 passed and 8 skipped on a clean export of B. At T the skips are the same 8. The pin test adds passing tests only (v1.3). The 2.0.0 tag record lists this skip and its reason with the other version-gated skips. Any other new skip is a finding.
4. The identifier table of 5.2 gives `bwr-toy-2.0.0+data.<h1>` through both names and both `--version` commands.
5. CALC-014 holds section 5 and has been run end to end.
6. **The tag record (v1.3; F-0315 (A)).** The Release Manager confirms in the 2.0.0 tag record that the arrays and data are unchanged from B. The check is `git diff 4871a68..2.0.0 -- toybwr ssga`. It must touch only test files, which by 6.3 means only the one pin test file. The record names that file and the `docs/bwr-toy/manual/` files of `5bba80a`, and lists the version-gated skips (item 3).

   **The validity rule (v1.4; D-0026, the Team Lead's rule).** In the same record the Release Manager runs this check and records its output:

   `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt`

   It must list nothing. There is **no exclusion**, not even `toybwr/tests/`. These paths hold "the scripts" of the Team Lead's D-0025 ruling: `benchmarks/`, the generators in `tests/` and the reference GA script.
   - With the tag on `c477d3b`, the list is empty by construction.
   - Any other tag commit goes to the Team Lead first, before it is tagged.
   - This one rule decides two things: whether the M4.9 integration results stand for 2.0.0 (SPEC-COMP-M4.9-INTEG v2 7.2 item 1), and whether the WT-h and pre-check timings count for 2.0.0 (SPEC-TECH-001 v7.12 11.2). If it lists a file, neither counts until the Team Lead rules.

## 8. Riskiest assumption

That changing the version string alone changes no number. The version string feeds only the identifier, the `model_version` result key and the baseline choice. The test is the check of section 3: every array of the final baseline equals the step baseline's bit for bit.

## 9. For the Writer and the Liaison

- The manual quotes the numbers of 2.0.0 (12, "Versions") and the CALC-012 numbers of section 5 item 9.
- **Decision #17, option (0) (v1.1; final in v1.5).** The manual documents the eight 764 maps of SPEC-TECH-001 6.6.1 for 2.0.0, with their measured flux errors, and the user guide states the same numbers in short (SPEC-TECH-001 12). Both match the wording in SPEC-TECH-001 v7.15 12.1.2, and their "PENDING (decision #17)" marks go.
- Release notes of 2.0.0: results scored before 2.0.0 carry no stamp, or a 1.x or `-dev` stamp; rerun once on 2.0.0 (decision #12 (1); SPEC-COMP-M4.4-STAMP 11).
- The Liaison tells the GA developers and the CPGA thread the final identifier and what changes, once, before the pull request (5.6), from CALC-014 sections 1 to 7 and 10.

## 10. Proposed glossary entries

- **Final baseline:** the regression baseline of the version released to users (2.0.0).
- **Lock switch:** the point at which the regression lock starts to judge against a new baseline; here, when 2.0.0 and its baseline land together.
- **Commit A and commit B (of a version step) (v1.2; from F-0311):** commit A changes the version string, so the lock stops on purpose for want of the version's baseline; commit B adds the version's own baseline after the check against the previous baseline, and the lock passes again from there.
- **Version-gated skip (v1.2):** a test that runs only on certain model versions and skips, by design and with a reason naming the version, on the others.
