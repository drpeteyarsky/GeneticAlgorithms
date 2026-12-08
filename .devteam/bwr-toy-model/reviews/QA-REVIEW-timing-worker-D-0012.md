---
id: QA-REVIEW-timing-worker-D-0012
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [BN-D-0011-engW, BN-D-0012-engLean, "SPEC-TECH-001 (file is v6.2; 2.4, 11.1 rules 2 to 2c, 11.3 pre-check)", F-0186, F-0187, F-0225, build/prototypes/solver/timing_worker.py, build/prototypes/solver/test_timing_worker.py, build/prototypes/solver/lean-D-0012/, build/prototypes/solver/lean-D-0012.patch, "exports L1 Lb L4 Lv Lp and c1 c1b c4 pl-cheb-v0 pl-c1", slot-a/, slot-b/, slot-hashes-D-0011.tsv, slot-hashes-D-0012.tsv]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner, liaison]
---

# QA review of the rule-2c timing worker and the D-0012 lean exports (before any timing)
Verdict: pass with fixes

**Ready for the pre-check: yes.** Nothing I found blocks the D-0012 fresh-process pre-check (v0, lean C1 = `L1`, PL on v0's method = `Lv`).

**WT-2 itself is not ready.** Two things block it, and neither is part of the pre-check:
- **F-0233 (new, major):** the F-0210 name-offset A/A run has no v0 copy under a 2-character name, and the worker has no plan to run it as v6.2 states.
- **L4 is not bit-identical.** Under 2.4 it needs the full class check and CALC-012 section (group B) before it is judged. That was known from the build note and is not new.

I ran tests and checks only. I did no timing.

## 1. Worker (`timing_worker.py`, F-0186 and F-0187)

**Diff.** I read the diff against `timing_worker-pre-D-0011.py` (SHA-256 `88fa881d…0c29`). The current worker has SHA-256 `23631eef75bab90c5dff6a7ce3e6b36b66e6e2f33dc06741a55afc392a33a7fe`, as both build notes state, so it is unchanged since D-0011. I checked it against 11.1 rules 2 and 2c:

| Rule | What the code does | Verdict |
|---|---|---|
| 2: one warm-up each, in start order | `paired_series` starts, loads and builds the population of the `first` worker, then the other. Warm-ups run in `made` (start) order | meets |
| 2: R first in odd pairs | `order = (wr, wc) if i % 2 == 1` whatever `first` is | meets |
| 2: stop at ≥ 7 pairs and ≥ 10 s on R, and at n_s | `floor = max(min_pairs, n_s)`; `min_time` 10 s on the reference by default; `max_pairs` 2000 is a safety stop | meets |
| 2c: fresh pair per series | a new `Worker` pair in every `paired_series` call; both are closed in `finally`, in reverse start order | meets |
| 2c: cycle (R first, a), (C first, b), (C first, a), (R first, b) | `SERIES_CYCLE` is the spec's order; `series_cell(j)` = j mod 4 | meets |
| 2c: R and C in different slots | `c_slot = other_slot(r_slot)` | meets |
| 2c: slot copies identical before every session | `check_slots` compares tree digests of both copies of every version, and refuses a missing copy | meets |
| 2c: replacement in the same cell, after all planned series; flag if the replacement is also above | `run_session` does both. Every series stays in the record | meets |
| 2c windows: series 1 of each comparison, then series 2 | the planned loop is `for j: for ci:` inside each configuration | meets |
| 2c: equal-length names | not checked by the worker (observation O1) | process rule; met by D-0012's names (section 3) |
| 2c (v6.2): name-offset A/A run at the start of WT-2 | no plan for it; `paired` cannot set n_s | **F-0233** |

**Tests.** `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider test_timing_worker.py` in `build/prototypes/solver/`, on Python 3.13.18, numpy 2.5.3, scipy 1.18.1 and pytest 9.1.1: **21 passed**.
- The tests cover the event order for both `first` values, bad `first`, cleanup on failure, the n_s floor, the cycle, slots, fresh pids, interleaving, replacement and flag, both v6 plans, and raw-file safety.
- `test_trace_matches_calc011_s3_series` checks the worker against the notebook's own `s3_series`. This is the right reference for F-0186.

**D-0011 dry-run log.** The checker log in BN-D-0011 and `lean-D-0012/check-WT-{2,P}-lean.txt` show every rule check "ok" on both windows. The D-0012 dry runs used the lean names (WT-2: v0=L1, v0=Lb, v0=L4; WT-P: v0=Lv, L1=Lp). Cycle positions 3 and 4 need k ≥ 3, so in both dry runs only the unit tests cover them, as BN-D-0011 says.

## 2. Lean engine (F-0225)

### 2.1 Diff of each export against its D-0009 export
- `diff -rq` of `c1`/`L1`, `c1b`/`Lb`, `c4`/`L4`, `pl-cheb-v0`/`Lv` and `pl-c1`/`Lp`: only `COMMIT.txt` and `ssga/_solvers.py` differ.
- All five lean `_solvers.py` files have SHA-256 `7f7fd1fa…7c2f`, and all D-0009 ones `23338354…4b43`.
- `lean-D-0012.patch` (SHA-256 `64f9f7b8…d419`) applied with `patch -p1` to a scratch copy of `pl-c1/` reproduces `7f7fd1fa…7c2f`.
- `_SOLVER` in each `bwr_toy.py` is `c1`, `c1b`, `c4`, `cheb-v0-rowstop` and `c1-rowstop`, as the build note's table says.

### 2.2 Do the fast paths keep each method's arithmetic?
I traced each fast path against `_chebyshev_general`, the D-0009 code, which the patch keeps unchanged.

- **`_cheb_batch64` (C1).**
  - The first step is `x + g (Tx − x)`, with w₁ = 1/(1 − ρ²/2). The later steps are `xold + w (g (Tx − x) + x − xold)`. These are the same operations, in the same order, as the general path's `rec.all()` branch.
  - The scalar g, ρ and w are the same IEEE doubles as the general path's (m, 1) arrays.
  - The test after each block of 4 uses `max(|Δx|) · n` over the batch. Rounding x·n is monotone, so this equals "every row's `max · n` < tol". A NaN fails both forms.
  - The cap is checked only at a test, after the pass check, as in the general path.
- **`_cheb_rowstop64` (PL on v0's method, PL on C1).**
  - Every active row has the same s, so the scalar constants are exact.
  - Tests run at s = 5, 9, …. A row stops on `passed`, or on `~passed` at s ≥ max_iter.
  - Stopped rows are removed by boolean indexing, in their original order, as `_Group.take` does. The products therefore see the same row sets.
- **`_cheb_batch32` (C1b).**
  - g and w are rounded to `float32` scalars, which matches `astype(float32)` of the (m, 1) arrays. The weight recurrence stays float64.
  - The stall tracker keeps its float64 `best` array, and its update order and the batch-wide decision match the general path.
  - The float32 cap check comes after the "all passed" check, as in the general path.
  - The float64 phase continues with the same s, w and g, and is tested at s ≡ 1 (mod 4).
- **Dispatch.** Every case not covered goes to the general path: adaptive, non-scalar bound, float32 with per-row stopping, and P = 0.
- **`lanczos` (C4).**
  - Only the Ritz-pair line changed. `dstebz(d, e, 2, 0, 1, j, j, 0, "B")` with `dstein` is what `eigh_tridiagonal(select="i")` calls. `test_largest_ritz_is_eigh_tridiagonal` confirms exact equality.
  - The sign of s cannot change any result: s enters through |s_j| and |s·u|, and the mean-1 rescaling and the restart vector are invariant to an exact negation.
  - The order-1 case returns (a, [1]), which is what `eigh` gives.

**Extra edge cases (mine).** `scratchpad/qa12/scripts/edge.py` compares D-0009 and lean `chebyshev` bit for bit. It covers 3 cores and the batch, rowstop and float32 modes, with these inputs: F-ordered warm start, non-contiguous kin, integer warm start, max_iter 1 and 5, tol 1e-2, tol 0 with cap 60, numpy-scalar and 0-d bounds, a NaN row, 1-D kin, and a row with k-inf ≤ 0. That is 117 cases, and 111 are identical. The 6 that differ are all a **float32 warm start into a float64 path**: the general path stores its first step in a float32 array (`np.empty_like(x)`), and the fast path keeps float64. No seam site can send a float32 warm start, because every method returns float64 flux. So the shipped results are not affected (observation O2).

**Unit tests.** `lean-D-0012/test_lean_solvers.py`: **29 passed**.
- They cover 3 cores, hot and cold, P = 1, 7 and 31, flat and warm starts, and caps 5000, 13 and 9, against both the D-0009 code and `_chebyshev_general`, with info keys and dtypes.
- They also cover the general cases, the empty batch, float32 promotion (with a recorded operand dtype per product), `_largest_ritz`, and C4's product counts.
- They test the spec well.

**Export tests.** `pytest -q -p no:cacheprovider tests`, 1 BLAS thread, in each lean export: **57 passed** in each of L1, Lb, L4, Lv and Lp.

### 2.3 Does the identity evidence back each "bit-identical" claim?
I reran `lean-D-0012/identity_check.py pair` myself for all five pairs, each export in a fresh 1-thread process.

**A concurrent edit, and how I handled it.** `build/prototypes/solver/class_check.py` changed twice while I worked:
- `3989f1c0…806c` when I started;
- `7c876a8a…5b9f` at 20:40:55;
- `94ee792f…2c14` by the end.

The edits are not from this review, and I suspect another D-0012 run. My first rerun mixed two versions, and the Lb pair then showed 24 extra trace keys on one side only. I discarded that run. I reran all five pairs against one frozen copy of `class_check.py` (`7c876a8a…5b9f`), held in my scratchpad. The newer class check also saves `row_iterations` and `cap_hits` per loading, so this rerun is a stricter test than the Engineer's.

| Lean | D-0009 | Arrays | Run digest (old = new) | Logs | Outputs and traces | My verdict | Build note |
|---|---|---|---|---|---|---|---|
| L1 | c1 | 2426 | `a123738e…0fbb` = | identical | identical | **bit-identical** | bit-identical, confirmed |
| Lb | c1b | 2439 | `99d4f875…63c4` = | identical (incl. `it_f32`) | identical | **bit-identical** | confirmed |
| Lv | pl-cheb-v0 | 2426 | `f4b1867e…1054` = | identical | identical | **bit-identical** | confirmed |
| Lp | pl-c1 | 2426 | `3feb6baf…e5df` = | identical | identical | **bit-identical** | confirmed |
| L4 | c4 | 2439 | `b8160ed6…0049` ≠ `18eb4299…c8ab` | identical (incl. `restarts`) | 1299 keys differ | **not bit-identical** | confirmed: same 1299 keys, largest \|Δ\| `L_efpd` 3.25e-11 (note: 3.3e-11) |

My digests differ from the build note's only because my class-check version saves more arrays. Old = new holds in each pair under one class check, which is what the identity rule needs.

**The Engineer's own records agree.**
- In `identity-run-digests.jsonl`, old = new for L1, Lb, Lv and Lp, and old ≠ new for L4.
- `determinism.jsonl` shows bit-identical repeat runs for all five.
- In `selfcheck.jsonl`, public functions and the importance line are unchanged for all five.

**Conclusion.**
- The identity rule (2.4) is met for L1, Lb, Lv and Lp. Their D-0009 class and CALC-012 verdicts carry over.
- L4 is a new export under 2.4. It needs the full class check and CALC-012 before it is judged, and before WT-2 opens (11.3 pre-check paragraph, "first step").

### 2.4 Do the slot hash lists match?
- **`slot-hashes-D-0012.tsv`** (SHA-256 `aff30740…e0d128`, as stated) has 3,380 file lines (676 × 5), all "ok".
  - I recomputed every file's SHA-256 in the source, in slot a and in slot b. The 3,380 (version, path, hash) triples equal the list exactly.
  - No file is missing or extra, and there are no symbolic links.
  - `diff -rq --no-dereference` finds no difference for any of the 10 copies.
- **`slot-hashes-D-0011.tsv`** (`4bdd1db4…a71b`, unchanged) has 4,055 lines. All 4,055 recomputed lines are "ok", with no extra or missing file. So v0 and the D-0009 slot copies are as D-0011 left them.
- **Tree digests,** recomputed with the worker's algorithm: source = slot a = slot b for v0, L1, Lb, L4, Lv, Lp, c1, c1b, c4, pl-cheb-v0 and pl-c1. Every value equals the one in BN-D-0011 and BN-D-0012 (for example L1 `dbbad8f4…f43b`, v0 `9ae9360f…419e`).

## 3. Folder names

| Item | Names | Lengths | Verdict |
|---|---|---|---|
| Slot folders | `slot-a`, `slot-b` | 6, 6 | equal |
| WT-2 version folders | `v0`, `L1`, `Lb`, `L4` | all 2 | equal, the same in both slots |
| WT-P version folders | `v0`, `Lv`, `L1`, `Lp` | all 2 | equal, the same in both slots |
| v0 copy for the F-0210 A/A run | **none exists** | — | **fails: F-0233** |

The full slot paths of every version in a window therefore have equal length. The D-0009 names (`c1b`, `pl-cheb-v0` and so on) are still in the slots. They must not be used in either window, and the D-0012 dry runs did not use them.

## 4. Observations without a finding ID

I was given one ID (F-0233), so I record the smaller items here. The Team Lead can give them IDs if wanted. None of them blocks the pre-check or WT-2.

- **O1 (polish, worker).** `run_session` does not check that the version-folder names of a window have equal length. Rule 2c (v6.1) makes this a requirement and asks for a report before the window opens. A name check in `run_session_cmd` that refuses unequal lengths would stop a slip such as `--compare v0=c1b`.
- **O2 (polish, `_solvers.py`).** The docstrings say the fast paths are bit-identical to `_chebyshev_general` without conditions. With a float32 warm start into a float64 method they are not (section 2.2), because the general path truncates its first step to float32. This cannot happen from the seam. A one-line condition in the docstring ("for float64 warm starts, as every seam site gives") would make the claim exact.
- **O3 (minor, reproducibility).** BN-D-0012 does not record the `class_check.py` hash its identity runs used. `class_check.py` changed during this review. So the build note's run digests (`d8866cc6…` and so on) cannot be reproduced with the current file, although the verdicts can (section 2.3). In the same tool, `identity_check.py` skips a population value it cannot turn into a float (`except (TypeError, ValueError): pass`) without saying so. Future identity records should name the class-check hash and count the skipped keys.
- **O4 (polish, worker).** `hit_max_pairs` in `paired_series` ignores n_s. A series stopped by `max_pairs` before n_s would not be marked. With `max_pairs` at 2000 this cannot happen at the planned n_s.
- **O5 (information).** The slots of v0 are byte copies of the workspace `v0` export. v6.2 rule 2c says that a commit is exported by `git archive`. The contents are byte-identical to the source, whose tree digest matches BN-D-0011's. This matters only if the Architect wants the letter of the rule.
- **O6 (information).** BN-D-0012 says no new `__pycache__` appeared under `build/prototypes/`. `build/prototypes/solver/__pycache__/timing_worker-pre-D-0011.cpython-313.pyc` has the time 20:14 today. It is outside every export and slot, so it does not affect any tree digest. I cannot tell which run wrote it.
- **Spec version.** The assignment names v6.1. The `technical.md` I was given is v6.2 (in review). I reviewed against v6.2, which keeps the v6.1 rules 2 and 2c and adds the A/A run, the copy rule and the pre-check.

## 5. What I did not do
- No timing, and no pre-check run.
- I did not rerun the micro-step table, the D-0009 selfcheck or the determinism runs; I read their raw records.
- I did not rerun the dry runs; I read their checker logs.
- I did not open F-0208, F-0210 or the D-0012 dispatch, which were not among my inputs.

My scratch work is in `/tmp/claude-0/-home-user/4f352537-14f4-51d6-b396-e27e43b22c3a/scratchpad/qa12/`: the edge-case script, the identity JSON files under `id2/`, and the recomputed hash lists. I compared every file under `build/prototypes/solver/` before and after my runs. The only changes came from other runs (`class_check.py`, `test_class_check.py`, new files under `outputs/`). No export, slot copy, hash list or worker file changed.

## Proposed glossary entry
- **Frozen tool copy:** a byte copy of a check script, taken once and used for both sides of an identity comparison, so that an edit to the script during the run cannot make the two sides differ.
