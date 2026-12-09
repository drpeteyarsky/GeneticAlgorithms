---
id: TEST-PLAN-MC02
type: test-plan
author_role: test-engineer
milestone: MC-02 (release 2.2.0)
version: 1.1
status: in-review
owner: team
inputs: ["D-0050 (T-MC02-4a)", "D-0051 (T-MC02-4a)", "D-0052 (T-MC02-4a)", "D-0053 (T-MC02-4a)", "SPEC-BEH-001 v5.9 (B-1.5, B-8.4, B-8.5, B-9.12, B-13.2, B-13.6, B-13.8, B-14.1 to B-14.9)", "SPEC-COMP-MC02-LOADINGS v1.1", "SPEC-COMP-MC02-EXTRAP v1.1", "build/notes/T-MC02-3.md", "TEST-PLAN-MC01 v1.3 (format)", "TEST-RESULTS-2.1.0 v1.4 (format)", "v1.1: D-0050, D-0051 and D-0054 (T-MC02-4b)", "SPEC-COMP-MC02-EXTRAP v1.2 (3.5, 4)", "repository at 433a6d5 (commit D, docs)"]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---

# Test plan MC02: assembly loadings and the uncapped cycle length (release 2.2.0)

## 1. Scope and how I run it

This plan covers the 2.2.0 regression scope of task T-MC02-4a: the suites, the lock, proofs 1 and 2 repeated with my own scripts, selection identity, black-box rows for both features, the command line, the D-0051 guard, and the callers of the changed functions. D-0050 refers to "MC-02 v2, regression scope items 1 to 5". The cycle plan is not among my inputs, so I took the scope from the task texts of D-0050 to D-0053.

**Commits** (branch `claude/project-thread-xhmbvl`):

| Name | Commit | What it is |
|---|---|---|
| R | `b1a28ca` | the 2.1.0 reference |
| L | `51388a4` | loadings, `2.2.0-dev.1` |
| X | `56387cb` | uncapped extrapolation, `2.2.0` |
| K | `0aa00f4` | `_2.2.0` lock pair and the permanent test |
| M | `576c314` | **the code head**: K plus a comment in `toybwr/checks.py` |

The branch head `dbd59c3` adds only listings under `docs/`.

**Method.**
- Each commit is a `git worktree` under `/tmp/mc02-<name>`, removed after the run.
- I use one BLAS thread: `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS` and `MKL_NUM_THREADS` set to 1.
- My scripts are in `tests/mc02/` and are not committed. Logs are in `tests/results-MC02/`.
- I write every expected value from the spec, not from the code:
  - the loading formula from LOADINGS 3.2 (`blackbox.py`, `my_loadings`);
  - the R4 rule, the capped set and the two keys from EXTRAP 3.2, 3.3 and 3.5 (`extrap_rule.py`).

**Gate stops at L and X are by design (D-0052; LOADINGS v1.1 3.6, F-0791).** At L and X, these stop with the lock's rule-5 message, because there is no baseline for the running version:
- `toybwr/tests/test_version.py`, through its import of `test_regression`;
- the adapter's CLI-equivalence tests in `tests/test_bwr_toy_adapter.py`;
- `test_regression.py`, `test_cli.py`, `tests/test_bwr_toy_regression.py` and `tests/test_toybwr_suite.py`;
- T-16 at X.

They pass from K on. The suites at the code head M must pass in full (MC2-R1a, MC2-R1b). MC2-L4 checks the stops.

**Ranking rows (D-0053).** The ranking rows are the D-0051 guard rows (MC2-G1, MC2-G2), read from CALC-021 (c) as the build note gives it and rerun by my own script. Row MC2-BX5, "random keys under `"all"` give distinct, finite lengths", is a behaviour row. It is not a ranking claim.

**F-0636.** The build note has no section T-MC02-3b, so T-MC02-3b did not run. No F-0636 row is in this plan (D-0050 item 4).

## 2. Suites, lock and code head

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-R1a toybwr suite at M | B-2.3, B-14.8; build note "How to run it" | auto | in the M worktree: `python -m pytest -v -rs -p no:cacheprovider toybwr/tests` | 555 passed, 10 skipped, 0 failed; each skip is one of the build note's 10 by-design skips |
| MC2-R1b GA-side suite at M | B-2.3, B-14.8 | auto | `python -m pytest -v -rs -p no:cacheprovider tests` | 276 passed, 1 skipped, 0 failed |
| MC2-R1c clean checkout | D-0050 item 2 | auto | `git status --porcelain` in M before and after both suites | empty both times |
| MC2-L1 the lock against `_2.2.0` | B-14.8; EXTRAP 3.7; LD-10; X-1 | auto | from the R1a and R1b logs: `test_regression.py`, `tests/test_bwr_toy_regression.py`, `test_cli.py::test_random_table_equals_version_baseline`, `test_cli_baseline_follows_running_version`; `test_regression.TAG` | the lock module's tag is `2.2.0`; every case and CLI test passes, except the two GA-glue cases that skip by design on the model side and pass on the GA side |
| MC2-L2 the stored lock pair reproduces | EXTRAP 3.7 (K "generated from a clean checkout of X"); B-14.8 | auto | `tests/make_bwr_regression_baseline.py --tag 2.2.0 --commit <hash> --decision <stored text>` in the clean X and M worktrees; `proofs.py same <stored> <fresh>` | 236 of 236 arrays byte-identical; case records and CLI texts equal; metadata differs only in `date_utc`, `platform` and (M) `commit` |
| MC2-L3 what the code head changes | build note commit table; EXTRAP 3.6 "No `ssga` file changes" | auto | `git diff 0aa00f4 576c314 -- toybwr ssga tests`; `git diff --stat b1a28ca 576c314 -- 'ssga/*.py'`; `git diff --stat 576c314 dbd59c3 -- . ':!docs'` | K to M: two comment lines in `toybwr/checks.py` only; no `ssga/*.py` change since b1a28ca; `dbd59c3` changes nothing outside `docs/` |
| MC2-L4 the stops by design at L and X | LOADINGS v1.1 3.6 gate 1 (F-0791); D-0052 | auto | both suites at L and at X with `-q -rfE --continue-on-collection-errors`; every failure and error section searched for `no regression baseline` | L: toybwr 25 failed, 1 error, 497 passed, 8 skipped; GA side 9 failed, 19 errors. X: toybwr 26 failed, 1 error, 509 passed, 8 skipped. Every failure and error carries the rule-5 text |

## 3. Proofs and selection identity (repeated independently)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-P1 proof 1 | LOADINGS v1.1 3.6 (proof 1), 3.7; B-14.6; LD-10 | auto | candidate `_2.2.0` generated in the clean L worktree (`--tag 2.2.0 --commit 51388a4…`); `proofs.py p1 <b1a28ca _2.1.0> <candidate>` | the same 218 array names; every array byte-identical; case records equal; CLI texts equal; only metadata differs (commit, data files, date, decision, identifier, model version, platform) |
| MC2-P2 proof 2 | EXTRAP v1.1 6.2 items (1) to (5), 3.3; B-14.7, B-14.8 | auto | candidate generated in the clean X worktree; `proofs.py p2 <_2.1.0> <L candidate> <X candidate> 2.5 1.0 0.008 39.130434782608695` | against both 2.1.0 and the L candidate: (1) every array other than `L_efpd` byte-identical; (2) the rows that moved = the capped set of 3.3 from the stored `keff` = the rows with 2.1.0 `L_efpd` equal to the old cap: c560_base row 0, c764_base rows 0 and 1, nothing else; (3) moved values equal R4 × EFPD per GWd/t bit for bit, and are finite and above the cap; on every non-capped "end" row, the 2.1.0 line and R4 recomputed give the stored value bit for bit; (4) the two new keys are only in X and equal their definitions; (5) CLI texts differ only in the 764 row 4, `L_EFPD` column, 880.4 to 890.5 |
| MC2-P3a selection identity, L against b1a28ca | LOADINGS 3.6 (proof 1), LD-11; B-14.6 | auto | `dump_selection.py` in R and in L, each in its own process; `compare_selection.py identical`. Problems on 240, 560 and 764: the default problem (reference keys and 20 seeded random keys), `["A", "B"]`, `["E45G4"]` (library only) and `"all"` (20 seeded random keys each) | every array byte-identical; only the identifier differs |
| MC2-P3b selection identity, X against L | EXTRAP 6.2 (selection identity at X); X-2 | auto | the same dumps at L and X; `compare_selection.py extrap` | every array other than `L_efpd` byte-identical. `L_efpd` moves exactly on the capped set of 3.3 (S = 7 or 11 per problem), to the R4 value bit for bit, never below the old cap. The two new keys are present and match their definitions |
| MC2-P3c selection identity, M against X | build note (M is comment only) | auto | the same dumps at X and M; `compare_selection.py identical` | every array byte-identical |

## 4. One row per new or changed B-item (SPEC-BEH-001 v5.9)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-B1 | B-1.5 (sentence added), B-14.7 (flag and distance) | auto | MC2-BX1 to MC2-BX3, MC2-BX6; X-6 to X-8 in the suite | every result has `L_extrapolated` and `L_extrap_efpd` per loading |
| MC2-B2 | B-8.4 (e), B-8.5 (sentence added) | auto | MC2-P2, MC2-L1, MC2-L2 | the change has its own version (2.2.0), its own baseline (`_2.2.0`) and a proof that only capped cycle lengths moved |
| MC2-B3 | B-9.12, B-13.8 item 4, B-14.3 | auto | MC2-BL4 | incomplete or mismatched loadings stop with one B-9.1 message naming the type and key |
| MC2-B4 | B-13.2 (sentence replaced), B-14.2 | auto | MC2-BL3 | A 5.0 wt% (8 rods), B 3.75 wt% (5 rods); labels, curves and costs unchanged |
| MC2-B5 | B-13.6 (two sentences replaced) | auto | MC2-BX5; MC2-P3b (`"all"` and `["E45G4"]` at S = 11) | under `"all"`, lengths are extrapolated, flagged and differ from loading to loading; `["A", "B"]` and the default problem keep 7 steps |
| MC2-B6 | B-14.1 | auto | MC2-BL1, MC2-BL2 | 42 types × 2 loadings in each file, on the stated basis, recomputable from the formulas |
| MC2-B7 | B-14.4 | auto | MC2-BL5 | a 2.1.0 file loads, gives the same results, and `fuel_loadings` on it raises E-E14 |
| MC2-B8 | B-14.5 | auto | MC2-BL6, MC2-BL7; MC2-C1 (no new CLI option) | the method as LOADINGS 3.5 states |
| MC2-B9 | B-14.6 | auto | MC2-P1, MC2-P3a; `test_isolation.py` in R1a | no number moves from the loadings; the model imports nothing from an optimizer |
| MC2-B10 | B-14.7 | auto | MC2-P2, MC2-P3b, MC2-BX1 to MC2-BX5, MC2-C2 | as the item states; `shortfall` unchanged (P2 (1)) |
| MC2-B11 | B-14.8 | auto | MC2-R1a, MC2-L1, MC2-L2, MC2-P2 | version 2.2.0, minor; own baseline; the lock keeps showing it |
| MC2-B12 | B-14.9 (documentation) | auto and manual | *(v1.1)* run in T-MC02-4b at commit D: rows MC2-D1 to MC2-D9 (section 10) | as section 10 |

## 5. Test hooks of both notes, and the rewritten cap tests

"Suite" means the named test exists in the R1a or R1b log and passes at M. "TE" is my own check.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-H-LD1 | LOADINGS 8 LD-1 | auto | suite `test_ld1_keys_and_block_present`; TE MC2-BL1 | pass |
| MC2-H-LD2 | LD-2 | auto | suite `test_ld2_formula_hand_check`, `test_ld2_values_follow_the_formulas`; TE MC2-BL2 | pass |
| MC2-H-LD3 | LD-3 | auto | suite `test_ld3_a_and_b_state_their_gd2o3`; TE MC2-BL3 | pass |
| MC2-H-LD4 | LD-4 | auto | suite `test_ld4_e_l19`, `test_ld4_e_l19_a_on_a_2_1_0_file`; TE MC2-BL4g to BL4p | pass |
| MC2-H-LD5 | LD-5 | auto | suite `test_ld5_e_l20`, `test_ld5_values_moved_by_4e_7_pass`; TE MC2-BL4a to BL4f | pass |
| MC2-H-LD6 | LD-6 | auto | suite `test_ld6_2_1_0_file_loads_without_loadings`; TE MC2-BL5 | pass |
| MC2-H-LD7 | LD-7 | auto | suite `test_t15_2_0_0_file_still_loads` | pass |
| MC2-H-LD8 | LD-8 | auto | suite `test_ld8_all_types_whatever_the_choice`, `test_ld8_lists_duplicates_and_copies`; TE MC2-BL6 | pass |
| MC2-H-LD9 | LD-9 | auto | suite `test_ld9_e_e13`; TE MC2-BL6 (E-E13) | pass |
| MC2-H-LD10 | LD-10 | auto | MC2-P1; suite lock (MC2-L1) | pass |
| MC2-H-LD11 | LD-11 | auto | MC2-P3a | pass |
| MC2-H-LD12 | LD-12 | auto | suite `tests/test_bwr_toy_data_copies.py`; TE MC2-BL1 (copies byte-identical) | pass |
| MC2-H-LD13 | LD-13 | auto | suite `tests/test_bwr_toy_loadings.py::test_ld13_same_method_through_the_adapter`; TE MC2-BL7 | pass |
| MC2-H-X1 | EXTRAP 10 X-1 | auto | suite `test_extrapolation.py::test_x12_2_2_0_against_2_1_0` (6.4); MC2-P2 | pass |
| MC2-H-X2 | X-2 | auto | MC2-P3b | pass |
| MC2-H-X3 | X-3 | auto | suite `test_x3_two_segment_rule`, `test_x3_below_the_cap_is_the_2_1_0_line`; TE MC2-BX4 | pass |
| MC2-H-X4 | X-4 | auto | suite `test_x4_never_below_the_old_cap[240, 560, 764]`; MC2-P2 (3), MC2-P3b | pass |
| MC2-H-X5 | X-5 | auto | suite `test_x5_continuity`; TE MC2-BX4 (a = LRM slope; monotone in k_last) | pass |
| MC2-H-X6, X7 | X-6, X-7 | auto | suite `test_x6_x7_flag_and_distance[240, 560, 764]`; MC2-P2 (4), MC2-P3b | pass |
| MC2-H-X8 | X-8 | auto | suite `test_x8_dtype_and_shape`; TE MC2-BX6 | pass |
| MC2-H-X9 | X-9 | auto | suite `test_x9_shortfall_and_other_rows_unchanged[240, 560, 764]`; MC2-P2 (1) (`shortfall` byte-identical) | pass |
| MC2-H-X10 | X-10 (T-12b′, T-23′) | auto | see MC2-T1, MC2-T2 | pass |
| MC2-H-X11 | X-11 | auto | suite `test_x11_cli_text_moves_only_in_capped_lengths`; MC2-P2 (5), MC2-C2 | pass |
| MC2-H-X12 | X-12 (6.4) | auto | suite `test_x12_2_2_0_against_2_1_0` | pass |
| MC2-T1 T-12b′ rewritten | EXTRAP 7 (v1.1, F-0792) | auto | suite `test_fuel_library.py::test_t12b_physics_on_all_with_the_longer_window[240, 560, 764]` | pass at M |
| MC2-T2 T-23′ rewritten | EXTRAP 7 | auto | suite `test_t23_cap_value`; TE MC2-BX5 on all three cores with 100 keys | pass; TE: finite, ≥ 1271.74, all flagged, distance > 0, at least 90 distinct values of 100 |
| MC2-T3 T-16 rewritten | EXTRAP 7 | auto | suite `test_t16_cli_without_option_matches_baseline` (and the other `test_t16_*`) | pass from K; stops at X (MC2-L4) |
| MC2-T4 key set | EXTRAP 7 | auto | suite `test_cycle.py::test_diagnostics_cost_nothing_else` | pass |
| MC2-T5 B-8.2 ceiling of the new keys | EXTRAP 5 item 2 | auto | suite `test_batch_dependence.py::test_in_batch_within_b82_ceiling[built, reversed]` | pass |
| MC2-T6 lock readers | EXTRAP 7 last two rows | auto | suite `test_cli.py::test_random_table_equals_version_baseline[...764]`, `test_regression.py::test_case_bit_identical[c560_base, c764_base]`, `::test_cli_text_bit_identical[c764]`, `tests/test_bwr_toy_regression.py`, `tests/test_bwr_toy_adapter.py::test_cli_equivalence[*]` | pass at M; stop at L and X (MC2-L4) |
| MC2-T7 CALC-021 (c) guard (D-0051) | EXTRAP v1.1 3.4 guard, 8 (c) | auto | see MC2-G1 | pass |

## 6. Black-box rows (my scripts, run at M)

`python -I tests/mc02/blackbox.py /tmp/mc02-M /tmp/mc02-R sel-L.npz sel-M.npz`. Messages are compared as the end of `str(error)`, after the file-name context, and must be exact. The error must be a `ToyBWRInputError` and a `ValueError`.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-BL1 data keys and block | LOADINGS 3.1, 3.2; B-14.1 | auto | the three shipped files | `loading_basis` = `{"active_height_m": 3.81, "n_fuel_rods": 92}` right after `fuel_types`; `assembly_mass_tHM` 0.18; 42 types; both keys present, floats ≥ 0, at most 6 decimals, right after `n_gd_rods`; the three files hold the same 42 records; `toybwr/data` and `ssga/data` byte-identical |
| MC2-BL2 values | LOADINGS 3.2 formulas 1 to 6, the 3.2 table; B-14.1 | auto | my own formula | every stored value = `round(formula, 6)`; worst unrounded difference ≤ 5e-7; the literals A, B, E45G0, E45G4, E49G8 as in the 3.2 table |
| MC2-BL3 A and B | LOADINGS 3.3; B-13.2, B-14.2 | auto | against the 2.1.0 file of R | A 5.0 wt% / 8 rods, B 3.75 / 5; every other key of A and B equal to 2.1.0; 2.1.0 had null |
| MC2-BL4 data-file edits | LOADINGS 3.4 (E-L19, E-L20); B-14.3, B-13.8 item 4 | auto | copies of the 240 file, edited: (a) B enrichment 3.6 → 3.601; (b) B wt% 3.75 → 3.751; (c) A rod count 8 → 7; (d) height 3.811; (e) stored A Gd2O3 0.24531 (the 3.4 example); (f) E45G4 Gd2O3 + 4e-7; (g) drop key A `gd2o3_kg_per_m`; (h) drop the block, keep the loadings; (i) block as a list; (j) drop `n_fuel_rods`; (k) height 0; (l) rods 92.5; (m) A wt% null; (n) `n_fuel_rods` 10; (o) A U-235 null; (p) A U-235 −1.0 | (a) to (e): the E-L20 message with my recomputed value; (f) loads; (g) to (p): the E-L19 message of 3.4 for that case, exact. For (n), the first type in sorted order with more than 10 rods is E42G2 |
| MC2-BL5 a 2.1.0 file | LOADINGS 3.4 last paragraph; B-14.4, B-9.12; LD-6 | auto | the 240, 560 and 764 files of b1a28ca, built at M | all load; the identifier ends `.local`; `fuel_loadings()` raises E-E14 exactly; on the reference and 20 random loadings the 2.1.0 file and the shipped file give byte-identical results |
| MC2-BL6 `fuel_loadings` | LOADINGS 3.5 (E-E13); B-14.5; LD-8, LD-9 | auto | no argument on the default problem, `["E45G4"]`, `"all"` (240) and the 764 default; `["E45G4", "A"]`; `("B", "B")`; `[]`; a changed result; the unknown name `["A", "E45G9"]`; `"E45G4"`; `3`; `[3]` | 42 sorted names, Python floats equal to the file, in the order `u235_kg_per_m`, `gd2o3_kg_per_m`; a list gives those names sorted; a duplicate gives one entry; `[]` gives `{}`; changing a result changes nothing; the four E-E13 messages exactly, the unknown-name one with the full sorted list of 42 names |
| MC2-BL7 through `ssga` | LD-13 | auto | `ssga.bwr_toy.ToyBWR` | it is `toybwr.ToyBWR`; `fuel_loadings(["B"])` works through it |
| MC2-BX1 below the last state | EXTRAP 3.5; B-14.7 | auto | per core, the first "mid" row of the default problem and of `["A", "B"]` (dumps at L and M) | `L_efpd` equal to L's, flag False, distance 0.0 |
| MC2-BX2 extrapolated, below the old cap | EXTRAP 3.2 property 1, 3.5 | auto | per core, the first "end" row that is not capped | `L_efpd` equal to L's, flag True, 0 ≤ distance < 2 steps |
| MC2-BX3 at the old cap | EXTRAP 3.2, 3.5; B-14.7 | auto | per core, the first capped row (from `["A", "B"]` on 240, which has none in its default sample) | L `L_efpd` = 880.43; M above it and finite; flag True; distance > 2 steps. Also: how many capped rows used the LRM fallback (a < 0.008) |
| MC2-BX4 the fallback slope, synthetic | EXTRAP 3.1, 3.2; X-3, X-5 (the spec names how to build the case: synthetic `keff` rows) | auto | `ToyBWR._cycle_length(keff)` (the internal interface EXTRAP 3.1 names), 240 file, S = 7, on five built rows: a = 0.02 ≥ LRM; a = 0.002 < LRM; k_cap = k_target; a rising last step; a = LRM slope; then 20 rows of rising k_last at a = 0.002 | Ex + d; Ex + 2dE + (k_cap − kt)/0.008; exactly Ex + 2dE; finite and ≥ the old cap; Ex + d; L strictly increasing with k_last |
| MC2-BX5 `"all"`: distinct, finite lengths | B-13.6, B-14.7; T-23′ | auto | per core, `fresh_types="all"`, 100 seeded random keys | `n_steps` 11; every `L_efpd` finite, ≥ 1271.74, flagged, distance > 0; at least 90 distinct values |
| MC2-BX6 dtype and shape | EXTRAP 3.5; X-8 | auto | P = 1 through `evaluate_patterns` and `evaluate_loading`, and P = 3 | `bool` and `float64`, shape (P,) |
| MC2-C1 command line, loadings move nothing | B-14.5 ("no new command-line option"), B-14.6 | auto | `tests/mc02/cli_checks.sh`: both command lines, each core, `--random 5 --seed 0` and `--reference`, at R and L | stdout of L byte-identical to R; exit 0 |
| MC2-C2 command line, only capped lengths change (D-0051: "on the shipped files only the 764 text changes, in row 4") | EXTRAP 3.5; B-14.7; F-0784 | auto | the same commands at L and M | `--random 5 --seed 0`: only the 764 table differs, row 4, `L_EFPD` 880.4 → 890.5. `--reference`: only `L_EFPD` of capped reference loadings changes. Both command lines print the same at M |

## 7. The D-0051 guard (rerun from the outside)

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-G1 the guard | EXTRAP v1.1 3.4 (guard), 8 (c); D-0051; build note CALC-021 (c) | auto | `python -I tests/mc02/guard.py /tmp/mc02-M <_2.2.0.npz>`. Default problem = stored regression loadings + 300 keys from `default_rng(3240/3560/3764)`. Each choice = 300 keys of my own seed. R0 = the 2.1.0 line on the build's `keff`; resolved = window forced to 25 steps. Spearman over the flagged rows | (a) default problem Spearman R4 ≥ 0.90 on 560 and 764; (b) no core or set with ≥ 10 flagged rows has R4 more than 0.02 below R0. The default-problem cells equal the build note's (rows 3 / 67 / 197; R4 1.000, 0.970, 0.962; R0 1.000, 0.968, 0.952). The choice cells are my own sample; they are reported, and judged only by (b) |
| MC2-G2 error by distance band | EXTRAP 8 (c), 11 (the numbers the docs quote) | auto | the same run | the default problem, all three cores, gives the build note's band table: medians +14, +92, +187, +300, +370 EFPD, with the same row counts |

## 8. Callers of the changed functions

The spec's lists of callers are the LOADINGS 3.6 readers table and EXTRAP 3.6 ("Downstream") and 7. For each caller, I name the tests at M that cover it, from the R1a and R1b logs. This is a manual row, and the results give the table.

## 9. Not in this plan

- B-14.9 (documentation): see MC2-B12 and section 10 (v1.1).
- F-0636: T-MC02-3b did not run.
- The listings `--check` and `check_citations.py`: not in my task. *(v1.1: in T-MC02-4b I run both at D as evidence for MC2-D9.)*

## 10. Docs rows at commit D (v1.1, T-MC02-4b)

Commit D is `433a6d5` (parent S2 `dbd59c3`). I read the docs at D in a worktree `/tmp/mc02-D`, and I run the command line at the code head M `576c314` (worktree `/tmp/mc02-M`) and at D. Scripts: `tests/mc02/moved.py`, `tablej4.py`, `messages.py`. Logs: `tests/results-MC02/4b/`.

| Test | Traces to | Kind (auto/manual) | Steps / file | Expected |
|---|---|---|---|---|
| MC2-D1 only `docs/` changes | D-0050 4b; D-0054 4b | auto | `git diff --stat 576c314 433a6d5 -- . ':!docs'`; files of S (`0aa00f4..b2be786`) and S2 (`576c314..dbd59c3`); tree hashes of `toybwr`, `tests`, `ssga` at M and D; D's parent | empty outside `docs/`; S and S2 touch only `docs/bwr-toy/programmers-manual/`; trees equal; parent `dbd59c3`. If not, rerun the suites |
| MC2-D2 printed test counts | D-0050 4b; B-14.8 | auto | every "passed" / "skipped" count in the docs; the guide's skip table; `toybwr/tests` at D without the GA code | equal to MC2-R1a and MC2-R1b (555 / 10; 276 / 1; 565 and 277 tests); the 10 skip reasons; the same count without the GA code |
| MC2-D3 release notes and changelog | D-0050 4b; B-14.9 | manual | `docs/bwr-toy/release-notes-2.2.0.md`, `CHANGELOG.md` | a 2.2.0 entry: what moved (cycle lengths that reached the old cap), what did not (every other result, `shortfall`), and that the identifier changes; the identifiers equal the CLI's `model:` lines |
| MC2-D4 CLI and reference numbers | D-0051 4b (F-0784); EXTRAP v1.2 3.5, 4 | auto | both command lines, three cores, `--random 5 --seed 0` and `--reference`, at M and D; compare with the 4a logs, with `_2.1.0` and `_2.2.0` CLI texts, with `_2.2.0` (`c560_base` row 0, `c764_base` rows 0 and 1) and CALC-021 (b); `moved.py` for Table H-1 | 764 row 4 890.5; the 240 and 560 `--random` texts equal `_2.1.0`'s; reference 1081.68 / 1146.28 / 717.42 EFPD and the distances 396.90 / 461.49 / 32.64 EFPD as quoted; Table H-1 rows as quoted |
| MC2-D5 Table J-4 and the worked example | B-14.1, B-14.2, B-14.9; LOADINGS 3.2 | auto | `tablej4.py`: every row against the three data files and `round(formula, 6)`; type A's intermediate values | 42 rows, 0 mismatches |
| MC2-D6 messages in the docs | B-14.3, B-14.4, B-14.5, B-14.9; LOADINGS 3.4, 3.5 | auto | `messages.py`: each loadings and `fuel_loadings` message quoted in the manual (8.7) and the guide (7.3, 7.4), triggered on an edited copy | each quoted text is the end of the model's message, exactly |
| MC2-D7 the guide's code | B-14.5, B-14.9 | auto | the code of guide section 2.6, run at M | the printed output equals the guide's |
| MC2-D8 extrapolation and its limits | B-14.7, B-14.9; EXTRAP 11 | manual | every place EXTRAP 11 lists; search for "cap", "tie", "880" | each describes the extrapolation; the accuracy limits in plain words (straight line; gadolinia, power shape, curve range; overestimates more the further; ranking); numbers equal MC2-G1 and MC2-G2; history passages marked as history |
| MC2-D9 programmer's manual, glossary, voice | B-14.9, B-11.3 | auto and manual | `make_listings.py --check`; `check_citations.py`; the changed functions named; glossary rows of `docs/glossary.md` in the manual's and guide's appendices; new text searched for GA names and first person | listings equal M; 0 citation failures; the four new glossary terms present; the manual names no GA code; "the developers" for self-reference |

## Proposed glossary entries

- **Capped row:** a loading whose 2.1.0 cycle length was held at the old limit of two steps past the depletion window (EXTRAP 2). It is the only kind of row whose `L_efpd` changes in 2.2.0.
- **Selection identity:** every output of the same problems (the default problem and chosen fresh types), evaluated in two versions, compared array by array.
