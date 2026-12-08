---
id: QA-CIT-001
type: review
author_role: qa-reviewer
milestone: M2.2
version: 1
status: draft
owner: team
inputs: [RES-LIT-001, RES-BEN-001, D-0003]
visible_to: [team-lead, liaison, researcher, architect, test-engineer, qa-reviewer]
---

# QA review QA-CIT-001 of the literature review (RES-LIT-001) and benchmarks (RES-BEN-001): citation check
Verdict: pass with fixes

## 1. What I checked and how

I checked every reference that a section 9 verdict or a benchmark expected value rests on, in the priority order the Team Lead set. For each one I confirmed (a) that the source exists, (b) that it is identified correctly (authors, title, number, date), and (c) that it says what the review claims, including the value, units, table and condition (hot or cold, void fraction).

I worked on 2026-12-01 with the web search and web fetch tools. Direct PDF download (`curl`) was refused by the network proxy, so I read every PDF through the text-extraction fetch, the same limit the Researcher reports. I asked targeted questions of each document (for example, "reproduce Table 3") and checked the numbers that came back against the review. I recomputed derived numbers (blade worths from R9's eigenvalues, R10's worth) by hand.

I also reran the Appendix scripts of `benchmarks.md` from a clean scratch folder (`python3 -I`, numpy and scipy). They are not citations, but the benchmark expected values rest on them, so I checked them too (section 4).

**Status key.**
- **Verified:** I read the cited part and it says what the review claims.
- **Partly verified:** the source exists and the main claim holds, but part of the claim (a value, a range end, a page) could not be confirmed or is slightly off.
- **Not verifiable:** the source exists but its text is not available to me (record only, paper copy, paywall), so the claim cannot be checked.
- **Misread:** the source exists but says something different from the claim.

## 2. Status of each reference

### 2.1 Priority 1: control blade worth (R8, R9, R10), behind F-0001 and BM-11

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R8 Pallotta and Blomquist | Yes. OSTI 10129674 record: ANL/RA/CP--81715, CONF-940407--11, DE94007633; ComEd and ANL. Authors appear on the paper itself, not the record. | Full text, Tables 1 to 3. Hot = fuel 1000 K, coolant 560 K; cold = 300 K, unvoided. Table 3 worths (CASMO / VIM): GE 0% 0.1870 / 0.1886; 40% 0.2153 / 0.2183; 70% 0.2408 / 0.2426; cold 0.1493 / 0.1515. SPC 0% 0.1924 / 0.1934; 40% 0.2221 / 0.2221; 70% 0.2505 / 0.2505; cold 0.1511 / 0.1520. Tables 1 and 2 uncontrolled k-inf match BM-12 exactly. | **Verified** (all values, units and conditions in section 4, BM-11 and BM-12) |
| R9 Lawing, Palmtag, Asgari | Yes. ORNL/TM-2020/1792, 30 Sept 2021. | Tables 22 to 25, Serpent k. Moderator 600 K, fuel 900 K, 1040 psia, assembly pitch 15.24 cm. I recomputed uncontrolled minus controlled: PB 0.224 / 0.266 / 0.321; GE-9 0.242 / 0.272 / 0.306; GE-14 0.172 / 0.186 / 0.199; GE-14 VR 0.199 / 0.215 / 0.229. No cold 2D lattice case (only a 3D cold zero-power bundle). | **Partly verified.** All numbers match. The first lattice is "Peach Bottom Lattice Type 6", an **8x8** bundle from Peach Bottom 2 cycle 2, not "Peach Bottom 7x7" (F-0007). |
| R10 Morales, Lanning, Pilat | Yes. MITNE-194, Jan 1977. | Section 6.2.3: k = 1.10305 unrodded, 0.8043 with an equivalent control slab, slab worth 0.3367, corrected by a factor 0.920 to 0.3099. The numbers fit rho = 1/k_in - 1/k_out, so 0.3099 is a **reactivity** (delta-k/k), not a delta-k. The bundle is Vermont Yankee 8D219, 40% void, PDQ diffusion with hot dimensions. | **Misread** (F-0006). The value is in different units from R8 and R9 and lies outside the "0.19 to 0.27" range it is cited for. |

**Effect on F-0001.** The hot-worth verdict ("Does not support (low)") stands on R8 and R9 alone. They are independent (ComEd/ANL in 1994; NCSU/ORNL in 2021) and both verified, so the Strong grade still holds. R10 should be dropped from that row or quoted correctly.

### 2.2 Priority 2: linear reactivity model (R1 to R4)

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R1 Driscoll, Downar, Pilat | Yes. TAMU catalogue: ANS, La Grange Park, 1990, ISBN 0894480359, xvi + 233 pp. plus disk. | Catalogue record only; no contents note. | **Not verifiable** for content (record only, as the review says). Identification correct. |
| R2 Driscoll, MIT-EL 82-032 / MITNE-252, 1982 | Yes. DSpace 1721.1/89572. | Abstract names "the linear reactivity method" as a set of algorithms for evaluating core design changes. It does **not** say reactivity falls linearly with burnup. PWR study. | **Partly verified.** Exists and uses the LRM; does not by itself state the linear-fall claim. |
| R3 Loh, Driscoll, Lanning, MIT-EL 82-014 / MITNE-250, 1982 | Yes. DSpace 1721.1/60592. | Abstract: methodology based on the "linear reactivity model of core behavior"; burnable poison with low-leakage loading; mentions "anticipated residual poison reactivity penalty". PWR study. | **Verified** (abstract level) |
| R4 Sauer, Driscoll, MITNE-266, March 1985 | Yes. DSpace 1721.1/89680. | Abstract: coarse-mesh nodal model in one-and-one-half-group diffusion theory coupled with "the linear reactivity versus burnup model (LRM)"; code LRM-NODAL. PWR study. | **Verified** (abstract level) |

**Grade check.** All four come from one research group, all are PWR-focused, R1 was seen as a record only and R2 to R4 as abstracts only. The review's own key defines Strong as "several independent sources". These are not independent. The model is also linear in k-inf, while the LRM is linear in reactivity, a gap the review itself notes in sections 5 and 10. See F-0009.

### 2.3 Priority 3: gadolinia k-inf shape and break point (R11 to R13), behind BM-13

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R11 Marshall et al., NUREG/CR-7194 | Yes. Also ORNL/TM-2014/240; published April 2015. Authors match. | Section 2.1: "Peak reactivity typically occurs at burnups less than ~20 GWd/MTU"; lighter Gd loading peaks earlier and higher, heavier later and lower. Figure 2.2: hot full power k-inf vs burnup, 0 to 20 GWd/MTU, axis about 1.15 to 1.45; void not stated on the figure. | **Verified** |
| R12 Okuno, Naito, Suyama, NEA/NSC/DOC(2002)2 | Yes. JAERI-Research 2002-001, Feb 2002. | 8x8 assembly with Gd rods, 15.24 cm cell, uniform 0, 40, 70% void during burnup. Section 4.3: higher void "somewhat depressed" the initial k-inf and "retarded" the change with burnup. Numerical tables not readable (as the review says). | **Verified** |
| R13 Koszuk, PAA Bulletin 4(138)/2025 | Yes. Ł. Koszuk, Warsaw University of Technology. | Peak k-inf about 1.250, 1.216, 1.177 at 0, 40, 70% void; peak below 20 GWd/MTU and shifts to higher burnup with more void. Peer review not stated. | **Verified.** The review's "weak" label for this source is right. |

### 2.4 Priority 4: two-group constants and the IAEA benchmark (R15, R25 to R27), behind section 3 and BM-10

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R15 Worley and Henry, COO-2262-10 / MITNE-210, Sept 1977 | Yes. | Table 2.1 (p. 29) and Table 3.4: Assembly A EGDC D1 = 1.4093, D2 = 0.38073; Assembly B D1 = 1.4416, D2 = 0.39246. Table 3.1 (p. 55), titled "material albedoes": Assembly A a11 = 0.87582, a22 = 0.39796. No units printed. Eight cm water reflector (Fig. 4.1, p. 86); "quarter-core symmetry" (Sec. 4.1, p. 83). | **Partly verified.** The upper ends of the review's D ranges are confirmed. I could not confirm the lower ends (D1 = 1.388, D2 = 0.380, B's D1 = 1.442 and D2 = 0.375). Table 3.4 is on p. 77 in my extract, not p. 78 (F-0012). |
| R25 ANL-7416 Supplement 2, problem 11-A2 | Exists by repeated reference. The 11-A2 header (reproduced in R26) gives "Identification: 11-A2", "Two-dimensional LWR Problem, also 2D IAEA Benchmark Problem", accepted June 1977. Supplement 3 (OSTI 6926543) is "paper copy only"; no electronic full text. | Could not read the problem book. | **Not verifiable** (primary), as the review says. |
| R26 FeenoX examples (Theler) | Yes. | Cross sections match BM-10 exactly (fuel 1 / fuel 2 / fuel 2 + rod Sigma_a2 = 0.080 / 0.085 / 0.130; reflector D1 = 2.0, D2 = 0.3, Sigma_12 = 0.04, Sigma_a2 = 0.010). Bg^2 = 0.8E-4. Outer boundary `vacuum=0.4692`. The page does **not** quote 1.02959. It reports its own k = 1.02986 (quarter) and 1.02975 (eighth). | **Partly verified / misread for the eigenvalue.** The data cross-check holds. The claim in section 7.3 that 1.02959 was confirmed from R26 is wrong (F-0008). |
| R27 MP-OFELIA tutorial | Yes. | Gives k_eff = 1.02959 as the "Argonne" reference, with no formal citation. Data match. | **Verified** as a lead. It is software documentation, not a citable reference. |

I searched for a primary or peer-reviewed statement of 1.02959. One peer-reviewed-style paper (arXiv 2411.15693) uses its own value 1.0296 and confirms the 0.4692 coefficient. I found no readable primary. BM-10 already says "treat the last digit as uncertain" and does not apply to the one-group model, so the effect is small. But the section 7.3 grade for this value should be Weak, not Moderate (F-0008).

### 2.5 Priority 5: bundle power and shutdown margin (R30 to R32), behind BM-14 and BM-15

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R30 NRC GE Systems Technology Manual Ch. 1.8, Rev. 09/11 | Yes. | Table 1.8-1 (pp. 1.8-19 to 1.8-20): BWR/3, /4, /5, /6 at 2527, 3293, 3323, 3579 MWt; 724, 764, 764, 748 assemblies; bundle power 3.49, 4.31, 4.35, 4.78 MWt; peaking 3.0, 2.6, 2.51, 2.21. MCPR safety limit about 1.07; operating 1.2 to 1.5, about 1.44 for GE-14/GNF (p. 1.8-9). LHGR 13.4 and 14.4 kW/ft. The ring-average radial power (maximum 1.251, ring 2) is in **Figure 1.8-18**, not 1.8-19. | **Partly verified.** All values correct; one figure number is wrong (F-0012). |
| R31 NUREG-1433 Rev. 5, Vol. 2 Bases, Sept 2021 | Yes. | Bases B 3.1.1: the SDM limit is "as specified in the COLR"; "additional margin (0.10% k/k) must be added" when SDM relies solely on a calculated highest-worth rod. The extract that reached me did not contain the definition sentence itself; R32 supplies it. | **Verified** |
| R32 Oyster Creek TS, ML20070A023 | Yes. | Definition 1.45: highest-worth rod fully withdrawn, all other operable rods inserted, 68 F, xenon-free. Section 3.2.A.1: 0.38% delta-k/k (rod found by analysis) or 0.28% (found by test). | **Verified** |

### 2.6 Priority 6: Haling (R5 to R7), behind the Haling row

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R5 Haling, conf-360-6 | Yes. Stanford SearchWorks: ANS topical meeting, San Francisco, 26 to 27 Sept 1963; imprint 1964; GE; OSTI 4106975. | Summary: operating method keeping the power peaking factor minimal through the cycle; used in design and to set control rod patterns; should raise power density in Big Rock Point. | **Verified** (record level, as stated) |
| R6 Trans. ANS 70, CONF-940602 | Yes. OSTI 76089. Authors not on the record. | Abstract: constant power distribution; close cycle-length estimate; "a powerful tool" for PWR reloads; cites a recent article finding "the Haling Principle is not consistent with maximizing the thermal margin of a boiling water reactor". | **Verified.** Year 1994 is inferred from the conference number, not printed on the record. |
| R7 Nucl. Technol. 97(1) | Yes. OSTI 5860693; Penn State and ComEd. Authors and year not on the record. | Abstract: step 1 builds exposure-dependent Haling profiles; step 2 finds BWR control rod patterns that follow them; code OCTOPUS with SIMULATE-E. | **Verified** for content; identification incomplete (no authors or year) (F-0012). |

### 2.7 Priority 7: CMFD sources (R18 to R20), behind F-0003

| Ref | Exists / identified | What I checked | Status |
|---|---|---|---|
| R18 Smith 1983 | The citation appears exactly as given ("K. S. Smith, 'Nodal Method Storage Reduction by Nonlinear Iteration,' Trans. Am. Nucl. Soc., 44, 265 (1983)") in R19's reference list. The paper itself is not online. | Content not read. | **Partly verified** (identification confirmed through a secondary reference list; content not verifiable) |
| R19 Sutton, KAPL-4708, Feb 1989 | Yes. Also DOE/TIC-4500-R74. | Uses "the usual mesh-centered finite difference expression" giving "the standard seven point equations"; "the coupling coefficients ... are periodically recomputed using the NEM". | **Verified** |
| R20 Zerkle, MIT PhD thesis, 1992 | Yes. | "we may use the CMFD method as the computational engine of our nodal method"; cites Smith [S3]. | **Verified** |

The section 7.1 conclusion (CMFD in the literature usually means the nonlinear, corrected method), and so F-0003, is well founded. The Strong grade holds.

### 2.8 Spot checks of the remaining references

| Ref | Status | Note |
|---|---|---|
| R16 OECD/NEA Peach Bottom TT benchmark, NEA/NSC/DOC(2001)1 | **Verified** | 764 assemblies plus 124 reflector assemblies; 15.24 cm radial cells; reflector constants from lattice calculations including the next fuel region; rodded and unrodded libraries. Authors match. |
| R17 NUREG/CR-7164 | **Partly verified** | Branches 738, 457, 247, 106 kg/m^3 for 0, 40, 70, 90% void at 7 MPa confirmed; 1000 kg/m^3 cold branch confirmed. 293 K appears only in an ambiguous table row. No D or Sigma_a tabulated, as the review says. |
| R21 Ferguson and Derstine, NSE 64(2) 593-604, 1977, doi 10.13182/NSE77-5 | **Verified** | Chebyshev variant on outer iterations; optimised block SOR inner. |
| R22 DIF3D, ANL-82-64 | **Verified** | Same Chebyshev variant and block SOR named in the abstract. Authors not on the record. |
| R23 Hageman and Young; R24 Wachspress; R33 Duderstadt and Hamilton; R34 Stacey 3rd ed. | **Verified** (existence and identification) | Standard texts. Stacey 3rd ed., Wiley-VCH 2018, ISBN 978-3-527-41366-9 confirmed. Content cited for method only, which is appropriate. |
| R28 Kiguchi and Kawai, Nucl. Technol. 27(3) 315-326, 1975 | **Verified** | Adjustable parameters of FLARE fitted to TIP data; mean error 0.053 normalised at rated power, 0.047 after a k-inf correction. |
| R29 FLARE, ANL/NESC-167 | **Partly verified** | The record exists and describes FLARE as an inexpensive method for core reactivity and power distribution. It does not by itself show one node per assembly or fitted constants; those claims rest on R28. |

## 3. Section 9 grades: do they follow from the evidence?

| Row | Current | My finding | Should change? |
|---|---|---|---|
| One-group 2D, one node per assembly | Roughly supports, Moderate | R4 (1.5-group, PWR) and R28 verified; R29 record thin. | No |
| Assembly pitch 15.24 cm | Supports, Strong | R16, R9 and also R12 confirm. | No |
| Quarter core with mirror symmetry | Supports, Moderate | R15 confirmed. | No |
| Albedo 0.85; hot and cold D and Sigma_a | Does not support / Roughly supports, Weak | Consistent with the evidence. | No |
| nu-Sigma_f = k-inf x Sigma_a | Supports, Strong | Definition. | No |
| Blade worth -0.16, cold | Supports, Moderate | R8 gives 0.149 to 0.152. 0.16 is 5 to 7% above that range, and both lattices are BOL with gadolinia. By the review's key, "Supports" means the same value. | **Yes:** "Roughly supports" (F-0011) |
| Blade worth -0.16, hot about 45% void | Does not support (low), Strong | R8 and R9 verified and independent. R10 misread. | Verdict and grade stand; **drop or correct R10** in the basis (F-0006) |
| Worth linear in insertion fraction | Does not support, Weak | No source found; nothing to check. | No |
| Unpoisoned k-inf falls linearly | Supports, Strong | One research group, PWR, record and abstracts only; LRM is linear in reactivity, not k-inf. | **Yes:** "Roughly supports", Moderate (F-0009) |
| Gadolinia: linear rise, then linear fall | Roughly supports, Moderate | R11 Figure 2.2 and R12 confirm a single peak then near-linear fall. | No |
| Gadolinia break point 10 to 15 GWd/t | Supports, Moderate | R11 confirms "less than ~20 GWd/MTU". 10 to 15 sits inside that bound; no source gives 10 to 15 for a specific loading. | Optional: "Roughly supports" would match the key better (F-0011) |
| Curves at about 45% void | Supports, Moderate | Only R10 depletes at constant 40%. R8 and R9 are BOL lattice calculations, not depletions. R12 depletes at 0, 40 and 70% equally. R17 uses 0, 40 and 70% as history branches. | **Yes:** "Roughly supports", Weak (F-0010) |
| Cycle length from LRM with k-eff target | Supports, Strong | Same single-group basis as the linear-fall row. | **Yes:** grade Moderate (F-0009) |
| Haling target for rod patterns | Supports, Moderate | R5, R6, R7 verified at record or abstract level. | No |
| Peak bundle power 9.0 MWt | Roughly supports, Moderate | R30 values verified. Figure number wrong only. | No |
| Cold SDM, highest-worth rod stuck out | Supports, Strong | R31 and R32 verified. | No |

Outside section 9, I recommend two more grade changes:
- Section 7.3: the IAEA reference value should be graded **Weak**, not Moderate (one non-peer-reviewed secondary page, R27) (F-0008).
- Section 7.1: the CMFD Strong grade stands.

## 4. Benchmark expected values

| BM | Citation basis | Status |
|---|---|---|
| BM-01 to BM-09 | Theory (R33, R34, R21, R23) plus the Researcher's scripts | **Verified by recomputation.** I reran the Appendix scripts. Every number reproduced to the digits given: BM-02 1.077260 and B = 1.027358E-2; BM-03 1.082877; BM-04 1.092897 and 1.094803; BM-05 1.066070, 1.075703, 1.091134, 1.093713; BM-06 FD sequence; BM-07 1.115571, 0.47932, 0.06842 and the FD sequence 1.116360 to 1.115574; BM-08 shapes, 1.7250, 0.25889, 1.7887; BM-09 B2 values and dominance ratios 0.9170 and 0.9377; 1D values 1.088511 and 1.091371. I also checked by hand the partial-current derivation of gamma = (1 - beta) / (2 (1 + beta)); it is correct. |
| BM-10 | R25 (not readable), R26, R27 | Data verified; k = 1.02959 rests on R27 only (F-0008). |
| BM-11 | R8 Table 3; R9 Tables 22 to 25 | **Verified.** All ranges reproduce. |
| BM-12 | R8 Tables 1 and 2 | **Verified.** (My extract shows OCR errors in R8 Table 1 at "0.30322" and "1.1i868"; the review's readings 0.80322 and 1.11868 are the right ones and fit the printed differences.) |
| BM-13 | R11 Sec. 2.1; R13 | **Verified** |
| BM-14 | R31 B 3.1.1; R32 Def. 1.45, 3.2.A.1 | **Verified** |
| BM-15 | R30 Table 1.8-1 | **Verified.** 9.0 / 4.31 = 2.09 is correct. |

## 5. Findings raised

| ID | Severity | Summary |
|---|---|---|
| F-0006 | minor | R10 blade worth 0.3099 is a reactivity, not a delta-k, and is outside the range it is cited for. |
| F-0007 | minor | R9 "Peach Bottom 7x7" is the Peach Bottom Type 6 8x8 lattice. |
| F-0008 | minor | 1.02959 is not in R26; it rests on R27 alone; grade should be Weak. |
| F-0009 | minor | LRM rows graded Strong on one group's PWR work seen as record and abstracts; model is linear in k-inf, not reactivity. |
| F-0010 | minor | "40% void is the usual reference depletion condition" is not supported by R8, R9, R12 or R17 as cited. |
| F-0011 | polish | Cold blade worth (and Gd break point) labelled "Supports" when the value only lies near or within a bound. |
| F-0012 | polish | Locator and identification slips: R30 figure number, R15 page, R7 and R6 authors and year. |

None of these is a blocker. No section 9 verdict flips between "supports" and "does not support". F-0001 and F-0003 stand on verified sources.

## 6. What I could not do

- I could not read R1, R18, R23, R24, R25, R33 or R34 in full text. For these I confirmed only existence and identification.
- I could not confirm the lower ends of the R15 D ranges. The table layout in the extract is garbled, as the Researcher also reports.
- All PDF reading went through a text-extraction tool that summarises. I asked for verbatim tables and quotes, and the returned numbers were internally consistent (for example, R8 differences match R8 values). But I did not see page images.

## 7. Proposed glossary entry

- **Reactivity (rho):** rho = (k - 1) / k = 1 - 1/k. A control rod "reactivity worth" is a change in rho (delta-k/k), not a change in k. The two differ when k is far from 1, as with a rodded lattice.
