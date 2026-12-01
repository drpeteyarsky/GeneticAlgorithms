---
id: TEST-RES-M4.1-WT-a
type: test-results
author_role: test-engineer
milestone: M4.1
version: 1
status: in-review
owner: team
inputs: [D-0017, REL-BRANCH-001, "SPEC-COMP-M4.1-LOCK (v1 as assigned; v1.1 section 4.2 read for F-0260)", "SPEC-TECH-001 (v7.2 as assigned; v7.3 read for F-0260 and F-0267)", TEST-PLAN-M4, CALC-SUITE-TIMING-M4.1, F-0260, F-0261, F-0267]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Results WT-a: lock artefacts on the team branch (T-M4.1-7) and suite timing (T-M4.1-8)

## 1. Summary

- **T-M4.1-7 is done.** I copied the seven files of the lock note's section 3 to the team branch and committed them as `ed029b864a648ee5888bde528d66b66abb82b558` on `toybwr-hardening`, worktree `/home/user/ga-team`. All seven committed blobs have the expected SHA-256. Nothing else changed. I did not push.
- **T-M4.1-8 passes.** `python -m pytest tests` on unchanged product code: **76 passed** in each of three runs, wall time **13.4 to 14.0 s** on one core. The limit is 300 s and the target is 180 s (B-5.1, SPEC-TECH-001 10.4).
- **B0's real size (7.6): 1,918,841 bytes** (1.83 MiB): the `.npz` is 1,903,084 bytes and the `.json` is 15,757 bytes. That is inside the "about 2 MB or less" per pair that 7.6 estimates.

**Terms.**
- **WT-a:** the timing window for this task. I used the machine alone for the timed runs (section 3.2).
- **Wall time:** the elapsed clock time of one whole `pytest` process, from start to exit.
- **Per-file time:** the sum of the setup, call and teardown durations that `pytest --durations=0` reports for the tests of one file.

## 2. T-M4.1-7: the seven files

Sources are the workspace folders `build/prototypes/regression/`, `adversarial/` and `batch/`. All three folders held their named files, so I raised no missing-file finding.

| # | Repository path | Bytes | SHA-256 of the committed blob (`git show HEAD:<path> \| sha256sum`) | Equals the assigned hash |
|---|---|---|---|---|
| 1 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | 1,903,084 | `16462e6a3f1b18b1b5acf1cefa7f01e6d891ed7c03637eca58a419649f55b999` | yes |
| 2 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | 15,757 | `1526c53446ae3ff01557b9e6a380d3610e53154b4a7884b73acc771e5e115a9e` | yes |
| 3 | `toybwr/tests/data/bwr_toy_adversarial_set.npz` | 3,314,668 | `a746c233b8d26ba7866883beadfd67e36ce30994b1533c1f00393def175bc5ff` | yes |
| 4 | `toybwr/tests/data/bwr_toy_batch_set.json` | 1,032,116 | `c026c66f01761a182cbd44128f65f106f1582b896533e33d303778eac9289e87` | yes |
| 5 | `tests/make_bwr_regression_baseline.py` | 26,293 | `dbb46c7ff3d768a4f681b14ab10a9318e3b261e021feaac3ca8ae0b41ebb668b` | yes |
| 6 | `tests/make_bwr_adversarial_set.py` | 32,263 | `899bd686d55e88ebac86a86c946faa2ba444be3413cea43523826f7210a9a86e` | yes |
| 7 | `tests/test_bwr_toy_regression.py` | 10,708 | `87237e342770a77ac3e207dffdba3b7150de24f8887330f2d358b98c7cec8635` | yes |

Checks:
- `git ls-tree -r HEAD --name-only` under `toybwr/` lists only the four files in `toybwr/tests/data/`. There is no `__init__.py` and no product code (SPEC-TECH-001 7.3).
- The commit changes exactly these 7 files, with 2,131 lines added and none removed. Its parent is `2de313f9` (the B0 commit). Its message starts "T-M4.1-7: move the M3 lock artefacts into the repository".
- `git status --short` was empty after the commit.

## 3. T-M4.1-8 (WT-a): the suite on one core

### 3.1 Method

I followed CALC-SUITE-TIMING-M4.1 (WT-a0) step 2, in `/home/user/ga-team` at commit `ed029b86`:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
cat /proc/loadavg
taskset -c 0 python -m pytest tests -q -p no:cacheprovider --durations=0
```

I ran it three times in a row and timed each run with `date +%s.%N`. Environment: Linux x86_64 (4 CPUs, pinned to CPU 0), Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1. These are the same versions as in the B0 metadata.

### 3.2 Machine state

| When (UTC) | 1-min load before | 1-min load after | What else was running |
|---|---|---|---|
| Run 1, 23:36:19 | 0.03 | 0.18 | No compute. The Architect and the Writer were reading and writing documents only (as the Team Lead reported, with a 1-minute load of 0.08 at dispatch). `ps` showed no other busy process. |
| Run 2, 23:36:33 | 0.18 | 0.36 | as above |
| Run 3, 23:36:47 | 0.36 | 0.50 | as above |

The load rises because of my own pinned run. One busy core gives a load near 1.

### 3.3 Totals

| Run | Wall (s) | pytest's own figure (s) | Sum of per-file times (s) | Result |
|---|---|---|---|---|
| 1 | 13.39 | 12.99 | 11.90 | 76 passed |
| 2 | 13.92 | 13.54 | 12.70 | 76 passed |
| 3 | 14.03 | 13.66 | 12.79 | 76 passed |

The gap between the sum of per-file times and pytest's own figure, about 0.9 to 1.1 s, is collection, imports and the phases under 5 ms that `--durations` hides. So each per-file time below is a lower bound.

### 3.4 Per file, against the lock note's budgets

Budgets are from SPEC-COMP-M4.1-LOCK v1.1, section 4.2 (after F-0260).

| File | Tests | Run 1 (s) | Run 2 (s) | Run 3 (s) | Budget (s) | Within |
|---|---|---|---|---|---|---|
| `tests/test_bwr_toy.py` | 15 | 0.98 | 1.08 | 1.05 | 15 together with the next two | yes (5.07 / 5.70 / 5.63 together) |
| `tests/test_reference_ga.py` | 18 | 3.80 | 4.17 | 4.26 | (shared, above) | yes |
| `tests/test_ssga.py` | 12 | 0.29 | 0.45 | 0.32 | (shared, above) | yes |
| `tests/test_cpga.py` | 12 | 4.78 | 4.92 | 5.04 | 10 | yes |
| `tests/test_bwr_toy_regression.py` (the lock) | 19 | 2.05 | 2.08 | 2.12 | 10 | yes |
| **Whole suite (wall)** | **76** | **13.39** | **13.92** | **14.03** | **≤ 300, target 180** | **yes** |

The slowest single phases (run 1) are `test_cpga.py::test_hooks_leave_results_unchanged` (2.80 s) and `test_reference_ga.py::test_ga_reproducible_elitist_with_hall_of_fame` (1.58 s). The lock's slowest phase is the module setup that evaluates every case (1.29 s), followed by the three command-line subprocesses (about 0.76 s).

### 3.5 Verdict

T-M4.1-8 passes. On the team branch at B0's code, the copied lock passes unchanged (19 of 19) and the whole suite takes about 14 s on one core. This confirms the riskiest assumption in the lock note (section 5). The lock alone takes about 2.1 s, against its 10 s budget and the "about 3 s" in the M3.1 records.

## 4. Lock behaviour on the branch (TP-31, TP-32; evidence for F-0261)

I exported `HEAD` with `git archive` into a scratch folder outside the repository, three times, and changed each copy as follows. Then I ran `python -m pytest tests/test_bwr_toy_regression.py -q -p no:cacheprovider -rfE` in each copy with one BLAS thread. The repository was not changed.

| Scenario | Change in the copy | Result | Matches |
|---|---|---|---|
| `data-edit` | `ssga/data/bwr_toy_data.json`: `"k0": 1.04,` → `"k0": 1.0401,` (one occurrence, edited as text) | 1 failed, 18 errors. Each fails with the B-5.6 message naming that file. | TP-31, B-5.6 |
| `copy-differs` | `ssga/data/` copied to a new `toybwr/data/`, and the same edit made in the `toybwr/data/` copy only | 1 failed, 18 errors. Each fails with the B-5.6 message naming the `toybwr/data/` file. | B-5.6 (the lock's hash check of `toybwr/data/`) |
| `tol-1e-5` | `ssga/bwr_toy.py`: the four `tol=1e-6,` → `tol=1e-5,` (as in the M3.1 run) | 12 failed, 7 passed. All 11 evaluation and problem cases fail with B-5.7 messages, and so does the 560-core command line. | TP-32, B-5.7 |

These are the same counts as the M3.1 prototype on the v0 export. The exact messages are quoted in F-0261's Resolution.

The byte-equality guard of the two data copies (SPEC-TECH-001 9.2, `tests/test_bwr_toy_data_copies.py`) lands at M4.10. Its message cannot be run yet.

## 5. Results table (C11)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| T-M4.1-7 copy: seven files, byte-identical, nothing else under `toybwr/` | Pass | Section 2; commit `ed029b86` | – |
| TP-01 (lock passes on B0's code) | Pass | 19 of 19 in each of three runs | – |
| TP-27 (1): whole suite on one core ≤ 300 s, target 180 s | Pass | 13.4 to 14.0 s wall, 76 passed | – |
| TP-27 (2): `toybwr/` alone in an empty folder | Not run | `toybwr/tests/` has no tests until M4.10 | – |
| TP-31, manual: data-edit case | Pass | Section 4, `data-edit` | – |
| TP-32, manual: tolerance case | Pass | Section 4, `tol-1e-5` | – |
| B-2.3 existing files unchanged and passing, including `test_cpga.py` | Pass | Section 3.4 | F-0260 (confirmed) |
| `test_cpga.py` against SPEC-TECH-001 9.5, 3.10 and 3.11 | Pass (no rebinding; every model name used is frozen) | `F-0267` Resolution | F-0267 |

## 6. How to reproduce

1. `cd /home/user/ga-team`, then `git checkout ed029b86` (or stay on `toybwr-hardening` at that commit).
2. Run the commands in 3.1 three times. Record `cat /proc/loadavg` before and after each run.
3. Sum the setup, call and teardown lines of each file, for example: `grep -E '^[0-9.]+s (setup|call|teardown) ' run.log | awk '{split($3,a,"::"); s[a[1]]+=$1} END{for(k in s) print k, s[k]}'`.
4. For section 4, run `git archive HEAD | tar -x -C <empty folder>`, make the change, and run the lock there.

## 7. Proposed glossary entries
- **Wall time:** the elapsed clock time of a run, from start to finish.
- **Pinned run:** a run limited to one processor core with `taskset`, with numerical libraries set to one thread.
