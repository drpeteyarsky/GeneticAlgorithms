---
id: BN-D-0012-engLean
type: build-note
author_role: engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [F-0225 (Team Lead ruling, D-0012), build/prototypes/solver/investigate-F-0225/, BN-D-0009-engCand, BN-D-0011-engW, build/prototypes/solver/ (D-0009 exports, v0, cheb-v0, timing_worker.py, slot-a/, slot-b/), SPEC-TECH-001 v6.1 (2.4, 2.5, 11.1, 11.4), D-0012]
visible_to: [team-lead, engineer, test-engineer, architect, qa-reviewer, planner]
---

# Build note D-0012-lean: lean solve engine exports (F-0225 option 1)

None of this is a judged timing. The only times here are the micro-step table and one C4 option table. Both come from single processes on a machine where my own job was the only load (1-minute load average 0.4 to 1.0).

## Outputs

| Path | What it is |
|---|---|
| `build/prototypes/solver/L1/` | Lean C1 (method `c1`); from D-0009 `c1/` |
| `build/prototypes/solver/Lb/` | Lean C1b (method `c1b`); from D-0009 `c1b/` |
| `build/prototypes/solver/L4/` | Lean C4 (method `c4`); from D-0009 `c4/` |
| `build/prototypes/solver/Lv/` | Lean PL on v0's method (method `cheb-v0-rowstop`); from D-0009 `pl-cheb-v0/` |
| `build/prototypes/solver/Lp/` | Lean PL on C1 (method `c1-rowstop`); from D-0009 `pl-c1/` |
| `build/prototypes/solver/lean-D-0012.patch` | The change from the D-0009 `_solvers.py` to the lean one (SHA-256 `64f9f7b8…b419`) |
| `build/prototypes/solver/slot-a/{L1,Lb,L4,Lv,Lp}/`, `slot-b/…` | Two slot copies of each lean export |
| `build/prototypes/solver/slot-hashes-D-0012.tsv` | Their hash list: 3,380 file lines, all "ok" (SHA-256 `aff30740cb753d643937e67c62d0b20ed164d60a1c460d1fb0178560e4e0d128`) |
| `build/prototypes/solver/lean-D-0012/` | The check tools and every raw result named below |
| `findings/F-0225.md` | Resolution written, status `fixed-pending-confirmation` |
| `findings/F-0226.md` | New: the C4 test-schedule question |

### Names (SPEC-TECH-001 v6.1, 11.1 rule 2c)

v0 is timed in both windows from its folder `v0`, and that name has 2 characters. So every new folder name also has 2 characters:

| Name | Version | WT-2 comparison | WT-P comparison |
|---|---|---|---|
| `L1` | C1 | v0 / L1 | L1 / Lp (R) |
| `Lb` | C1b | v0 / Lb | — |
| `L4` | C4 | v0 / L4 | — |
| `Lv` | PL on v0's method | — | v0 / Lv |
| `Lp` | PL on C1 | — | L1 / Lp (C) |

In each window every version folder (`v0`, `L1`, `Lb`, `L4`, `Lv`, `Lp`) now has a name of the same length. The D-0009 names (`c1`, `c1b`, `c4`, `pl-cheb-v0`, `pl-c1`) do not meet that rule, so the windows should use the new names.

### How the exports were made

Each lean export is a byte copy (`cp -a`) of its D-0009 export. Then `ssga/_solvers.py` was replaced by the lean module and `COMMIT.txt` rewritten. `lean-D-0012.patch`, applied with `patch -p1` in a copy of any D-0009 export, reproduces the lean `_solvers.py` (checked on a copy of `c4/`).
- `ssga/bwr_toy.py` is byte-identical to the D-0009 export's, so each keeps its D-0009 hash and `_SOLVER`.
- All five share one `ssga/_solvers.py`, SHA-256 `7f7fd1fa6407ed2a73011a6aebaf84d8e49161aefd5e5628d883655283197c2f`. The D-0009 one is `2333835420fc…4b43`.

| Export | Tree SHA-256 (source = slot a = slot b) | Files |
|---|---|---|
| L1 | `dbbad8f405e5c1e50371aac75839e26fbf628c2fccd1274b6f65c6a30876f43b` | 676 |
| Lb | `4820aa419fb249cc700f6ee5c041b6394ad4a8d935fabf264b2999a0b2717ad3` | 676 |
| L4 | `873ff4ac55fdf2c0172f7ec8d54f06fac233a3d06098e4ee2b9a36c78038a643` | 676 |
| Lv | `7b977b739d4dad472f37a624bd0f0de81424793d64a9dee4e9719cbfcca97177` | 676 |
| Lp | `b11efff24142204c73e62fab9d8ce5b4759bb2472ee52e3a04652c516fbd56ad` | 676 |

## What changed in `ssga/_solvers.py`

- **`chebyshev` is now a dispatcher.** The D-0009 function is kept unchanged under the name `_chebyshev_general`. A case with one scalar bound and no estimation phase goes to a lean loop:
  - **`_cheb_batch64`** (C1, batch-wide, float64). This is v0's `power_iteration` loop with Python-float g, ρ and w: a first step, then blocks of 4 steps, with the test after each block. The test is v0's `max |Δx| · n < tol` over the whole batch. Because rounding is monotone, this holds exactly when every row's own test holds, which is the D-0009 batch-wide test. The cap is checked at the tests, as in D-0009.
  - **`_cheb_rowstop64`** (PL on v0's method, PL on C1). All rows start together with one bound, so the active rows share s, w, g and ρ, and these stay scalars. Masks and compaction run only on test steps (s = 5, 9, 13 and so on). Finished rows leave the active arrays in their original order, as `_Group.take` does, so the products see the same row sets and sizes as in D-0009.
  - **`_cheb_batch32`** (C1b, batch-wide). The same lean loop runs in float32, with g and w rounded to `numpy.float32` scalars, as D-0009 rounds its (m, 1) arrays with `astype`. The weight recurrence stays float64. The stall tracker, the float32 switch rule and the batch-wide decision are D-0009's. After the switch, the float64 steps continue with the same s, w and g.
  - **Everything else** goes to `_chebyshev_general`: an adaptive bound (C1a and its variants), float32 with per-row stopping (`c1b-rowstop`, `c1a+c1b-rowstop`), a bound that is not scalar, and a batch of 0 rows.
- **numpy 2 promotion (C1b).** Under NEP 50 a float32 array combined with a float32 scalar or a Python number stays float32. `test_float32_steps_stay_float32` records the operand of every product with the float32 matrix:
  - every float32-phase product receives a float32 operand and gives a float32 result;
  - the float64 phase follows, with float64 operands only;
  - there is one switch.

  The C1b results are bit-identical to D-0009's (below), which confirms that no step was promoted.
- **`lanczos` (C4).** The largest Ritz pair of each row's tridiagonal matrix now comes from `_largest_ritz`, not from a full `numpy.linalg.eigh` of every row's matrix.
  - `_largest_ritz` calls LAPACK `dstebz` (bisection, index range il = iu = order, tolerance 0, so LAPACK's own default for that matrix) and then `dstein` (inverse iteration), one row at a time. These are the calls and arguments of `scipy.linalg.eigh_tridiagonal(d, e, select="i", select_range=(j, j))`; `test_largest_ritz_is_eigh_tridiagonal` shows they are exactly equal. scipy is imported on the first Lanczos solve only.
  - The steps, the test after every product, the restart at 40 vectors and the stopping rule are unchanged.
  - I did not batch the LAPACK calls across rows. A batched `dstebz` takes its pivot threshold from the whole matrix, and a batched `dstein` draws its start vectors from one random stream. Either would make one row's round-off depend on other rows (2.4).
- **Unchanged:** `bwr_toy.py`, every public function, `_SOLVER_SPEC`, the method parameters and the info keys of every method.

## Identity results (Team Lead's identity rule)

`lean-D-0012/identity_check.py pair` runs each export in its own fresh process with 1 BLAS thread. It runs every case of the class check's `regression` set (SPEC-TECH-001 7.1: three base cases, five control variants, the given-fresh case, three `solve_core` cases and two problem cases) and the whole adversarial set (370 loadings per core, one batch per core). It uses `class_check.py`'s own `build_cases` and `evaluate_case`, so the `evaluate_patterns` and `evaluate_loading` paths are those of the class check. It also runs the headline population (240, P = 75, 1 cycle, seed 2026). For every seam solve it saves the per-row iteration counts and cap flags, plus `it_f32` (C1b) and `restarts` (C4). It then compares every array, search trace and solve log bit for bit: same dtype, shape and bytes.

| Lean export | D-0009 export | Arrays | Solve logs (iterations, caps) | Outputs and search traces | Run digest (old = new) | Verdict |
|---|---|---|---|---|---|---|
| L1 | c1 | 2402 | identical | identical | `d8866cc6…7229` | **bit-identical**: class and CALC-012 verdicts carry over |
| Lb | c1b | 2415 | identical (incl. `it_f32`) | identical | `8beb3b84…a56b` | **bit-identical**: carry over |
| Lv | pl-cheb-v0 | 2402 | identical | identical | `c22a00b3…fa6a` | **bit-identical**: carry over |
| Lp | pl-c1 | 2402 | identical | identical | `d9c1c5a7…be8f` | **bit-identical**: carry over |
| L4 | c4 | 2415 | identical (incl. `restarts`) | differ at round-off | `3dcd1523…7470` ≠ `1c120974…e8b4` | **not bit-identical**: full class check and CALC-012 section (group B) |

**L4 in detail.** 1266 of the 2278 output keys and the `f`, `x` and `keff` search traces differ. The search step pattern (`steps`, `act`, `conv`), every solve's product count, restarts and cap flags, and `cost`, `n_fresh` and `n_lim` are identical. Largest absolute differences over all cases: `keff` 3.5e-14, `keff_rod` 1.7e-14, `sdm` 3.2e-15, `rpf_states` 2.2e-11, `L_efpd` 3.3e-11, `shortfall` 1.7e-11, `rod_x` 2.6e-12. The cause is the eigensolver's round-off, which is what the ruling foresaw.

Raw: `lean-D-0012/identity-<name>.json` (`differing` lists every L4 key with its largest |Δ|) and `identity-run-digests.jsonl`. The .npz files themselves were scratch files and are not kept. `pair` rebuilds them in about 1 minute per export.

## The D-0009 checks, rerun on each lean export

| Check | L1 | Lb | L4 | Lv | Lp |
|---|---|---|---|---|---|
| Existing tests (`pytest tests`, 1 thread) | 57 passed | 57 passed | 57 passed | 57 passed | 57 passed |
| Two-run determinism (2085 arrays each) | bit-identical | bit-identical | bit-identical | bit-identical | bit-identical |
| Determinism digest (first 16 hex) | `4fc31eb645a00046` | `268f0104c685e0e3` | `a516d0379218b650` | `eba6e26678434332` | `ec58c0b89ee27720` |
| Same digest as the D-0009 export | yes (c1) | yes (c1b) | no (c4 `35d01145839e9903`) | yes (pl-cheb-v0) | yes (pl-c1) |
| Cap hits (240/560/764) | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 |
| Largest iterations in one solve (240/560/764) | 137/253/981 | 137/269/973 | 22/33/39 | 125/253/981 | 137/253/981 |
| selfcheck (a): `chebyshev` = `power_iteration`, flat and warm, all cores | all true | all true | all true | all true | all true |
| selfcheck (c): public functions and importance line unchanged | true | true | true | true | true |

**selfcheck (b), alone against in batch.** Each lean export gives the same report.
- For `cheb-v0-rowstop`, `c1a-rowstop` and the two float32 PL variants, the report is identical, entry for entry, to the D-0009 `c1` export's report (`lean-D-0012/selfcheck.jsonl`). That includes the known float32 PL differences of D-0009 (for example 14/15 same iterations at 240 hot, flat).
- For `c4`, every case still has 15/15 same iterations and no cap hit. The largest |Δk| and |Δφ| changed at round-off level: |Δk| ≤ 6.7e-16 against ≤ 2.7e-15 in D-0009, and |Δφ| ≤ 1.7e-13 against ≤ 2.2e-13.

**New unit tests.** `lean-D-0012/test_lean_solvers.py` has 29 tests, and all pass. They check:
- every fast path against the D-0009 `chebyshev` and against `_chebyshev_general`, bit for bit, info keys included. This covers 3 cores, hot and cold, 1, 7 and 31 rows, flat and warm starts, and caps of 5000, 13 and 9, so the cap branch runs;
- the unchanged general cases;
- the empty batch;
- float32 promotion;
- `_largest_ritz` against `eigh_tridiagonal` and `eigh`;
- the same products per row for C4.

## Micro-step table

This is `lean-D-0012/micro_step_lean.py`, the F-0225 micro-step method: 240 core, hot operator, loadings from `default_rng(1)`, flat start, tol 1e-6, 1 BLAS thread, minimum of 30 calls, divided by the solve's iteration count. The table gives the median of 3 runs in µs per step. The raw runs are `micro-step-run{1,2,3}.txt`. In every run the D-0009 and lean Chebyshev paths gave bit-identical results, and C4 the same iteration counts.

| Path (export) | P = 1: D-0009 | P = 1: lean | P = 75: D-0009 | P = 75: lean |
|---|---|---|---|---|
| v0 `power_iteration` (reference) | 6.4 | — | 34.0 | — |
| batch-wide float64 (L1) | 25.4 | **6.4** | 62.4 | **32.2** |
| per-row float64 (Lv, Lp) | 24.3 | **7.2** | 62.6 | **37.0** |
| batch-wide float32 (Lb) | 28.6 | **8.1** | 58.7 | **29.5** |
| Lanczos (L4; µs per product) | 58.7 | 41.7 | 776 | 628 |

- **The fixed overhead is gone from the engine-sharing paths.**
  - The batch-wide path now costs what `power_iteration` costs: 6.4 against 6.4 µs at P = 1, and 32 to 35 against 34 µs at P = 75.
  - The per-row path costs about 1 µs per step more than `power_iteration` at P = 1, and 1 to 3 µs more at P = 75 (run range 35.0 to 37.4). That is the per-row test and compaction every 4th step, which PL needs. D-0009's extra was about 18 to 30 µs per step.
  - The F-0225 figures (25.9 and 25.3 µs at P = 1; 64.0 and 64.4 µs at P = 75) match the D-0009 column.
- **C1b's float32 path** is now faster per step than `power_iteration` at P = 75: about 29.5 against 34 µs.
- **C4** improves by about 20 to 30% per product in this micro-test, but only by about 11% per evaluation at P = 75 (F-0226).
- The first run's single `power_iteration` figure at P = 1 (10.6 µs) was slow against 6.4 and 6.3 in the other two runs. The median drops it.

## Worker check

I made the slot copies with the worker's own `slots` subcommand: `timing_worker.py slots --versions L1 Lb L4 Lv Lp --hash-list slot-hashes-D-0012.tsv`.
- Each copy was 676 files with 0 mismatches.
- `diff -rq --no-dereference` finds each copy identical to its source.
- `check_slots` passes for v0 and the five lean versions.

I then ran one untimed dry run per window through the slots, with `--k 2 --n-s 2 --min-pairs 2 --min-time 0 --configs 240/75/1 --limit-at 240/75/1=0.0`. The limit forces the replacement rule to run.
- WT-2: v0=L1 v0=Lb v0=L4, giving 6 planned + 6 replacement series.
- WT-P: v0=Lv L1=Lp, giving 4 planned + 4 replacement series.

Both exited 0. D-0011's `check_dryrun.py` passes every check on both raw files (`lean-D-0012/check-WT-2-lean.txt`, `check-WT-P-lean.txt`). It used a hash list made from `slot-hashes-D-0011.tsv` plus the lines of `slot-hashes-D-0012.tsv`: `(cat slot-hashes-D-0011.tsv; tail -n +2 slot-hashes-D-0012.tsv) > combined.tsv`. Every child imported `ssga` from its cell's slot folder, with the source's `bwr_toy.py` hash and 1 OpenBLAS thread. The dry-run times judge nothing. `timing_worker.py` is unchanged (SHA-256 `23631eef…a7fe`).

## What stayed unchanged

- Every D-0009 export, `v0` and `cheb-v0` has the same tree digest as before this dispatch. These are SHA-256 over all files, recorded at the start and again after the slot copies were made.
- The D-0011 slot copies `slot-a/` and `slot-b/` of v0, c1, c1b, c4, pl-cheb-v0 and pl-c1 keep the tree digests of the D-0011 build note.
- `slot-hashes-D-0011.tsv` is unchanged (`4bdd1db4…a71b`).
- **One slip, undone.** Early on, one scratch script imported `ssga` from `c1/` without `-B` and wrote `c1/ssga/__pycache__/`. I deleted it within two minutes, before any check ran. The `c1` tree digest after the deletion equals the one recorded at the start (`eacb599d…b922`). Only the folder's modification time changed. From then on every run used `-B` and `PYTHONDONTWRITEBYTECODE=1`, and no new `__pycache__` was found under `build/prototypes/`.
- I wrote nothing to the repository outside `.devteam/` and ran no git command that writes.

## Done-when status

| Condition | Status |
|---|---|
| Each new export has an identity verdict against its D-0009 export | met: L1, Lb, Lv, Lp bit-identical; L4 differs at round-off (same counts), so group B |
| The D-0009 checks pass | met: tests, determinism and selfcheck as above |
| The micro-step table shows the fixed per-step overhead gone for the engine-sharing exports | met: L1, Lb, Lv, Lp |
| The slot copies match their hashes | met: 3,380 of 3,380 lines "ok"; both dry runs pass `check_dryrun.py` |

## How to reproduce

From `build/prototypes/solver/`, with Python 3.13.18, numpy 2.5.3, scipy 1.18.1 and pytest 9.1.1, and `OMP_NUM_THREADS=OPENBLAS_NUM_THREADS=MKL_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1`:
1. Identity: `python3 -B lean-D-0012/identity_check.py pair --old c1 --new L1 --work <scratch> --json <out>`. Repeat with c1b/Lb, c4/L4, pl-cheb-v0/Lv and pl-c1/Lp.
2. D-0009 checks:
   - `python3 -B smoke/d0009_checks.py selfcheck --export $PWD/<L*>`, run from a folder outside the export;
   - `python3 -B smoke/d0009_checks.py determinism --export <L*> --out-dir <scratch>`;
   - `cd <L*> && python3 -m pytest -q -p no:cacheprovider tests`.
3. Unit tests: `cd lean-D-0012 && python3 -m pytest -q -p no:cacheprovider test_lean_solvers.py`.
4. Micro-steps: `cd lean-D-0012 && python3 -B micro_step_lean.py --reps 30`.
5. Dry runs: the two `session` commands above, each with a new `--out`, then `python3 -I dryrun-D-0011/check_dryrun.py <raw> <combined hash list>`.
6. C4 options (F-0226): `cd lean-D-0012/c4-options && python3 -B eval_c4.py`.

The `slots` step cannot be rerun in place, because it refuses existing copies.

## Not available to me

The literature review and `research/benchmarks.md` were not among my inputs. No benchmark applies to this change: it is a refactor with bit-identity as its check, plus an eigensolver swap checked against scipy. The pre-check of the F-0225 ruling (fresh-process runs before WT-2) is not part of D-0012. I did not run it.

## Findings raised

- **F-0226** (design-concern, team, minor, to the Team Lead): the C4 eigensolver change on the same steps cuts about 11% per evaluation at P = 75. A test every 4 products would cut about 2.2x, but it changes product counts. This needs a decision on what is "enough".

## Proposed glossary entries

- **Fast path:** a lean loop in `_solvers.chebyshev` for the cases where every active row shares the same step constants. It gives results bit-identical to the general path.
- **Ritz pair:** see BN-D-0009 (unchanged meaning). `_largest_ritz` computes the largest one per row with LAPACK's tridiagonal routines.

## Test Engineer check (D-0012): identity of the lean exports, as collected by `class_check.py` v3

*Appended by the Test Engineer, D-0012. Calculation: CALC-007, section "D-0012: lean exports, `class_check.py` v3 and the final M3.6 class verdicts (T-M3.6-9)". Driver: `outputs/d0012_te_runs.py`. No timing.*

I collected v0 and each lean export with `class_check.py` v3 (SHA-256 `94ee792f…2c14`), which now reads seam cap flags and per-row iterations from `_last_solve_info` (F-0195). Every run was on the regression cases and the adversarial set, in a fresh process with 1 BLAS thread. I then compared each run with the saved run of its D-0009 export, array by array (same dtype, shape and bytes), with the same case facts, and with the same solve counts in every result case as the D-0009 driver's `new_caps.json`: seam solves, row-solves, capped row-solves and the largest per-row iteration count. A second collect of every export gave the same arrays bit for bit. v0 collected with v3 equals the saved v0 run in all 387 arrays.

| Lean export | D-0009 export | Saved arrays | Identical | Differ | Case facts | Solve counts (12 result cases) | Cap hits (v3) | Verdict | Class verdict (all five modes, against) |
|---|---|---|---|---|---|---|---|---|---|
| L1 | c1 | 375 | 375 | 0 | same | same | 0 of 146,017 row-solves; every solve seen | **bit-identical** | N, carried over (v0) |
| Lb | c1b | 375 | 375 | 0 | same | same | 0 of 146,017; every solve seen | **bit-identical** | S, carried over (v0; float32 rule fails class N at one thread already) |
| Lv | pl-cheb-v0 | 375 | 375 | 0 | same | same | 0 of 146,017; every solve seen | **bit-identical** | S, carried over (v0) |
| Lp | pl-c1 | 375 | 375 | 0 | same | same | 0 of 146,017; every solve seen | **bit-identical** | S, carried over (C1 = L1) |
| L4 | c4 | 375 | 114 | 261 (round-off) | same | same (incl. step patterns) | 0 of 146,017; every solve seen | **not bit-identical** | **S under A, B, C, A2 and C2: final class S** (full recheck against v0) |

- **L4 in detail.** The largest differences from c4 are: `keff` 3.5e-14, `keff_rod` 1.7e-14, `rpf_states` 2.2e-11, `L_efpd` 3.3e-11 EFPD, box limit 7.4e-12 EFPD. I ran the full five-mode class check against v0, as in T-M3.3-9 (`outputs/L4/class_check_report.md`). Its worst ratios equal c4's to four digits: class N ceiling 14.7; class S limits A 0.134, B 0.134, C 0.012, A2 0.061, C2 0.012. No step pattern differs from v0, there is no cap hit and no lost search, and counts and costs are identical. V-13 (reported only) gives the same pass/fail and fail counts as c4. Rank agreement on the 300 random loadings and the 8-cycle GA population is tau 1.0000 and overlap 1.00.
- **Cap check.** Every seam solve of every lean export set its flags (1,562 solves per export), and no report lists a case whose cap hits are not observable.
- **Re-checks of the carried-over verdicts.** I also ran `compare` with v3 on L1, Lb and Lv against v0, and on Lp against L1 (`outputs/<export>/class_check_report.md`). Each gives its D-0009 export's verdict under all five modes. For Lv and Lp every worst ratio equals the D-0009 report's, record for record.
- **Not covered.** The headline population of the Engineer's identity check is not part of the class check, so I did not repeat it. Lb's four-thread and reversed runs were not collected again, because C1b is already class S at one thread. CALC-012 for L4 is group B's.

## Addendum D-0013 (Engineer): the A/A copy `va` and the reduced window plans (F-0233)

*Appended by the Engineer, D-0013. No timing was run. The details are in F-0233's Resolution.*

| Path | What it is |
|---|---|
| `build/prototypes/solver/va/` | Byte copy (`cp -a`) of `v0/`, for the name-offset A/A run (11.1 rule 2c, F-0210). Tree SHA-256 `9ae9360fb4c0107e3e93f6dc234a392d9b67426f11c96e980dc76bf1ab27419e`, 675 files, the same as v0 |
| `build/prototypes/solver/slot-a/va/`, `slot-b/va/` | Its slot copies, made by `timing_worker.py slots --versions va --hash-list slot-hashes-D-0013.tsv` |
| `build/prototypes/solver/slot-hashes-D-0013.tsv` | 675 file lines, all "ok" (SHA-256 `7aad9ec814dc7af71487a495c458f3de6c70fd78639018f8b6019e1985be66d4`). The `va` lines equal the `v0` lines of `slot-hashes-D-0011.tsv` |
| `build/prototypes/solver/timing_worker.py` | `d0013_plan`; `session --window WT-AA / WT-2 / WT-P` runs these plans only. SHA-256 `fce0098619f912c798fc5cc09d4a19e96cc641379c413c9ce497551f97ac421a` |
| `build/prototypes/solver/test_timing_worker.py` | 34 tests, all pass. SHA-256 `222b5c4499f6d9e3be31973785771b78df4fff5c71da0929ee5408c59666517b` |
| `_runs/D-0013-engA/` | The diff of the worker and its tests against the D-0012 versions, both earlier versions, the plan listings, and the slot and check outputs |

**Slot check.** I did the same checks as D-0012:
- `diff -rq --no-dereference` finds `slot-a/va` and `slot-b/va` identical to `va` and to `v0`;
- `check_slots` passes for v0, va, L4 and Lv;
- v0, `slot-a/v0` and `slot-b/v0` keep digest `9ae9360f…419e`.

**Plans** (`session --plan-only`, each exit 0):
- **WT-AA:** v0 / va, headline 4 × 65, 86 s, with the stop rule in the plan record.
- **WT-2:** v0 / L4. Headline 3 × 65 (judged, 65 s), then P = 1 on 240, 560 and 764, one series each (information, no planned time in the spec).
- **WT-P:** v0 / Lv. Headline 4 × 65 (judged, 86 s), then 560 / 75, 764 / 75 and P = 1 on each core, one series each (25, 45 and 3 × 22 s). 222 s in all.

`--compare` is optional and must name the window's own comparisons. `--info` is removed.

**n_s.** `session` passes each configuration's n_s. A series stops when both n_s and rule 2's floor (7 pairs, 10 s of R time) are met. The unit tests check this through `run_session`. `paired` still passes `n_s=None` and is not used for these windows.

**Unchanged.** `paired_series` and `run_session` are unchanged. So are every export, the D-0011 and D-0012 slot copies and their hash lists. `py_compile` refreshed `build/prototypes/solver/__pycache__/timing_worker.cpython-313.pyc`. That is the tool's own folder, not an export. Nothing was written to the repository outside `.devteam/`.

**Before the windows.** QA re-reviews the worker change (F-0233). SPEC-TECH-001 v6.2 still describes the larger plans (F-0241).
