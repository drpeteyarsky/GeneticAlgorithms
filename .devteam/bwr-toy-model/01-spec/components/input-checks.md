---
id: SPEC-COMP-M4.3-CHECKS
type: component
author_role: architect
milestone: M4.3
version: 1.1
status: in-review
owner: team
inputs: ["D-0020 (the Team Lead's rulings on F-0279 and on the WT-d length, option (b))", "findings/F-0279", "CALC-004 (v1)", "SPEC-TECH-001 (v7.5)", "D-0019 (T-M4.3-2)", "SPEC-TECH-001 (v7.4: 3, 4, 9.2, 9.3, 10, 11.1, 11.2, 11.3, 11.6, 11.6.1)", "SPEC-COMP-M4.10-SPLIT (v1)", "SPEC-COMP-M4.1-LOCK (v1.1)", "CALC-011 (v3.1: recorded outputs of item 1, item 3, Step 7 and S3 step 5)", "log/decisions.md (rows 13, 16)", "repository /home/user/ga at commit 2de313f9 (read only): ssga/bwr_toy.py"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Component note: input checks and their timing (T-M4.3-2)

## 0. Change note

**v1.1 (dispatch D-0020, 2026-12-02).** I wrote in the Team Lead's D-0020 rulings on WT-d and on F-0279. No rule, number, series count or pass rule changes; SPEC-TECH-001 v7.5 carries the same rulings.

| Section | Change | Basis |
|---|---|---|
| 8.1, 8.3, 8.5 | **WT-d holds the judged rows only** (the nine paired configurations and the checks-alone row; 1307 s, 21.8 minutes planned). **The nine information configurations run in a new window, WT-d2, straight after** (422 s, 7.0 minutes planned). The v1 options stay as a record | Team Lead's ruling, option (b) (D-0020); CALC-004 v1 |
| 9 | Item 4 names the chosen plan. New item 5: in the M4.3 checks commit, the rebinding test patches `toybwr.model._power_iteration` | F-0279; Team Lead's ruling (D-0020) |

## 1. What this note is

This note tells the Engineer where each error rule of SPEC-TECH-001 v7.4 section 4 goes in `toybwr`, how a one-dimensional loading is handled (F-0022 A), and how CALC-004 times the checks in windows WT-b and WT-d. It tells the Test Engineer, QA Reviewer and Writer what to check and describe. The rules themselves, with their messages, are in section 4 of the spec; I do not repeat the message texts here except where I fix a detail.

**Terms.**
- **Load-time check:** a check that runs once, when `ToyBWR(path)` reads a data file (rules E-L01 to E-L15).
- **Evaluation-time check:** a check that runs on every call of a public entry point (rules E-E01 to E-E11).
- **Unchecked core:** a private function that does the work of a checked public function without the checks. The public function checks, then calls it. Internal callers call it directly, so valid internal data is not checked twice.
- **Batch of one:** a single loading given as a one-dimensional array, treated exactly as a batch with P = 1 (F-0022 A).
- **Series, k, n_s, q_r, M, SE:** as in SPEC-TECH-001 11.1 rule 2c and 11.6.1: a series is one fresh pair of worker processes; k is the number of series; n_s the pairs per series; q_r the pair-ratio IQR / median used for planning; M the mean of the series medians; SE its standard error.
- **Window:** a timing session in which compared versions run (11.1 rule 2c). WT-b and WT-d are CALC-004's M4 windows.

## 2. The decisions this note carries out

1. **Section 4 of the spec (AC-6):** every rule, placed in code.
2. **F-0022 option A (decision #13):** a one-dimensional loading is a batch of one.
3. **F-0179 option 1 with a floor (Team Lead, D-0010):** CALC-004's judged configurations, which CALC-011 did not measure, borrow q_r from the nearest measured configuration and run at least 3 series (11.1 rule 2b).
4. **Decision #16:** the solve method is v0's on both sides of every CALC-004 window, so the threshold is 1.10 at every judged row (11.2).

## 3. Load-time rules (4.2): where each goes

All checks live in `toybwr/checks.py` (4.1). `ToyBWRInputError(ValueError)` is defined there; `toybwr` exports it and the adapter re-exports it as the same class (9.4). Its `__module__` is `toybwr.checks`.

`ToyBWR.__init__` runs, in this order:

1. `self._data_name = os.path.basename(path)` (used in message contexts).
2. **E-L01:** `open(path)`. A missing or unreadable file keeps Python's `OSError`.
3. **E-L02:** `json.load`. A `json.JSONDecodeError` is re-raised as `ToyBWRInputError` with the 4.2 message, built from the error's `lineno`, `colno` and `msg`.
4. **`checks.check_data(d, self._data_name)`:** rules E-L03 to E-L12, in that order, on the loaded dict, before any derived value is built. So a bad file fails with a message naming the key, not later with a bare `KeyError` or `IndexError`.
5. The derived values, as today.
6. **`self._validate()`:** E-L13, E-L14 and E-L15, which need derived values (`n_pos`, the fuel tables).
7. The M4.4 stamp attributes (SPEC-COMP-M4.4-STAMP 3.2).

| Rule | Function | What I fix |
|---|---|---|
| E-L01 | `__init__` | unchanged (`OSError`) |
| E-L02 | `__init__` | as above |
| E-L03 | `check_data` | sections must be dicts (`inventory` a list); extra top-level keys are ignored |
| E-L04 | `check_data` | required: every key of 3.5 except `about`, `fuel_types.<T>.label`, `reference_pattern`, `control.rank_by` (default `"haling"`) and the geometry pair. The geometry needs either `quarter_row_lengths`, or both `quarter_grid` and `core_radius_nodes` |
| E-L05 | `check_data`, inside each section's rule | **placement:** E-L05 (number type, not bool, finite, integer where 3.5 says int) is applied by each of E-L06 to E-L12 to its own keys, as the first step of that rule. So the effective order is by section. Where an existing message covers the same key and condition, the existing message is used (4.1) |
| E-L06 | `check_data` | the existing `quarter_row_lengths must be positive and non-increasing` keeps its wording. The symmetry test builds the outline from the row lengths (or the legacy circle) and compares `mask` with `mask.T` |
| E-L07 | `check_data` | as 4.2 |
| E-L08 | `check_data` | the existing messages `fuel-type field {k!r} must be finite numbers` and `fuel types need k0 > 0, k_peak > 0 and E_bo >= 0` keep their wording; the new conditions (`b`, `cost_Musd`, `label` type) use the 4.2 pattern |
| E-L09 | `check_data` | as 4.2 |
| E-L10 | `check_data` | the existing `limit {k!r} must be a finite number, got {v!r}` keeps its wording; the new lower bounds use the 4.2 pattern |
| E-L11 | `check_data` | the existing control messages (mode, `rank_by`, the five numeric fields, `max_iter`, `enabled`, `pc`) keep their wording; the new `ceiling_width > 0` in ceiling mode uses the 4.2 pattern |
| E-L12 | `check_data` | the existing `candidate exposures must lie in 0-70 GWd/t` keeps its wording |
| E-L13 | `_validate` | existing, unchanged wording |
| E-L14 | `_validate` | existing, unchanged wording |
| E-L15 | `_validate` | existing, unchanged wording |

Every existing check moves out of `_validate` into `check_data` except E-L13 to E-L15, so no condition is tested twice. Their exception type becomes `ToyBWRInputError`, a `ValueError`, so every caller that catches `ValueError` today still catches them (3.9, OI-4). A missing key that raised `KeyError` before now raises `ToyBWRInputError`; no caller catches `KeyError` alone (OI-4).

## 4. Evaluation-time rules (4.3): where each goes

| Rule | Public entry point | What it does after the check |
|---|---|---|
| E-E01, E-E02 | `ToyBWR.decode(keys)`: `keys = checks.as_keys(keys, self.n_cand, ctx)` returns a float (P, n_cand) array | today's argsort; values outside [0, 1] are allowed (E-E02) |
| E-E03 | `ToyBWR.encode(pattern)` | today's code |
| — | `ToyBWR.reference_keys()` | the existing `the data file has no reference_pattern` keeps its wording; its type becomes `ToyBWRInputError` (a `ValueError`, so 3.3 still holds) |
| E-E04 | `ToyBWR.evaluate_patterns(pat)`: `pat = checks.as_patterns(pat, self.n_pos, self.n_cand, ctx)` returns int (P, n_pos) | calls the unchecked core `self._evaluate_loading(...)` directly, not `evaluate_loading`, because the type and exposure arrays it builds from valid candidate ids are valid by construction |
| E-E05, E-E06, E-E07 | `ToyBWR.evaluate_loading(t, E0, fresh, cost, n_fresh)`: `checks.as_loading(...)` returns the five arrays in batch form (section 5) | calls `self._evaluate_loading(...)`, which holds today's body |
| E-E08 | `solve_core(kinf_map, params, tol)` | then `build_operator` and the unchecked `_power_iteration` |
| E-E09 | `power_iteration(Ainv, kinf, phi0, tol, max_iter, beta)` | then `_power_iteration(...)`, the unchanged arithmetic |
| E-E10 | `build_operator(mask, params)` | today's code. `ToyBWR.__init__` calls the checked function; it runs twice per model build, so the cost does not matter |
| E-E11 | `BWR_PROBLEMS[...].evaluate(X)` | reaches E-E01 through `decode` in the adapter's GA glue; nothing to add |

**The unchecked cores.** `_evaluate_loading` and `_power_iteration` are new private functions in `toybwr/model.py`. `_power_iteration` is today's `power_iteration` body, unchanged. Every internal caller calls it: `solve_core`, the importance solve in `__init__`, and, until the M4.4 seam lands, the five GA-path call sites. So no GA-path solve pays the E-E09 check, which would otherwise run thousands of times per evaluation. Public `power_iteration` keeps its signature, defaults and arithmetic (2.4), and its results are bit-identical to `_power_iteration`'s.

**Context strings (4.1).** A function context names the data file's base name, for example `ToyBWR.decode(keys) [bwr_toy_data.json]`, from `self._data_name`. The base name is the same for both folders (9.2), so a message reads the same through either name.

**The empty batch** (P = 0) is rejected by E-E01, E-E04 and E-E05 with `at least one loading is needed`.

**E-E05, a float type array with whole values,** is accepted and converted to an integer array before use. Today a float index array fails inside numpy; nothing that works today changes.

**Not checked** (4.3, 4.5): values inside the unchecked functions; `m.ctl` changed after construction; results that become unphysical during depletion; and the functions of 4.5, whose docstrings say "no input checks; called on the hot path".

## 5. A one-dimensional loading is a batch of one (F-0022 A)

| Entry point | One-dimensional input accepted | Treated as | Result |
|---|---|---|---|
| `decode(keys)` | `keys` of shape (n_cand,) | (1, n_cand) | (1, n_pos) |
| `evaluate_patterns(pat)` | `pat` of shape (n_pos,) | (1, n_pos) | the result dict with P = 1 |
| `evaluate_loading(t, E0, fresh, cost, n_fresh)` | `t` and `E0` of shape (n_pos,); then `fresh` of shape (n_pos,), and `cost` and `n_fresh` as a scalar or shape (1,) | t, E0, fresh as (1, n_pos); cost, n_fresh as (1,) | the result dict with P = 1 |

- A result is never squeezed: every per-loading key keeps its batch axis, so `r["L_efpd"]` has shape (1,) and `r["rpf_states"]` (1, S+1, n_pos). Code written for batches works on a batch of one with no special case.
- The rule is all or nothing per call: `t` and `E0` are both 1D or both 2D. A 1D `fresh` with a 2D `t` is still the E-E07 shape error, as in the 4.3 example.
- `evaluate_patterns` and `evaluate_loading` already accept 1D input on v0 through `np.atleast_2d`, so this keeps that behaviour and makes it a rule. `decode` does not accept 1D on v0 (it sorts along axis 1); it does from M4.3.
- `encode`, `kinf_hot` and `kinf_cold` take 1D arrays by definition and are unchanged.
- **For the spec.** 4.3's rows for E-E05 and E-E07 say "(P, n_pos)" without the 1D case that E-E01 and E-E04 name. This section is the rule; I will align 4.3's text at the next revision of the spec.

## 6. Command line, exception and data paths (4.1, 4.4, 3.1)

- **Command-line checks (4.4), in `toybwr/cli.py`:** the existing key checks keep their wording, with type `ToyBWRInputError`; so the error line reads `error: ToyBWRInputError: ...` where it read `error: ValueError: ...`. Negative `--random` gives `--random must not be negative`; `--random 0` keeps giving 5 patterns. The two `--reference` rules arrive with the option at M4.4 (SPEC-COMP-M4.4-STAMP 3.4). Exit codes stay 0 and 2.
- **Check for the Test Engineer:** if any of B0's three command-line texts is an error text, the changed type name breaks it. The records I have describe them as table runs. If one is an error text, raise a finding before the commit.
- **`core_data_path(n_assemblies)`** in `toybwr/model.py`: 240, 560 or 764 give the absolute path of that file in `toybwr/data/`; any other value (including a bool or a float) raises `ToyBWRInputError` that lists 240, 560 and 764 (B-4.2). The adapter re-exports it (9.3).

## 7. Tests

- **`toybwr/tests/test_errors.py`** (budget 10 s): every rule of 4.2, 4.3 and 4.4 with its message, one test per rule or a parametrized table. Data-file rules use small edited copies of `bwr_toy_data.json` in a temporary folder. Every message is checked against its 4.2 or 4.3 pattern, and every existing message against its exact old wording.
- **The F-0022 A table of section 5:** each entry point with 1D input gives results equal bit for bit to the same loading as a (1, …) batch, with every per-loading key at P = 1.
- **The 4.7 confirmation, as tests:** the CPGA and RG input shapes ((1, 60) and (P, 60) with fresh exposures of 0.0, repeated (type, exposure) pairs, `fresh` bool), `kinf_hot` with 1D arrays, `Problem.evaluate(X)` with X in [0, 1], and RRG's `ToyBWR(path)` on each shipped file: all accepted. The GA-side ones go in `tests/test_bwr_toy_adapter.py` (10.2), because the model tests block `ssga`.
- **`toybwr/tests/test_data_files.py`** (budget 5 s): every shipped file passes every load rule; every fuel type of every shipped file has a `label` (3.5, 3.10).
- **Unchecked cores:** `power_iteration` and `_power_iteration` give bit-identical results on the same inputs; `evaluate_patterns(pat)` equals `evaluate_loading(...)` on the equivalent inputs bit for bit (TR already asserts this through RG).
- The four existing test files pass unchanged (B-2.3), and the lock passes 19 of 19.

## 8. CALC-004 in M4: windows WT-b and WT-d (11.2)

### 8.1 What each window times

| Window | CALC-004 | Reference (R) | Version under test (C) | What is judged |
|---|---|---|---|---|
| WT-b | v1, T-M4.3-3 | main before hardening (pre-check only) | the team-branch build with the M4.3 checks | the checks-alone row only (8.4), on C alone |
| WT-d | v2, T-M4.4-8 | main before hardening | the hardened 1.0.0 | every judged row of 11.2's table: the paired cost ratio ≤ 1.10 (8.2) and the checks-alone row (8.4). From v1.1 it holds these judged rows only (8.5) |
| WT-d2 (v1.1) | v2, T-M4.4-8 | main before hardening | the hardened 1.0.0 | nothing: the nine information configurations of 8.3, straight after WT-d |

**WT-b times the checks on one version only.** The 10% budget is judged once, on the whole hardening, in WT-d. Timing the paired grid in WT-b as well would double the machine time and judge nothing that WT-d does not judge again. So, as 11.3 "The M4 standing pre-check" allows, WT-b's pre-check runs the M4.3 build as the version under test against main, and the window itself times that build alone.

Both windows follow 11.1: one BLAS thread, fresh worker processes, the export slots and the spawn-order cycle of rule 2c, idle machine, the M4 pre-check in its own short window just before, and the order "judged series first, then information series, then any replacement series".

### 8.2 The judged paired configurations of WT-d: k and n_s by the F-0179 rule

Gap 0.10 everywhere (1.00 to the 1.10 bar). σ_p = 0.0372 and σ_c = 0 (11.6.1 (7)). k ≥ 3. n_s is at least rule 2's own pair count at the configuration, n_rule = max(7, ⌈10 s / R's median⌉) ("option A"). Among the designs that give 2 × SE < 0.10, the least time (11.6.1 (9)).

**Where q_r comes from.** A configuration borrows q_r from the measured CALC-011 configuration with the same core and P where one exists. Otherwise it takes the one on the same core with the nearest R median (11.1 rule 2b). The unmeasured configuration's own R median is CALC-002's one-thread median there; where CALC-002 did not time it, I estimate it by linear interpolation in P between CALC-002's medians on the same core (one cycle), which is its per-loading cost (as 11.2 does for P = 100).

The rule does not say whose R median the *measured* configurations use in this search: CALC-002's, or CALC-011's own. At P = 100 the two readings choose different neighbours on the 560 and 764 cores. I give both, and plan on the larger q_r of the two, so the design covers either reading.

| Entry point, core / P | R median (s) | Borrowed: reading A (CALC-002 medians) | Borrowed: reading B (CALC-011 R means) | q_r used | n_rule | k × n_s | Planned 2 × SE | Planned time, all k series |
|---|---|---|---|---|---|---|---|---|
| `evaluate_patterns` 240 / 75 | 0.1879 | 240/P75/1 (25.0%) | same | 25.0% | 54 | 3 × 54 | 5.64% | 70 s |
| `evaluate_patterns` 240 / 100 | 0.2374 (est.) | 240/P75/1 (25.0%) | 240/P1/8 (23.3%) | 25.0% | 43 | 3 × 43 | 5.93% | 70 s |
| `evaluate_patterns` 560 / 75 | 1.4433 | 560/P75/1 (8.8%) | same | 8.8% | 7 | 3 × 7 | 5.59% | 77 s |
| `evaluate_patterns` 560 / 100 | 1.8385 (est.) | 560/P75/1 (8.8%) | 560/P16/8 (12.3%) | 12.3% | 7 | 3 × 7 | 6.59% | 97 s |
| `evaluate_patterns` 764 / 75 | 2.8366 | 764/P75/1 (6.8%) | same | 6.8% | 7 | 3 × 7 | 5.11% | 147 s |
| `evaluate_patterns` 764 / 100 | 3.6661 (est.) | 764/P75/1 (6.8%) | 764/P16/8 (9.2%) | 9.2% | 7 | 3 × 7 | 5.69% | 189 s |
| `evaluate_population`, 1 cycle, 240 / 75 | 0.1879 | 240/P75/1 (25.0%), the same call | same | 25.0% | 54 | 3 × 54 | 5.64% | 70 s |
| `evaluate_population`, 1 cycle, 560 / 75 | 1.4433 | 560/P75/1 (8.8%), the same call | same | 8.8% | 7 | 3 × 7 | 5.59% | 77 s |
| `evaluate_population`, 1 cycle, 764 / 75 | 2.8366 | 764/P75/1 (6.8%), the same call | same | 6.8% | 7 | 3 × 7 | 5.11% | 147 s |

At gap 0.10 the floor k = 3 with n_s = n_rule is enough everywhere, so the borrowing choice changes the planned 2 × SE, not the design. q_r is the pooled S1-to-S3 value of CALC-011 (largest series, capped at 0.25); for the headline it is S3 step 5's 25.0%.

**Precision for these counts (11.2 asks the component spec to state it).** Under the judged rule, a branch with no real slowdown (true ratio 1.00) reads above 1.10, and so is "unresolved", with probability 1 − Φ(0.10 / SE): from 4.5e-5 (764 / 75) to 1.2e-3 (560 / 100) per configuration, about 0.3% for any of the nine. A clear fail (the whole interval above 1.10) needs a true ratio above about 1.10 + 2 × SE; noise alone cannot give one at these counts.

**CALC-004 recomputes this table in code before it times** (11.1 rule 2b), from CALC-011's recorded outputs and CALC-002's medians, and states which configuration each row borrowed q_r from. If its numbers differ from mine, its numbers hold.

### 8.3 Information configurations, in window WT-d2 (one series each)

From v1.1 these run in their own window, WT-d2, straight after WT-d (8.5).


`evaluate_patterns` at P = 1, 10 and 300 on each core, reported, not judged (11.2). Each runs one series at n_rule pairs: about 23 s each at P = 1 and 10, and 24 s, 86 s and 175 s at P = 300 on the 240, 560 and 764 cores. In all, 422 s.

### 8.4 The checks-alone row (judged, ≤ 2% of the evaluation), with the decode step and the diagnostics

This row is not a paired ratio of two versions. It is the share of one evaluation's time that the checks take, on the version under test.

- **Configurations:** each core at P = 75 and P = 100, with the inputs of 11.2's first row.
- **One series:** one fresh worker process of the version under test, one untimed warm-up of each call, then pairs. In each pair, the worker times one `m.evaluate_patterns(pat)` call and one call of the checks a GA evaluation pays, `checks.as_keys(X, ...)` followed by `checks.as_patterns(pat, ...)` on the same inputs, alternating which of the two goes first. The pair's fraction is f_i = t_checks,i / t_eval,i. A series stops when at least 7 pairs are done and the evaluation calls add up to at least 10 s (rule 2).
- **k = 3 series** per configuration (the floor for a threshold-judged configuration).
- **Judged number:** F = the mean of the series medians of f_i. Its SE is √[((σ_p × F)² + w̄²) / k], with w̄² from the series' own RSE by 11.6.1 (1) and (3), σ_p taken as a relative term. The worker-pair offset that σ_p describes is a speed factor of the process. Both calls of a pair run in the same process, so it largely cancels in f_i; keeping σ_p is cautious.
- **Rule:** pass when F ≤ 0.02; a clear fail when F − 2 × SE > 0.02; otherwise unresolved: rerun once under rule 3, then the Team Lead.
- **Reported, not judged, in the same series:** the decode step (`m.decode(X)` alone) as a share of the evaluation, and, in WT-d, the F-0023 B diagnostics: `m._finish_diagnostics(...)` timed alone (SPEC-COMP-M4.4-STAMP 5) and the number of solves that reached their cap, whose per-row test is the only other added work.
- **Planned time:** 37 s, 37 s, 44 s, 55 s, 83 s and 106 s for 240/75, 240/100, 560/75, 560/100, 764/75 and 764/100: 362 s in all.

### 8.5 Planned window times

| Window | Holds | Planned time |
|---|---|---|
| WT-b | the checks-alone row on the M4.3 build (8.4) | **362 s (6.0 minutes)** |
| WT-d | the nine judged paired configurations (945 s) and the checks-alone row on 1.0.0 (362 s) | **1307 s (21.8 minutes)** |
| WT-d2 (v1.1) | the nine information configurations (422 s), straight after WT-d, with no other computation between | **422 s (7.0 minutes)** |

The pre-check of each window runs in its own short window just before and is not counted (11.3). WT-d2 holds no judged timing, so it has no pre-check of its own.

**The Team Lead's ruling (v1.1, D-0020): option (b) below.** WT-d holds the judged rows only, and the information configurations run in WT-d2. The planned times use CALC-002's medians. WT-b ran in 251 s against its planned 362 s, 69% of plan (CALC-004 v1, Conclusions item 5). So WT-d should come in at about 15 to 18 minutes, inside the 20-minute budget. If it does not, CALC-004 v2 says so; no further ruling is needed.

*The v1 text, kept as a record.* **WT-d's planned time exceeds the 20-minute notebook budget of 11.2.** By about 9 minutes. The judged rows alone (945 s + 362 s = 1307 s, 21.8 minutes) also exceed it. The plan uses CALC-002's medians; CALC-011's session ran v0 10% to 20% faster, so the real time may be about 15% lower, still above 20 minutes. As the assignment asks, I say so here; the Team Lead decides before WT-d. Options I see, with their planned times:
- (a) Run WT-d as planned: 28.8 minutes.
- (b) Move the nine information configurations to a separate window after WT-d. Each information series is paired inside itself, so it can run in its own window (11.1 rule 5): WT-d 21.8 minutes, plus 7.0 minutes later.
- (c) As (b), and judge the checks-alone row in WT-d at P = 75 only (P = 100 then information): WT-d 18.5 minutes.

The order rule inside a window already protects the judged readings if a window is cut short: judged series run first.

**Assumptions in these times.** Per series: 1.5 s for two process starts and model builds; each pair takes R + C with C at the 1.10 budget; two warm-up calls. In the checks-alone row the extra calls (checks, decode, diagnostics) add about 5% to each pair. `evaluate_patterns` takes CALC-002's `evaluate_population` median at the same core and P, as 11.2's own budget does; the decode and GA overhead make this a slight over-estimate. These are planning estimates, not measurements. The code that gives every number of section 8 is in the appendix.

## 9. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. Every rule of section 4 is in place as sections 3, 4 and 6 say, and `test_errors.py` covers each one with its message.
2. Section 5's table holds, and its tests pass.
3. The 4.7 confirmation tests pass; the four existing test files pass unchanged; the lock passes 19 of 19, and the B0 bit-identity check of M3.5 still gives 200 of 200 arrays.
4. CALC-004 v1 (WT-b) passes the checks-alone row at every configuration, after its own recomputation of the counts of 8.2 and 8.4. WT-d runs on the plan the Team Lead chose under 8.5 (option (b), D-0020): the judged rows in WT-d, then the information configurations in WT-d2.
5. **The rebinding test follows the unchecked core (v1.1, F-0279).** In the M4.3 checks commit, `tests/test_bwr_toy_adapter.py::test_rebinding_through_adapter_does_not_reach_model` patches `toybwr.model._power_iteration`, the name the model calls after section 4, instead of `toybwr.model.power_iteration`. It keeps its two assertions. Until it changes, it fails, and `python -m pytest tests` does not pass (SPEC-TECH-001 9.5). At M4.4 it changes again (SPEC-COMP-M4.4-STAMP 9).

## 10. Riskiest assumption

That the checks catch every bad input of section 4 while costing at most 2% of an evaluation, and reject no input that an existing caller passes. The first part is tested by `test_errors.py` and the checks-alone row of WT-b; the second by the 4.7 tests and the four existing test files.

## 11. For the Writer

- User guide: the error classes (`ToyBWRInputError`, a `ValueError`; `OSError` for a missing file), the message pattern `<context>: <what> must be <rule>; got <value>`, and the hint for exposures given in MWd/t.
- User guide: a single loading may be passed as a one-dimensional array; results keep a batch axis of length 1.
- User guide: `core_data_path(240 | 560 | 764)`.
- Manual: the list of unchecked functions (4.5) and why they are unchecked.

## 12. Proposed glossary entries

- **Load-time check:** a check that runs once when a data file is read.
- **Evaluation-time check:** a check that runs on each call of a public function.
- **Unchecked core:** the private function that does a public function's work without its input checks, for callers whose inputs are valid by construction.
- **Batch of one:** a single loading given as a one-dimensional array and treated as a batch with one row.
- **Checks-alone share:** the time of the input checks as a fraction of the time of one evaluation.

## Appendix: the planning calculation of section 8

This is the code that gives every number of section 8 (Python 3, standard library only). Its inputs are CALC-002 v2's one-thread medians as CALC-011 item 3 prints them, and CALC-011's pooled planning inputs (Step 7 table; S3 step 5 for q_r of the five S3 configurations). Running it prints the tables of 8.2 to 8.5.

```python
import math

SIG_P, SIG_C, FIXED, C_OVER_R, K_FLOOR = 0.0372, 0.0, 1.5, 1.10, 3
C2 = {(240,1,1):.0270,(240,1,16):.0536,(240,1,64):.1465,(240,1,75):.1879,(240,1,256):.5461,
      (240,8,1):.3020,(240,8,16):.4519,(240,8,64):1.0812,(240,8,75):1.3147,(240,8,256):3.7868,
      (560,1,1):.0909,(560,1,16):.4008,(560,1,64):1.2978,(560,1,75):1.4433,(560,1,256):4.3046,
      (560,8,1):.8880,(560,8,16):2.8925,
      (764,1,1):.1353,(764,1,16):.6387,(764,1,64):2.3921,(764,1,75):2.8366,(764,1,256):8.8421,
      (764,8,1):1.1132,(764,8,16):5.3272}
C11_R = {(240,1,1):.032,(240,1,16):.068,(240,1,64):.148,(240,1,75):.159,(240,1,256):.438,
         (560,1,1):.099,(560,1,16):.296,(560,1,64):.996,(560,1,75):1.178,(560,1,256):3.506,
         (764,1,1):.148,(764,1,16):.574,(764,1,64):1.947,(764,1,75):2.285,(764,1,256):6.929,
         (240,8,1):.228,(240,8,16):.485,(240,8,64):1.041,(240,8,75):1.236,(240,8,256):3.217,
         (560,8,1):.799,(560,8,16):2.295,(764,8,1):1.201,(764,8,16):4.288}
Q = {(240,1,1):.203,(240,1,16):.25,(240,1,64):.19,(240,1,75):.25,(240,1,256):.214,
     (560,1,1):.25,(560,1,16):.239,(560,1,64):.161,(560,1,75):.088,(560,1,256):.042,
     (764,1,1):.164,(764,1,16):.164,(764,1,64):.105,(764,1,75):.068,(764,1,256):.068,
     (240,8,1):.233,(240,8,16):.139,(240,8,64):.094,(240,8,75):.126,(240,8,256):.107,
     (560,8,1):.117,(560,8,16):.123,(764,8,1):.155,(764,8,16):.092}

def r_est(core, P):
    if (core, 1, P) in C2:
        return C2[(core, 1, P)]
    pts = sorted(p for (c, y, p) in C2 if c == core and y == 1)
    lo = max([p for p in pts if p < P], default=None)
    hi = min([p for p in pts if p > P], default=None)
    if hi is None:
        lo, hi = pts[-2], pts[-1]
    a, b = C2[(core, 1, lo)], C2[(core, 1, hi)]
    return a + (b - a) * (P - lo) / (hi - lo)

def nearest(core, R, table):
    return min((k for k in table if k[0] == core), key=lambda k: abs(table[k] - R))

def design(q, g, n_rule, pair_s, overhead):
    a2, lim, best = (0.93 * q) ** 2, g * g / 4 - SIG_C ** 2, None
    for k in range(K_FLOOR, 200):
        room = k * lim - SIG_P ** 2
        if room <= 0:
            continue
        n = max(n_rule, math.floor(a2 / room) + 1)
        se = math.sqrt(SIG_C ** 2 + (SIG_P ** 2 + a2 / n) / k)
        t = k * (overhead + n * pair_s)
        if best is None or t < best[3] - 1e-9:
            best = (k, n, 2 * se, t)
    return best

judged = 0.0
for entry, core, P in [("patterns", c, p) for c in (240, 560, 764) for p in (75, 100)] + \
                      [("population", c, 75) for c in (240, 560, 764)]:
    R = r_est(core, P)
    a = b = (core, 1, P) if (core, 1, P) in Q else None
    if a is None:
        a, b = nearest(core, R, C2), nearest(core, R, C11_R)
    q = max(Q[a], Q[b])
    n_rule = max(7, math.ceil(10 / R))
    pair = R * (1 + C_OVER_R)
    k, n, two_se, t = design(q, 0.10, n_rule, pair, FIXED + pair)
    judged += t
    print(entry, core, P, round(R, 4), a, b, q, n_rule, f"{k} x {n}", f"{100*two_se:.2f}%", round(t),
          f"P(unresolved | 1.00) {0.5 * math.erfc(0.10 / (two_se / 2) / math.sqrt(2)):.1e}")
info = sum(FIXED + (R := r_est(c, P)) * 2.1 * (1 + max(7, math.ceil(10 / R)))
           for c in (240, 560, 764) for P in (1, 10, 300))
chk = sum(3 * (FIXED + (R := r_est(c, P) * C_OVER_R) + max(7, math.ceil(10 / R)) * R * 1.05)
          for c in (240, 560, 764) for P in (75, 100))
print(f"judged {judged:.0f} s, information {info:.0f} s, checks-alone {chk:.0f} s")
print(f"WT-b {chk:.0f} s; WT-d {judged + info + chk:.0f} s (v1, all rows)")
print(f"v1.1: WT-d {judged + chk:.0f} s ({(judged + chk) / 60:.1f} min), WT-d2 {info:.0f} s ({info / 60:.1f} min)")
```
