---
id: REV-M5
type: review
author_role: qa-reviewer
milestone: M5.5
version: 1
status: draft
owner: team
inputs: [D-0011 (M5.5, E1), TEST-RESULTS-M5 v1 (tests/results-M5.md, M5.2), TEST-PLAN-001 v5 (Sections 8.1, 9, 13, 14), /home/user/gatool-proto/m5/p1-map.md (M5.1), F-0173, F-0174, F-0182, F-0188, BRIEF-001 version 2, SPEC-BEH-001 v8, repo at 531e477 (M5 commit) and 981212c (results commit), read only, in my own worktree]
visible_to: [team-lead, test-engineer, engineer, qa-reviewer, liaison, technical-writer, release-manager]
---
# QA review REV-M5 of tests/results-M5.md (M5.2)

Verdict: **pass with fixes**

## Summary (first person)

I reviewed `tests/results-M5.md` against test plan v5. I checked every row against its procedure (Section 13.2) and its pass rule. I checked the AC verdicts against the rows, and I checked the header. I reran three rows in my own worktree at the M5 commit with one worker, and all three reproduced.

The results file is sound. Every number I could check from the file itself adds up. The one Fail (C-5) has its finding (F-0188). The S§9.2 cells on 560 and 764 carry the decision #20 line and no other verdict. The header holds everything Section 13.1 item 7 asks for.

I raise four findings, none of them major, and all of them text fixes to the results file:
- **F-0210 (minor):** the P-8 row and AC-9 read Pass and Met without citing the open F-0173, F-0174 and F-0182.
- **F-0211 (minor):** T37 has no row, and the id-to-node map is not in the file.
- **F-0212 (polish):** the T5 row counts 3 skipped nodes as passed, and T36 names only 2 of its 3 skips.
- **F-0213 (polish):** the Summary and the AC-6 row word the decision #20 line differently from the cells.

No verdict changes. No rerun is needed.

**Commit naming.** The dispatch calls 981212c "the M5 commit". In the repo, 981212c is the **results commit** ("gatool M4.5c: results/gatool/ …"). The M5 commit as test plan v5 Section 13.1 item 3 defines it is **531e477** ("gatool M5: test_plan_m5.py, check_s92.py, check_listings.py"), and 981212c is its ancestor. `test_plan_m5.py` exists only at 531e477, so I ran my spot-checks there (worktree `/home/user/gatool-proto/qa-m5-e1/wt`, detached at 531e477, clean). The results header names both commits correctly.

## Spec compliance

**Header (Section 13.1 item 7).** The header has the M4.5 commit (73bf5bc…), the results commit (981212c…), the M5 commit (531e477…), the docs commit (fab0dbf…), `MODEL_VERSION` 2.2.0 and the three identifiers. Each identifier matches Section 13.1 item 1:
- 240: `bwr-toy-2.2.0+data.ad4809074f80`
- 560: `bwr-toy-2.2.0+data.dcbc85aa4eff`
- 764: `bwr-toy-2.2.0+data.8493e4f321f0`

I confirmed the three hashes with `git rev-parse`. I also confirmed that 981212c is an ancestor of 531e477. **Holds.**

**Every Section 14 id assigned at M5 has a row with evidence.** I went through the Section 14 table procedure by procedure:

| Procedure | Ids | Row present with evidence |
|---|---|---|
| P-0 | Setup; FZ-1 | yes (Setup row; FZ-1 also in P-3) |
| P-1 | T1.a to T1.d, T2 to T15 (8a, 8b, 9a, 9b), T17 (run), T18 to T20, ED-1 to ED-10, T21 to T33, T36, T37, regression tests | all except **T37** (F-0211) |
| P-2 | T16 (with FZ-3b, FZ-4) | yes |
| P-3 | T17 (diff), T34, T35, FZ-1, FZ-5 | yes |
| P-4 | FZ-3a | yes |
| P-5 | C-1, C-1.0 to C-1.5, FZ-6 | yes |
| P-6 | C-2 | yes |
| P-7 | GI-1 | yes |
| P-8 | C-3 (grep part) | yes (verdict wording: F-0210) |
| P-9 | C-5 | yes (Fail, F-0188) |
| P-11 | UW-1 to UW-6; C-4 (M5 part) | yes |

P-10, P-12, P-13 and P-14 are not assigned to the Test Engineer at M5. The results file says so, which is right.

**Each Fail has a finding.** The only Fail is C-5 (P-9), with F-0188. F-0188 is a well-formed docs-gap finding (minor, to the Technical Writer). It separates the real gap (the three `ssga` modules have excerpts only) from four failures that come from the check script itself. It also asks the Team Lead to rule on excerpts. **Holds.**

**The AC-by-AC verdict follows from the rows.**
- AC-1, AC-2, AC-3, AC-6, AC-7 and AC-8 follow from their rows.
- AC-5 cites T37, which has no row (F-0211). T37 does pass: I ran it.
- AC-9's "Met (grep part)" rests on a P-8 Pass that does not apply the plan's literal rule to rows 2c and 6g, and it does not mention F-0182 (F-0210).
- AC-4 cites no FZ-2a. FZ-2a is QA's P-12 item, and AC-3's row says so for its own P-12 items. AC-4's row does not. This is too small for a finding: the verdict is the same either way, because REV-M5-reruns reports FZ-2a.

**S§9.2 on 560 and 764.** Every *not met* cell and the list under the table read "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)". That is the line of test plan v5 Section 8.1 item 2, word for word. No cell is marked met, pass or fail at the S§9.2 level. The FAIL entries are in the part 2 and part 3 columns only, as Section 8.1 item 2 asks. C-1.2 and C-1.3 read "Pass (lines present and equal to the notebook)". That is the check's own result (C-1 pass rule item 1), not an S§9.2 verdict, and the rows say so.

The dispatch's form is "(decision #20)". The cells add "F-0155 to F-0158, closed", which the approved plan requires, so I accept them. The Summary and the AC-6 row use a third form, ", decision 20" (F-0213, polish).

I raise no finding for the cells themselves. That follows Section 8.1 item 2 and decision #20.

**P-8 rows 1b, 1f, 2c, 4 and 6g.** The dispatch allows these to read Fail citing F-0173, F-0174 and F-0182. They read Pass instead, and they do not cite those findings:
- **1b and 1f:** these hold. The P-1 map puts `test_one_pbpr_limit` under T15 and `test_version_and_git_flag` under T19, which settles F-0174's point in practice.
- **2c and 6g:** these pass only on a reading the plan does not give. The reason is in BN-M4.1's T§5 table, and B-6.8's "written reason" is met. But P-8 step 2 asks for a marker and a "Known limitations" reason, which is F-0173's point.
- **4:** this passes on a marker that sits on an unused file (F-0182; I confirmed that `git grep fuel3 531e477 -- gatool ssga tests benchmarks` is empty).

I raise F-0210 so that the row and AC-9 cite the open findings, or read Fail as the dispatch allows. I raise no finding on the substance, because F-0173, F-0174 and F-0182 already cover it.

**Arithmetic I checked from the file:**
- P-1: 667 collected = 656 passed + 6 skipped + 5 deselected; 656 = 569 + 87; 580 + 87 = 667. The six skips are exactly P-1 (c)'s.
- P-5: 374 lines = 24 + 24 + 236 + 24 + 26 + 24 + 12 + 4. The 236 unsettled seeds = 240 − (1 + 2 + 1) settled on 560.
- The 560 part 3 "seeds above" counts are all below 10, so all 12 cells fail. The 764 part 3 failures are `af` and `cp+af`, which agrees with the S§9.2 table.
- P-7: A = 10 + 12 + 11 + 8 + 9 = 50, B = 56, share = 50/106 = 0.472.

## Quality and security

The results file records no commit, push or repo edit, and none shows in the repo: `git status` in my worktree at 531e477 is clean. I found no secrets. The procedures kept new run folders outside the repo, as Section 13.1 item 4 asks.

Two items in "Notes for the Team Lead" are handled without a finding: the UW-5 path (`results/ssga-bwr`) and widening `check_listings.py`. The second is inside F-0188. The first is a fix the Test Engineer can make to their own plan. I accept both.

**Spot-checks (rerun in my worktree at 531e477; BLAS variables 1; one worker; nothing else was running):**
1. **P-3 (T17 diff, T34, T35, FZ-5) and P-0 step 2.**
   - `git merge-base 73bf5bc origin/main` = c705670….
   - The T17, T34 and both T35 diffs print nothing.
   - `git diff --quiet 73bf5bc 531e477 -- gatool ssga toybwr requirements.txt` exits 0.
   - `git diff --stat 88d908d 73bf5bc -- gatool ssga toybwr` gives `cli.py` 22, `runner.py` 5, `settings.py` 11: 25 insertions and 13 deletions.
   - `VERIFIED_240_IDS` is as the row gives it.
   - The P-8 grep finds the same 11 markers.

   **Reproduced.**
2. **P-1, T5 and T37 nodes.** I ran `pytest -q -rs` on T5's four mapped functions plus T37's node. The result was "21 passed, 3 skipped in 39.47 s". That is T5's 23 nodes, 20 passed and 3 skipped at `test_wiring.py:136`, plus T37's 1 node passed. `gatool` and `toybwr` were imported from my worktree, and `MODEL_VERSION` was 2.2.0. **The verdicts reproduce. The T5 count does not** (F-0212).
3. **P-11, UW-3 steps 4 to 6.**
   - `check --variant ss --set ga.n_gen=5 --set fom.sdm.role="appeal" --set fom.pbpr.form="asym" --set ss.top_k_elite=3` exits 0 with config hash **9b064669b49749d9**, W1, W3 (naming the four parameters) and W5 "af+ss".
   - `check --variant ref --set ss.k_mate=3` exits 2 with E6.
   - `check --variant ss --set fom.cost.form="asym"` exits 2 with E11.

   **Reproduced.**

## House standards (docstrings, voice, terms)

The results file is in the first person and in plain language. Each row names its commands, exit codes, counts and log paths. The terms it relies on (results commit, M5 commit, docs commit) are defined in test plan Section 13.1, and the file uses them that way.

The T37 docstring in `test_plan_m5.py` starts with its id and states what it asserts, as test plan Section 1 item 4 requires. I read only that one docstring.

The four new findings are text fixes to the record (F-0210 to F-0213).

## Notebook audit (reproduced: not assigned)

Not assigned in this dispatch. P-5 compares `check_s92.py` with `run_matrix` v2 (374 lines, 0 differences). I did not rerun P-5.

## Test coverage

The P-1 map gives every one of the 52 ids at least one node. Step 3 of the map added tests for three items that had no asserting test (T5 periphery on, ED-8, ED-9), and the map records them.

T37's test asserts all of its Expected column. Rows 1b and 1f of the register (F-0174) are covered by nodes the map places under T15 and T19.

I found no gap in what is tested. The gaps I found are in what is recorded (F-0211, F-0212).

## Load and lean (the load I assumed; lean findings)

The load is one person running the test procedures, with up to 4 worker processes (the dispatch let me use 1). The results file is a record, not product code, so the lean check does not apply to it. M5 changed no product code (P-0 step 2 exits 0, as I confirmed).

## Findings raised

| Id | Type | Severity | Routed to | Item |
|---|---|---|---|---|
| F-0210 | requirement-mismatch | minor | test-engineer | P-8 row and AC-9 read Pass and Met without citing the open F-0173, F-0174 and F-0182. Rows 2c and 6g fail the plan's literal P-8 step 2 rule, and row 4's marker is on an unused file |
| F-0211 | docs-gap | minor | test-engineer | T37 (a Section 14 P-1 id) has no row, although AC-5 cites it. The P-1 id-to-node map is not recorded in the results file |
| F-0212 | docs-gap | polish | test-engineer | The T5 row says 23 passed; 3 of them were skipped (`test_wiring.py:136`). The T36 row omits the adapter tag skip |
| F-0213 | docs-gap | polish | test-engineer | The Summary and the AC-6 row word the decision #20 line differently from the S§9.2 cells |

Not checked: I did not open the logs under `/home/user/gatool-proto/m5/logs/te-b/` or the TE's scripts, because they are not among my inputs. I checked rows other than my three spot-checks against the plan and against the file's own figures only.

## Glossary proposals

None. The results file uses no new terms.
