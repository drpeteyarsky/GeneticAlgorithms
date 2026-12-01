---
id: QA-REVIEW-M4.1-lock
type: review
author_role: qa-reviewer
milestone: M4.1
version: 1
status: in-review
owner: team
inputs: [D-0017, REL-BRANCH-001, "SPEC-COMP-M4.1-LOCK (v1.1)", "SPEC-TECH-001 (v7.3 file as given; 7.3, 7.4, 7.6)", TEST-RES-M4.1-WT-a, "commit ed029b864a648ee5888bde528d66b66abb82b558 on toybwr-hardening", build/prototypes/regression/, build/prototypes/adversarial/, build/prototypes/batch/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.1-lock of the regression lock on the team branch (T-M4.1-9)
Verdict: pass

One polish finding (F-0266) is raised. It does not block acceptance.

## 1. What I reviewed

- The team branch `toybwr-hardening` in the worktree `/home/user/ga-team`. It holds one commit on top of the base `2de313f9` (the B0 commit): `ed029b864a648ee5888bde528d66b66abb82b558`, "T-M4.1-7: move the M3 lock artefacts into the repository". I reviewed that commit. There is no other commit to review.
- The workspace sources in `build/prototypes/regression/`, `adversarial/` and `batch/`.
- The Test Engineer's results, `tests/results-WT-a.md` (TEST-RES-M4.1-WT-a).

**Inputs note.** The assignment names SPEC-TECH-001 v7.2. The file I was given is v7.3. I checked the v7.2 and v7.3 change notes: neither changes 7.3 or 7.4. So the result is the same for both versions. One entry in my input list was cut off (it read only "7)"). I read it as "SPEC-TECH-001 v7.2, sections 7.3 and 7.4", which the task text names.

**Terms.**
- **B0:** the regression baseline made from main before any hardening change (`bwr_toy_regression_baseline_v0.npz` and `.json`).
- **Lock:** `tests/test_bwr_toy_regression.py`, the GA-side test that compares every case of SPEC-TECH-001 7.1 with B0 within its lock tolerance. It is the lock of record.
- **Lock tolerance:** the largest absolute difference the lock accepts for one output (7.4).
- **Blob hash:** the SHA-256 of a file as stored in the commit (`git show <commit>:<path> | sha256sum`).

I made no change to either checkout and ran no git command that writes. For my test run I used a `git archive` export of the commit in my scratch folder.

## 2. Results by point

| # | Point | Result | Evidence |
|---|---|---|---|
| 1 | Lock matches SPEC-TECH-001 7.3 and 7.4, with the CALC-003 tolerances and `cost` and BWR-cost `s` exact (F-0150) | Pass | 2.1 |
| 2 | Generator unchanged from M3.1 apart from the `--out` default | Pass (fully unchanged; the default was already right) | 2.2 |
| 3 | The seven hashes equal the workspace sources | Pass | 2.3 |
| 4 | Nothing outside the lock note's file list was added | Pass | 2.4 |
| 5 | The main checkout's branch is untouched | Pass | 2.5 |
| – | Independent run of the lock on the commit | Pass, 19 of 19 | 2.6 |
| – | Tests cover the spec; House standards | Pass, one polish item | 2.7, F-0266 |

### 2.1 Lock against 7.3 and 7.4

Tolerances in `TOLERANCES`, `SOLVE_CORE_TOLERANCES` and `PROBLEM_TOLERANCES`, against 7.4:

| Output | 7.4 | Lock | Same |
|---|---|---|---|
| `keff`, `keff_rod`, `k_stuck`, `R`, `sdm` | 1e-7 | 1e-7 | yes |
| `rpf_boc`, `rpf_states`, `p_haling`, `pbpr`, `rpf_max` | 1e-6 | 1e-6 | yes |
| `rod_x` | 1e-5 | 1e-5 | yes |
| `E_states`, `E_target` (GWd/t) | 1e-5 | 1e-5 | yes |
| `L_efpd`, `shortfall` (EFPD) | 1e-3 | 1e-3 | yes |
| `violations`, `cv` | 1e-5 | 1e-5 | yes |
| `cost` | exact | 0 | yes |
| BWR-cost `s` | exact (same number as `cost`) | `TOLERANCES["cost"]` = 0 | yes |
| BWR-cost and BWR-margin `c` (shortfall) | 1e-3 | 1e-3 | yes |
| BWR-margin `s` (PBPR) | 1e-6 | 1e-6 | yes |
| `n_fresh`, `n_lim` | exact | 0 | yes |
| `solve_core` k; flux and power maps | 1e-9; 1e-8 | 1e-9; 1e-8 | yes |
| CLI text | same lines, numbers equal at printed precision | line-by-line text equality | yes |

Each value is the 7.4 starting value. The code comment cites CALC-003's measured spreads of 1e-12 or less, so max(start, 10 × spread) keeps every starting value. Every value is at or below the B-8.2 ceiling. I checked that every key in the B0 metadata (24 keys over 14 cases) has a tolerance, so no case raises `KeyError`.

Other 7.3 rules:
- **Baseline path:** default `<repo>/toybwr/tests/data/bwr_toy_regression_baseline_v0`. The B0 metadata records commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`. Correct.
- **Data-hash check first (B-5.6):** the lock checks `ssga/data/` and, once it exists, `toybwr/data/`. The `data_ok` fixture makes every evaluation and CLI test fail with the B-5.6 text on a mismatch. Correct.
- **Failure message (B-5.7):** names the case and core, key, loading index, largest difference and both numpy versions. Correct.
- **Cases from the metadata:** a case missing from the run fails. Correct.
- **7.6, choice of baseline by `MODEL_VERSION`:** the lock reads `_v0` only. That is right at M4.1, since there is no `MODEL_VERSION` yet and 1.0.0 uses `_v0`. The selection must be added when the first tagged baseline lands (`_2.0.0-dev.1`, M4.5). I note this for the plan; it is not a defect now.

### 2.2 Generator unchanged from M3.1

- The committed `tests/make_bwr_regression_baseline.py` is byte-identical to the workspace copy (2.3).
- The workspace copy was last committed in `6f618ac` (the D-0010 returns, which accepted M3.1), and it has no uncommitted change. So the committed generator is the M3.1 generator, with the F-0155 and F-0184 changes (I saw the F-0184 lines: `sys.dont_write_bytecode = True` and `PYTHONDONTWRITEBYTECODE=1`).
- The `--out` default was already `<repo>/toybwr/tests/data` in M3.1 (line 520, and the usage text on line 30), and `--repo` defaults to the parent of the script's folder. So no change was needed, and none was made. This matches the lock note (section 3, "No code edits are needed") and 7.3 ("default `toybwr/tests/data/`").

### 2.3 The seven hashes

I hashed each committed blob, the file in the worktree and the workspace source. All three agree for all seven files.

| # | Repository path | SHA-256 |
|---|---|---|
| 1 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` | `16462e6a3f1b18b1b5acf1cefa7f01e6d891ed7c03637eca58a419649f55b999` |
| 2 | `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` | `1526c53446ae3ff01557b9e6a380d3610e53154b4a7884b73acc771e5e115a9e` |
| 3 | `toybwr/tests/data/bwr_toy_adversarial_set.npz` | `a746c233b8d26ba7866883beadfd67e36ce30994b1533c1f00393def175bc5ff` |
| 4 | `toybwr/tests/data/bwr_toy_batch_set.json` | `c026c66f01761a182cbd44128f65f106f1582b896533e33d303778eac9289e87` |
| 5 | `tests/make_bwr_regression_baseline.py` | `dbb46c7ff3d768a4f681b14ab10a9318e3b261e021feaac3ca8ae0b41ebb668b` |
| 6 | `tests/make_bwr_adversarial_set.py` | `899bd686d55e88ebac86a86c946faa2ba444be3413cea43523826f7210a9a86e` |
| 7 | `tests/test_bwr_toy_regression.py` | `87237e342770a77ac3e207dffdba3b7150de24f8887330f2d358b98c7cec8635` |

These equal the hashes in TEST-RES-M4.1-WT-a section 2.

### 2.4 Nothing else added

- `git show --stat` of the commit lists exactly the seven files: 2,131 lines added, none removed.
- `git log 2de313f9..toybwr-hardening` shows only this commit.
- Under `toybwr/` the tree holds only `toybwr/tests/data/` with the four data files. There is no `__init__.py` and no product code (7.3).
- The files the lock note says not to copy (`run_lock_sensitivity.py`, `test_make_bwr_regression_baseline.py`, the `.md` records, `__pycache__/`) are not in the commit.
- `git status --short` in the worktree is empty. `git status --ignored` shows only `__pycache__/` folders under `benchmarks/`, `ssga/` and `tests/`. These come from test runs, are ignored by the repository's `.gitignore` and are not committed.

### 2.5 Main checkout

- `/home/user/ga` is still on `claude/project-thread-grcbyg` at `82a25691bdc90711705b190cfb675e4ee85315be`, as REL-BRANCH-001 recorded.
- That branch's reflog shows no entry after the `82a2569` commit. `main` is still at `00dad94` with only its creation entry.
- The `toybwr-hardening` reflog has two entries: its creation at `2de313f9` and the T-M4.1-7 commit. Nothing was pushed (no upstream).
- All uncommitted changes in the main checkout are under `.devteam/bwr-toy-model/` (the team's workspace). There are none in product or test code.

### 2.6 Independent run

On a `git archive` export of `ed029b8` in my scratch folder, with one BLAS thread and no bytecode written:

```bash
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
python -m pytest tests/test_bwr_toy_regression.py -q -p no:cacheprovider
```

Result: **19 passed in 2.26 s**. This agrees with the Test Engineer's 19 of 19 and about 2.1 s. I did not repeat the sensitivity scenarios (data edit, tolerance change); TEST-RES-M4.1-WT-a section 4 reports them with the same counts as the M3.1 prototype.

### 2.7 Tests and House standards

- The lock tests each part of 7.3 and 7.4: inputs unchanged (exact), each case within tolerance, data hashes, CLI text. TEST-RES-M4.1-WT-a section 4 shows it fails as B-5.6 and B-5.7 require. Coverage is adequate for M4.1.
- Every function and fixture has a docstring. Comments explain why (the F-0150 exact cost, the F-0184 bytecode rule).
- Two small items are in F-0266 (polish): the module docstring and the tolerance comment cite "SPEC-TECH-001 v5" although the governing version is now v7.x, and the difference helper would count an infinite value on both sides as a failure. B0 holds no infinite value (I counted 0 in its 200 arrays), so the second item cannot trigger on B0. Neither is a reason to break byte-identity with the M3.1 record now.

## 3. Findings

| ID | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0266 | defect | polish | engineer | Lock cites SPEC-TECH-001 v5; `largest_difference` treats inf on both sides as an infinite difference. Fix with the next planned lock change. |

## 4. Proposed glossary entries
- **Blob hash:** the SHA-256 of a file exactly as a commit stores it.
- **Lock tolerance:** the largest absolute difference the regression lock accepts for one output.
