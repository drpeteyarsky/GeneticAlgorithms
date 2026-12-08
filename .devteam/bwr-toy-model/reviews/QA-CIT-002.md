---
id: QA-CIT-002
type: review
author_role: qa-reviewer
milestone: M2.4
version: 1
status: draft
owner: team
inputs: [RES-LIT-002, RES-LIT-001 (v2), QA-CIT-001, D-0004, F-0006, F-0007, F-0008, F-0009, F-0010, F-0011, F-0012]
visible_to: [team-lead, liaison, researcher, architect, test-engineer, qa-reviewer]
---

# QA review QA-CIT-002 of literature addendum 01 (RES-LIT-002) and the literature review v2 (RES-LIT-001): citation check
Verdict: pass with fixes

## 0. Summary

- **Part 2 (hot blade worth, sets a model input).** The basis of the proposed value is confirmed. I re-read R8 Table 3 and R9 Tables 22 to 25 and recomputed every worth. All values, units (plain delta-k, uncontrolled minus controlled k-inf), void fractions (R8: 0/40/70%; R9: 0/40/**80**%) and conditions match the addendum. I reran the Appendix B script from a clean folder. It reproduces every printed number: per-lattice w45 from 0.1876 to 0.2762, median 0.2239, so **0.22 delta-k at about 45% void** follows from the stated method. R10 is correctly excluded. R46 supports the burnup trend only, as the addendum says.
- **Part 1 (solver shortlist).** All cited sources exist and are identified correctly. Most claims check out. Two citation slips overstate what the sources say: the "one to two orders of magnitude faster at equal accuracy" claim (F-0050), and the claim that the Krylov and Wielandt gains in R36 to R39 are all measured against unaccelerated power iteration (F-0051). Neither changes the shortlist, which rests on the Researcher's own timings.
- **Part 3 (CPR).** R30, R47, R48 and R49 say what the addendum claims, with two identification slips (F-0053). The vendor licensing documents R47 to R49 are an acceptable source type for these numbers, with the limits I set out in section 4.
- **F-0006 to F-0012.** All seven are fixed in the literature review v2. I confirmed and closed each one. One leftover sentence from the F-0009 topic is recorded as a new polish finding (F-0054).

No finding is a blocker. No value proposed for the model changes.

## 1. What I checked and how

I checked every source behind the Part 1 accuracy and cost claims, the Part 2 hot worth value and the Part 3 CPR numbers. For each one I confirmed (a) that it exists, (b) that it is identified correctly, and (c) that it says what the addendum claims, including value, units and conditions (void, hot or cold, delta-k versus reactivity, mesh size). I worked in the priority order the Team Lead set: Part 2, then the Part 1 shortlist evidence, then Part 3.

I worked on 2026-12-01 with the web search and web fetch tools. As in QA-CIT-001, I read PDFs through a text-extraction fetch that answers targeted questions. I asked for verbatim tables and quotes, and I checked returned numbers against each other (for example, I recomputed the R9 worths from the raw eigenvalues). I did not see page images.

I reran the Appendix B script (`worth_cpr.py`) with `python3 -I` from a clean scratch folder (numpy 2.5.3 and scipy 1.18.1 are installed, though this script needs only the standard library). It reproduced every line of the printed output. I did not rerun the Appendix A timing scripts, because this dispatch did not ask for a notebook rerun and the timings are labelled as the Researcher's estimates. F-0040 (the Researcher's own finding) already asks for these scripts to go into a calculation notebook in `build/calcs/`, as the house standard requires. The 0.22 value should not be accepted as a model input until that notebook exists.

**Status key** (as in QA-CIT-001).
- **Verified:** I read the cited part and it says what the addendum claims.
- **Partly verified:** the source exists and the main claim holds, but part of the claim (a value, a word, a locator) is off or could not be confirmed.
- **Not verifiable:** the source exists, but its text is not available to me.
- **Misread:** the source says something different from the claim.

## 2. Part 2: hot blade worth at about 45% void

| Ref | Locator checked | What I found | Status |
|---|---|---|---|
| R8 Pallotta and Blomquist, ANL/RA/CP--81715 | Table 3; lattice description | Worth defined as k-inf uncontrolled minus k-inf controlled (plain delta-k). GE11 (9x9) 40% void 0.2153 / 0.2183, 70% 0.2408 / 0.2426; SPC 9x9 40% 0.2221 / 0.2221, 70% 0.2505 / 0.2505 (CASMO / VIM). Hot = fuel 1000 K, coolant 560 K. BOL, no xenon, gadolinia present (GE11: four pins at 4.0 w/o and three at 3.0 w/o Gd2O3; SPC: nine pins at 3.0 w/o). White reflective boundaries; blade in the inter-bundle gap at the upper-left corner. Gaps, water box and water pins stay unvoided. | **Verified** |
| R9 Lawing, Palmtag, Asgari, ORNL/TM-2020/1792 | Tables 22 to 25 | Void cases are **0, 40 and 80%** (not 70%), as the addendum states. Reflective on all sides; blade in the wide-wide gap at the north-west corner; moderator 600 K, fuel 900 K, 1040 psia; gadolinia in all four lattices. Peach Bottom Type 6 and GE-9 are 8x8; GE-14 and GE-14 with vanished rods are 10x10. My recomputed worths at 40% / 80%: PB6 0.2661 / 0.3213; GE-9 0.2725 / 0.3062; GE-14 0.1864 / 0.1990; GE-14 VR 0.2148 / 0.2286. All match the addendum to the digits given. R9 labels its eigenvalue k_serp, not k-inf, but with reflective boundaries on a 2D lattice it is k-inf. | **Verified** |
| R10 Morales et al., MITNE-194 | (not used) | Correctly excluded as a reactivity from a PDQ slab model (see F-0006). | n/a |
| R46 Cumberland et al., ORNL/TM-2020/1835, March 2021 | Sec. 3.2, Figure 9 | Identification correct (authors, number, date). "A comparison of control blade rod worths for 5%max, 8.5%max and 10%max enriched lattices at 40% void fraction is provided in Figure 9." "All lattices show the same increasing rod worth trend with burnup as the spectrum for all lattices become more thermal." "As enrichment increases, the blade worth decreases." Code Polaris (SCALE 6.3 pre-release); GNF2-type 10x10 lattice with gadolinia rods; caption "HFP CBW at 40% void fraction". Units: pcm. The report gives no formula for CBW, and the figure plots it as negative. So "pcm of reactivity" and "grows in magnitude" are fair readings but are not stated words (F-0052). | **Partly verified** (the trend is confirmed; units are a reading) |

**Interpolation and the proposed value.** I reran Appendix B. Every number reproduces: R8 GE11 0.2209 (mean of CASMO and VIM), SPC 0.2268; R9 PB6 0.2729, GE-9 0.2762, GE-14 0.1876, GE-14 VR 0.2167. Minimum 0.1876, maximum 0.2762, median 0.2239, mean 0.2335. The R8 quadratic check (difference at most 0.0004) also reproduces. For R9 the addendum gives no curvature check. My hand check with the 0/40/80% values gives a quadratic result at most 0.0007 below the linear one (Peach Bottom Type 6), which is too small to matter at two figures.

**Hot worth basis: confirmed.** 0.22 delta-k on k-inf per fully inserted blade, at about 45% void, hot, is the median of six lattice values from two independent, verified sources (R8: ComEd/ANL, CASMO and VIM; R9: ORNL, Serpent). All of them are plain delta-k values in the same convention as the model. The range 0.19 to 0.28 and the grades (Strong for the range, Moderate for the single value) follow from the evidence. Two points for the Team Lead and the Liaison. They are judgement points, not citation errors:
- GE-14 appears twice in the set of six (standard and vanished-rod zones). The median does not depend on this, but the "six lattices" count is really five designs.
- All six lattices are BOL with gadolinia. R46 supports the addendum's statement that this makes them low compared with a cycle average, but R46 gives no number. The addendum says so.

The open question in section 2.4 of the addendum (how the model spreads the worth over nodes) remains. The lattice convention is now confirmed from both sources: reflective boundaries, with the blade at one corner of each assembly. So 0.22 is the right input only if the model lowers the k-inf of each assembly next to a fully inserted blade by the full worth.

## 3. Part 1: solve-method evidence

| Ref | Claim checked | What I found | Status |
|---|---|---|---|
| R20 Zerkle, MIT PhD 1992 | Abstract "much higher than finite-difference methods"; Sec. 1.1 speed claim; Table 3-1 outer iterations | Abstract: "The accuracy of this nodal method for assembly sized nodes is consistent with other nodal methods and much higher than finite-difference methods." Confirmed. Table 3-1: 2D IAEA, 20 x 20 cm coarse mesh, 21 / 17 / 18 / 17 outer iterations for 1 to 4 inner iterations per outer. This confirms "17 to 21 outer iterations at 20 cm nodes" (an eigenvalue shift of lambda + 0.05 was used). Sec. 1.1 says nodal methods "reduced the execution time ... by two orders of magnitude" while they "rival the accuracy of finite-difference methods while using a coarse, assembly-sized mesh". It does not say "one to two orders" or "at equal accuracy" in those words (F-0050). | **Partly verified** |
| R40 Sims and Henry, MIT 1977 | Sec. 1.3 "excessive number of unknowns"; abstract speed claim | Sec. 1.3: "the finite difference method applied to the 'homogenized' problem has been found to require an excessive number of unknowns". Confirmed. Abstract: the nodal scheme "can be an order of magnitude more computationally efficient than conventional finite difference methods". That is one order, with no statement of equal accuracy (F-0050). The title page date is March 1977, and no report number appears in my extract, as the addendum notes. My extract lists both Henry and Sims on the title page, with Henry as thesis supervisor. Please check the author order against the title page. | **Partly verified** |
| R41 Adams, ANL, Tucson ANS topical, March 1977 | Nodal errors "on the order of 1%"; PDQ-7 Chebyshev | "errors on the order of 1% for two-dimensional, light-water reactor test calculations with nodes the size of fuel assemblies". PDQ-7 "uses Chebyshev polynomials on the group fluxes to accelerate the convergence of the outer, power iterations." Report number not legible, as stated. | **Verified** |
| R42 Paixão and Silva, INAC 2021 | IAEA 2D and LRA BWR errors | Table IV: IAEA 2D, standard NEM (M4) -7.6 pcm, 0.43% average, 1.22% maximum; G6 0.7 pcm, 0.20% average, -0.91% maximum. 3D LRA BWR, M4 -16.1 pcm, 0.69%, 2.15%. One node per assembly. References: fine-mesh finite differences (0.50 cm and 0.75 cm). Column labels are inferred from the legend, as the addendum warns. | **Verified** |
| R36 Downar et al., PARCS v3.0 Theory Manual, ML101610117 | Sec. 2.1 shift; Sec. 3.2 solvers; Sec. 4.1.2 NEM/ANM; Secs. 1 and 4.2 two-node updates | Shift: "=0.04 performs well for a wide range of LWR problems" (the delta symbol is lost in extraction). Confirmed. Sec. 3.2: BiCGSTAB and GMRES with the BILU3D (blockwise incomplete LU) preconditioner. Confirmed. Sec. 4.1.1 and 4.1.2: ANM "can be unstable" when the node is close to critical, and NEM "does not have the numerical instability of the ANM". The addendum says "ill-conditioned", which is close but not the source's word (F-0052). Sec. 4.2: two-node updates for every interface at a chosen outer-iteration interval. The manual does not quantify their cost, so "at least that of C1 and usually more" is the Researcher's interpretation (F-0052). | **Partly verified** |
| R37 Yee et al., NSE 188(2) 140-159, 2017 | Up to 46% fewer power iterations, 40% less time, 1D | Confirmed from the ANS abstract: "upward of a 46%" fewer power iterations and up to 40% less time, in 1D, **against the standard Wielandt shift**. Section 1.4 C3 states this correctly. Section 4 of the addendum groups R37 with sources measured "against unaccelerated power iteration", which is wrong for R37 (F-0051). | **Verified** (as cited in C3); misgrouped in section 4 |
| R38 Warsa et al., M&C 2003, Gatlinburg | IRAM about 5 times faster, DR 0.985, Table V | MOX problem without upscatter, DR about 0.985: power iteration 860 outer and 6144 inner iterations, about 150 h; IRAM 23 to 34 h. The text says IRAM is "roughly five times faster". The baseline is unaccelerated power iteration ("we only consider unaccelerated power iteration for comparison"). | **Verified** |
| R39 Warsa et al., NSE 147(1) 26-42, 2004, doi:10.13182/NSE04-1 | Suits DR near 1 | Identification confirmed (ANS page). Abstract: compared with unaccelerated power iteration; efficient "especially when dominance ratios approach unity". | **Verified** |
| R43 Gill and Azmy, NSE 167(2) 141-153, 2011, doi:10.13182/NSE09-98 | JFNK feasible and beneficial in 2D; little DR sensitivity in 1D | Identification confirmed. The abstract reports "feasibility and computational benefits" on 2D benchmarks and relative insensitivity to the dominance ratio in a 1D slab. The abstract does **not** say the comparison is against unaccelerated power iteration (power iteration appears as a preconditioner). C4 says "these comparisons are against unaccelerated power iteration" for R38, R39 and R43 together (F-0051). | **Verified** for the claim; baseline over-attributed |
| R44 Knyazev, SIAM J. Sci. Comput. 23(2) 517-541, 2001 | Identification | The DOI 10.1137/S1064827500366124 resolves (OpenAlex) to this title. Record only, as stated. | **Verified** (identification) |
| R45 Di Napoli and Berljafa, arXiv:1206.3768 | 2.5 to 3x speed-ups from reusing eigenvectors (LOBPCG, ChFSI) | LOBPCG "more than 2.5X" and ChFSI "almost 3X" to "just above 3X" towards the end of the sequence. Confirmed. But the paper was later published in *Computer Physics Communications* (2013; DOI 10.1016/j.cpc.2013.06.017, given on the arXiv page). The addendum's "preprint, not peer reviewed" is true of the version read but understates the source type (F-0052). | **Partly verified** (content confirmed; source type understated) |
| R35 Børresen, NSE 44(1) 37-43, 1971, doi:10.13182/NSE71-A18903 | Mesh equal to assembly pitch; modest memory; better than nodal coupling | "The mesh width may be chosen equal to the fuel assembly pitch"; "only 3N memory locations"; "definite advantages in comparison with the nodal coupling method"; no accuracy numbers. | **Verified** (abstract) |
| R21, R22 | Chebyshev outer acceleration in production FD codes | Verified in QA-CIT-001; not re-read. | **Verified** (earlier) |
| R23 Hageman and Young | Adaptive Chebyshev procedures | The book record was verified in QA-CIT-001. The addendum says the Researcher saw the record only. Adaptive Chebyshev procedures are a well-known subject of this book, but I could not read the text. | **Not verifiable** (content); identification verified |
| R18, R19 | CMFD reproduces the nodal answer (C7) | Verified in QA-CIT-001. | **Verified** (earlier) |

**Effect on the shortlist.** The ranking in section 1.5 rests on the Researcher's own timings (graded Weak, as stated) and on R21, R23, R38 and R39 for theory. None of the citation problems I found changes the ranking or the "ruled out" list. F-0050 and F-0051 affect only how strongly the literature claims are worded. I note that the addendum is careful and explicit about what is its own estimate. That is good practice.

## 4. Part 3: CPR-limited equivalent bundle power

| Ref | Claim checked | What I found | Status |
|---|---|---|---|
| R30 NRC GE Systems Technology Manual Ch. 1.8, ML11258A297 | OLMCPR 1.2 to 1.5, about 1.44; SLMCPR about 1.07; MFLCPR 0.874 at 99.6% power; top ten 0.833 to 0.874; Figure 1.8-18 | Sec. 1.8.5.3 (p. 1.8-9): "a typical value ranges from 1.2 to 1.5 depending upon fuel type"; "Most fuels in current use (GE-14/GNF-4) are around 1.44". Sec. 1.8.5.2: SLMCPR "approximately 1.07". Figure 1.8-18 sample edit: CORE POWER 99.6%, MFLCPR 0.874, 0.861, 0.846, 0.846, 0.845, 0.844, 0.839, 0.837, 0.834, 0.833. Table 1.8-3 defines MFLCPR as the operating limit MCPR over the actual CPR, matching the addendum's definition. | **Verified** |
| R47 GNF-A MCAR, Hope Creek Reload 12 Cycle 13, 0000-0029-7705-MCAR Rev. 0, April 2005, ML053190242 | SLMCPR 1.06 two-loop (Sec. 1.0); MFLCPR design target 0.93 (Table 5.2) | "The calculated Cycle 13 SLMCPR values of 1.06 for dual loop operation and 1.08 for single loop operation". Table 5.2 "Core Design Margin Targets": MFLCPR 0.93. Non-proprietary version (stated in the notice); attachment to LR-N05-0330. R47 gives **no OLMCPR value**, so the grade line "Moderate for OLMCPR (R30, consistent with R47)" claims more than R47 shows (F-0053). | **Verified** (values); one over-attribution |
| R48 GE, Hypothetical ESBWR Core Design Rev. 1, Encl. 2 to MFN 04-063, 6 June 2004, ML041740135 | 10% MCPR design margin, Table 2-2 | Table 2-2: Design Margin MCPR 10.0% (target 10%). Most other values are redacted. The issuing organisation is not printed in my extract, but MFN letters and the GE14 basis make "GE Nuclear Energy" reasonable. | **Verified** |
| R49 AREVA NP, ANP-3224NP Rev. 2, June 2013, ML13200A190 | Table 2-1: 18 BWRs, 444 to 840 assemblies, average 3.9 to 5.6 MWt, approximate peak 6.9 to 8.6 MWt | All 18 (average, peak) pairs in Appendix B match Table 2-1, and the peak column is labelled "Approximate". But the table holds **17 plants** from AREVA's operating-experience database (A to Q) plus **Monticello, "added for comparison only, i.e., not in the Operating Experience database"**. Seven of the 17 are marked "(X)", fuel licensing only, in Europe. The addendum calls it "an AREVA operating-experience table for 18 BWRs" and includes Monticello in its statistics (F-0053). Without Monticello the peak range is unchanged (6.9 to 8.6), the median peak is 7.7 instead of 7.65, and the 8.5 MWt result is unchanged at two figures. | **Partly verified** |

**Back-calculation.** I reran Appendix B. P_lim and the allowances reproduce exactly (for example, MFLCPR 0.90 gives 7.67 to 9.56 MWt, median 8.50 MWt, median allowance 1.83). The assumptions are clearly stated, and the grade (Weak for 8.5 MWt) is appropriate.

**Is the source type of R47 to R49 acceptable?** Yes, for these Part 3 numbers, with limits. My reasons:
- They are formal, docketed submissions to the NRC (non-proprietary versions), prepared under the vendors' quality programmes and subject to NRC review. As sources of plant and fuel design data (SLMCPR, design margin targets, bundle powers), they are primary sources. Often they are the only public ones. They are not marketing material.
- They are not peer reviewed, and docketing does not mean the NRC endorses each number. R47's 0.93 is one vendor's design target for one plant and cycle. R48 is a hypothetical design with most values redacted. R49's peak powers are "approximate" and, for seven plants, European.
- R47 and R48 come from the same vendor family (GE/GNF), so they are not independent of each other. R30 (an NRC training manual) is independent of both.
- So they support "typical" values at the **Moderate** grade the addendum gives, not Strong. The reference list already labels them as vendor licensing documents. I recommend that the user documentation keep that label when the Writer cites them. I raise no finding on the source type itself.

## 5. Re-check of F-0006 to F-0012 against the literature review v2

| Finding | What I re-checked | Result |
|---|---|---|
| F-0006 | Sec. 4 R10 bullet and conclusions, Sec. 9 hot row, Sec. 12 R10 note, change note | Fixed. R10 is quoted as a reactivity (rho = 1/0.8043 - 1/1.10305 = 0.3367, corrected to 0.3099), with delta-k about 0.30, in different units, and excluded from the range. The hot row now cites R8 and R9 only. The Strong grade is kept, which is right. **Closed.** |
| F-0007 | Sec. 4 R9 table | Renamed "Peach Bottom Type 6 (8x8)". I confirmed from R9 that it is 8x8. **Closed.** |
| F-0008 | Sec. 7.3 and its grade; R27 note | The text now says 1.02959 comes from R27 only; R26 reports 1.02986 and 1.02975. Grade Weak. **Closed.** I did not have `benchmarks.md` BM-10 among my inputs, so I could not check that the BM-10 wording was also changed. |
| F-0009 | Sec. 5 grade line and conclusion; Sec. 9 rows | Grade Moderate. Rows: "Roughly supports, Moderate" (k-inf linear fall) and "Supports, Moderate" (cycle length). This matches my suggested fix. **Closed.** One leftover sentence in Sec. 5 still says R2 to R4 "describe it as reactivity falling linearly with burnup", but R2's abstract does not say that. I record it as polish finding F-0054 rather than reopening, because it does not affect any grade. |
| F-0010 | Sec. 5 last conclusion; Sec. 9 "Curves at about 45% void" | Reworded as I suggested. Row "Roughly supports, Weak". The addendum Part 2.2 sets out how the 45% value is obtained (linear interpolation 40 to 70% or 40 to 80%, with a curvature check). **Closed.** |
| F-0011 | Sec. 9 cold worth and Gd break-point rows | Both are now "Roughly supports", with grades kept. **Closed.** |
| F-0012 | R30 figure; R15 tables and values; R6 and R7 citations | R30 now cites Figure 1.8-18, which I confirmed again. R15: I confirmed all eight D values in Table 2.1 (p. 29) with their columns (FWC = flux-weighted, EGDC). Assembly A: D1 1.3884 / 1.4093, D2 0.38420 / 0.38073. Assembly B: D1 1.4470 / 1.4416, D2 0.37478 / 0.39246. The Assembly A values also appear in Table 3.4; the Assembly B values do not, as the review now says. R6: Ivanov, Zhian, Levine, Trans. ANS 70, 1994, confirmed from OpenAlex. R7: Taner, Levine, Hsiao, Nucl. Technol. 97(1) 27-38, January 1992, doi:10.13182/NT92-A34623, confirmed from the ANS page. **Closed.** |

## 6. Findings raised

| ID | Severity | Summary |
|---|---|---|
| F-0050 | minor | "One to two orders of magnitude faster at equal accuracy" [R20, R40]: R20 says two orders, R40 says one order, and neither states equal accuracy in those words. |
| F-0051 | minor | Section 4 (and C4) say the Krylov and Wielandt gains in R36, R37, R38, R39 (and R43) are measured against unaccelerated power iteration. That is true only of R38 and R39. R37 compares against a standard Wielandt shift, and R36 and R43 give no such baseline. |
| F-0052 | polish | Wording and source-type slips: R36 "ill-conditioned" (the source says "unstable") and C7 cost stated as if from R36; R45 published in Computer Physics Communications 2013; R46 "pcm of reactivity" and "grows in magnitude" are readings; R40 author order to be checked. |
| F-0053 | minor | Part 3: R49 is 17 database plants plus Monticello (comparison only), seven of them European fuel-licensing only, not "18 BWRs". R47 gives no OLMCPR, so the OLMCPR grade line over-attributes. |
| F-0054 | polish | RES-LIT-001 v2 Sec. 5 still says R2 to R4 "describe it as reactivity falling linearly with burnup"; R2's abstract does not. |

Findings F-0055 to F-0059 are not used.

## 7. What I could not do

- I could not read R23 (book), so the adaptive Chebyshev claim stays at record level, as the addendum says.
- I did not rerun the Appendix A timing scripts or `coarse_error.py`. They were not assigned, and F-0040 already routes them to a calculation notebook.
- I did not have `research/benchmarks.md` among my inputs, so I could not confirm the BM-10 side of F-0008.
- All PDF reading went through a text-extraction tool, as in QA-CIT-001. R42 column labels and R49 column headers were reconstructed by the tool from legends and row data. The numbers were internally consistent with the addendum.

## 8. Proposed glossary entries

- **Docketed vendor licensing document:** a report a fuel or reactor vendor submits to the NRC in support of a licensing action and that is filed in ADAMS. The non-proprietary version is public. It is a primary source for design data, but it is not peer reviewed and not an NRC endorsement of each value.
- **Design margin target (MFLCPR):** a vendor's planning goal for how far below the operating limit the core should run (for example, MFLCPR 0.93). It is not a regulatory limit.
