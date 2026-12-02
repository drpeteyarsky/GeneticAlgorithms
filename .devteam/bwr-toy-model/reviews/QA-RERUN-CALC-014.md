---
id: QA-RERUN-CALC-014
type: review
author_role: qa-reviewer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [D-0024 (T-M4.12-11, F-0302 and F-0308 confirmations, CALC-006 v4.4 check), CALC-014 v1, CALC-006 v4.4, CALC-009 v1.1, SPEC-TECH-001 v7.9, SPEC-COMP-M4.12-FINAL v1.1, REL-BRANCH-001 v3, findings/F-0302, findings/F-0307, findings/F-0308]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, writer, release-manager]
---

# QA review QA-RERUN-CALC-014 of CALC-014 v1 (T-M4.12-11), with the D-0024 confirmations
Verdict: pass

CALC-014 v1 reproduces exactly from a clean start. Its content matches SPEC-COMP-M4.12-FINAL 5 and SPEC-TECH-001 7.7. I also confirm F-0302 (items 1, 4 and 5) and F-0308. The SPEC-TECH-001 v7.8 and v7.9 values for the eight 764 maps match CALC-006 v4.4. My own run of CALC-006 v4.4 at 2.0.0 (commit B, `4871a68`) gives the same values. I raised one finding, F-0314: four small items, none of which changes a number or a verdict. T-M4.8-8 (the docs against the code) is not done here, because the docs are not final. It moves to the next dispatch.

**Terms.**
- **Clean rerun:** a fresh kernel runs every cell in order (`jupyter nbconvert --execute`) on a copy of the notebook. I then compare each code cell's text output with the recorded output.
- **Commit A / commit B (of the final version):** `7975a4e` changes only `MODEL_VERSION` to `2.0.0`. `4871a68` adds the final baseline `_2.0.0` (SPEC-COMP-M4.12-FINAL 4).

## 1. How I checked

- **Repository.** I used the team branch worktree `/home/user/ga-team`, head `5bba80a`, with a clean tree before and after. I ran only read-only git commands (`log`, `diff`, `show`, `archive`, `status`). Every test run used a `git archive` export in my scratch folder, with no `BWR_*` variables set. I wrote nothing to the repository.
- **Notebooks.** I copied each notebook to a scratch folder and ran it there. I did not run anything in `build/calcs/`.
  - CALC-014 reads `CALC-009-before-after-hot-worth.ipynb` and `CALC-012-batch-dependence.ipynb` from its own folder. I placed byte-identical copies of the workspace files beside it. CALC-012 was not among my inputs. I used it only as the file the notebook reads, and I did not review it.
- **Environment.** Linux, 4 logical processors (shared with a concurrent CALC-006 run), Python 3.13.18, numpy 2.5.3, scipy 1.18.1. Step 1 of CALC-014 prints the same versions.

## 2. T-M4.12-11: CALC-014 rerun

**Command**, from the scratch folder: `jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=3600 CALC-014-final-version-report.ipynb`. The run took 8 min 16 s (04:36:57 to 04:45:13 UTC) and exited with 0.

**Result: it reproduces exactly.** The recorded notebook has SHA-256 `d2a5a8a2…08ec`, the same file as `build/calcs/`. All 14 code cells give character-for-character the same text output as the record, with 0 differing lines. This includes:
- the worker's line numbers (v0 line 539; 2.0.0 line 868);
- every table of Steps 3 to 11;
- the 72 of 72 step-table agreements;
- the 150 of 150 CALC-012 v3 repeats;
- the FINAL 3 check (218 of 218 arrays byte-identical; metadata differs only in `commit`, `date_utc`, `decision`, `identifier` and `model_version`);
- all 14 sanity checks (PASS).

The attached CALC-009 hash it prints is `0de63f80…05e3`, the hash of the workspace's CALC-009 v1.1. The `2.0.0` tag still does not exist, so the run used commit B, as the notebook says. The temporary export was removed at the end; no `calc014-*` folder is left in `/tmp`.

**Review against the spec.**

| Check | Result |
|---|---|
| FINAL 5 items 1 to 12, in order | All present. Item 6 is a one-line "does not apply". Item 11 is run as a cell. Item 12 is attached by name and hash. There is no speed-up section and no timing, as 7.7 and the F-0251 ruling require |
| 7.7 items 1 to 5 and 7, v0 against 2.0.0 | Present. The seeds (3240, 3560, 3764; GA 2026, 75 genomes, 8 cycles) and the 620 EFPD target are as specified |
| 7.7 item 4 ordering | 7.7 says "lexicographic on cv, then c". The notebook also breaks ties on s and gives its reason, with a check cell showing that no two loadings tie on (cv, c). Acceptable, and stated |
| 6.9 item 5 (the M4.12 CALC-012 rerun) | Done on the stored batch set, both versions, same machine. The two departures from CALC-012 v3 are stated (the objectives from the result keys; the counter on `_solve` against `power_iteration`), and a check shows that the counter changes no result |
| FINAL 3 final-baseline check | Repeated on the revision under test, and passes |
| FINAL 7 item 4 (identifier through both names and both `--version` commands) | Shown and asserted in Step 3: `bwr-toy-2.0.0+data.4b40e548443b` |
| F-0308 wording carried into CALC-014 | Yes: the item 8 text cell and Conclusion 4 use the corrected reason and the named measures |
| House standards | First person, plain language. Terms are defined in Purpose. Inputs have sources and units. Assumptions are stated. The worker and its helper functions have docstrings. The frontmatter table is in the first cell |

**Edge cases and safety.** The notebook only reads git and writes only to its temporary folder, which it deletes. Each version runs in its own `python -I` process, so the two `ssga` packages never meet. When the tag lands, Step 1 lists any non-test file that differs from B, so a rerun on the tag can show whether anything moved.

**Notes (not findings).**
- 560 core: on 2.0.0, `rpf_max` now exceeds its B-8.2 ceiling where v0 stayed within. The Engineer has already raised this as F-0310 item 1 for the manual, so I raise nothing new.
- FINAL 7 item 1 does not hold literally at B. I explain this in F-0314 item 1. CALC-014 does not claim it.

## 3. Confirmation of F-0302 (items 1, 4 and 5)

The Test Engineer's commit `d9dfba5` exists, and so do commits A and B of the final version. I confirm all three items, and I closed F-0302 in its own thread.

- **Item 1.** CALC-006 v4.4's "How to reproduce" gives each run's full command and commit: v4.1 `b1f1c6f`, v4.2 `74505f6`, v4.3 `94cc5e7` and v4.4 `d9dfba5`, each with `CALC006_REPO`. The v4.2 routing sentence is gone. I repeated the v4.4 command with `CALC006_COMMIT=4871a68` (section 5), and it works as written.
- **Item 4.** This is now `toybwr/tests/test_cli.py` at `d9dfba5` (unchanged at `4871a68`).
  - On an export of `7ec93ef` with this file, I get 5 failed and 14 passed. Each failure carries only the rule-5 message ("no regression baseline for model version 2.0.0-dev.1 …"). There is no collection error.
  - On an export of `7975a4e` (commit A of the final version), I get the same: 5 failed with the rule-5 message for 2.0.0, and 14 passed.
  - As a control, the old file on `7ec93ef` fails 4 of 17 on its B0 comparison.
- **Item 5.**
  - `_baseline_cli` now calls `_lock()`. Over ten further calls `sys.path` does not grow. The first call adds `tests/` twice in my run: once from `_lock()` and once from the lock module's own import. Later calls add nothing, so the item's point holds.
  - Both sides now check per core that a non-`v0` baseline's CLI text differs from B0's. To test this, I copied B0's `cli` record into `_2.0.0-dev.1.json` in an export of `d9dfba5`. Both `test_cli_baseline_follows_running_version` tests then fail: the model side and the GA side.
- **Suite at commit B (`4871a68`)**, on a clean export:
  - model-side lock: 18 passed, 2 skipped;
  - GA-side lock (separate process): 19 passed;
  - `toybwr/tests`: 390 passed, 8 skipped;
  - `tests`: 198 passed, 1 skipped.

  So the lock passes 19 of 19 through both readers against `_2.0.0` (FINAL 7 item 3). One count differs from `2.0.0-dev.1`: the model side has 8 skips, against 7 in the REL-BRANCH-001 record of `94cc5e7`. The extra skip is `test_step_baseline_matches_running_version`, which is gated on the version by design ("checked only while the running version is 2.0.0-dev.1"). It is not a defect. F-0314 item 4 asks the Release Manager to list it in the 2.0.0 tag record.

## 4. Confirmation of F-0308

CALC-009 v1.1 holds both corrections. I checked every figure against the notebook's recorded outputs; I did not rerun CALC-009.

- **Conclusion 4.** The reason given is now the right one. The new check cell after Step 6 prints, on both versions:
  - 300 distinct (cv, c) pairs on every core;
  - 32 and 21 feasible loadings on the 240 core;
  - no feasible loading with c = 0;
  - smallest c 63.3 and 60.6 EFPD;
  - both orderings equal to the (cv, c) order.

  CALC-014 Step 6 repeats the same counts on v0 and 2.0.0, and my rerun reproduces them.
- **Conclusion 6.** Every figure matches the Step 8 tables:
  - judged rows:
    - +15.38% solves (`evaluate_population` 560 / P = 75, predictor search);
    - +14.19% iterations (764 / P = 100, predictor search);
    - +17.27% row iterations (764 / P = 75, rod search);
  - judged-row totals: +0.43% to +2.91% (240), +3.28% to +4.47% (560), +1.58% to +7.76% (764);
  - information rows:
    - +29.85% iterations and +32.28% row iterations (764 / P = 300, predictor search);
    - −21.88% solves, 32 → 25, and −17.49% iterations (764 / P = 1, predictor search);
    - totals +8.53% and −7.14%.

  Over every site row of Step 8, the largest and smallest changes are +32.28% and −21.88%, so "the largest increase / decrease of any count" is right. I closed F-0308. I left one small leftover in the same conclusion as F-0314 item 3; it does not reopen F-0308.

## 5. SPEC-TECH-001 v7.8 and v7.9, and CALC-006 v4.4, for all eight 764 maps

| Set | Label | DR | Flat (b) | Warm max (its DR) | Warm solves (> 1e-4) | v7.9 6.6.1 | v7.8 digits | `V13_MAP_RECORD` (test, `4871a68`) |
|---|---|---|---|---|---|---|---|---|
| 330 | `search:hot_rod[0]` | 0.99954 | 1.4665e-4 | 2.2234e-4 (0.99969) | 6 (2) | equal | equal | equal |
| 331 | `search:hot_rod[1]` | 0.99875 | 4.8611e-5 | 1.2376e-4 (0.99946) | 7 (1) | equal | "below 5e-5" / 1.238e-4: consistent | equal |
| 332 | `search:hot_rod[2]` | 0.99957 | 1.5745e-4 | 1.5823e-4 (0.99957) | 7 (2) | equal | 1.574e-4 / 1.582e-4: consistent | equal |
| 333 | `search:hot_rod[3]` | 0.99964 | 1.9026e-4 | 1.9158e-4 (0.99964) | 6 (3) | equal | equal | equal |
| 334 | `search:hot_rod[4]` | 0.99953 | 1.4542e-4 | 1.4627e-4 (0.99953) | 6 (2) | equal | 1.454e-4 / 1.463e-4: consistent | equal |
| 335 | `search:hot_rod[5]` | 0.99936 | 1.0353e-4 | 1.0477e-4 (0.99936) | 4 (1) | equal | 1.035e-4 / 1.048e-4: consistent | equal |
| 339 | `search:hot_rod[9]` | 0.99913 | 7.4047e-5 | 1.2336e-4 (0.99946) | 5 (1) | equal | 7.405e-5 / 1.234e-4: consistent | equal |
| 340 | `search:hot_rod[10]` | 0.99940 | 1.1289e-4 | 1.1717e-4 (0.99943) | 6 (3) | equal | 1.129e-4 / 1.172e-4: consistent | equal |

- **Source of the values.** The values are CALC-006 v4.4's recorded "Per-map record" output (at `d9dfba5`). "Consistent" means that v7.8's four-figure value is the five-figure value rounded. 332's flat 1.5745e-4 against 1.574e-4 is a round-half case, and the unrounded value decides it.
- **v7.9's other statements hold:**
  - the "compared at" values are the value plus half a unit (1.46655e-4 and the rest);
  - 15 warm solves exceed 1e-4, 2 of them on set 330;
  - (a) is one unit lower in the fifth digit on sets 331, 332, 335 and 339;
  - the largest |Δk| on the eight maps is 8.1e-9 (set 335, 8.09e-9);
  - 331 and 339 flat stay at 1e-4.
- **The fast V-13 set.** The set in v7.9 item 5 equals CALC-006's `FAST_SET` and the test's `V13_FAST_SET` at `4871a68`, read with `ast`. The 1.x set in item 6 matches too.
- **CALC-006 v4.4 at 2.0.0 (6.6.1 rule 7).** I ran the v4.4 notebook myself with `CALC006_REPO=/home/user/ga-team CALC006_COMMIT=4871a68`. It took 504 s and exited with 0.
  - 165 of 165 checks pass, with no `ssga` import.
  - Every printed line equals the record, apart from three kinds of line: the Setup lines (commit, `MODEL_VERSION` 2.0.0, the three `bwr-toy-2.0.0+data.…` identifiers); run times; and one timing on the 240 V-15 line.
  - So every map value above, the per-map record and the fast set hold at 2.0.0, as the Test Engineer's v4.4 conclusion says.

## 6. T-M4.8-8 (docs against the code)

Not done. The Liaison's note for this dispatch says the Writer's final-number manual is not final. I did not review `docs/`, run the section 9 or Appendix B.1 examples, or check the 13 statements of section 10.1 (F-0307 item 5). This moves to the next dispatch, as the assignment allows.

## 7. Findings

- **F-0314** (minor, team; several small items, one id): (1) FINAL 7 item 1 does not hold literally at B; (2) CALC-006 leaves its export in `/tmp`; (3) one unchecked sentence in CALC-009 Conclusion 4; (4) the extra model-side skip at B. None changes a number or a verdict.

## 8. Proposed glossary entry

- **Clean rerun:** running every cell of a calculation notebook in a fresh kernel, then comparing each output with the recorded one. A result that does not repeat is at least a major finding.
