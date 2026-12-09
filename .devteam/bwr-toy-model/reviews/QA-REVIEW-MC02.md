---
id: QA-REVIEW-MC02
type: review
author_role: qa-reviewer
milestone: MC-02 (release 2.2.0)
version: 1
status: draft
owner: team
inputs: ["D-0050 (T-MC02-5a) as amended by D-0051, D-0052, D-0053 (assignment texts only)", "SPEC-COMP-MC02-LOADINGS (v1.1)", "SPEC-COMP-MC02-EXTRAP (v1.1)", "SPEC-BEH-001 (v5.9)", "SPEC-TECH-001 (v7.25)", "CALC-020 (v1.1)", "CALC-021 (v1)", "CALC-021-proto (v1.1)", "build/logs/T-MC02-3/", "build/logs/T-MC02-3c/", "RES-LIT-001, RES-LIT-003, RES-LIT-004", "F-0700, F-0780, F-0782, F-0790 to F-0792, F-0854, F-0857, F-0860, F-0861", "repository claude/project-thread-xhmbvl: L 51388a4, X 56387cb, K 0aa00f4, S b2be786, M 576c314 (code head), S2 dbd59c3; reference b1a28ca"]
visible_to: [team-lead, qa-reviewer, engineer, architect, liaison]
---

# QA review QA-REVIEW-MC02 of the 2.2.0 build (assembly loadings and uncapped cycle-length extrapolation)

Verdict: **pass with fixes**

## Summary (first person)

I reviewed commits L, X, K, S, M and S2 against SPEC-COMP-MC02-LOADINGS v1.1, SPEC-COMP-MC02-EXTRAP v1.1 and the new B-items (B-1.5, B-8.4 (e), B-13.2, B-13.6, B-14.1 to B-14.8). I worked from fresh git worktrees under `/tmp`, and I changed no tracked file.

The code does what the notes say:
- Every commit holds only what the spec gives it. L moves no number, X touches no data, M changes one comment, and S2 changes only the listings.
- The rule in `_cycle_length` is the note's 3.2 rule, character for character.
- Rows below the old cap stay byte-identical. I checked this on 200 000 synthetic rows as well as on the baselines.
- The rule is continuous at the cap and at a = LRM slope.

Both notebooks reproduce:
- **CALC-020**, at L: the data equal its output, and the hand checks and margins hold. I recomputed three loadings myself.
- **CALC-021**, from clean worktrees of b1a28ca and X: every printed number is the same.

I also regenerated three things from my own clean worktrees and found each identical, array for array, to the logged one:
- the proof-1 candidate at L;
- the `_2.2.0` baseline at X, which also equals the one committed in K;
- the three selection-identity outputs (b1a28ca, L, X).

Both suites pass at M: 555 passed, 10 skipped; 276 passed, 1 skipped.

I found no defect in the code. The fixes I ask for are in CALC-021's text and in the specs:
- **F-0810:** the B-8.7 summary quotes error bands without naming the pooling, and "about 10 EFPD" is in no cell.
- **F-0811:** three spec places still tag 2.2.0 on K, although M is now the last code commit.
- **F-0812, F-0813, F-0814:** polish.

None of them needs a code change or a rerun.

## Spec compliance

**Commit scope** (`git show --stat`, `git diff`):

| Commit | Files | Holds only what the spec assigns? |
|---|---|---|
| L `51388a4` | `toybwr/checks.py`, `model.py`, `version.py`, the three data files in `toybwr/data/` and `ssga/data/`, `toybwr/tests/test_loadings.py` (new), `test_fuel_library.py` (T-2, T-10, T-15), `tests/test_bwr_toy_loadings.py` (LD-13, new) | Yes (LOADINGS 5, 3.6 table, 8). `MODEL_VERSION` 2.2.0-dev.1; `RELEASED_DATA_SHA256` replaced by CALC-020's three hashes. |
| X `56387cb` | `model.py`, `version.py`, `tests/lock_limits.py`, `test_cycle.py`, `test_extrapolation.py` (new), `test_fuel_library.py` (T-12b′, T-23′, T-16) | Yes (EXTRAP 5). **No data file**: `git diff L X -- toybwr/data ssga/data` is empty. `MODEL_VERSION` 2.2.0. |
| K `0aa00f4` | `_2.2.0` `.json` and `.npz`, `test_extrapolation.py` (X-1, X-11, X-12) | Yes (EXTRAP 3.7, 6.4). The committed `.npz` is byte-identical to `build/logs/T-MC02-3/proof-2/baseline/` (SHA-256 `3193447336da8ac5...`), and so is the `.json`. |
| S `b2be786` | `docs/bwr-toy/programmers-manual/` only | Yes. Listings pinned to X. |
| M `576c314` | `toybwr/checks.py` lines 491 to 492 | Yes (D-0052): comment only. The constants are unchanged, and the file still has 1112 lines. |
| S2 `dbd59c3` | 9 files, all under `docs/bwr-toy/programmers-manual/` | Yes. Only the commit and hash header lines, the `make_listings.py` constants and Appendix C lines 491 to 492 change. `--check` passes at S2: "8 files, 0 differ; 0 modules at HEAD differ from 576c314". |

**L moves no number.** Proof 1 reproduces. My candidate, generated at L, has the same 218 arrays, byte for byte, as `_2.1.0` and as the logged candidate. Its JSON differs only in the allowed fields: commit, data_files, date, decision, identifier, model_version and platform. The CLI text and the cases are equal. Selection identity also reproduces: my `selection_identity.py` outputs at b1a28ca and at L equal the logged `.npz` files, and the logged comparison shows all 21 cases identical.

**Loadings code** against LOADINGS 3.1 to 3.5:
- `loadings_from_descriptors` follows formulas 1 to 5 in order. It is the single function used by both E-L20 and CALC-020.
- `_check_loadings` runs E-L19 rules 1 to 3 and then (a) to (f) per type in sorted order, followed by E-L20. Every message matches the 3.4 text, including the v1.1 example with 0.24531.
- `as_fuel_type_names` (E-E13) and `fuel_loadings` (E-E14 after E-E13, sorted names, new float dicts) match 3.5.
- A 2.1.0 file (no basis, no keys) passes untouched (LD-6).

**Extrapolation code** against EXTRAP 3.2 and 3.5:
- The `"end"` branch is the 3.2 text, with `slope` and `d` computed by the 2.1.0 expressions in the 2.1.0 order. The `"mid"` and `"none"` branches are unchanged.
- `ext = keff[:, -1] >= self.k_target` is the same set as the `"end"` case (`last == n - 1`).
- `L_extrap_efpd` is the 3.5 expression, in both entry points (X-8 covers `evaluate_patterns` and `evaluate_loading`).
- `_cycle_length` has a new docstring that replaces the "at most two extra steps" text. The `_cycle` docstring lists the two keys.

**The rule's claims** (EXTRAP 3.2, properties 1 to 4), which I checked on 200 000 random synthetic rows. The decline per step ranges from 1e-6 to 0.1 per GWd/t, 10% of rows rise, and the distance runs from 0 to 10 steps:
- Every row with d < 2 dE equals the 2.1.0 value, byte for byte.
- Every capped row is finite and at least the old cap.
- Approaching d = 2 dE from both sides, the largest jump is 1.0e-8 GWd/t, and the length never drops.
- Across a = LRM slope (±1e-9 relative), the spread is at most 2.5e-8 GWd/t.
- With k_prev fixed at 1.05, L increases strictly as k_last runs from 1.0 to 1.2.

The continuity argument holds: at d = 2 dE the excess at the cap is k_last − kt − 2 dE · a = 0, so `past` = 2 dE = d. At a = LRM slope, both branches give x / a.

**c560 row 0 by hand**, from `_2.1.0`'s `keff`:
- k_7 = 1.0574223939, k_6 = 1.0655614043.
- slope = −0.0032556 per GWd/t; d = 17.638 GWd/t, which is at least 5, so the row is capped.
- a = 0.0032556 is below 0.008, so the LRM fallback applies.
- k_cap = k_7 − 5a = 1.0411444.
- L = 17.5 + 5 + 0.0411444 / 0.008 = 27.643047 GWd/t, × 39.1304348 = **1081.6844 EFPD**.

This equals `_2.2.0`'s `c560_base/L_efpd[0]` bit for bit (1081.6844343139894). `L_extrap_efpd` = 396.9018 EFPD, equal too.

**Tests that locked the cap** (EXTRAP 7) are rewritten as the note says:
- T-12b′ uses the v1.1 bound on flagged rows only (F-0792).
- T-23′ checks 100 keys: finite, at least 1271.74 EFPD, flagged, and at least 90 distinct.
- T-16 reads the running version's baseline, and `test_cycle` has the new key set.
- The lock limits of section 5 item 2 are in `lock_limits.py`.

**Prototype against the chosen rule** (item 4):
- CALC-021-proto's R4 (cell 8) and its patch text (cell 24) are the same expression as X's `"end"` branch.
- Its fallback mask (`cap & (a < lin)`) is CALC-021's.
- The rule the note chose, the prototype and the build agree.

**F-0860 (listings in a separate commit S2): I agree with the Engineer, and I recommend that the Team Lead accept S2.**
- D-0052's instruction to regenerate the listings "in the same commit" could not be followed. `make_listings.py` pins COMMIT by full hash, and a commit cannot contain its own hash. Regenerating against 56387cb leaves the old comment in Appendix C, and `--check` fails at M, as the log shows. I reproduced that: at M, `--check` reports "toybwr/checks.py at HEAD differs from 56387cb".
- S2 follows the S-after-X pattern, and I verified its scope (table above).
- `check_citations.py` at S2 gives the same 310 failures as at S. These are the Writer's re-citation in T-MC02-6, by design, and not a new failure.
- `git grep AME2020 dbd59c3 -- ':!.devteam'` has no hits.

One consequence is not settled. The specs still tag 2.2.0 on K, which is now neither the last code commit nor the commit the listings name. I raise that as **F-0811**.

## Quality and security

- No secrets. Input handling is safe:
  - every new data key goes through `_is_number` or `_is_int`, which refuse bools and non-finite values;
  - E-L19 runs before E-L20, so E-L20 never divides by a zero height or rod count;
  - E-L16 bounds w in [0, 20], so 100 − w > 0.
- The new keys cannot raise: the divisor is at least `lin_slope`, which is > 0 by E-L09, and `slope` is at most −1e-4.
- No `ssga` import in `toybwr/`: `git grep` finds none at the head. No `ssga/*.py` changed between b1a28ca and S2.
- The `ssga/data/` copies are byte-identical to `toybwr/data/` at M, with `cmp` on all three, and unchanged from L to S2.
- Connected code:
  - `_cycle_length` has one caller, `_cycle`, through both entry points.
  - `_exposure_at_target` does not read L.
  - `shortfall` is computed from the same L and does not move. Proof 2 and CALC-021 item 3 show 0 changes on 943 loadings.
  - `tests/make_bwr_regression_baseline.py` stores the new keys with no edit, as my regenerated `_2.2.0` with 236 arrays shows.
- Both suites at M, run from my clean worktree with one BLAS thread: `toybwr/tests` gave 555 passed and 10 skipped (41 s); `tests/` gave 276 passed and 1 skipped (108 s). These match the dispatch's expected counts.

## House standards (docstrings, voice, terms)

- **Docstrings:** present and accurate on `loadings_from_descriptors` (including the ZeroDivisionError and why E-L19 prevents it), `_check_loadings`, `as_fuel_type_names`, `fuel_loadings`, `_cycle_length` (now with Args and Returns) and every new test.
- **Comments** explain why. Examples: "2.1.0, unchanged", "2.1.0 distance past the last state", and the reason the lock tolerances take the values they do.
- **Messages** are in the 3.8.1 form, with file values printed by `_j` and the full sorted name list in E-E13.
- **Lean:** the rule is a 4-line edit of the existing branch, and the keys take two lines. No new dependency, option or abstraction. `LOADING_KEYS` and `BASIS_KEYS` are reused in the check, the method and the tests.
- **AME2003 label:** correct at M (F-0854's code part), in CALC-020 and in CALC-021-proto.
- **Notebooks** are in the first person and define their terms (capped, resolved length, bands).

## Notebook audit (reproduced: CALC-020 yes; CALC-021 yes)

**CALC-020** (v1.1), rerun at L (`TOYBWR_REPO=/tmp/qa5a-51388a4`), as the how-to and D-0052 say:
- All 14 code cells give the same output as the stored notebook. Only the printed worktree path differs.
- The notebook rewrote the six data files, and `git status` on the L worktree stayed clean afterwards. So **the committed data equal its output**, byte for byte.
- Hand checks of A and E45G4 hold, and so do the spec literals for A, B, E45G0, E45G4 and E49G8.
- The margins hold: worst rounding 4.73e-7 (slack 2.11), and the smallest change caught is 31× the tolerance.

My own recomputation, in 40-digit decimal arithmetic, independent of the code:

| Type | e, w, n_gd | U-235 (kg/m), exact / stored | Gd2O3 (kg/m), exact / stored |
|---|---|---|---|
| E42G6 | 4.2, 6, 12 | 1.984251969 / 1.984252 | 0.446235998 / 0.446236 |
| E49G2 | 4.9, 2, 12 | 2.314960630 / 2.314961 | 0.142675608 / 0.142676 |
| B | 3.6, 3.75, 5 | 1.700787402 / 1.700787 | 0.113489725 / 0.11349 |

Every difference is at most 4.0e-7.

CALC-020's sections follow C13 (header, purpose, inputs with units and sources, assumptions, method, explained code, results, conclusions, how-to).

**CALC-021** (v1), rerun with the stored notebook's worktree and scratch paths changed to my own clean worktrees of b1a28ca and X:
- All 17 code cells give the same output; only the paths differ. Run time 3 min 24 s.
- The rerun includes proof 2 items 1 to 5, the selection identity L/X across 21 cases (112 moved rows, all capped), B-8.6 items 1 to 4, the accuracy sets and the guard.

What I checked against the assignment:
- **B-8.6:** items 1 to 4 and 7 are present. Items 5 and 6 each have a line saying why they do not apply.
- **(c) has the `["A", "B"]` set** with 300 keys per core. The seeds `3000 + core` are the spec's 3240, 3560 and 3764, the same for every set.
- **The R4 / R0 Spearman columns are present, and so is the guard.** The guard result is recorded: "PASS (no stop condition)". On the 560 and 764 cores the default problem gives 0.970 and 0.962. R4 is never below R0. The largest gain is +0.319 (560 `["A", "B"]`).
- **Bands:** the spec's 0–1, 1–2, 2–3, 3–4, 4–6 and over 6 steps.
- **Fallback share:** 90 to 100% of capped rows.
- **Causes table:** present.
- **The two band poolings:** "default problem, all three cores" (+14, +92, +187, +300, +370) and "all sets and cores" (+8, +71, +145, +198, +294, +406) are both cells of cell 35.
  - Conclusions 3 names its pooling ("over all sets").
  - **The B-8.7 plain-words summary does not.** Its "about 10 EFPD within one step" is in neither cell. Its ranking clause ("about 0.5 to 0.7") leaves out 240 `["A", "B"]` at 0.969, the point F-0857 makes for the docs. I raise **F-0810**.
- **Every other customer-facing claim in the summary rests on a cell:**
  - the three moved lock rows and the one CLI number (cells 12 and 16);
  - every other output unchanged (cell 24);
  - shortfall rankings unchanged (cell 28);
  - default-problem ranking 0.96 to 0.97 (cell 33);
  - "still better than the old ties" (R4 − R0 ≥ 0, cell 33).
- **`"all"`:** CALC-021 has no `"all"` cell. That is F-0857, already open. The summary gives no `"all"` number, so I raise no duplicate.
- **The curve-range cause** (EXTRAP 8 (c)) has a column but no conclusion, and the column does not isolate the extrapolation: it is 55 to 66 GWd/t even on sets with no capped row. I raise **F-0814** (polish).
- **B-8.6 item 4:** the BWR-margin row repeats the BWR-cost computation, because the second objective is unused. I raise **F-0813** (polish). The tau of 1 is still right.
- **How-to cells** of both notebooks depend on a normalizer script in the Engineer's run folder, outside the notebook's inputs. I raise **F-0812** (polish). My comparison merged stream chunks, so it does not depend on that script.

**CALC-021-proto:**
- I read it against the rule; it is not assigned for a rerun. Its R4 equals the build, as noted under Spec compliance.
- Its Part B values (A 0.245299 and 1.984252; the margins) equal CALC-020.

**Proof-1 record and selection-identity logs** (item 5):
- `build/logs/T-MC02-3/proof-1/` holds the candidate (not committed), the generator log, `compare_baselines.py` with its PASS log, and `selection_identity.py`, `compare_selection.py` and both `.npz` files with their run and compare logs.
- `proof-2/` holds the X baseline, its generator log, `selection_X.npz` and its run log.
- Gate-1 and per-commit suite logs are in `gate-1/`, `commit-L/`, `commit-X/` and `commit-K/`; the M and S2 logs are in `T-MC02-3c/`.
- The record is complete, except that `generate.txt` does not give the proof-1 command line (in F-0812). Because I regenerated all of it identically, the gap does not weaken the proof.

## Test coverage

The tests cover the spec rows:
- LD-1 to LD-13: `test_loadings.py`, `test_fuel_library.py` and `tests/test_bwr_toy_loadings.py`. LD-4 has one case per E-L19 message, and LD-5 has the ±4e-7 pass.
- X-3 to X-12: `test_extrapolation.py`. X-12 recomputes the rule from the spec text, independent of the model code, against `_2.1.0`'s `keff`, and pins the moved set to c560_base [0] and c764_base [0, 1].
- X-10: T-12b′ and T-23′.

X-4 and X-9 use 60 `["A", "B"]` loadings per core instead of the spec's 300. The test module's docstring says so, and CALC-021 covers the 300-loading sets. I accept this as a recorded choice.

The synthetic X-3 and X-5 rows exercise both branches, the zero excess at the cap, a rising last step and continuity. My 200 000-row probe found nothing those tests miss. I have no coverage finding.

## Load and lean (the load I assumed; lean findings)

**Load I assumed:** one person, or one optimizer process, on one machine, evaluating batches of up to a few hundred loadings at a time, with one BLAS thread as in the suites. This is the use the specs describe (B-8.2 batch dependence, the GA objectives). Under that load:
- the rule adds O(P) vector operations after the depletion loop, which is negligible against the solves;
- `fuel_loadings` is O(42);
- E-L19 and E-L20 run once per file load, over 42 records.

There is no list or memory that only grows, no check-then-write race and no query per item.

**Lean:** no findings. The near-copies of the capped-set formula in `test_fuel_library.py`, `test_extrapolation.py` and CALC-021 are test and notebook code, and the spec asks for an independent recomputation there. I do not count them.

## Findings raised

| Id | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0810 | calc-notebook | minor | engineer | CALC-021's B-8.7 summary quotes error bands without naming the pooling. "About 10 EFPD" is in no cell, and the default-problem cells are higher (+92 against "about 70" at 1 to 2 steps). The ranking clause is not qualified to the 560 and 764 cores (see F-0857). Markdown only. |
| F-0811 | spec-gap-technical | minor | team-lead | EXTRAP 3.7, LOADINGS 3.6 and SPEC-TECH-001 5.6 still tag 2.2.0 on K. M is now the last code commit: K's `checks.py` still says AME2020, and the S2 listings name M. Tag M, or rule otherwise. |
| F-0812 | calc-notebook | polish | engineer | The CALC-020 and CALC-021 how-to cells need `_runs/D-0051-engineer/normalize_nb.py`, which is outside the notebooks' inputs. The proof-1 generator command is not logged. |
| F-0813 | calc-notebook | polish | engineer | CALC-021 B-8.6 item 4: the BWR-margin row is the BWR-cost computation (the second objective `s` is unused). |
| F-0814 | calc-notebook | polish | engineer | CALC-021 (c) prints the nodal-exposure column but draws no conclusion on the curves' 40 GWd/t range, and the column does not isolate an extrapolation cause. |

Existing findings I relied on and did not duplicate: F-0857 (no `"all"` cell; 240 `["A", "B"]` at 0.969), F-0860 (my view is above), F-0861 (readers-table row), and F-0790, F-0791 and F-0792 (closed; at M the code and tests match their v1.1 text).
