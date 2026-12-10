---
id: REV-M4.2a
type: review
author_role: qa-reviewer
milestone: M4.2a
version: 1
status: draft
owner: team
inputs: [SPEC-TECH-001 v6 (Section 4 row M4.2a; Sections 3.1 to 3.4, 3.8, 3.9; Section 9 tests 1, 8a, 9a, 10), BN-M4.2a, F-0008, F-0019, F-0042, F-0048, F-0067, PLAN-MS-001 v7, commit 436fc20 (detached worktree), commit 0b4b57b (test runs), results/]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer]
---
# QA review REV-M4.2a of M4.2a (commit 436fc20)
Verdict: **pass with fixes**

## Summary (first person)
I reviewed M4.2a at 436fc20 in a detached worktree (`/home/user/gatool-proto/qa-d0006/wt-436`, removed afterwards). I checked it against the M4.2a row of the technical spec and the rules that row assigns to M4.2a (R1 to R6, R8, R9 for the reference genome, R11 and R15 of Section 3.2), and against tests 1 (M4.2a's codes), 8a, 9a and 10.

The dispatch names technical v5 and says v5 did not change the M4.2a row from v4. My input is technical v6. Its M4.2a row says "Built at 436fc20 ... Accepted after QA's review REV-M4.2a has no open major", and its Section 3.2 lists the same rules for M4.2a. The v5 and v6 changes to R4 (loading override with W7), R5 (no exception caught) and test 9a's R4 and R5 cases are assigned to M4.2b. I did not count them against M4.2a.

The code does what the row asks:
- the user picks the fresh types per problem (`fuel.fresh_types`, `--fresh-types`);
- descriptors and loadings are read from the data file or the `[fuel.<type>]` table and recorded in the run file with their sources;
- the reference genome runs over the fresh types of the problem, with regions and normalizations from the default model;
- the five presets stay identical to the stored runs.

The full suite and the slow preset tests pass (run at 0b4b57b, which keeps every M4.2a file and test).

I raise one finding: **F-0109** (minor). Test 10 compares less than "bit-identical" asks: `specpga`'s genome, map and hall of fame, and every preset's history, are not compared. I found one more small problem (a NaN descriptor from the table is accepted) but had no finding ID left; it is described under Findings raised. Neither is a major, so the fix is F-0109.

## Spec compliance
Against the M4.2a row and Section 3.2:
- **R1, R2 (keys and names).** `DATA_DESCRIPTORS` is the three keys in order, and a test checks it against `toybwr.checks.DESCRIPTOR_KEYS`. `[fuel.<type>]` accepts only the descriptor and loading keys. `u235_wt` and `n_gd` give E6 with the new names. `DEFAULTS["fuel"]` uses `enrichment_wt_pct` and `n_gd_rods`, and `fuel3.toml` moved to the new names.
- **R3, R4 (values, cross-check).** Data file first, then table, else null with source `"missing"`. Equal as floats passes (12 = 12.0, tested); a conflict is E12 (b). Non-numbers and booleans are E12 (e); for loadings, negatives and infinities are too. A user row for a type not in the data file is E6; the default A and B rows are ignored on a file without A and B (tested).
- **R5, R15 (loadings).** On toybwr 2.1.0 the loadings come from the table only. The F-0067 `try ... except ValueError` is M4.2a's interim form. Technical v6 R5 tells M4.2b to delete it, and the build note lists it.
- **R8 (fresh types of the problem).** `fresh_types_in_file_order` re-orders toybwr's sorted list to data-file order. The default `spe.frozen_design` is the first fresh type (a test uses a data file with B before A). E15 and E12 (d) are separate.
- **R9 (reference genome, one type).** A drawn move 0 is drawn once more among moves 1 to 5, only when there is one fresh type. A test checks this against the same random stream drawn by hand.
- **R11 (record).** `fuel.fresh`, `descriptors`, `loadings` and `source` are written into the configuration and the run file. They are left out of the hash and of W3 (tested). `check` prints them with their sources.
- **Selection errors.** E13, E14 and E16 come before any model is built; E16 is found by `inspect.signature`. E8 carries toybwr's message, with or without a selection. E17 (interim) refuses `cp` with a selection until M4.2b.
- **Section 3.9 (`Layout`).** It takes `region_model` and `fresh_types`, with defaults that leave the module unchanged. `n_fresh_by_type` is over the fresh types. `cap1` and `cap2` come from `m`'s burned inventory.
- **Section 3.3.** `fom.window(m)` reads the window from the model; `make_fitness` takes its normalizations from `m0`.

I checked several cases by hand with `gatool check`, and each gave the expected code and exit code 2:
- `--fresh-types ,` gives E14;
- `--fresh-types a` gives E13, listing the data file's 42 types;
- `--fresh-types all --variant cp` and `--fresh-types E45G4 --variant cp+spe` give E17.

The interface departure the build note lists (`model0` as a keyword after the existing arguments, not in second place as Section 3.4 writes) is recorded with its reason. It changes no behaviour, so I raise nothing.

## Quality and security
- Input handling at the trust boundary: every `[fuel]` key is checked (E6), and values are type-checked (E12 (e)). `file_types` reads the data file's names with its errors caught, so a bad path ends in E8 with toybwr's message, not a crash. No secrets. Nothing is written outside the output folder.
- One gap: a NaN given in the table for a descriptor is accepted (see Findings raised).
- `test_presets.py` compares less than test 10 asks (F-0109).
- Read beyond the change: the callers of `run_seed`, `RefGenome`, `make_fitness` and `Layout` (`runner._seed`, `loop`, `genomes`, the tests), and `validate`'s E6 path for `[fuel]`. In the run file, `n_fresh_by_type` is keyed by the genome's `fresh` list. The module-level `n_A` and `n_B` of `reference_ga.evaluate_population` count `m.types[0]` and `[1]`. These are A and B in every model toybwr builds (it sorts the types and keeps the burned A and B), and gatool's run file does not record them.
- I checked the preset identity again at the next commit: `cpga` seed 0 at 436fc20 differs from the stored run in no history value, and from the same run at 0b4b57b only in `n_feasible` (M4.3a's Delta 10), the output folder, the commit and the time.

## House standards (docstrings, voice, terms)
- Every new function in `gatool/fuel.py` has a docstring with Args, Returns and Raises. So do the changed `validate`, `RefGenome.__init__`, `make_fitness`, `fom.window` and `Layout.__init__`. The module docstring of `fuel.py` defines its terms: selection, fresh types of the problem, descriptor, assembly loading, the table, `m` and `m0`.
- Three `shortcut:` markers name their limit and their trigger (M4.2b): `settings.py` E17, the old gene's range, and `fuel.py` `old_gene_values`. Their limits are not crossed at M4.2a.
- Two comments are out of date after technical v5 and v6, and M4.2b rewrites them: `fuel.py` line 28 still calls `LOADING_KEYS` "Provisional", and the module docstring says the table "never replace[s]" the data file (v6 R4 [D15] lets a table loading override). This is a note for M4.2b, not a finding: the code at 436fc20 matches the spec it was built to (v4).
- BN-M4.2a is in the first person and plain.

## Notebook audit (reproduced: not assigned)
M4.2a has no calculation notebook; the build note says so, and none is needed for wiring and identity tests.

## Test coverage
- **Test 1, M4.2a's codes:**
  - E6 for unknown keys, revision 2's names and an unknown type (5 cases);
  - E8, with and without a selection;
  - E12 (b) for a descriptor (data file against table) and for a loading (through a model subclass with `fuel_loadings`);
  - E12 (d);
  - E12 (e), 5 cases covering text, bool, negative, infinite and a text loading;
  - E13 (4 kinds), E14, E15 and E16 (a monkeypatched old `ToyBWR`);
  - the interim E17.

  All are present and pass.
- **Test 8a:** the seven checks it names, all present and passing:
  - `ref`, `af`, `ss`, `af+ss` under a Gd-only and a mixed selection on 240, 560 and 764;
  - regions equal to the default model's;
  - fresh bundles of selected types only, in every cycle;
  - an identifier with the selection part, also for an explicit `["A", "B"]`;
  - 11 steps and 1076.087 EFPD on a library selection, 7 steps on `["A", "B"]`;
  - the one-type redraw against a hand-drawn stream;
  - the default problem's draws unchanged.
- **Test 9a (M4.2a's part):** R1, R3, R4, R5 (table on 2.1.0, a model with loadings, a raising model per F-0067), R8, R11 and R15 all have a test.
- **Test 10:** the five presets, seeds 0 and 1, pass with `GATOOL_SLOW=1` (5 passed, run once at 0b4b57b). But the test does not compare everything "bit-identical" covers (F-0109): `specpga`'s stored genome, map and hall of fame, and every preset's per-generation history. I checked that the history's `best_F` and `mean_F` of `cpga` seed 0 do equal the stored ones at 436fc20 and at 0b4b57b. So the code is right today; the guard for M4.2b and M4.1d is thin.
- **Full suite at 0b4b57b:** 482 passed, 9 skipped, 1 deselected. I deselected `test_workers_same_result` because it starts 4 workers, over my 2-process budget. The build note reports that it passed before the commit.

## Load and lean (the load I assumed; lean findings)
I assumed one person running a script or a batch of long runs, with at most 4 worker processes on one machine and a local file system (plan v7, Section 7.3).
- `check_selection` finds a duplicate with `list.count` (O(n²) over at most 42 names), and `resolve_fuel` loops over 42 types × 5 keys once per validation. Both are negligible.
- Lean: `fuel.py` is the module Section 3.2 asks for. The R3 helper `_value` is shared by descriptors, loadings and the old gene. `fom.window` is one line, and Section 3.3 assigns it to M4.2a; only tests call it until M4.3b, which is planned. I found no dead code, no unused option and no new dependency.

No lean findings.

## Findings raised
- **F-0109** (defect, minor, Engineer): test 10 does not compare `specpga`'s stored genome, map and hall of fame, or any preset's history. A change to them passes. Fix: add `specpga` to `test_best_design_presets`' list, and compare the history's `best_F` and `mean_F` (not `n_feasible`).
- **Not raised for lack of an ID (for the Team Lead to file; F-0109 and F-0110 were the IDs I had):** a NaN descriptor from the table is accepted. `--set fuel.A.gd2o3_wt_pct=nan` passes `validate` with no error: `_number` accepts a float NaN, and the finite check applies only to loadings. The record then holds NaN with source `"table"`, and the strict-JSON run file writes it as null with source `"table"`. On a data file whose `enrichment_wt_pct` or `n_gd_rods` is null for a fresh type, the same NaN would reach the old gene's values and bounds. The range check `len({...}) < 2` counts a NaN as a distinct value, so it passes. Expected: E12 (e) for a non-finite descriptor too (one condition in `_value`: test `math.isfinite` for every value, not only for loadings). Severity: polish on the released files, where only the record is wrong. A wrong conflict message ("nan differs from 4.2") is the only other effect there.
