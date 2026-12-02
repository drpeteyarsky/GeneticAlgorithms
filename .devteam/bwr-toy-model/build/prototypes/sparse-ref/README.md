---
id: PROTO-M4.2-SPARSE-REF
type: prototype
author_role: test-engineer
milestone: M4.2
version: 1
status: in-review
owner: team
inputs: [D-0019 (T-M4.2-3), "SPEC-COMP-M4.2-VERIF (v1: 1, 3, 4)", "SPEC-TECH-001 (v7.4: 6.2, 6.3, 6.4, 8.2)", "CALC-001 (v3)", "toybwr-hardening at aa27be7"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, researcher]
---

# Sparse reference solver: prototype result (T-M4.2-3)

## 1. Result

- **Agreement at m = 4: passes.** The independent sparse solver agrees with the model's dense `solve_core` within **1.1e-11 in k** on all six cases. The limit is 1e-9. Flux agrees within 2.5e-9.
- **Dense solve at m = 8:**
  - N = 8 square, 4,096 nodes: **4.95 s**, peak **512 MiB** of numpy arrays, process peak 585 MiB.
  - 240 core, 3,840 nodes: **3.58 s**, peak **450 MiB**, process peak 521 MiB.
- **Sparse at the slow-set sizes:** m = 16 on the N = 8 square (16,384 nodes) takes 0.20 s. m = 8 on the 764 core (12,224 nodes) takes 0.12 s.

So CALC-006 can use this solver as its "sparse reference" (SPEC-COMP-M4.2-VERIF 1 and 3) for the meshes beyond the dense limit of 4,096 nodes.

## 2. What I built

`sparse_ref.py`, in this folder. I wrote it from SPEC-TECH-001 8.2 and 6.3. I did not read the model's code.

- **Operator:** the one-group, mesh-centred finite-difference loss matrix of 8.2, assembled with `scipy.sparse`. Each node balance is divided by Σa·h².
  - Diagonal: 1 + c per fuel neighbour + β_out per outer face, with c = D/(Σa h²).
  - Off-diagonal: −c per fuel neighbour.
  - β_out = dγ/(d+γ)/(Σa h), with d = 2D/h and γ = (1−α)/(2(1+α)).
  - Quarter symmetry puts mirror planes on the low-index faces of row 0 and column 0.
- **Refinement:** `np.kron` of the k-inf map, with h/m (6.3).
- **Eigen-solve, path 1:** shift-invert Lanczos (`scipy.sparse.linalg.eigsh`, σ = 0, tol = 0) on the symmetric form K^−½ A K^−½. Then k = 1/μ_min and φ = K^−½ y, normalised to mean 1.
- **Eigen-solve, path 2 (self-check):** inverse power iteration φ ← A⁻¹Kφ with a sparse LU, stopped at 1e-14 in k. The two paths agree within 3.1e-15 in k on every case.
- **Model side:** `toybwr.solve_core` on the same refined map, with h/m and symmetry "quarter".
- **Timing:** each m = 8 dense solve runs in its own fresh process.
  - Wall time comes from `time.perf_counter` around `solve_core`.
  - "Peak" is `tracemalloc`'s peak during the solve (numpy reports its arrays to it).
  - "Process peak" is `ru_maxrss` of the process. It includes the Python and numpy start-up (about 70 MiB).

## 3. Numbers (`run.log`, `results.json`)

### 3.1 m = 4: code against sparse reference

| Case | Nodes | k, code (`solve_core`) | k, sparse | Δk (code − sparse) | max \|Δφ\| |
|---|---|---|---|---|---|
| BM-02, N = 8 uniform, hot | 1,024 | 1.077263760034 | 1.077263760044 | −1.04e-11 | 1.1e-9 |
| BM-03, N = 8 uniform, cold | 1,024 | 1.082879640813 | 1.082879640824 | −1.09e-11 | 1.5e-9 |
| Two-zone N = 8, hot (k-inf 1.25 \| 1.05, made up) | 1,024 | 1.197804664350 | 1.197804664357 | −7.16e-12 | 1.0e-9 |
| 240 core, reference loading, BOC hot | 960 | 1.061380774486 | 1.061380774493 | −7.66e-12 | 1.1e-9 |
| 560 core, reference loading, BOC hot | 2,240 | 1.074890355263 | 1.074890355270 | −7.60e-12 | 2.4e-9 |
| 764 core, reference loading, BOC hot | 3,056 | 1.078359176746 | 1.078359176755 | −9.47e-12 | 2.5e-9 |

- The code's k on BM-02 at m = 4 (1.07726376003) matches CALC-001's FD value at m = 4 (1.07726376) to the eight places CALC-001 gives.
- The code's k is lower than the sparse k by about 1e-11 in every case. I attribute this to its stopping test (plain iteration with tol 1e-10 on the flux change), not to the operator: the two sparse paths agree to 3e-15, and a difference of this size is what a stopped iteration leaves. I did not test that cause further.
- The two-zone case is my own test map. It is not CALC-001's BM-07, whose k-inf values I did not use here. It is a second heterogeneous check next to the real cores.

### 3.2 m = 8: the dense solve

| Case | Nodes | Wall time | Peak (`tracemalloc`) | Process peak (`ru_maxrss`) | Δk against sparse |
|---|---|---|---|---|---|
| BM-02, N = 8 uniform, hot | 4,096 | 4.95 s | 512 MiB | 585 MiB | −1.0e-11 |
| 240 core, reference loading, BOC hot | 3,840 | 3.58 s | 450 MiB | 521 MiB | −7.5e-12 |

- These times agree with CALC-006 v2's 4.6 s for a 4,096-node solve (SPEC-COMP-M4.2-VERIF 3).
- The memory is about four dense n × n float64 arrays: one is 128 MiB at n = 4,096.
- So m = 8 is practical in CALC-006 code runs. m = 16 on N = 8 (16,384 nodes) is not practical dense: it would need about 8 GiB and 64 times the time.

### 3.3 Sparse only (beyond the dense limit)

| Case | Nodes | k | Time |
|---|---|---|---|
| BM-02, N = 8, m = 16 | 16,384 | 1.077260072367 | 0.20 s |
| 764 core, reference loading, m = 8 | 12,224 | 1.078327100506 | 0.12 s |

The BM-02 value at m = 16 is for CALC-006's V-04 slow set. I quote it here without judging it against the 1.077260 of 6.4: that comparison is CALC-006's.

## 4. Conditions

- Branch `toybwr-hardening` at `aa27be7`, worktree `/home/user/ga-team`. Every case uses the model's own data and code there.
- One BLAS thread (`OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` = 1).
- Python 3.13.18, numpy 2.5.3, scipy 1.18.1.
- Linux, Intel Xeon at 2.10 GHz, 4 logical processors, shared machine.
- I ran the prototype outside the Engineer's timing windows: `_runs/WINDOW-OPEN` was absent before each run. Times on a shared machine are indicative.

## 5. How to repeat

```
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 \
python build/prototypes/sparse-ref/sparse_ref.py --repo /home/user/ga-team --out <folder>
```

Run it from the workspace root, or give the absolute path to the script. It writes `results.json` to `<folder>` and prints the lines of `run.log`. It takes about 15 s.

## 6. Limits

- The agreement is shown for symmetry "quarter" only, which is what CALC-006's refinement checks use. The full-core form ("none") is V-07's, at m = 1, and the fast set covers it.
- The model side is `solve_core` (plain iteration, tol 1e-10). It is not the GA path, which uses Chebyshev with tol 1e-6. V-13 judges the GA path.
- I took the time and memory from one run of each case, not a median. CALC-006 or CALC-004 should apply the timing rules of 11.1 if a number is to be quoted as a budget.
