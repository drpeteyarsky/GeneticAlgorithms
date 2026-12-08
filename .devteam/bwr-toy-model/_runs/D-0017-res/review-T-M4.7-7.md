---
id: RES-REV-M4.7-001
type: review
author_role: researcher
milestone: M4.7
version: 1
status: draft
owner: team
inputs: [DOCS-FRAG-M4.7-provenance-and-rationale (v1 draft), RES-PROV-SRC-001 (v1), RES-LIT-001 (v3), RES-LIT-002 (v4), RES-BEN-001 (v3), CALC-005 (v2), QA-CIT-002, QA-CIT-003, F-0001, F-0002, F-0003, F-0005, F-0262, F-0268, F-0272]
visible_to: [team-lead, liaison, researcher, writer, architect, test-engineer, qa-reviewer]
---

# Technical accuracy review of the M4.7 provenance and rationale draft (T-M4.7-7)

Verdict: **pass with fixes.** No number that sets a model input is wrong. Five sentences claim more than their sources do (section 3). I found a published source for row 13b (section 4). The R8 and R9 values behind the hot worth check out, with one rounding effect in the research files that does not change 0.22 (section 2; finding F-0269).

## 1. What I checked and how

I worked on 2026-12-01. I read the whole draft `docs/fragments/M4.7-provenance-and-rationale.md` (v1) and compared every claim in Parts 1 to 5 with the research file it cites (RES-LIT-001 v3, RES-LIT-002 v4, RES-BEN-001 v3, RES-PROV-SRC-001 v1) and with CALC-005 v2.

I fetched three primary sources again through a text-extraction fetch (web fetch tool). I did not see page images.
- **R8** (OSTI 10129674), Table 3 and the lattice descriptions.
- **R9** (ORNL/TM-2020/1792), Tables 22 to 25.
- **R47** (ML053190242) and **R48** (ML041740135), for shutdown margin only (row 13b).

I compared the reference list in Part 5.4 with RES-LIT-001 section 12, RES-LIT-002 section 6 and RES-PROV-SRC-001 section 4 by script. Every reference cited in the text is listed, and every listed reference is cited. Each entry matches its research-file entry word for word, without the access notes. The only differences are the added labels "Docketed vendor licensing document" (R47 to R49), "Not peer reviewed" (R13) and the R50 note. All of these are correct.

I could not check the CALC-007 numbers in Part 5.2 (speed ratio 0.15, interval 0.11 to 0.20, the speed bars, the flux check). CALC-007 and QA-RERUN-CALC-007 were not in my inputs. I also could not check the "Known limits" text that Parts 2 and 5.2 point to.

## 2. Hot worth: source values against R8 and R9 (the check CALC-005 did not make)

**R8, Table 3 ("Control Rod Worths", k-inf uncontrolled minus k-inf controlled).** All eight hot values used, and the four 0% void values used in the curvature check, match the draft and RES-LIT-002 sec. 2.2 to the digits printed: GE11 40% 0.2153 / 0.2183, 70% 0.2408 / 0.2426; SPC 40% 0.2221 / 0.2221, 70% 0.2505 / 0.2505 (CASMO / VIM). The conditions match too: hot means fuel 1000 K and coolant 560 K, beginning of life, no xenon, gadolinia present, 2D with white reflective boundaries.

**R9, Tables 22 to 25.** R9 gives Serpent eigenvalues (k_serp) for 2D lattices with reflective boundaries, at moderator 600 K and fuel 900 K, at 0, 40 and 80% void. Worth = uncontrolled minus controlled. From the six-figure eigenvalues:

| Lattice | w40 | w80 | w45, from full R9 digits | w45 in RES-LIT-002, CALC-005 and the draft |
|---|---|---|---|---|
| Peach Bottom Type 6 (8x8) | 0.266058 | 0.321319 | 0.272966 (0.273) | 0.2729 (0.273) |
| GE-9 | 0.272450 | 0.306183 | 0.276667 (**0.277**) | 0.2762 (**0.276**) |
| GE-14 | 0.186399 | 0.198988 | 0.187973 (0.188) | 0.1876 (0.188) |
| GE-14 with vanished rods | 0.214752 | 0.228592 | 0.216482 (**0.216**) | 0.2167 (**0.217**) |

The w40 and w80 values in the draft's table agree with R9 to the three digits printed. The difference is in how they were used. RES-LIT-002 Appendix B, and so CALC-005, enter the R9 worths already rounded to three decimals and then interpolate. That moves two w45 values by 0.0005 at the third decimal.

**Effect.** With full R9 digits, the six-lattice median is still 0.2239 (the two middle values are the R8 lattices) and the mean is 0.2336 (0.234 at three figures, unchanged). The range becomes 0.188 to 0.277 instead of 0.188 to 0.276. **0.22, the range "about 0.19 to 0.28", the modern-design range 0.19 to 0.23 and the 8x8-era range 0.27 to 0.28 do not change.**

**What I recommend.** This is polish. I raise it as F-0269 so that RES-LIT-002 and CALC-005 can be corrected together. The draft should then take the corrected values (GE-9 0.277; GE-14 with vanished rods 0.216; range 0.188 to 0.277 in row 5 and Part 5.1), so that the manual still matches its cited notebook. Until then the draft is consistent with its sources as they stand.

My recomputation, standard library only:

```python
# R9 Tables 22-25, k_serp (uncontrolled, controlled) at 40% and 80% void
d = {"PB6": [(1.083620, 0.817562), (1.042600, 0.721281)],
     "GE-9": [(1.069030, 0.796580), (1.036350, 0.730167)],
     "GE-14": [(0.971401, 0.785002), (0.947437, 0.748449)],
     "GE-14 VR": [(0.966607, 0.751855), (0.942449, 0.713857)]}
for k, ((a, b), (c, e)) in d.items():
    w40, w80 = a - b, c - e
    print(k, f"{w40:.6f} {w80:.6f} {w40 + (w80 - w40) / 8:.6f}")
# R8 (mean of CASMO and VIM for GE11): w45 = w40 + (w70 - w40) / 6 -> GE11 0.220950, SPC 0.226833
# Six values sorted: 0.187973 0.216482 0.220950 0.226833 0.272966 0.276667 -> median 0.223892, mean 0.233645
```

## 3. Claims that go beyond their source

| # | Where | Draft text | Problem | Suggested fix |
|---|---|---|---|---|
| A1 | Part 5.1, "Why 0.22", last bullet | "Both sources show that blade worth rises with void and is lowest cold." | R9 has no cold 2D lattice case (R9; RES-LIT-001 sec. 4 says so too). Only R8 shows the cold value. The same overreach is in RES-LIT-001 sec. 4, last bullet of "What the sources say" (F-0269). | "Both sources show that blade worth rises with void. R8 also shows that it is lowest cold." |
| A2 | Part 4.6, second paragraph; Part 5.3 | "near the top of the published range of 1.59 to 2.04"; "within the published range" | 1.59 to 2.04 is not published. It is the developers' back-calculation (published peak-to-average ratios 1.48 to 1.78 divided by the assumed MFLCPR values), graded Weak. Row 12 already says "back-calculated" correctly. | "back-calculated range" in both places, and "within the back-calculated range" at the end of 4.6. |
| A3 | Part 5.2, "Why nodal and CMFD methods were not adopted", second bullet | "On test cores like the model's, one node per assembly in finite differences differs from the fine-mesh answer by about 200 to 400 pcm in k-eff and up to about 8% in node power" | This is the developers' own estimate (RES-LIT-002 sec. 1.2, graded Weak). It was made on an 8 x 8 square test core with random, mixed loadings. On smoother loadings the error is smaller: about 80 pcm on the two-zone benchmark core (BM-07-2D) and 6 pcm on a uniform core. As written, it reads like a published result for cores like the model's. | "In the developers' own test, on an 8 x 8 quarter core with random, mixed loadings, one node per assembly in finite differences differed from the fine-mesh answer by about 200 to 400 pcm in k-eff and up to about 8% in node power. On smoother loadings the difference is smaller (about 80 pcm on a two-zone core)." |
| A4 | Part 5.2, same list, third bullet | "The published speed-ups of nodal methods compare them with fine-mesh finite differences of similar accuracy, not with a one-node-per-assembly solve (R20, R40). At the same mesh, a nodal method does more work per step." | Neither R20 nor R40 says "at similar accuracy" in those words. That is the developers' reading, supported by R20's context sentence (RES-LIT-002 sec. 1.4 C6 and sec. 4; QA closed F-0050 on that labelling). The "more work per step" sentence is also the developers' reasoning. No source times a nodal method against an assembly-mesh finite-difference solve. | "As the developers read R20 and R40, their published speed-ups compare nodal methods with fine-mesh finite differences of similar accuracy, not with a one-node-per-assembly solve. No published timing against a one-node-per-assembly finite-difference solve was found. At the same mesh, a nodal method does more work per step." |
| A5 | Part 5.2, "Which methods were timed", first bullet | "Methods that were slower in every early test (dense eigensolvers, Wielandt and Rayleigh-quotient iteration, sparse solves)" | Sparse solves were no faster at n = 196 and about 7 times slower at n = 64 (RES-LIT-002 sec. 1.4 C2). They were not slower in every test. Polish. | "Methods that were slower, or no faster, in the early tests". |

**Smaller points (polish, at the Writer's discretion).**
- Part 5.1, "Worth across a cycle": "While gadolinia is present it competes with the blade for neutrons" is the developers' explanation of the mechanism. R46 states only the trend (RES-LIT-002 sec. 2.5). "The developers' explanation is that ..." would keep the line between source and reading clear.
- Part 5.2, candidate labels. In RES-LIT-002, **C1 is the current method** (C1a adaptive bound, C1b single precision, C4 Krylov). So "the two fast candidates, C1 and C1b" cannot be using RES-LIT-002's labels. If CALC-007 uses its own labels, a reader who checks RES-LIT-002 will be misled. Name the methods in the manual, not the labels (see F-0272 in section 6).
- Part 5.4, introduction: R50 is now also in RES-LIT-002 (v4.1). The sentence may say "R50 in the source check for the provenance table (RES-PROV-SRC-001), and later in RES-LIT-002".

**Checked and correct (no change).** Rows 1 to 4, 6 to 11, 13a, 14 to 20 against RES-PROV-SRC-001 and RES-LIT-001 sec. 9. Part 3: the R15 and R25 constants, the 55 cm² migration area, γ = 0.040541 and the albedo definition (RES-BEN-001). Part 4: every number in the table and the bullets against RES-LIT-002 sec. 3 and the CALC-005 v2 output, including the 17-plant sensitivity (8.56 MWt; ranges unchanged). Part 5.1: the interpolation formula, the 0.0004 curvature check, median 0.2239, mean 0.234, R10's exclusion and the control-cell mapping (labelled as the developers' reading in row 8). Part 2 against RES-LIT-001 sec. 7.1.

## 4. Row 13b: a supporting source exists

The draft keeps "assumed, no published source found" for the 0.01 Δk shutdown margin limit. I found that the value is a published vendor core-design limit, in units of Δk, the model's own unit.

- **R47** (GNF-A MCAR for Hope Creek Reload 12 Cycle 13, already in the reference list), Table 5.1 "Core Design Limits": "Cold Shutdown Margin - One Stuck Control Rod 1.0% Δk". Table 5.2 "Core Design Margin Targets" gives 1.3% Δk for the same item. The extract labels the first table "Table 6.1" in the page text and "Table 5.1" in the list of tables, so QA should confirm the number from the page.
- **R48** (GE, Hypothetical ESBWR Core Design, already listed), sec. 2.2: "it is typical to target a 1.0% CSDM for any time in the cycle". The units are not stated there, and the ESBWR's own target value is redacted.

**What I conclude (my interpretation).** 0.01 Δk is the cold shutdown margin that one vendor family uses as a core design limit, with the most reactive rod stuck out. It is a design limit, not a technical specification limit. The technical specification minimum is lower (R32: 0.38% Δk/k by analysis) or set plant by plant (R31). R47 and R48 come from the same vendor family, so they are not independent. Grade: **Moderate** (one good source, a docketed vendor licensing document, with R48 consistent).

**Suggested row 13b** (the Writer decides the wording):
- **Verdict:** Supports (as a vendor core-design limit).
- **Source:** Value 0.01 Δk: R47 (Table 5.1: core design limit 1.0% Δk with one stuck rod; Table 5.2: design target 1.3% Δk); R48 (sec. 2.2: a 1.0% target is typical). Technical specification limits for comparison: R32, R31.
- **Reasoning:** One fuel vendor uses 1.0% Δk as its cold shutdown margin design limit, with one stuck rod (R47), and calls a 1.0% target typical (R48). Technical specifications require less: at least 0.38% Δk/k by analysis, or 0.28% by test (R32). Current specifications set the value plant by plant (R31). So 0.01 Δk matches vendor design practice and is stricter than the specification minimum. R32 states its values as a reactivity (Δk/k); R47 states its value as a Δk, like the model.
- **Evidence:** Moderate.

**Access and checks.** I read R47 and R48 for this point through a text-extraction fetch on 2026-12-01, with a targeted question about shutdown margin, and I did not see page images. The R47 and R48 access notes in RES-LIT-002 sec. 6 list Sec. 1.0 and Table 5.2 (R47) and Tables 2-2 and 4-1 (R48) only. If the Team Lead adopts this, those notes should add R47 Table 5.1 and R48 sec. 2.2, and QA should check both in T-M4.7-8. My assignment's RES-LIT-002 edit was limited to R50, so I did not add these myself.

**Search.** 2026-12-01, general web search: `BWR core design shutdown margin "1.0% Δk" design criterion GESTAR reload NRC`. The results were NRC ADAMS documents without titles. I then went to R47 and R48, which were already known to carry core design limits and margins (QA-CIT-002 sec. 3).

## 5. F-0268: which CPR range CALC-005 reports at MFLCPR 0.90

CALC-005 v2 computes, at MFLCPR 0.90, P_lim = 7.667 to 9.556 MWt with median 8.500 (18 plants). That is 7.7 to 9.6 MWt, the same as RES-LIT-002 sec. 3. The notebook's Conclusions sentence reads "P_lim at MFLCPR 0.90 = **8.50 MWt**, range **7.42 to 9.84 MWt**". Its range is the span over all three MFLCPR values: 7.419 at 0.93 and 9.84 at 0.874. The same is true of the allowance range 1.59 to 2.04 given next to it.

So the notebook and RES-LIT-002 agree. Only that one sentence is ambiguous, and D-0017 took its wording from it. The draft's reading (8.5 MWt at 0.90; 7.42 to 9.84 MWt over the three values) is correct, and nothing in Part 4 needs to change. I recommend that the Test Engineer reword that Conclusions sentence the next time CALC-005 is revised ("range over MFLCPR 0.874 to 0.93: 7.42 to 9.84 MWt"). That is the Team Lead's routing call. I did not raise a separate finding, because F-0268 already carries the point.

On F-0268 item 2: F-0005 (in my inputs) records decision #5 as the decision that keeps 9.0 MWt. That agrees with the draft. I do not have the decision log, so I cannot say what decision #10 is.

## 6. F-0272: what I can answer

- **Item 1 (Pete's words of decision #6).** I cannot answer it. The decision log is not in my inputs. F-0002's triage note paraphrases decision #6 as "the manual gets an appendix comparing the one-group values with published two-group values, explaining why the estimates are reasonable, with the toy-problem caveat (AC-12)". That is the Team Lead's wording, not Pete's.
- **Item 2 (CALC-007 labels).** I can answer half of it. RES-LIT-002 sec. 1.4 and 1.5 use: C1 = the current method (finite differences, dense shared inverse, Chebyshev power iteration); C1a = Chebyshev with an adaptive or batch-based bound (shortlist rank 1); C1b = single-precision iteration with a double-precision final step (rank 2); C4 = Krylov eigensolvers, batched Lanczos or LOBPCG (rank 3); warm starts = rank 4. Under these labels, "C1" cannot be a fast candidate. So CALC-007 either uses its own labels or means C1a. I cannot see CALC-007, so the mapping must come from its author.
- **Item 3 (the batch-effect line).** I cannot answer it. It is outside my inputs and my area.

## 7. Finder confirmations (T-M4.7-V)

I recorded each in the finding's Resolution section.

| Finding | Result | Basis in the draft |
|---|---|---|
| F-0001 | Closed (finder) | Row 5 and Part 5.1 give the hot worth 0.22 with the R8 and R9 basis, which I checked against the sources (section 2). Row 6 says that 0.16 matches cold lattices and is used for shutdown margin. Row 7 says linear-in-insertion is an assumption. The data file was not in my inputs. My check that the cited value is the data-file value rests on the draft's "Value in 2.0.0" column. A1 is a wording fix. |
| F-0002 | Closed (finder) | Rows 1 to 4 and Part 3 call the values estimates and give the two-group comparison and the albedo reasoning. Glossary entries are proposed. The toy-problem caveat is in Part 3.5. Pete's own words are tracked in F-0272. |
| F-0003 | Closed (finder) | Part 2 uses the precise term, defines Pete's "CMFD", states it is not CMFD acceleration in Smith's (1983) sense, and warns the reader. The method kept at M3.3 (Chebyshev power iteration) leaves the term unchanged. The "Known limits" numbers were not in my inputs. |
| F-0005 | Closed (finder) | Rows 12 and 14 and Parts 4 and 5.3 call 9.0 MWt a surrogate for MCPR, LHGR and MAPLHGR. They give the allowance 9.0 / 4.6 = 1.96 for all three core sizes, and the CPR back-calculation. They record decision #5. A2 is a wording fix. |
| F-0262 | Closed (finder) | Item 1: CALC-005 v2 reproduces 0.22 (median 0.2239) and 8.50 MWt (I saw its output). Item 2: R50 is now in RES-LIT-002 v4.1, sec. 6. |

## 8. Findings raised

- **F-0269** (polish, citation): the three-decimal rounding of R9 inputs in RES-LIT-002 Appendix B and CALC-005 (section 2), and the "lowest cold" overreach for R9 in RES-LIT-001 sec. 4 (A1).

## 9. Proposed glossary entries

- **Cold shutdown margin design limit:** the smallest cold shutdown margin a fuel vendor allows in its core design, usually larger than the technical specification minimum. Example: 1.0% Δk with one stuck rod (R47).
