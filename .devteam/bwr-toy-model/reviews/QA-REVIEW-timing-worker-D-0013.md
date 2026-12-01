---
id: QA-REVIEW-timing-worker-D-0013
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: draft
owner: team
inputs: [F-0233, BN-D-0012-engLean, "SPEC-TECH-001 (v6.3, in review; assignment named v6.2) 11.1 rule 2c", build/prototypes/solver/timing_worker.py, build/prototypes/solver/test_timing_worker.py, build/prototypes/solver/va/, build/prototypes/solver/slot-a/, build/prototypes/solver/slot-b/, build/prototypes/solver/slot-hashes-D-0013.tsv, _runs/D-0013-engA/timing-worker-D-0013.patch, _runs/D-0013-engA/plan-listing-D-0013.txt]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner, liaison]
---

# QA review QA-REVIEW-timing-worker-D-0013 of the D-0013 timing-worker plans and the `va` copy
Verdict: pass with fixes

**Ready for the windows.** Nothing blocks WT-AA, WT-2 or WT-P. I raised one minor finding, F-0245: two texts in the plans do not match SPEC-TECH-001 v6.3. The WT-AA stop rule names WT-2 where v6.3 gates WT-P's judged series, and L4's judged label names the 1.1x bar where C4 is class S (1.3x). The worker applies neither text, and every count is right. Fix it before the WT-AA result is applied, or have the notebooks state v6.3's gate and bar. WT-AA must run before WT-P's judged series. The worker does not enforce the order of windows.

I ran tests only and no timing. A *slot* is one of the two folders, `slot-a/` and `slot-b/`, that each hold a byte copy of every timed version (11.1 rule 2c).

## 1. Files reviewed
| File | SHA-256 (as reported by the Engineer and checked by me) |
|---|---|
| `build/prototypes/solver/timing_worker.py` | `fce0098619f912c798fc5cc09d4a19e96cc641379c413c9ce497551f97ac421a` |
| `build/prototypes/solver/test_timing_worker.py` | `222b5c4499f6d9e3be31973785771b78df4fff5c71da0929ee5408c59666517b` |
| `build/prototypes/solver/slot-hashes-D-0013.tsv` | `7aad9ec814dc7af71487a495c458f3de6c70fd78639018f8b6019e1985be66d4` (equal to my input copy) |

The diff I read is `_runs/D-0013-engA/timing-worker-D-0013.patch`.

## 2. Tests
- `python -m pytest -v test_timing_worker.py` in `build/prototypes/solver/`, with `PYTHONDONTWRITEBYTECODE=1` and the pytest cache off, on Python 3.13.18 and pytest 9.1.1: **34 passed in 0.20 s**. That matches the Engineer's 34 passed.
- On a copy outside the workspace, 4 tests skip, because the CALC-011 notebook they compare against is not there (30 passed, 4 skipped). The in-place run is the one that counts.
- `session --plan-only` for WT-AA, WT-2 and WT-P: each exits 0. Text and JSON plans are identical to the Engineer's `plan-listing-D-0013.txt` and `plan-WT-*.json`.
- Refusals checked by hand: `--compare v0=c4` on WT-2 exits 2 with a clear message; `--window WT-Q` and `--info` are rejected by the argument parser.
- No `__pycache__` was written into any export or slot copy. The worker, test and hash-list digests did not change.

## 3. The plans against the Engineer's group A task
| Window | Task asks | Plan (`d0013_plan`) | Result |
|---|---|---|---|
| WT-AA | headline only, at least 4 series, n_s = 65 | v0 / va, 240 / 75 / 1, k = 4, n_s = 65, judged first, own raw file, 86 s; stop rule carried in the plan | matches; 4 × 65 is the rule 2b headline row of v6.3 rule 2c, and k = 4 completes the cycle of four |
| WT-2 | L4 at the headline plus P = 1 information | v0 / L4, 240 / 75 / 1 at 3 × 65 (judged), then 240, 560 and 764 at P = 1, k = 1, n_s none (rule 2's floor) | matches; the label "1.1x bar" is wrong for class S C4 (F-0245 item 2) |
| WT-P | Lv only | v0 / Lv, 240 / 75 / 1 at 4 × 65 (judged, 11.7 item 1), then the five 11.7 item 3 information series, 222 s | matches |

- `session` builds only these plans. `--compare` is optional and must name the plan's comparison exactly. `--info` is gone.
- **n_s reaches each series.** `run_session` passes `cfg["n_s"]` to `paired_series`, and the series engine is unchanged by the diff. `test_session_passes_n_s` shows 65 pairs where n_s decides, and 100 or 200 where rule 2's 10 s of R time decides. It also shows the four series of WT-AA fill the four cells of the cycle in order. `test_session_wt2_info_series_use_rule_2_only` shows the P = 1 series stop at rule 2's floor.
- Judged series come first and information series after. That fits 11.3 Budget, where unjudged information runs are dropped first. Replacement series still run after all planned series of the window (rule 2c).
- The WT-AA raw record carries the plan, with the stop rule, and both versions' slot tree digests (`slots`). The worker does not compute M or SE, so the notebook applies the stop rule.
- **Stop rule text (F-0245 item 1).** The plan says to apply the rule "before the WT-2 candidate series start". v6.3, written from the Team Lead's D-0013 ruling, puts WT-AA before WT-P's judged series and gates those. The test `test_d0013_plan_wtaa` asserts "WT-2" in the text.

## 4. `va` against `v0`, and the hash list
I hashed every file myself with my own script. I did not use the worker's code for this, though the digest formula matches the worker's `tree_digest`.

| Folder | Files | Symbolic links | Tree SHA-256 |
|---|---|---|---|
| `v0` | 675 | 0 | `9ae9360fb4c0107e3e93f6dc234a392d9b67426f11c96e980dc76bf1ab27419e` |
| `va` | 675 | 0 | same |
| `slot-a/va`, `slot-b/va` | 675 each | 0 | same |
| `slot-a/v0`, `slot-b/v0` | 675 each | 0 | same |

- `diff -rq --no-dereference` finds no difference between `v0` and `va`, between `va` and either slot copy of `va`, or between `v0` and either slot copy of `va`. File types and permission modes are the same in `v0` and `va`. **`va` is a byte-for-byte copy of `v0`.**
- **`slot-hashes-D-0013.tsv`.** It has a header and 675 lines, all for `va`, all "ok", with no duplicate paths. Its set of paths equals the files of `va` and of `v0`. On every line, the source, slot a and slot b hashes equal the hashes I computed now for `va`, `slot-a/va` and `slot-b/va`, and the source hash equals `v0`'s hash of that file. 0 lines differ.
- I did not open `slot-hashes-D-0011.tsv`, because it is not among my inputs. I compared against `v0`'s files directly instead, which is the stronger check.
- The worker's `check_slots` passes for v0, va, L4 and Lv. Each version's slot digest equals its source export's: L4 `873ff4ac…78038a643` (676 files) and Lv `7b977b73…cfca97177` (676 files).

## 5. Two-character names
- Versions in each window: WT-AA {`v0`, `va`}, WT-2 {`v0`, `L4`}, WT-P {`v0`, `Lv`}. **Every version-folder name has two characters,** and each exists under the same name in `slot-a/` and `slot-b/`. The slot folders' names have equal length. `test_d0013_plans_names_equal_length` checks the names in the plans.
- v6.3 asks for the copy's name to have the same length as the names used in WT-P. `va` meets it.

## 6. House standards, readability and safety
- `d0013_plan`, `planned_length` and `run_session_cmd` have accurate docstrings with arguments, return values and errors. The new tests have docstrings. Comments explain why, for example why k is raised to 4 and why WT-2's P = 1 series have no planned time.
- The module change note records the D-0013 change. `v6_plan` is kept as a library function but cannot be reached from the command line, and the change note says so.
- There are no secrets and no new file writes. A raw file is still never overwritten.
- **Test coverage is adequate** for the change: plan contents, equal-length names, n_s pass-through, the information-series floor, the listing and refusals. There is no test that the raw file of a WT-AA run holds the stop rule. The plan-only test covers the same plan object, so I raise no finding.

## 7. Notes for the Team Lead (no finding)
- **Check the A/A premise in the notebook.** The worker checks only that each version's two slot copies are identical, not that `va` equals `v0`. I recommend that the WT-AA notebook confirm `slots.v0.tree_sha256 == slots.va.tree_sha256` in the raw file before it computes M.
- WT-P holds only `v0 / Lv`, as the task says. v6.3 11.7 item 2 adds a series for each candidate that proceeds under 11.3. If C4 proceeds, that series is not in any plan yet.
- The spec still describes the full WT-2 grid. F-0241 already covers that gap.

## 8. Findings
| ID | Type | Severity | Summary |
|---|---|---|---|
| F-0245 | defect | minor | WT-AA stop rule names WT-2 instead of WT-P's judged series (v6.3); L4's judged label says 1.1x, but C4 is class S (1.3x) |

**F-0233 (confirmation as finder).** The fix is in place, and the A/A run can start. I leave closing F-0233 to the Team Lead, together with F-0245.
