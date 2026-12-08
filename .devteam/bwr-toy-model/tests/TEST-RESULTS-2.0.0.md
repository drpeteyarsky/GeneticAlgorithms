---
id: TEST-RESULTS-2.0.0
type: test-results
author_role: test-engineer
milestone: M5
version: 3
status: in-review
owner: team
inputs: ["D-0036 (P2 step 5, T-M4.9b-5: WT-g on T2; v3)", "T2 dbafa59 and its bit-identity record tests/T2-bit-identity-D-0036.md (v3)", "SPEC-COMP-M4.13-CELLS v1.2 (7, 8; v3)", "log/decisions.md rows 18 to 20 (v3)", "CALC-006 v5 and CALC-012 v5 (v3)", "D-0031 v1.1 (B2a and B3: the head `cdbb624`; decision #17 final)", "SPEC-TECH-001 v7.15 (6.6.1)", "log/decisions.md row 17", "D-0026 (T-M5-2; F-0327 item Q-2)", "SPEC-TECH-001 v7.11 (section 10; 6.4 V-13, 6.6.1, 7.3, 7.6, 9.8, 11.2)", TEST-PLAN-D-0022, TEST-PLAN-D-0023, TEST-PLAN-D-0024, TEST-PLAN-D-0025, "TEST-RESULTS-D-0022 to D-0025", "TEST-RESULTS-WT-g (v2)", "reviews/QA-REVIEW-M4.9", "build/calcs/ (CALC-004 v3, CALC-006 v4.5, CALC-009 v1.2, CALC-012 v4, CALC-014 v1.1)", F-0327, "team branch toybwr-hardening at c477d3b, read through git archive exports only"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test results for 2.0.0 (T-M5-2), on the build `c477d3b`, the head `cdbb624` and T2 `dbafa59`

**Change note.**
- **v3 (D-0036 P2 step 5, T-M4.9b-5).** Decision #18 folded the corrected control cells into 2.0.0, so 2.0.0 is now T2 `dbafa59`, and the local tag `2.0.0` moves there.
  - I added section L, WT-g on T2. It passes in 114.1 s on one core.
  - The verdict now names T2.
  - The rows for `c477d3b` and `cdbb624` (sections A to K) stay as the record of the first 2.0.0 build. That build has v0's cells and the eight-map V-13 record. Neither is the released 2.0.0 any more.
- **v2 (D-0031 B3).** I added "Results on the head `cdbb624`" (section K). Decision #17 is final (option (0), `log/decisions.md` row 17; SPEC-TECH-001 v7.15 6.6.1), so the eight 764 rows of C-3 now read "bound final" instead of "bound provisional". Their values do not change, and CALC-006 v4.7 at `cdbb624` gives them again. Condition 1 is closed. The record for `c477d3b` is otherwise unchanged.
- **v1 (D-0026).** First version.

## Verdict

**v3: 2.0.0 is T2 `dbafa59`, and WT-g passes on it.**
- Both suites pass.
- Both lock readers pass in separate processes, and they select `_2.0.0`.
- The `toybwr` suite passes with `ssga` blocked, and again with `ssga` absent from disk.
- The isolation test passes.
- The committed suite takes 114.1 s of wall time on one core, within the limit of 5 minutes (section L).
- On T2 the V-13 record is the five 764 maps of decision #20, as CALC-006 v5 measured them on `2.0.0-dev.2`. The bit-identity record shows that T2's `_2.0.0` carries those numbers byte for byte.

The v1 and v2 verdict below is the record for `c477d3b` and `cdbb624`.


**Every test-plan item passes on `c477d3b`, or carries over to it with a recorded reason.** No test failed. I raised no finding.

- The eight 764 V-13 rows (sets 330 to 335, 339 and 340) pass the per-map bound of `V13_MAP_RECORD`. **That bound is final under decision #17, option (0)** (v2; it was provisional in v1). The worst values are 2.2234e-4 warm (set 330) and 1.9026e-4 flat (set 333).
- **v2: on the head `cdbb624`** (the docs commit `dd78c52` plus the comment-only B2a commit), every suite and lock run passes, and so do I-1, I-2, the model-only run and the "0 in messages" check. See section K.
- One item has no rerun on `c477d3b`: D-0022 T11, the UC-001 snippets. Its source file was not among my inputs, so I cite the record at `74505f6` (row P22-11).
- Integration I-4 and I-5 are the Engineer's runs on `c477d3b`. I cite them through QA's review. I did not rerun them myself.

## What I ran on

| Item | Value |
|---|---|
| Build | `c477d3b769c110826707e58f1c3e891a25f1bb75`, the head of `toybwr-hardening`. `MODEL_VERSION` 2.0.0, identifier `bwr-toy-2.0.0+data.4b40e548443b`. Per the Team Lead's ruling, this is "2.0.0" before the tag. Tags present: `1.0.0` and `2.0.0-dev.1` only. |
| Source | Fresh `git archive` exports of `c477d3b` in a scratch folder, plus exports of `2.0.0-dev.1` and of the CPGA commit `8f657667` for controls. The worktree was clean and at `c477d3b` before and after. I made no commit, changed no file in the worktree, and ran only read-only git commands (`archive`, `diff`, `rev-parse`, `status`, `tag -l`, `cat-file`). |
| Driver | `tests/run_T-M5-2.sh` (new; it runs every automatic item below and writes one log per item). Logs: `tests/logs-T-M5-2/`. |
| Environment | Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux x86_64. One BLAS thread. No `BWR_*` variable set. `00-env.log`. |
| Window | 06:47:58Z to 06:58:54Z, 2026-12-02. |
| Machine load | Other jobs were running (load average 8.3 at the start). **I do not judge any time in this record.** The judged time budget is WT-g's (row F-1), which ran on a quiet machine. |

**Terms.**
- **Fresh export:** a folder made with `git archive <commit> | tar -x`. It holds only that commit's files.
- **Carried over:** the item's record was made on another commit. I show that every file the item depends on is byte-identical at `c477d3b` (`11-git-identity.log`), so the record holds for `c477d3b`.
- **Product paths:** `toybwr/` (without `toybwr/tests/`), `ssga/`, `benchmarks/` and `requirements.txt`.
- **Per-map bound:** the largest max |Δφ| that one named state-0 hot rodded 764 map may reach, by start type (flat or warm), in place of the 1e-4 rule (SPEC-TECH-001 6.6.1).
- **Stored fast V-13 set:** the adversarial loadings per core that `test_physics.py` solves in every suite run. CALC-006 picks and records the list once per MAJOR version. The test does not rank loadings at run time (6.6.1).

**What changed since the earlier records** (`11-git-identity.log`):
- Between commit B (`4871a68`) and `c477d3b`, only three files differ: `docs/bwr-toy/manual/make_figures.py`, `make_variants.py` and `toybwr/tests/test_final_baseline_metadata.py`. **No product path differs.**
- Between `2.0.0-dev.1` and `c477d3b`, the only product file that differs is `toybwr/version.py`.
- The baseline files `_v0`, `_2.0.0-dev.1` and `_2.0.0` are byte-identical to the commits that made them (`1.0.0`, `74505f6` and `4871a68`).

## Test plan

I had no separate T-M5-2 plan among my inputs. The plan is the assignment's list (groups A to G below), each item traced to SPEC-TECH-001 v7.11 section 10 or to the section it tests. It also includes every row of `tests/test-plan-D-0022.md` to `test-plan-D-0025.md` (group H), as the assignment names those files.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| A-1 Model-side suite | 10.1; AC-5 | auto | `python -m pytest -v -rs toybwr/tests`, own process | all pass; every skip named and gated on the version or on GA glue |
| A-2 GA-side suite | 10.2; B-2.3; B-5.1 | auto | `python -m pytest -v -rs tests`, own process | all pass; the four pre-hardening files unchanged since B0 |
| B-1 Lock, model-side reader | 7.3, 7.6 | auto | `toybwr/tests/test_regression.py`, own process; print the baseline chosen | 18 passed, 2 skipped (problem triples); reader picks `_2.0.0`; `ssga` not imported |
| B-2 Lock, GA-side reader | 7.3, 7.6 | auto | `tests/test_bwr_toy_regression.py`, own process; print the baseline chosen | 19 passed; reader picks `_2.0.0` |
| B-3 Both readers in one process refused | 9.8; 10.1 item 3 | auto | both files in one pytest call | exit 2 at collection, blocker message |
| B-4 `_2.0.0` regenerated on `c477d3b` | 7.3, 7.6; FINAL 3 | auto | unchanged generator on the export; compare with the stored `_2.0.0` and with `_2.0.0-dev.1` | 218 of 218 arrays byte-identical; only run fields differ |
| C-1 Stored fast set and per-map rule | 6.6.1 ("The fast V-13 set" items 1 to 7; rules 1 to 7) | auto | `test_physics.py -v --durations=0`: `test_v13_fast_set_record`, `test_v13_map_record_rule` | pass |
| C-2 V-13 (a) and (b), fast | 6.4 V-13; 6.6.1 | auto | `test_v13a_fast_subset_of_adversarial_set`, `test_v13b_seam_fast_subset` (3 cores each) | pass; \|Δk\| ≤ 1e-6; 1e-4 except the eight maps |
| C-3 The eight 764 maps | 6.6.1 table; rule 7 | auto (notebook record) | CALC-006 v4.5 run at `c477d3b` | each within its flat and warm bound |
| C-4 `test_physics.py` time | 6.6.1 item 7; LOCK 4.2 (45 s) | auto | from C-1 | well under 45 s |
| D-1 Import isolation | 9.8 checks 1 to 3; AC-15 | auto | `toybwr/tests/test_isolation.py -v`, own process | 8 passed |
| D-2 `toybwr` with `ssga` absent from disk | 9.8; AC-15 | auto | export of `toybwr/` only; `find_spec('ssga')`; model suite | `ssga` not findable; all pass, one extra named skip |
| D-3 Identifier four ways | 5.2; FINAL 7 item 4 | auto | both names, both `--version` | `bwr-toy-2.0.0+data.4b40e548443b` four times |
| E-1 to E-7 Integration I-1 to I-7 | 10.2 "Integration (M4.9)"; SPEC-COMP-M4.9-INTEG 5 | record | QA-REVIEW-M4.9 3.1; `tests/logs-WT-g/11-*` | each meets its pass rule on `c477d3b` |
| E-8 Shim draft and CPGA real runs on `c477d3b`, no overlay | EXT-CPGA-001; 9.8 | auto | `tests/draft-T-M4.9-3/test_cpga_usage_shim.py` in a plain export; `run_cpga.py` three ways | pass; every run ends normally |
| F-1 WT-g | T-M4.9-5; 10.4 | record | `tests/results-WT-g.md` (v2) | pass; ≤ 300 s on one core |
| G-1 CALC-006 at `c477d3b` | 6.4, 6.6, 6.6.1 | record (notebook) | CALC-006 v4.5 | every measured check passes |
| G-2 CALC-009 recount | 7.7 item 9; 11.2 | auto | `tests/calc009_recount.py` on `c477d3b` and on `2.0.0-dev.1` | equal counts; equal to CALC-009's `2.0.0-dev.1` column |
| G-3 CALC-012 Part C | 6.9 items 3 and 5; FINAL 5 item 9 | carried over | CALC-012 v4 at `4871a68`; product paths identical | pass carried |
| G-4 CALC-014 check | 7.7; FINAL 5 | auto | `tests/check_calc014.py` with its 2.0.0 side set to `c477d3b`, against CALC-014 v1.1 | every compared cell equal |
| G-5 Final baseline check | FINAL 3 | auto | `tests/check_final_baseline.py` on the regenerated pair | passes |
| G-6 CALC-004 v3 (WT-h, pre-check) | 11.2; SPEC-COMP-M4.3-CHECKS 8.2, 8.4 | record | CALC-004 v3; QA-REVIEW-M4.9 4 | nine judged rows pass B_h = 1.10 |
| H Every row of test plans D-0022 to D-0025 | as in each plan | as in each plan | table in section "Group H" | a result on `c477d3b`, or carried over with the reason |

# Results T-M5-2

Log paths below are in `tests/logs-T-M5-2/` unless another folder is named.

### A. Unit suites

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| A-1 Model-side suite | Pass | **397 passed, 8 skipped**, exit 0 (`01-model-suite.log`). Same counts as WT-g. Per file: physics 56, errors 146, version 76, cycle 44, regression 20, CLI 19, data files 18, isolation 8, step-baseline metadata 8, final-baseline metadata 7, batch dependence 3. Skips: the two problem triples (GA glue), `test_step_baseline_metadata.py:101` (only at `2.0.0-dev.1`), `test_version.py:130` ×3, `:155` and `:225` (1.x only) | none |
| A-2 GA-side suite | Pass | **198 passed, 1 skipped**, exit 0 (`02-ga-suite.log`). The skip is `tests/test_bwr_toy_adapter.py:691`, "at 2.x the tag is the version's own baseline". `test_toybwr_suite.py` passes, so `pytest tests` also runs the model suite (B-5.1). The four pre-hardening files (`test_bwr_toy.py`, `test_reference_ga.py`, `test_cpga.py`, `test_ssga.py`; 57 tests) are unchanged since `2de313f9` (`11-git-identity.log`, exit 0) and pass | none |

### B. Regression lock, both readers, `_2.0.0`

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| B-1 Model-side reader | Pass | 18 passed, 2 skipped (`03-lock-model-side.log`). Baseline chosen: `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0`; `ssga` not imported (`05-baselines-chosen.log`) | none |
| B-2 GA-side reader | Pass | 19 passed (`04-lock-ga-side.log`). Baseline chosen: `…_2.0.0` (`05b-baseline-ga-side.log`) | none |
| B-3 Combined run refused | Pass (by design) | exit 2 at collection, "No module named 'ssga' (blocked: …, SPEC-TECH-001 9.8)" (`06-combined-run-refused.log`) | none |
| B-4 `_2.0.0` regenerated on `c477d3b` | Pass | The unchanged generator on the export wrote 218 arrays, 14 cases and 3 CLI runs (`13a-…`). All 218 arrays are byte-identical to the stored `_2.0.0`, and only `commit` and `date_utc` differ (`13c-regen-equals-stored.log`). Against `_2.0.0-dev.1`, `check_final_baseline.py` passes: 218 of 218 byte-identical; only `identifier`, `model_version`, `date_utc`, `commit`, `decision` differ; same `+data` part (`13b-check-final-baseline.log`) | none |

### C. The stored fast V-13 set

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| C-1 Stored set and per-map rule | Pass | `test_v13_fast_set_record` 3 of 3, `test_v13_map_record_rule` 1 of 1 (`09-physics-v13.log`). CALC-006 v4.5 at `c477d3b` finds its own pick equal to `FAST_SET` on all three cores, and `test_physics.V13_FAST_SET` and `V13_MAP_RECORD` equal to its `FAST_SET` and `MAP_RECORD` (8 of 8 "V-13 set" checks, Results cell). The top-DR loadings per solve type are those of 6.6.1 item 5: 240 sets 310 / 334 / 350, 560 sets 310 / 333 / 316, 764 sets 310 / 333 / 313 | none |
| C-2 V-13 (a) and (b), fast | Pass | `test_v13a_fast_subset_of_adversarial_set` 3 of 3, `test_v13b_seam_fast_subset` 3 of 3 (`09-physics-v13.log`). The 764 rows of both tests cover the eight maps, each against its own bound; see C-3 | none |
| C-3 The eight 764 maps | **Pass against the per-map bound; bound final under decision #17, option (0)** (v1: provisional) | Table below | none |
| C-4 `test_physics.py` time | Pass | 56 passed in 26.75 s under load (budget 45 s). The slowest test is the 764 V-13 (a) at 8.5 s | none |

**The eight 764 V-13 rows on `c477d3b`.** Each row **passes the per-map bound of `V13_MAP_RECORD`; the bound is final under decision #17, option (0)** (v2; v1 said provisional).

The values are CALC-006 v4.5, run at `c477d3b` (Setup cell: "commit: c477d3b769c1…"; per-map record cell; V-13 (b) section). The pytest evidence for all eight is `test_v13a_…[c764]` and `test_v13b_…[c764]` passed (`09-physics-v13.log`). "Bound" is the value of SPEC-TECH-001 6.6.1, compared at half a unit of its last digit.

| Set | Flat max \|Δφ\| (seam) | Flat bound | Warm: largest max \|Δφ\| | Warm bound | Max \|Δk\| | Result |
|---|---|---|---|---|---|---|
| 330 (known exception) | 1.4665e-4 | 1.46655e-4 | 2.2234e-4 | 2.22345e-4 | 6.81e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 331 | 4.8611e-5 | 1e-4 | 1.2376e-4 | 1.23765e-4 | 7.12e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 332 | 1.5745e-4 | 1.57455e-4 | 1.5823e-4 | 1.58235e-4 | 7.92e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 333 | 1.9026e-4 | 1.90265e-4 | 1.9158e-4 | 1.91585e-4 | 7.75e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 334 | 1.4542e-4 | 1.45425e-4 | 1.4627e-4 | 1.46275e-4 | 7.51e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 335 | 1.0353e-4 | 1.03535e-4 | 1.0477e-4 | 1.04775e-4 | 8.09e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 339 | 7.4047e-5 | 1e-4 | 1.2336e-4 | 1.23365e-4 | 6.78e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |
| 340 | 1.1289e-4 | 1.12895e-4 | 1.1717e-4 | 1.17175e-4 | 7.51e-9 | passes the per-map bound of V13_MAP_RECORD; bound final under decision #17, option (0) |

Every value equals the 6.6.1 table and CALC-006 v4.3's record at `2.0.0-dev.1`, so rule 7 holds: 2.0.0 repeats `2.0.0-dev.1`. Every other map on every core stays within 1e-4. No solve reaches its cap.

### D. Isolation and identity

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| D-1 Import isolation | Pass | 8 passed: fresh process, command line, `--version` command line, static scan, planted violations, standard-library/numpy/scipy imports only, no GA words (`07-isolation.log`) | none |
| D-2 `ssga` absent from disk | Pass | `ssga findable: False` (`08a-…`). Model suite: 396 passed, 9 skipped. The one extra skip is `test_isolation.py:63`, "the GA package is not next to toybwr here; check 1 still runs" (`08b-…`) | none |
| D-3 Identifier four ways | Pass | `bwr-toy-2.0.0+data.4b40e548443b` from `toybwr.ToyBWR().version`, `ssga.bwr_toy.model().version`, `python -m toybwr --version` and `python -m ssga.bwr_toy --version`; `MODEL_VERSION` 2.0.0 (`10-identifier.log`) | none |

### E. Integration I-1 to I-7

QA's review (QA-REVIEW-M4.9, section 3.1) is the record for I-1 to I-7 on `c477d3b`. It cites the Engineer's logs and QA's own rerun on a plain export of `c477d3b`.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| E-1 I-1 | Pass | `I-1.log`: 26 passed (QA-REVIEW-M4.9 3.1). QA's rerun, with no overlay, includes it | none |
| E-2 I-2 | Pass | 228 passed, 1 skipped; the skip is `test_bwr_toy_adapter.py:691`, named (QA-REVIEW-M4.9 3.1, and section 2, QA's rerun with no overlay, 74.9 s) | none |
| E-3 I-3 | Pass | `I-3.log`: 30 passed (QA-REVIEW-M4.9 3.1). My WT-g information run: 30 passed, file SHA-256 as the build note lists (`tests/logs-WT-g/11-integration-info.log`, `.sha`) | none |
| E-4 I-4 (a), (b), (c) | Pass | exit 0, no traceback, result files written; numbers recorded (QA-REVIEW-M4.9 3.1, Engineer's logs `I-4a/b/c.log`) | none |
| E-5 I-5 | Pass in substance | 3281 of 3282 recorded values equal; the one that differs is `time_s`, the run's wall time (QA-REVIEW-M4.9 3.1). The rule's wording is F-0325 (Architect); no rerun needed | F-0325 (existing) |
| E-6 I-6 | Pass | both start methods exit 0; stamps right; `analyze` writes `model_versions.json` and the version line (QA-REVIEW-M4.9 3.1). Run at pop 10, gens 5 because of F-0323; QA accepted that | F-0323 (existing; out of 2.0.0) |
| E-7 I-7 | Pass | exit 0; `model_version` in each JSON and row; `model: <id>` at the end of each text and of stdout (QA-REVIEW-M4.9 3.1). F-0327 Q-4 (assert `spawn` in I-7) is the Engineer's and is open | F-0327 Q-4 (existing) |
| E-8 Shim draft and CPGA real runs on `c477d3b`, no overlay | Pass | The six CPGA overlay files are byte-identical in `c477d3b` and `8f657667` (`12-overlay-identity.log`). In a plain export: shim draft 26 passed (`17a-…`); `test_cpga.py` and `test_reference_ga.py` 30 passed (`17b-…`); `pytest tests` with the draft 224 passed, 1 skipped (`17c-…`). `run_cpga.py`: short run 1.9 s, seed 0 66 s, five seeds on two workers 251 s. All three end normally, and each prints "re-decoding the written-back genome gives the same map: True" (`18a/b/c-…`). The five-seed summary repeats the D-0025 record (F mean 800.4835) | none |

**Condition (QA-REVIEW-M4.9 section 7, item 2).** If the tag commit changes a product path from `c477d3b`, SPEC-COMP-M4.9-INTEG 7.2 item 1 asks for I-1 to I-4, I-6 and I-7 again. After the tag, 7.3 asks for I-1 and I-2 once on the commit that adds the two test files. Both checks belong to the Release Manager and the Engineer, at the tag.

### F. WT-g

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| F-1 WT-g, full suite and time budget on one core | Pass | `tests/results-WT-g.md` v2: 397 passed, 8 skipped and 198 passed, 1 skipped; 91.4 s against 300 s; locks, isolation and `ssga`-absent runs all pass. QA-REVIEW-M4.9 section 5: pass. v2 corrects the overlay sentence (F-0327 Q-2); no result changes | F-0327 Q-2 (done here; QA confirms) |

### G. The CALC checks

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| G-1 CALC-006 at `c477d3b` | Pass | CALC-006 v4.5, run at `c477d3b` (D-0025, D25-2a): 165 of 165 measured checks pass. The per-map record and the fast-set checks are in C-1 and C-3 | none |
| G-2 CALC-009 recount | Pass | `calc009_recount.py` gives the same counts on `c477d3b` and on `2.0.0-dev.1` at all six call sites. Examples: haling 60 / 4500 / 1244 / 93300; search 38 / 1470 / 1514 / 67998. These equal CALC-009's `2.0.0-dev.1` column (TEST-RESULTS-D-0022 T9). The reference-loading results of all three cores are equal bit for bit (`19a-…`, `19b-…`). So CALC-009's counts, which CALC-004 v3 uses, apply to `c477d3b` | none |
| G-3 CALC-012 Part C on 2.0.0 | Pass (carried over) | CALC-012 v4 ran at `4871a68` (TEST-RESULTS-D-0024 T15). Between `4871a68` and `c477d3b`, no product path and no data file differs (`11-git-identity.log`), so every number holds at `c477d3b`. I did not rerun the notebook (22.6 min) | none |
| G-4 CALC-014 check | Pass | `check_calc014.py` with its 2.0.0 side set to `c477d3b` (`20-check-calc014-c477d3b.cmd`), against CALC-014 **v1.1**. Reference-loading table: 234 numbers on 3 cores, 0 rows differ; `n_solve_unconverged` 0 and every search converged on 2.0.0. Step contribution: 4 rows × 9 outputs and 2 counts, all equal to CALC-014 items 3 and 8. "CHECK PASSES" (`20-…log`) | none |
| G-5 Final baseline check | Pass | B-4 above | none |
| G-6 CALC-004 v3 (WT-h and the pre-check) | Pass (record; the Engineer's notebook) | CALC-004 v3 timed `c477d3b`. All nine judged rows pass B_h = 1.10 (c from 1.0084 to 1.0692). Pre-check t_ref / t_test = 0.9448 against the 0.80 bar. QA recomputed every c and SE from the raw files (QA-REVIEW-M4.9 4.1). These readings count for 2.0.0 only if the tag commit's product paths and scripts are byte-identical to `c477d3b` (the Team Lead's validity rule; the Release Manager checks it) | none |

### Group H: every row of test plans D-0022 to D-0025

"`c477d3b`" means I ran it in this dispatch, and the log is named. "Carried over" means the record is on another commit, and the files it depends on are byte-identical at `c477d3b`. "Commit-specific" means the row tests a property of another commit by design. That record stands, and the row names the `c477d3b` test that covers the same property now.

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| P22-1 TB and TR on 0.22 (prototype) | Pass (`c477d3b`) | TB and TR unchanged since B0 and passing in A-2 | none |
| P22-2 Step baseline from commit A | Pass (commit-specific) | record at `7ec93ef` (TEST-RESULTS-D-0022 T2); at `c477d3b`, `_2.0.0-dev.1` is byte-identical to `74505f6` (`11-…`) | none |
| P22-3 Step-baseline metadata test | Pass (`c477d3b`) | `test_step_baseline_metadata.py` 7 passed, 1 skipped (gated on `2.0.0-dev.1`) (`01-…`) | none |
| P22-4 Both lock readers on `_2.0.0-dev.1` | Pass (superseded) | At 2.0.0 the readers read `_2.0.0`, not `_2.0.0-dev.1` (7.6). B-1 and B-2 pass. The arrays are byte-identical to `_2.0.0-dev.1` (B-4) | none |
| P22-5 Full suites | Pass (`c477d3b`) | A-1, A-2 | none |
| P22-6 Diagnostics on the B0 cases | Pass (`c477d3b`) | in `_2.0.0`: `n_solve_unconverged` sums to 0 over 149 loadings; `search_converged` all True over 1192 entries (`14-baseline-diagnostics.log`) | none |
| P22-7 V-13 (b) by CALC-006 | Pass (`c477d3b`, record) | G-1; C-3 | none |
| P22-8 Fast V-13 tests | Pass (`c477d3b`) | C-2 | none |
| P22-9 CALC-009 independent check | Pass (`c477d3b`) | G-2 | none |
| P22-10 Final-baseline prototype | Pass (superseded) | the real `_2.0.0` exists; B-4 regenerates it on `c477d3b` | none |
| P22-11 UC-001 snippets | Pass (record at `74505f6`; **not rerun on `c477d3b`**) | TEST-RESULTS-D-0022 T11. The snippet file `docs/fragments/M4.8-UC-001.md` was not among my inputs. The product paths differ from `74505f6` only in `toybwr/version.py` and in comment-only lines of `toybwr/model.py` (QA-REVIEW-M4.9 4.2), so the numbers hold. Any printed identifier now reads `2.0.0` | none (see the hand-back) |
| P22-12 F-0296 item 4 and its mutation | Pass (`c477d3b`) | 10 passed (`15a-…`). With "SPEC-TECH-001 v5" appended to the generator, `test_lock_cites_no_v5` fails as it should (`15b-…`) | none |
| P23-1 GA-side lock, every case | Pass (`c477d3b`) | B-2 | none |
| P23-2 Diagnostics exact in the reader | Pass (`c477d3b`) | `test_lock_diagnostic_keys_are_exact` 2 passed (`02-…`) | none |
| P23-3 Model-side lock | Pass (`c477d3b`) | B-1 | none |
| P23-4 CLI table equals the running version's baseline | Pass (`c477d3b`) | `test_random_table_equals_version_baseline` 3 passed, `test_module_entry_point` passed, against `_2.0.0` (`01-…`) | none |
| P23-5 CLI equivalence | Pass (`c477d3b`) | `test_cli_equivalence` 7 passed (`02-…`) | none |
| P23-6 CLI baseline selection | Pass (`c477d3b`) | `test_cli_baseline_follows_running_version` passed on both sides (`01-…`, `02-…`) | none |
| P23-7 B0 text still pinned | Pass (`c477d3b`) | `test_b0_cli_fails_when_baseline_missing` passed (`02-…`) | none |
| P23-8 Fast set re-picked on the version | Pass (superseded) | F-0306 replaced the run-time pick with the stored set. C-1 covers it, and CALC-006 v4.5 checks the pick against the list | none |
| P23-9 Per-map rule | Pass (`c477d3b`) | C-1 | none |
| P23-10 V-13 (a), fast | Pass (`c477d3b`) | C-2 | none |
| P23-11 V-13 (b), fast | Pass (`c477d3b`) | C-2 | none |
| P23-12 Full suites | Pass (`c477d3b`) | A-1, A-2 | none |
| P23-13 Slow V-13 and the per-map record | Pass (`c477d3b`, record) | G-1; C-3 | none |
| P23-14 Branch rule | Pass (`c477d3b`) | `git diff --quiet 2de313f9 c477d3b -- .devteam/bwr-toy-model .devteam/sexual-selection-ga`: exit 0 (`11-…`) | none |
| P23-15 F-0305 text check | Pass (record; a spec-text check, not a property of the build) | TEST-RESULTS-D-0023 T15; F-0305 closed | none |
| P24-1 CLI module collects on a version with no baseline | Pass (commit-specific) | record at `7ec93ef` and `7975a4e` (TEST-RESULTS-D-0024 T1). At `c477d3b`, `test_baseline_lookup_is_lazy` passes (`01-…`) | none |
| P24-2 Lazy lookup regression test | Pass (`c477d3b`) | `test_baseline_lookup_is_lazy` passed | none |
| P24-3 B0 check on both sides | Pass (`c477d3b`) | as P23-6 | none |
| P24-4 `_baseline_cli` reuses `_lock()` | Pass (`c477d3b`) | `tests/test_bwr_toy_adapter.py`: all pass, apart from the one named skip (`02-…`) | none |
| P24-5 Stored fast V-13 set | Pass (`c477d3b`) | C-1 | none |
| P24-6 `test_physics.py` time | Pass (`c477d3b`) | C-4 | none |
| P24-7 CALC-006 records and checks the fast set | Pass (`c477d3b`, record) | C-1; G-1 | none |
| P24-8 CALC-006 at 2.0.0 repeats `2.0.0-dev.1` | Pass (`c477d3b`, record) | CALC-006 v4.5 at `c477d3b`: every number equal to v4.4 (D25-2a); C-3 table | none |
| P24-9 Four pre-hardening test files | Pass (`c477d3b`) | unchanged since `2de313f9` (`11-…`); pass in A-2 | none |
| P24-10 Final baseline equals the step baseline | Pass (`c477d3b`) | B-4 | none |
| P24-11 Lock through both readers | Pass (`c477d3b`) | B-1, B-2 | none |
| P24-12 Full suites | Pass (`c477d3b`) | A-1, A-2 | none |
| P24-13 Earlier baselines kept | Pass (`c477d3b`) | `_v0` unchanged since `1.0.0`; `_2.0.0-dev.1` unchanged since `74505f6` (`11-…`) | none |
| P24-14 Identifier four ways | Pass (`c477d3b`) | D-3 | none |
| P24-15 CALC-012 on 2.0.0 | Pass (carried over) | G-3 | none |
| P24-16 CALC-014 check | Pass (`c477d3b`) | G-4 | none |
| D25-1a to 1h Final-baseline metadata tests | Pass (`c477d3b`) | `test_final_baseline_metadata.py` 7 passed (`01-…`) | none |
| D25-1i Tampered metadata | Pass (`c477d3b`) | in an export, `decision` set to "#3 hot worth", `commit` to 40 zeros, `seeds` to `{}`. Result: 3 failed (`…_commit_is_commit_a`, `…_cites_decision_16`, `…_only_allowed_fields_differ`), 4 passed, as expected (`16-tampered-metadata.log`) | none |
| D25-1j Model suite, no new skip | Pass (`c477d3b`) | A-1 | none |
| D25-2a CALC-006 v4.5 numbers | Pass (`c477d3b`, record) | G-1 | none |
| D25-2b CALC-006 removes its export | Pass (record of the v4.5 run at `c477d3b`) | TEST-RESULTS-D-0025 D25-2b | none |
| D25-3a Shim draft on 2.0.0 | Pass (`c477d3b`, no overlay) | 26 passed (`17a-…`) | none |
| D25-3b Shim draft control at `2.0.0-dev.1` | Pass (commit-specific control) | TEST-RESULTS-D-0025 D25-3b: only the version test fails there | none |
| D25-3c CPGA's own tests | Pass (`c477d3b`) | 30 passed (`17b-…`) | none |
| D25-3d CPGA real runs | Pass (`c477d3b`) | E-8 | none |
| D25-3e Control on the CPGA commit | Pass (commit-specific control) | TEST-RESULTS-D-0025 D25-3e | none |
| D25-3f GA side with the draft | Pass (`c477d3b`) | 224 passed, 1 skipped (`17c-…`) | none |

### K. Results on the head `cdbb624` (v2, D-0031 B3)

**What I ran on.**
- **Head:** `cdbb6246e04ce1f9e920fcc00e03cda356d1cbcc`, the B2a commit, which changes comments only, on the docs commit `dd78c52`. The tag `2.0.0` is on `c477d3b`.
- **Exports:** fresh `git archive` exports: one of the whole tree, and one of `toybwr/` and `requirements.txt` only for the model-only run.
- **Environment:** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1. One BLAS thread. No `BWR_*` variable set.
- **Window:** 12:59Z to 13:09Z. The suites and CALC-006 ran at the same time on a shared machine, so **I do not judge any time here.**
- **Driver and logs:** `tests/logs-B3-cdbb624/run_B3.sh`; the logs are in the same folder.

**What changed from `c477d3b`** (`git diff --name-only c477d3b cdbb624`):
- `toybwr/tests/` (9 files): the F-0335 commit `d90131e` and B2a.
- `tests/`: the two integration-test files of `f729ca8` and the F-0335 lock changes.
- `docs/`, `README.md` and `docs/glossary.md`.
- `benchmarks/analyze.py`, changed by F-0323 in `ebc0cc7`. This is the only product path that changed. It does not change the model or the data. No data file changed.

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| K-1 Model-side suite, own process | 10.1; AC-5 | Pass | 397 passed, 8 skipped; exit 0. Every skip is named in user terms (`01-model-suite.log`) | none |
| K-2 GA-side suite, own process, which is also I-2 | 10.2; INTEG I-2 | Pass | 228 passed, 1 skipped; exit 0. The skip is `tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline", the same skip as before, at a new line (`02-ga-suite-I-2.log`). 228 equals QA's I-2 count with the two integration files, which are now committed | none |
| K-3 Lock, model-side reader, own process | 7.3, 7.6 | Pass | 18 passed, 2 skipped (the problem triples) (`03-lock-model-side.log`) | none |
| K-4 Lock, GA-side reader, own process | 7.3, 7.6 | Pass | 19 passed (`04-lock-ga-side.log`) | none |
| K-5 I-1, shim test | INTEG I-1 | Pass | 26 passed (`05-I-1-shim.log`) | none |
| K-6 Model-only run (UC-004) | 9.8; 10.1; F-0335; F-0344; F-0351 | Pass | `ssga` not findable (`07-…`). 397 passed, 8 skipped; exit 0. The 8 skip lines use user terms (`06-model-only-suite.log`) | none |
| K-7 "0 in messages" for `cost`, `n_fresh`, `n_lim` | user guide, "Your numbers differ…" table ("must be identical (0 in messages)") and "Messages of the model-only run"; SPEC-TECH-001 7.4 | Pass | `zero_keys.py` changed one value of each in a scratch copy of `_2.0.0`, and of the two diagnostics too. The model-side lock prints `lock tolerance 0: exceeded; reproducibility limit 0: exceeded` for each of the five outputs, which is the guide's text exactly (`08-zero-in-messages.log`) | none |
| K-8 F-0335, F-0344 and F-0351 messages on the head | F-0335; F-0344; F-0351 | Pass | The eleven files of `d90131e` are byte-identical to patch v3; `test_physics.py` differs only by B2a. Review tests `tests/F-0335/test_f0335_explain_difference.py`: 30 passed, 3 xfailed (F-0355, deferred) (`09-review-tests-on-head.log`) | F-0351 closed |
| K-9 CALC-006 v4.7 at `cdbb624` | 6.4; 6.6.1 rule 7; C-1 to C-3 | Pass | 165 of 165 measured checks pass. The eight 764 maps give the values of C-3 again (flat (b) and warm equal to `MAP_RECORD` on every map). The fast-set and `V13_MAP_RECORD` checks against the exported `test_physics.py` pass. Run time 487 s on a shared machine (`build/calcs/CALC-006-diffusion-verification.ipynb`, Setup: "commit: cdbb6246e04c…") | none |
| K-10 B2a changes comments only | D-0031 v1.1 B2a | Pass | `git diff dd78c52 cdbb624` touches `toybwr/tests/test_physics.py` only: 15 insertions, 13 deletions. The AST with docstrings removed is identical, so no code, value or bound changed | none |

**Not rerun here** (not in my B3 task): I-3 to I-7, the CPGA real runs and the time budget. The Release Manager's tag checks cover the tag. The F-0323 change to `benchmarks/analyze.py` is the Engineer's, under its own finding.

### L. WT-g on T2 `dbafa59` (v3, D-0036 T-M4.9b-5)

**What I ran on.**
- **Commit:** `dbafa5964614b95a5d227829987c99d0d2407fb8` (T2), the head of `toybwr-hardening`. `MODEL_VERSION` is 2.0.0, and the identifier is `bwr-toy-2.0.0+data.4b40e548443b`. When I ran, the local tag `2.0.0` was still on `c477d3b`; the Release Manager moves it to T2 next.
- **Exports:** fresh `git archive` exports in my own scratch folder: the whole tree, and `toybwr/` alone for the "ssga absent" run. The worktree was clean and at T2 before and after.
- **Environment:** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, Linux x86_64. No `BWR_*` variable set.
- **One core:** every command ran under `taskset -c 0` on a quiet machine. The load average was 0.63 at the start, and no other heavy job was running.
- **Window:** 08:37:45Z to about 08:40:20Z, 2026-12-08.
- **Driver and logs:** `tests/logs-WT-g-T2/run-WT-g-T2.sh`, with the logs in the same folder.

**What changed from `cdbb624`** (`git diff --name-only cdbb624 dbafa59`):
- Product paths: `toybwr/model.py` (the corrected cells, decision #18) and `ssga/reference_ga.py` (docstrings only, F-0387 (d)). `toybwr/version.py` is back at 2.0.0, so it shows no net change. No data file changed.
- Tests: `toybwr/tests/`, which is commit B of `2.0.0-dev.2` and T2's pin test.
- Baselines: `_2.0.0-dev.2` is new, and `_2.0.0` is regenerated.
- Docs: `docs/`.

| Test | Traces to | Pass/Fail | Evidence | Finding |
|---|---|---|---|---|
| L-1 Model-side suite, own process | T-M4.9b-5; 10.1 | Pass | 406 passed, 8 skipped; exit 0; **30.4 s** (`01-model-suite.log`). Every skip is gated on the version or on GA glue: the problem triples (2); the step-baseline metadata test, which applies only to an intermediate version (1); and the 1.x-only checks (5) | none |
| L-2 GA-side suite, own process | T-M4.9b-5; 10.2 | Pass | 228 passed, 1 skipped; exit 0; **83.7 s** (`02-ga-suite.log`). The skip is `tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline". `tests/test_bwr_toy.py` (TB) is unchanged and passes | none |
| L-3 Lock, model-side reader, own process | 7.3, 7.6 | Pass | 18 passed, 2 skipped (the problem triples); 3.0 s. The reader selects `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0`, and `ssga` is not imported (`03-…`, `07-…`) | none |
| L-4 Lock, GA-side reader, own process | 7.3, 7.6 | Pass | 19 passed; 2.4 s. The reader selects `…_2.0.0` (`04-…`, `06-…`) | none |
| L-5 Both readers in one process are refused | 9.8 (by design) | Pass | Exit 2 at collection. The model-side blocker stops `import ssga` in the GA-side reader (`08-…`) | none |
| L-6 `toybwr` tests with `ssga` blocked | AC-15; 10.1 | Pass | L-1 ran with the `conftest.py` blocker active | none |
| L-7 `toybwr` tests with `ssga` absent from disk | AC-15; 9.8 | Pass | `find_spec('ssga')` is None (`09-…`). 406 passed, 8 skipped; exit 0; 31.4 s (`10-…`). The skips are the same as L-1's: since F-0344 the isolation check passes here without a skip | none |
| L-8 Import-isolation test, own process | AC-15; 9.8 checks 1 to 3 | Pass | 8 passed; 1.3 s (`05-isolation.log`) | none |
| L-9 Time budget: L-1 + L-2 on one core | T-M4.9b-5 (at most 5 minutes) | Pass | 30.4 s + 83.7 s = **114.1 s**, a margin of 185.9 s. On `c477d3b` it was 91.4 s. The GA side is 25.8 s longer because the two integration-test files (committed in `f729ca8`) are now in the suite. The model side is 3.1 s shorter | none |
| L-10 The baseline T2 carries | CELLS 7; FINAL 3 | Pass | All 218 arrays of `_2.0.0` are byte-identical to `_2.0.0-dev.2` (`tests/T2-bit-identity-D-0036.md`). Through that baseline, T2 carries the V-13 and batch-effect numbers that CALC-006 v5 and CALC-012 v5 measured on `2.0.0-dev.2` | none |

**Counts against the earlier records.**
- **Model side:** 397 passed, 8 skipped on `c477d3b` and `cdbb624`; 406 passed, 8 skipped on T2. The 9 new tests are `test_control_cells.py`, which has 3 tests on each of 3 cores (commit B of `2.0.0-dev.2`).
- **GA side:** 228 passed, 1 skipped, the same as on `cdbb624`.

**Not rerun here.** This section does not rerun three things:
- **I-1 to I-7, WT-h and WT-h2:** these are the Engineer's T-M4.9b-4/12/6 runs on T2.
- **CALC-006 v5 and CALC-012 v5:** they ran on the tag `2.0.0-dev.2`. Since T2 differs from `2.0.0-dev.2` only in `toybwr/version.py`, `ssga/reference_ga.py` (docstrings) and the test files, they hold for T2.
- **The CALC-015 check:** it is recorded in `tests/CHECK-CALC-015-D-0035.md`.

## Findings

v3: none new; I did not use F-0391. F-0378 (the decision #17 set under the corrected cells) is handed to the QA Reviewer with its resolution.

v2: none new; I did not use F-0359. F-0351 is closed (K-8), F-0287 is closed (decision #17 final), and my F-0340 line is added in `tests/results-WT-g.md` v4 (QA closes F-0340). v1: none new. I did not use F-0330. Existing findings that these results touch:
- F-0325 (I-5 wording; Architect).
- F-0323 (`analyze` on all-infinite medians; kept out of 2.0.0).
- F-0327: Q-2 is done in `tests/results-WT-g.md` v2, and QA confirms it. Q-1, Q-3, Q-4 and Q-5 belong to other roles.

## Conditions that remain open (not mine to close)

1. ~~**Decision #17.**~~ **Closed in v2.** The customer chose option (0), so the per-map bounds are final (`log/decisions.md` row 17; SPEC-TECH-001 v7.15 6.6.1). No rerun is needed: `V13_MAP_RECORD` is unchanged.
2. **At the tag (v3).** The tag `2.0.0` moves to T2 `dbafa59` (D-0036). Section L is the record for T2. If the tag lands on any commit other than `dbafa59`, rerun `tests/logs-WT-g-T2/run-WT-g-T2.sh` on that commit. The v2 text below applies to the old tag on `c477d3b` only. **(v2)** If the tag commit is not `c477d3b`, the Release Manager's byte-identity check decides whether G-6 and E-1 to E-7 hold. The same holds for every "`c477d3b`" row here: each holds for the tag only if the tag commit's product paths, data and test files equal `c477d3b`'s. If they do not, rerun `tests/run_T-M5-2.sh` with `T` set to the tag commit.

## How to reproduce

`bash tests/run_T-M5-2.sh /home/user/ga-team <empty scratch folder>` from the workspace root. It takes about 11 minutes, most of it the five-seed CPGA run. It needs Python 3.13 with numpy, scipy and pytest, plus `taskset` and `bc`. It writes only to the scratch folder and to `tests/logs-T-M5-2/`.

## Proposed glossary entries

- **Carried over (test result):** a result recorded on another commit, which holds for the commit under test because every file it depends on is byte-identical there.
- **Stored fast V-13 set:** the short list of adversarial loadings per core, recorded by CALC-006 for each MAJOR version, that the suite's V-13 tests solve in every run.
- **Per-map bound:** the largest flux difference one named 764 map may reach, by start type, in place of the 1e-4 rule (2.x; final under decision #17).
