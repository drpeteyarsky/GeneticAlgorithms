---
id: BUILD-T-M4.3-12
type: build-note
author_role: engineer
milestone: M4.3
version: 1
status: draft
owner: team
inputs: [D-0019, SPEC-COMP-M4.3-CHECKS v1, "SPEC-TECH-001 (v7.4: 4, 11.1, 11.2, 11.3)", "toybwr-hardening at 7038417"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---

# Build note T-M4.3-12 (and T-M4.3-3): prototype checks build, standing pre-check, window WT-b

## Build

- **Export:** `build/prototypes/solver/ck/` = `git archive` of `toybwr-hardening` at `7038417` + `build/prototypes/solver/ck-M4.3.patch` (785 lines; applying it to a fresh archive reproduces `ck/` exactly).
- **Slots:** `slot-a/ck`, `slot-b/ck`, made with `timing_worker.py slots`; hash list `slot-hashes-T-M4.3-12.tsv`, 701 files, 0 mismatches. Tree digest `cccf9355…bf055b` in source and both slots. `slot-a/v0`, `slot-b/v0` (from D-0011) match `v0/` (digest `9ae9360f…`).
- **Files changed:**
  - `toybwr/checks.py` (new): `ToyBWRInputError(ValueError)`; `check_data` (E-L03 to E-L12, existing wording kept where note 3 says so); `as_keys` (E-E01, E-E02), `as_patterns` (E-E04), `as_loading` (E-E05 to E-E07, 1D input as a batch of one); `check_power_iteration` (E-E09), `check_build_operator` (E-E10), `check_solve_core` (E-E08).
  - `toybwr/model.py`: `core_data_path`; `__init__` sets `_data_name`, re-raises a JSON error as E-L02 and calls `check_data`; `_validate` raises `ToyBWRInputError`; `decode`, `encode` (E-E03), `evaluate_patterns` and `evaluate_loading` check, then call the unchecked core `_evaluate_loading`; public `power_iteration` checks, then calls `_power_iteration` (the unchanged body), which every internal caller uses; `build_operator` and `solve_core` check.
  - `toybwr/__init__.py`: exports `ToyBWRInputError`, `core_data_path`. `ssga/bwr_toy.py`: re-exports both.
- **Not in the prototype** (not on the timed path): the existing checks are not removed from `_validate`, so some load conditions are tested twice; the command-line changes of note 6 (type name, `--random`) are not made.

## Checks of the build

| Check | Result |
|---|---|
| `build/prototypes/solver/ck-M4.3-check.py` (29 checks: sample of E-E and E-L rules with messages, F-0022 A batch of one bit for bit, `power_iteration` equals `_power_iteration`, shipped files load) | all pass; log `ck-M4.3-check.log` |
| `python -m pytest toybwr/tests` on `ck/` | 92 passed, 6 skipped |
| `python -m pytest tests` on `ck/` (includes the lock, 19 of 19) | 143 passed, 6 skipped, 1 failed: `test_rebinding_through_adapter_does_not_reach_model` (F-0279) |

## Window

- `_runs/WINDOW-OPEN` created 00:42:25 UTC; 1-minute load 0.19 at 00:43:25 (below 0.3); removed 00:47:48 at the end of WT-b. Log: `build/prototypes/solver/wtb-T-M4.3-12/window.log`.
- **Pre-check** 00:43:25 to 00:43:37 UTC, raw `wtb-T-M4.3-12/precheck.jsonl`: t_ref (v0) 0.14646 s, t_test (ck) 0.14561 s, **ratio 1.006, pass** (bar 0.80). No slow process.
- **WT-b** 00:43:37 to 00:47:48 UTC (planned 362 s, took 251 s), raw `wtb-T-M4.3-12/wtb.jsonl`: 18 planned series + 1 replacement (240 / P = 75 series 3, IQR / median 0.253; replacement 0.160).
- Driver: `build/prototypes/solver/wtb_run.py`; runner `wtb-T-M4.3-12/run_window.sh`.

## Result (CALC-004 v1, `build/calcs/CALC-004-timing-overhead.ipynb`)

Checks-alone share F of one `evaluate_patterns` call, k = 3, rule F ≤ 2%:

| Core | P = 75 | P = 100 |
|---|---|---|
| 240 | 0.0515% [0.0489, 0.0541], pass | 0.0460% [0.0436, 0.0483], pass |
| 560 | 0.0147% [0.0137, 0.0158], pass | 0.0140% [0.0130, 0.0150], pass |
| 764 | 0.0090% [0.0084, 0.0096], pass | 0.0087% [0.0081, 0.0092], pass |

R5 holds at every core and P. The notebook was rerun from a clean start with `jupyter nbconvert --execute`; results as above.

## Findings

- F-0279 (minor, routed to the Architect): the rebinding test of 9.5 fails once internal solves call `_power_iteration` (and later the seam).
