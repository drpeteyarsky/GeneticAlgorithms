---
id: SPEC-COMP-M4.9-INTEG
type: component
author_role: architect
milestone: M4.9
version: 2
status: in-review
owner: team
inputs: ["D-0026 (the Team Lead's items 1 to 3: the validity rule with named paths; F-0315 closed, tag on c477d3b; I-6 and I-7 run; F-0325)", "findings/F-0325", "QA-REVIEW-M4.9 (v1: 1, 3.1, 3.2, 6, 7)", "SPEC-COMP-M4.12-FINAL (v1.3)", "SPEC-TECH-001 (v7.11: 11.2)", "D-0025 (T-M4.9-2)", "SPEC-TECH-001 (v7.10; 3.10, 3.11, 3.12, 4.7, 5.5 to 5.8, 9, 10.2)", "EXT-CPGA-001 (log/external/cpga-interface-usage.md)", "SPEC-COMP-M4.10-SPLIT (v1)", "NOTE-T-M4.9-3 (v1, draft; tests/note-T-M4.9-3.md)", "tests/draft-T-M4.9-3/test_cpga_usage_shim.py (SHA-256 dd43802c…99914fb)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---

# Component note: the M4.9 integration test set (T-M4.9-2)

## 0. Change note

**v2 (dispatch D-0026, 2026-12-02).** I wrote in the Team Lead's D-0026 items 1 to 3. Two rules change: I-5's pass rule leaves out wall-time keys, and 7.2 item 1 becomes the Team Lead's validity rule with named paths. Every other item, command, set-up rule and pass rule stays as v1 wrote it. No customer requirement changes.

| Section | Change | Basis |
|---|---|---|
| 1.1, 13 | New terms: *validity rule* and *wall-time key*. *Product paths* is kept, but 7.2 no longer uses it | D-0026 items 1 and 3 |
| 5, I-5 | The pass rule compares every value except the wall-time keys, and lists them: `time_s`, and any other key the file marks as a wall time | F-0325; D-0026 item 3 |
| 6 | Now "What has run". Adds the T-M4.9-4 results on the same tested pair. I-6 and I-7 are met. The I-2 skip is named. I-5 is reported "wall time aside" for both runs | D-0026 item 2; QA-REVIEW-M4.9 3.1; F-0325 |
| 7.1 | I-6 and I-7 have run. Nothing is left to run for a first time | D-0026 item 2 |
| 7.2 intro, item 1 | Item 1 is the validity rule: `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no exclusion. Any other tag commit goes to the Team Lead first. v1's "ignoring `toybwr/tests/`" and its two re-run sub-items are gone | D-0026 item 1; F-0315 closed (A) |
| 7.3, 8.2 | The shim test is committed after the tag, as the Team Lead ruled | F-0315 closed; QA-REVIEW-M4.9 3.2 |
| 12 items 1, 3 and 5 | Closed | D-0026 item 2 |

**A reference I read differently.** The assignment says to update "9 item 5". Section 9 has no item 5. Section 12 item 5 is the F-0315 point, so I updated that one.

**What I read for v2.** This note (v1), SPEC-COMP-M4.12-FINAL v1.3, SPEC-TECH-001 v7.11, F-0325, F-0327 and QA-REVIEW-M4.9. I did not read the T-M4.9-4 build note or its logs. Its results in section 6 come from QA-REVIEW-M4.9 and F-0325.

## 1. What this note is

This note fixes the integration test set of M4.9. It says what runs, where, against which commits, and what counts as a pass. It is the "Integration (M4.9)" line of SPEC-TECH-001 10.2 made concrete: "the reference GA, the benchmark scripts and the CPGA usage of EXT-CPGA-001 (shim test), through `ssga.bwr_toy`".

The Test Engineer ran a prototype of this set before this note existed (NOTE-T-M4.9-3). I wrote the set so that it agrees with what was run. Section 6 says, item by item, what that run already covers and what still has to run.

The design is in SPEC-TECH-001 sections 3.10 to 3.12, 5.7, 5.8, 9 and 10.2. This note changes none of it.

**Spec version.** D-0025 names SPEC-TECH-001 v7.9. The copy I was given is v7.10. Its change note touches only 6.10, 12.1.1, 13, 14, 14.1 and 15, none of the sections this note uses. I cite v7.10.

### 1.1 Terms

- **Shim:** the module `ssga.bwr_toy`. It re-exports the model's own names from `toybwr` and holds the GA glue (SPEC-TECH-001 9.3). The spec calls it the adapter; the two words mean the same module.
- **Fresh export:** a folder made with `git archive <commit> | tar -x`. It holds exactly the committed files of one commit, with no working-tree edits and no ignored files.
- **Tested pair:** the two commits one integration run uses: the team commit (the model at the version under test) and the CPGA commit (the CPGA thread's code).
- **Overlay:** copying the CPGA's own files from the CPGA export over the team export, so the run folder holds the team's model and the CPGA's code.
- **Real calls:** the CPGA's own code (`ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `benchmarks/run_cpga.py`, `tests/test_cpga.py`) calling the model, as opposed to a test that imitates those calls.
- **Product paths:** `toybwr/` without `toybwr/tests/`, plus `ssga/` and `benchmarks/`. A change outside these paths cannot change what the integration runs exercise, except the test files themselves. *(v2: 7.2 no longer uses this set. It uses the validity rule.)*
- **Validity rule (v2):** the Team Lead's rule that results recorded on `c477d3b` stand for 2.0.0 only if `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no exclusion (7.2 item 1).
- **Wall-time key (v2):** a key in a result file that holds a time read from the clock, such as `time_s`. No rerun can reproduce it, so I-5 leaves it out of the comparison.

## 2. Scope

### 2.1 What the set proves

1. Every name, data file, input shape and result key in EXT-CPGA-001 works at 2.0.0 through `ssga.bwr_toy` (SPEC-TECH-001 3.10, 4.7).
2. The CPGA's real code runs to the end at 2.0.0 with no change to the CPGA code or the model (B-0.5 through 10.2).
3. The reference GA, the benchmark harness and the existing GA-side tests run at 2.0.0 through the shim, including pool workers (3.11, 3.12, 9.6, 10.2).
4. The saved-results stamp of 5.7 appears in the files the repository's own scripts write.

### 2.2 Version under test

Only `2.0.0`. It is the first version GA users and the CPGA thread meet. 1.0.0 and `2.0.0-dev.1` are internal and never reach them (5.5, 5.6).

### 2.3 What the set does not do

- It compares no CPGA or GA number with a bound. No spec sets one. The CPGA's numbers move at 2.0.0 because of the hot worth 0.22 (decision #3); CALC-014 is where the team states how 2.0.0 moves the model's outputs. The run records those numbers for the Liaison, as information.
- It changes no CPGA file and commits nothing to the CPGA branch (B-0.4).
- It does not test that the CPGA saves the model identifier. That is CPGA code; 5.8 has the Liaison ask the CPGA thread to do it (section 8).

## 3. Interface under test

The interface is the list in SPEC-TECH-001 3.10, reached through `ssga.bwr_toy`:

| Group | Names |
|---|---|
| Class and data | `ToyBWR()` with no argument, and `ToyBWR(ssga.bwr_toy.DATA_PATH)`; `ssga/data/bwr_toy_data.json` only |
| Attributes | `n_pos`, `nodes`, `mask`, `types`, `data["fuel_types"][T]["label"]`, `tp["cost_Musd"]`, `reference_pattern`, `cand_type`, `cand_E0`, `cand_batch` ("fresh", "once", "twice"), `cell`, `n_cells`, `n_cand`, `dE`, `n_steps`, `target_E`, `p_assy`, `lim["SDM_min"]`, `lim["bundle_power_limit_MWt"]` |
| Methods | `evaluate_loading(T, E0, fresh=FR)` on (P, 60), P from 1 to 75, never 1D; `kinf_hot(types, E)` on 1D (60,) |
| Result keys | `E_target`, `L_efpd`, `pbpr`, `sdm`, `cost`, `keff_rod`, `n_lim`, `rpf_states` |
| GA-side names | `reference_ga.Layout`, `reference_ga.fitness_terms`, `cpga.CLayout` (not model names; they show that the CPGA's code builds on the shim) |

Plus, for the harness: `register()`, `BWR_PROBLEMS`, `model()`, the `model_version` attribute of each BWR `Problem` (3.11), and the stamps of 5.7.

## 4. The run folder (setup rules)

Every item of section 5 runs in one run folder built this way. All work is in a scratch folder; nothing is written to either repository.

| # | Rule | Basis |
|---|---|---|
| S-1 | **Team side:** a fresh export of the team commit under test. Record its full hash. | 9.9 (the M3.5 method) |
| S-2 | **CPGA side:** a fresh export of the tip of `claude/project-thread-iijlec` (PR 10) at the time of the run. Read the tip with `git ls-remote origin` (read only) for both `refs/heads/claude/project-thread-iijlec` and `refs/pull/10/head`, and record the full hash. Do not trust the local remote-tracking ref. | EXT-CPGA-001 names the branch, not a commit |
| S-3 | **Overlay:** copy from the CPGA export over the team export exactly these files: `ssga/cpga.py`, `ssga/pairlog.py`, `ssga/reference_ga.py`, `tests/test_cpga.py`, `tests/test_reference_ga.py`, `benchmarks/run_cpga.py`. Never copy `ssga/bwr_toy.py`, `ssga/data/` or anything under `toybwr/` from the CPGA export: those are the model, and the CPGA branch holds v0. | 3.10, 9.1 |
| S-4 | **Compare before the overlay:** `cmp` every file of the CPGA export under `ssga/`, `tests/` and `benchmarks/` with the team export's copy, and record the list of files that differ. Expected: `ssga/bwr_toy.py`, the three `ssga/data` files and files the CPGA branch does not use. Any other difference in `ssga/` goes to the Team Lead in the record, because it means the CPGA runs on GA code the team branch does not have. | B-0.4 |
| S-5 | **Setup check** in the run folder: `ssga.bwr_toy.MODEL_VERSION == "2.0.0"`; `ssga.bwr_toy.ToyBWR is toybwr.ToyBWR`; `ToyBWR().version` and `ssga.bwr_toy.model().version` are equal, start with `bwr-toy-2.0.0+data.` and do not end with `.local`. | 5.1, 5.2, 9.4 |
| S-6 | **Environment:** no `BWR_*` variable set. Record the Python, numpy and scipy versions and the platform. | 11.1 (common run rules) |

## 5. The integration test set

All commands run from the run folder root. "Pass" is the whole pass rule; anything else fails the item.

| Item | What | Command (or method) | Pass | Basis |
|---|---|---|---|---|
| I-1 | **Shim test.** Each line of EXT-CPGA-001 as a check through `ssga.bwr_toy` | `python -m pytest -q -p no:cacheprovider tests/test_cpga_usage_shim.py` (the draft, copied in as `tests/test_cpga_usage_shim.py`) | all pass (26 on the draft) | 3.10, 4.7, 9.3, 9.4 |
| I-2 | **Whole GA side** with I-1 in place: the four unchanged files (`test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py`, `test_cpga.py`), the lock, the adapter test, the data-copy guard, the saved-results stamp test, and the `toybwr` suite in its own process | `python -m pytest -q -p no:cacheprovider tests` | no failure; every skip is named in the record with the version-gated item it waits for | 3.12, 5.7, 9.2, 9.4 to 9.8, 10.2, B-2.3 |
| I-3 | **The CPGA's own tests and the reference GA's**, from the CPGA commit | `python -m pytest -q -p no:cacheprovider tests/test_cpga.py tests/test_reference_ga.py` | all pass | 10.2, B-0.5 |
| I-4 | **Real calls**, three lengths | (a) `python benchmarks/run_cpga.py --seed 0 --pop 10 --gen 3 --out <scratch>`; (b) `python benchmarks/run_cpga.py --seed 0 --out <scratch>`; (c) the README's run, `python benchmarks/run_cpga.py --seeds 0 1 2 3 4 --workers 2 --out <scratch>` | each exits 0 with no traceback and writes its result files. Record the wall time and the best design's F, PBPR, SDM, cycle length, fresh cost and fresh count per seed (information, no bar; 2.3) | 3.10, 9.6, B-0.5 |
| I-5 | **Control on the CPGA commit** (v0 model, CPGA export alone, no overlay) | `python benchmarks/run_cpga.py --seed 0 --out <scratch>` in the CPGA export | every value in the CPGA branch's recorded `results/cpga/run_seed0.json` is equal in the rerun, **except the wall-time keys** (v2, F-0325). The wall-time keys are: `time_s` (top level; the run's wall time in seconds, which `benchmarks/run_cpga.py` writes from the clock), and any other key the file marks as a wall time. At `8f657667` `time_s` is the only one. They are left out of the comparison, and the record lists each one with its recorded and rerun values. Keys present only in the rerun are allowed and listed. This shows the export and commands are the CPGA thread's own, so I-4's differences come from the model version | — (method control for I-4) |
| I-6 | **Benchmark harness with pool workers** | `python benchmarks/run_bwr_benchmark.py run` with the smallest settings RB accepts, BWR-cost and BWR-margin plus one T problem, two workers; once with the default start method and once under `spawn` (set by a small wrapper, as the M3.5 callers check did); then `python benchmarks/run_bwr_benchmark.py analyze` on the raw file | both runs exit 0. Every BWR row has `model_version` equal to `ssga.bwr_toy.model().version`; T rows have none; the raw file has top-level `model_versions`. `analyze` exits 0, writes `model_versions.json`, and `results.md` has the line `Model version: <identifier> (<n> runs)` under each BWR problem | 3.11, 5.7, 9.6 |
| I-7 | **Reference GA script with workers** | `python benchmarks/run_reference_ga.py --seeds 0 1 --workers 2 --pop <small> --gen <small> --cycles 2 --out <scratch>` | exits 0. Each run JSON has top-level `model_version` equal to the identifier of S-5; each summary row has it; each text report, and standard output, ends with `model: <identifier>` | 3.6, 5.7, 9.6 |

I-1 to I-5 cover the CPGA. I-2, I-6 and I-7 cover the reference GA and the benchmark scripts. Together they are the 10.2 integration line.

## 6. What has run: T-M4.9-3 and T-M4.9-4

NOTE-T-M4.9-3 records one run on the tested pair **team `c477d3b`, CPGA `8f657667efee7e564e8d437bc19a70f54c65aa90`**. Its run folder follows S-1 to S-6. The team side is `c477d3b`, not commit B (`4871a68`) itself: `c477d3b` is B plus `5bba80a` (the manual's figure scripts) and `c477d3b` (the metadata test). NOTE-T-M4.9-3 states that neither changes model code or data. The record should say "on `c477d3b`", with B's model, rather than "on commit B". *(v2: `c477d3b` is now also T, the 2.0.0 tag commit; F-0315 is closed, option (A).)*

**T-M4.9-4 (v2).** The Engineer ran the set again on the same tested pair (team `c477d3b`, CPGA `8f657667…`), with the 8.2 version of the shim test, and ran I-6 and I-7 for the first time. QA-REVIEW-M4.9 (3.1) found every item met. I take the T-M4.9-4 column from that review and from F-0325. I did not read the build note.

| Item | T-M4.9-3 result | T-M4.9-4 result (v2) | Status |
|---|---|---|---|
| S-1 to S-6 | done; S-4 found only `benchmarks/run_reference_ga.py` and the three `ssga/data` files different (and `ssga/bwr_toy.py`, which S-3 never copies) | done. QA repeated S-2 and S-4: the CPGA refs still at `8f657667…`, and the six overlay files byte-identical on both sides. S-5 identifier `bwr-toy-2.0.0+data.4b40e548443b` | met |
| I-1 | 26 passed. Control on a `2.0.0-dev.1` export: 25 passed, only the version check failed | 26 passed | met |
| I-2 | 224 passed, 1 skipped | 228 passed, 1 skipped. The skip is named: `tests/test_bwr_toy_adapter.py:691`, version-gated | met |
| I-3 | 30 passed | 30 passed | met |
| I-4 | (a) 1.8 s, (b) 52 s, (c) 212 s on 2 workers; all ran to the end. Best-design numbers recorded | ran to the end; best-design table recorded | met |
| I-5 | every value equal except `time_s`, the wall time, which the run set aside; the rerun has one extra key, `best_dmax` *(v1 said "every value equal"; v2 states it under the v2 rule, F-0325)* | 3281 of 3282 values equal. The one that differs is `time_s` (62.5 s recorded, 67.8 s rerun) | met under the v2 rule |
| I-6 | not run | both start methods exit 0; stamps, `model_versions.json` and the `results.md` line as the rule asks. Settings pop 10, gens 5, not "the smallest RB accepts", because of F-0323 (an old `analyze` fault); QA accepted the departure | **met** (v2) |
| I-7 | not run | exits 0; `model_version` in each JSON and row; `model: <identifier>` at the end of each text and of standard output | **met** (v2) |

## 7. What must be re-run, and when

### 7.1 What still has to run (v2: nothing)

I-6 and I-7 ran in T-M4.9-4 on the tested pair team `c477d3b`, CPGA `8f657667…`, and met their pass rules (section 6). No item of section 5 is left to run for a first time. *(v1: I-6 and I-7 were still to run.)*

### 7.2 When the items must run again

The section 6 results for I-1 to I-7 stand for the 2.0.0 release only while both of these hold. Check both when 2.0.0 is tagged, and again just before the Liaison's notice to the CPGA thread (5.6, B-8.9):

1. **Same team content: the validity rule (v2; D-0026, the Team Lead's rule).** F-0315 is closed: option (A), and the 2.0.0 tag goes on `c477d3b`, T, the Test Engineer's last phase-1 commit (SPEC-COMP-M4.12-FINAL v1.4 4). The check is:

   `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt`

   It must list nothing. There is **no exclusion**: `toybwr/tests/` and `tests/` count like every other path. These paths hold "the scripts" of the Team Lead's D-0025 ruling: `benchmarks/`, the generators in `tests/` and the reference GA script (`benchmarks/run_reference_ga.py`).
   - With the tag on `c477d3b`, the list is empty by construction.
   - Any other tag commit goes to the Team Lead first, before it is tagged. He decides what, if anything, runs again.
   - The Release Manager records the check in the 2.0.0 tag record (FINAL v1.4 7 item 6). The same rule decides whether the WT-h and pre-check timings count for 2.0.0 (SPEC-TECH-001 v7.12 11.2).

   *(v1 ignored `toybwr/tests/`, re-ran I-1 to I-4 and I-6 to I-7 when a product path changed, and re-ran I-2 alone when only tests changed. v2 drops all three.)*
2. **Same CPGA commit.** `git ls-remote origin` still gives `8f657667efee7e564e8d437bc19a70f54c65aa90` for both refs of S-2. If T-M4.9-11 records another CPGA commit, this check decides which one is current.
   - If the tip has moved, re-run I-1 to I-5 at the new tip. The Liaison also asks the CPGA thread whether EXT-CPGA-001 still lists every use, because I-1 checks only what EXT-CPGA-001 lists.

If both hold, nothing of I-1 to I-7 needs to run again.

### 7.3 If the shim test is adopted

Section 8.2 changes the shim test before it goes into the repository. The changed file is run once as I-1 and I-2 on the commit that adds it. Nothing else re-runs, because the change is to a test file only. *(v2)* By the Team Lead's ruling, as QA-REVIEW-M4.9 3.2 records it, that commit comes after the tag. So it does not enter the 7.2 item 1 check, which compares `c477d3b` with the tag commit.

## 8. The shim test

### 8.1 Coverage

I checked `tests/draft-T-M4.9-3/test_cpga_usage_shim.py` against EXT-CPGA-001 line by line. Every line has an assertion:

| EXT-CPGA-001 line | Test |
|---|---|
| ToyBWR attributes used in `cpga.py` and through `reference_ga` | `test_cpga_attributes_present` (18 names), `test_cpga_attribute_values` |
| `data["fuel_types"][t]["label"]`, `tp["cost_Musd"]`, `cand_batch` values | `test_cpga_attribute_values` |
| Data file `ssga/data/bwr_toy_data.json` only | `test_cpga_data_file` |
| `evaluate_loading` on 2D (P, 60), one loading as (1, 60), P up to 75 | `test_evaluate_loading_one_loading_as_1_by_60`, `test_evaluate_loading_population_with_repeats` |
| Type indexes 0 or 1, fresh at 0.0, no NaN, repeated pairs not rejected | `test_evaluate_loading_population_with_repeats` |
| The eight result keys | `_check_result`, in both `evaluate_loading` tests |
| `kinf_hot` once on 1D (60,); no check may reject it | `test_kinf_hot_accepts_1d` |
| CPGA imports `R.Layout`, `R.fitness_terms` | `test_reference_ga_and_cpga_build_on_the_shim` |

The shim's identity rule (9.4) is `test_shim_names_are_the_model_objects`. The draft is valid evidence for the T-M4.9-3 run as it stands.

### 8.2 Changes before it goes into the repository

10.2 places the shim test on the GA side, so it belongs in the repository as `tests/test_cpga_usage_shim.py`. It imports `ssga`, so never under `toybwr/tests/` (9.8). When the Test Engineer adopts it:

1. **No hard-coded version.** The draft asserts `MODEL_VERSION == "2.0.0"`. A GA-side test must pass in every later version (10.2), so a PATCH release would fail it. Replace the check with rules that hold in every version: `ssga.bwr_toy.MODEL_VERSION is toybwr.MODEL_VERSION`, and the identifier is released (no `.local`). The "2.0.0" check stays in the run record, as S-5.
2. **Assertion order** in `test_cpga_attribute_values`: assert `reference_pattern is not None` before taking its shape, so a missing pattern fails with the clear message.

*(v2)* F-0315 is closed and the tag goes on `c477d3b`. By the Team Lead's ruling, as QA-REVIEW-M4.9 3.2 records it, the file is committed after the tag, and 7.3's run follows on that commit. QA found both changes above already made in the workspace copy (QA-REVIEW-M4.9 3.1). *(v1: the commit depended on where the tag went.)*

## 9. The CPGA's result files (F-0317)

NOTE-T-M4.9-3 found that the CPGA's result files carry no model identifier, so v0 and 2.0.0 CPGA results cannot be told apart from the files. Its F-0317 is the evidence for what SPEC-TECH-001 5.8 already plans: the Liaison asks the CPGA thread to save the identifier, to mark v0 results, and to rerun once on 2.0.0. The code is the CPGA thread's (B-0.4), so no integration item can test it, and the team changes nothing for it. I recommend that F-0317 be routed to the Liaison under 5.8, rather than treated as a team design change.

## 10. Riskiest assumption

**That the CPGA code the CPGA thread will run on 2.0.0 is the code we tested, and that it uses the model only as EXT-CPGA-001 says.**

- The second half is tested directly. I-4 runs the CPGA's real code at 2.0.0, so a use missing from EXT-CPGA-001 would show up there as a failure.
- The first half is the open part. EXT-CPGA-001 names a branch, not a commit, and the branch can move.
- The prototype for this assumption is NOTE-T-M4.9-3's run. The 7.2 item 2 check keeps the assumption true up to the notice.

## 11. Done when

1. S-1 to S-6 and I-1 to I-7 are met on one tested pair and recorded with both full hashes, the versions of S-6, and the name of every skip.
2. The checks of 7.2 pass at the tag commit and before the notice, or the items they name are re-run and pass.
3. If the shim test is adopted, the 8.2 version is in `tests/`, and 7.3's run passes.

## 12. Open points for the Team Lead

1. **I-6 and I-7.** *(v2: closed. They ran in T-M4.9-4 and met their rules; section 6.)*
2. **EXT-CPGA-001 names no CPGA commit.** I-1 checks the uses as listed on 2026-12-01. The 7.2 item 2 check is how I close that gap for the run.
3. **The I-2 skip.** *(v2: closed. The T-M4.9-4 record names it; section 6.)*
4. **F-0317 routing** (section 9).
5. **F-0315.** *(v2: closed, option (A). The tag goes on `c477d3b`. 7.2 item 1 holds the validity rule; the shim test is committed after the tag, 8.2.)*

## 13. Proposed glossary entries

- **Tested pair:** the team commit and the CPGA commit that one integration run uses, each recorded by full hash.
- **Overlay:** copying the CPGA's own files from its export over the team export, never the model files, so one folder holds the team's model and the CPGA's code.
- **Real calls:** the CPGA's own code calling the model, as opposed to a test that imitates those calls.
- **Product paths:** `toybwr/` without `toybwr/tests/`, plus `ssga/` and `benchmarks/`. A change outside them cannot change an integration result, except through the test files themselves.
- **Validity rule (2.0.0) (v2):** the Team Lead's rule that results recorded on `c477d3b` count for 2.0.0 only if `git diff --name-only c477d3b <tag commit> -- toybwr ssga benchmarks tests requirements.txt` lists nothing, with no path left out.
- **Wall-time key (v2):** a key in a result file that holds a time read from the clock, such as `time_s`. A rerun cannot reproduce it, so value-by-value comparisons leave it out and list it.
- **Shim (`ssga.bwr_toy`):** the GA-side module that re-exports the model's names from `toybwr`, so code written for the old single module keeps working. The same module the spec calls the adapter.
