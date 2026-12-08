---
id: QA-CIT-004
type: review
author_role: qa-reviewer
milestone: M4.7
version: 1
status: draft
owner: team
inputs: ["DOCS-FRAG-M4.7-provenance-and-rationale (v1)", "RES-LIT-001 (v3)", "RES-LIT-002 (v4.1)", "RES-BEN-001 (v3)", "RES-PROV-SRC-001 (v1)", "CALC-005 (v2)", QA-CIT-002, QA-CIT-003, "D-0017 (T-M4.7-8)"]
visible_to: [team-lead, liaison, researcher, writer, architect, test-engineer, qa-reviewer]
---

# QA review QA-CIT-004 of the M4.7 provenance and rationale fragment: citation check
Verdict: pass with fixes

## 0. Summary

- I checked every reference number cited in `docs/fragments/M4.7-provenance-and-rationale.md`: R1 to R13, R15 to R20, R25, R28 to R34, R36, R40 to R42 and R46 to R50, plus the internal pointers (RES-LIT-001, RES-LIT-002, RES-BEN-001 and CALC-005).
- Every cited source exists and is identified correctly, including the new R50. All numbers that the fragment takes from sources match the sources and the research files.
- I found eight problems and recorded them all in one finding, **F-0270** (minor, citation, routed to the Researcher, with the fragment fixes for the Writer). The two that matter most:
  - **Row 13b (0.01 Δk shutdown margin).** R47 **Table 5.1** "Core Design Limits" gives "Cold Shutdown Margin - One Stuck Control Rod 1.0% Δk". R48 **sec. 2.2** says "it is typical to target a 1.0% CSDM". So the cell's "No source gives 0.01 Δk" is no longer true. Table 5.1 is the right number: the List of Tables and the body text both say 5.1, although the caption printed on the page misreads "Table 6.1". R48's support is in the text of sec. 2.2, not in Table 2-2, where the value is redacted.
  - **R17** does not mention reflectors at all. The reflector statements in row 4 and Part 3.4 belong to R16.
- No value in the model changes. The hot worth 0.22, the CPR numbers and the 9.0 MWt comparison stand as checked in QA-CIT-002 and QA-CIT-003.

## 1. What I checked and how

I worked on 2026-12-01 with the web search and web fetch tools. As in QA-CIT-002 and QA-CIT-003, I read PDFs through a text-extraction fetch that answers targeted questions. I asked for verbatim quotes and table contents, and I did not see page images.

For each citation I confirmed three things:
- (a) the source exists;
- (b) it is identified correctly (authors, title, number, date, locator);
- (c) it says what the fragment claims, and is the type of source claimed.

I re-fetched every source whose claim had not already been verified in QA-CIT-002 or QA-CIT-003 (those are the QA records in my inputs). For sources verified there, I checked the fragment's wording against that record. I did not re-fetch them.

I also checked the arithmetic the fragment states, by hand:
- γ = 0.15 / 3.7 = 0.040541;
- M² = 1.5 / 0.03 + 0.4 / 0.08 = 55 cm²;
- 1.1 / 0.0156 = 70.5 cm²;
- 9.0 / 4.6 = 1.957;
- 0.16 / 0.152 to 0.16 / 0.149 = 1.05 to 1.07;
- 0.22 / 0.16 = 1.38.

I checked the CPR and worth numbers (Parts 4.5 and 5.1) against the recorded Part B output of CALC-005 v2. That output matches the RES-LIT-002 Appendix B output line for line. I did not rerun the notebook, because a rerun was not assigned.

**Status key** (as in QA-CIT-002): **Verified**, **Partly verified**, **Not verifiable** (exists, text not available), **Misread**.

## 2. Results by citation

| Ref | Where cited in the fragment | What I found | Status |
|---|---|---|---|
| R1 Driscoll, Downar, Pilat, ANS 1990 | Rows 9, 19 | TAMU record: title, authors, ANS, La Grange Park, 1990, ISBN 0894480359. Record only, as the research files say. | Verified (identification) |
| R2 Driscoll, MIT-EL 82-032 / MITNE-252 | Rows 9, 19 | DSpace: title, author, numbers, 1982. The abstract names "the linear reactivity method" as a set of algorithms. | Verified |
| R3 Loh, Driscoll, Lanning, MIT-EL 82-014 / MITNE-250 | Rows 9, 19 | DSpace: matches. The abstract says the method is "based on the linear reactivity model of core behavior". | Verified |
| R4 Sauer, Driscoll, MITNE-266, 1985 | Rows 9, 15, 19 | DSpace: matches. The abstract says it couples a 1.5-group diffusion model with the "linear reactivity versus burnup model (LRM)". The abstract uses "cycle burnup", not "cycle length". Observation: row 15 groups R4 under "this form" (one-group). R4 is a 1.5-group PWR nodal model, so it supports only the "LRM-based optimisers" half of the cell. The cell already says "Roughly supports". | Verified |
| R5 Haling, conf-360-6, 1963/1964 | Row 20 | Stanford record: title, author, ANS topical, San Francisco, 26 to 27 Sept. 1963, conf-360-6, AEC 1964. The summary covers low power peaking through the cycle, control rod patterns and Big Rock Point. | Verified (record) |
| R6, R7 | Row 20 | Verified in QA-CIT-002 (F-0012). The fragment's wording ("may not maximise BWR thermal margin") matches. | Verified (earlier) |
| R8 Pallotta, Blomquist | Rows 5, 6, 8, 11; Part 5.1 | Verified in QA-CIT-002 (Table 3, geometry, conditions). All six worths at 45% void and the cold range 0.149 to 0.152 match. | Verified (earlier) |
| R9 Lawing, Palmtag, Asgari, ORNL/TM-2020/1792 | Rows 5, 8, 11, 16; Part 5.1 | Verified in QA-CIT-002. Re-checked today: "Assembly pitch (cm) 15.24", voids 0, 40 and 80%, reflecting boundaries, September 2021. **R9 has no cold case**, so "Both sources show ... lowest cold" (Part 5.1) over-attributes (F-0270 item 3). | Verified; one over-attribution |
| R10 Morales, Lanning, Pilat, MITNE-194 | Row 11; Part 5.1 | Matches (January 1977). Depletes the 8D219 bundle "at a constant void fraction of 40%". Its exclusion as a reactivity from a slab model is correct (QA-CIT-002). | Verified |
| R11 Marshall et al., NUREG/CR-7194 | Rows 9, 10 | Matches (April 2015). "Peak reactivity typically occurs at burnups less than ~20" GWd/MTU. Light loadings peak earlier and higher; heavy loadings peak later and lower. | Verified |
| R12 Okuno, Naito, Suyama, NEA/NSC/DOC(2002)2 | Rows 9, 11 | Matches. Voids "0, 40 and 70%", uniform and constant. Void depresses initial k-inf and slows Gd depletion. It does **not** state a single peak or a near-linear fall (F-0270 item 6). | Partly verified |
| R13 Koszuk, 2025 | Rows 9, 10 | Matches. Peak k-inf about 1.250 / 1.216 / 1.177 at 0 / 40 / 70% void; maximum "typically below 20 GWd/MTU". Not peer reviewed, as labelled. | Verified |
| R15 Worley, Henry, COO-2262-10 / MITNE-210 | Rows 1, 3, 17; Part 3.3 | D values verified in QA-CIT-002 (F-0012). Re-checked today: Table 3.1 (p. 55) "Material Albedoes" for Assembly A, a11 = 0.87582 and a22 = 0.39796, and quarter-core symmetry. R15 does define its albedo, as a partial-current fraction (Eq. 3.7). The fragment's "does not make clear how this albedo is defined" is cautious but not wrong for a one-group reading. No finding. | Verified |
| R16 Solis et al., NEA/NSC/DOC(2001)1 | Rows 4, 15, 16; Part 3.4 | Matches. "764 FA and 124 reflector assemblies"; cells "15.24 cm wide"; two-group library. "The reflector cross-sections are generated by performing lattice physics transport calculations" that include the adjacent fuel. | Verified |
| R17 Wang, Ade, Ward, NUREG/CR-7164 | Rows 4, 11; Part 3.4 | Identification and void branches (0, 40, 70, 90%) match. The word "reflector" does not appear anywhere in the document (whole text read; ORNL copy also checked). The Part 3.4 statement "current cross-section guidance generates reflector constants from lattice calculations (R17)" and the row 4 use are **misread**. They belong to R16 (F-0270 item 2). | Verified (row 11); Misread (row 4, Part 3.4) |
| R18 Smith 1983 | Part 2; row 15; Part 5.2 | Not readable. The citation was confirmed through R19's reference list (QA-CIT-001, as recorded in QA-CIT-002). | Not verifiable (content); identification verified earlier |
| R19 Sutton, KAPL-4708; R20 Zerkle | Part 2; rows 15; Part 5.2 | Verified in QA-CIT-001 and QA-CIT-002. The CMFD statements match. **Part 5.2** states "compare them with fine-mesh finite differences of similar accuracy" as the sources' finding (R20, R40). RES-LIT-002 labels this the Researcher's reading (F-0050). The label is lost (F-0270 item 4). | Verified; wording over-attributes |
| R25 ANL-7416 Supp. 2, problem 11-A2 | Rows 1 to 3, 17; Parts 3.3, 3.4 | OSTI 6926543 exists ("National Energy Software Center: benchmark problem book. Revision"). The problem data come through R26, as the research files say. The values in Part 3.3 match RES-LIT-001 sec. 3. | Not verifiable (content); identification verified |
| R28 Kiguchi, Kawai, Nucl. Technol. 27(3) 315-326, 1975 | Part 2; Part 3.4; row 15 | ANS page: matches (November 1975, doi:10.13182/NT75-A24307). Adjustable parameters of FLARE, "a boiling water reactor three-dimensional core simulator", are fitted to TIP data. | Verified |
| R29 FLARE, ANL/NESC-167 | Part 2; Part 3.4; row 15 | OSTI: title, number and GE match. The abstract says only that FLARE is an inexpensive method for core reactivity and power distribution. It does not show BWR, one node per assembly or fitted constants (F-0270 item 6). | Partly verified |
| R30 NRC GE STM Ch. 1.8, Rev 09/11 | Rows 12, 14; Part 4 | Verified in QA-CIT-002 (OLMCPR, SLMCPR, Figure 1.8-18). Re-checked today: Table 1.8-1 average power per bundle 3.49 / 4.31 / 4.35 / 4.78 MWt; BWR/4 at 3293 MWt with 764 assemblies. | Verified |
| R31 NUREG-1433 Rev. 5 Vol. 2 Bases | Rows 13a, 13b | Matches (September 2021). B 3.1.1: "the SDM limit as specified in the COLR"; "additional margin (0.10% Δk/k) must be added to the SDM limit" when the highest-worth rod is found by calculation only; separate limits for analysis and test. The definition wording (68 °F, xenon free) was not in my extract of Vol. 2. R32 carries it, and Vol. 1 holds the definitions. | Verified |
| R32 Oyster Creek TS, ML20070A023 | Rows 13a, 13b | Matches. Definition 1.45: highest-worth rod fully withdrawn, all other operable rods inserted, 68 °F, xenon free. Sec. 3.2.A.1: "(a) 0.38% delta k/k" by analysis, "(b) 0.28% delta k/k" by test. | Verified |
| R33, R34 textbooks | Row 18; Part 3.2 | Standard textbooks, cited for method only; ISBNs as given. Not reopened, as the research files state. | Not verifiable (content); identification accepted |
| R36, R40, R41, R42 | Part 5.2 | Verified in QA-CIT-002. R40 author order confirmed in QA-CIT-003. The fragment's wording matches, except the R20/R40 point under R19/R20 above. | Verified (earlier) |
| R46 Cumberland et al. | Row 5; Part 5.1 | Verified in QA-CIT-002 (trend only, no readable values). The fragment says the same. | Verified (earlier) |
| R47 GNF-A MCAR, Hope Creek Reload 12 Cycle 13 | Row 12; Part 4 | Re-checked today. SLMCPR 1.06 / 1.08 (sec. 1.0); Table 5.2 "Core Design Margin Targets", MFLCPR 0.93; no OLMCPR (redacted). **Also:** Table 5.1 "Core Design Limits" (p. 64, sec. 5.2.2) gives "Cold Shutdown Margin - One Stuck Control Rod 1.0% Δk". The table number is 5.1 (List of Tables and body text); the caption on the page misprints "Table 6.1". This bears on row 13b (F-0270 item 1). | Verified |
| R48 GE, Hypothetical ESBWR Core Design Rev. 1 | Row 12; Part 4.3 | Table 2-2: Design Margin MCPR 10.0% (target 10%). Sec. 2.2: "it is typical to target a 1.0% CSDM for any time in the cycle". Table 2-2's "Cold Shutdown Margin" row is redacted. The issuing organisation is not printed; "assembled by W.E. Russell", MFN 04-063 Encl. 2. "GE Nuclear Energy" stays reasonable (QA-CIT-002). Observation: R48 is listed for row 12 but not used in the Part 4.4 calculation (F-0270 item 8). | Verified |
| R49 AREVA ANP-3224NP Rev. 2 | Rows 12, 14; Part 4 | Verified in QA-CIT-002 and QA-CIT-003 (17 plants plus Monticello). The fragment's description and statistics match. | Verified (earlier) |
| **R50** DOE-HDBK-1019/2-93, Vol. 2, Module 3 | Row 7 (context only); glossary | OSTI 10144945: title and report number match; no authors, date or full text, as stated. The handbook text (DOE NTC Module 3 copy; govdocs copy for the cover) confirms Module 3 "Reactor Theory (Nuclear Parameters)", cover date January 1993, and the section "Integral and Differential Control Rod Worth" starting on p. 51. Integral worth is defined on p. 51 and differential worth on p. 52; "At the center of the core the differential rod worth is greatest" is on p. 52; the summation sentence is on p. 53. The source type (training handbook, not peer reviewed) is labelled correctly. Locator and date fixes are in F-0270 item 5. | Verified; locator should be pp. 51 to 53 |

**Internal pointers.**
- RES-LIT-001 secs. 3, 4, 7, 8, 9 and 10, RES-LIT-002 secs. 1.2, 1.4, 1.5, 2.1 to 2.5 and 3, and RES-BEN-001 (albedo definition) say what the fragment says they say. The only exceptions are the items in F-0270.
- The two CALC-005 claims (it reproduces 0.22 and the CPR numbers) match its recorded v2 output: median 0.2239; P_lim 8.50 MWt at MFLCPR 0.90; range 7.42 to 9.84 MWt; allowance 1.59 to 2.04; 8.56 MWt without Monticello.
- The reference list in Part 5.4 matches RES-LIT-001 sec. 12 and RES-LIT-002 sec. 6 entry for entry, apart from the access notes, which are left out on purpose. It is out of date in one place: R50 is now also listed in RES-LIT-002 v4.1 (F-0270 item 7).

## 3. Row 13b: the 0.01 Δk shutdown margin limit

This row was the open question for T-M4.7-7. My check of the two candidate sources:

- **R47 Table 5.1** is a vendor **design limit** for one plant and cycle: cold shutdown margin with one stuck rod 1.0% Δk. Table 5.2 sets a tighter **design target** of 1.3% Δk. The unit is printed as "% Δk", the same kind of quantity as the model's Δk. That removes the Δk/k caveat the cell now gives for R32.
- **R48 sec. 2.2** says a 1.0% cold shutdown margin is the typical target. This is the same vendor family, and its own value is redacted.
- **What the two add up to.** The model's 0.01 Δk equals a published vendor design limit and a stated typical target. It is not a technical-specification limit: those remain plant-specific (R31) or 0.38% / 0.28% Δk/k (R32). R47 and R48 are not independent of each other. My view of the evidence is **Moderate** at most. The verdict wording is for the Researcher and the Team Lead. The row must not stay at "assumed, no published source found" once these sources are accepted. The Draft notes already say that row 13b changes only if the Researcher supplies a source in T-M4.7-7, so the Researcher must first enter the sources in RES-LIT-002.

## 4. Findings raised

| ID | Severity | Summary |
|---|---|---|
| F-0270 | minor | Eight citation problems in the fragment, most inherited from the research files: (1) row 13b now has sources (R47 Table 5.1, R48 sec. 2.2); (2) R17 never mentions reflectors, so rows 4 and 3.4 should cite R16; (3) R9 has no cold case; (4) Part 5.2 drops the "my reading" label of F-0050; (5) R50 locator pp. 51 to 53 and date 1993; (6) R12 and R29 carry less than cited; (7) the Part 5.4 header and the inputs version predate RES-LIT-002 v4.1; (8) R48's role in Part 4.4 is unstated. |

I used only F-0270. Items 3, 4 and 6 were previously verified or accepted in the research files and, as far as my inputs show, were not raised in QA-CIT-002 or QA-CIT-003. They are new findings, not reopened ones.

## 5. What I could not do

- I did not read the Researcher's T-M4.7-7 review (`_runs/D-0017-res/review-T-M4.7-7.md`). It is not among my inputs. The Team Lead's dispatch passed on its two points: R47 Table 5.1 and R48 as sources for row 13b, and the request to confirm R47's table number. I checked both directly against the sources (section 3 and F-0270 item 1). I have not checked how the Researcher wrote them up.
- R18, R25, R33 and R34 stay at record level, as the research files say.
- R31's definition wording is in Vol. 1, which I did not open. R32 carries it.
- The R50 page numbers come from page markers in a machine-extracted text, not from page images. They are approximate, but they are the same in the two copies I used.
- I did not rerun CALC-005. It was not assigned. I used its recorded v2 output.

## 6. Proposed glossary entries

- **Cold shutdown margin design limit:** a vendor's limit on the cold shutdown margin with the highest-worth rod stuck out (for example, 1.0% Δk in R47 Table 5.1). It is used in core design and is not a technical-specification limit.
