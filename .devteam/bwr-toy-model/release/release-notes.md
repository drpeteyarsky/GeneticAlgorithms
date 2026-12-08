---
id: REL-NOTES-2.0.0
type: release-notes
author_role: release-manager
milestone: M6
version: 2.4
status: in-review
owner: team
inputs: [D-0036 (T-M6-2b), D-0034, "log/decisions.md rows 17 to 20", 01-spec/behaviour.md v5.6, 01-spec/components/control-cells.md v1.2, build/calcs/CALC-014 v2, build/calcs/CALC-015 v1.1, build/calcs/CALC-012 v5, build/calcs/CALC-006 v5, tests/T2-bit-identity-D-0036.md, release/team-branch.md v5.2, "docs/ (workspace, Writer's D-0036 pass)", release/release-notes.md v1, findings/F-0355.md, findings/F-0362.md, "toybwr-hardening at dbafa59 (tag 2.0.0)", "D-0038 (T-M6-2c)", "log/decisions.md rows 21 and 22", "docs commit 3 d614576", build/logs/D-0038-eng/docs-commit-3.txt, "docs commit 4 7a5a22f", findings/F-0400.md, "log/decisions.md row 23", "docs commit 5 d66ef30", reviews/QA-REVIEW-M6-presentation.md]
visible_to: [team-lead, liaison, release-manager, writer, qa-reviewer, beta-tester, engineer, test-engineer, architect, customer]
---

# Release notes 2.0.0

These notes describe version 2.0.0 of the toy BWR core model.  It is the first released version of the model as a package of its own.  Earlier results came from the model that was inside the GA code.  These notes call that "the model before 2.0.0".

## What the model does

The toy BWR model scores reactor core loading patterns for optimization studies.  You give it one loading pattern or a batch of them.  It returns:

- the cycle length;
- the peaking factors;
- the shutdown margin;
- the constraint violations;
- the fresh-fuel cost.

It covers three core sizes: 240, 560 and 764 assemblies.  It is a toy problem for testing optimizers, such as genetic algorithms or simulated annealing.  It is not a design tool, and its physics constants are meant to be reasonable rather than exact.

## What's included

| Part | Where | What it is |
|---|---|---|
| The model package | `toybwr/` | The model, its three data files, its command line (`python -m toybwr`) and its own tests.  It has no GA code in it, so you can use it with any optimizer. |
| The GA-side name | `ssga/bwr_toy.py` | The old name `ssga.bwr_toy` still works.  It gives you the same objects as `toybwr`, and it keeps the GA problem wrappers (`BWR_PROBLEMS`, `register()`).  The old data paths under `ssga/data/` still work. |
| The manual | `docs/bwr-toy/manual/bwr-toy-manual.md` and `.pdf` | Physics, interface, where each input comes from, verification and known limits.  Figures 1 to 4 show the corrected control cells.  Appendix H, "Versions", says what changed in 2.0.0, and Appendix I is the glossary. |
| The programmer's manual | `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` and `.pdf` | New.  It maps each part of the manual's theory to the code that implements it, for when you need to change the rod search, add an optimizer or read the control-cell code.  Its text cites the code by file and line number.  Source Appendices A to G, in `appendices/`, list the code of the `toybwr` package line by line, as it is at version 2.0.0, and a symbol table there gives the file, appendix and lines of each function, class and constant they cite.  The PDF holds the text and the listings in one document.  In the PDF, each citation is a link that takes you to the first cited line of the listing, and bookmarks list the sections and appendices.  `make_listings.py` regenerates the listings from the code, and `check_citations.py` checks that every line citation in the text still points at the right code.  Run them if you change the model's code. |
| The user guide | `docs/bwr-toy/user-guide/bwr-toy-user-guide.md` | How to build the model, score loadings, read results, check that the model is healthy, and use it from GA code.  Appendices A to F walk through the six use cases.  Appendix G is the glossary. |
| The glossary | `docs/glossary.md` | Every term the manual and the guide define. |
| The presentation | `docs/bwr-toy/presentation/` | A short narrated presentation of the model: 13 slides as a PDF (`toy-bwr-core-models-slides.pdf`), the narration (`narration.md`) and a narrated video (`toy-bwr-core-models.mp4`, about 9.7 minutes, 22 MB).  It describes version 2.0.0, with the corrected control cells, and every figure is drawn from the model by `make_slide_figures.py`. |
| The regression lock | `toybwr/tests/`, `tests/` | Tests that check your installation gives the released numbers. |
| Integration tests | `tests/test_cpga_usage_shim.py`, `tests/test_integration_workers.py` | Tests that check that GA code and benchmark scripts work with 2.0.0, including with worker processes. |

## Get started

1. Install the packages: `python -m pip install -r requirements.txt`.
2. Check that the model is healthy: `python -m pytest toybwr/tests`, then `python -m pytest tests`.
3. Score the reference loading: `python -m toybwr --reference`.

On a correct installation, step 2 gives 406 passed and 8 skipped, then 228 passed and 1 skipped.  The skips are expected: each one applies only to other model versions.  Step 3 prints `model: bwr-toy-2.0.0+data.4b40e548443b`, a cycle length of 717.4 EFPD and an SDM of 0.0141.

## What changes in your numbers

Version 2.0.0 makes two changes that move numbers: the hot blade worth and the control cells.  Every other data value and the solve method stay the same.  `cost` and `n_fresh` do not change.

### The hot blade worth

The hot blade worth is now **0.22 Δk on k-inf** (data key `control.rod_worth_hot_dk_inf`).  It was 0.16.  The new value matches the published literature.  The cold blade worth, used for the shutdown margin, stays 0.16.

On its own, this change moves cycle length and peaking the most.  Over 300 random loadings per core, it moves cycle length by up to 144 EFPD and the peak bundle power ratio by up to 1.70, both on the 764-assembly core.

### The control cells

The control cells are corrected.  This change is in the code; no data value changes.

- **Before 2.0.0,** the blades were shifted by one assembly from the core center, and every cell at the core edge had a blade.
- **In 2.0.0,** the blades are centered on the core.  In the quarter core, the center cell holds 1 node, each cell on a symmetry plane holds 2 nodes, and each interior cell holds 4 nodes.
- **An edge cell that holds fewer than four assemblies has no blade.**  Its nodes are never rodded, hot or cold, and it is never the stuck rod.

| Core | Cells in the quarter core | Cells with a blade | Never-rodded nodes |
|---|---|---|---|
| 240 assemblies | 22 (was 17) | 17 | 11 |
| 560 assemblies | 44 (was 39) | 39 | 11 |
| 764 assemblies | 62 (was 52) | 52 | 14 |

On its own, this change moves the shutdown margin and the stuck-rod k-eff the most, by a median of about 0.023 to 0.029 Δk.  It also moves cycle length by up to 86.5 EFPD and the peak bundle power ratio by up to 1.78.

The manual's Section 4.1 and Figure 1 describe the cells.  Figure 4 shows them on all three cores.

### The shutdown margin no longer decides feasibility

The shutdown margin (SDM) is computed as before.  In 2.0.0 it decides no loading's feasibility on any core.  A few random loadings still violate the SDM limit, but every one of them also violates the bundle power limit.  The bundle power limit is now the only limit that constrains a loading in practice.

- The reference loadings now meet the SDM limit.  Their SDM goes from −0.0093, −0.0043 and −0.0018 Δk to **+0.0141, +0.0212 and +0.0234 Δk** on the 240-, 560- and 764-assembly cores.
- They remain infeasible, now through bundle power alone.
- In the developers' samples of 300 random loadings, up to 5 of 300 violate the SDM limit on the 240-assembly core, 1 of 300 on the 560-assembly core and none on the 764-assembly core.  Before 2.0.0, about a third of random loadings violated it.

The manual's Appendix H.2 explains why: in earlier versions the stuck cell with the largest worth was the cell at the core center, which held 16 assemblies of the full core, and that cell no longer exists.

### Both changes together

The reference loading of the 240-assembly core now gives 717.42 EFPD, up from 700.69.  The reference loadings of the two larger cores keep their cycle length (880.43 EFPD).

Over 300 random loadings per core, from the model before 2.0.0 to 2.0.0:

| Core | Largest change in cycle length (median) | Largest change in peak bundle power ratio (median) | Feasible share, before → 2.0.0 | Kendall tau |
|---|---|---|---|---|
| 240 | 21.8 EFPD (5.0) | 0.28 (0.06) | 10.7% → 9.3% | 0.58 |
| 560 | 120 EFPD (7.9) | 1.03 (0.13) | 0% → 0% | 0.54 |
| 764 | 114 EFPD (14.5) | 1.62 (0.27) | 0% → 0% | 0.40 |

Kendall tau measures how alike the old and new orders of the same loadings are (1 means the same order).  Rankings move much more than under the hot worth alone.  On the 764-assembly core, only 13 of the best 30 loadings stay in the best 30.  Expect a different best loading on every core.  The manual's Appendix H, "Versions", gives the full comparison.

### For GA code

- **`cell` and `n_cells` keep their names and calls, but their values change.**  They now give the corrected cells, every cell with or without a blade.  For example, the 240-assembly core has 22 cells, of which 17 have a blade.
- **GA crossover regions follow the corrected cells.**  The reference GA and the CPGA draw their crossover regions from `cell` and `n_cells`, so they now cross over on the corrected cells, with no change to the GA code.  A seeded GA run follows a different path, even apart from the model's numbers.
- **`cell_bladed` is new.**  It is a boolean array, one entry per cell, that is True where the cell has a blade.
- **`cell_group` is −1 on a cell without a blade.**  A cell with a blade keeps its rod-group number.
- **The docstrings of `ssga/reference_ga.py` changed** to describe the corrected cells.  No code line in that file changed.
- **The version identifier is still `2.0.0`.**  A pre-release copy of 2.0.0, made before the control-cell correction, carries the same identifier.  If you scored anything on such a copy, rerun it on this release.

The user guide's Section 13.10 and the programmer's manual's Section 8 give the details.

## Changes that move no number

- **A package of its own.**  The model is now the `toybwr` package, separate from the GA code.
- **A version identifier.**  Every result carries `model_version`, for example `bwr-toy-2.0.0+data.4b40e548443b`.  The identifiers of the three cores are:

  | Core | Identifier |
  |---|---|
  | 240 assemblies | `bwr-toy-2.0.0+data.4b40e548443b` |
  | 560 assemblies | `bwr-toy-2.0.0+data.563ac062b072` |
  | 764 assemblies | `bwr-toy-2.0.0+data.7aee4f6596df` |

  `python -m toybwr --version` prints it.  The benchmark and reference GA scripts save it in their result files.
- **Input checks.**  Bad data files and bad arguments now give clear error messages.  The guide's Section 7 lists them.
- **Diagnostic keys.**  `n_solve_unconverged` and `search_converged` tell you if a solve hit its iteration cap or a rod search did not converge.
- **The regression lock.**  It compares your numbers with the released 2.0.0 baseline.  If a test fails, it tells you which output differs and by how much.
- **`benchmarks/analyze.py`** refuses to mix results from different model versions unless you pass `--allow-mixed-models`.  It also now draws its figures when every median of a problem is infinite.

## What you need to do

- **Rerun your comparisons once on 2.0.0.**  Results scored before 2.0.0 carry no identifier, so you can tell them apart.  Do not mix them with 2.0.0 results in one comparison.  The user guide's Section 13.9 and the manual's Appendix H.7 say what a rerun changes.
- **Save the identifier with every result** (guide Section 6.5).
- **To change the model's functions in a test, patch `toybwr.model`,** not `ssga.bwr_toy` (guide Section 13.4).
- **If your own code reads the control cells,** use `cell_bladed` to tell cells with a blade from cells without one, and do not assume every cell holds four nodes.

## Known limitations

- **Batch dependence.**  A loading's results depend slightly on the other loadings scored in the same batch.  On the 240-assembly core, every output stays within its reproducibility limit.  On the 560-assembly core, the relative powers go over the limit of 1 × 10⁻⁴, up to 1.9 × 10⁻⁴.  On the 764-assembly core, the relative powers reach 1.2 × 10⁻³, and the exposures at each state reach 1.3 × 10⁻³ GWd/t against a limit of 1 × 10⁻³.  The peak bundle power ratio, the constraint violation and the target exposure on that core are now within their limits; before 2.0.0 they were not.  No ranking changed in any batch tested.  The manual's Section 12.2 gives the full table and its advice: compare loading patterns only with others scored the same way, in batches of the same kind or one at a time.
- **Flux convergence on five 764-assembly maps.**  On the 764-assembly core, five deeply rodded hot maps at the beginning of the cycle converge less tightly than the flux check's 1 × 10⁻⁴.  They are the maps of stored loading patterns 330, 331, 332, 333 and 340.  The worst is 1.3416 × 10⁻⁴ from a warm start (pattern 340) and 1.2543 × 10⁻⁴ from a flat start (pattern 331).  k-eff stays within 1 × 10⁻⁶.  The model gives no per-loading signal of this.  The manual's Section 12.1 and Table 12-1 list all five maps.
- **The bundle power limit is a surrogate.**  The 9.0 MWt limit is not from a critical power calculation.  The manual's Appendix F explains it.
- **One-group physics.**  The diffusion parameters are one-group estimates, not published values.  The manual's Appendix E compares them with published two-group values.
- **No pin-level detail.**  The model gives bundle (node-average) powers only.

## Notable decisions

The project lead made these decisions during the work.  The manual gives the reasons.

- **The hot blade worth was raised to 0.22** to match the literature (manual Appendices H.1 and G.1).
- **The control cells were corrected and the fix was folded into 2.0.0.**  The project lead found the error in the original Figure 1.  The blades are now centered on the core, with no blade in a partial edge cell (manual Section 4.1).
- **GA crossover regions follow the corrected cells,** with no change to the GA code.  `cell_bladed` was added so GA code can tell the cells apart.
- **The new results were accepted as measured.**  No data value was retuned to make the SDM limit bind again.  The stuck rod keeps its symmetric-set definition (manual Section 4.9).
- **The five 764-assembly maps keep their measured values.**  They are documented rather than changed (manual Section 12.1).
- **The solve method stays as it was.**  Faster methods were tested.  None was adopted, because the only one that passed the flux check outright was slower (manual Appendix G).
- **Each loading is not converged on its own.**  Doing so would remove the batch effect but make one-at-a-time scoring 15 to 18% slower.  The batch effect is documented instead (manual Section 12.2).
- **The presentation was rebuilt on 2.0.0** before release, so its slides and video show the corrected control cells and the 2.0.0 numbers.
- **One final version.**  Internal steps were not released, so you rerun only once, on 2.0.0.
- **The model is kept separate from the GA code,** so other optimizers can use it.

## Follow-up list

None of these items changes a number or a pass rule.  They are planned for a later release.

1. **Four test failure messages still use internal check ids.**  You see them only if a solver-accuracy check or the batch-dependence check fails.  If you see one, report it to the developers with the list it prints.
   - `toybwr/tests/test_physics.py:1015`: `V-13 invalid: plain reference at its cap (<core>, <i>, <type>)`
   - `toybwr/tests/test_physics.py:1022`: `V-13 (a) failures on <core> (6.6: a finding with owner customer): <list>`
   - `toybwr/tests/test_physics.py:1233`: `V-13 (b) failures on <core> (6.6: a finding with owner customer): <list>`
   - `toybwr/tests/test_batch_dependence.py:75`: `a result key has no B-8.2 ceiling in this test` (only a developer who adds a result key can meet it)
2. **The data-copy message cites an internal document.**  `tests/test_bwr_toy_data_copies.py:21` ends with "(SPEC-TECH-001 5.5)".  You see it only if the two copies of a data file differ.  The guide's Section 9, "The two copies of a data file differ", tells you what to do.
3. **Some test names and descriptions say "B0".**  B0 is the baseline of the model before 2.0.0, stored as `_v0`.  The glossary defines it.  Examples are `test_b0_kept_unchanged` and `test_b0_metadata_has_no_step_fields`.
4. **The manual's PDF has no bookmarks.**  To find a section in `docs/bwr-toy/manual/bwr-toy-manual.pdf`, use its table of contents or its internal links.  The programmer's manual's PDF has bookmarks.

## Version history

| Version | Tag commit | Notes |
|---|---|---|
| 2.0.0 | `dbafa59` | This release.  Later commits on the branch change only tests, `benchmarks/analyze.py` and the documentation. |
