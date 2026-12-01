---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M3
version: 5
status: in-review
owner: team
inputs: [D-0014, D-0013, "decision #14", "decision #15", CALC-007 v5, QA-RERUN-CALC-007, D-0009, SPEC-TECH-001 v4, PLAN-TASKS-001 v3, F-0142, F-0143, F-0144, F-0147, F-0148, F-0149, F-0150, F-0152, F-0153, F-0155, F-0157, BRIEF-001 v5, "decision #11", "decision #12", "decision #13", "log/sounding-board/committee-m2.md", D-0008, F-0127, F-0128, F-0132, F-0133, F-0134, F-0060, F-0110, F-0111, F-0112, F-0113, F-0120, F-0125, F-0126, D-0006, D-0007, UC-001, SPEC-BEH-001 v2, SPEC-TECH-001 v2, RES-LIT-001 v3, RES-LIT-002 v2, RES-BEN-001 v2, QA-CIT-003, CALC-001, CALC-002 (draft), D-0001, D-0003, D-0004, D-0005]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

> **Note (D-0017, decision #16).** Pete chose M3 gate option B at 23:15Z on 1 December: proceed without per-loading convergence. M4.11 is not run, so the parts of section 3a that concern it (M4.11, WT-m, WT-n, WT-z) and risk R12 no longer apply. The M4 path is the option C plan of PLAN-TASKS-001 v6.2, section 6.13. The version sequence is 1.0.0 → `2.0.0-dev.1` (hot worth) → 2.0.0. The rest of this version stands.

# Milestones

**Change note (version 5, D-0014; T-M3-13, F-0212).** M3 is complete, subject to Pete's gate answer.
1. **Decisions #14 and #15.** A new solve method must pass V-13 outright (#14). Per-loading convergence is judged by its own decision #13 rule (#15).
2. **M3.3 result: v0's solver stays.** C4 was the only admissible candidate, and it fails the 1.3x bar: M = 0.15, about 6.6x slower. M4.6 is skipped and the long-run cell is not needed.
3. **M3.6 result: per-loading convergence on v0's method is adopted.** Cost c = 1.038 [0.998, 1.078] (repeated 1.035); class S under all modes; R3 met. M4.11 lands it after M4.5, and batch dependence drops to round-off, so Decision 2 is no longer needed.
4. **Decision 3 withdrawn (D-0011).** Section 5 is rewritten.
5. **M4 kept lean** for the final pull request projected for 2 December, 18:00 to 22:00 UTC (section 3a).

**Change note (version 4, D-0009).** (1) F-0147: the order of the internal number-moving steps follows SPEC-TECH-001 v4: hot worth (M4.5), then a class S solver (M4.6), then per-loading convergence (M4.11). Section 1, the M4.6 and M4.11 rows and section 3 now say so. (2) F-0148: the M3.6 cost series is a section of CALC-007. (3) F-0149: M4.1 copies the CALC-012 batch set, and M4.12 reruns CALC-012 on the final version. (4) Status of M2.6, M2.8 and M3.1 to M3.6 brought up to date after D-0008. (5) New section 5: the three customer decisions now with Pete (F-0142 to F-0144, F-0153) and exactly which steps wait for each. (6) Risks R1, R2 and R10 occurred in M3; the risk table says where each now stands.

**Change note (version 3, D-0008).** Decisions #12 and #13. (1) GA users rerun once, on the final model: every number-moving change (hot worth, per-loading convergence if adopted, a class S solver if selected) still comes in one at a time on the team branch, each as its own internal model version with its own baseline and before/after report (AC-1), but only the final version reaches GA users. New M4.12 (final model version) makes that version and its cumulative report. (2) One pull request at M7; no version merges to main before it. (3) `toybwr` is for any optimizer (for example simulated annealing), so its interface stays optimizer-neutral (M2.8, M3.5, M4.10). Committee recommendations adopted (#13): F-0021 is measured now (CALC-012 in M3.2) and per-loading convergence is prototyped (new M3.6) and folded into the final version if it costs at most 5% and causes no delay; M4.11 becomes the internal per-loading convergence step and is no longer tied to the absence of a class S method. F-0080 B with paired timings; float32 treated as class S. Version stamp in every saved GA result (M4.4). New M2.8 (spec v4). Notebook ids CALC-011 to CALC-014 added (F-0133). M2 gate passed (#13).

**Change note (version 2, D-0007).** Decision #11 and AC-15: the toy model becomes its own GA-independent package. New M2.7 (spec v3 for AC-15 and the timing-protocol fixes), new M3.5 (package-split prototype), new M4.10 (package split in the repository, right after M4.1), new conditional M4.11 (F-0021 option B without a class S method, F-0113). The alias leaves M4.4; M4.1, M4.6 and M4.9 changed to match. Minor milestone ids are labels; the order is in section 3.
Track: standard (D-0001; no fast track)
Team: standard — roster in 02-plan/team.md

## 1. How to read this plan

- Each row is a milestone or a minor milestone. A minor milestone has one **instrumental goal**: what it must achieve for its parent milestone to succeed.
- The Planner turns each open minor milestone into tasks in `02-plan/tasks.md`. I set the milestones; I do not write tasks.
- Every M4 minor milestone runs the same cycle: (1) local goal and acceptance criteria (this table); (2) a component spec by the Architect in `01-spec/components/`, within the agreed behaviour; (3) a prototype of its riskiest assumption, then my decision to proceed or not; (4) build, tests, QA and a docs fragment; (5) verification, with each finder confirming its fixes.
- **Model versions** (decisions #12 and #13; SPEC-TECH-001 v4 section 5.6 states the exact identifiers): v0 (current main) → 1.0.0 (hardening and package split, no number change; internal) → optional 1.x class N solver change (internal) → internal number-moving steps, one change each, in this order: hot worth (M4.5), class S solver if M3.3 selects one (M4.6), per-loading convergence if M3.6 adopts it (M4.11) → the final version (M4.12). The order follows SPEC-TECH-001 v4 5.6 (F-0147, ruled in D-0009), the only version GA users see. Each internal step has its own identifier, baseline and before/after report (AC-1); M4.12 adds the cumulative report against v0 that GA users and the CPGA rerun against. Nothing merges to main before M7 (one pull request).
- **Repository rule.** Nothing is written to the repository before M4.1. M3 prototypes live in the workspace (`build/prototypes/`, `build/calcs/`) and only read the repository.
- **Timing rule.** No two timing runs share the machine, and no heavy compute runs alongside one (F-0061). The Planner sequences tasks to respect this.
- **Calculation notebook ids** (final; they confirm the Architect's suggestions and replace the CALC-003 id that D-0004 note 6 gave the solver prototype): CALC-003 regression noise floor; CALC-004 timing overhead (10% budget); CALC-005 research addendum checks; CALC-006 diffusion verification; CALC-007 solver candidates; CALC-008 class S derived limits; CALC-009 before/after hot worth; CALC-010 before/after solver; and, added in v3 (F-0133): CALC-011 timing calibration on v0 (F-0127); CALC-012 batch dependence (F-0021 measurement, a standing check rerun with every solver change); CALC-013 before/after per-loading convergence; CALC-014 final-version report (cumulative, v0 to the final version). The M3.6 per-loading convergence cost series is a section of CALC-007 ("M3.6: per-loading convergence cost (11.7)"), rerun by QA with CALC-007 (F-0148). CALC-002 stays the v0 cost-profile record and is not reopened.

## 2. Milestone table

| ID | Parent | Instrumental goal | Local acceptance criteria | Status |
|---|---|---|---|---|
| M1 | — | Approved goal brief and use cases | Brief and use cases approved (decision #7) | done |
| M2 | — | An approved behaviour spec, a research basis and a plan Pete agrees to | Behaviour spec v3 (with AC-15), literature review v3 and addendum v2, this plan and the check-in plan presented, with the sounding-board review of the open decisions (narrated slide video, by the Liaison); Pete's answers on F-0021, F-0022, F-0023, F-0080, F-0125 and F-0126 recorded | done (decision #13: approved with the committee's recommendations, plus decision #12) |
| M2.1 | M2 | Literature basis for the inputs and for the solver verification (AC-4, AC-3) | RES-LIT-001 v3 and RES-BEN-001 exist; QA-CIT-001 to 003 checked every cited claim; citation findings closed | done |
| M2.2 | M2 | First two-layer spec (AC-1 to AC-10) | SPEC-BEH-001 v1 and SPEC-TECH-001 v1 | done (superseded by M2.5) |
| M2.3 | M2 | A plan with clear inputs, outputs and done-when for every step, risks ranked | This file; `02-plan/tasks.md` by the Planner (v2 folds in M2.7, M3.5, M4.10, M4.11 and the answers to F-0110, F-0111, F-0113); `02-plan/checkins.md` by the Liaison | in-progress (tasks.md v2 done; v3 in D-0008 after spec v4 and this file v3; check-in plan to be revised by the Liaison for decision #12) |
| M2.4 | M2 | Research for brief v2 and v3 (solver shortlist, hot worth, CPR note) and a cost profile of today's solver | RES-LIT-002 v2 verified by QA; CALC-002 complete with every C13 section | in-progress (CALC-002 v2 in review; its timing rules are fixed in M2.7) |
| M2.5 | M2 | Spec revised for brief v3 and decisions #3 to #10 | SPEC-BEH-001 v2, SPEC-TECH-001 v2; F-0025 closed; F-0060, F-0061 confirmed by the Engineer | done except F-0060 (reopened; moved to M2.7). F-0061 closed |
| M2.7 | M2 | Spec revised for decision #11 / AC-15 (separate model package) and the timing protocol made usable (F-0060, F-0120, F-0112) | SPEC-BEH-001 v3 and SPEC-TECH-001 v3: package layout, data files, adapter, identity rules, CLIs, test split, version stamp location, import-isolation test; section 16 lists F-0021, F-0022, F-0023, F-0080, F-0125, F-0126 with Q1 shown as decided; root-cause review RCR-001 of section 11; F-0060 and F-0120 confirmed by the Engineer, F-0112 by the Planner | done except the Engineer's confirmations of F-0060 and F-0120 (D-0008). F-0112 closed |
| M2.8 | M2 | Spec records decisions #12 and #13: one final number-moving version, optimizer-neutral `toybwr`, the committee's recommendations | SPEC-BEH-001 v4 and SPEC-TECH-001 v4: version sequence with internal steps and one final version (5.5, 5.6, 7.6, 7.7, B-8.4, B-8.5, B-8.9); per-loading convergence specified as a prototype candidate and an internal step, with its adoption rule; F-0021 measurement (CALC-012) and standing batch-dependence check; paired timing rule and F-0080 B bars (11.1, 11.3, 11.5), float32 class S by default; version stamp in saved GA results; optimizer-neutral review of the `toybwr` interface; F-0022 A, F-0023 B, F-0125 A, F-0126 A as decided; F-0132 fixed; F-0020 confirmed; section 16 shows every decision as made | accepted (D-0010): F-0154 closed; spec v5.1 carries the M3 team findings |
| M2.6 | M2 | The research numbers behind model inputs and customer notes reproduce independently | CALC-005 reproduces every RES-LIT-002 number or a finding is raised (F-0040); BM-07-2D values in CALC-001 reproduce (F-0020); Researcher confirms F-0040, Architect confirms F-0020; QA reruns CALC-005 | accepted (D-0010): F-0101 and F-0145 closed; F-0146 deferred as polish |
| M3 | — | The project's riskiest assumptions tested before the full build | M3.1 to M3.6 accepted; full-build proposal and solver result presented at the M3 gate | complete pending Pete's M3 gate answer (D-0014): full-build proposal and C17 briefing presented |
| M3.1 | M3 | Regression lock prototype: the v0 baseline B0 exists and the lock can tell a real change from noise (risk R3) | `make_bwr_regression_baseline.py` prototype runs unchanged on main at a recorded commit and produces every case of SPEC-TECH-001 7.1 with the 7.3 metadata; a second run on main is bit-identical; CALC-003 sets a lock tolerance per key at or below the B-8.2 ceiling, or a finding is raised; files kept in the workspace until M4.1 copies them into the repository | accepted (D-0010): CALC-003 rerun clean; F-0150 and F-0155 closed; F-0184 fixed in D-0010 before M4.1 copies the generator |
| M3.2 | M3 | Solver verification spike: the solve is correct where it matters most, and the Chebyshev bound holds on the hardest loadings we can find (risk R1, AC-3) | CALC-006 v1 covers V-02, V-05 (if CALC-001 has BM-07-2D), V-10, V-13 on the adversarial set, and V-14; the adversarial set of 6.6 is generated with its seeds and script and stored in the workspace; largest DR found versus β reported per core and solve type; any physics error or any DR above β is a customer-owned finding (B-8.3); V-14 spread reported; CALC-012 measures batch dependence on GA-shaped batches seeded with the slowest-converging loadings (largest change in k-eff, cycle length and objective, and rank flips, all three cores) as the before-measurement for F-0021 | accepted (D-0011) |
| M3.3 | M3 | Solver-speed prototype: find the fastest admissible solve method with measured evidence (AC-9, risk R5) | CALC-011 calibration done on v0 (F-0127), including an A/A paired run of the headline case; the four candidates of SPEC-TECH-001 11.4 (and combinations) run behind a prototype seam in `build/prototypes/solver/` on v0; CALC-007 reports items 1 to 7 of 11.3 under the timing rules of 11.1 (medians of repeated paired timings, fixed thread count, spread stated) against v0 timed in the same session; float32 treated as class S unless the class N check shows otherwise; CALC-012 rerun on every candidate; class N/S judged under 7.5 on the M3.1 regression cases and the M3.2 adversarial set; selection by 11.5 under F-0080 B (class N ≥ 1.1x, class S ≥ 1.3x on the headline case; the report says openly that a class S method is unlikely to reach 1.3x on the 240 core); QA reruns CALC-007; I decide to proceed to M4.6 or keep v0 | accepted (D-0014): v0's solver stays; C1, C1b, C1a, C1a+C1b not admissible (decision #14 V-13; F-0193); C4 admissible but M 0.15 [0.11, 0.20] against the 1.3x bar (CALC-007 v5; QA-RERUN-CALC-007) |
| M3.4 | M3 | Class S limits for derived outputs confirmed, and the rod-search amplification risk measured (F-0082) | CALC-008 derives each limit of 7.5 from the code's formulas, checks them by direct perturbation, and measures how far a sub-pcm solve change moves `rod_x`, `keff_rod` and rodded powers; version 2 adds the stored adversarial set; Architect replaces "provisional" in 7.5; QA reruns it | accepted (D-0014): 7.5 limits final in SPEC-TECH-001 v6.1 (F-0082 closed); rodded-output rule: a verdict is final only when all five modes agree (Decision 3 withdrawn) |
| M3.5 | M3 | Package-split prototype: moving the model into `toybwr/` changes no number and breaks no caller (AC-15, AC-2, risk R8) | In a workspace export of main (`build/prototypes/split/`, nothing written to the repository): the split of SPEC-TECH-001 v3 applied; the existing tests (`test_bwr_toy.py`, `test_reference_ga.py`, `test_ssga.py`) pass unchanged; every B0 case is bit-identical through `ssga.bwr_toy` and through `toybwr`; the identity rules and the import-isolation test pass; both CLIs give byte-identical output; `run_bwr_benchmark.py` with pool workers and the CPGA's calls (from the CPGA branch export) run unchanged; `toybwr` tests run with `ssga` not importable; the `toybwr` interface passes the optimizer-neutral review of SPEC-TECH-001 v4; I decide to proceed to M4.10 or re-plan | accepted (D-0011) |
| M3.6 | M3 | Per-loading convergence prototype: decide whether each loading converging on its own goes into the final version (F-0021, decision #13) | Per-row stopping behind the prototype seam of M3.3 (rows stop on their own test; finished rows leave the batch); the class check of 7.5 on the regression cases and the adversarial set (class S limits); CALC-012 rerun shows batch dependence at round-off level; cost measured by medians of repeated paired timings at a fixed thread count on the 240 headline case, spread stated, in the M3.3 session. Adopt if the cost is at most 5% and it does not delay the final version (M4.12); otherwise option C (document the CALC-012 effect; CALC-012 stays a standing check). I record the decision | accepted (D-0014): per-loading convergence on v0's method adopted; c 1.038 [0.998, 1.078], name-offset bound |g| ≤ 0.055 (F-0246); class S final; R3 met; V-13 same as v0 (decision #15) |
| M4 | — | The hardened model built, verified and documented | M4.1 to M4.10 and M4.12 accepted (and M4.6 and M4.11 if they apply); general docs exist (M4→M5 gate) | planned |
| M4.1 | M4 | Regression lock in the repository before any product code change (AC-1, AC-5) | B0 files, baseline generator, the regression test (through `ssga.bwr_toy`, which stays valid after the split), the stored adversarial set and the CALC-012 batch set `bwr_toy_batch_set.json` (byte-identical to the workspace copy; F-0149) at the paths of SPEC-TECH-001 v4; passes on unchanged product code; Test Engineer's test plan exists. The new model test files land in M4.10, written against `toybwr` | planned (first M4 work) |
| M4.10 | M4 | The model in its own package, GA glue on the GA side, every old name and path still working (AC-15, AC-2) | `toybwr/` and the `ssga.bwr_toy` adapter as SPEC-TECH-001 v3 says; regression lock passes bit-identical against B0; existing tests pass unchanged; new model test files import only `toybwr`; identity, data-copy guard and import-isolation tests pass; both CLIs byte-identical; F-0125 A and F-0126 A (decided, #13); the `toybwr` public interface is optimizer-neutral (no GA terms or GA state in new names; frozen names unchanged) as SPEC-TECH-001 v4 says | planned (needs M4.1 and the M3.5 proceed decision; before M4.2 to M4.6) |
| M4.2 | M4 | Diffusion solve verification complete and reproducible (AC-3) | CALC-006 covers V-01 to V-15 with the pass rules of 6.4; fast subset (m ≤ 4) in pytest; coarse-mesh error numbers for the manual (6.7); QA reruns CALC-006 | planned (needs M2.6 for V-05) |
| M4.3 | M4 | Clear errors at every public entry point, within the time budget (AC-6, AC-9 part 2) | Every rule of SPEC-TECH-001 section 4 with its message and a test; F-0022 as Pete decides; no existing caller's input rejected (4.7); CALC-004 shows hardened ≤ 1.10 × main at P = 75 and 100 on each core; regression lock passes | planned (needs M4.1) |
| M4.4 | M4 | Version stamp, bit-identical solver seam and diagnostics in `toybwr`; internal version 1.0.0 (AC-10, AC-2) | Section 5 identifier at every place of 5.2, in `toybwr` and through the adapter; the identifier written into every saved GA result of the repository's GA scripts (benchmarks, reference GA), as SPEC-TECH-001 v4 says (#13); `ToyBWR._solve` with `"cheb-v0"` bit-identical under the lock; F-0023 B (diagnostic keys); CALC-004 rerun covers the diagnostics; lock passes against B0; 1.0.0 tagged on the team branch (internal; not merged) | planned (needs M4.1; M4.3 may run alongside) |
| M4.5 | M4 | Hot worth change as the first internal number-moving step (AC-11, AC-1) | Only `control.rod_worth_hot_dk_inf` 0.16 → 0.22 in all three data files, plus `RELEASED_DATA_SHA256` and the step's identifier (5.6 v4); its own baseline; existing tests pass on the new numbers; CALC-009 before/after report (7.7) checked by the Test Engineer; nothing merged to main | planned (needs M4.4 and M2.6 closed) |
| M4.6 | M4 | The selected solve method in the product (AC-9) | Only if M3.3 selected a method. Class N: lands as an internal 1.x after M4.4 (it plugs in behind the seam; F-0113, F-0132), MINOR version, lock within B-8.2. Class S: lands as an internal number-moving step after M4.5 and before M4.11 (F-0147), with its own baseline and CALC-010 before/after report. Either way: V-13 on the adversarial set, CALC-012 not worse, final speed-up re-timed under 11.1 (paired); QA reruns CALC-010 | skipped (D-0014): no admissible candidate passed its bar |
| M4.7 | M4 | Every model input traced to a source or stated as assumed, and the research rationale in the manual (AC-4, AC-11 to AC-14) | Data `about` fields and manual provenance per RES-LIT-001 section 9; AC-12 diffusion-parameter appendix; AC-13 CPR note; AC-14 rationale (hot worth, solver choice with M3.3 numbers, CPR); F-0002, F-0003, F-0005 wording applied; QA checks every citation in the docs | planned (solver rationale part needs M3.3) |
| M4.8 | M4 | User guide, manual update and glossary appendix (AC-7, AC-8) | User guide covers UC-001 to UC-006 with units for every result key; Tables 6 and 7 match SPEC-TECH-001 3.1 and 3.4 (F-0024); glossary includes the spec's proposed entries; manual quotes the numbers of the final version; Pete's voice, "the developers" as self-reference | planned |
| M4.9 | M4 | Integration: the final version works for every existing user, and the model stands alone (AC-2, AC-15) | Integration tests: reference GA, `benchmarks/` scripts, `tests/test_ssga.py` and the CPGA usage of EXT-CPGA-001 (shim test, plus the CPGA branch's real calls in a workspace export) run unchanged on the final version; `toybwr` tests pass with `ssga` not importable; import-isolation test passes; full suite ≤ 5 min; lock passes against the final baseline (M4.12); CALC-004 rerun on the final version; saved GA results carry the identifier; branch ready for the single pull request | planned (last M4 work) |
| M4.11 | M4 | Conditional: per-loading convergence as an internal number-moving step (F-0021, decision #13) | Only if M3.6 adopts it. Lands last of the internal steps: after M4.5, and after a class S M4.6 if there is one (F-0147), behind the seam: own identifier and baseline; CALC-013 before/after report; judged by the class S limits of 7.5; CALC-012 shows round-off-level batch dependence; cost re-timed (paired) at most 5% on the headline case. If it would delay M4.12, I drop it and record option C | **dropped (decision #16, gate option B, 23:15Z)**: option C; the batch effect is documented in the manual (F-0144) |
| M4.12 | M4 | The final model version: the one version GA users rerun against (decision #12) | Released identifier (2.0.0 unless SPEC-TECH-001 v4 says otherwise) on the numbers of the last internal step; final baseline; the lock reads it; CALC-012 rerun on the final version (the number the manual states under option C, and a row of CALC-014; F-0149); CALC-014 cumulative report (v0 → final) with the internal step reports attached; one check-in with Pete (per-step reports and the cumulative summary together); the Liaison tells the GA developers and the CPGA thread once, before the pull request | planned (needs M4.5, and M4.6 and M4.11 if they apply) |
| M5 | — | Independent checks of the built product | Beta Tester walks UC-001 to UC-006 from the docs alone; Test Engineer's test results; QA review of code, tests and notebooks (reruns of CALC-006, CALC-007, CALC-008, CALC-009, CALC-010); all findings closed (M5→M6 gate) | planned |
| M6 | — | Appendices confirmed and package complete | Appendices (glossary, AC-12, AC-13, AC-14, use-case appendices) walked through and confirmed; release notes and manifest by the Release Manager; `docs/appendices/_lessons.md` by me | planned |
| M7 | — | Pete's sign-off and delivery | Pete signs off; the single pull request (decision #12) opened in the repository by the Release Manager | planned |

## 3. Dependencies in one place

- M2.6 → M4.5 (hot worth needs CALC-005) and M4.2 (V-05 needs BM-07-2D in CALC-001).
- M3.1 → M3.2, M3.3, M3.5, M4.1. The baseline must exist before any code is touched.
- M2.8 → M3.5, M3.6, the M3.3 candidate session (paired rule), and tasks.md v3. M3.1, M3.2, M3.4 (CALC-008 v1) and CALC-011 do not wait for it.
- M2.7 → M3.5 and every M3 task that uses SPEC-TECH-001 section 11 (F-0060, F-0120) or the F-0112 defaults. M3.1 may start on the F-0112 defaults.
- M3.5 → M4.10. F-0125 A and F-0126 A are decided (#13).
- M3.2 → M3.3 and M3.4 v2 (they need the stored adversarial set).
- M3.4 → the class S judgement in M3.3 and M3.6.
- M3.2 (CALC-012) → M3.6. M3.3's timing session → M3.6's cost measurement.
- CALC-011 → the M3.3 candidate session (WT-2).
- M3.6 → M4.11.
- M3 gate → all of M4.
- M4.1 → M4.10 → every other M4 minor milestone (all later code changes land in `toybwr/`).
- M4.4 (1.0.0) → M4.5 (hot worth) → M4.6 if class S → M4.11 if adopted → M4.12 (final) (F-0147). A class N M4.6 may land any time after M4.4 (after the seam; F-0132).
- M3.3 → M4.7 (solver rationale) and M4.8 (method named in the manual).
- M4.1 to M4.8, M4.10, M4.12 (and M4.11 if it applies) → M4.9 → M5.

## 3a. Lean M4 path (v5, D-0014)

These run in order:
1. M4.1 (lock), then M4.10 (split).
2. M4.4 (stamp and seam, 1.0.0), with M4.2, M4.3, M4.7 and M4.8 running alongside after M4.10.
3. M4.5 (hot worth, 2.0.0-dev.1).
4. M4.11 (per-loading convergence on v0's method, 2.0.0-dev.2).
5. M4.12 (final 2.0.0).
6. M4.9 (integration), then M5 to M7.

M4.6 is skipped. Prototype work carries over:
- the M3.5 split prototype into M4.10;
- the lean row-stop export `Lv` into M4.11;
- the regression generator and batch set into M4.1.

Each minor milestone still runs the five-step cycle, but a component spec that only restates an accepted prototype is a short note, not a new document. Timing windows in M4: WT-b (CALC-004), WT-d (M4.4), WT-m and WT-n (M4.11 re-time, with a headline A/A in the product layout), and WT-z (CALC-014). WT-e and WT-f are dropped.

## 4. Risks, ranked

| # | Risk | Where it is tested | If it happens |
|---|---|---|---|
| R1 | A physics error or a loading whose dominance ratio exceeds the Chebyshev bound (CALC-002 found none on 256 random loadings per core; the adversarial search is harder) | M3.2 | Customer-owned finding with options; dependent work pauses (B-8.3). **Occurred (M3.2):** F-0142, F-0143, with Pete as Decision 1 (D-0009) |
| R2 | Sub-pcm solver differences amplified by the rod search's stopping slack into bundle-power changes above 0.5% | M3.4, then M3.3 | Architect re-specifies class S handling of the rod search; I re-plan M3.3. **Occurred (M3.4):** F-0153; the handling changes how decision #9 applies, so it is with Pete as Decision 3 (D-0009); F-0152 fixed in spec v5 |
| R3 | Silent drift: a hardening change moves a number | M3.1, then the lock in M4.1 | Lock fails; fix before merge |
| R4 | No candidate is fast enough (RES-LIT-002 estimates are graded Weak; the 240 core gains least) | M3.3 | v0 stays; timings reported to Pete (B-10.3); M4.6 skipped |
| R5 | Input checks cost more than 10% | M4.3 prototype (CALC-004 on the checks alone) | Architect moves checks out of the hot path |
| R6 | Lock tolerance cannot sit below the B-8.2 ceiling (BLAS or numpy noise) | M3.1 (CALC-003) | Finding to me; the lock design changes before M4.1 |
| R7 | The CPGA thread is broken by a change | M3.5, M4.3 (4.7 confirmation), M4.9 | Fix before merge; the Liaison tells the CPGA thread before each version merge |
| R8 | The package split breaks a caller through module identity, the default data path, the cached model, monkeypatching of module names, pickling in pool workers, or a drifting data copy | M3.5, then M4.10 | Architect revises the adapter design; I re-plan M4.10 |
| R9 | The timing protocol leaves M3.3 with no judged headline (F-0120) | M2.7 (protocol fix), CALC-011, M3.3 | Flagged configurations come to me for a decision |
| R10 | Timing noise on the 240 headline case (about 0.19 s) is too large to resolve a 1.1x bar or a 5% cost (F-0128, committee) | CALC-011 A/A paired run | Architect sets the paired rule from CALC-011; if 5% cannot be resolved, M3.6 reports the bound it can resolve and I decide. **Occurred (CALC-011):** F-0157; judged on median ± 2 × RSE with pair minimums from CALC-011 v2 (D-0009) |
| R11 | Batch dependence grows with a solver change, or the rod search amplifies it into rank flips (F-0021) | CALC-012 in M3.2, rerun in M3.3, M3.6, M4.6 | Per-loading convergence (M3.6) becomes the fix; a candidate that makes it worse is not admissible (7.5). **Measured (CALC-012 v1):** v0 exceeds B-8.2 on power-shape outputs (560, 764), no rank flips: F-0144, with Pete as Decision 2 |
| R12 | A late number-moving change delays the final version (decision #12) | M3 gate plan; M4.12 | Per-loading convergence is dropped to option C (#13); a class S solver that would slip past M4 goes to Pete before it is dropped |

## 5. Customer decisions (v5)

| Decision | Answer | Effect |
|---|---|---|
| 1. V-13 flux miss on slow-converging loadings (F-0142, F-0143) | **#14: B, a new method must pass V-13 outright** | today's numbers kept; the miss documented; C4 the only admissible candidate; v0 stays (M3.3) |
| 2. Batch dependence above B-8.2 (F-0144) | answered by decision #16 | option C: per-loading convergence not built; the manual documents the batch effect (T-M4.8-7); SPEC-BEH v5 B-1.9/B-8.0 take the option C wording |
| 3. Rodded-output rule (F-0153, F-0175, F-0191) | withdrawn (D-0011) | no verdict depended on it; it returns only if a later verdict differs between modes |
| F-0240: does #14 cover per-loading convergence? | **#15: A, its own rule** | PL judged by decision #13's rule; adopted |
| F-0135: P = 1 no-clear-slowdown bar | moot for M3 | no faster method selected. PL's P = 1 cost (1.15 to 1.18, information) is shown to Pete at the M3 gate |
| M3 gate: authorise the full build | open (D-0014 card) | M4 starts on his answer |

### Superseded text of section 5 (version 4), kept for the record



> **Note (Team Lead, D-0012; F-0212).** D-0011 and D-0012 supersede parts of this section and of section 2. The start of WT-2 no longer waits for Decision 1; only the M3.3 selection does. Decision 3 is withdrawn: a class S verdict is final only when all five `class_check.py` modes agree (SPEC-TECH-001 v6.1, 7.5), and T-M3.4-3, T-M3.4-5, T-M3.3-11 and T-M3.6-9 do not wait for Pete. The M3.3 candidates timed and judged are C1, C1b and C4 (C1a and C1a+C1b are not admissible, F-0193), on the lean exports of D-0012. A full revision of this file comes at T-M3-2.

Only the steps listed wait. All other work continues (D-0009).

| Decision | Findings | Waits for the answer | Continues meanwhile |
|---|---|---|---|
| 1. Loadings above the Chebyshev bound; one V-13 flux miss | F-0142, F-0143 | M3.3 selection (T-M3.3-12, T-M3.3-16); the start of the WT-2 timing session (option C would change the reference method) | candidate builds, class checks, CALC-012 reruns, QA reruns, M3.5, M3.6 build |
| 2. Batch dependence above B-8.2 on power-shape outputs | F-0144 | the M3.6 adoption call (T-M3.6-8), only if per-loading convergence fails its rule; the B-1.9 wording | all M3.6 work |
| 3. How the 0.5% bundle-power allowance applies to rodded outputs when the rod search steps differently | F-0153 | class S verdicts (T-M3.3-11, T-M3.6-9); T-M3.4-3 and T-M3.4-5; so any class S selection and any per-loading convergence adoption | CALC-008 v2, `class_check.py` (all options), candidate builds and timing, class N verdicts |
| (earlier) P = 1 no-clear-slowdown test | F-0135 | nothing (M3.3 reports both options) | everything |
