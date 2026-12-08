---
id: QA-REVIEW-M4.9b
type: review
author_role: qa-reviewer
milestone: M4.9b
version: 2
status: in-review
owner: team
inputs: ["D-0036 (T-M4.9b-7, T-M4.13-11)", "D-0034 (T-M4.9b-7 text)", "SPEC-COMP-M4.9-INTEG v2 (S-1 to S-6, I-1 to I-7, 7.2)", "SPEC-TECH-001 v7.19 (11.2, 11.6.1)", "SPEC-COMP-M4.13-CELLS v1.2 (7)", "commits 45b12b1, 48d33fd and dbafa59 (T2) on toybwr-hardening; tag 2.0.0 (object 40c85f2)", tests/T2-bit-identity-D-0036.md, "release/team-branch.md (REL-BRANCH-001 v5.2)", "tests/TEST-RESULTS-2.0.0.md v3 (section L)", build/notes/T-M4.9b-4.md, "build/logs/D-0036-eng/S-3.txt", "build/calcs/CALC-004-timing-overhead.ipynb v4 (part C), as saved 09:07:55Z; v2 of this review: as saved 09:22:16Z, SHA-256 a106b8bc…", "build/prototypes/solver/checks-T-M4.9b-6/ (raw files, v2)", "build/prototypes/solver/wth-T-M4.9b-6/ (raw files and slots)", "CPGA commit 8f657667 (git archive, read only)", "main 2de313f9 (git archive of ssga, read only)", QA-REVIEW-M4.9, QA-REVIEW-M4.13]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.9b of the T2 build: integration rerun, WT-h on T2 and WT-g (T-M4.9b-7)
Verdict: pass with fixes (v1). **Pass** (v2, section 8): the checks-alone row is re-timed on T2 and passes, and F-0392 is fixed and closed.

## 1. Summary

I reviewed the final 2.0.0 build, T2 (`dbafa5964614b95a5d227829987c99d0d2407fb8`), with the tag `2.0.0` (object `40c85f21889bb37e4d1f63ab21a8f2b65e76591e`).

| Area | Verdict | Why |
|---|---|---|
| The three commits after `bd7a810` and the T2 bit-identity | pass | `45b12b1` changes docstrings only (my own AST compare). `48d33fd` changes only `MODEL_VERSION`. T2 changes only the `_2.0.0` baseline and its pin test. All 218 arrays of `_2.0.0` are byte-identical to `_2.0.0-dev.2` (my own compare). Data files unchanged |
| Suites at T2 | pass | My rerun on a fresh export: 406 passed, 8 skipped (model side) and 228 passed, 1 skipped (GA side). Both lock readers, TB and the pin test pass. These are the same counts as the TE and the RM recorded |
| Tag and REL-BRANCH v5.2 | pass | The tag is annotated, on T2, and cites decisions #17 to #20. The record matches git. The validity rule after T2 is written down |
| Integration rerun (NOTE-T-M4.9b-4) | pass | Every item met its pass rule. I repeated S-2 and S-4, and they match the note. I-5 was rightly not rerun (the CPGA tip has not moved) |
| CALC-004 v4 part C: the pre-check and the nine WT-h rows | pass, with a polish fix (F-0392) | I recomputed the pre-check and all nine judged rows from the raw files with my own code, and every number matches. All nine pass c ≤ 1.10. The header still describes part B only (F-0392) |
| CALC-004 v4 part C: the checks-alone row | **pass** (v2) | The code-path argument correctly finds that the row cannot carry over, so the row was re-timed alone on T2. I recomputed all six rows from the raw files; the worst upper end is 0.114% against the 2% bar (section 8) |
| WT-g on T2 (TEST-RESULTS v3, section L) | pass | 114.1 s against 300 s. My counts match L-1 to L-4 |

**How I worked.**
- I made no git writes.
- In `/home/user/ga-team` I ran only `status`, `log`, `show`, `diff`, `cat-file`, `rev-parse`, `tag -l` and `archive`. HEAD is `dbafa59` and the worktree is clean.
- In `/home/user/ga` I ran only `archive` and `ls-remote`.
- All runs were on `git archive` exports in my scratch folder, with one BLAS thread and no `BWR_*` variable set.
- I wrote only this review, F-0392, and the confirmation notes in F-0377, F-0378, F-0385 and F-0387.

## 2. The commits after `bd7a810`, and T2's bit-identity

`git log --oneline bd7a810..dbafa59` lists three commits, as REL-BRANCH v5.2 records.

| Check | How | Result |
|---|---|---|
| `45b12b1` is docstrings only (F-0387 (d)) | My own script: I parsed `ssga/reference_ga.py` at `bd7a810` and at T2, removed the module, class and function docstrings, compared `ast.dump`, and compared the comment tokens | AST equal without docstrings. The full AST differs (the docstrings). The comments are equal. So no code line and no comment changed |
| The new docstrings are true | Read against the cell map I checked in QA-REVIEW-M4.13 | Correct. The crossover regions are `m.cell` / `m.n_cells`; a quarter-core cell holds 1, 2 or 4 nodes; every cell is a region, bladed or not; the GA does not read `cell_bladed` |
| `48d33fd` is the final commit A | `git show` | Only `toybwr/version.py`: `MODEL_VERSION` `2.0.0-dev.2` → `2.0.0` |
| T2 changes tests and baseline only | `git show --stat dbafa59` | `_2.0.0.npz` and `.json`, and `toybwr/tests/test_final_baseline_metadata.py` |
| Bit-identity `_2.0.0` against `_2.0.0-dev.2` | My own compare on the T2 export: names, dtype, shape and `tobytes()` | 218 of 218 equal |
| Baseline metadata | Compared the two `.json` files | Same keys. Only `commit`, `date_utc`, `decision`, `identifier` and `model_version` differ, as `tests/T2-bit-identity-D-0036.md` says. `commit` is `48d33fd…`. `decision` cites #16, #12 (1) and #18 to #20 |
| `_2.0.0-dev.2` itself is untouched | `cmp` between the `bd7a810` and T2 exports | byte-identical |
| Pin test | Read the diff | `STEP` becomes `2.0.0-dev.2`, `COMMIT_A` becomes `48d33fd…`, and the test now also requires "#18 to #20". The docstrings agree. 7 passed |
| Data | `diff -rq` of the `bd7a810` and T2 exports | Only the five files above differ. No data file differs, so the identifier stays `bwr-toy-2.0.0+data.4b40e548443b` |

**The TE's record** (`tests/T2-bit-identity-D-0036.md`) is correct in every point I checked.

## 3. Suites, tag and branch record

**My suite runs on the T2 export:**

| Run | Result |
|---|---|
| Identifier: `ToyBWR().version`, `ssga.bwr_toy.model().version`, `python -m toybwr --version` | `bwr-toy-2.0.0+data.4b40e548443b`, all three |
| `pytest -q -rs toybwr/tests` | 406 passed, 8 skipped. The skips are the problem triples (2), the step-baseline test at a non-step version (1) and the 1.x-only checks (5) |
| `pytest -q -rs tests` | 228 passed, 1 skipped (`tests/test_bwr_toy_adapter.py:694`, version-gated) |
| Lock, GA-side reader, own process | 19 passed |
| Lock, model-side reader, own process | 18 passed, 2 skipped |
| TB (`tests/test_bwr_toy.py`) | 15 passed |
| Pin test | 7 passed |

**Tag.**
- `git cat-file -p 2.0.0`: an annotated tag on `dbafa59…`.
- The message names the old commit `c477d3b`, decisions #17 to #20 with correct summaries, the five commits since `25ca531`, and the identifier.
- The four tags point where REL-BRANCH v5.2 says.

**REL-BRANCH v5.2.** Section "Control-cell step and the final tag" records:
- the five commits after `25ca531`;
- the `2.0.0-dev.2` tag (F-0387 (c));
- the docstring commit;
- the move from `c477d3b` (old object `0c7390d6…`) to T2, with the command and the message;
- its checks before and after the move;
- the validity rule after T2 and its `git diff --name-only dbafa59 <head>` check.

Each fact I checked matches git. The counts match mine and the TE's.

## 4. The integration rerun (NOTE-T-M4.9b-4) against SPEC-COMP-M4.9-INTEG

| Item | Pass rule | Evidence | Verdict |
|---|---|---|---|
| S-1 | Team export at the tested commit | T2 full hash recorded | met |
| S-2 | CPGA refs | I ran `git -C /home/user/ga ls-remote origin` at 09:10Z: both refs are at `8f657667efee7e564e8d437bc19a70f54c65aa90`, and `main` is at `2de313f9` | met |
| S-3, S-4 | Overlay, and compare before it | I made my own `cmp` of every CPGA file under `ssga/`, `tests/` and `benchmarks/` against my T2 export. The differing files are `ssga/bwr_toy.py`, the three `ssga/data/*.json`, `benchmarks/analyze.py`, `benchmarks/run_benchmark.py`, `benchmarks/run_reference_ga.py` and `ssga/reference_ga.py`, exactly the note's list. The CPGA's `reference_ga.py` is byte-identical to `bd7a810`'s. So it differs from T2 only by `45b12b1`, which is docstrings only (section 2). The other five overlay files are byte-identical (`S-3.txt`). The note sends the `ssga` difference to the Team Lead as information, as S-4 requires | met |
| S-5, S-6 | Set-up and environment | `MODEL_VERSION` 2.0.0; shim identity; identifier with no `.local`; `n_cells` 22 (17 bladed); no `BWR_*` | met |
| I-1 | All pass | 26 passed, unchanged with the new cell counts | met |
| I-2 | No failure; skips named | 228 passed, 1 skipped, as named. My own rerun agrees | met |
| I-3 | All pass | 30 passed | met |
| I-4 | Each run exits 0 and writes its files; numbers recorded | (a) 1.6 s, (b) 70.0 s, (c) 185.9 s, all exit 0. Best-design table recorded against `c477d3b` | met |
| I-5 | Control on the CPGA commit | Not rerun. 7.2 item 2 holds (the CPGA tip has not moved), and I-5 times nothing on the team side | not required |
| I-6 | Both start methods; stamps; `analyze` | tests passed; by hand, 60 rows with the identifier on every BWR row and none on T1; `model_versions.json`; the `results.md` line | met |
| I-7 | Identifier in JSON, rows, text and stdout | tests passed; by hand, as required | met |

**Note on I-4 (information, no bar).** The best designs of seeds 0 and 1 now sit slightly above PBPR 1.0 (1.031, 1.042). On `c477d3b`, every best design was at or below 1.0, except run (a). The note reads this as the CALC-015 result that bundle power binds on every core. I agree. It is the CPGA's own search on a changed model, and INTEG 2.3 sets no bar on it. It is a point for the Liaison's corrected CPGA notice (T-M4.12b-13), not a defect.

**7.2 item 1.** It fails from `c477d3b` to T2 by design (`toybwr/model.py` changed). That is why D-0036 dispatched this rerun. The results above are the 2.0.0 integration record from now on.

## 5. CALC-004 v4 part C (T2 against main)

This was a reading check: I recomputed the judged numbers from the raw files with my own code, and I did not re-execute the notebook. I read the notebook as saved at 09:07:55Z.

### 5.1 Set-up

- **Slots.** `diff -rq` of `wth-T-M4.9b-6/slot-{a,b}/v2/{toybwr,ssga}` against my T2 export: identical. `diff -rq` of `slot-{a,b}/v0/ssga` against my export of `ssga` at main `2de313f9`: identical. So the window timed exactly T2 and main.
- **Step 11** says `wth_run.py` and `wth_worker.py` are byte-identical to part B's.
- **Product differences.** The ones Step 11 lists are right:
  - `2.0.0-dev.2` → T2: `ssga/reference_ga.py` (docstrings) and `toybwr/version.py`;
  - `c477d3b` → T2: `toybwr/model.py`, `ssga/reference_ga.py` and `benchmarks/analyze.py`.

### 5.2 The pre-check (T-M4.9b-12)

- From `precheck.jsonl`, I pooled the 25 timed calls per version and took the medians: t_ref 0.12724 s, t_test 0.14146 s, ratio 0.8995. This matches Step 12.
- It passes the bar of 0.80. Two T2 processes are flagged as slow, as Step 12 says, and the pooled median decides.

### 5.3 WT-h: the nine judged rows (B_h = 1.10)

**How I recomputed them.** From `wth.jsonl`, per series:
- c_i = t_C / t_R;
- the median m, and RSE = 0.93 × (IQR / m) / √n (11.6.1 (1)).

Per configuration:
- M = the mean of the k = 3 medians;
- SE = √[(σ_p² + w̄²) / k], with σ_p = 0.0372 (11.6.1 (3));
- the χ² check (10);
- the slot difference D (12).

| Row | c (mine) | c ± 2 × SE (mine) | Verdict (11.2: pass when c ≤ 1.10) | Matches Step 13 |
|---|---|---|---|---|
| `evaluate_patterns` 240 / 75 | 1.0780 | [1.0308, 1.1253] | pass | yes |
| `evaluate_patterns` 240 / 100 | 1.0998 (1.09983) | [1.0504, 1.1493] | pass | yes |
| `evaluate_patterns` 560 / 75 | 1.0525 | [0.9785, 1.1264] | pass | yes |
| `evaluate_patterns` 560 / 100 | 1.0778 | [1.0172, 1.1384] | pass | yes |
| `evaluate_patterns` 764 / 75 | 1.0941 | [1.0264, 1.1618] | pass | yes |
| `evaluate_patterns` 764 / 100 | 1.0908 | [1.0262, 1.1553] | pass | yes |
| `evaluate_population` 240 / 75 | 1.0934 | [1.0478, 1.1390] | pass | yes |
| `evaluate_population` 560 / 75 | 1.0699 | [0.9996, 1.1402] | pass | yes |
| `evaluate_population` 764 / 75 | 1.0521 | [0.9831, 1.1211] | pass | yes |

- **Pair counts, χ² and D.** The pair counts per series are the same as Step 13's. Every χ² check is within its limit (largest s_k² / limit 0.42). Every D is within 2 × its SE. The largest is `evaluate_population` 560 / 75, −0.109.
- **The pass rule.** I applied 11.2 as written: pass when c ≤ 1.10, a clear fail when c_lo > 1.10, otherwise unresolved. All nine rows pass, so none is rerun.
- **The narrow row, for the Team Lead (information).** `evaluate_patterns` 240 / 100 passes by 0.0002 (c = 1.09983). Its interval reaches 1.149. The rule judges c itself, so this is a pass and not "unresolved". But no window gives a margin that small again with certainty. CALC-004 Conclusion 2 says so plainly, and Conclusion 3 gives the work-adjusted reading, 1.054, the same as part B's 1.055.
- **WT-h2 (information).** I recomputed the nine medians and their IQR / median from `wth2.jsonl`, and they match Step 14. The window log shows WT-h2 started straight after WT-h (09:00:10Z), and WINDOW-OPEN was removed at 09:06:14Z.

### 5.4 The checks-alone row: pending in v1 (now section 8)

**The Team Lead's ruling** under SPEC-TECH-001 11.2 (passed to me by the coordinator): the Engineer adds to part C a code-path argument for carrying the checks-alone row over, or, if it fails, re-times that row alone.

**Where it stands.** In the notebook as saved at 09:07:55Z, Conclusion 7 leaves the row open, and there is no argument yet. I will check the argument or the re-time when it lands.

**What I will look for.** These points come from the notebook's own definition of the row (Step 5: f = t_checks / t_eval per pair):
- **The numerator.** `toybwr/checks.py` is byte-identical from `c477d3b` to T2 (Step 11), and so is the decode step. The argument must still show that none of the changed `toybwr/model.py` lines is reached by the timed checks, by the decode step, or by the F-0023 B diagnostics.
- **The denominator.** t_eval times `evaluate_patterns`. That call runs the changed `model.py` code: the cell set-up, `rod_fraction`, the critical-search keys, and the cold rodded map and stuck-cell choice. So "none of the changed lines is on the timed path" cannot hold for t_eval as it stands. The argument must deal with this, or the row is re-timed, as 11.2 says ("If the argument cannot be made, the row is timed again").

**For information.** Part A's share is 0.05% or less against a 2% bar. Decision #18 adds work (w₁₈ +0.6% to +5.5%) and so raises t_eval. A larger t_eval can only lower the share, so I expect a re-time to pass easily. That is not the argument 11.2 asks for, and I leave the ruling's test to the record.

### 5.5 Notebook audit

- Part C's steps, its summary cell, its Conclusions and "How to reproduce" are complete and consistent with the raw files.
- The header table still describes part B only: no v4 change note; the purpose, dispatch and supports rows name only parts A and B; and there is only a "commit timed (part B)" row, on `c477d3b`. I raised this as **F-0392** (polish, routed to the Engineer), to fix with the checks-alone addition.

## 6. WT-g on T2 (TEST-RESULTS-2.0.0 v3, section L)

| Row | Their result | My check | Verdict |
|---|---|---|---|
| L-1 model suite | 406 passed, 8 skipped, 30.4 s | 406 passed, 8 skipped; same skips | pass |
| L-2 GA suite | 228 passed, 1 skipped, 83.7 s | 228 passed, 1 skipped; same skip | pass |
| L-3, L-4 lock readers | 18 + 2 skipped; 19 | the same | pass |
| L-5 to L-8 isolation | as recorded | Read. They are consistent with the 9.8 design. In D-0035, my own one-process run of both readers was refused at collection in the same way | pass |
| L-9 time budget | 114.1 s against 300 s | Read. The +22.7 s against `c477d3b` is explained by the two integration test files now in the suite (`f729ca8`). My own runs were not under `taskset` and do not judge the budget | pass |
| L-10 baseline | 218 of 218 byte-identical | I confirmed this independently (section 2) | pass |

The "Counts against the earlier records" paragraph is right: the 9 new model-side tests are `test_control_cells.py`, 3 tests on each of 3 cores.

## 7. House standards

- **Docstrings.** The new docstrings in `reference_ga.py` and in the pin test are accurate.
- **Records.** The build note, the TE's two records and REL-BRANCH v5.2 each name what they ran, on which commit, and where the logs are.
- **Safety.** No secrets were added and there is no new input handling.

## Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0392 | calc-notebook | polish | engineer | CALC-004 v4's header still describes part B only: no v4 change note, no part C in purpose, dispatch or supports, and only a "commit timed (part B)" row (`c477d3b`) |

F-0392 is fixed and closed (v2, section 8). The checks-alone row, pending in v1, passes (section 8).

## Confirmations (T-M4.13-11)

Each finding file carries my note.

| Finding | What I checked | Status |
|---|---|---|
| F-0387 (a) | CALC-015 v1.1 prints counts: "1 of 300 (0.3%)", "0 of 300", "277 of 300 (92%)". I compared every output against my v1 rerun: only the formatting of the three tables and the timing rows changed; no number did | fixed |
| F-0387 (b) | Plan v6.5 line 3078 now uses the SPEC-BEH v5.6 wording. No "no random loading violates" text is left in the plan or the specs, except in history change notes | fixed |
| F-0387 (c) | REL-BRANCH v5.2 records `2.0.0-dev.2` (row and section), and it matches git | fixed |
| F-0387 (d) | `45b12b1`, docstrings only (section 2), before T2 | fixed |
| F-0387 | All four items fixed | **closed** |
| F-0377 | Decision #20 covers trigger 1 and decision #19 covers trigger 3. CALC-015 v1.1's binding table and its 5-seed table match the resolution's numbers (560: 77.0 / 45.8 / 25.7 / 53.7 / 0.0 EFPD, against 10.2 / 6.2 / 38.8 / 89.7 / 1.1). The specs' SDM wording is right (QA-REVIEW-M4.13 6) | **closed** |
| F-0378 | `V13_MAP_RECORD[2]` and `V13_FAST_SET[2]` are at `bd7a810`, and CALC-006 v5 passes 156 of 156 on the tag (QA-REVIEW-M4.13 5.3). T2 carries the same numbers (218 of 218 arrays), and `test_physics.py` passes at T2. The set 334 margin (9.9964e-5) is in CALC-006 v5. Table 12-1 and the 12.2 table belong to the Writer and Architect, as the resolution says | **closed** |
| F-0385 | Already closed by its finder. I confirm: `test_cycle.py` passes at `bd7a810` and at T2, with `LOCK_CTL_UNCONVERGED` the only False state; `search_tol_dk` and `max_iter` are unchanged; CELLS v1.1 lists the test. The Writer's item 4 (qualify any "always converges" text) belongs to the docs review | confirmed (stays closed) |

## 8. v2: the checks-alone row and F-0392 (D-0036 Phase D step 6)

I read CALC-004 v4 as saved at 09:22:16Z (SHA-256 `a106b8bc31450f48…`). I used exports only and made no git writes.

**The code-path argument (Step 15).** Its table puts the cell construction in the untimed set-up, but `rod_fraction` and the stuck-cell block of the SDM (the rodded map from `_node_bladed`, and the score of −inf for unbladed cells) run inside t_eval. So the argument concludes that the row does not carry over, and the Engineer re-timed it alone on T2. I agree: this is the point I raised in section 5.4, and it is what SPEC-TECH-001 11.2 asks for when the argument cannot be made.

**The re-time.** The window was 09:11:53 to 09:21:05Z, under `checks-T-M4.9b-6/`. The pre-check run just before it gives 1.0388, a pass. Slot a and slot b hold T2, and v0 holds main. `wtd_run.py` and `wtd_worker.py` are byte-identical to those of `wtd-T-M4.4-8`. I recomputed every row from the raw files with my own code (11.6.1 estimators), and every number matches the notebook:

| Config | f | Note |
|---|---|---|
| 240/75 | 0.1064% | |
| 240/100 | 0.0943% | |
| 560/75 | 0.0235% | |
| 560/100 | 0.0193% | |
| 764/75 | 0.0116% | |
| 764/100 | 0.0106% | the χ² check fails, so SE takes the larger form; upper end 0.0127% |

Every row passes the 2% bar (SPEC-COMP-M4.3-CHECKS 8.4). The worst upper end is 0.1139%. There were 9 replacements. Rule-3 flags remain at 240/75, 240/100 and 764/75; they are information only. Conclusion 7 now matches.

**F-0392.** The header now has a v4 change-note entry, part C in **purpose**, D-0036 P2d and F-0392 in **dispatch**, T-M4.9b-12 and T-M4.9b-6 in **supports**, and a "commit timed (part C)" row for `dbafa59` with both windows. All five points are fixed. I closed F-0392.

**Verdict, v2: pass.** T-M4.9b-7 is complete.

