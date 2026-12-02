---
id: TEST-RESULTS-F-0335
type: test-results
author_role: test-engineer
milestone: M5
version: 1
status: in-review
owner: team
inputs: [D-0028 (item 2), F-0335 (Team Lead's ruling, option 1), NOTE-F-0335 v1, build/prototypes/F-0335/ (F-0335.patch, perturb_baseline.py, logs)]
visible_to: [team-lead, engineer, test-engineer, qa-reviewer, writer, liaison]
---

# Results F-0335 review: the Engineer's prepared change to the model-side lock

## Verdict

**The change passes both checks the dispatch asks for.**

1. **It changes no pass rule.** The model-side lock still fails on any output that is not bit-identical. The new text only explains a failure. The whole-suite lock's comparison code (`compare_case`, which fails when `diff > tol`) is not touched.
2. **The tolerances come from one source.** `TOLERANCES`, `SOLVE_CORE_TOLERANCES`, the reproducibility limits and `largest_difference` are defined only in `toybwr/tests/lock_limits.py`. The whole-suite lock, the model-side lock and the batch-dependence test all read them from there. The values and the helper's code are identical to those at `c477d3b`.

I raised one minor finding, **F-0344**. A few model-only messages still use internal terms. The clearest case is the skip reason "…check 1 still runs" in `test_isolation.py`, which every model-only run shows. F-0344 does not affect either check above. The Team Lead decides whether the fix goes into the same commit.

Terms used here:
- *Lock tolerance:* the largest absolute difference from the baseline that the whole-suite lock accepts for one output (SPEC-TECH-001 7.4).
- *Reproducibility limit:* the B-8.2 ceiling of SPEC-TECH-001 7.4, the largest difference allowed between two evaluations of the same loading.
- *Model-only run:* `python -m pytest toybwr/tests` in a copy that has `toybwr/` and `requirements.txt` but no GA code.

## What I ran on

| Item | Value |
|---|---|
| Base | Two clean exports of `c477d3b769c110826707e58f1c3e891a25f1bb75` (`git -C /home/user/ga-team archive c477d3b \| tar -x`) in a scratch folder: one unchanged, one with the patch. |
| Patch | `build/prototypes/F-0335/F-0335.patch`. `git apply --check` passed, then `git apply`. Each of the six patched files is byte-identical to the Engineer's copy in the export. The SHA-256 values match the build note: `tests/logs-F-0335-review/te-patched-files.sha`. `diff -r` against the unchanged export shows only those six files. |
| Model-only export | `toybwr/` and `requirements.txt` copied from the patched export. |
| Environment | Python 3.13.18, numpy 2.5.3. No `BWR_*` variable set. I did not use `taskset`, because these runs check results, not time. |
| Worktree | `/home/user/ga-team` stayed clean (`git status --short` printed nothing) and at `c477d3b`. I made no commit and ran no git command that changes state. |

## Results

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| R-1 Patch matches the export and applies to `c477d3b` | D-0028 item 2 | Pass | See "What I ran on". | none |
| R-2 Moved values are identical | F-0335 ruling ("one source, no copy"); SPEC-TECH-001 7.4 | Pass | I parsed the old literals at `c477d3b` (`TOLERANCES` and `SOLVE_CORE_TOLERANCES` in `tests/test_bwr_toy_regression.py`, `CEILING` in `toybwr/tests/test_batch_dependence.py`) and compared them with `lock_limits.py`. The keys, the key order, the values and the value types are equal. The code of `largest_difference` is the same as the old one, apart from its docstring (AST compare). | none |
| R-3 One source, no copy left | F-0335 ruling | Pass | In the patched export, the tables and `largest_difference` are defined only in `lock_limits.py`. `tests/test_bwr_toy_regression.py` binds `TOLERANCES`, `SOLVE_CORE_TOLERANCES` and `largest_difference` from it, and `test_batch_dependence.py` binds `CEILING`. `tests/test_bwr_toy_adapter.py` still reaches the helper as `lock.largest_difference`. The whole-suite lock loads the file by path from its own folder, so `BWR_REGRESSION_REPO` cannot swap the tolerances. | none |
| R-4 No pass rule changed | F-0335 ruling ("changes no pass rule"); SPEC-TECH-001 7.2, 9.9 | Pass | The model-side lock: a message is still added only when `bit_identical` is false, and the test still asserts that there are no messages. `explain_difference` returns text only. The whole-suite lock: the patch does not touch `compare_case`, `tolerance`, `PROBLEM_TOLERANCES` or any assert. The pass and skip counts in R-5 to R-7 equal those of the unchanged export. | none |
| R-5 Model-only run, `python -m pytest -q -rs toybwr/tests` | SPEC-TECH-001 10.1; F-0335 (wording) | Pass | 396 passed, 9 skipped; exit 0. Same as the build note's count for the unchanged commit. The new skip texts are shown. `tests/logs-F-0335-review/te-model-only.log` | F-0344 (the `test_isolation.py:63` text) |
| R-6 Full export, `toybwr/tests` | SPEC-TECH-001 10.1 | Pass | 397 passed, 8 skipped; exit 0. Same as WT-g-1 at `c477d3b`. `te-full-toybwr-tests.log` | none |
| R-7 Full export, `tests` | SPEC-TECH-001 10.1 | Pass | 198 passed, 1 skipped; exit 0. Same as WT-g-2. `te-full-tests.log` | none |
| R-8 Forced difference, model side | F-0335 ruling (report the largest difference, the lock tolerance and the reproducibility limit) | Pass | I applied the Engineer's `perturb_baseline.py` to a scratch copy of `bwr_toy_regression_baseline_2.0.0.npz` in the model-only export: 3 failed, 15 passed, 2 skipped. The four messages are word for word the build note's examples: within both bounds; above the lock tolerance only; above both; and `solve_core` with no reproducibility limit. Each names the baseline `_2.0.0` and not "B0". `te-forced-model-side.log` | none |
| R-9 Forced difference, whole-suite lock | F-0335 ruling (the two locks agree) | Pass | The same perturbation in the full export: 3 failed, 16 passed. The failures are exactly the three outputs the model side marks "exceeded" (`c240_base/pbpr`, `c560_base/L_efpd`, `c764_solve_core/keff`). `c240_base/keff`, marked "within", passes. `te-forced-whole-suite.log` | none |
| R-10 Edge cases of the explanation (automated) | F-0335 ruling; SPEC-TECH-001 7.4 | Pass | 15 passed. File `tests/F-0335/test_f0335_explain_difference.py`. It checks: a difference equal to the bound is "within", agreeing with the whole-suite rule `diff <= tol` at 0, 5e-8, 1e-7, 1.5e-7 and 1e-3; just above the bound; a shape change; equal values with different bytes (int64 against float64, and -0.0 against 0.0); NaN on one side (inf, exceeded); a 0-d value (no position); a diagnostic key (lock tolerance 0, no reproducibility limit); a `solve_core` map ("at map", its own tolerance); and, by AST, that the whole-suite lock binds the three names from `lock_limits`. `te-edge-cases.log` | none |
| R-11 Message wording against the ruling | F-0335 ruling (user terms; name `_2.0.0`, not "B0") | Pass, with F-0344 | All lock messages in `test_case_bit_identical`, `test_inputs_bit_identical` and `test_cli_text_bit_identical` name `_<tag>`. No "B0" or document id is left in them. I scanned every non-docstring string in `test_regression.py` and `conftest.py`. Internal ids remain in three messages that a normal 2.0.0 run does not show, and in the `test_isolation.py` skip reason, which it does show. | F-0344 |

## Notes for the Writer and the Engineer

- The message texts in NOTE-F-0335 are exact. R-8 reproduced all four example lines word for word.
- The `solve_core` outputs and the diagnostics have no reproducibility limit, so their messages read "none set for this output". F-0343 (Architect) covers this. I did not test any value for those limits.
- `perturb_baseline.py` and my file `tests/F-0335/test_f0335_explain_difference.py` are review aids. Neither is part of the commit.

## After the commit

When the change is committed after the 2.0.0 tag, I will rerun R-5 to R-7 on that commit, together with R-10 pointed at an export of it. I will add the commit and the counts here as version 2.

## Findings

F-0344 (minor, usability): internal terms remain in some model-only messages.
