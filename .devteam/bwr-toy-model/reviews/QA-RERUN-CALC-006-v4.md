---
id: QA-RERUN-CALC-006-v4
type: review
author_role: qa-reviewer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [release/team-branch.md, findings/F-0289.md, "build/calcs/CALC-006-diffusion-verification.ipynb (v4.1)", "build/calcs/CALC-004-timing-overhead.ipynb (v2)", "01-spec/technical.md (v7.6)", "01-spec/components/diffusion-verification.md (v1.1)", "01-spec/components/input-checks.md (v1.1)", "team branch toybwr-hardening at b1f1c6f (read only)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, writer]
---

# QA review QA-RERUN-CALC-006-v4 of the D-0021 work: F-0289 confirmation, CALC-006 v4.1 rerun (T-M4.2-8), CALC-004 v2 reading check
Verdict: pass with fixes

| Part | Verdict |
|---|---|
| 1. F-0289 (I raised it) | **Closed.** Items 1, 2, 4, 5 and 6 are fixed on the branch. Item 3 is "no change" by the Team Lead's ruling |
| 2. CALC-006 v4.1 rerun at `b1f1c6f` | **Reproduces.** 136 of 136 checks pass, and every number repeats to every printed digit. The V-13 (b) known exception passes under SPEC-TECH-001 v7.6 6.4 (option 1, provisional) |
| 3. CALC-004 v2 reading check | **The WT-d judged readings follow CHECKS 8.2 and 8.4**, with two wording points (F-0296 item 3) |
| New finding | F-0296 (minor; four items: stale notebook text, a VERIF note behind v7.6, CALC-004 wording, two thin tests). No blocker |

**Terms.**
- **Clean export:** a `git archive` of one commit, unpacked into an empty folder, so the run does not see the shared worktree's uncommitted files.
- **Mutation check:** I break the code on purpose in a scratch copy and confirm that a test fails. If no test fails, the test does not pin that rule.
- **Warm start:** a solve that begins from a previous solve's flux, not a flat one.

## How I worked

- I read the branch with `git log` and `git show`, and changed nothing. Every run used a clean export of `b1f1c6f` in my scratch folder, with `PYTHONDONTWRITEBYTECODE=1` and `-p no:cacheprovider`.
- I ran CALC-006 on a copy of the notebook (`CALC006_COMMIT=b1f1c6f`, `nbconvert --execute`, no timeout). The notebook makes its own `git archive` export. I compared every printed output line of my run with the recorded v4.1 outputs, using a small script.
- I did not repeat any timing (assignment item 3).

## 1. F-0289 confirmation (finder)

Suites at `b1f1c6f` (clean export):

| Command | Result | Test Engineer's report |
|---|---|---|
| `python -m pytest toybwr/tests` | 382 passed, 2 skipped | same |
| `python -m pytest tests` | 195 passed | same |
| `python -m pytest tests/test_bwr_toy_regression.py` (the lock) | 19 passed | — |

The F-0287 failure of `test_v13b_seam_fast_subset[c764]` is gone, because `b1f1c6f` holds the provisional bound.

| Item | What I checked | Result |
|---|---|---|
| 1 (cap rule tests, `3ff36c1`) | I re-ran my two original mutations on the clean export. **Ignoring `rows`** in `_solve` fails `test_cap_count_uses_rows_mapping` and `test_cap_count_of_a_search_solve_goes_to_its_loading`. **Marking every row at the cap** in `_cheb_v0` fails `test_cap_rule_is_per_row` and `test_cap_count_uses_rows_mapping`. The tests follow my hand check (cap 5, `[False, True]`; `rows=[5, 2]` adds at index 2 only) and add useful controls. The search-level test asserts that at least one subset call names rows other than 0..k−1, so it cannot pass vacuously | **Fixed** |
| 2 (metadata check, `aabce6a`, `d7fe51f`, `b0fde01`) | The key fix: `test_running_version_selects_a_baseline_with_matching_metadata` reads `meta["identifier"]`. Failing cases now exist in both readers: a `_v0` with another commit or none; a step baseline of another version, including `2.0.0-dev.10` against `2.0.0-dev.1`; and a step baseline at `2.0.0`. Each case checks that the message names both values. A `_metadata_mismatch` that always returns None fails 5 cases in each reader (I re-ran both mutations). The two reader bodies are identical | **Fixed.** One polish gap: the GA-side test lacks the identifier-only case (F-0296 item 4) |
| 3 (list `phi0`) | Ruled "no change" by the Team Lead (pre-existing, private). The commit message records it | **Accepted as ruled** |
| 4 (E-E05 message) | A float `t` that is not whole now gives the 4.1 form. I also tried cases beyond the new test. A 1D `t` with 2.5 at position 7 gives `got 2.5 at loading 0, position 7`. `inf` at position 3 gives `got inf at loading 0, position 3`. A length-61 float `t` gives the shape message. Whole floats are still accepted. The new test covers 0.5 and NaN at loading 1, position 7 | **Fixed** |
| 5 (docstrings) | `_identifier` has Returns and Raises. Both `_metadata_mismatch` copies have Args and Returns. `_check_sections` to `_check_inventory`, `_positive`, `_numeric`, `_batch` and `_check_params` have Args, Returns and Raises, and so does the inner `need`. `_evaluate_loading` and `_cycle` define P. The texts match the code | **Fixed** |
| 6 ("v5") | `grep "SPEC-TECH-001 v5"` over the export's `.py` files finds only the test that checks for it. The lock and the generator cite 7.1 to 7.4 and 7.6 with v7.5. The generator's stored `spec=` metadata value is data, not a citation. I agree with the Engineer on that | **Fixed.** `test_lock_cites_no_v5` still does not read the generator (F-0296 item 4, polish) |

I set F-0289 to `closed`. The two polish gaps I found are in F-0296, so F-0289 does not need to reopen.

## 2. CALC-006 v4.1 rerun (T-M4.2-8)

**Run.** The Setup cell printed the commit `b1f1c6fd047d3b11602bd79b6fbed5920bac714e` and `MODEL_VERSION` 1.0.0. It printed the identifiers `bwr-toy-1.0.0+data.45cbb63666ac`, `…fc2c1902f102` and `…4aca1f6e3775`, and the adversarial set SHA-256 `a746c233…c5ff`. These are the same as the record. No `ssga` module was imported. The run took 425 s in the notebook (422 s recorded).

**Reproduction.** I compared every printed output line with the recorded v4.1 outputs. Six lines differ, and every one is a wall time or the temporary export path: cell 6 (path), cell 16 (m = 8 solve time 4.28 against 4.38 s), cell 34 (62 against 63 s), cell 42 (214 against 216 s), cell 49 (a 3.3 against 2.7 s solve time) and cell 51 (total run time). **Every verdict, count and number repeats to every printed digit.** The result is 136 measured checks, 136 pass, 0 fail.

**The V-13 (b) exception, judged as SPEC-TECH-001 v7.6 6.4 says (option 1, provisional on decision #17).**
- *The rule.* On the 764 core, set index 330, the state-0 hot rodded map: a warm-started solve is judged against the measured 1.0296e-4, and a flat-started one keeps 1.008e-4. Every other solve keeps 1e-4, and |Δk| ≤ 1e-6 is unchanged. 6.6 makes "a larger |Δφ| than the number for the solve's start type" a failure.
- *The code.* Cell 44 applies this. Warm solves of that map: 5 significant figures (`f"{ww:.4e}"`) ≤ 1.0296e-4. Flat-started GA-path solves of that map, and the seam's own flat solve: 4 significant figures ≤ 1.008e-4. Everything else, the exception's |Δk| included, is judged at 1e-4 and 1e-6.
- *Rounding.* Comparing at the recorded digits follows the same practice as the 1.008e-4 record (VERIF 6.3), and the provisional test constant `V13B_KNOWN_WARM_BOUND = 1.02965e-4` (half a unit of the last digit) matches it.
- *Is the exception confined?* Yes. The exception excludes only that one map and only when the solve type is `hot_rod`. The 764 core's GA-path maximum outside it is 9.783e-5 (set 331), below 1e-4.
- *Measured (rerun).* 4 GA-path solves of the map, all warm-started. The largest |Δφ| is 1.0296e-4 (DR 0.99934), which passes 1.0296e-4. The seam's flat solve gives 1.0076e-4, which passes 1.008e-4. V-13 (a) gives 1.0076e-4. `n_solve_unconverged` is 0 on every core.
- *What the verdict means.* This PASS holds only while decision #17 is open with option 1 planned. Under option 1 the warm bound is the measured value, so this check now catches growth on that map, not the original miss. That is what option 1 means, and the customer owns it (F-0287). I did not re-file F-0287.

**With VERIF v1.1 and CALC-004 v2.** CALC-006 v4.1 meets VERIF 4 to 6.4 in every other respect:
- V-13 (a) and (b) on all 370 loadings per core;
- the exact-eigensolution oracle;
- no reference at its cap, with the largest at 28,204 of 1,000,000;
- the fast set holds every map above 5e-5 (VERIF 8).

VERIF 5 item 2 still says the warm-started solves of the exception keep 1.008e-4. That now conflicts with SPEC-TECH v7.6 (F-0296 item 2). I judged by v7.6, as the assignment says. CALC-004 v2 has no bearing on CALC-006's numbers. Its "solves at cap = 0" in every timed evaluation agrees with CALC-006's `n_solve_unconverged` = 0.

**Notebook audit (House standard 4).** Every C13 section is present: frontmatter table, Purpose, Inputs with sources and units, Assumptions, Method, explained code cells, Results, Conclusions and How to reproduce. The reproduce instructions worked as written. I found four text points, in F-0296 item 1:
- the stale "Not in this version: V-13 (b)" bullet and "v4 reruns…";
- the leftover `(CALC-006 v4)` printed line;
- "to SPEC-TECH-001 v7.5" where the rule applied is v7.6;
- the known-exception rows that print a limit of 0.

None of them changes a verdict.

## 3. CALC-004 v2: do the WT-d judged readings follow CHECKS 8.2 and 8.4?

This is a reading check only. I read the notebook's code and recorded outputs, not the raw files or the timing tooling, which are not among my inputs.

**8.2 (the nine judged paired configurations): yes.**
- Step 2 reruns the appendix planning code and reproduces the note's table: the k × n_s designs 3 × 54, 3 × 43 and 3 × 7, the borrowed configurations under both readings, the larger q_r and the planned 2 × SE. It asserts that the window's `JUDGED` table equals the plan.
- Each series' pair count is at least n_rule, and the sanity cell asserts n ≥ max(7, n_s) and Σ t_R ≥ 10 s.
- M is the mean of the series medians. w̄² is the mean of (RSE_j·m_j)², and SE = √[(σ_p² + w̄²)/k] with σ_c = 0. The verdict is pass when M ≤ 1.10, a clear fail when M − 2·SE > 1.10, and unresolved otherwise. All of this is 11.6.1 (1), (3) as 8.2 cites it.
- The code also applies the χ² check, which falls back to the larger SE on a failure, and D with its SE.
- All nine rows pass, with M from 0.986 to 1.028. Every interval lies below 1.10, and every χ² check and D is within 2 SE.

**8.4 (the checks-alone row): yes.**
- Each core runs at P = 75 and 100, with k = 3. f_i = t_checks/t_eval with the checks as `as_keys` then `as_patterns` (E-E01, E-E04). F is the mean of the series medians, and SE = √[((σ_p·F)² + w̄²)/k] with σ_p relative.
- The rule is pass when F ≤ 0.02, and the stopping rule (≥ 7 pairs, Σ t_eval ≥ 10 s) is asserted.
- The decode share, the `_finish_diagnostics` time and the solves at cap are reported and not judged.
- F runs from 0.009% to 0.056%, all pass.
- I cannot see from the notebook that the two calls of a pair alternate in order (8.4). That lives in the worker, which I was not given. I take it as stated.

**Two wording points (F-0296 item 3, polish).**
1. The Inputs row still says commits after `9f31095` "change tests only". `aabce6a` changed `toybwr/checks.py`. I checked that the changed code (the float branch of E-E05) is on no timed path. `evaluate_patterns` does not call `as_loading`, and the reference GA passes `int` types. So the readings apply to the candidate `b1f1c6f` and nothing needs re-timing. The notebook should say so.
2. The 560 / 75 checks-alone configuration is flagged under 11.1 rule 3, since the replacement series was also above 0.25. Conclusion 5 says so, but the Results table and its last line show a plain "pass". Under rule 3 the Team Lead decides first. The reading passes by more than 100 times the margin either way.

## Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0296 | docs-gap | minor | team-lead (items: test-engineer, architect, engineer) | (1) stale v3/v4 text and a 0 "limit" in CALC-006 v4.1; (2) VERIF v1.1 5 item 2 and 6.3 still hold warm starts to 1.008e-4, against SPEC-TECH v7.6; (3) CALC-004 v2's "tests only" line and the unmarked rule 3 flag; (4) a missing GA-side metadata case, and `test_lock_cites_no_v5` not reading the generator |

## Proposed glossary entries

- **Warm start** (see F-0296).
- **Mutation check:** a deliberate break of the code, in a scratch copy, to confirm that a test fails. It shows that the test pins the rule it names.
