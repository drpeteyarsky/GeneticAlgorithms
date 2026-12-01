---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M2.3
version: 2
status: in-review
owner: team
inputs: [BRIEF-001 v5, "decision #11", F-0060, F-0110, F-0111, F-0112, F-0113, F-0120, F-0125, F-0126, D-0006, D-0007, UC-001, SPEC-BEH-001 v2, SPEC-TECH-001 v2, RES-LIT-001 v3, RES-LIT-002 v2, RES-BEN-001 v2, QA-CIT-003, CALC-001, CALC-002 (draft), D-0001, D-0003, D-0004, D-0005]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Milestones

**Change note (version 2, D-0007).** Decision #11 and AC-15: the toy model becomes its own GA-independent package. New M2.7 (spec v3 for AC-15 and the timing-protocol fixes), new M3.5 (package-split prototype), new M4.10 (package split in the repository, right after M4.1), new conditional M4.11 (F-0021 option B without a class S method, F-0113). The alias leaves M4.4; M4.1, M4.6 and M4.9 changed to match. Minor milestone ids are labels; the order is in section 3.
Track: standard (D-0001; no fast track)
Team: standard — roster in 02-plan/team.md

## 1. How to read this plan

- Each row is a milestone or a minor milestone. A minor milestone has one **instrumental goal**: what it must achieve for its parent milestone to succeed.
- The Planner turns each open minor milestone into tasks in `02-plan/tasks.md`. I set the milestones; I do not write tasks.
- Every M4 minor milestone runs the same cycle: (1) local goal and acceptance criteria (this table); (2) a component spec by the Architect in `01-spec/components/`, within the agreed behaviour; (3) a prototype of its riskiest assumption, then my decision to proceed or not; (4) build, tests, QA and a docs fragment; (5) verification, with each finder confirming its fixes.
- **Model versions** follow SPEC-TECH-001 section 5.6: v0 (current main) → 1.0.0 (hardening, no number change) → optional 1.x class N solver change → 2.0.0 (hot worth only) → 3.0.0 (class S solver, only if M3.3 selects one). Each number-changing version comes in alone, with its own baseline and before/after report for Pete.
- **Repository rule.** Nothing is written to the repository before M4.1. M3 prototypes live in the workspace (`build/prototypes/`, `build/calcs/`) and only read the repository.
- **Timing rule.** No two timing runs share the machine, and no heavy compute runs alongside one (F-0061). The Planner sequences tasks to respect this.
- **Calculation notebook ids** (final; they confirm the Architect's suggestions and replace the CALC-003 id that D-0004 note 6 gave the solver prototype): CALC-003 regression noise floor; CALC-004 timing overhead (10% budget); CALC-005 research addendum checks; CALC-006 diffusion verification; CALC-007 solver candidates; CALC-008 class S derived limits; CALC-009 before/after hot worth; CALC-010 before/after solver.

## 2. Milestone table

| ID | Parent | Instrumental goal | Local acceptance criteria | Status |
|---|---|---|---|---|
| M1 | — | Approved goal brief and use cases | Brief and use cases approved (decision #7) | done |
| M2 | — | An approved behaviour spec, a research basis and a plan Pete agrees to | Behaviour spec v3 (with AC-15), literature review v3 and addendum v2, this plan and the check-in plan presented, with the sounding-board review of the open decisions (narrated slide video, by the Liaison); Pete's answers on F-0021, F-0022, F-0023, F-0080, F-0125 and F-0126 recorded | gate presented (D-0006); re-presented after M2.7 with spec v3 (D-0007) |
| M2.1 | M2 | Literature basis for the inputs and for the solver verification (AC-4, AC-3) | RES-LIT-001 v3 and RES-BEN-001 exist; QA-CIT-001 to 003 checked every cited claim; citation findings closed | done |
| M2.2 | M2 | First two-layer spec (AC-1 to AC-10) | SPEC-BEH-001 v1 and SPEC-TECH-001 v1 | done (superseded by M2.5) |
| M2.3 | M2 | A plan with clear inputs, outputs and done-when for every step, risks ranked | This file; `02-plan/tasks.md` by the Planner (v2 folds in M2.7, M3.5, M4.10, M4.11 and the answers to F-0110, F-0111, F-0113); `02-plan/checkins.md` by the Liaison | in-progress (tasks.md v1 done; v2 in D-0007 after the Architect) |
| M2.4 | M2 | Research for brief v2 and v3 (solver shortlist, hot worth, CPR note) and a cost profile of today's solver | RES-LIT-002 v2 verified by QA; CALC-002 complete with every C13 section | in-progress (CALC-002 v2 in review; its timing rules are fixed in M2.7) |
| M2.5 | M2 | Spec revised for brief v3 and decisions #3 to #10 | SPEC-BEH-001 v2, SPEC-TECH-001 v2; F-0025 closed; F-0060, F-0061 confirmed by the Engineer | done except F-0060 (reopened; moved to M2.7). F-0061 closed |
| M2.7 | M2 | Spec revised for decision #11 / AC-15 (separate model package) and the timing protocol made usable (F-0060, F-0120, F-0112) | SPEC-BEH-001 v3 and SPEC-TECH-001 v3: package layout, data files, adapter, identity rules, CLIs, test split, version stamp location, import-isolation test; section 16 lists F-0021, F-0022, F-0023, F-0080, F-0125, F-0126 with Q1 shown as decided; root-cause review RCR-001 of section 11; F-0060 and F-0120 confirmed by the Engineer, F-0112 by the Planner | in-progress (Architect, D-0007) |
| M2.6 | M2 | The research numbers behind model inputs and customer notes reproduce independently | CALC-005 reproduces every RES-LIT-002 number or a finding is raised (F-0040); BM-07-2D values in CALC-001 reproduce (F-0020); Researcher confirms F-0040, Architect confirms F-0020; QA reruns CALC-005 | in-progress (Test Engineer, D-0006 group B). Must close before M4.5 (hot worth) and before M4.2 judges V-05; it does not hold the M2 gate |
| M3 | — | The project's riskiest assumptions tested before the full build | M3.1 to M3.5 accepted; full-build proposal and solver result presented at the M3 gate | planned |
| M3.1 | M3 | Regression lock prototype: the v0 baseline B0 exists and the lock can tell a real change from noise (risk R3) | `make_bwr_regression_baseline.py` prototype runs unchanged on main at a recorded commit and produces every case of SPEC-TECH-001 7.1 with the 7.3 metadata; a second run on main is bit-identical; CALC-003 sets a lock tolerance per key at or below the B-8.2 ceiling, or a finding is raised; files kept in the workspace until M4.1 copies them into the repository | planned (first M3 work) |
| M3.2 | M3 | Solver verification spike: the solve is correct where it matters most, and the Chebyshev bound holds on the hardest loadings we can find (risk R1, AC-3) | CALC-006 v1 covers V-02, V-05 (if CALC-001 has BM-07-2D), V-10, V-13 on the adversarial set, and V-14; the adversarial set of 6.6 is generated with its seeds and script and stored in the workspace; largest DR found versus β reported per core and solve type; any physics error or any DR above β is a customer-owned finding (B-8.3); V-14 spread reported for F-0021 | planned (after M3.1, or in parallel if no timing run is active) |
| M3.3 | M3 | Solver-speed prototype: find the fastest admissible solve method with measured evidence (AC-9, risk R5) | The four candidates of SPEC-TECH-001 11.4 (and combinations) run behind a prototype seam in `build/prototypes/solver/` on v0; CALC-007 reports items 1 to 7 of 11.3 under the timing rules of 11.1 against v0 timed in the same session; class N/S judged under 7.5 on the M3.1 regression cases and the M3.2 adversarial set; selection by 11.5 with Pete's answer on F-0080; QA reruns CALC-007; I decide to proceed to M4.6 or keep v0 | planned (needs M3.1, M3.2; class S judgement needs M3.4; final selection needs F-0080) |
| M3.4 | M3 | Class S limits for derived outputs confirmed, and the rod-search amplification risk measured (F-0082) | CALC-008 derives each limit of 7.5 from the code's formulas, checks them by direct perturbation, and measures how far a sub-pcm solve change moves `rod_x`, `keff_rod` and rodded powers; version 2 adds the stored adversarial set; Architect replaces "provisional" in 7.5; QA reruns it | in-progress (Test Engineer, D-0006 group C); must close before M3.3 judges any class S candidate |
| M3.5 | M3 | Package-split prototype: moving the model into `toybwr/` changes no number and breaks no caller (AC-15, AC-2, risk R8) | In a workspace export of main (`build/prototypes/split/`, nothing written to the repository): the split of SPEC-TECH-001 v3 applied; the existing tests (`test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py`) pass unchanged; every B0 case is bit-identical through `ssga.bwr_toy` and through `toybwr`; the identity rules and the import-isolation test pass; both CLIs give byte-identical output; `run_bwr_benchmark.py` with pool workers and the CPGA's calls (from the CPGA branch export) run unchanged; `toybwr` tests run with `ssga` not importable; I decide to proceed to M4.10 or re-plan | planned (needs M2.7 and M3.1's B0; light compute, not alongside a timing run) |
| M4 | — | The hardened model built, verified and documented | M4.1 to M4.10 accepted (and M4.11 if it applies); general docs exist (M4→M5 gate) | planned |
| M4.1 | M4 | Regression lock in the repository before any product code change (AC-1, AC-5) | B0 files, baseline generator, the regression test (through `ssga.bwr_toy`, which stays valid after the split) and the stored adversarial set at the paths of SPEC-TECH-001 v3; passes on unchanged product code; Test Engineer's test plan exists. The new model test files land in M4.10, written against `toybwr` | planned (first M4 work) |
| M4.10 | M4 | The model in its own package, GA glue on the GA side, every old name and path still working (AC-15, AC-2) | `toybwr/` and the `ssga.bwr_toy` adapter as SPEC-TECH-001 v3 says; regression lock passes bit-identical against B0; existing tests pass unchanged; new model test files import only `toybwr`; identity, data-copy guard and import-isolation tests pass; both CLIs byte-identical; F-0125 and F-0126 as Pete decides | planned (needs M4.1 and the M3.5 proceed decision; before M4.2 to M4.6) |
| M4.2 | M4 | Diffusion solve verification complete and reproducible (AC-3) | CALC-006 covers V-01 to V-15 with the pass rules of 6.4; fast subset (m ≤ 4) in pytest; coarse-mesh error numbers for the manual (6.7); QA reruns CALC-006 | planned (needs M2.6 for V-05) |
| M4.3 | M4 | Clear errors at every public entry point, within the time budget (AC-6, AC-9 part 2) | Every rule of SPEC-TECH-001 section 4 with its message and a test; F-0022 as Pete decides; no existing caller's input rejected (4.7); CALC-004 shows hardened ≤ 1.10 × main at P = 75 and 100 on each core; regression lock passes | planned (needs M4.1) |
| M4.4 | M4 | Version stamp, bit-identical solver seam and diagnostics in `toybwr`; release 1.0.0 (AC-10, AC-2) | Section 5 identifier at every place of 5.2, in `toybwr` and through the adapter; `ToyBWR._solve` with `"cheb-v0"` bit-identical under the lock; F-0023 as Pete decides; CALC-004 rerun covers the diagnostics; lock passes against B0; 1.0.0 tagged on the team branch | planned (needs M4.1; M4.3 may run alongside) |
| M4.5 | M4 | Hot worth change as its own model version 2.0.0 (AC-11, AC-1) | Only `control.rod_worth_hot_dk_inf` 0.16 → 0.22 in all three data files, plus `RELEASED_DATA_SHA256` and `MODEL_VERSION`; B1 baseline; existing tests pass on the new numbers; CALC-009 before/after report (7.7) checked by the Test Engineer; one-page summary to Pete (check-in); GA developers told before merge (B-8.9) | planned (needs M4.4 and M2.6 closed) |
| M4.6 | M4 | The selected solve method in the product (AC-9) | Only if M3.3 selected a method. Class N: lands as 1.x after M4.4 (it plugs in behind the seam; F-0113), MINOR version, lock within B-8.2. Class S: lands as 3.0.0 after M4.5, with B2 baseline, CALC-010 before/after report and Pete's check-in; F-0021 option B rides along if Pete chose it. Either way: V-13 on the adversarial set, V-14 not worse, final speed-up re-timed under 11.1; QA reruns CALC-010 | planned (needs M3.3; skipped if no candidate passes) |
| M4.7 | M4 | Every model input traced to a source or stated as assumed, and the research rationale in the manual (AC-4, AC-11 to AC-14) | Data `about` fields and manual provenance per RES-LIT-001 section 9; AC-12 diffusion-parameter appendix; AC-13 CPR note; AC-14 rationale (hot worth, solver choice with M3.3 numbers, CPR); F-0002, F-0003, F-0005 wording applied; QA checks every citation in the docs | planned (solver rationale part needs M3.3) |
| M4.8 | M4 | User guide, manual update and glossary appendix (AC-7, AC-8) | User guide covers UC-001 to UC-006 with units for every result key; Tables 6 and 7 match SPEC-TECH-001 3.1 and 3.4 (F-0024); glossary includes the spec's proposed entries; manual quotes the numbers of the final version; Pete's voice, "the developers" as self-reference | planned |
| M4.9 | M4 | Integration: the final version works for every existing user, and the model stands alone (AC-2, AC-15) | Integration tests: reference GA, `benchmarks/` scripts, `tests/test_ssga.py` and the CPGA usage of EXT-CPGA-001 (shim test, plus the CPGA branch's real calls in a workspace export) run unchanged on the final version; `toybwr` tests pass with `ssga` not importable; import-isolation test passes; full suite ≤ 5 min; lock passes against the final baseline; CALC-004 rerun on the final version; branch ready for the pull request | planned (last M4 work) |
| M4.11 | M4 | Conditional: per-loading convergence (F-0021 option B) as its own MAJOR version when no class S solver change carries it (F-0113) | Only if Pete picks F-0021 B and M3.3 selects no class S method. Lands after M4.5 as its own MAJOR version: own baseline, before/after report, judged by the class S limits of 7.5, check-in with Pete before merge | conditional (F-0021) |
| M5 | — | Independent checks of the built product | Beta Tester walks UC-001 to UC-006 from the docs alone; Test Engineer's test results; QA review of code, tests and notebooks (reruns of CALC-006, CALC-007, CALC-008, CALC-009, CALC-010); all findings closed (M5→M6 gate) | planned |
| M6 | — | Appendices confirmed and package complete | Appendices (glossary, AC-12, AC-13, AC-14, use-case appendices) walked through and confirmed; release notes and manifest by the Release Manager; `docs/appendices/_lessons.md` by me | planned |
| M7 | — | Pete's sign-off and delivery | Pete signs off; pull request opened in the repository by the Release Manager | planned |

## 3. Dependencies in one place

- M2.6 → M4.5 (hot worth needs CALC-005) and M4.2 (V-05 needs BM-07-2D in CALC-001).
- M3.1 → M3.2, M3.3, M3.5, M4.1. The baseline must exist before any code is touched.
- M2.7 → M3.5 and every M3 task that uses SPEC-TECH-001 section 11 (F-0060, F-0120) or the F-0112 defaults. M3.1 may start on the F-0112 defaults.
- M3.5 → M4.10. F-0125 (Pete) → M3.5 layout and M4.10; F-0126 (Pete) → M4.8 wording.
- M3.2 → M3.3 and M3.4 v2 (they need the stored adversarial set).
- M3.4 → M3.3's class S judgement.
- F-0080 (Pete) → M3.3's final selection only.
- F-0021 (Pete) → M4.6 (option B rides with a class S version) and the V-14 pass rule.
- F-0022 (Pete) → M4.3. F-0023 (Pete) → M4.4 and CALC-004.
- M3 gate → all of M4.
- M4.1 → M4.10 → every other M4 minor milestone (all later code changes land in `toybwr/`).
- M4.4 (1.0.0) → M4.5 (2.0.0) → M4.6 if class S (3.0.0), or M4.11 if F-0021 B without class S. A class N M4.6 may land any time after M4.4.
- M3.3 → M4.7 (solver rationale) and M4.8 (method named in the manual).
- M4.1 to M4.8, M4.10 (and M4.11 if it applies) → M4.9 → M5.

## 4. Risks, ranked

| # | Risk | Where it is tested | If it happens |
|---|---|---|---|
| R1 | A physics error or a loading whose dominance ratio exceeds the Chebyshev bound (CALC-002 found none on 256 random loadings per core; the adversarial search is harder) | M3.2 | Customer-owned finding with options; dependent work pauses (B-8.3) |
| R2 | Sub-pcm solver differences amplified by the rod search's stopping slack into bundle-power changes above 0.5% | M3.4, then M3.3 | Architect re-specifies class S handling of the rod search; I re-plan M3.3 |
| R3 | Silent drift: a hardening change moves a number | M3.1, then the lock in M4.1 | Lock fails; fix before merge |
| R4 | No candidate is fast enough (RES-LIT-002 estimates are graded Weak; the 240 core gains least) | M3.3 | v0 stays; timings reported to Pete (B-10.3); M4.6 skipped |
| R5 | Input checks cost more than 10% | M4.3 prototype (CALC-004 on the checks alone) | Architect moves checks out of the hot path |
| R6 | Lock tolerance cannot sit below the B-8.2 ceiling (BLAS or numpy noise) | M3.1 (CALC-003) | Finding to me; the lock design changes before M4.1 |
| R7 | The CPGA thread is broken by a change | M3.5, M4.3 (4.7 confirmation), M4.9 | Fix before merge; the Liaison tells the CPGA thread before each version merge |
| R8 | The package split breaks a caller through module identity, the default data path, the cached model, monkeypatching of module names, pickling in pool workers, or a drifting data copy | M3.5, then M4.10 | Architect revises the adapter design; I re-plan M4.10 |
| R9 | The timing protocol leaves M3.3 with no judged headline (F-0120) | M2.7 (protocol fix), M3.3 | Flagged configurations come to me for a decision |
