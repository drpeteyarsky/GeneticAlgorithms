---
id: TEST-RESULTS-F-0335
type: test-results
author_role: test-engineer
milestone: M5
version: 3
status: in-review
owner: team
inputs: [D-0030, F-0351, NOTE-F-0335 v3, "build/prototypes/F-0335/ (F-0335.patch v3, eleven files)", D-0029, D-0028 (item 2), F-0335 (Team Lead's ruling, option 1), F-0343 (Team Lead's D-0029 ruling, as the Liaison and NOTE-F-0335 v2 give it), F-0344, SPEC-TECH-001 v7.14 (7.4, 9.8), NOTE-F-0335 v2, build/prototypes/F-0335/ (F-0335.patch v2, nine repository files, edge_messages.py, perturb_baseline.py, logs)]
visible_to: [team-lead, engineer, test-engineer, qa-reviewer, writer, liaison]
---

# Results F-0335 review: the Engineer's prepared change to the model-side lock (v3)

**Change note.**
- **v3 (D-0030).** I reviewed `F-0335.patch` v3 for F-0351. It changes three messages in `test_cli.py`, `tests/test_bwr_toy_adapter.py` and `test_physics.py`, and corrects the 7.2 citations to 7.6.
  - I reran every check on fresh exports and agree with the Engineer's reading of "B0" in `test_cli.py:113`.
  - I raised F-0355 (polish).
  - F-0351 is confirmed later, on the commit, together with the "0 in messages" check. A preview of that check is below.
  - The v2 section is kept unchanged below the v3 one.
- **v2 (D-0029).** I reviewed `F-0335.patch` v2, which adds the F-0343 limits and the F-0344 fixes.
  - I reran every check on fresh exports and added checks against SPEC-TECH-001 v7.14 7.4.
  - I confirmed and closed F-0344, and raised F-0351 (polish).
  - The v1 results (D-0028) are kept in brief at the end. Their logs are the files in `tests/logs-F-0335-review/` without the `te-v2-` prefix.
- **v1 (D-0028).** First review.

## Results (v3)

### Verdict (v3)

**Patch v3 passes the same checks as v2.**
- **No pass rule changed.** The v2-to-v3 delta changes only three message strings, the matching GA-side string and four comments. No condition, bound or assert expression changed.
- **The limits are unchanged.** `lock_limits.py` is byte-identical to v2 (same SHA-256).
- **The three F-0351 messages now use user terms** on both sides where there are two.

**I agree with the Engineer's reading of `test_cli.py:113`.**
- In that test the comparison is against `_cli_text("v0")`, so "B0" there means the `_v0` baseline. SPEC-TECH-001 7.6 lists `_v0` as "B0, from main".
- Writing `_2.0.0` in place of "B0" would have named the wrong file. The message is about the running version's baseline, `_<tag>`, holding the same text as `_v0`.
- The new text names both: "_<tag>, the baseline of this model version, holds the same command-line text as _v0, the baseline of the original model". That is correct, and it fits 7.6's rule that B0's text is pinned by name only in tests that check B0 itself.
- `tests/test_bwr_toy_adapter.py` has the same text, so the two tests of that name still match.

I found four more messages with internal ids. A passing 2.0.0 run cannot show them, but a failing verification check can. My D-0029 scan pattern was too narrow to catch them (see F-0355). I raised them as **F-0355** (polish). They do not block the commit.

### What I ran on (v3)

As for v2: fresh `c477d3b` exports (`git archive`), Python 3.13.18, numpy 2.5.3, no `BWR_*` variable set.
- `F-0335.patch` v3 passes `git apply --check` and applies. `diff -r` against the unchanged export shows exactly eleven files.
- Each file is byte-identical to the Engineer's copy in `build/prototypes/F-0335/`. Hashes: `te-v3-patched-files.sha`.
- The Engineer's export folder also holds `__pycache__` folders. They are not in the patch and must not be committed.
- `/home/user/ga-team` stayed clean at `c477d3b`.

### Results table (v3)

Logs are in `tests/logs-F-0335-review/`, prefix `te-v3-`.

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| R3-1 Patch matches the export and applies | D-0030 | Pass | See "What I ran on (v3)". | none |
| R3-2 v2-to-v3 delta is messages and comments only | F-0335 ruling (no pass rule changes); F-0351 | Pass | `diff -ru` of the v2 and v3 trees: `test_cli.py:113` and its adapter twin (message only), `test_physics.py:901` (`LookupError` text; ids moved into a comment) and `:1125` (skip text), and four "7.2" to "7.6" citations in comments and docstrings. `lock_limits.py`, `test_regression.py` code, `conftest.py`, `test_isolation.py` and the other files are unchanged apart from those comments. | none |
| R3-3 Model-only run | SPEC-TECH-001 10.1, 9.8 | Pass | 397 passed, 8 skipped; exit 0; the same 8 user-term skip lines as v2. `te-v3-model-only.log` | none |
| R3-4 Full export, `toybwr/tests` | SPEC-TECH-001 10.1 | Pass | 397 passed, 8 skipped; exit 0. `te-v3-full-toybwr-tests.log` | none |
| R3-5 Full export, `tests` | SPEC-TECH-001 10.1 | Pass | 198 passed, 1 skipped; exit 0. The skip moved from line 691 to line 694 of the adapter test because of the new lines. `te-v3-full-tests.log` | none |
| R3-6 Forced difference with `_v0`'s CLI text, the Engineer's scope | F-0335; F-0351 | Pass | `perturb_baseline.py --cli-from-v0` on scratch copies. Model side, `test_regression.py` and `test_cli.py`: **13 failed**, 24 passed, 2 skipped, as the Engineer reports. Whole-suite lock, `tests/test_bwr_toy_regression.py`: **8 failed**, 11 passed, as reported (5 cases and 3 CLI texts). Both CLI-baseline tests print the new message exactly. `te-v3-forced-model-side-scope.log`, `te-v3-forced-whole-suite.log`, `te-v3-forced-ga-lock-and-adapter.log` | none |
| R3-7 Forced difference, whole `toybwr/tests` | F-0335 | Pass | 14 failed, 383 passed, 8 skipped. The extra failure beyond R3-6 is `test_final_baseline_metadata.py::test_final_baseline_only_allowed_fields_differ`. That is expected, because the scratch `_2.0.0` no longer equals the step baseline. Every failure comes from the perturbation; no other test fails. `te-v3-forced-model-side.log` | none |
| R3-8 Edge messages (`edge_messages.py` v3) | F-0344; F-0351 | Pass | Exit 0, "internal terms found: none", model-only and full. The output is identical, line for line, to the Engineer's logs. It includes the two `test_physics.py` messages. `te-v3-edge-model-only.log`, `te-v3-edge-full.log` | none |
| R3-9 Review tests (`tests/F-0335/test_f0335_explain_difference.py` v3) | F-0335; F-0343; F-0344; F-0351; F-0355 | Pass | 30 passed, 3 xfailed. New in v3: F-0351 message scans of `test_cli.py`, the adapter twin, `_v13_picks` and `test_v13b_seam_fast_subset`; an exact check that both CLI-baseline messages name `_<tag>` and `_v0`; and a strict-xfail test for F-0355. `te-v3-edge-cases.log` | none |
| R3-10 F-0351 checks fail on the v2 texts (control) | F-0351 | Pass (the control fails as intended) | The same review tests run on the v2 tree: exactly the 5 F-0351 checks fail. `te-v3-f0351-negative-control.log` | none |
| R3-11 Wider scan of model-side messages | F-0335 ruling (user terms) | Pass for every message a passing 2.0.0 run can show | I widened the pattern to "V-<n>", "B-<n>", "CALC-", "F-<nnnn>", "AC-", "M<n>.<n>", "D-<nnnn>" and "decision #". Apart from the milestone-gated skips the build note lists, it finds three V-13 failure messages in `test_physics.py` and one batch-dependence message. | F-0355 |
| R3-12 Preview of "0 in messages" for `cost`, `n_fresh`, `n_lim` (informational; the formal check is on the commit) | Writer's inferred text; SPEC-TECH-001 7.4 | Information | On the v3 export, a difference on each key prints `lock tolerance 0: exceeded; reproducibility limit 0: exceeded`. Equal values in another data type print `lock tolerance 0: within; reproducibility limit 0: within (the values are equal; …)`. So the bound prints as `0`, not `0.0`. `te-v3-zero-preview.log` | none |

### Notes (v3)

- When the values are equal (difference 0), the message still says "at loading 0", because `largest_difference` returns the index of the first element. The text is accurate but reads oddly. This has been so since v1. The Writer may want to know it; I raised no finding.
- F-0351 stays `fixed-pending-confirmation`. As the dispatch says, I confirm it on the commit after the tag.

### On the commit (still to do)

1. Rerun R3-3 to R3-5 on the commit.
2. Rerun R3-9, pointed at an export of the commit.
3. Confirm F-0351.
4. Do the formal "0 in messages" check for `cost`, `n_fresh` and `n_lim` against the Writer's text.
5. Record the commit and the counts here as version 4.

## Results (v2)

### Verdict (v2)

**The v2 change passes all three checks the dispatch asks for.**

1. **No pass rule changed.**
   - The model-side lock still fails on any output that is not bit-identical.
   - The whole-suite lock's `compare_case` and `tolerance` are not touched. It still fails on `diff > tol`.
   - The batch-dependence test's bound, `CEILING`, is now `lock_limits.B82_CEILING`. That dict is identical to the old `CEILING` and does not include the diagnostics.
   - One test outcome changes. In a model-only layout, the isolation precondition test now passes with no output instead of skipping. That is the F-0344 fix, and it changes no check: check 1 runs in its own test, as before.
2. **The limits come from one source and match v7.14 7.4.**
   - `toybwr/tests/lock_limits.py` is the only place that defines the lock tolerances, the B-8.2 ceiling, the reproducibility limits and `largest_difference`.
   - The tolerances, the ceiling and the helper code are identical to `c477d3b`.
   - The five limits v7.14 adds are exactly the 7.4 table: `solve_core` `keff` 1e-5, `power_map` 1e-4, `flux_map` 1e-4, and `n_solve_unconverged` and `search_converged` equal (0).
   - Every locked output now has a limit, and every lock tolerance is at or below its limit.
3. **No internal term is left in any message that a 2.0.0 model-only run can show.**
   - The skip lines of the model-only run, and the lock, baseline-selection, blocker and precondition messages, use user terms. The `_baseline_tag` and `_metadata_mismatch` copies match.
   - Three messages that a 2.0.0 run cannot show still use internal terms. The build note does not list them. I raised them as **F-0351** (polish). They do not block the commit.

**F-0344 is confirmed fixed and closed.** I am its finder. My regression tests for it fail on the `c477d3b` texts and pass on v2.

Terms:
- *Lock tolerance:* the largest absolute difference from the baseline that the whole-suite lock accepts for one output (SPEC-TECH-001 7.4).
- *Reproducibility limit:* the B-8.2 ceiling per output, plus the five limits v7.14 7.4 sets from its classes. It is the largest difference allowed between two evaluations of the same input.
- *Model-only run:* `python -m pytest toybwr/tests` in a copy that has `toybwr/` and `requirements.txt` but no GA code.

### What I ran on (v2)

| Item | Value |
|---|---|
| Base | Two fresh exports of `c477d3b769c110826707e58f1c3e891a25f1bb75` (`git -C /home/user/ga-team archive c477d3b \| tar -x`) in a scratch folder: one unchanged, one with the patch. |
| Patch | `build/prototypes/F-0335/F-0335.patch` v2. `git apply --check` passed, then `git apply`. `diff -r` against the unchanged export shows exactly the nine files of the build note. Each file is byte-identical to the Engineer's copy and has the SHA-256 value his note gives (`tests/logs-F-0335-review/te-v2-patched-files.sha`). |
| Model-only export | `toybwr/` and `requirements.txt` copied from the patched export. |
| Spec | SPEC-TECH-001 v7.14 7.4, from the workspace file `01-spec/technical.md`. The copy in my run folder, `inputs/technical.md`, is **v7.13**: it was copied before the Architect's v7.14. I used the workspace file because the dispatch names v7.14. The 7.4 limit table in it is the one I checked against. |
| Environment | Python 3.13.18, numpy 2.5.3, pytest 9.1.1. No `BWR_*` variable set. |
| Worktree | `/home/user/ga-team` stayed clean (`git status --short` printed nothing) and at `c477d3b`. I made no commit and ran no git command that changes state. |

### Results table (v2)

Logs are in `tests/logs-F-0335-review/`.

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| R2-1 Patch matches the export and applies to `c477d3b` | D-0029 | Pass | See "What I ran on". | none |
| R2-2 Moved values are unchanged | F-0335 ruling ("one source, no copy"); SPEC-TECH-001 7.4 | Pass | I parsed the old literals at `c477d3b` with AST and compared them with `lock_limits.py`. `TOLERANCES` and `SOLVE_CORE_TOLERANCES` have the same keys, order, values and types. `B82_CEILING` is the same as the old `CEILING`. The code of `largest_difference` is unchanged apart from its docstring. | none |
| R2-3 New limits match v7.14 7.4 | F-0343; SPEC-TECH-001 v7.14 7.4 (reproducibility-limit table) | Pass | `REPRODUCIBILITY_LIMITS` is `B82_CEILING` plus `n_solve_unconverged` 0 and `search_converged` 0. `SOLVE_CORE_REPRODUCIBILITY_LIMITS` is `keff` 1e-5, `flux_map` 1e-4 and `power_map` 1e-4. Every key that has a lock tolerance has a limit, and each tolerance is at or below its limit (7.4: "must stay at or below the ceiling"). Tests `test_limits_match_v7_14` and `test_batch_dependence_bound_unchanged`. | none |
| R2-4 One source, no copy left | F-0335 ruling | Pass | The tables and the helper are defined only in `lock_limits.py`. The whole-suite lock binds them by path from its own checkout. `test_batch_dependence.py` binds `CEILING is lock_limits.B82_CEILING`. The model-side lock reads the tables through `lock_limits`. | none |
| R2-5 No pass rule changed | F-0335 ruling; SPEC-TECH-001 7.2, 9.9 | Pass | Model-side lock: a message is still added only when `bit_identical` is false, and the test asserts there are none. Whole-suite lock: no comparison or assert changed. Batch-dependence: the same bound. The counts in R2-7 to R2-9 equal `c477d3b`, apart from the one expected change in R2-7. | none |
| R2-6 The two copies of the baseline-selection code match | SPEC-TECH-001 7.6 (one rule on both sides); F-0344 | Pass | The AST of `_baseline_tag` and of `_metadata_mismatch`, without docstrings, is identical in `toybwr/tests/test_regression.py` and `tests/test_bwr_toy_regression.py`. `B0_COMMIT` is the same in both. | none |
| R2-7 Model-only run, `python -m pytest -q -rs toybwr/tests` | SPEC-TECH-001 10.1, 9.8; F-0344 item 1 | Pass | 397 passed, 8 skipped; exit 0. The unchanged commit gives 396 passed, 9 skipped. The isolation precondition no longer skips. The 8 skip lines have no internal term. `te-v2-model-only.log` | none |
| R2-8 Full export, `toybwr/tests` | SPEC-TECH-001 10.1 | Pass | 397 passed, 8 skipped; exit 0. The same as WT-g-1 at `c477d3b`. `te-v2-full-toybwr-tests.log` | none |
| R2-9 Full export, `tests` | SPEC-TECH-001 10.1 | Pass | 198 passed, 1 skipped; exit 0. The same as WT-g-2. `te-v2-full-tests.log` | none |
| R2-10 Forced difference, model side | F-0335 ruling; F-0343 | Pass | The Engineer's `perturb_baseline.py` (v2, six perturbations) on a scratch copy of the `_2.0.0` baseline in the model-only export: 5 failed, 13 passed, 2 skipped. The six messages are word for word those in NOTE-F-0335 v2. `c764_solve_core/keff` now shows `reproducibility limit 1e-05: within`, `c560_solve_core/flux_map` shows `0.0001: exceeded`, and `c764_base/n_solve_unconverged` shows `0: exceeded`. `te-v2-forced-model-side.log` | none |
| R2-11 Forced difference, whole-suite lock | F-0335 ruling (the two locks agree) | Pass | The same perturbation in the full export: 5 failed, 14 passed. It reports exactly the five outputs that the model side marks "lock tolerance …: exceeded". `c240_base/keff`, which is within its tolerance, passes. `te-v2-forced-whole-suite.log` | none |
| R2-12 Edge messages (Engineer's `edge_messages.py`, model-only and full) | F-0344 items 2 and 3 | Pass | Exit 0, "internal terms found: none". The output is identical, line for line, to the Engineer's logs. It covers the missing baseline on both sides, `_v0` on both sides, the import blocker, a shape change, equal values with different bytes, NaN on one side, a changed flag, a `solve_core` map and a key with no bounds. `te-v2-edge-model-only.log`, `te-v2-edge-full.log` | none |
| R2-13 Review tests (automated) | F-0335 ruling; F-0343; F-0344; SPEC-TECH-001 v7.14 7.4 | Pass | 25 passed. File `tests/F-0335/test_f0335_explain_difference.py` (v2). It covers: the boundary of "within" and its agreement with the whole-suite rule; the shape, data-type, -0.0 and NaN cases; the diagnostics at 0; the three `solve_core` limits; a new key; the v7.14 limits; the batch-dependence bound; and the F-0344 regression checks. `te-v2-edge-cases.log` | none |
| R2-14 F-0344 regression tests fail on the old texts (control) | F-0344 | Pass (the control fails as intended) | I put the `c477d3b` copies of `conftest.py`, `test_isolation.py`, `test_regression.py` and `tests/test_bwr_toy_regression.py` into a copy of the patched export. All 6 `test_f0344_*` tests fail there. `te-v2-f0344-negative-control.log` | none |
| R2-15 Internal terms in other model-side messages | F-0335 ruling (user terms); F-0344 | Pass for every message a 2.0.0 run can show | I scanned every skip, fail, raise and assert message in `toybwr/tests/`. The ones left are the milestone-gated skips the build note lists, plus three it does not: `test_cli.py:113` (assert, "B0"), `test_physics.py:901` (`LookupError`, CALC-006 and SPEC ids) and `test_physics.py:1125` (skip, SPEC ids). None can appear in a 2.0.0 run unless something else is already broken. | F-0351 |

### Notes (v2)

- The message texts in NOTE-F-0335 v2 are exact. R2-10 and R2-12 reproduced them word for word.
- After F-0343, "none set for this output" appears only for a key with no entry, which would be a new key. A user of 2.0.0 does not see it.
- The model-only run now shows 8 skip lines, not 9. Guide text that counts the skips, or quotes the old isolation skip, needs to follow.
- The build note and the code comments cite "7.2" for the rule that the two baseline-selection copies stay the same. 7.2 is "Outputs captured". The rule that both readers choose the baseline the same way is in 7.6 ("Which baseline a reader uses"). This is a citation slip only, and I raised no finding for it.
- The build note's "Spec version" section says the workspace spec was v7.13 when the Engineer ran. It is v7.14 now. The values he took from the ruling match v7.14 7.4 (R2-3), so no change is needed.


## v1 results (D-0028), in brief

On `F-0335.patch` v1, all checks passed:
- model-only 396 passed, 9 skipped; `toybwr/tests` 397 passed, 8 skipped; `tests` 198 passed, 1 skipped;
- forced difference: 3 failed on each side, and the two locks agreed;
- 15 review tests passed.

I raised F-0344 then. Logs: `te-model-only.log`, `te-full-toybwr-tests.log`, `te-full-tests.log`, `te-forced-model-side.log`, `te-forced-whole-suite.log`, `te-edge-cases.log` (run with v1 of the review test file), `te-patched-files.sha`.

## Findings

- F-0355 (polish, usability; v3): three V-13 failure messages and one batch-dependence message still name spec ids. It is for the Team Lead and does not block the commit.
- F-0351 (polish; v2): fixed in patch v3. I confirm it on the commit.
- F-0344 (minor, usability): confirmed fixed, **closed**.
