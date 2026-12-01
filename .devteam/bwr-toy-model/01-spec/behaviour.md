---
id: SPEC-BEH-001
type: spec-behaviour
author_role: architect
milestone: M2.7
version: 3
status: in-review
owner: customer
inputs: [BRIEF-001 (v5), UC-001, SPEC-BEH-001 (v2), SPEC-TECH-001 (v3), EXT-CPGA-001, CALC-002 (v2), PLAN-MS-001 (v2), F-0021, F-0022, F-0023, F-0080, F-0125, F-0126, "decision #11", D-0007]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Behaviour specification: toy BWR core model, hardened for GA comparisons

## 0. Change notes

### 0.1 Version 3 (dispatch D-0007, milestone M2.7, 2026-12-01)

I revised this layer for brief v5 and Pete's decision #11: "I'd like to keep the toy model separate from the GA in our development stream." Brief v5 records it as AC-15 and answers Q1. I did not read `log/decisions.md`; I took the decision text from brief v5 (AC-15 and Q1) and the Team Lead's D-0007 assignment.

| Change | Items | Basis |
|---|---|---|
| The model is its own package, `toybwr`, usable and testable without the GA code; `ssga.bwr_toy` stays as a thin way in for GA code | B-2.6 rewritten; new section 17 (B-12.1 to B-12.9) | decision #11, AC-15 |
| "The model" now means the `toybwr` package, its data files and its manual | 1.1, 1.2, 1.3 | decision #11 |
| The model's own command line, `python -m toybwr` | B-3.8 (new) | decision #11 ("used on its own") |
| The whole suite still runs with one command; the model's tests also run alone | B-5.1 | AC-15 ("tested on its own"), AC-5 |
| The version can be read through either name | B-5.3 | AC-10, AC-15 |
| The data files are at the model's own location and at the old `ssga/data/` paths | B-4.1, B-5.6, B-12.6 | AC-2, AC-15 |
| The two ready-made problems are GA code and stay in `ssga.bwr_toy` | B-1.7, B-4.5 | decision #11 (GA glue stays on the GA side) |
| Section 16: Q1 shown as decided; F-0081 removed (closed: brief v5's constraint line now carries the decision #3 hot worth); F-0125 and F-0126 added | 16 | decision #11; brief v5 |
| B-0.2: the note on brief v3's constraint line is removed, because brief v5 has the decision #3 wording | B-0.2 | brief v5 |
| Traceability: AC-15 added; Q1 now points to the package items | 15 | AC-15 |

Two of the new items depend on choices only Pete can make. F-0125 asks where the separate model lives and what it is called; F-0126 asks whether `ssga.bwr_toy` stays as a permanent, silent way in. I wrote both with the recommended option (A) and marked them pending. No item in this version changes a number the model computes.

### 0.2 Version 2 (dispatch D-0005, 2026-12-01)

I revised this layer for brief v3. Every behaviour change below rests on a decision Pete made, as recorded in `log/decisions.md` and carried into brief v3 and the D-0005 assignment. I did not read the decision log itself; I took the decision texts from brief v3, the triage notes of F-0001, F-0002, F-0003, F-0005 and F-0041, and the Team Lead's assignment.

| Change | Items | Decision |
|---|---|---|
| Physics may change only through approved changes, one at a time, each with its own model version, baseline and before/after report for Pete | B-0.1, B-8.2, B-8.4 to B-8.9 (new section 11) | #3, #4, #9 (AC-1 as amended in brief v3) |
| Hot blade worth raised to a literature value; cold worth unchanged | B-0.2, B-7.2, B-7.5 (new) | #3 (AC-11) |
| Bundle power limit: 9.0 MWt stays; the docs call it a surrogate and add a CPR-equivalent note | B-7.3, B-11.6 (new) | #5 (AC-13) |
| AC-9 is a speed-up goal, not a "no slowdown" rule; the 10% budget applies to the other hardening work; accuracy allowance for a faster solve | B-10.1 rewritten; B-10.2 to B-10.8 (new) | #4, #8, #9 (AC-9) |
| Diffusion-parameter appendix | B-11.5 (new) | #6 (AC-12) |
| Research rationale in the manual | B-11.7 (new) | #10 (AC-14) |
| The pending marks for F-0001 and F-0005 removed | B-7.2, B-7.3 | #3, #5 |
| [pending F-0021], [pending F-0022], [pending F-0023] kept, with my recommended option written in | B-1.9, B-1.10, B-6.5 (new) | still open for Pete at the M2 gate |

Two smaller edits align the layer with the brief's existing words, not with a new decision: B-2.3 now names every existing test file, including `tests/test_ssga.py` (AC-2 says "the existing tests pass"); and the traceability table now covers AC-11 to AC-14.

## 1. About this layer

### 1.1 Purpose
This layer says what a GA developer, or Pete, can do with the hardened toy BWR model and what they will see. It covers use cases UC-001 to UC-006 and acceptance criteria AC-1 to AC-15 of the brief (BRIEF-001 v5). Every item has a tag B-x.y so that tests and reviews can point to it. The customer (Pete) owns this layer; the team changes it only on a decision recorded in `log/decisions.md`.

### 1.2 How to read it
- "I" in an item is the GA developer (or Pete, where the item says so).
- "The model" is the toy BWR core model: the Python package `toybwr`, its three data files and its manual. GA code reaches the same model through `ssga.bwr_toy` (section 17). **[pending F-0125]** for the package's place and name; I wrote the recommended option A (a folder `toybwr/` in this repository).
- "The GA code" is the package `ssga`: the reference GA, the CPGA, the SSGA, the test problems and the benchmark harness.
- An item marked **[pending F-00xx]** depends on a decision Pete has not yet made. I wrote it with the option I recommend; the finding lists the other options.
- The technical layer (SPEC-TECH-001) says how each item is met. The traceability table in section 15 links each item to the brief and to that layer.

### 1.3 Terms
- **Loading (loading pattern):** which fuel assembly sits in each core position.
- **Population (batch):** several loadings evaluated in one call.
- **Random keys:** one number per candidate assembly; sorting them decides which candidates are loaded and where (Bean 1994, cited in the manual).
- **k-inf:** the neutron multiplication of one assembly type in an infinite lattice, with no leakage.
- **k-eff:** the neutron multiplication of the whole core, with leakage.
- **pcm:** one hundred-thousandth (0.00001) of k-eff. 20 pcm is 0.0002 in k-eff.
- **Coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction):** the way the model computes k-eff and the power shape. Each assembly is one node of a one-group, two-dimensional diffusion problem, and neighbouring nodes are coupled by a plain finite-difference term. There is no correction from a finer (nodal or transport) solution.
- **CMFD:** Pete's shorthand for the solve above. In the reactor physics literature, "CMFD" usually means something else: an acceleration method whose coupling terms are corrected to match a nodal or transport solution (Smith 1983; literature review RES-LIT-001, section 7.1). In this project, "CMFD" means only the plain solve defined above (F-0003).
- **Solve method:** the numerical procedure that finds k-eff and the flux of the coarse-mesh problem (today: power iteration with Chebyshev acceleration). Changing the solve method does not change the problem being solved; changing the discretisation (for example to a nodal method or a finer mesh) does.
- **Node-average (bundle) power:** the relative power of one assembly, averaged over the assembly. The model computes only this; it does not reconstruct pin powers or powers inside an assembly.
- **Blade worth:** how much a fully inserted control blade lowers the k-inf of the assemblies next to it, in Δk on k-inf. "Hot" is at operating conditions (about 45% void); "cold" is at shutdown.
- **Shutdown margin (SDM):** how far below critical the cold core is with the highest-worth control rod stuck out.
- **Version identifier:** a short text string that names the model version and the data file that produced a result.
- **Model version:** the version number inside the version identifier. A new model version that changes the numbers is a new major version.
- **Regression baseline:** the stored outputs of one model version for a fixed set of loadings, which later runs are compared with.
- **Before/after report:** the comparison Pete receives for each approved change, showing old and new outputs side by side (B-8.6).
- **Speed-up:** the time to evaluate a population with the old solve method divided by the time with the new one. 1.5x means the new method takes two thirds of the time.
- **Package:** a folder of Python code that is imported by one name, here `toybwr` (the model) or `ssga` (the GA code).
- **Adapter (compatibility layer):** the module `ssga.bwr_toy`. It holds no model code of its own; it hands GA code the model's objects under the old names, and it holds the GA-specific parts (the ready-made problems and the shared model the GA harness uses).

## 2. Constraints I must respect (from the brief)

- **B-0.1** The model computes the same physics as today, except for the changes Pete has approved: the hot blade worth (decision #3) and the solve method (decisions #4, #8, #9). Each approved change comes in on its own (section 11). The team changes no other number the model produces unless Pete approves it (AC-1, Out of scope).
- **B-0.2** These physics choices stay: the 240-assembly core is primary and the 560- and 764-assembly cores are in appendices; hot k-inf at about 45% void with no void feedback; Haling-target, octant-symmetric rod insertion; blade worth applied on k-inf in proportion to the insertion fraction, with a cold worth of 0.16 and the hot worth of B-7.5 (decision #3); thermal limit of peak bundle power over 9.0 MWt; and the reference loading with a 40% reload, a fresh/once-burned interior checkerboard, burnable absorber in all bundles and twice-burned fuel on the periphery (brief v5 constraints).
- **B-0.3** The model runs with Python 3, numpy and scipy only (the project's `requirements.txt`).
- **B-0.4** No new physics (void feedback, CPR or R-factor, new fuel types, 3D), no pin-power or subnodal reconstruction (decision #8), and no change to any GA.
- **B-0.5** The CPGA thread is using the model now. Nothing it uses may stop working (see B-2.x and B-12.4).
- **B-0.6** The model imports nothing from the GA code (AC-15). The GA code reaches the model through `ssga.bwr_toy` (section 17).

## 3. Scoring a population inside a GA (UC-001)

- **B-1.1** I can build the model with one call, as `toybwr.ToyBWR()` or, in GA code, `ssga.bwr_toy.ToyBWR()`; both are the same model. With no argument it uses the 240-assembly data file. With a path it uses that data file.
- **B-1.2** I can evaluate loadings given as random keys: I turn a (P × number of candidates) array of keys into a (P × number of positions) array of loadings with the model's decoder, then evaluate them. For the 240-assembly core that is 78 candidates and 60 positions.
- **B-1.3** I can also evaluate loadings given as a fuel-type index and a beginning-of-cycle exposure (GWd/t) for each position, each a (P × number of positions) array, with an optional (P × number of positions) true/false array that marks fresh bundles.
- **B-1.4** One call evaluates the whole population and returns a set of named results. Every per-loading result has one entry per loading, in the order I passed them.
- **B-1.5** The results I need for scoring are, per loading: cycle length (EFPD), cycle-length shortfall below the 620 EFPD target (EFPD), peak bundle power ratio (dimensionless; the limit is 1), cold shutdown margin (Δk), fresh-fuel cost (million US dollars), number of fresh bundles, the two normalised constraint violations (bundle power and SDM, dimensionless) and their sum. The user guide lists each with its meaning and unit.
- **B-1.6** If I evaluate by fuel type and exposure and do not mark any bundle as fresh, the fresh-fuel cost and fresh-bundle count are zero. The user guide warns about this.
- **B-1.7** In GA code I can use the two ready-made problems, "BWR-cost" and "BWR-margin", from `ssga.bwr_toy` as today. They are part of the GA code, not of the model package. Each takes a (P × 78) array of keys and returns three arrays of length P: the shortfall (EFPD), the nice-to-have (fresh-fuel cost in M$ for BWR-cost, peak bundle power ratio for BWR-margin) and the constraint violation.
- **B-1.8** If I evaluate the same loadings twice, in the same batch, on the same machine, I get identical numbers.
- **B-1.9** A loading's results do not depend on which other loadings share its batch, beyond the limits in B-8.2. The verification reports how large any such effect is, and no faster solve method may make it larger (B-10.7). **[pending F-0021]** Recommended option C: accept and document the measured effect now; make each loading converge on its own later only if the measured effect exceeds the B-8.2 limits. If Pete prefers per-loading convergence (option B) now, it comes in together with the solve-method change, as part of that change's own model version (B-8.5).
- **B-1.10** If I pass one loading where a batch is expected (a 1D array of the right length), the model treats it as a batch of one and returns results with a leading dimension of 1. This applies to the decoder, to evaluation by candidate ids and to evaluation by fuel type and exposure. A 1D array of the wrong length stops with a message that gives the expected length. **[pending F-0022]** Recommended option A (as written here).

## 4. Existing users keep working (AC-2)

- **B-2.1** Every name, data file, data key, command-line option and result key that the reference GA, the CPGA, the benchmark scripts, the manual and the existing tests use keeps working the same way. The full list is the frozen interface list in SPEC-TECH-001 section 3.
- **B-2.2** `import ssga.bwr_toy` and `from ssga.bwr_toy import ...` keep working with the same names.
- **B-2.3** All existing tests (`tests/test_bwr_toy.py`, `tests/test_reference_ga.py` and `tests/test_ssga.py`) pass without change, in every model version.
- **B-2.4** New results and functions are additions only. No existing result key changes its meaning, shape or unit.
- **B-2.5** Every new error the model raises is a kind of `ValueError`, so code that already catches `ValueError` keeps catching it.
- **B-2.6** The model lives in its own package, `toybwr`, which I can import and test without the GA code (section 17). My GA code that imports `ssga.bwr_toy` keeps working exactly as before, with no change and no new warning: every model name I use there gives me the same object as the same name in `toybwr`, and the GA parts (the ready-made problems, `register`, the shared model) stay in `ssga.bwr_toy` (decision #11, AC-15). **[pending F-0125]** **[pending F-0126]** Written with the recommended options: A for both.
- **B-2.7** A change of solve method (section 13) changes no name, argument, default or result key that I use. I do not have to change my code to get the faster solve.

## 5. Running the reference loading from the command line (UC-002)

- **B-3.1** From the repository root, `python -m ssga.bwr_toy --reference` evaluates the data file's reference loading and prints a short table: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation. The numbers match those quoted in the manual for the same model version.
- **B-3.2** `python -m ssga.bwr_toy --random N [--seed S]` and `python -m ssga.bwr_toy --keys FILE.csv` keep working as today, with the same table on standard output.
- **B-3.3** `--data PATH` picks the data file for any of the above.
- **B-3.4** `python -m ssga.bwr_toy --version [--data PATH]` prints the version identifier and stops.
- **B-3.5** Every table run also prints the version identifier, on the error stream, so the table on standard output is unchanged.
- **B-3.6** If the data file or key file is missing or wrong, the program prints one line starting `error:` that names the file and what is wrong, and exits with code 2. On success it exits with code 0.
- **B-3.7** The user guide tells me to run from the repository root and to install `requirements.txt` first, and shows the message I will see if I do not.
- **B-3.8** `python -m toybwr` is the model's own command line. It takes the same options as `python -m ssga.bwr_toy` (B-3.1 to B-3.4), prints the same table on standard output, the same version line on the error stream and the same error lines, and exits with the same codes. Without `--data` it uses the model's own 240-assembly data file; `python -m ssga.bwr_toy` without `--data` keeps using `ssga/data/bwr_toy_data.json`. The two files have the same content (B-12.6), so the two commands print the same numbers and the same version identifier. It does not load any GA code.

## 6. Switching to the 560- or 764-assembly core (UC-003)

- **B-4.1** I can build the model for the 560- or 764-assembly core by giving the path of its data file, in Python or with `--data` on the command line. The user guide gives the three paths in the model's own folder and the three existing paths under `ssga/data/`; either set works (B-12.6).
- **B-4.2** I can also get the path of a core's data file by its size (240, 560 or 764). Any other size stops with a message that lists the sizes available.
- **B-4.3** After switching, the model expects keys and loadings sized for that core (182 candidates and 140 positions for 560; 247 and 191 for 764) and returns results sized for that core.
- **B-4.4** If I pass keys or loadings sized for a different core, the model stops with a message that names the data file, the shape it expected and the shape it received.
- **B-4.5** The two ready-made problems (B-1.7) use the 240-assembly core only, as today, built from `ssga/data/bwr_toy_data.json`.

## 7. Confirming the model is healthy before a comparison (UC-004, AC-5, AC-10)

- **B-5.1** On a fresh checkout, `python -m pytest tests` runs the whole test suite, including the model's own tests. It passes in a few minutes on a laptop (target three minutes, never more than five on one processor core). `python -m pytest toybwr/tests` runs only the model's own tests, and they pass even where the GA code cannot be imported (B-12.3).
- **B-5.2** The suite covers the physics pieces, the critical rod search, depletion, cycle length, thermal limit and shutdown margin, symmetry, determinism, bad inputs, and a regression lock (B-8.x).
- **B-5.3** The model has a version identifier. I can read it in Python (from the module, as `toybwr.MODEL_VERSION` or `ssga.bwr_toy.MODEL_VERSION`, which are the same, and from a built model), from each result set, and from either command line (B-3.4, B-3.8).
- **B-5.4** The version identifier names both the model version and the data file content. If the data file has been changed, even by one value, the identifier changes.
- **B-5.5** The model tells me whether the data file I loaded is one of the released, unmodified data files of its model version.
- **B-5.6** If someone changes a released data file, in the model's own folder or under `ssga/data/`, the regression lock fails with a message that names the data file and says it differs from the released one. If the two copies of a data file ever differ, a test fails and names both files.
- **B-5.7** If my numpy version gives numbers that differ from the released ones by more than the tolerances in B-8.2, the regression lock fails and names the output, the core and the loading that differ, with the numpy versions used for the baseline and for my run.
- **B-5.8** If I change the control or limit settings of a built model in Python, the version identifier in each result shows that the settings were modified.

## 8. Inspecting one design in detail (UC-005)

- **B-6.1** For any loading I can get, besides the scoring results of B-1.5: hot all-rods-out k-eff at each depletion state; hot rodded k-eff at each state; the rod-search parameter at each state; the rodded relative power of every bundle at each state; the all-rods-out relative power at beginning of cycle; the Haling target power shape; every bundle's exposure at each state and at the target exposure; the peak relative power; and the parts of the SDM (stuck-rod k-eff and the reactivity rise over the cycle).
- **B-6.2** The results tell me how many depletion states count toward the thermal limit and the reactivity rise (the states up to and including the first one at or past the target exposure). The user guide explains which states count toward each limit.
- **B-6.3** I can map each bundle result to its core position (row and column in the quarter core), so I can draw core maps.
- **B-6.4** The user guide gives the meaning, shape and unit of every result key.
- **B-6.5** For each loading, the results tell me how many eigenvalue solves stopped at their iteration limit before converging, and, for each depletion state, whether the rod search reached its tolerance. These are additions; no existing number changes. **[pending F-0023]** Recommended option B (as written here).

## 9. Finding where a model input comes from (UC-006, AC-4, AC-11)

- **B-7.1** The manual has one table that lists each key input: diffusion coefficient and absorption cross section (hot and cold), boundary albedo, hot and cold blade worth, the linear-in-insertion blade worth, the two-mode k-inf curve form and its parameters, the gadolinium burnout exposure, the void condition, the bundle power limit, the SDM criterion and the assembly power. For each it gives the value, a published source or the plain words "assumed, no published source found", the reasoning, and the strength of the evidence.
- **B-7.2** For blade worth, the manual says: the cold worth (0.16 Δk on k-inf, used for the shutdown margin) matches published cold lattice worths; the hot worth is the value of B-7.5, taken from published hot lattice worths at about 40% to 80% void and brought to 45% void; a worth that varies linearly with insertion has no source found and is an assumption; and the model applies the full worth to each assembly next to a fully inserted blade, which is the convention of the published lattice calculations (decision #3; RES-LIT-002 sections 2.1 to 2.4).
- **B-7.3** For the bundle power limit, the manual calls 9.0 MWt a surrogate for the licensed thermal limits (MCPR, LHGR and MAPLHGR), states that it allows a peak bundle of 9.0 / 4.6 = 1.96 times the average bundle on every core size, and points to the CPR-equivalent note of B-11.6. The limit stays 9.0 MWt unless Pete changes it (decision #5).
- **B-7.4** The manual names the diffusion solve "coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction)", defines Pete's shorthand "CMFD" as that solve, and notes that it is not CMFD acceleration in the sense of Smith (1983). It also names the solve method in use (B-10.1).
- **B-7.5** The hot blade worth is **0.22 Δk on k-inf per fully inserted blade, at about 45% void, hot operating conditions**, with a published range of about 0.19 to 0.28 (RES-LIT-002 section 2.3). This value is **proposed; it becomes final once the calculation notebook of F-0040 reproduces it.** The cold worth (0.16) is unchanged. The new hot worth comes in as its own model version (section 11) (decision #3, AC-11).

## 10. The diffusion solve is verified (AC-3)

- **B-8.0** A calculation notebook in `build/calcs/` shows that the coarse-mesh finite-difference diffusion solve is correctly implemented. Anyone can rerun it on a fresh checkout and get the same numbers. It shows:
  - agreement with analytic one-group solutions (uniform cores with mirror, albedo and vacuum boundaries);
  - mesh refinement: k-eff converges to the analytic value at second order as each assembly is split into finer nodes;
  - the coarse-mesh error at one node per assembly, for a uniform core and for a two-zone core;
  - that the mirror (symmetry) and albedo boundaries behave as stated;
  - that k-eff and flux converge, and that the accelerated solve gives the same answer as the plain one, including for unusual, strongly uneven loadings; this holds for the solve method in use in each model version;
  - that evaluating a population at once gives the same answer as evaluating each loading alone, within the limits of B-8.2.
- **B-8.1** The manual reports the coarse-mesh error at one node per assembly in plain numbers, so a reader knows how close the solve is to an exact diffusion solution.

## 11. Physics unchanged except approved changes, one at a time (AC-1)

- **B-8.2** For the reference loading and a fixed set of seeded loadings on each of the 240-, 560- and 764-assembly cores, every output of the cycle evaluation matches the output of the model version it replaces. The first comparison is with the current main branch before any hardening change. The largest allowed difference is: k-eff, stuck-rod k-eff, reactivity rise and SDM, 1 × 10⁻⁵; relative powers and the peak bundle power ratio, 1 × 10⁻⁴; exposures, 1 × 10⁻³ GWd/t; rod-search parameter, 1 × 10⁻³; cycle length and shortfall, 0.1 EFPD; normalised violations, 1 × 10⁻⁴. Counts, costs and the number of limit states are identical. On the machine that made the baseline, the team aims for much tighter agreement (SPEC-TECH-001 section 7). The only exceptions are the approved changes of B-8.4, each judged by its own rule.
- **B-8.3** If the team finds an error in the physics, it reports it to Pete with options. It does not fix it silently.
- **B-8.4** The approved changes are: (a) the hot blade worth of B-7.5; and (b) a faster solve method (section 13), when it changes any output by more than the B-8.2 limits. Each comes in on its own, never together with another number-changing change, in this order: hot worth first, then the solve method. A solve-method change that stays within the B-8.2 limits is not a physics change and may come in at any time after the regression lock exists.
- **B-8.5** Each approved change that moves numbers gets its own new model version (a new major version number in the version identifier), its own regression baseline, and its own before/after report for Pete. If Pete chooses per-loading convergence (F-0021 option B), it rides with the solve-method change and shares its version, baseline and report.
- **B-8.6** The before/after report Pete receives for each approved change shows:
  1. what changed and why, with the decision number, and the old and new version identifiers;
  2. for the reference loading of each core, the scoring results of B-1.5 plus the stuck-rod k-eff, the reactivity rise, the hot all-rods-out k-eff and the rod-search parameter at each state, old and new side by side with their differences;
  3. for the regression loadings and 300 random loadings per core, the largest and the typical (median) change of each scoring result, and how many loadings changed from feasible to infeasible or back;
  4. whether GA rankings move: how closely the order of loadings by GA score agrees before and after, and how many of the best tenth stay in the best tenth;
  5. core maps of the reference loading on the 240-assembly core: rodded bundle power at beginning of cycle and at the state with the highest peak bundle power ratio, and the rod pattern, old and new;
  6. for a solve-method change, the speed-up (B-10.3) and the largest k-eff and bundle-power differences found, against the allowance of B-10.4;
  7. a plain statement that results from the two versions must not be mixed in one comparison, and how to tell them apart (the version identifier).
- **B-8.7** The report is a calculation notebook in `build/calcs/` that anyone can rerun, plus a one-page summary in plain words that the Liaison gives Pete.
- **B-8.8** After an approved change is merged, the regression lock checks against the new baseline, and the manual quotes the numbers of the new version (B-11.2).
- **B-8.9** Running GA work is not stopped by a model change (decision #3). A new version takes effect only when it is merged; every result carries the version identifier that scored it; and the team tells GA developers, including the CPGA thread, before a version that changes numbers is merged.

## 12. Clear errors (AC-6)

- **B-9.1** Every error the model raises for a bad input stops the call and gives one message that names: where the problem is (the data file and key, or the function and argument), what is wrong, the value or shape received, and what is allowed.
- **B-9.2** A data file that is missing or unreadable stops with the operating system's message, which names the path.
- **B-9.3** A data file that is not valid JSON stops with a message that names the file and the line and column of the problem.
- **B-9.4** A data file with a missing section or key stops with a message that names the file and the missing key (for example `cycle.k_target`).
- **B-9.5** A data file value of the wrong kind or out of range stops with a message that names the key, the value and the allowed range. Examples: a negative diffusion coefficient; an albedo above 1; a zero bundle power limit; an inventory entry whose fuel type is not defined; a core outline that is not symmetric about the diagonal.
- **B-9.6** Keys of the wrong shape, or keys that are not finite numbers, stop with a message that gives the expected shape for the loaded core and the shape received.
- **B-9.7** Loadings of the wrong shape, candidate ids out of range, or the same candidate loaded twice in one loading stop with a message that names the loading and position.
- **B-9.8** Fuel-type indexes that are not whole numbers or are out of range stop with a message that gives the allowed indexes and type names. A negative index is an error (today it silently picks another fuel type).
- **B-9.9** Exposures that are negative, not finite, or so large that k-inf would not be positive stop with a message that gives the unit (GWd/t) and suggests a unit mix-up when the value looks like MWd/t.
- **B-9.10** Errors are found before any physics is computed, so a bad call never returns partial or wrong numbers.
- **B-9.11** Valid but unusual inputs that work today keep working: for example, exposures above 70 GWd/t carried from earlier cycles, repeated fuel-type and exposure values across positions, and keys slightly outside [0, 1] in Python calls. (The command line keeps its existing rule that key files hold values in [0, 1].)

## 13. Faster solve (AC-9)

- **B-10.1** The goal is a faster population evaluation, so that a GA can run more generations or a larger population at the same wall-clock cost (decisions #4, #8). The team times candidate solve methods for the coarse-mesh finite-difference problem and adopts the one that gives the fastest population evaluation at acceptable accuracy (B-10.4). The manual names the method in use. The team does not choose the method in this specification; it chooses it from the measurements of B-10.2.
- **B-10.2** What is measured: the wall-clock time to evaluate one population through the reference GA's evaluation of one cycle. The headline case is the 240-assembly core with 75 loadings (the reference GA's default population). The team also measures 1, 16, 64, 75 and 256 loadings on all three cores, and eight cycles on the 240-assembly core. Old and new methods are timed on the same machine, with the same settings, using the middle value (median) of repeated runs.
- **B-10.3** How the speed-up is reported: as old time divided by new time, for the headline case first, then as a table for every core and population size. The report also gives the time per eigenvalue solve, the number of iterations, and any one-time setup cost the new method adds when a model is built.
- **B-10.4** Acceptable accuracy (decision #9), in plain words: compared with the current solve method, a faster method may change k-eff by up to about 20 pcm and each bundle's power by up to about 0.5% of its value, on every regression loading and on a set of deliberately difficult loadings, at every depletion state. Accuracy is judged on k-eff and bundle power only (decision #8). A method that changes numbers by more than the B-8.2 limits but stays within this allowance gets its own model version (B-8.5). A method that changes numbers by more than this allowance (for example a nodal method, a CMFD-accelerated nodal method or a finer mesh, which move k-eff by hundreds of pcm) is not adopted under AC-9 unless Pete makes a new decision.
- **B-10.5** Whatever method is adopted converges on every seeded and difficult loading within its iteration limit, and keeps every existing test passing (B-2.3).
- **B-10.6** Evaluating the same loadings twice in the same batch on the same machine still gives identical numbers (B-1.8).
- **B-10.7** No new method may make a loading's results depend on the other loadings in its batch more than today (F-0021). A method may adapt to each loading on its own.
- **B-10.8** The other hardening work (input checks, version stamp, diagnostics) adds no more than about 10% to the time to evaluate a population of 75 or 100 loadings, on each of the three cores, measured with the same solve method before and after that work.

## 14. Documentation and glossary (AC-7, AC-8, AC-12, AC-13, AC-14)

- **B-11.1** A user guide tells a GA developer how to build the model, evaluate loadings (by keys, by candidate ids, and by fuel type and exposure; single and batched), switch core size, read every result with its unit, read the version identifier, and handle errors.
- **B-11.2** The manual matches the code of the model version it describes: every name, key, default and number it quotes is the one that version uses.
- **B-11.3** The manual stays GA-agnostic, is written in Pete's voice, and uses "the developers" for self-reference. It describes the model as the package `toybwr` and does not name the GA code. The user guide for GA developers (B-11.1) shows `ssga.bwr_toy` as the GA's way in (B-12.8).
- **B-11.4** The documentation includes a glossary as an appendix.
- **B-11.5** The manual has an appendix on the diffusion parameters. It compares the model's one-group values (D and Σa, hot and cold, and the 0.85 albedo) with published two-group BWR values, explains why the one-group estimates are reasonable, and says that the aim is to study optimization algorithms on a toy problem, so the values need not be perfect (decision #6, AC-12).
- **B-11.6** The documentation has a short CPR-equivalent bundle power note for Pete to consider: typical operating limits on the minimum critical power ratio (OLMCPR), typical maximum fractions of that limit at full power (MFLCPR), typical average and peak bundle powers, and the typical CPR-limited equivalent peak bundle power and peaking allowance backed out from them, with sources and the assumptions behind the back-calculation. It states that the model keeps 9.0 MWt (decision #5, AC-13). Its numbers become final once the notebook of F-0040 reproduces them.
- **B-11.7** The manual records the research rationale and sources (decision #10, AC-14) for:
  1. the hot blade worth: the value 0.22, its published range, the lattices and sources behind it, and how they were brought to 45% void;
  2. the solve-method choice: why nodal and CMFD methods were not adopted, which methods were timed and how, the speed-up measured, and the decision #9 accuracy allowance;
  3. the CPR-equivalent bundle power back-calculation, and why 9.0 MWt stays.

## 15. Traceability

| Brief item | Behaviour items | Technical sections (SPEC-TECH-001 v3) |
|---|---|---|
| AC-1 Physics unchanged except approved changes | B-0.1, B-8.2 to B-8.9, B-12.5 | 2.4, 5.5, 5.6, 7, 8, 9.8 |
| AC-2 Existing users keep working | B-0.5, B-2.1 to B-2.7, B-3.2, B-9.11, B-12.4, B-12.6 | 2.4, 3, 4.7, 9 |
| AC-3 Diffusion solve verified | B-8.0, B-8.1, B-1.8, B-1.9 | 6 |
| AC-4 Inputs supported by literature | B-7.1 to B-7.4 | 8, 12 |
| AC-5 Automated test suite | B-5.1, B-5.2, B-5.6, B-5.7, B-12.3 | 7, 10 |
| AC-6 Clear errors | B-4.4, B-9.1 to B-9.11, B-3.6 | 4 |
| AC-7 Documented interface | B-1.5, B-6.4, B-11.1 to B-11.3, B-3.7, B-7.4, B-12.8 | 3, 12 |
| AC-8 Glossary appendix | B-11.4 | 13 |
| AC-9 Faster solve | B-10.1 to B-10.8, B-2.7 | 2.4, 4.6, 7.5, 11 |
| AC-10 Version stamp | B-5.3 to B-5.5, B-5.8, B-3.4, B-3.5, B-12.5 | 5 |
| AC-11 Hot blade worth | B-0.2, B-7.2, B-7.5, B-8.4 | 5.6, 8.5, 12 |
| AC-12 Diffusion parameter appendix | B-11.5 | 8.3, 12 |
| AC-13 CPR-equivalent bundle power | B-7.3, B-11.6 | 8.7, 12 |
| AC-14 Research rationale documented | B-11.7 | 12 |
| AC-15 Separate model | B-0.6, B-2.6, B-3.8, B-5.1, B-12.1 to B-12.9 | 2.1, 2.3, 3, 5.2, 9, 10 |
| UC-001 Score a population | B-1.1 to B-1.10 | 3, 4, 6.9 |
| UC-002 Reference loading from the command line | B-3.1 to B-3.8 | 3.6, 4.4, 5, 9.7 |
| UC-003 Switch core size | B-4.1 to B-4.5 | 3.1, 4.3 |
| UC-004 Confirm the model is healthy | B-5.1 to B-5.8, B-12.3 | 5, 7, 10 |
| UC-005 Inspect one design | B-6.1 to B-6.5 | 3.4, 8 |
| UC-006 Where an input comes from | B-7.1 to B-7.5 | 8, 12 |
| Q1 GA-neutral home (answered, decision #11) | B-2.6, B-12.1 to B-12.9 | 9 |

## 16. Open decisions for Pete at the M2 gate

Already decided, shown for the record:
- **Q1** (decided, decision #11). The toy model moves into its own package with no imports from the GA code; the GA-specific parts stay with the GA code; `ssga.bwr_toy` keeps working. Written into B-2.6 and section 17.

Still open:
- **F-0021** Whether a loading's numbers may depend slightly on the rest of its batch. Affects B-1.9 and B-8.5. Recommended: C.
- **F-0022** What a single loading passed as a 1D array does. Affects B-1.10. Recommended: A.
- **F-0023** Whether the model reports solves that stop before converging. Affects B-6.5. Recommended: B.
- **F-0080** Whether a faster solve method is adopted when its speed-up on the headline case is small. Affects B-10.1. Recommended: B (see the finding).
- **F-0125** Where the separate model lives and what it is called: a `toybwr` folder in this repository (A), the same plus its own install file (B), or its own repository (C). Affects B-1.1, B-2.6, B-3.8 and section 17. Recommended: A, with the name `toybwr`.
- **F-0126** Whether GA code keeps using `ssga.bwr_toy` for good, with no warnings (A), is moved off it with warnings (B), or keeps it as the main documented name (C). Affects B-2.6, B-11.3, B-12.4 and B-12.8. Recommended: A.

## 17. A separate model package (AC-15, decision #11)

What I can do, in my terms: I can import and test the model without the GA, and my GA code keeps working unchanged.

- **B-12.1** I can import the model as `toybwr` (`import toybwr`, `from toybwr import ToyBWR`). Importing it, building a model, evaluating loadings and running `python -m toybwr` load no part of the GA code (`ssga`), even when the GA code is present in the same checkout.
- **B-12.2** `toybwr` holds everything that belongs to the model: the model class, the physics functions, the three data files, the input errors (B-2.5), the version identifier (B-5.3) and the command line (B-3.8). It holds nothing that belongs to a GA: no ready-made GA problems, no registry of problems and no shared model built at import.
- **B-12.3** I can test the model on its own: `python -m pytest toybwr/tests` runs the model's own tests, and they pass on a checkout where the GA code cannot be imported. The same tests also run as part of `python -m pytest tests` (B-5.1).
- **B-12.4** My GA code keeps working unchanged. Everything in B-2.1 to B-2.3 holds: `ssga.bwr_toy` keeps every name, data path, command-line option and result key that the reference GA, the CPGA, the benchmark scripts and the existing tests use. Each model name there gives me the same object as the same name in `toybwr`, so a model built through either name is the same kind of object and gives the same numbers. The ready-made problems, `register` and the shared model stay in `ssga.bwr_toy`. Nothing in my GA code shows a new warning. **[pending F-0126]** Written with option A.
- **B-12.5** Moving the model into its own package changes no number. Every result through either name is the same as before the move, bit for bit on the same machine; the regression lock shows this against the baseline of the current main branch (B-8.2). The version identifier is the same through either name.
- **B-12.6** The three data files are in the model's own folder, and the existing paths `ssga/data/bwr_toy_data.json`, `bwr_toy_data_560.json` and `bwr_toy_data_764.json` keep working with the same content. A model built from either copy gives the same numbers and the same version identifier, because the identifier names the content (B-5.4). If the two copies of a file ever differ, a test fails and names both files (B-5.6).
- **B-12.7** Where the model package lives and its name follow Pete's answer on F-0125. **[pending F-0125]** Written with option A: a folder `toybwr/` in this repository, delivered in the same pull request, with its own data files, tests and command line.
- **B-12.8** The manual describes the model as the package `toybwr` and stays GA-agnostic (B-11.3). The user guide for GA developers shows `ssga.bwr_toy` as the GA's way in to the same model. **[pending F-0126]** Written with option A.
- **B-12.9** Results scored through `ssga.bwr_toy` and through `toybwr` that carry the same version identifier are comparable and may be mixed in one comparison (compare B-8.6 item 7).
