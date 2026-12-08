---
id: SPEC-COMP-M4.2-VERIF
type: component
author_role: architect
milestone: M4.2
version: 1.4
status: in-review
owner: team
inputs: ["D-0031 (the Team Lead's assignment to the Architect: decision #17 final text, option (0); clear the PENDING marks; VERIF new version)", "log/decisions.md (row 17, decision #17)", "SPEC-TECH-001 (v7.15: 6.4 V-13, 6.6.1, 12.1.2)", "D-0024 (the Team Lead's rulings on F-0298 and F-0306: VERIF v1.3; the fast V-13 set recorded per version)", "findings/F-0298 (with the D-0024 triage note)", "findings/F-0306 (with the D-0024 triage note)", "SPEC-TECH-001 (v7.8; v7.9: 6.4 V-13, 6.6.1)", "CALC-006 (v4.3)", "D-0022 (F-0296 item 2 and F-0293: mark the warm-start lines provisional on decision #17)", "findings/F-0287", "findings/F-0293", "findings/F-0296", "SPEC-TECH-001 (v7.6: 12; v7.6 change note for 6.4 and 6.6)", "D-0020 (the Team Lead's ruling on F-0281 item 5)", "findings/F-0281", "SPEC-TECH-001 (v7.5)", "D-0019 (T-M4.2-2)", "SPEC-TECH-001 (v7.4: 2.4, 6, 10)", "SPEC-COMP-M4.1-LOCK (v1.1: 4)", "SPEC-COMP-M4.4-STAMP (v1)", "CALC-006 (v2)", "log/decisions.md (rows 14, 16)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, writer, researcher]
---

# Component note: diffusion solve verification, fast and slow (T-M4.2-2)

## 0. Change note

**v1.4 (dispatch D-0031, 2026-12-02). Decision #17 is recorded: option (0).** Pete chose option (0), "Accept measured, document it" (`log/decisions.md` row 17): the eight 764 maps (sets 330 to 335, 339 and 340) are held to their measured per-map bounds; every other map stays at 1e-4; the manual and guide state the measured numbers. The provisional option (0) text becomes final. So I removed every "provisional on decision #17" mark from the live text. No bound, rule, tolerance, mesh limit or verdict changes. On 1.x, option (0) keeps the known exception's warm-start bound 1.0296e-4 (F-0287 option 1; SPEC-TECH-001 v7.15 6.6.1 rule 6). Options 2 and 3 of F-0287 were not chosen, so their notes in 5 go.

| Section | Change | Basis |
|---|---|---|
| 5, assertion 2 | The 1.x warm bound and the 2.x bounds are final under decision #17; the paragraph on options 2 and 3 goes | decision #17 (row 17) |
| 6.3 | The v0 row: marks removed | decision #17 |
| 6.3, "The hot worth step" | Pete chose option (0) | decision #17 |
| 9 | For the Writer: final, pointing to the wording in SPEC-TECH-001 v7.15 12.1.2 | decision #17; D-0031 |
| 1 | "Known exception": the 2.x pointer cites decision #17 instead of "provisional" | decision #17 |

**What I read for v1.4.** VERIF v1.3, SPEC-TECH-001 v7.14 (6.4 V-13, 6.6.1, 12, 12.1, 12.1.1) and `log/decisions.md` row 17. Change notes of v1.2 and v1.3 stay as written.

**v1.3 (dispatch D-0024, 2026-12-02). The 2.x parts are provisional on decision #17, option (0).** I brought this note up to SPEC-TECH-001 v7.9 6.4 V-13 and 6.6.1 (F-0298 item 3, F-0306 items 2 to 4). This note no longer states any bound of its own: it points to 6.4 V-13 for 1.x and to 6.6.1 for 2.x. The fast V-13 set is now **recorded once per model version** by CALC-006 and read by the test, not picked at run time (the Team Lead's D-0024 ruling). No rule, tolerance or mesh limit changes, and no verdict changes.

| Section | Change | Basis |
|---|---|---|
| 1 | "Known exception" gives the 2.x values; new terms "map bound" and "recorded fast set" | SPEC-TECH-001 v7.9 6.6.1 |
| 4 | Budget paragraph: the stored set replaces the run-time pick | F-0306 item 3; D-0024 |
| 5 | Loadings: picked by CALC-006 per model version with that version's DRs, stored, and read by the test; on 2.x the eight 764 maps are added. Assertions 1 and 2: every map with its own bound is judged against it, per SPEC-TECH-001 6.4 V-13 (1.x) and 6.6.1 (2.x), at the recorded precision (1.x flat: 1.0085e-4). Assertion 4 unchanged in substance | F-0298 item 3; F-0304 (c); F-0306 items 2 and 4; D-0024 |
| 6.3 | The v0 row gives the 2.x rule by pointer to 6.6.1 | F-0298 item 3 |
| 8 | Riskiest assumption: the fast set holds every map with its own bound, and a stale stored set is caught by CALC-006 | F-0298 item 3; F-0306 item 2 |
| 9 | For the Writer: the eight 764 maps for 2.0.0 (provisional) | F-0298 item 3; SPEC-TECH-001 12 |
| 10 | Glossary: map bound (per-map bound), recorded fast set | F-0306 |

**v1.2 (dispatch D-0022, 2026-12-02). Provisional on decision #17.** I marked the two places that hold warm-started solves of the known exception to 1.008e-4. SPEC-TECH-001 v7.6 6.4 V-13 now judges those solves, provisionally, against the measured 1.0296e-4 (F-0287 option 1), and CALC-006 v4.1 and `test_v13b_seam_fast_subset` (commit `b1f1c6f`) follow it. This note now points there, so that a reader of this note alone does not conclude that CALC-006 v4.1 breaks it. No other rule, tolerance or mesh limit changes. When Pete answers decision #17, the Team Lead dispatches the final text.

| Section | Change | Basis |
|---|---|---|
| 1 | The known-exception term gives both start types | F-0287; F-0296 item 2 |
| 5, assertion 2 | Provisional on decision #17: warm-started state-0 hot rodded solves of the known exception are judged against 1.0296e-4 (SPEC-TECH-001 v7.6 6.4 V-13); flat starts keep 1.008e-4. The v1.1 text is kept below as a superseded paragraph, and the other options' text is listed | F-0296 item 2; F-0287 option 1 (provisional); SPEC-TECH-001 v7.6 6.4 |
| 6.3 | The same, in the v0 row of the table, with what each option of decision #17 would put there | F-0296 item 2; F-0293 |
| 9 | The manual's flux-miss figure marked provisional on decision #17, pointing to SPEC-TECH-001 12.1 (v7.7) | F-0293 |
| 10 | Glossary entry "warm start" proposed (from F-0296) | F-0296 |

**v1.1 (dispatch D-0020, 2026-12-02).** I wrote in the Team Lead's D-0020 ruling on F-0281 item 5. No pass rule, tolerance or mesh limit changes.

| Section | Change | Basis |
|---|---|---|
| 5, 8 | The fast V-13 takes **the first loading of each search, plus the top stored DR loading of each type where it differs**. v1 said the first loadings were always the top-DR ones; that is false for the cold column on the 560 and 764 cores, so the fast set gains one loading on each of those cores | F-0281 item 5; Team Lead's ruling (D-0020) |

## 1. What this note is

SPEC-TECH-001 v7.4 section 6 lists checks V-01 to V-15 for the diffusion solve. This note decides which part of each check runs in the pytest suite (the fast set) and which part runs only in CALC-006 (the slow set). It sets the mesh limits (the largest m) for each, and it states how V-13 works as the standing gate of decision #14. The pass rules stay those of 6.4. I change none of them.

**Terms.**
- **m (refinement):** the number of sub-nodes per assembly side. A quarter core of n fuel nodes refined by m has n × m² nodes (6.3).
- **Dense solve:** `solve_core`, which builds a dense matrix and its inverse. Its cost grows with the cube of the node count.
- **Sparse reference:** CALC-006's own solver (scipy.sparse), written from the formulas of 8.2 and not from the code. It handles meshes too large for the dense solve.
- **Fast set:** the checks in `toybwr/tests/test_physics.py`. They run in every suite run, within the file's budget.
- **Slow set:** the checks that run only in CALC-006 (v3 at T-M4.2-5 and v4 at T-M4.2-6).
- **Dominance ratio (DR):** λ₂/λ₁ of K^½·A⁻¹·K^½ (6.6). Plain power iteration shrinks its error by about this factor per step.
- **β (Chebyshev bound):** the DR that the GA-path iteration assumes, min(0.995, DR_uniform + 0.03).
- **Known exception:** v0's one recorded V-13 miss: 764 core, adversarial set index 330 (`search:hot_rod[0]`), hot rodded map of state 0. DR 0.99934 against β 0.9950, max |Δφ| 1.008e-4 against 1e-4, |Δk| 6.9e-10, 765 iterations, flat started (CALC-006 v1 and v2; F-0143). Warm started, as the GA path solves it, the same map gives max |Δφ| 1.0296e-4 and |Δk| 7.0e-10 (CALC-006 v4; F-0287). *(v1.2.)* On 2.x (hot worth 0.22) the same map gives 1.4665e-4 flat and 2.2234e-4 warm, and it is one of eight 764 maps with their own bounds (SPEC-TECH-001 6.6.1; decision #17, option (0)). *(v1.3; final in v1.4.)*
- **Map bound (per-map bound):** the largest max |Δφ| accepted on one named map for one start type, instead of 1e-4, set at the value measured on that map on the version it applies to. SPEC-TECH-001 6.4 V-13 gives the 1.x map bounds and 6.6.1 the 2.x ones. *(v1.3.)*
- **Recorded precision:** a test compares a map bound at its recorded value plus half a unit of its last digit (SPEC-TECH-001 6.6.1 rule 2): 1.008e-4 is compared at 1.0085e-4. *(v1.3.)*
- **Recorded fast set:** the list of set indexes per core that CALC-006 picks for the fast V-13 at one model version and the test stores (section 5). *(v1.3.)*
- **Warm start / flat start:** a solve that begins from a previous solve's flux, or from a flat flux. In the GA path, each step of the rod search starts from the step before.
- **Oracle:** the independent value that a check compares the code with.

## 2. The decisions this note carries out

1. **Decision #14.** A new solve method must pass V-13 outright, on every map of the adversarial set, with no exception. v0's method keeps its one documented miss.
2. **Decision #16.** v0's solver stays in every M4 version. No solver step lands. The only change to numbers is the hot worth, 0.16 to 0.22, at `2.0.0-dev.1`. So in M4, V-13 judges v0's method at each model version under the known-exception rule. The outright rule applies to any new method, in M4 or later.

## 3. The node limits

Node counts come from the data files' `n_pos` (CALC-006 v2: 60, 140 and 191 fuel nodes in the quarter cores of 240, 560 and 764) and from 6.3 for the N = 8 benchmark square (64 nodes).

| Where | Largest dense solve | Why |
|---|---|---|
| pytest (fast set) | **1,024 nodes** | CALC-006 v2 timed a 1,024-node solve (BM-07-2D, m = 4) at 0.2 s. A 4,096-node solve took 4.6 s, too slow for a 45 s file that holds many solves |
| CALC-006 code runs (slow set) | **4,096 nodes** | 6.2: m = 8 on N = 8 is practical, and m = 16 is not |
| CALC-006 sparse reference | no fixed limit | used where the dense solve cannot go |

These limits give these values of m:

| Mesh | pytest | CALC-006, on the code | CALC-006, sparse reference only |
|---|---|---|---|
| N = 8 benchmark square (64 nodes) | m ∈ {1, 2, 4} (64, 256, 1,024 nodes) | m ∈ {1, 2, 4, 8} (up to 4,096) | m = 16 (16,384) |
| 240 core, quarter (60) | m ∈ {1, 2, 4} (60, 240, 960) | m ∈ {1, 2, 4, 8} (up to 3,840) | — |
| 560 core, quarter (140) | m ∈ {1, 2} (140, 560) | m ∈ {1, 2, 4} (up to 2,240) | m = 8 if ever wanted (8,960) |
| 764 core, quarter (191) | m ∈ {1, 2} (191, 764) | m ∈ {1, 2, 4} (up to 3,056) | m = 8 if ever wanted (12,224) |
| full core, symmetry "none" (V-07) | m = 1 (240, 560, 764) | m = 1 | — |

A benchmark square of another size N follows the same rule: the largest m with (N·m)² within the limit. These limits agree with 6.1 ("m ≤ 4 in pytest") and 6.2 ("code runs use m ∈ {1, 2, 4, 8}"), and they also bound the real cores, which 6.1 and 6.2 do not.

## 4. The fast/slow split, check by check

The fast set imports `toybwr` and numpy only. It uses no scipy, because the model tests must not need packages the model does not use. Its oracles are the CALC-001 values that 6.4 quotes, written in the test as constants with their source; an independent FD assembly and solve in numpy, written from 8.2 (the same scheme as CALC-001's "FD reference scheme"); and `numpy.linalg.eigh`.

| ID | Fast set (`test_physics.py`) | Slow set (CALC-006 only) |
|---|---|---|
| V-01 | all of it: N = 8 square and the three real outlines, both symmetries, hot and cold | — |
| V-02 | all of it (m = 1) | — |
| V-03 | k rises with α over {0, 0.25, 0.5, 0.85, 1}; α = 1 equals V-01; code equals the independent FD solve at m = 1 and 2 | refined (Richardson m = 4, 8) against analytic, ≤ 2e-6 |
| V-04 | observed order from m = 1, 2, 4 in [1.8, 2.2] | m = 8, and the Richardson value within 2e-6 of 1.077260; m = 16 on the sparse reference |
| V-05 | parts (1) and (3) at m = 1, 2, 4: code equals 1.10496671, 1.10436050 and 1.10420531 to ≤ 1e-6; order from m = 1, 2, 4 in [1.8, 2.2] (CALC-006 v2: 1.966) | part (1) at m = 8 (1.10416628); part (2), R(4, 8) within 5e-6 of 1.10415325; the second order value (m = 2, 4, 8); the part (4) reports |
| V-06 | m = 1: shape against the analytic node averages within 5e-4, centre/average within 2e-3 | m = 8 (sub-nodes summed): 2e-5 and 1e-4 |
| V-07 | all of it: 20 random maps per outline, quarter against full core | — |
| V-08 | all of it | — |
| V-09 | all of it at m = 1; the BM squares also at m = 2 | — |
| V-10 | — | all of it (it uses `scipy.linalg.eigh`) |
| V-11 | all of it (BM-02 and BM-03, plain iteration step by step) | — |
| V-12 | — | all of it (tolerance sweep, 50 random loadings per core) |
| V-13 | the fast V-13 of section 5 | the full V-13 on all 370 loadings per core, (a) and (b) (section 6) |
| V-14 (a) | 3D against 2D on 5 random maps per core | the CALC-006 v2 design (36 maps per core) |
| V-14 (b) | not here: `test_batch_dependence.py` (6.9 item 6) | CALC-012 (cited by CALC-006) |
| V-15 | — | all of it: m = 1, 2, 4 on every core, and m = 8 on 240 |

The fast set keeps a check whole wherever its meshes fit within 1,024 nodes. It splits a check only where the rule needs m = 8 or an extrapolated value. The split never loosens a rule: every fast assertion is a pass rule of 6.4, or part of one, with its own tolerance.

**Budget.** `test_physics.py` has 45 s (SPEC-COMP-M4.1-LOCK 4.2). My estimate: V-01 to V-09, V-11 and V-14 (a) together take about 5 to 10 s, dominated by about twenty solves at 1,024 nodes. The fast V-13 takes about 10 to 20 s, mostly in model builds and one-loading evaluations on the 764 core. These are estimates from CALC-006 v2's times, not measurements. The Test Engineer measures the file at T-M4.1-3 or T-M4.10. If the file is over budget, the Test Engineer first drops the fast V-13's reference-loading replay on the 560 and 764 cores (section 5), and says so in the test plan.

*(v1.3.)* The 45 s budget stands. F-0306 item 3 measured the file at about 40 s on 2.x when the test ranked all 370 loadings per core at run time (about 13 s on the 764 core and 4 s on the 560 core) and solved the eight 764 maps as well; before the hot worth step it took about 12 s. The test now reads a stored set (section 5), so the ranking goes. The eight 764 maps stay, so I expect the file to take somewhat more than 12 s on 2.x. That is an expectation, not a measurement. The Test Engineer measures it.

## 5. The fast V-13 (in `test_physics.py`)

**Loadings, per core: the recorded fast set (v1.3; F-0304 (c), F-0306 item 3; the Team Lead's D-0024 ruling).** The fast set holds the hardest maps of the model version under test. It is **picked once per model version by CALC-006 and stored; the test reads it and does not pick it at run time.** SPEC-TECH-001 6.6.1 sets this out; in short:

1. **The pick rule.** From the stored adversarial set (`toybwr/tests/data/bwr_toy_adversarial_set.npz`, keys `{core}/patterns`, `{core}/label`, `{core}/kind`, `{core}/v0_dr`), with the DRs of the version under test:
   - the first loading of each of the three searches: `search:hot_aro[0]`, `search:hot_rod[0]` and `search:cold[0]`;
   - for each solve type (hot ARO, hot rodded, cold), the loading of the whole set with the largest DR of that type, if it is not already one of the three (v1.1, F-0281 item 5);
   - the core's reference loading;
   - on 2.x, also the eight 764 maps of SPEC-TECH-001 6.6.1 (sets 330 to 335, 339 and 340), so that the suite judges every map that has its own bound.
2. **Who picks it.** CALC-006, at each model version it runs on. It records the set as a list of set indexes per core, beside `MAP_RECORD` and keyed the same way, and checks that its pick equals that list. A difference fails the notebook, and the Test Engineer updates the notebook's list and the test's list together.
3. **What the test does.** `test_physics.py` stores the same list beside `V13_MAP_RECORD` and evaluates those loadings. It runs no search over the 370 loadings. If no list is stored for the running version, the test fails with a message that names CALC-006; it does not fall back to a run-time pick.
4. **The sets.**
   - *1.x:* the first loading of each search; the reference loading; and, for the cold column, `search:hot_aro[6]` on the 560 core and `search:hot_aro[3]` on the 764 core. The first loading of a search is not always the top-DR loading of its type: on the stored set it is for the hot columns of all three cores and the cold column of the 240 core, but not for the cold column of the 560 and 764 cores (560: `search:hot_aro[6]`, 0.996959 against 0.996696 for `search:cold[0]`; 764: `search:hot_aro[3]`, 0.997870 against 0.997838; as F-0281 reports them). On 1.x the stored `v0_dr` are the version's own DRs (assertion 4). On the 764 core, `search:hot_rod[0]` is set index 330, the known exception.
   - *2.x:* from CALC-006 v4.3's printout on `2.0.0-dev.1`, the top-DR loadings are: 240 core, hot ARO set 310 (`search:hot_aro[0]`), hot rodded set 334 (`search:hot_rod[4]`), cold set 350 (`search:cold[0]`); 560 core, 310, 333 (`search:hot_rod[3]`) and 316 (`search:hot_aro[6]`); 764 core, 310, 333 and 313 (`search:hot_aro[3]`). So each core's set is the three first loadings and the reference loading, plus set 334 on the 240 core, sets 333 and 316 on the 560 core, and set 313 and the eight maps on the 764 core (333 is one of the eight). The hot worth changes only the hot rodded maps, so the cold picks are those of 1.x. The list CALC-006 records is the authority; if it differs from this paragraph, CALC-006 holds.

*Superseded, kept for the record:* v1.1 and v1.2 had the test find the top-DR loadings from `{core}/v0_dr` at run time. SPEC-TECH-001 v7.8 and F-0304 (c) then had it rank by the DRs of the version under test, computed at run time on 2.x. Both are replaced by the recorded set (v1.3).

**What is solved.** Each loading is evaluated alone (`evaluate_patterns`, P = 1, shipped settings) while a recorder wraps the instance's `_solve`. The recorder passes every call through unchanged (SPEC-COMP-M4.4-STAMP 4.5).

- **(b) warm:** every recorded call of the state-0 solves, as the GA path made it, with its warm start. For the reference loading, every recorded call of every state.
- **(b) flat:** each distinct state-0 map again through `m._solve(which, kin)` with no warm start: the hot all-rods-out map, the hot rodded map after the critical search, and the two cold stuck-rod maps.
- **(a):** the same flat maps through public `power_iteration` with β_hot or β_cold, tol 1e-6. On v0's method, (a) and (b) flat must agree bit for bit. SPEC-COMP-M4.4-STAMP 9 item 3 sets the seam identity test on the reference loading and a P = 75 batch; this repeats it on the hardest maps.

**Oracle.** The fast set compares with the exact eigensolution of K^½·A⁻¹·K^½ (`numpy.linalg.eigh`), not with a plain iteration at tol 1e-12. The plain reference on the known exception needs 28,204 iterations (CALC-006 v2), and the exact solution gives the DR as well. CALC-006 v2 found the plain references within 2.1e-13 in k and 1.5e-9 in φ of the exact solution, so this choice changes no verdict at the 1e-6 and 1e-4 rules. The notebook keeps the plain reference of 6.4.

**Assertions.** *(v1.3: assertions 1 and 2 point to SPEC-TECH-001 6.4 V-13 and 6.6.1, which set every bound; this note sets none.)*
1. Every solve: |Δk| ≤ 1e-6. Every solve: max |Δφ| ≤ 1e-4, except the state-0 hot rodded maps that have their own bounds on the running version, which assertion 2 judges.
2. **Maps with their own bounds.** Only on v0's method (`_SOLVER` is `cheb-v0`). A map's bound depends on the solve's start type, flat or warm, and is compared at its recorded precision (value plus half a unit of its last digit). The bounds are stored in the test as `V13_MAP_RECORD`, keyed by MAJOR version, with their source.
   - **1.x** (SPEC-TECH-001 6.4 V-13): the known exception only. Flat started: 1.008e-4, compared at 1.0085e-4 (v1.3, F-0306 item 4: the half-unit form CALC-006 and the test already apply; 1.0.0 measures 1.0076e-4, so no verdict changes). Warm started (the GA path's state-0 hot rodded solves of that map), F-0287 option 1, **final under decision #17** (option (0) keeps it for 1.x; v1.4): 1.0296e-4, compared at 1.02965e-4 (`V13B_KNOWN_WARM_BOUND`).
   - **2.x** (SPEC-TECH-001 6.6.1), **decision #17, option (0)** (final, v1.4): the eight 764 maps, sets 330 to 335, 339 and 340, each against its own flat and warm values in the table of 6.6.1 (CALC-006 v4.3, five significant figures). Where a start type measured within 1e-4 (sets 331 and 339 flat), the bound is 1e-4.
   - A value above a map's bound for its start type, or a miss on any other map, is the customer-owned finding of 6.3, not a reason to raise the bound. If a future solve method is under test (its `_SOLVER` tag is not `cheb-v0`), no map has its own bound, and every map must pass at 1e-4 (decision #14).

   *(v1.2 and v1.3 listed here what options 2 and 3 of decision #17 would change. Pete chose option (0), so neither applies; v1.4.)*

   *Superseded, kept for the record:* v1.1 said that the 1.008e-4 bound also applied to warm-started state-0 hot rodded solves, and that a warm-started value above it on 1.0.0 was the customer-owned finding of 6.3. CALC-006 v4 found such a value (1.0296e-4); that finding is F-0287. v1.2 gave only the 1.x rule; it did not give the 2.x bounds of SPEC-TECH-001 6.6.1 (F-0298 item 3).
3. No solve reaches its cap. For each evaluated loading, `r["n_solve_unconverged"]` is 0 (F-0023 B; SPEC-COMP-M4.4-STAMP 5). The recorder also checks each recorded call's iteration count against `max_iter`.
4. Each map's DR, from the exact solution, equals the stored `v0_dr` value to 1e-12 on 1.0.0 (the stored maps are v0's). From `2.0.0-dev.1` on, the hot rodded DRs change with the hot worth, so the test asserts this only for the ARO and cold columns, which the hot worth does not change. The stored `v0_dr` is a check that the test solves the maps the set describes. *(v1.3: the hot rodded DRs on 2.x are CALC-006's to check, when it picks the recorded set.)*

**When it runs.** The fast V-13 needs the seam `ToyBWR._solve`, which lands at M4.4. Until then it skips with the reason "needs the M4.4 seam". The skip condition is `not hasattr(toybwr.ToyBWR, "_solve")`, so the test runs on its own once the seam exists. Its skip reason names M4.4, so SPEC-COMP-M4.4-STAMP 9 item 1 ("no skip left that names an M4.4 item") makes it part of M4.4's done-when. The (a) part does not need the seam and runs from M4.10.

## 6. V-13 as the standing gate (decision #14)

### 6.1 When it runs

- **At every model version.** CALC-006 v3 (T-M4.2-5) and v4 (T-M4.2-6) each run the full V-13, (a) and (b), on all 370 loadings of each core. Each states the model identifier it ran on (5.1). CALC-006 v2 took 16 s, 47 s and 79 s per core for (a), plain references included. (b) adds the warm-started replays, so I expect about two to three times that. This is an estimate.
- **For any new solve method,** in M4 or later: the full V-13 on the method's own seam tag, before the method can be proposed. Decision #16 lands none in M4.
- **The fast V-13** (section 5) runs in every suite run, so a change that breaks the GA-path solve on the hardest maps fails the suite at once, not at the next notebook.

### 6.2 What makes a run invalid

A plain reference that reaches its 1,000,000-iteration cap makes that core's V-13 **invalid, not passed** (6.4, F-0167). The notebook reports the core and solve type, and reruns the check once the reference converges. The largest reference count on v0's maps was 28,204 (764, hot rodded).

### 6.3 Pass rules

| Method under test | Rule |
|---|---|
| v0's method (`cheb-v0`), any model version | every map passes at 1e-4, except the maps with their own bounds on that version, each of which may not exceed its bound for the solve's start type (section 5 assertion 2). **1.x:** the known exception, 1.008e-4 flat started and 1.0296e-4 warm started (SPEC-TECH-001 6.4 V-13; F-0287 option 1, final under decision #17, v1.4). **2.x (decision #17, option (0); v1.3, final in v1.4):** the eight 764 maps at their bounds in SPEC-TECH-001 6.6.1. Any other failing map, a larger \|Δφ\| on a map than its bound for the start type, or any solve at its cap is a failure. I then want a finding with `owner: customer` (6.6), because a fix would change β or the iteration, and so the outputs (AC-1) |
| a new method | every map of every core passes outright, with no exception. If it does not, the method is not admissible, and no finding is needed (decision #14) |

**The hot worth step.** At `2.0.0-dev.1` the hot worth rises from 0.16 to 0.22. That changes every hot rodded map, the known exception's included, while the ARO and cold maps stay the same. So CALC-006 v4 may find the known exception passing, still failing within its bound, or failing by more. It may also find a new failing rodded map. The third and fourth outcomes need the customer-owned finding of the table above. *(v1.3.)* CALC-006 v4.2 found both: the known exception above both its 1.x bounds, and seven more 764 maps above 1e-4 (F-0299, F-0300). They went to decision #17, and Pete chose option (0), which gives the eight maps their own 2.x bounds (SPEC-TECH-001 6.6.1; v1.4). CALC-006 v4.3 judges them so. The adversarial set itself is not regenerated: it stays the stored set of 6.6, so every version is judged on the same loadings. The notebook reports every DR against β at every version, as step 3 of 6.6 asks.

### 6.4 What CALC-006 reports for each version

- the DR table against β, per core and solve type (6.6 step 3);
- the V-13 verdicts, (a) and (b), with the largest |Δk|, the largest |Δφ| and the most iterations per core;
- the known exception's numbers (DR, iterations, |Δk|, |Δφ|) next to v0's;
- the reference iteration counts and the validity verdict.

## 7. What the build must show (done when)

The assignment points to the done-when of PLAN-TASKS-001 v6.2. I was not given the task plan, so I state what the spec and this note require. If v6.2 says more, v6.2 wins.

1. `test_physics.py` holds the fast set of section 4, with the node limits of section 3, and runs within 45 s on one core.
2. The fast V-13 (section 5) is in place and skips only until the seam exists. From M4.4 it runs and passes.
3. CALC-006 v3 and v4 hold the slow set of section 4, with the node limits of section 3, and report V-13 as section 6.4 says.
4. No check of 6.4 is lost: each check, or each part of one, is in the fast set, in the slow set, or in both.

## 8. Riskiest assumption

*(v1.3.)* That the recorded fast set, a few loadings per core, catches in the suite what the full 370 catch in the notebook, on the version the suite runs.

The argument has two parts.
- **V-13 fails where the DR is highest.** The fast set holds the first loading of each search, plus the top-DR loading of each solve type where it differs (v1.1, F-0281 item 5), with the DRs of the version it was recorded for. CALC-006 v2 supported this on 1.x: the one failing map was the top hot rodded loading of the 764 core. On 2.x the top hot rodded loading of the 764 core, set 333, is the worst flat map (CALC-006 v4.3), but V-13 also fails on seven other rodded maps there. So on 2.x the fast set holds every map with its own bound, not only the top-DR ones (section 5).
- **The record is current.** The DRs change only when a step moves the numbers, and each such step gets its own CALC-006 run (6.1). That run re-picks the set, checks it against the record, and checks that no map outside `MAP_RECORD` misses 1e-4. So a stale record fails CALC-006 before the suite can rely on it.

The test is CALC-006 at each model version. If it finds a failing map that the fast set does not hold, the Test Engineer adds that loading to both records, and the map's miss is the customer-owned finding of 6.3.

## 9. For the Writer

- Manual, verification section: the slow set runs in CALC-006 at every model version; the fast set runs in every test run. Name the largest mesh each uses (section 3).
- Manual: decision #14 in plain words. Any new solve method must have no flux miss on any map.
- Manual, the hot worth change, and the flux miss on 2.0.0 (decision #17, option (0); final in v1.4). The manual describes 2.0.0, so it documents the eight 764 maps whose flux error is above 1e-4 after the hot worth step: the most deeply rodded hot maps of the 764 core, found by the adversarial search; each map's flux error, warm started and flat started (SPEC-TECH-001 6.6.1); the worst, 2.2234e-4 (set 330, warm started); k-eff within 1e-6; every other map within 1e-4. The user guide states the same numbers in short. **The wording both must match is in SPEC-TECH-001 v7.15 12.1.2.** The 1.x figures (1.008e-4 flat started, 1.0296e-4 warm started, one map) are history only.
- *(v1.2 and v1.3 marked these two bullets provisional on decision #17; v1.4 makes them final.)*

## 10. Proposed glossary entries

- **Refinement (m):** dividing each assembly node into m × m sub-nodes to measure how the answer changes as the mesh gets finer.
- **Dominance ratio (DR):** the ratio of the second-largest to the largest eigenvalue of the iteration. The closer it is to 1, the slower plain power iteration converges.
- **Chebyshev bound (β):** the largest dominance ratio the accelerated iteration is tuned for.
- **Adversarial set:** the stored loadings chosen to be hard for the solve, used by every verification run.
- **Known exception:** v0's one documented V-13 flux miss, which decision #14 accepts for v0's method only.
- **Warm start:** a solve that begins from a previous solve's flux instead of a flat flux. (v1.2, from F-0296.)
- **Map bound (per-map bound):** the flux error a named difficult map may show instead of the 1e-4 limit, by start type, measured on the version it applies to. (v1.3, from F-0306.)
- **Recorded fast set:** the few hard loadings per core that the verification notebook picks for one model version and the test suite then solves on every run. (v1.3.)
- **Fast set / slow set:** the verification checks that run in every test run, and those that run only in the calculation notebook.
- **Oracle:** the independent value a check compares the code's answer with.
