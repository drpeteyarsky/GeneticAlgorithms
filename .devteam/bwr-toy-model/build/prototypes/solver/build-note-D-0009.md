---
id: BN-D-0009-engCand
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 v5 (2.3, 2.4, 2.5, 6.6, 7.5, 8.8, 8.9, 11.4, 11.7), PLAN-TASKS-001 v4 (T-M3.3-3 to T-M3.3-7, T-M3.6-2), CALC-002 v2, F-0142, build/prototypes/solver/ (cheb-v0, seam.patch, timing_worker.py), build/prototypes/v0/, build/prototypes/adversarial/, D-0009]
visible_to: [team-lead, engineer, test-engineer, architect, qa-reviewer, planner]
---

# Build note D-0009: M3.3 candidates and M3.6 PL variants (T-M3.3-3 to T-M3.3-7, T-M3.6-2)

Every export here was built, tested and checked for determinism. Nothing was timed for judgement. The only timed tool I ran was the timing worker's `profile` command, once per version, to get the exact call and iteration counts. Its times came from a shared machine, and I do not report them.

**Plan version.** The assignment names PLAN-TASKS-001 v3. The `tasks.md` I was given is v4, so I built to v4. Its deliverables for these tasks are the ones the assignment lists (F-0166).

## Outputs

| Path | Method name (`_SOLVER`) | Task | What it is |
|---|---|---|---|
| `build/prototypes/solver/c1/` | `c1` | T-M3.3-3 | C1: v0's Chebyshev arithmetic, with warm starts at the 11.4 sites |
| `build/prototypes/solver/c1a/` | `c1a` | T-M3.3-4 | C1a: a per-loading adaptive bound, capped at β with β as the fallback, plus the C1 warm starts |
| `build/prototypes/solver/c1b/` | `c1b` | T-M3.3-5 | C1b: float32 iteration, then float64 steps until the float64 test holds, plus the C1 warm starts |
| `build/prototypes/solver/c4/` | `c4` | T-M3.3-6 | C4: batched Lanczos on S_p = K^½ A⁻¹ K^½, plus the C1 warm starts. It stops per row, so it is its own PL variant |
| `build/prototypes/solver/c1a+c1b/` | `c1a+c1b` | T-M3.3-7 | C1a and C1b together |
| `build/prototypes/solver/pl-cheb-v0/` | `cheb-v0-rowstop` | T-M3.6-2 | PL on v0's method, with v0's flat starts (the judged series of 11.7 item 1) |
| `build/prototypes/solver/pl-c1/` | `c1-rowstop` | T-M3.6-2 | PL on C1 |
| `build/prototypes/solver/pl-c1a/` | `c1a-rowstop` | T-M3.6-2 | PL on C1a |
| `build/prototypes/solver/pl-c1b/` | `c1b-rowstop` | T-M3.6-2 | PL on C1b |
| `build/prototypes/solver/pl-c1a+c1b/` | `c1a+c1b-rowstop` | T-M3.6-2 | PL on C1a+C1b |
| `build/prototypes/solver/candidates-D-0009.patch` | — | all | the change from `cheb-v0` to `c1`, in both files. Apply it with `patch -p1` in a copy of `cheb-v0/`, then set `_SOLVER` |
| `build/prototypes/solver/smoke/d0009_checks.py` | — | all | the determinism and method checks of this note (no timing) |
| `build/prototypes/solver/smoke/d0009-results.jsonl`, `d0009-session.txt` | — | all | the raw check output, with the load averages before and after the run |
| `findings/F-0165.md`, `findings/F-0166.md` | — | — | the two findings this build raised |

**C4 and PL.** C4 has no separate `pl-c4/` export. Its own test already stops each row on that row's residual and drops the row from the active set. So C4 is its own PL variant (T-M3.6-2), and the series "C4 with PL against C4 without PL" does not exist.

**No other combinations.** The smoke runs did not suggest any. On the 764 core, C1a raised the largest iteration count of any one solve from 981 to 2963 (see "Smoke facts"), so I did not stack anything more on it. A float32 Lanczos (C4+C1b) would have to re-orthogonalise in float32, and no input evidence covers that.

### How the exports were made

Each export is a copy of `cheb-v0/` (the B0 commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` with `seam.patch`) with `candidates-D-0009.patch` applied. That patch changes `ssga/bwr_toy.py` and adds `ssga/_solvers.py`. Each export then gets its own `_SOLVER` line, and I rewrote `COMMIT.txt`. All exports share one `ssga/_solvers.py` and differ only in that line. Every method name works in every export, so the timing worker can pick one with `NAME:SOLVER`. `cheb-v0/`, `v0/`, `seam.patch` and `timing_worker.py` are unchanged.

| File | SHA-256 |
|---|---|
| `ssga/_solvers.py` (identical in all ten exports) | `2333835420fcdfc4ade60983515ef78abda64419744f2451dd37532d4ae64b43` |
| `c1/ssga/bwr_toy.py` | `03d9303553073fc3f521c9ce2b2100318c6c7965f1f435e400dcf36e4621cfab` |
| `c1a/ssga/bwr_toy.py` | `dca05b03f37586be18d56e057b158e0082836088480cb3c3297969b22c6ef262` |
| `c1b/ssga/bwr_toy.py` | `cd962172f5b58c187e8dbfd74a27d1da9f2b5d8f724c3dfd0536e66e2fbf34e6` |
| `c4/ssga/bwr_toy.py` | `eef5c632d78df1dc1f3f7adf7bbf4db4038a6f066321fe9d515425600c2d3d54` |
| `c1a+c1b/ssga/bwr_toy.py` | `99cf208cd8911b12d3300c5aba5bc4f7f083254e644ead4dcf8c382158debf24` |
| `pl-cheb-v0/ssga/bwr_toy.py` | `7239ab5fe6ea6edfc96a3ec02d5825a33225230ca8cdb4ae06fcf53117afd0b3` |
| `pl-c1/ssga/bwr_toy.py` | `596efa72072e0456c5cbb8f6731f030f6bd6c598339c58db9eafdf9b05e75000` |
| `pl-c1a/ssga/bwr_toy.py` | `fe4d8ea62da10dba424822cc0057f0da2157e2f20062355a212b73eeb300ad20` |
| `pl-c1b/ssga/bwr_toy.py` | `36649df3e360172762d3041f19ef3645ac4dc4d0f4fb76fc41bc9f95f0bb3549` |
| `pl-c1a+c1b/ssga/bwr_toy.py` | `77d1dc8012f45a6eee76d579fa5b1a8a9640398fe5866df9a15edd5e0914e00e` |
| `candidates-D-0009.patch` | `039165cadab804b51b4ba48e15a1310cbbba5f7f0e8907cc95b6670c52f59e68` |
| `cheb-v0/ssga/bwr_toy.py` (unchanged) | `a50307c082135c5bab844a5bc38986a2c322c26cfe73f3633b36dc81a2e5fe4a` |

## What changed behind the seam

### In `ssga/bwr_toy.py` (all exports)

- **`_SOLVER_SPEC`** maps each method name to five settings: kind, C1 warm starts, per-row stopping, adaptive bound, and float32. `_SOLVERS` is its keys. `_SOLVER` names the export's own method.
- **`ToyBWR.__init__`** adds three private attributes after the importance solve, which itself is unchanged:
  - `_phi_cold_uniform`: the importance solve's flux;
  - `_Ainv32`: float32 copies of `Ainv_hot` and `Ainv_cold`, made once at build;
  - `_solve_log`: `None` by default.

  `Ainv_hot`, `Ainv_cold`, `beta_hot` and `beta_cold` are unchanged.
- **`ToyBWR._solve`** works as follows:
  - `"cheb-v0"` still calls `power_iteration` exactly as before.
  - The other names call `_solvers.chebyshev` or `_solvers.lanczos`.
  - Every method except `"cheb-v0"` sets `self._last_solve_info`. This holds per-row `iterations` and `capped` (the per-row cap flag of F-0023 B), and the timing worker reads it. For an adaptive bound it also holds `beta_row`, `dr_est` and `settled`.
  - When `_solve_log` is a list, the same dict is appended to it with `which` and `method`. This is the per-row bound log the assignment asked for.
  - For C4, a row with any k-inf ≤ 0 would be solved alone by v0's Chebyshev arithmetic with per-row stopping. This never happens on the shipped data.
- **`ToyBWR._warm_everywhere()`** is true for the methods that take the C1 warm starts: every candidate and its PL variant. It is false for `cheb-v0` and `cheb-v0-rowstop`.
- **Warm-start sites (C1, 11.4).** They apply only when `_warm_everywhere()` is true, and each comes only from the same loading or from a model constant:
  - State-0 all-rods-out solve: starts from the loading's last Haling flux. `haling_shape` stores that flux on `self._haling_phi`, and `evaluate_loading` clears it before the call and takes it right after. `haling_shape` keeps its signature and return value, and its solves keep the call-site name the timing worker uses.
  - First cold stuck-rod solve: starts from `_phi_cold_uniform`.
  - Second cold stuck-rod solve: starts from the first one's flux.
  - The first Haling solve stays flat, because there is no earlier solve of the same loading.
- **Unchanged:** public `power_iteration`, `solve_core`, `build_operator`, `dominance_estimate`, the importance-solve line, every public signature and every result key. `smoke/d0009_checks.py selfcheck` compares their source text with `cheb-v0` and found them identical in all ten exports.

### In `ssga/_solvers.py`

- **`chebyshev(...)`** runs the 8.8 recurrence with per-row state. It covers C1, C1a, C1b, C1a+C1b and every Chebyshev PL variant.
  - **Bit-identity.** With a scalar bound, float64, no estimation phase and batch-wide stopping, it equals `power_iteration(..., beta=β)` bit for bit, from both flat and warm starts. I checked this on hot and cold operators of all three cores (selfcheck (a), all true).
  - **Batch-wide test (C1, C1a, C1b, C1a+C1b).** These keep v0's test: the batch stops when every row passes, as 2.3 and 11.7 item 2 require for M3.3.
  - **Per-row test (`rowstop`, the PL variants).** Each row is tested after every block of 4 steps, as in 2.5 rule 1. A row that passes keeps its final iterate and leaves the active arrays, so products use only the active rows (rule 2). Each row has its own cap and cap flag (rule 3). The cap acts as in v0: at the first test at or after 5000 applications.
  - **C1a (`adaptive`).** Each solve starts with 10 plain power steps. These use the plain test of 8.8 at every step and count as iterations. From the ratio of successive flux-change norms each row gets an estimate `dr_est`. If the last three ratios lie within 0.01 of each other, the estimate is settled, and the row's bound is β_p = min(β, `dr_est` + 0.03). Otherwise β_p = β. Chebyshev then runs with the row's own g, ρ and w. The parameters are `EST_STEPS = 10`, `EST_SETTLE = 0.01` and `EST_MARGIN = 0.03`, untuned first choices. The 0.03 margin is the one the model itself adds to the uniform-core ratio (8.8).
  - **C1b (`Ainv32`).** The recurrence runs in float32 with the float32 copy of A⁻¹. A row leaves float32 when its test value is below max(tol, `TOL32_SWITCH` = 2e-5), or when it stalls (3 tests in a row with no 2% improvement on its best). It then continues the same recurrence in float64, with the same bound, weight and step count, until the float64 test of 8.8 holds. That is at least one block of 4 float64 products. The final k-eff estimate of 8.8 (y = (x∘k)·A⁻¹, k = Σy/Σx, φ = n·x) is always float64.
    - **Why the switch rule exists.** Float32 cannot reach the 1e-6 test reliably. In a scratch measurement on 20 random loadings per core, the float32 test value stalled at about 1e-6 to 7e-5. Without the switch, every float32 row hit the 5000 cap. That measurement was a build check, not a notebook result. The class check judges whether the result holds class N or S.
- **`lanczos(...)`** is C4. Each row builds its own Krylov basis with the product S q = ((q∘√k)·A⁻¹)∘√k, which uses the shared A⁻¹.
  - **Re-orthogonalisation.** Full, in two passes of classical Gram-Schmidt.
  - **Start vector.** K^½·φ0 (warm) or K^½·1, which is deterministic.
  - **Ritz pair.** Each step diagonalises the row's own tridiagonal matrix with `numpy.linalg.eigh` and takes the largest Ritz pair.
  - **Stopping test.** A row stops when β_j·|s_j| / (√min k · |mean(K^−½ y)| · θ) < tol. This is the Ritz residual bounded on the mean-1 flux scale of `tol`.
  - **Restart.** After 40 basis vectors the row restarts explicitly from its current Ritz vector.
  - **Output.** k-eff is θ, and φ = K^−½ y scaled to mean 1.

**Lines behind the seam** (code lines, without docstrings, comments or blanks), for selection rule 3 of 11.5:

| Method | Code lines |
|---|---|
| `chebyshev`, with its nested helpers (shared by C1, C1a, C1b, C1a+C1b and the PL variants) | 128 |
| `_Group`, `_set_bound`, `_estimate_bounds` | 36 |
| `lanczos` (C4) | 86 |

## Code review: no row reads another row (T-M3.3-4, T-M3.6-2; for the CALC-007 method and M3.6 sections, F-0166)

I reviewed `ssga/_solvers.py` line by line for anything one row could read from another.

1. **Every per-row quantity is indexed by row.** The bound `b`, g, ρ, the weight w, the step counter `s`, the iteration count `it`, the estimation norms, `dr_est`, `settled`, the stall tracker and the cap flag are all (rows,) or (rows, 1) arrays. Each is updated only from the same row's values.
2. **`_estimate_bounds` uses only that row's norms.** The cap β and the fallback β are model constants.
3. **The per-row test reads only that row.** The test in `rowstop` mode is `np.abs(x − xold).max(axis=1) * n < tol`, a reduction over one row's nodes.
4. **The products are the only operations that span rows.** They are `(x * k) @ A` and the Lanczos `((q * d) @ Ainv) * d`, and each output row depends only on its input row and the shared matrix. Lanczos re-orthogonalisation and `eigh` act on (rows, j, n) and (rows, j, j) stacks, one row's matrix at a time.
5. **Batch-wide stopping is v0's rule, not a new dependence.** In the non-PL candidates the only cross-row coupling is v0's own stopping rule (`passed.all()`), kept on purpose. In batch mode every row takes the same step at the same time, so a row's bound and weights still come from its own values.

**Run-time check (selfcheck (b)).** I solved each of 15 adversarial loadings per core alone and in its batch: hot and cold, flat and warm, on all three cores, 180 row-solves per method.

| Method | Same iteration count alone and in batch | Largest \|Δk\| | Largest \|Δφ\| | Cap hits |
|---|---|---|---|---|
| `cheb-v0-rowstop` | 180 / 180 | 4.4e-16 | 1.3e-13 | 0 |
| `c1a-rowstop` | 180 / 180 | 4.4e-16 | 1.3e-13 | 0 |
| `c4` | 180 / 180 | 2.7e-15 | 2.2e-13 | 0 |
| `c1b-rowstop` | 68 / 180 | 1.5e-8 | 9.5e-6 | 0 |
| `c1a+c1b-rowstop` | 76 / 180 | 2.2e-8 | 9.3e-6 | 0 |

**Float32 PL variants depend on batch size through BLAS round-off.** The code of the two float32 PL variants reads no other row. But the float32 matrix product rounds a row differently at different numbers of rows, and the float32 switch and stall decisions sit on that round-off. So a row's step count can change with batch size. This is the round-off that SPEC-TECH-001 2.4 and 2.5 rule 7 allow, and that CALC-012 measures. It is much larger than in float64: k differs by up to 2.2e-8 and φ by up to 9.5e-6. T-M3.3-20 and T-M3.6-4 (CALC-012 reruns) are where it is judged.

## Existing tests

For each export I ran `python3 -m pytest -q -p no:cacheprovider tests`, with one BLAS thread and `PYTHONDONTWRITEBYTECODE=1` so nothing was written into the exports. The test files are the B0 ones, unchanged.

| Export | Result |
|---|---|
| c1, c1a, c1b, c4, c1a+c1b | 57 passed each |
| pl-cheb-v0, pl-c1, pl-c1a, pl-c1b, pl-c1a+c1b | 57 passed each |

For reference, `cheb-v0` gives 57 passed. No export contains a `__pycache__` or `.pytest_cache` folder.

## Two-run determinism check

`smoke/d0009_checks.py determinism --export <dir>` runs the same work twice, each time in a fresh process with one BLAS thread. It then compares every saved array bit for bit. The work is:
- `evaluate_patterns` on each core, on the reference loading plus every 10th loading of the adversarial set (38 loadings per core, all result keys);
- `reference_ga.evaluate_population` on the headline population (240 core, P = 75, one cycle, seed 2026).

| Export | Arrays | Bit-identical | Digest (first 16 hex digits) | Cap hits (240/560/764) | Largest iterations in one solve (240/560/764) |
|---|---|---|---|---|---|
| c1 | 2085 | yes | 4fc31eb645a00046 | 0/0/0 | 137/253/981 |
| c1a | 2088 | yes | ebbf00a8c7b5354e | 0/0/0 | 279/755/2963 |
| c1b | 2085 | yes | 268f0104c685e0e3 | 0/0/0 | 137/269/973 |
| c4 | 2085 | yes | 35d01145839e9903 | 0/0/0 | 22/33/39 |
| c1a+c1b | 2088 | yes | 2af734a8981a5161 | 0/0/0 | 279/759/2959 |
| pl-cheb-v0 | 2085 | yes | eba6e26678434332 | 0/0/0 | 125/253/981 |
| pl-c1 | 2085 | yes | ec58c0b89ee27720 | 0/0/0 | 137/253/981 |
| pl-c1a | 2088 | yes | c7fbacc64aa262f6 | 0/0/0 | 279/755/2963 |
| pl-c1b | 2085 | yes | 612ff71f04157739 | 0/0/0 | 137/257/981 |
| pl-c1a+c1b | 2088 | yes | b15179b62655cd6b | 0/0/0 | 279/755/2963 |

The full digests and the C1a bound summaries are in `smoke/d0009-results.jsonl`.

## Smoke facts (not judged)

- **Call counts are unchanged.** On the headline configuration (240, P = 75, one cycle), `timing_worker.py profile --grid headline --threads 1` gives the same seam calls for `cheb-v0`, `c1`, `c1a`, `c1b`, `c4`, `c1a+c1b` and `cheb-v0-rowstop`: Haling 60, state 8+7, rod search 34+27, SDM 2, 138 in all. This is CALC-002's cross-check that a solve method leaves the evaluation's algorithm alone.
- **Summed iterations over all seam calls on that configuration** (exact): `cheb-v0` 3738, `cheb-v0-rowstop` 3738, `c1` 3742, `c1a` 5082, `c1b` 4018 (float32 plus float64), `c1a+c1b` 5128, `c4` 1922 (Lanczos products). For the batch-wide methods, a call's count is that of its slowest row.
- **C1's warm starts are in place.** On 5 random loadings per core, the state-0 all-rods-out solve went from 37 to 33 iterations (240) and from 105 to 101 (764). The cold stuck-rod solves started from the uniform cold flux took the same or one block more: 49 against 49 (240), and 121 and 117 against 117 and 113 (764).
- **C1a's per-row bound log.** Logged rows have a settled estimate as follows:
  - 240 core: 1708 of 4134 hot rows and 50 of 76 cold rows;
  - 560 core: 2180 of 4535 hot rows and 29 of 76 cold rows;
  - 764 core: 2434 of 4748 hot rows and 25 of 76 cold rows.

  The smallest bound used was 0.80 (240 hot). The largest iteration count of any one solve rose against C1 (764: 2963 against 981), with no cap hit. Fourteen hot rows on the 240 core had an uncapped estimate above β_hot, and the cap held them at β_hot (F-0165). Whether a settled estimate falls below a row's true DR (C1a's riskiest assumption, 11.4) is for CALC-007 and the adversarial set. The log's `dr_est` and `beta_row` arrays give what is needed to compare.

## Done-when status

| Task | Condition | Status |
|---|---|---|
| T-M3.3-3 | warm starts only at the 11.4 sites, only from the same loading; two runs bit-identical; existing tests pass | met |
| T-M3.3-4 | own β_p per row, capped at β, β as fallback; deterministic; tests pass | met |
| T-M3.3-4 | no row reads another; code review in the CALC-007 method section | review written here; CALC-007 not among my outputs (F-0166) |
| T-M3.3-5 | float32 copy of A⁻¹ built once at model build; float64 steps until the float64 test holds; deterministic; tests pass | met (the float32-to-float64 switch rule is described above) |
| T-M3.3-6 | symmetrised operator, full re-orthogonalisation, deterministic start, per-row stopping, flux mean 1; tests pass | met |
| T-M3.3-7 | at least C1a+C1b, with the determinism, per-row and test conditions of its parts | met |
| T-M3.6-2 | each variant stops each row on its own test and compacts the active rows; per-row cap flag | met (C4 recorded as its own PL variant) |
| T-M3.6-2 | public `power_iteration`, `solve_core` and the importance solve untouched | met (selfcheck (c)) |
| T-M3.6-2 | deterministic; existing tests pass in each export | met |
| T-M3.6-2 | code-review note in the CALC-007 M3.6 section | review written here (F-0166) |
| D-0009 | the repository is unchanged | met: `git status` shows no change outside `.devteam/`, and I ran no git command that writes |

## How to reproduce

From `build/prototypes/solver/smoke/`, with Python 3.13.18 and numpy 2.5.3 as on the measuring machine:

```
python3 -B d0009_checks.py determinism --export ../<export>
python3 -B d0009_checks.py selfcheck  --export /abs/path/to/build/prototypes/solver/<export>
cd ../<export> && OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider tests
cd .. && PYTHONDONTWRITEBYTECODE=1 python3 -B timing_worker.py profile --grid headline --threads 1 --version <export>
```

Run `selfcheck` from a folder outside the export (I used `/tmp`). That way the export's `ssga` is the only one on the path.

## Findings raised

- **F-0165** (spec-gap-technical, team, minor, to the Architect): C1a's bound is capped at β, so C1a cannot remove the DR-above-β problem of F-0142. This bears on Decision 1.
- **F-0166** (spec-gap-technical, team, minor, to the Team Lead): T-M3.3-4 and T-M3.6-2 need code-review notes in CALC-007, which D-0009 does not name as an output. Also, the plan given was v4, not v3.

## Not available to me

The literature review and `research/benchmarks.md` were not among my inputs. I cite no reference number beyond those SPEC-TECH-001 v5 gives, and I checked no benchmark. The C1a, C1b and C4 parameters above are first choices for the prototype. No literature value supports them.

## Proposed glossary entries

- **Per-row bound (β_p):** the Chebyshev bound one loading uses in C1a, from its own estimate, never above the model's β.
- **Float32 switch:** the point where a C1b row leaves float32 iteration and continues in float64.
- **Ritz value, Ritz vector:** the eigenvalue and eigenvector estimates that the Lanczos method (C4) takes from its small tridiagonal matrix.
