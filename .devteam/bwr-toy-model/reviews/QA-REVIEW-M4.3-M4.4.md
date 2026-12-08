---
id: QA-REVIEW-M4.3-M4.4
type: review
author_role: qa-reviewer
milestone: M4.4
version: 1
status: in-review
owner: team
inputs: [D-0020, REL-BRANCH-001, "SPEC-TECH-001 v7.5 (2.4, 3.4, 3.6, 4, 5, 7.6, 8.9, 9.5, 6.4 V-13)", "SPEC-COMP-M4.3-CHECKS v1.1", "SPEC-COMP-M4.4-STAMP v1.1", K5-build-details, QA-REVIEW-M4.10, "commits c71a8e9, d1c39b0 and bb20f51 on toybwr-hardening; test commits up to 500046e"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# QA review QA-REVIEW-M4.3-M4.4 of the checks, stamp, seam, diagnostics and saved-results commits (T-M4.3-8, T-M4.4-7)
Verdict: pass with fixes

**T-M4.3-8 (code review of the checks commit `c71a8e9`): pass with fixes.**
- Every evaluation-time message of a `ToyBWR` method has the 4.1 form, `ToyBWR.<method>(<argument>) [<data file>]: ...`.
- No check runs on the hot path.
- The lock passes 19 of 19, and the model-side reader is bit-identical to B0.
- Fixes: one E-E09 gap (a list `phi0` passes the check and then fails inside the core) and one E-E05 message without a location. Both are in F-0289, items 3 and 4.

**T-M4.4-7 (code review of `d1c39b0` and `bb20f51`): pass with fixes.**
- The code matches STAMP v1.1: names and places, the identifier, the `_SOLVERS` call form, `_solve`, the per-row cap rule, the diagnostic keys, the baseline rule with F-0266, and the saved-result stamps.
- The seam identity tests and V-13 (b) test what STAMP 9 item 3 and 6.4 ask, and they bite.
- Fixes are in F-0289:
  - two test gaps, items 1 and 2: the per-row cap rule and the `rows=` mapping are never pinned, and the metadata check has no failing case and one wrong key;
  - docstring polish, items 5 and 6.

STAMP 9 item 1 (both suites pass) is still not met. The cause is F-0286 item 1, which is already known; I did not re-file it.

**How I worked.**
- I changed no git state. The worktree `/home/user/ga-team` was clean at `500046e` before and after my work (`git status --short` prints nothing).
- I read the commits with `git show`.
- I ran everything on `git archive` exports of `2de313f` (B0), `c71a8e9`, `d1c39b0`, `bb20f51` and `500046e`, in my scratch folder.
- Environment: Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, 4 cores, no thread variables set, `PYTHONDONTWRITEBYTECODE=1`, `-p no:cacheprovider`.
- I wrote nothing to the repository.

**Inputs I did not have.**
- SPEC-COMP-M4.2-VERIF v1.1. The V-13 (b) test cites it for its oracle and its loadings, so I judged V-13 (b) against SPEC-TECH-001 6.4 only (section 3.2).
- CALC-004 v2. I made no timing judgement. The checks-alone share is CALC-004's to judge.

**Terms.**
- *Hot path:* the code that runs many times inside one evaluation: the solves, the rod search and the depletion loop.
- *Mutation check:* I change the code on purpose in a scratch copy and see whether a test fails. If no test fails, the tests do not pin that behaviour.
- *Seam:* `ToyBWR._solve`, the one private method through which every GA-path eigenvalue solve goes (SPEC-TECH-001 2.4).

## 1. T-M4.3-8: the checks commit `c71a8e9`

### 1.1 The messages follow 4.1

I read `toybwr/checks.py` in full. Then I called every public entry point with bad inputs and read each message. Every message below is as printed.

| Rule | Example input | Message (as printed) | Matches 4.1 / 4.3? |
|---|---|---|---|
| E-E01 | keys (5, 247) on the 240 core | `ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)` | yes, the 4.3 example word for word |
| E-E01 | empty, bool, NaN, 3D, string | `... at least one loading is needed; got shape (0, 78)`, `... keys must be numbers; got dtype bool`, `... keys must be finite; got nan at loading 0, candidate 0`, and so on | yes |
| E-E03 | a duplicate in `encode` | `ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 53 appears twice` | yes |
| E-E04 | a duplicate; shape (2, 61); empty | `ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 1 loads candidate 53 at positions 0 and 59`; `... pat must have shape (P, 60) or (60,); got (2, 61)` | yes |
| E-E05 | t = −1 | `ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 0` | yes |
| E-E05 | float t with NaN | `... fuel-type indexes must be whole numbers; got dtype float64 with a value that is not whole` | context yes; no location or value (F-0289 item 4) |
| E-E06 | 15000; 200; −1 | the MWd/t hint above 1000 only; `exposures must be >= 0 GWd/t; got -1 at loading 0, position 0` | yes |
| E-E07 | 1D `fresh` with (4, 60) `t`; NaN cost | `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)`; `... cost must be finite numbers; got [nan]` | yes, the 4.3 example word for word |
| E-E08 to E-E10 | NaN layout; tol 0; symmetry "half" | `solve_core(kinf_map): map 2 has NaN at fuel position (3, 3) of map 0`; `build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'` | yes; no brackets, as 4.3's v7.5 paragraph says |
| E-L02 to E-L12 | 23 edited copies of the 240 file | for example `bwr_toy_data.json: diffusion.hot.albedo must be in [0, 1]; got 1.2`; `bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (defined: A, B)` | yes |
| Kept v0 wording | NaN limit, exposure 80, control mode, reference pattern missing, CLI keys | `limit 'SDM_min' must be a finite number, got nan`; `candidate exposures must lie in 0-70 GWd/t`; `the data file has no reference_pattern` | yes. 4.1 and CHECKS 3 and 4 keep these texts without a file context |
| `core_data_path` | 241, True | `core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 241` | yes (B-4.2) |

Values print without numpy wrappers (`-1`, not `np.float64(-1.0)`), as K5 7 says.

The two E-E01 shape texts differ slightly:
- a 2D input of the wrong width gives `(P, 78)`, the 4.3 example;
- a 1D input of the wrong length gives `(P, 78) or (78,)`.

Both are correct, and I accept the difference.

### 1.2 Where each rule sits (CHECKS 3 to 6)

| Item | At `c71a8e9` | OK? |
|---|---|---|
| `ToyBWRInputError(ValueError)` in `toybwr/checks.py`, exported, re-exported by the adapter | yes | yes |
| `__init__` order: `_data_name`, open, E-L02, `check_data`, derived values, `_validate` (E-L13 to E-L15) | yes | yes |
| v0 checks moved out of `_validate`, none tested twice | the diff removes them from `_validate`; only E-L13 to E-L15 stay | yes |
| E-L05 applied per section, first | each `_check_*` tests type and finiteness before its bounds | yes |
| Unchecked cores `_power_iteration` and `_evaluate_loading` | `_power_iteration` is v0's body, unchanged. `evaluate_patterns` calls `_evaluate_loading` directly | yes |
| 4.5 docstrings ("No input checks; called on the hot path") | on all ten functions of 4.5 | yes |
| CLI: `ToyBWRInputError` type, `--random must not be negative`, `--random 0` gives 5 | yes | yes |
| F-0022 A (a 1D loading is a batch of one) | decode, evaluate_patterns and evaluate_loading accept 1D and return P = 1. A 1D `fresh` with a 2D `t` is the E-E07 error | yes |

### 1.3 No check sits on the hot path

I wrapped every function in `toybwr.checks`, plus `power_iteration`, `_power_iteration`, `build_operator` and `solve_core`. Then I counted calls during one GA evaluation, `evaluate_patterns(decode(X))` with P = 75 on the 240 core:

| Stage | Check calls in one evaluation | Solver calls |
|---|---|---|
| `c71a8e9` | `as_keys` 1, `as_patterns` 1 (with their helpers `_numeric` 1 and `_batch` 2) | `_power_iteration` 145, public `power_iteration` 0 |
| `500046e` | the same | none outside the seam |

`evaluate_loading` adds one `as_loading` call per evaluation. That call includes one `kinf_hot` and one `kinf_cold` pass for E-E06.

So the checks run once per public call and never inside the solve, search or depletion loops. That is what CHECKS 4 and SPEC-TECH-001 2.2 ask. `test_seam_carries_every_call_site` also asserts no call of `power_iteration` or `_power_iteration` during an evaluation from M4.4 on.

### 1.4 Rerun

| Command, on the export | Result |
|---|---|
| `python -m pytest tests/test_bwr_toy_regression.py` at `c71a8e9`, `d1c39b0`, `bb20f51` | 19 passed at each |
| `python -m pytest toybwr/tests/test_regression.py toybwr/tests/test_isolation.py` | `c71a8e9`: 24 passed, 3 skipped; `d1c39b0` and `bb20f51`: 26 passed, 2 skipped (the 2 are GA-glue triples) |
| `python -m pytest toybwr/tests` at `500046e` | 367 passed, 2 skipped, 1 failed (`test_v13b_seam_fast_subset[c764]`, F-0286 item 1) |
| `python -m pytest tests` at `500046e` | 186 passed, 1 failed (`test_toybwr_suite.py`, because of F-0286 item 1) |

These match K5 8. I did not rerun the M3.5 bit-identity script (200 arrays). It reads files outside my inputs. The model-side reader checks every B0 case at bit-identity through `toybwr`, and it passed at each commit.

**Tests (`test_errors.py`, 775 lines).**
- They cover E-L01 to E-L15 and E-E01 to E-E10, each with its message: "exact", "parts" or "kept" (v0 wording).
- They also cover the context form, the 1D table and the 4.7 inputs.
- I found no rule without a test.

## 2. T-M4.4-7: the stamp, seam, diagnostics and saved-results commits

### 2.1 Against STAMP v1.1, section by section

| STAMP | At `d1c39b0` / `bb20f51` | OK? |
|---|---|---|
| 3 Names and places | `toybwr/version.py` has `MODEL_VERSION = "1.0.0"`, `__version__ = MODEL_VERSION`, the literal `RELEASED_DATA_SHA256` and `data_sha256`. `toybwr` and the adapter re-export them as the same objects | yes |
| 3.1 Hashes | the three literals equal the 3.1 table; `test_shipped_file_hashes_equal_table` passes | yes |
| 3.2 `__init__` order | stamp attributes after `_validate`, then `_ctl0` and `_lim0` deep copies, then `_solver` and `_cap_count` | yes |
| 3.3 `model_version` | `.modified` when `ctl` or `lim` differ, computed in `_finish_diagnostics` | yes |
| 3.4 CLI | `--version` prints `m.version` (exit 0). `--reference` is in a mutually exclusive group with `--keys` and `--random`. `<file> has no reference_pattern` gives exit 2. The `model:` line goes to standard error before the table. My check: `python -m ssga.bwr_toy --random 5 --seed 0` standard output is byte-identical to B0's, and standard error holds `model: bwr-toy-1.0.0+data.45cbb63666ac` | yes |
| 4.1 Seam contract | `_solve(which, kin, phi0=None, tol=1e-6, *, rows=None)`. `_SOLVERS = {"cheb-v0": _cheb_v0}` is looked up at each call. Entries are called as `f(Ainv, kin, phi0, tol, beta)` and return `(keff, phi, at_cap)`. An unknown name raises `ValueError` that lists the known names | yes |
| 4.2 `"cheb-v0"` | `_cheb_v0` is the Chebyshev branch of `_power_iteration`, line for line, with `max_iter=5000` as a keyword | yes (the seam identity test proves bit-identity) |
| 4.3 Call sites | Haling, all-rods-out (and so the predictor), `critical_search` with `rows=`, and the two cold stuck-rod solves. Each passes the whole batch, so `rows` indexes the evaluation's loadings | yes |
| 4.4 Cap rule | the per-row test runs only when the loop ends at the cap (`while ... else`). `_cap_count` is set in `_evaluate_loading` and reset in `finally`. `np.add.at` on `rows[at_cap]` | yes. My hand check: cap 5, a converged warm row and a flat row gave `[False, True]`, and `rows=[5, 2]` counted at index 2 only. No test pins this (F-0289 item 1) |
| 4.5 Lever | `functools.partial(_SOLVERS["cheb-v0"], max_iter=1)` works. K5 records `[126, 126, 126]` on the 240 core; the test asserts > 0 per loading, int64, (P,) | yes |
| 5 Diagnostic keys | `search_converged = (keff <= kc + tol) \| (abs(keff_rod - kc) <= tol)`, all True with control off; `n_solve_unconverged` int64 (P,) | yes |
| 6.2 Saved results | `make_problems` sets `p.model_version`. `job` stamps BWR rows before `trace`, and `main(argv)` adds top-level `model_versions`. `analyze.py`: refusal and exit 2, `--allow-mixed-models` first line, `Model version:` lines, `model_versions.json`. `run_reference_ga.py`: run JSON key, summary rows, `model:` lines. `ssga/reference_ga.py` and `ssga/problems.py` are unchanged | yes |
| 7.1, 7.2 Baseline rule | `_baseline_tag` is copied into both readers, with the exact 7.6 message. The GA side stores a `LookupError` and fails in the `meta` fixture; the model side fails at collection. The metadata check covers `v0` → B0 commit, and any other tag → identifier prefix or bare version | yes. The failing case is untested (F-0289 item 2) |
| 7.3 F-0266 | `largest_difference` gives 0 for equal values (equal infinities included) and for NaN on both sides; it gives inf otherwise. The 8-case unit test passes | yes. "v5" polish in F-0289 item 6 |
| 8 Commits | four were recommended; the Engineer made three (`d1c39b0` holds commits 1, 2 and 4) | accepted. The lock passed at each, so nothing is lost for review |
| 9 Done when | items 2, 3, 5, 6, 7, 9 and 10 hold. Item 4 holds: the B0 cases give 0 and all True. Item 1 fails only through F-0286 item 1 (already known); no skip names an M4.4 item. Item 8 is CALC-004's | see the left column |

### 2.2 Rebinding test (STAMP 9 item 9, CHECKS 9 item 5, 9.5)

`test_rebinding_through_adapter_does_not_reach_model` keeps its two assertions. It picks the name by stage:
- `toybwr.model._SOLVERS["cheb-v0"]` once `_SOLVERS` exists;
- otherwise `toybwr.model._power_iteration`.

Both are names that 9.5 v7.5 allows. It passes at `500046e`.

## 3. What QA-REVIEW-M4.10 left to M4.4

### 3.1 The seam identity tests (STAMP 9 item 3)

`test_seam_identity` runs on each core, hot and cold, flat and warm started. The warm start is the other state's flux. The batch is the reference loading plus 75 random loadings. It compares `m._solve(which, kin, phi0)` with public `power_iteration(..., tol=1e-6, beta=β)` under `np.array_equal`. It also checks the default `"cheb-v0"` and the `ValueError` for an unknown method.

STAMP asks for "the reference loading … and a random batch of P = 75". The test puts them in one batch of 76. Identity is still tested on equal inputs. The reference loading alone (P = 1) is covered bit for bit by the flat part of `test_v13b_seam_fast_subset`. I accept this.

**Do they bite?** In a scratch copy, I changed one constant in `_cheb_v0`'s weight update (4.0 → 4.0000000001). These tests then failed:
- all three seam identity tests;
- all three V-13 (b) tests;
- the B0 bit-identity cases of `test_regression.py`.

`test_seam_carries_every_call_site` adds three checks:
- the four call sites go through the seam;
- only `critical_search` passes `rows=`;
- every seam call reaches the `_SOLVERS` entry.

### 3.2 V-13 (b)

`test_v13b_seam_fast_subset` covers 6.4's (b) row:
- the seam with the version's own method, hot and cold;
- warm starts, as the recorded GA-path calls of the state-0 search and cold solves;
- flat starts, as the state-0 maps through `m._solve`;
- the known exception, which is allowed only on the 764 core, set index 330, hot rodded, for `cheb-v0` only, up to 1.008e-4;
- `n_solve_unconverged == 0` per evaluation;
- the stored DRs.

I note two departures from 6.4's wording. VERIF v1.1 may cover both; it was not among my inputs.
- **The reference.** 6.4 says "vs plain tol 1e-12". The test compares with the exact solution from `numpy.linalg.eigh`. That is a stricter and cheaper reference, and the difference between the two is round-off. I accept it if VERIF 5 says so.
- **Flat solves made outside an evaluation.** Their cap is not counted. They are bit-identical to `power_iteration`, and V-13 (a) checks the same maps for fewer than 5000 iterations, so 6.4's "no solve hits its cap" is still covered.

At `500046e` the c764 case fails by a warm-start |Δφ| of 1.0296e-4 against the 1.008e-4 bound. That is F-0286 item 1, which is known and not mine to re-file. The c240 and c560 cases pass.

### 3.3 The P meanings in `power_iteration` and `solve_core`: a note, not a finding

I read every docstring that uses P at `500046e` (unchanged in product code since `bb20f51`):
- The module docstring defines P as the loadings per call.
- In `power_iteration`, P is the number of rows of `kinf` ("batched over rows"). The function is not tied to loadings: `solve_core` passes maps, and the seam passes subsets of rows.
- In `solve_core`, P is "P maps".
- The new private `_solve` and `_cheb_v0` say "(P, n_pos) nodal k-inf of the rows to solve". `rows=` maps those rows to the evaluation's loadings.

Each docstring says what P counts where P is used. None says P is a number of loadings where it is not, so none misleads. I raise no finding.

One small gap is in F-0289 item 5. The new private `_evaluate_loading` and `_cycle` use P without a definition, where their sibling `_exposure_at_target` has one.

## 4. Edge cases and error handling

- **A list `phi0`.** `power_iteration(..., phi0=<list>)` passes E-E09 and then fails with `AttributeError` in the core. v0 failed the same way, so this is not a regression. F-0289 item 3.
- **A scalar `cost` with a (1, 60) `t`.** It is now refused: `cost must have shape (1,); got ()`. E-E07 says (P,), and 4.7 lists no caller that passes `cost` with 2D arrays. A scalar is accepted with 1D input (F-0022 A). I accept this.
- **A float `quarter_row_lengths` entry (7.0).** It is now refused; v0 took `int(r)`. E-L05 says integers where 3.5 says int, and the shipped files hold ints. I accept this.
- **Re-entrancy.** `_cap_count` lives on the instance. The class docstring says one instance must not be used by two threads at once (STAMP 4.4 assumption).

## 5. Security and side effects

- No secrets are present.
- Inputs are read with `json.load` and `np.loadtxt` only.
- `analyze.py` exits before writing anything when the identifiers are mixed.
- `make_problems` adds an instance attribute only, so `Problem`'s fields, `==`, `repr` and pickling are unchanged (tested).
- `import toybwr` reads no data file (`test_import_reads_no_data_file`).

## 6. House standards

- **Docstrings.**
  - Public and new functions have Args, Returns and Raises sections, or the house one-paragraph form.
  - Gaps in private helpers are in F-0289 item 5.
  - `power_iteration` keeps its v0 free-form docstring plus the new paragraph. QA-REVIEW-M4.10 accepted that form, and I accept it again.
- **Comments.**
  - They say why. Examples: the hash comes after the checks because the canonical JSON refuses NaN with a bare `ValueError`; the per-row test runs only at the cap, so a normal solve pays nothing; the stamp goes to standard error, so standard output stays the B0 table.
- **Voice.**
  - The text is plain.
  - The commit messages and K5 agree with the code.
- **"v5" in the lock.**
  - The lock no longer cites "SPEC-TECH-001 v5" as a source.
  - Two history mentions remain, and the generator still cites v5 (F-0289 item 6).

## Findings

- **F-0289** (new; minor overall; routed to the Engineer, with items 1 and 2 for the Test Engineer):
  1. The per-row cap rule and the `rows=` mapping are not pinned by any test. Two mutation checks pass the whole suite (minor).
  2. The metadata check has no failing-case test. `test_running_version_selects_a_baseline_with_matching_metadata` reads `model_version` where the generator puts the identifier in `identifier`, so it will fail at `2.0.0-dev.1` (minor).
  3. E-E09 lets a list `phi0` through to an `AttributeError` (minor).
  4. One E-E05 message gives no location or value (polish).
  5. Docstring gaps in new private code (polish).
  6. "v5" is still named in the lock (history) and cited in the generator (polish).
- **F-0286 items 1 and 2:** known and not re-filed. Item 1 is why STAMP 9 item 1 does not hold yet.

## Proposed glossary entries

- **Hot path:** the code that runs many times inside one evaluation (the solves, the rod search, the depletion loop). Input checks do not belong there.
- **Mutation check:** a deliberate small change to the code in a scratch copy, to see whether a test notices it.
