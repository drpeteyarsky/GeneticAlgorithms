---
id: REV-M4.2b
type: review
author_role: qa-reviewer
milestone: M4.2b
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v6 (Section 4 rows M4.2b and M4.1d; Sections 3.2 R4, R5, R7 to R10, R12 to R14; 3.4; 3.10; Section 8 item 4; Section 9 tests 1, 3, 4, 8b, 9a, 9b, 10, 18; Section 12 risk 3a), PLAN-MS-001 (milestones), BN-M4.2b, BN-M4.1d, BN-M3.5b, CALC-M4.2b-LOADING-GENE-GAUSSIAN, CALC-M3.5b-LOADING-GENE-DRAW, toybwr 2.2.0 interface note, REV-M4.2a, REV-M2-spec, F-0026, F-0054, F-0065, F-0066, F-0086, F-0095, F-0112, F-0116, commit eb8ba5c (detached worktree), results/, /home/user/gatool-proto/m3.5/proto_out35b (read only)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, release-manager]
---
# QA review REV-M4.2b of M4.2b (commit eb8ba5c), with a check of the M4.1d merge
Verdict: **pass with fixes**

## Summary (first person)
I reviewed M4.2b at `eb8ba5c` in a detached worktree, `/home/user/gatool-proto/qa-m4.2b`, which I removed afterwards. I checked the work against these parts of technical v6:
- the M4.2b row of Section 4;
- Section 3.2, rules R4, R5, R7 to R10 and R12 to R14;
- Sections 3.4 and 3.10;
- Section 8, item 4 (the W1 gene condition);
- Section 9, tests 1 (the M4.2b codes), 3, 4, 8b, 9a (the R4 and R5 cases), 9b, 10 and 18.

The Team Lead accepted two interface differences as behaving the same as the spec, so I did not count them: there is no `gene_table` (`pickable()` is used instead), and `CPGenome` takes `model0` as a trailing keyword.

The milestone does what the row asks:
- **The default gene.** The CP fresh gene is now the assembly loading gene by default. It has the library-wide scale and the even first-generation draw in R13's random-number form.
- **The presets.** The `cpga` and `specpga` presets stay on the old gene, and `cpga` is still identical to the stored runs.
- **The new rules and codes.** The override with W7, E12 (a) for each gene, E17, W6, E4 for one pickable type and the W1 gene condition are built and tested.

Every test I ran passes:
- the full suite;
- the slow preset tests;
- the slow toybwr 2.2.0 tests.

**Reruns.** All three match:
- M3.5b's even-draw `cp` seed 0 matches the prototype in every design figure.
- One seed of the Gaussian check matches the notebook.
- The M4.1d merge checks match.

I raise one finding:
- **F-0125 (minor).** The run file's hall of fame still writes CP genomes with the module's `u` and `d` keys, not with R12's `fresh` record, so loadings appear under the old gene's names.

Nothing is major, so the verdict is pass with fixes. I close F-0116, F-0026 and F-0112.

**Terms used here:**
- **Loading gene:** the CP fresh gene whose two values per location are the U-235 and Gd2O3 loadings, in kg per metre.
- **Old gene:** revision 2's gene (`enrichment_wt_pct`, `n_gd_rods`).
- **Pickable type:** a fresh type the snap can load (R14).
- **Even draw:** the loading gene's first-generation draw. Each location gets one pickable type, each with probability 1/k (R13).

## Spec compliance
**M4.2b row and Section 3.2.**
- **R4, the override with W7 [D15].** `fuel._value` uses the table's loading where both sources give one. It adds one W7 per type and key, naming both values, and sets source `"table"`. An equal value keeps source `"data"` and gives no warning. The bounds are taken after the override (`test_loading_override_w7` checks that the bound widens to 9.5). Descriptors keep E12 (b).
- **R5.** Loadings are read from each record of `m0.data["fuel_types"]` with the same helper as descriptors. No toybwr method is called, and the `try ... except` is gone. `test_loadings_from_records` patches `fuel_loadings` to raise and still passes. On the released files the records equal `fuel_loadings()` (`test_released_file_loadings_equal_fuel_loadings`).
- **R7.** With `loading`, the names are `LOADING_KEYS` and the values are the fresh types' loadings. With `enrichment_gd`, the names are exactly `OLD_GENE`, and a missing value is E12 (a). On the released 2.2.0 file, where A and B carry `gd2o3_wt_pct` 5.0 and 3.75, the `cpga` gene is A (4.2, 8), B (3.6, 5), with bounds [[3.6, 4.2], [5, 8]]. E17 for the old gene with a selection is found before any model is built, and it also fires for `--preset cpga` with a selection.
- **R8.** The default `spe.frozen_design` is the first pickable fresh type. In my probe, with B given A's loadings, A became unpickable (B is cheaper), and the default frozen design was B.
- **R9.** `mutable_parts` and `specpga.open_parts` leave out the fresh parts when there is one pickable type. The mutated debut keeps its fresh draws (`test_mutated_debut_keeps_its_draws_with_one_type` compares the next random numbers with a two-type run). E4 fires for a first SPE stage of `["fresh"]` with one pickable type. I probed `["fresh", "dmax"]` and `["dmax", "fresh"]`: no E4, as R9 says ("opens only `fresh`").
- **R10.** The snap and the step use the squared scaled distance, with `pref` = (cost, data-file index) as the tie order, compared exactly. The step masks every type whose two values equal the current type's. The default problem's step has one candidate, so the presets' numbers are unchanged (test 10 passes).
- **R12.** The reported and fittest genomes are written as `{dr, dth, fresh: {name: values}, dmax}`, and the map gains `design_type`. **The hall of fame is not converted (F-0125).**
- **R13.**
  - The loading gene's bounds are the data file's minimum and maximum over every type, and they are the same under two selections.
  - The old gene's bounds are taken over the fresh types of the problem.
  - A zero range is scaled as 1.
  - `cpga.fresh_draw` takes two `rng.random(n)` arrays and gives each location the type index `min(floor(v·k), k−1)` over the pickable types. It is used in `random_genome`, in the SPE `init_population` when `fresh` is open, and in the random debut. It is not used in the mutated debut or for closed genes.
  - The old gene keeps `rng.uniform`.
  - There is no third gene value: `loading_even` is E7. There is no run-file key for the draw: the gene record holds exactly the five keys of R11.
- **R14.** Types are grouped by their exact pair of values. The cheapest type, then the first in data-file order, is picked; the rest go into `unpickable`, with one W6 per group. A named unpickable frozen design is named in that W6. The pick in `fuel.py` uses the data file's `cost_Musd` in data-file order, the same key as the snap's `pref`, so the record and the decoder agree.

**Section 3.4.** `CPGenome` passes the gene's design, bounds, `one_pickable`, `pickable` (for the loading gene only) and `ref_model` to `CLayout`. It builds `fresh` from `fuel.fresh`.

**Section 3.10.** `CLayout`'s new arguments default to revision 2's table, so the module tests (`tests/test_cpga.py`, `tests/test_specpga.py`) pass unchanged. The label check runs only for revision 2's table. The `design_ud=` keyword is gone; I searched the tree, and nothing outside the archived `.quickdev` bundle used it.

**Section 8, item 4 (W1 gene condition).** `verified_240` takes the gene. A `cp` run counts only with `enrichment_gd`. `--preset cpga --set cp.fresh_gene=loading` warns W1 and W3. `--variant cp --set cp.fresh_gene=enrichment_gd` warns W3 only. The run file's `verified` flag follows the same rule.

**M3.5b rerun (BN-M4.2b: F_ref 799.424513, A 10 / B 11).** I ran `python3 -m gatool run --variant cp --seeds 0 --workers 1` at `eb8ba5c`, in 119 s. The reported design has F_ref 799.424513, EFPD 479.63, cost 25.10 and {A 10, B 11}, as the build note says. I compared the run file with `/home/user/gatool-proto/m3.5/proto_out35b/genecmp/cp_even/run_seed0.json` using my own script. Reading the product's `fresh` as the prototype's `u` and `d`, the following are identical:
- the reported and fittest genomes, maps and every other field;
- the hall-of-fame F values;
- `n_eval` (4521);
- the gene's design and bounds.

The only differing history column is `n_feasible`, which M4.3a redefined. **Matches.**

**Gaussian information check, one seed.** I ran `--variant cp --set cp.mutation=gaussian --seeds 0` and ran the notebook's Cell 2 script on it. It gives F_ref 799.453, EFPD 529.3, cost 26.20, PBPR 1.0197, SDM +0.0359 and {A 10, B 12} (share 0.455), as the notebook's seed 0 row says. Cell 3 gives 0.1480 from A and 0.1635 from B, as the notebook says. **Matches.**

**M4.1d merge check.**
- `git diff 576c314 eb8ba5c -- toybwr` is empty, and the `toybwr/` tree is `690f793` at both commits.
- `MODEL_VERSION` is 2.2.0.
- The three default-problem identifiers are:
  - 240: `bwr-toy-2.2.0+data.ad4809074f80`;
  - 560: `bwr-toy-2.2.0+data.dcbc85aa4eff`;
  - 764: `bwr-toy-2.2.0+data.8493e4f321f0`.

All agree with BN-M4.1d and technical Section 4.

**F-0054 (for its finder).** Test 9b's pinned-gene case (`test_old_gene_pinned_on_file_with_gd2o3`) and test 10 (`cpga`, `reference`, `afga` and `ssga` seeds 0 and 1 against the stored runs; `specpga` skipped by decision #16) pass, and **I raise no finding on either**. F-0054 can close. One note: REV-M4.2a's F-0109 (test 10 does not compare the history) is still open and separate. The history `best_F` and `mean_F` of `cpga` seed 0 are compared in test 18's slow case, which passes.

## Quality and security
- No secrets, no network and no new dependency. Inputs from the table and the data file are validated at the trust boundary. Every value must be a finite number, and a loading must be non-negative (F-0116). An unknown `cp.fresh_gene` is E7, and `cp.fresh_gene` without `cp` is E6 (my probes).
- A NaN in a data-file record is refused by toybwr's own load check, so it never reaches the tool (my probe).
- I read the callers of every changed function:
  - `CLayout`: `CPGenome` and the module scripts;
  - `snap_design` and `_step`: decoder, mutation and specpga;
  - `verified_240`: validate and runner;
  - `variant_defaults`: resolve;
  - `resolve_fuel`: validate.

  I found no broken caller. `runner.py` has one more writer of genomes, the hall of fame (F-0125).
- `CLayout` raises `ValueError` for an empty `pickable`. `validate` cannot produce that, because R8 always leaves at least one pickable type.

## House standards (docstrings, voice, terms)
- Every new or changed function has a docstring with its arguments, return value and errors: `fresh_draw`, `_scaled`, `pickable`, `genome_record`, `variant_defaults`, `CLayout.__init__`, and the test helpers. `fuel.py`'s module docstring defines selection, descriptor, assembly loading, old gene, table, pickable, m and m0.
- The comments explain why, for example:
  - the second `random(n)` array is drawn only to keep the stream in step;
  - a zero range is scaled as 1;
  - the tie order follows R10.
- M4.2a's out-of-date comments ("provisional" loading keys; "never replaces") are rewritten.
- The `settings.py:69` `shortcut:` names its limit and its trigger. The three M4.2a shortcuts are removed, as their triggers said.
- The build note is first person and plain. One note, not a finding: its "How to run" deselects `tests/test_integration_workers.py::test_workers_same_result`, but that test lives in `tests/gatool/test_wiring.py`. Pytest ignores the unknown id silently, so the command runs the 4-worker test. That is how my own run included it (see Test coverage).

## Notebook audit (reproduced: yes, one seed, as assigned)
`build/calcs/loading_gene_gaussian.md` (CALC-M4.2b-LOADING-GENE-GAUSSIAN):
- **Sections.** It has every section: header table, purpose, inputs and sources with units, assumptions and limitations, method, cells with code and output, results with sanity checks, conclusions, and how to reproduce.
- **Inputs.** Each input has a source and units. The loadings and bounds are from the data file and R13.
- **Assumptions.** The limits are stated: five seeds, the 240 default problem only, reported designs only, and Cell 3's step model.
- **Code.** Each cell is explained.
- **Reproduced.** I took Cells 2 and 3 from the notebook as written and ran them on my seed 0 run, from my worktree. They give the notebook's numbers. My Python 3.13.18 and numpy 2.5.3 match Section 9's environment.
- **Link to risk 3a.** The purpose cites plan v7 risk 3a and the 0.7 threshold. Conclusion 1 states the result against it: 0.472, not above, so no finding and risk 3a does not occur on this problem. This agrees with technical Section 12, row 3a, and with the M4.2b row.

I did not have the C13 template text itself among my inputs. I audited against B0.2 item 4 and against the section list of the earlier M3.5b notebook, which this one follows heading for heading.

## Test coverage
**Runs (once each, at `eb8ba5c`).** I did not judge timings.
- **Full suite:** 532 passed and 10 skipped, in 508.7 s. **Not as assigned:** I copied the build note's deselect id, which does not exist (see House standards), so `tests/gatool/test_wiring.py::test_workers_same_result` was not deselected. It ran, using 4 workers for its short configuration for a short time, and it passed. That accounts for the one test more than BN-M4.2b's 531. The 10 skips are: the slow cases, the `specpga` identity case (decision #16), three `no_adjacent_once` cases of the reference genome, and the adapter tag case.
- **`GATOOL_SLOW=1 tests/gatool/test_presets.py`** (2 workers): 4 passed and 1 skipped (`specpga`, decision #16).
- **`GATOOL_SLOW=1 tests/gatool/test_toybwr220.py`:** 16 passed.

**Do the tests test the spec?**
- **Test 1 (M4.2b codes).** Each code is covered:
  - E4 for one pickable type: `test_one_type_keeps_genes_and_skips_fresh_mutation`.
  - E12 (a) for each gene: `test_e12_missing_descriptors` (loading gene, every type named) and `test_e12a_old_gene_missing_value`.
  - E17, from the loading gene and from the preset: `test_e17_old_gene_with_selection`.
  - W6, with the frozen design: `test_w6_identical_values_and_frozen_design`.
  - W7: `test_loading_override_w7`.
  - W1 and `verified` with the gene: `test_w1_and_verified_follow_the_gene`.
- **Test 3.** `test_every_core` runs the 12 combinations at the defaults on 240, 560 and 764 and checks one identifier per core. It also checks that `cp` uses the loading gene.
- **Test 4.** `test_fuel_library` uses three- and four-type libraries made from the released records. It checks one count per type and the library's bounds.
- **Test 8b.** The six `cp` combinations run under a Gd-only and a mixed selection on each core. The test checks the reference state, the fresh types within the selection, and 8 against 12 depletion states.
- **Test 9a (R4, R5).** The record route, the override, W7, the bounds after the override and the finite-value checks are all tested.
- **Test 9b.** Every item of the row is tested:
  - the even draw's counts (within 4 standard deviations), its values and that unpickable types are never drawn;
  - where the draw applies (a spy on `fresh_draw`);
  - the random stream on the default problem, a selection and one type;
  - the old gene's uniform draw;
  - the snap and step ties on three types;
  - the step skipping identical values;
  - the one-type rules, the debut's draws and E4;
  - W6 and the frozen design;
  - the pinned old gene;
  - the `fresh` record.
- **Test 10.** `test_presets.py` reads `u` and `d` back from `fresh`, as R12 says.
- **Test 18.** It gains the F-0095 case: the loading gene on a 2.1.0-format file stops with E12 (a), and runs with a full table.

**Thin spot.** `test_genome_record_in_run_file` checks only the reported and fittest genomes, not the hall of fame. That is why F-0125 passes the suite. The fix is part of F-0125.

## Load and lean (the load I assumed; lean findings)
**Load.** I assumed one person running a script, with at most a few worker processes. Each seed is independent. Nothing new is shared between processes, and nothing grows without bound:
- the even draw is vectorized;
- the snap is vectorized over the population;
- the W6 grouping is linear in the fresh types.

**Lean.** I have no lean findings.
- `pickable` (a five-line helper) and `genome_record` are each used where the spec needs them.
- `_scaled` removes the old near-copies of the scaling in `snap_design` and `_step`.
- M4.2a's `old_gene_values` and its shortcuts are deleted.
- `gene_table` was not written; it is accepted.
- No new dependency.

## Findings raised
- **F-0125** (minor, defect, routed to the engineer). `gatool/runner.py:213` writes hall-of-fame genomes with `g.as_dict()`. So a `cp` run file holds loadings under `u` and `d` in `hof`, while its reported and fittest designs use R12's `fresh` record. Fix: use `comp.genome_record(g)` there, and extend `test_genome_record_in_run_file` to check `hof`.

**Status changes as the finder** (each with a dated Resolution paragraph):
- **F-0116** closed: non-finite values are refused for descriptors and loadings, tested, and probed.
- **F-0026** closed: E12 (a) is per gene, and the one-type problem keeps its genes, tested.
- **F-0112** closed: moot. There is no 2.1.0 route for the loading gene in the code or the tests, and M4.2b is built on 2.2.0.

**Noted for the Team Lead, not raised:**
- **F-0054:** test 9b's pinned case and test 10 pass with no finding (see Spec compliance).
- **F-0109** (from REV-M4.2a) is still open.
