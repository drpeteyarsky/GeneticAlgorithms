---
id: BETA-WALK-M5
type: review
author_role: beta-tester
milestone: M5
version: 3
status: draft
owner: team
inputs: ["D-0026 (T-M5-1)", "docs/bwr-toy/user-guide/bwr-toy-user-guide.md (DOCS-USER-GUIDE v2)", "docs/bwr-toy/manual/bwr-toy-manual.md (staged copy)", "docs/bwr-toy/readme-rows.md (DOCS-README-ROWS v1)", "docs/glossary.md (DOCS-GLOSSARY v2)", "01-spec/behaviour.md (SPEC-BEH-001 v5 draft: UC-001 to UC-006)", "clean export of c477d3b (sandbox)", "D-0028 (T-M5-6)", "docs/glossary.md (DOCS-GLOSSARY v3)", "docs/bwr-toy/user-guide/bwr-toy-user-guide.md (DOCS-USER-GUIDE v4)", "docs/bwr-toy/manual/bwr-toy-manual.md (workspace copy, Appendix H)", "docs/bwr-toy/report.md (workspace copy)", "findings/F-0339", "findings/F-0341"]
visible_to: [team-lead, liaison, writer, engineer, test-engineer, qa-reviewer, beta-tester]
---

# Beta report M5: walking UC-001 to UC-006 from the docs alone

I walked all six use cases as a GA developer who has not seen the code. I used only the staged user guide, the manual, the README rows and the glossary. I ran every command and every Python example that the docs give, from the root of a clean export of `c477d3b`. I also tried the variations and mistakes a real user would make.

The product did what the docs said in every step I ran. Every number, identifier, shape and error message the docs quote matched what I saw, with the exceptions listed under "Issues" below. I raised one finding, F-0332, about lock messages in the model-only test run. I found eight more, smaller issues that need finding IDs (see "Issues that need finding IDs").

As the Team Lead asked, I did not assess the manual's section 12.1 passage on the eight 764 maps (decision #17), or the guide's section 15.1 that points to it.

## Summary

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 Score a batch of loadings (Appendix A; sections 2, 3, 5, 12) | succeeded | B-2, B-4 (needing IDs) |
| UC-002 Reference loading from the command line (Appendix B; sections 1, 6.3, 7.5, 8) | succeeded | B-1, B-5 (needing IDs) |
| UC-003 Switch to the 560- or 764-assembly core (Appendix C; section 4) | succeeded | B-2 (needing ID) |
| UC-004 Confirm the model is healthy (Appendix D; section 9) | succeeded; the recovery path for the model-only run is not documented | F-0332; B-6 (needing ID) |
| UC-005 Inspect one design (Appendix E; section 10) | succeeded | B-3, B-2 (needing IDs) |
| UC-006 Find where an input comes from (Appendix F; section 11; manual section 5) | succeeded | B-7 (needing ID) |

## What I ran on

- **Product.** The sandbox export of `c477d3b`. I treated it as installed, and ran everything from its root, or from copies under my run folder.
- **Software.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1 and pytest 9.1.1. `python -m pip install -r requirements.txt` reported every requirement already satisfied, so I changed nothing.
- **Test runs.**
  - `python -m pytest toybwr/tests` gave `397 passed, 8 skipped` in 40 s.
  - `python -m pytest tests` gave `198 passed, 1 skipped` in 2 min 21 s. That is inside the five minutes the guide states.
  - In a folder holding only `toybwr/`, with no GA code, the model's tests gave `396 passed, 9 skipped`, and `python -m toybwr --reference` printed the documented row.

## Walkthrough by use case

### UC-001: Score a batch of loadings

I ran Appendix A steps 1 to 7 in one session, then "Other ways to pass loadings", "Expected result" and "Common mistakes and how to recover". I also ran sections 1 (Quick start, steps 3 and 4), 2, 3.1 to 3.4 and 12.

- Every "You should see" held: `78 60`, `(75,) (75, 8, 60)`, `True True`, the identifier `bwr-toy-2.0.0+data.4b40e548443b`, `True True True` and `True` for the ready-made problems, `True` for fuel type and exposure against candidate ids, `[0.] [0]` without `fresh`, and `(1,)` for a batch of one. Repeat scoring gave `True True`.
- Three of the 75 loadings were feasible. The docs quote no number here, so there was nothing to compare.
- I triggered each row of "Common mistakes". The messages matched the docs: the 764 key shape, the duplicate candidate, the MWd/t hint, the negative fuel-type index, the `fresh` shape, the empty batch and `No module named toybwr`. The only difference was the fuel type named in the MWd/t message, which depends on the loading.
- These variations all behaved as section 3.4 and section 7.4 say:
  - a 1D `t` and `E0` with a scalar `cost` and `n_fresh`;
  - a float array of whole fuel-type indexes;
  - an index of 1.5;
  - exposures above 70 GWd/t;
  - keys outside 0 to 1;
  - NaN keys;
  - out-of-range or float candidate ids;
  - a 1D array of the wrong length, which gives the expected length;
  - `t` 1D with `E0` 2D.
- On the 240-assembly core, one loading scored alone differed from the same loading inside the 75-loading batch by 2 × 10⁻⁶ in `rpf_states`. That is within the limits, as section 15.2 says it should be for this core.

### UC-002: Reference loading from the command line

- `python -m toybwr --reference` printed `model: bwr-toy-2.0.0+data.4b40e548443b` on the error stream and the row `0   728.1       0.0       24    28.80   1.262   2.469 -0.0083  2.095` on standard output, and exited with 0. This is exactly the guide's row, and it agrees with the manual's sections 1, 11 and 13.3.
- With `--data`, the 560 and 764 rows matched the manual's Table 13.3 and the Appendix B comparison: 880.4 EFPD for both cores, PBPR 1.430 and 1.737, and cv 1.679 and 1.845.
- `--version`, with and without `--data`, gave the three identifiers the guide and the manual quote.
- The error lines matched section 7.5 with exit code 2:
  - a missing data file;
  - a missing key file;
  - `--random -1`;
  - a data file with no `reference_pattern`;
  - a bad `n_steps` file;
  - a key file with 77 columns;
  - a key value of 1.5;
  - `--reference --random 3`;
  - an unknown option;
  - `--version` with a missing data file.
- `--random 0` and no option at all both gave five rows. `--version --random 3` ignored `--random`, as documented.
- `python -m ssga.bwr_toy --reference`, `--version` and the missing-file error gave the same output as `python -m toybwr`.
- From a folder other than the repository root, and from inside `toybwr/`, I got `No module named toybwr`, as the guide warns.

### UC-003: Switch core size

Appendix C and section 4 ran as written:

- `182 140`;
- `(3, 8, 140)`, with the 560 identifier;
- `(2, 8, 191)` for the 764-assembly core;
- the 764 shape message, `ToyBWR.decode(keys) [bwr_toy_data_764.json]: keys must have shape (P, 247); got (4, 78)`.

`core_data_path(300)`, `core_data_path(560.0)` and `core_data_path(True)` each raised the documented message. I scored one 764 loading alone twice and got identical numbers, as section 15.2 step 2 promises.

### UC-004: Confirm the model is healthy

- Appendix D steps 1 to 4 passed. `m.data_is_released` was `True` for all three cores.
- **Identifier checks (section 6).** All of these behaved as section 6.4 says:
  - a renamed copy kept the released identifier;
  - an `about`-only edit kept the hash;
  - a changed value gave `bwr-toy-2.0.0+data.19d61f12e54a.local` with `data_is_released` False;
  - changing `m.ctl` or `m.lim` added `.modified` to the result, but not to `m.version`.
- **Tampered `ssga/data/` copy.** I changed one value in `ssga/data/bwr_toy_data_560.json` in a copy of the sandbox and ran the whole-suite lock and the copies test. The lock message and the "two copies differ" message matched section 9 word for word.
- **Tampered `toybwr/data/` file.** I changed `toybwr/data/bwr_toy_data.json` in the copy. The whole-suite lock named the file as documented. The model-only run, `python -m pytest toybwr/tests` (Appendix D step 3), printed messages the guide does not explain, such as `c240_base/keff: not bit-identical to B0 (...; B0 used one BLAS thread, OPENBLAS_NUM_THREADS=1 now)` and `differs from the _2.0.0 baseline text`. This is **F-0332**.
- **Not tested.** I could not test the "Your numbers differ" path with a different numpy version.

### UC-005: Inspect one design

Section 10 steps 1 to 4 and Appendix E steps 1 to 5 ran as written:

- three rows of 8 numbers and `n_lim` = 8;
- the SDM parts `[-0.00833709] [0.99884052] [0.00949656]`, which agree with the manual's R of 0.0095;
- a `(9, 9)` grid that looked like a sensible quarter-core map.

I checked that `pbpr` equals the peak of `rpf_states` over the counted states times 4.6 / 9.0, as section 5.1 says. The grid for the larger cores is (13, 13) and (16, 16); the guide gives only the 240 shape, which is enough. One stale number is in Appendix E (B-3).

### UC-006: Find where an input comes from

I followed section 11 for `control.rod_worth_hot_dk_inf` and `limits.bundle_power_limit_MWt`.

- Each row of the manual's table "Where the model inputs come from" gives the value, verdict, source, reasoning and evidence.
- Every key value in the table matches all six data files: hot and cold D, Σa and albedo, both blade worths, the bundle power limit, the SDM limit, the assembly power, the pitch and the fuel-type parameters.
- Each data file's `about` text points to the table, as the guide says.
- Every reference number cited in the table is listed in Appendix G.4.
- The appendices "Diffusion parameters", "CPR-equivalent bundle power" and "Research rationale" exist under those names.

One step I could not follow is B-7.

## Issues that need finding IDs

I was given one ID, F-0332. Each item below needs its own ID. I give my best type and severity.

| Ref | Use case and place | What the docs say | What I saw | Type, category, severity |
|---|---|---|---|---|
| B-1 | README rows, "Quick Start" | "The whole block then reads:", followed by seven lines. | The Quick Start of the README at `c477d3b` has an eighth line, `python benchmarks/run_cpga.py --seeds 0 1 2 3 4`, which the "whole block" leaves out. If the block is pasted as written, that line is lost. | docs-gap, documentation, minor |
| B-2 | UC-001, UC-003, UC-005: guide section 15.2 "Batch dependence"; section 12 "Things to keep in mind"; the batch rows of Appendices A, C and E | Only the power-shape results (`rpf_states`, `pbpr`, `rpf_max`, `violations`, `cv`) shift, and "k-eff, cycle length, costs and rankings do not change". | The manual's section 12.2 also lists the exposures `E_states` (3.6 × 10⁻³ GWd/t) and `E_target` (1.4 × 10⁻³ GWd/t) on the 764-assembly core as going beyond their limit. The guide never names exposures, and section 10 step 4 tells the user to map `E_states`. | docs-gap, documentation, minor |
| B-3 | UC-005: Appendix E, "Common mistakes", first row | Example: `r["L_efpd"]` is `[701.]`. | 2.0.0 gives `[728.11005825]`. 701 is the 1.0.0 value. | docs-gap, documentation, polish |
| B-4 | UC-001: guide section 8, the key-file example | `np.savetxt("keys.csv", ...)` | In a fresh Python session this raises `NameError: name 'np' is not defined`. The block has no `import numpy as np`. It works only if earlier blocks ran in the same session. | docs-gap, documentation, polish |
| B-5 | UC-002 and UC-004: the README contents row for `docs/bwr-toy/report.md`, which the README rows leave unchanged | The README calls the solve a "2D one-group nodal solution". | The manual, glossary and guide insist that the solve is a coarse-mesh finite-difference solve, with "no nodal correction", and that a nodal method is something else. | docs-gap, documentation, polish |
| B-6 | UC-004: guide section 9, "Run the whole test suite" | It "runs both the GA code's tests and the model's own tests". | `python -m pytest tests` reports 199 tests, but `python -m pytest toybwr/tests` alone reports 405. The model's tests run inside one test (`tests/test_toybwr_suite.py`), which a user cannot see from the counts. I first thought the model's tests had been skipped. | usability, documentation, polish |
| B-7 | UC-006: the manual's section 5 "Source" column; the glossary entry "Calculation notebook" | The sources include "notebook CALC-005 v2 Part B", "kept in `build/calcs/`", and "RES-LIT-002 sec. 2.2 to 2.3". | The export of `c477d3b` has no `build/` folder, and no RES-LIT-002. A user who wants to check how far to trust the hot worth or the CPR back-calculation cannot open these items. The guide's "Expected result" for UC-006 does not need them, so I did not get stuck. | docs-gap, documentation, minor |
| B-8 | UC-001 and section 13: the names `model` | Section 13.2: "`model()`, the shared model ... not in `toybwr`". Section 13.4: "patch `toybwr.model`". | `toybwr.model` exists, but it is the module `toybwr/model.py`, not a function. `hasattr(toybwr, "model")` is True, and `toybwr.model()` fails. The guide never says that the two `model` names are different kinds of thing. | usability, documentation, polish |

## Friction and smaller notes (no finding needed unless the Team Lead wants one)

- **Two caps.** The manual's section 10.4 says "the limit of 16 iterations" when it describes solves stopping at their cap. The guide and the glossary define the iteration cap as 5000, and 16 is `control.max_iter` of the rod search. As a reader, I could not tell which cap section 10.4 meant.
- **Internal names in messages.** The skip reasons of the model-only run (seen with `-rs`) cite "SPEC-TECH-001 7.3". The guide explains the SPEC-TECH-001 reference only in the "two copies differ" message. This overlaps with F-0332.
- **Catching both errors.** The manual's section 8.7 example catches only `ToyBWRInputError`. A missing file then raises an uncaught `FileNotFoundError`. The guide's version (section 7.1) catches both, which is better. The manual's text says "input errors", so it is not wrong.
- **Rebinding counts.** Section 13.4 says "a little over 100". I counted 111, 108, 110 and 121 solves on four loadings. The two "0" rows held. The results were unchanged with the wrapper in place.

## Where the docs and the sandbox disagree

As the Liaison noted, the sandbox's own docs are older than my staged copies:

- the sandbox has no `docs/bwr-toy/user-guide/`;
- its manual differs from the staged manual on about 1,260 lines;
- its README has no `toybwr/` row and no user-guide or manual rows.

I followed the staged docs throughout. Apart from B-1, the README rows fit the README at `c477d3b`: the `ssga/` row and the `docs/bwr-toy/report.md` row that they refer to are there.

## For the Team Lead (outside my role, not a product finding)

The manual's section 12.2 quotes larger batch-effect numbers on the 764-assembly core than SPEC-BEH-001 B-1.9 does:

| Output | Manual 12.2 | B-1.9 |
|---|---|---|
| relative powers | 2.7 × 10⁻³ | about 1 × 10⁻³ |
| `E_states` | 3.6 × 10⁻³ GWd/t | 2.1 × 10⁻³ GWd/t |

The manual also names outputs that B-1.9 does not: `rpf_max` on the 560-assembly core (1.1 × 10⁻⁴) and `E_target` on the 764-assembly core. B-1.9 says the wording follows the rerun on the final version, so this may be expected. Whether B-1.9 needs a factual update is for the Team Lead and the customer.

## Addendum (D-0027, T-M5-6): confirmations on `c477d3b`

I re-walked only the sections that changed in D-0027. I used user guide v3, `readme-rows.md` v2, the manual as revised in D-0027, `docs/glossary.md` v2 and SPEC-BEH-001 v5.1. I ran the product on a fresh copy of the clean export of `c477d3b`. I skipped the decision #17 passages, as asked.

| Finding | Use case | Result | Notes |
|---|---|---|---|
| F-0332 | UC-004 (Appendix D step 3; section 9) | closed | The new "Messages of the model-only run" matched every message of my tampered-file rerun word for word. Its steps led me back to a clean run. |
| F-0333 B-1 to B-8 | UC-001 to UC-006 | all closed | Each item is confirmed in the finding, with what I ran. |
| F-0334 | – (spec against manual) | closed | B-1.9 and B-8.0 agree with the manual's 12.2 and Table 12-2, value by value. |
| F-0339 (new) | UC-004, UC-006 | open | `docs/glossary.md` still has the old "Calculation notebook" entry (`build/calcs/`, CALC-005). It lacks "B0", "Bit-identical" and "BLAS thread". |

**Test runs on this copy.**
- `python -m pytest toybwr/tests` gave `397 passed, 8 skipped` (405 collected).
- `python -m pytest tests --collect-only` collected 199.
- With `cycle.target_EFPD` changed to 621.0, the model-only run gave `16 failed, 381 passed, 8 skipped`.

**Friction (no finding raised; I had one ID).**
- **Six skips are not explained.** "Messages of the model-only run" explains two skips ("SPEC-TECH-001 7.3"). The model-only run has eight skips. With `-rs`, the other six give internal reasons, such as "checked only while the running version is 2.0.0-dev.1", "the 3.1 table holds for 1.x" and "SPEC-COMP-M4.4-STAMP 3.1". The guide's "passed and skipped only" rule still tells you that the run is healthy. Only a user who asks for skip reasons meets these.
- **`report.md` mixes its terms.** It calls the solve "coarse-mesh nodal diffusion" in its summary and "Nodal Solution" in its 2.4 heading. Its 2.4 body says "coarse-mesh finite-difference diffusion". The new README row uses the body's term, so a reader who follows the link lands on a heading that says "nodal". `report.md` is outside the docs I was given to check.
- **A draft note is out of date.** The guide's draft-notes box still says "In v2, section 15.2 quotes no number", but 15.2 now quotes the 764 exposure values. The box is to be removed before release.
- **The tests report "passed" plus "skipped".** Section 9's "199 tests" and "405" are counts of tests collected. pytest's last line shows them split, as `198 passed, 1 skipped` and `397 passed, 8 skipped`. That is clear enough once you add them, so I raise nothing.

## Addendum (D-0028, T-M5-6): confirmations of F-0339 and F-0341

I read the changed docs in place in the workspace: `docs/glossary.md` v3, user guide v4 (Appendix G, section 15 and the draft-notes box), the manual's Appendix H and G.5, and `docs/bwr-toy/report.md`. These are docs-only changes, so I ran no product code. As asked, I did not test the F-0335 messages of section 9 and Appendix D; I confirm those later on the commit. I skipped the decision #17 passages.

| Finding | Use case | Result | Notes |
|---|---|---|---|
| F-0339 | UC-004, UC-006 | closed | The glossary has no `build/calcs/` or CALC-005; it has "Baseline (`_2.0.0`)", "Bit-identical" and "BLAS thread", and no "B0". The guide's Appendix G equals the glossary row for row (106 rows); the manual's Appendix H equals it without the four (GA code) rows (102 rows). |
| F-0341 | UC-002, UC-004 (report link; guide 15.2) | closed | `report.md` summary and 2.4 heading say "coarse-mesh finite-difference diffusion"; only "nodal k-inf" remains, in its per-node sense. The draft box no longer says 15.2 quotes no number. |

**Still to check later.**
- **F-0335 commit.** The glossary's "Baseline" example quotes the new F-0335 lock message, which is not in `c477d3b`. On the commit I will check that the shipped messages name `_2.0.0` and that none still says "B0".
- **Manual PDF.** `bwr-toy-manual.pdf` is not rebuilt (CHANGES.md says so). Its glossary still has the old "Calculation notebook" row with `build/calcs/` and CALC-005. The rebuilt PDF needs a check before release.

**Friction (no finding raised).**
- **"Nodal k-inf" in `report.md`.** It is correct, since it means the k-inf of each node. But a reader who has just read the glossary's "Nodal method" may stumble on it. "The k-inf of each node" would avoid that. Polish.
