---
id: SPEC-COMP-M4.12-FINAL
type: component
author_role: architect
milestone: M4.12
version: 1.1
status: in-review
owner: team
inputs: ["D-0023 (F-0304 ruling applied to M4.12, F-0305 item 1, decision #17 option (0) provisional)", "findings/F-0304 (with the Team Lead's D-0023 ruling)", "findings/F-0305", "findings/F-0299 (item 3)", "SPEC-TECH-001 (v7.8: 6.6.1, 7.3, 7.4, 7.6)", "SPEC-COMP-M4.5-HOTWORTH (v1.1)", "D-0022 (T-M4.12-2)", "SPEC-TECH-001 (v7.6: 5.5, 5.6, 7.6, 7.7, 9.2, 12)", "SPEC-COMP-M4.5-HOTWORTH (v1)", "SPEC-COMP-M4.4-STAMP (v1.1)", "findings/F-0255", "log/decisions.md (rows 3, 12, 14, 16)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager, liaison]
---

# Component note: the final version 2.0.0 (T-M4.12-2)

## 0. Change note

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
| 3 | `build/calcs/CALC-014-final-version.ipynb` (new) | the cumulative report (section 5) |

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
2. **Commit B:** change 2, generated from a clean checkout of A, after the check of section 3 passes. The lock passes 19 of 19 through both readers against `_2.0.0`. `2.0.0` is tagged on B. This is the lock switch.

CALC-014 (change 3) lands in B or later and runs on the B tag.

**The Team Lead accepted this design (D-0023):** commit A fails the lock on purpose, and commit B is tagged.

## 5. CALC-014 contents

Template C13. v0 against `2.0.0`, on one machine. The v0 side is the v0 export of 7.3; the 2.0.0 side is the B tag. In this order:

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

- Every data file, `RELEASED_DATA_SHA256`, every code path, test, message, generator and reader, except as 6.1 allows.
- `_v0` and `_2.0.0-dev.1` stay in the repository, unchanged.

### 6.1 The exception rule applied to M4.12 (v1.1; F-0304, D-0023)

The Team Lead's exception for the hot worth step (SPEC-COMP-M4.5-HOTWORTH v1.1 7.1) applies to M4.12 in the same way, for the same three changes and nothing else:
- **(a) the reader tolerances:** `n_solve_unconverged` and `search_converged` exact (SPEC-TECH-001 v7.8 7.4);
- **(b) the CLI tests against the running version's baseline** (7.6), which at 2.0.0 is `_2.0.0`;
- **(c) the fast V-13 set picked on the version under test,** which at 2.0.0 also holds the eight 764 maps of SPEC-TECH-001 6.6.1, with their bounds (provisional on decision #17, option (0)).

These three land at M4.5. If they choose by `MODEL_VERSION` and by MAJOR version, as the spec rules say, 2.0.0 needs no test change. If a test keys a rule to the string `2.0.0-dev.1` rather than to MAJOR 2, the Test Engineer may change that key to cover 2.0.0, under this exception, in a commit of its own between A and B. Nothing else in a test, reader or generator changes.

## 7. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. `git diff` from the `2.0.0-dev.1` tag to B lists only the files of section 2, and any test file changed under 6.1 (v1.1).
2. The check of section 3 passes and its output is recorded.
3. At B, `python -m pytest tests` and `python -m pytest toybwr/tests` pass, and the lock passes 19 of 19 through both readers against `_2.0.0` (5.6, "Risks to check at each step"). V-13 is judged as SPEC-TECH-001 v7.8 6.4 V-13 and 6.6.1 say for 2.x: **provisional on decision #17, option (0)** (v1.1).
4. The identifier table of 5.2 gives `bwr-toy-2.0.0+data.<h1>` through both names and both `--version` commands.
5. CALC-014 holds section 5 and has been run end to end.

## 8. Riskiest assumption

That changing the version string alone changes no number. The version string feeds only the identifier, the `model_version` result key and the baseline choice. The test is the check of section 3: every array of the final baseline equals the step baseline's bit for bit.

## 9. For the Writer and the Liaison

- The manual quotes the numbers of 2.0.0 (12, "Versions") and the CALC-012 numbers of section 5 item 9.
- **Provisional on decision #17, option (0) (v1.1).** The manual documents the eight 764 maps of SPEC-TECH-001 6.6.1 for 2.0.0 (SPEC-TECH-001 12).
- Release notes of 2.0.0: results scored before 2.0.0 carry no stamp, or a 1.x or `-dev` stamp; rerun once on 2.0.0 (decision #12 (1); SPEC-COMP-M4.4-STAMP 11).
- The Liaison tells the GA developers and the CPGA thread the final identifier and what changes, once, before the pull request (5.6), from CALC-014 sections 1 to 7 and 10.

## 10. Proposed glossary entries

- **Final baseline:** the regression baseline of the version released to users (2.0.0).
- **Lock switch:** the point at which the regression lock starts to judge against a new baseline; here, when 2.0.0 and its baseline land together.
