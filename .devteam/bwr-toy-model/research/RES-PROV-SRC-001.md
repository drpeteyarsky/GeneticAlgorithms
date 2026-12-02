---
id: RES-PROV-SRC-001
type: literature-review
author_role: researcher
milestone: M4.7
version: 1.1
status: draft
owner: team
inputs: ["RES-LIT-001 (v3)", "RES-LIT-002 (v4)", "RES-BEN-001 (v3)", "SPEC-BEH-001 (file header says v5; assignment says v4; B-7.1 to B-7.5)", "SPEC-COMP-M4.7-PROV (v1, section 2)", "D-0016 (T-M4.7-3)", "F-0313", "D-0025"]
visible_to: [team-lead, liaison, architect, researcher, writer, test-engineer, qa-reviewer]
---

# Source entries for the provenance table (T-M4.7-3)

> **Change note (version 1.1, minor, dispatch D-0025, 2026-12-02, F-0313).** Row 10 (gadolinium burnout exposure) said "about 10 to 15 GWd/t". The data hold 12.0 GWd/t for fuel type A and 9.0 GWd/t for type B (Team Lead's triage note on F-0313; I have not seen the data files). I edited row 10 itself: its Input cell now gives the two data values, marked assumed, and its Basis says both lie inside the published range (peak below about 20 GWd/MTU). "About 10 to 15 GWd/t" was the earlier description of the model's value, not a published range; no source gives it. The Source, verdict and grade are unchanged. The same change is in RES-LIT-001 version 3.2 (secs. 5 and 9).

> **Superseded in part (header note, dispatch D-0019, 2026-12-02, F-0277).** The entries below for **rows 4, 5, 9, 12 and 13**, **sections 1 and 4** (the R50 location, locator and date) and the **optional "Model form" row** ("One-group 2D diffusion, one node per assembly") are superseded. For those entries, use **RES-LIT-001 v3.1** and **RES-LIT-002 v4.2** (or later); each file's change note lists the item. The changes are:
> - Row 4: cite R16 alone for explicit reflector modelling (R17 does not mention the reflector). RES-LIT-001 v3.1.
> - Row 5: the hot-worth range is 0.188 to 0.277, not 0.188 to 0.276. RES-LIT-002 v4.2 sec. 2.2 (v4.3 confirms 0.216 for GE-14 with vanished rods from the R9 eigenvalues; the range is unchanged).
> - Row 9: "R11, R13 (R12 consistent)". RES-LIT-001 v3.1.
> - Row 12: R48's 10% MCPR design margin is about MFLCPR 0.91, consistent with the middle value 0.90 (chosen as the midpoint of 0.874 and 0.93); 7.4 to 9.8 MWt is the span over all three MFLCPR values. RES-LIT-002 v4.2 sec. 3.
> - Row 13: 0.01 Δk is now sourced (R47 Table 5.1, p. 64; R48 sec. 2.2; Supports, as a vendor design limit; Moderate). RES-LIT-002 v4.2 sec. 3.1.
> - Sections 1 and 4: R50 is in RES-LIT-002 sec. 6 (since v4.1); locator pp. 51 to 53; cover date January 1993. RES-LIT-002 v4.2 sec. 6.
> - Optional "Model form" row: R29 only identifies FLARE; "fitted to plant data" is R28's; one node per assembly is my description. RES-LIT-001 v3.1.
>
> The rest of this file is unchanged and still current. I did not edit the superseded entries themselves. (Row 10 was later edited in place in version 1.1; see the change note above.)

## 1. What this is

These are my entries for the **Source** column (column 5) of the provenance table "Where the model inputs come from" (SPEC-COMP-M4.7-PROV section 2). I follow that note's row numbers and order, so the Writer can paste each entry into the matching row of the draft.

For each row I also give the verdict and evidence grade that the research files assign, and a one-line basis. The Writer owns the Value and Reasoning columns; my basis lines are there to help, not to replace them.

**How to read the Source cells.**
- R1 to R34 are in RES-LIT-001 section 12. R35 to R49 are in RES-LIT-002 section 6. **R50 is new** (section 4 below).
- Where a row mixes a supported part and an unsupported part, the cell says which part each source covers, and names the unsupported part with the exact words **"assumed, no published source found"**.
- Grades: Strong (several independent sources), Moderate (one good source), Weak (indirect or dated), as in RES-LIT-001 section 1.
- Verdicts: Supports, Roughly supports, Does not support, with the meanings of RES-LIT-001 section 9.

## 2. Main rows (SPEC-COMP-M4.7-PROV 2.3, rows 1 to 14)

| # | Input | Source (column 5) | Verdict | Grade | Basis (from the research files) |
|---|---|---|---|---|---|
| 1 | Diffusion coefficient, hot (1.3 cm) | R15, R25 (published two-group D1 and D2). No one-group source exists. | Roughly supports | Weak | 1.3 cm lies between published two-group D2 (about 0.4 cm) and D1 (about 1.4 to 1.5 cm). RES-LIT-001 sec. 3. |
| 2 | Absorption cross section, hot (0.013 /cm) | R25 (two-group constants used for a migration-area comparison, RES-LIT-001 sec. 3). No direct source. | Roughly supports | Weak | Diffusion area 100 cm² is plausible for a voided hot BWR against a 55 cm² liquid-water comparison worked from R25 data. |
| 3 | D and Σa, cold (1.1 cm, 0.0156 /cm) | R15, R25 (same comparison as rows 1 and 2). No direct source. | Roughly supports | Weak | Cold diffusion area 70.5 cm² is shorter than hot (right direction) but somewhat above the 55 cm² comparison. |
| 4 | Boundary albedo (0.85) | **assumed, no published source found** | Does not support (no source found) | Weak | No published one-group BWR albedo found. Modern codes model the reflector explicitly (R16, R17). These may be named in the Reasoning cell as context, not as the source of 0.85. |
| 5 | Hot blade worth (0.22 Δk on k-inf) | R8, R9 (hot lattice worths at 40, 70 and 80% void, brought to 45% void in RES-LIT-002 sec. 2.2 to 2.3); R46 (trend with burnup only, sec. 2.5); notebook CALC-005 (see note a). | Roughly supports | Strong for the range 0.19 to 0.28; Moderate for the single value 0.22 | 0.22 is the median of six published lattices at 45% void (0.188 to 0.276), at the centre of the modern 9x9/10x10 group. |
| 6 | Cold blade worth (0.16 Δk on k-inf) | R8 (cold lattice worths, CASMO and VIM) | Roughly supports | Moderate | Published cold worths are 0.149 to 0.152; 0.16 is 5 to 7% above that range. One source, two codes. |
| 7 | Blade worth linear in insertion fraction | **assumed, no published source found** | Does not support (no source found) | Weak | No source tests a linear, axially averaged worth. A new general source, R50, shows that a real rod's integral worth is not linear in its position (section 4). |
| 8 | Full worth on each assembly next to a fully inserted blade | R8, R9 (single-assembly lattice calculations with reflective boundaries and the blade on the wide-gap faces); mapping in RES-LIT-002 sec. 2.4 and RES-LIT-001 sec. 4. | Roughly supports | Moderate | The sources state the lattice geometry. That this equals "full worth on each of the four assemblies of a control cell" is my reading of that geometry, not their words (see note b). |
| 9 | Two-mode k-inf curve form and its parameters | Form: R1 to R4 (linear fall, stated in reactivity, not k-inf); R11, R12, R13 (single gadolinia peak, then near-linear fall). Linear rise to the peak: **assumed, no published source found**. Parameter values (`k0`, `k_peak`, `b`, `cold_swing0`, `cold_swing_slope`): **assumed, no published source found** (see note c). | Roughly supports (form) | Moderate (form); Weak (linear rise) | The model is linear in k-inf; the LRM is linear in reactivity (RES-LIT-001 sec. 10). Published rises are curved. R13 is not peer reviewed. |
| 10 | Gadolinium burnout exposure: 12.0 GWd/t (type A), 9.0 GWd/t (type B) | Peak below about 20 GWd/MTU: R11, R13. The values 12.0 and 9.0 themselves: **assumed, no published source found**. | Roughly supports | Moderate | Published peaks fall below about 20 GWd/MTU, depending on gadolinium loading; both data values are inside that range. No source gives 9.0 or 12.0 GWd/t. |
| 11 | Void condition (about 45% void, rods out) | R8, R9, R12, R17 (40% void as a common mid-range case); R10 (depletion at constant 40% void) | Roughly supports | Weak | No source names 40% or 45% as a standard depletion void; 45% is a reasonable mid-range choice. |
| 12 | Bundle power limit (9.0 MWt) | R30 (licensed limits are MCPR, LHGR, MAPLHGR; no bundle power limit exists); R47, R48, R49 (CPR-equivalent back-calculation, RES-LIT-002 sec. 3); notebook CALC-005 (see note a). | Roughly supports (as a surrogate) | Moderate (limits and bundle powers); Weak (back-calculated 8.5 MWt) | A CPR-equivalent peak bundle power is about 8.5 MWt (range 7.4 to 9.8). 9.0 MWt on a 4.6 MWt average is an allowance of 1.96, at the top of the range 1.6 to 2.0. |
| 13 | Shutdown margin criterion | Definition (cold, xenon-free, highest-worth rod stuck out): R31, R32. Value 0.01 Δk: **assumed, no published source found**. | Supports (definition) | Strong (definition) | R32 requires at least 0.38% Δk/k (by analysis) or 0.28% (by test); R31 moves the value into each plant's COLR. No source gives 0.01 Δk; it is stricter than R32's values. |
| 14 | Assembly power (4.6 MWt) | R30 (Table 1.8-1, average bundle power 3.49 to 4.78 MWt by BWR product line); R49 (Table 2-1, average bundle power 3.9 to 5.6 MWt for 18 plants, via RES-LIT-002 sec. 3) | Roughly supports | Moderate | 4.6 MWt lies inside both published ranges. Neither source gives 4.6 MWt itself. Answers SPEC-COMP-M4.7-PROV section 5, gap 1. |

**Notes.**
- **(a) CALC-005.** SPEC-COMP-M4.7-PROV names CALC-005 as the notebook that reproduces the hot worth and the CPR numbers. My inputs show only that CALC-005 is `build/calcs/CALC-005-research-addendum-checks.ipynb` and that it reran my addendum scripts. They do not show its hot-worth or CPR cells, and B-7.5 still calls 0.22 "proposed" until that notebook reproduces it. I did not open CALC-005. Before the table cites it, someone with access should confirm that it reproduces 0.22 and 8.5 MWt (finding F-0262).
- **(b) Row 8.** The model's rule (each assembly of a rodded control cell takes the full worth) comes from the code, as reported to me in D-0005. I have not seen the code.
- **(c) Row 9 parameter values.** I was not given the data values of these parameters, so I cannot say whether they fall in the published range. As a check only: the hot full-power k-inf curves in R11 (Fig. 2.2) span about 1.15 to 1.45 over 0 to 20 GWd/MTU. No research file covers the cold-to-hot k-inf swing. The B-7.1 wording keeps the form and the parameters in one row; the Writer may split the source cell as I have.

## 3. Optional "Model form" rows (after row 14)

| Input | Source | Verdict | Grade |
|---|---|---|---|
| One-group 2D diffusion, one node per assembly | R4, R28, R29 (early BWR simulators, LRM-based optimisers); R16, R18, R19 (modern practice differs: two-group nodal with corrections) | Roughly supports | Moderate |
| Assembly pitch 15.24 cm | R16, R9 | Supports | Strong |
| Quarter core with mirror symmetry | R15, R25 | Supports | Moderate |
| νΣf = k-inf × Σa | R33, R34 | Supports | Strong |
| Cycle length from the LRM with a k-eff target | R1 to R4 (one line of work) | Supports | Moderate |
| Haling constant-shape target for rod patterns | R5, R7; caveat in R6 (may not maximise BWR thermal margin) | Supports | Moderate |

All from RES-LIT-001 section 9, unchanged.

## 4. New source added (R50)

Row 7 had no source in the research files, so I searched for one, as the assignment allows. I found no source for a worth that is linear in insertion. I found one government source on how worth varies with insertion. It argues against a linear worth for a real rod in a core with an axial flux shape. I add it as context for the Reasoning cell. It is **not** a source for the model's value, and the Source cell stays "assumed, no published source found".

- **[R50]** U.S. Department of Energy, *DOE Fundamentals Handbook: Nuclear Physics and Reactor Theory, Volume 2*, DOE-HDBK-1019/2-93, Module 3 "Reactor Theory (Nuclear Parameters)", "Integral and Differential Control Rod Worth", pp. 51 to 52. OSTI ID 10144945. https://www.osti.gov/biblio/10144945 [partial; I read pp. 51 to 52 through a text mirror of the handbook (nuclearpowertraining.tpub.com), used only as a lead to the DOE report; the figures were not shown]

**What R50 says (paraphrase).** Integral rod worth at a given withdrawal is the sum of the differential worths up to that point. Differential worth is greatest near the core mid-plane, where the flux is highest, and small near the ends (p. 52).

**What I conclude (my interpretation).** For an axially varying flux, integral worth is S-shaped in rod position, not linear. In the 2D model, insertion fraction acts as an axial average, and I found no source that tests that averaging. So the linear-in-insertion rule stays an assumption. R50 is a training handbook, not peer reviewed, and describes the general case, not the model's axial average. Grade: Weak, as context.

I also searched again for a published one-group BWR core-edge albedo (row 4). The results described albedo methods for reflectors in general (two-group albedo matrices and nodal reflector conditions), not a one-group value for a BWR. I found nothing that changes row 4.

**Searches (2026-12-01, general web search tool).**
| # | Where | Query |
|---|---|---|
| S-P1 | Web | `integral control rod worth versus insertion S-curve sin^2 differential rod worth NRC reactor theory` |
| S-P2 | Web | `DOE-HDBK-1019/2-93 Nuclear Physics and Reactor Theory Volume 2 Module 4 Reactor Theory (Nuclear Parameters) control rods integral rod worth pdf` |
| S-P3 | Web | `one-group albedo water reflector BWR core boundary condition value "albedo" nodal simulator reflector` |

The OSTI record for R50 lists no authors, no date and no full-text link; the report number and title are confirmed there.

## 5. Done-when check

Every one of rows 1 to 14 has either a reference number or the words "assumed, no published source found". Rows 4 and 7 have only the plain words. Rows 9, 10 (since version 1.1) and 13 have both, each tied to its part.

## 6. Proposed glossary entries

- **Integral rod worth:** the total reactivity a control rod removes when inserted to a given position.
- **Differential rod worth:** the reactivity a control rod removes per unit length of insertion at a given position.
