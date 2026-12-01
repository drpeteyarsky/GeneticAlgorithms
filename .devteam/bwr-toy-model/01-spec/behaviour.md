---
id: SPEC-BEH-001
type: spec-behaviour
author_role: architect
milestone: M2
version: 1
status: in-review
owner: customer
inputs: [BRIEF-001, UC-001, RES-LIT-001, RES-BEN-001, F-0001, F-0002, F-0003, F-0004, F-0005]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Behaviour specification: toy BWR core model, hardened for GA comparisons

## 1. About this layer

### 1.1 Purpose
This layer says what a GA developer, or Pete, can do with the hardened toy BWR model and what they will see. It covers use cases UC-001 to UC-006 and acceptance criteria AC-1 to AC-10 of the brief (BRIEF-001). Every item has a tag B-x.y so that tests and reviews can point to it. The customer (Pete) owns this layer; the team changes it only on a decision recorded in `log/decisions.md`.

### 1.2 How to read it
- "I" in an item is the GA developer (or Pete, where the item says so).
- "The model" is the toy BWR core model: the Python module `ssga.bwr_toy`, its three data files and its manual.
- An item marked **[pending F-00xx]** depends on a decision Pete has not yet made. I wrote it with the option I recommend; the finding lists the other options.
- The technical layer (SPEC-TECH-001) says how each item is met. The traceability table in Section 14 links each item to the brief and to that layer.

### 1.3 Terms
- **Loading (loading pattern):** which fuel assembly sits in each core position.
- **Population (batch):** several loadings evaluated in one call.
- **Random keys:** one number per candidate assembly; sorting them decides which candidates are loaded and where (Bean 1994, cited in the manual).
- **k-inf:** the neutron multiplication of one assembly type in an infinite lattice, with no leakage.
- **k-eff:** the neutron multiplication of the whole core, with leakage.
- **Coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction):** the way the model computes k-eff and the power shape. Each assembly is one node of a one-group, two-dimensional diffusion problem, and neighbouring nodes are coupled by a plain finite-difference term. There is no correction from a finer (nodal or transport) solution.
- **CMFD:** Pete's shorthand for the solve above. In the reactor physics literature, "CMFD" usually means something else: an acceleration method whose coupling terms are corrected to match a nodal or transport solution (Smith 1983; literature review RES-LIT-001, section 7.1). In this project, "CMFD" means only the plain solve defined above (F-0003).
- **Shutdown margin (SDM):** how far below critical the cold core is with the highest-worth control rod stuck out.
- **Version identifier:** a short text string that names the model version and the data file that produced a result.

## 2. Constraints I must respect (from the brief)

- **B-0.1** The model computes the same physics as today. The team does not change any number the model produces unless Pete approves the change (AC-1, Out of scope).
- **B-0.2** These physics choices stay: the 240-assembly core is primary and the 560- and 764-assembly cores are in appendices; hot k-inf at about 45% void with no void feedback; Haling-target, octant-symmetric rod insertion; blade worth of 0.16 times the insertion fraction on k-inf; thermal limit of peak bundle power over 9.0 MWt; and the reference loading with a 40% reload, a fresh/once-burned interior checkerboard, burnable absorber in all bundles and twice-burned fuel on the periphery.
- **B-0.3** The model runs with Python 3, numpy and scipy only (the project's `requirements.txt`).
- **B-0.4** No new physics (void feedback, CPR or R-factor, new fuel types, 3D) and no change to any GA.
- **B-0.5** The CPGA thread is using the model now. Nothing it uses may stop working (see B-2.x).

## 3. Scoring a population inside a GA (UC-001)

- **B-1.1** I can build the model with one call. With no argument it uses the 240-assembly data file. With a path it uses that data file.
- **B-1.2** I can evaluate loadings given as random keys: I turn a (P × number of candidates) array of keys into a (P × number of positions) array of loadings with the model's decoder, then evaluate them. For the 240-assembly core that is 78 candidates and 60 positions.
- **B-1.3** I can also evaluate loadings given as a fuel-type index and a beginning-of-cycle exposure (GWd/t) for each position, each a (P × number of positions) array, with an optional (P × number of positions) true/false array that marks fresh bundles.
- **B-1.4** One call evaluates the whole population and returns a set of named results. Every per-loading result has one entry per loading, in the order I passed them.
- **B-1.5** The results I need for scoring are, per loading: cycle length (EFPD), cycle-length shortfall below the 620 EFPD target (EFPD), peak bundle power ratio (dimensionless; the limit is 1), cold shutdown margin (Δk), fresh-fuel cost (million US dollars), number of fresh bundles, the two normalised constraint violations (bundle power and SDM, dimensionless) and their sum. The user guide lists each with its meaning and unit.
- **B-1.6** If I evaluate by fuel type and exposure and do not mark any bundle as fresh, the fresh-fuel cost and fresh-bundle count are zero. The user guide warns about this.
- **B-1.7** I can use the two ready-made problems, "BWR-cost" and "BWR-margin". Each takes a (P × 78) array of keys and returns three arrays of length P: the shortfall (EFPD), the nice-to-have (fresh-fuel cost in M$ for BWR-cost, peak bundle power ratio for BWR-margin) and the constraint violation.
- **B-1.8** If I evaluate the same loadings twice, in the same batch, on the same machine, I get identical numbers.
- **B-1.9** A loading's results do not depend on which other loadings share its batch, beyond the limits in B-8.2. **[pending F-0021]** The verification reports how large any such effect is.
- **B-1.10** If I pass one loading where a batch is expected (a 1D array of the right length), the model treats it as a batch of one and returns results with a leading dimension of 1. This applies to the decoder, to evaluation by candidate ids and to evaluation by fuel type and exposure. **[pending F-0022]**

## 4. Existing users keep working (AC-2)

- **B-2.1** Every name, data file, data key, command-line option and result key that the reference GA, the benchmark scripts, the manual and the existing tests use keeps working the same way. The full list is the frozen interface list in SPEC-TECH-001 section 3.
- **B-2.2** `import ssga.bwr_toy` and `from ssga.bwr_toy import ...` keep working with the same names.
- **B-2.3** All existing tests in `tests/test_bwr_toy.py` and `tests/test_reference_ga.py` pass without change.
- **B-2.4** New results and functions are additions only. No existing result key changes its meaning, shape or unit.
- **B-2.5** Every new error the model raises is a kind of `ValueError`, so code that already catches `ValueError` keeps catching it.
- **B-2.6** Optionally, I can also import the model under a GA-neutral name, `toybwr`. It gives me the same objects as `ssga.bwr_toy`. `ssga.bwr_toy` keeps working exactly as before (Q1).

## 5. Running the reference loading from the command line (UC-002)

- **B-3.1** From the repository root, `python -m ssga.bwr_toy --reference` evaluates the data file's reference loading and prints a short table: pattern number, cycle length (EFPD), shortfall (EFPD), number of fresh bundles, fresh cost (M$), peak bundle power ratio, peak relative power, SDM (Δk) and constraint violation. The numbers match those quoted in the manual.
- **B-3.2** `python -m ssga.bwr_toy --random N [--seed S]` and `python -m ssga.bwr_toy --keys FILE.csv` keep working as today, with the same table on standard output.
- **B-3.3** `--data PATH` picks the data file for any of the above.
- **B-3.4** `python -m ssga.bwr_toy --version [--data PATH]` prints the version identifier and stops.
- **B-3.5** Every table run also prints the version identifier, on the error stream, so the table on standard output is unchanged.
- **B-3.6** If the data file or key file is missing or wrong, the program prints one line starting `error:` that names the file and what is wrong, and exits with code 2. On success it exits with code 0.
- **B-3.7** The user guide tells me to run from the repository root and to install `requirements.txt` first, and shows the message I will see if I do not.

## 6. Switching to the 560- or 764-assembly core (UC-003)

- **B-4.1** I can build the model for the 560- or 764-assembly core by giving the path of its data file, in Python or with `--data` on the command line. The user guide gives the three paths.
- **B-4.2** I can also get the path of a core's data file by its size (240, 560 or 764). Any other size stops with a message that lists the sizes available.
- **B-4.3** After switching, the model expects keys and loadings sized for that core (182 candidates and 140 positions for 560; 247 and 191 for 764) and returns results sized for that core.
- **B-4.4** If I pass keys or loadings sized for a different core, the model stops with a message that names the data file, the shape it expected and the shape it received.
- **B-4.5** The two ready-made problems (B-1.7) use the 240-assembly core only, as today.

## 7. Confirming the model is healthy before a comparison (UC-004, AC-5, AC-10)

- **B-5.1** On a fresh checkout, `python -m pytest tests` runs the whole test suite. It passes in a few minutes on a laptop (target three minutes, never more than five on one processor core).
- **B-5.2** The suite covers the physics pieces, the critical rod search, depletion, cycle length, thermal limit and shutdown margin, symmetry, determinism, bad inputs, and a regression lock (B-8.x).
- **B-5.3** The model has a version identifier. I can read it in Python (from the module and from a built model), from each result set, and from the command line (B-3.4).
- **B-5.4** The version identifier names both the model version and the data file content. If the data file has been changed, even by one value, the identifier changes.
- **B-5.5** The model tells me whether the data file I loaded is one of the released, unmodified data files.
- **B-5.6** If someone changes a released data file, the regression lock fails with a message that names the data file and says it differs from the released one.
- **B-5.7** If my numpy version gives numbers that differ from the released ones by more than the tolerances in B-8.2, the regression lock fails and names the output, the core and the loading that differ, with the numpy versions used for the baseline and for my run.
- **B-5.8** If I change the control or limit settings of a built model in Python, the version identifier in each result shows that the settings were modified.

## 8. Inspecting one design in detail (UC-005)

- **B-6.1** For any loading I can get, besides the scoring results of B-1.5: hot all-rods-out k-eff at each depletion state; hot rodded k-eff at each state; the rod-search parameter at each state; the rodded relative power of every bundle at each state; the all-rods-out relative power at beginning of cycle; the Haling target power shape; every bundle's exposure at each state and at the target exposure; the peak relative power; and the parts of the SDM (stuck-rod k-eff and the reactivity rise over the cycle).
- **B-6.2** The results tell me how many depletion states count toward the thermal limit and the reactivity rise (the states up to and including the first one at or past the target exposure). The user guide explains which states count toward each limit.
- **B-6.3** I can map each bundle result to its core position (row and column in the quarter core), so I can draw core maps.
- **B-6.4** The user guide gives the meaning, shape and unit of every result key.

## 9. Finding where a model input comes from (UC-006, AC-4)

- **B-7.1** The manual has one table that lists each key input: diffusion coefficient and absorption cross section (hot and cold), boundary albedo, hot and cold blade worth, the linear-in-insertion blade worth, the two-mode k-inf curve form and its parameters, the gadolinium burnout exposure, the void condition, the bundle power limit, the SDM criterion and the assembly power. For each it gives the value, a published source or the plain words "assumed, no published source found", the reasoning, and the strength of the evidence.
- **B-7.2** For blade worth, the manual says that 0.16 matches published cold worths and is below published hot worths at about 40% void, and that worth varying linearly with insertion has no source found. The final wording follows Pete's decision on F-0001.
- **B-7.3** For the bundle power limit, the manual calls 9.0 MWt a surrogate for the licensed thermal limits and states the radial peaking it allows on each core size. The final wording follows Pete's decision on F-0005.
- **B-7.4** The manual names the diffusion solve "coarse-mesh finite-difference diffusion solve (one node per assembly, no nodal correction)", defines Pete's shorthand "CMFD" as that solve, and notes that it is not CMFD acceleration in the sense of Smith (1983).

## 10. The diffusion solve is verified (AC-3)

- **B-8.0** A calculation notebook in `build/calcs/` shows that the coarse-mesh finite-difference diffusion solve is correctly implemented. Anyone can rerun it on a fresh checkout and get the same numbers. It shows:
  - agreement with analytic one-group solutions (uniform cores with mirror, albedo and vacuum boundaries);
  - mesh refinement: k-eff converges to the analytic value at second order as each assembly is split into finer nodes;
  - the coarse-mesh error at one node per assembly, for a uniform core and for a two-zone core;
  - that the mirror (symmetry) and albedo boundaries behave as stated;
  - that k-eff and flux converge, and that the accelerated solve gives the same answer as the plain one, including for unusual, strongly uneven loadings;
  - that evaluating a population at once gives the same answer as evaluating each loading alone.
- **B-8.1** The manual reports the coarse-mesh error at one node per assembly in plain numbers, so a reader knows how close the solve is to an exact diffusion solution.

## 11. Physics unchanged (AC-1)

- **B-8.2** For the reference loading and a fixed set of seeded loadings on each of the 240-, 560- and 764-assembly cores, every output of the cycle evaluation matches the output of the current main branch (before any hardening change). The largest allowed difference is: k-eff, stuck-rod k-eff, reactivity rise and SDM, 1 × 10⁻⁵; relative powers and the peak bundle power ratio, 1 × 10⁻⁴; exposures, 1 × 10⁻³ GWd/t; rod-search parameter, 1 × 10⁻³; cycle length and shortfall, 0.1 EFPD; normalised violations, 1 × 10⁻⁴. Counts, costs and the number of limit states are identical. On the machine that made the baseline, the team aims for much tighter agreement (SPEC-TECH-001 section 7).
- **B-8.3** If the team finds an error in the physics, it reports it to Pete with options. It does not fix it silently.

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
- **B-9.11** Valid but unusual inputs that work today keep working: for example, exposures above 70 GWd/t carried from earlier cycles, and keys slightly outside [0, 1] in Python calls. (The command line keeps its existing rule that key files hold values in [0, 1].)

## 13. Speed, documentation and glossary (AC-9, AC-7, AC-8)

- **B-10.1** Evaluating a population of 75 or 100 loadings takes no more than 10% longer than on the current main branch, on the same machine, for each of the three cores.
- **B-11.1** A user guide tells a GA developer how to build the model, evaluate loadings (by keys, by candidate ids, and by fuel type and exposure; single and batched), switch core size, read every result with its unit, read the version identifier, and handle errors.
- **B-11.2** The manual matches the code: every name, key, default and number it quotes is the one the code uses.
- **B-11.3** The manual stays GA-agnostic, is written in Pete's voice, and uses "the developers" for self-reference.
- **B-11.4** The documentation includes a glossary as an appendix.

## 14. Traceability

| Brief item | Behaviour items | Technical sections (SPEC-TECH-001) |
|---|---|---|
| AC-1 Physics unchanged | B-0.1, B-8.2, B-8.3 | 7, 8 |
| AC-2 Existing users keep working | B-0.5, B-2.1 to B-2.6, B-3.2, B-9.11 | 3, 9 |
| AC-3 Diffusion solve verified | B-8.0, B-8.1, B-1.8, B-1.9 | 6 |
| AC-4 Inputs supported by literature | B-7.1 to B-7.4 | 8, 12 |
| AC-5 Automated test suite | B-5.1, B-5.2, B-5.6, B-5.7 | 7, 10 |
| AC-6 Clear errors | B-4.4, B-9.1 to B-9.11, B-3.6 | 4 |
| AC-7 Documented interface | B-1.5, B-6.4, B-11.1 to B-11.3, B-3.7, B-7.4 | 3, 12 |
| AC-8 Glossary appendix | B-11.4 | 13 |
| AC-9 No slowdown | B-10.1 | 4.6, 11 |
| AC-10 Version stamp | B-5.3 to B-5.5, B-5.8, B-3.4, B-3.5 | 5 |
| UC-001 Score a population | B-1.1 to B-1.10 | 3, 4, 6.9 |
| UC-002 Reference loading from the command line | B-3.1 to B-3.7 | 3.6, 4.4, 5 |
| UC-003 Switch core size | B-4.1 to B-4.5 | 3.1, 4.3 |
| UC-004 Confirm the model is healthy | B-5.1 to B-5.8 | 5, 7, 10 |
| UC-005 Inspect one design | B-6.1 to B-6.4 | 3.4, 8 |
| UC-006 Where an input comes from | B-7.1 to B-7.4 | 8, 12 |
| Q1 GA-neutral home | B-2.6 | 9 |

## 15. Open decisions for Pete at the M2 gate

- **F-0001** Blade worth wording (hot versus cold). Affects B-7.2 only.
- **F-0005** Bundle power limit wording. Affects B-7.3 only.
- **F-0021** Whether a loading's numbers may depend slightly on the rest of its batch. Affects B-1.9.
- **F-0022** What a single loading passed as a 1D array does. Affects B-1.10.
- **F-0023** Whether the model reports solves that stop before converging. It may add items to B-6.1.
