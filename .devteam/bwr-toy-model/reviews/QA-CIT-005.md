---
id: QA-CIT-005
type: review
author_role: qa-reviewer
milestone: MC-01
version: 1
status: draft
owner: team
inputs: ["RES-LIT-003 (v1)", "DOCS-FRAG-MC01-LIB (v1)", "RES-LIT-001", "RES-LIT-002", "RES-PROV-SRC-001 (v1.1)", "SPEC-COMP-MC01-FUELLIB (sec. 3.9)", F-0410, F-0411, F-0412, F-0413, "QA-CIT-004 (format reference)", "D-0041 (T-MC01-5a)"]
visible_to: [team-lead, liaison, researcher, writer, architect, engineer, qa-reviewer]
---

# QA review QA-CIT-005 of the research addendum RES-LIT-003 and the MC-01 library basis fragment: citation check
Verdict: pass with fixes

## Summary (first person)

- I checked every citation in priority groups 1 to 3 of T-MC01-5a against the source itself, except R1 to R4, R12 and R58. For those I used QA-CIT-004 or the source records. Every cited source exists, is reachable (R53 and R55 were reachable from nrc.gov as text) and is identified correctly.
- I reran Appendices A, B and C of RES-LIT-003 from clean copies of their code. Every printed number reproduces exactly. I also checked the cost rule with an independent SWU implementation, which agrees.
- No rule coefficient in RES-LIT-003 section 9 needs to change. The problems are in what some sources are said to support, and in two grades. I raised six findings, **F-0449 to F-0454** (five minor and one polish, all routed to the Researcher). Two matter most:
  - **F-0449.** R11's "less than 0.5% Δk" (p. iii) is a sum of criticality-validation penalty factors, not a physical residual after gadolinia burnout. Only R55 (PWR) supports the residual.
  - **F-0450.** The 1.03 to 1.05 "BOL design window" is an optimisation filter in LEU+ (5 to 10 wt%) studies. The same body of work also uses 1.05 to 1.15 and about 1.1 (R46). With the rules adopted in F-0411, 19 of the 32 gadolinia types have `k0` below 1.03. The fragment's "places the library inside the published design range" is therefore not true.
- The other findings: R52's "sustain kinf" quote drops "with higher Gd2O3 loading" (F-0451). The 2 wt% lower end rests only on a criticality scoping study, so "Strong" is too high (F-0452). Spec 3.9 check 5 cites R12 and R13, which do not vary the gadolinia loading (F-0453). F-0454 covers small arithmetic and locator slips.

## Spec compliance

The deliverable is the citation basis, so "spec" here means the task's done-when: a verdict for every citation, Appendices A and C reproduced, and a finding for every problem. All three are met (tables below).

**Method.** I worked on 2026-12-08 with web search and a text-extraction web fetch. As in QA-CIT-004, I asked the fetch for verbatim quotes and table contents, and I did not see page images. For each citation I recorded:
- (a) whether it exists and is reachable;
- (b) whether the cited locator says what the text claims;
- (c) whether the grade is fair.

Status key: **Verified**, **Partly verified**, **Misread**, **Not verifiable** (exists, text not read), **Unreachable**.

### Priority group 1: the section 9 rules and the generator inputs

| Ref | Claim in RES-LIT-003 | Locator checked and what I found | Status |
|---|---|---|---|
| R11 NUREG/CR-7194 (ML15097A186) | Heavier loading peaks later and lower; lighter earlier and "significantly higher"; curves "virtually the same" after the peak; peak below ~20 GWd/t; gadolinia lowers initial reactivity | Sec. 2.1, p. 6: all four statements verbatim. R11 defines heavier as "more gadolinium rods with higher gadolinium enrichment". It does not separate rod count from concentration, as RES-LIT-003 says. "Rod count sets the BOL hold-down" is correctly labelled as the Researcher's interpretation. | Verified |
| R11 (rod examples) | 6 rods at 4.2 or 5 wt%, 8 rods at 4 wt% (pp. 12 to 14) | Sec. 2.2, p. 13: verbatim. | Verified |
| R11 (p. iii) | Combined penalty below 0.5% Δk, used for the residual | P. iii: these are penalty factors for *unvalidated* nuclides (criticality code validation), not a residual reactivity. | **Misread** (F-0449) |
| R52 ORNL/TM-2021/2366 | BOL window about 1.03 to 1.05 at about 40% void (p. 19); Gd2O3 4, 6, 8 (sec. 4.1); designers add Gd as e rises | Sec. 5.1, p. 19: "BOC kinf between 1.03 and 1.05" is a feasibility filter. No void is stated there; sec. 2.2 gives 40 to 45% as nominal. The study is LEU+, 5 to 10 wt%. The same section cites "1.05–1.15" for the first cycle. Sec. 4.1: "4, 6, and 8": verified. Authors, date (1 Sept 2022): verified. | Partly verified (F-0450) |
| R52 (pp. 19 to 20) | Higher-enrichment lattices "sustain k-inf" (LR-4.4) | The full sentence is "the higher enrichment lattices with higher Gd2O3 loading sustain kinf". The qualifier was dropped. | **Misread** (F-0451) |
| R53 ORNL/TM-2022/2444 (ML23279A041) | Window 1.03 to 1.05 (p. 7); Gd2O3 4, 6, 8; Gd rises with enrichment (pp. 38 to 39) | P. 7: BOC (not BOL) k-inf target of 1.03 and 1.05, and "4%, 6%, and 8%": verified. Pp. 38 to 39: "gadolinium loading also increases to hold reactivity down early in the cycle": verified. Lattice averages are 4.39 to 7.40 wt% (LEU+). | Verified; context in F-0450 |
| R58 INL/EXT-17-43826 | 2017 unit costs | OSTI 1423891 record, as stated [record]. I did not open Table S-1 itself. | Not verifiable (content); identification accepted |
| R59 EPJ N 7, 26 (2021), Table 2 | $86/kgU, $13/kgU, $125/SWU, BWR UO2 fabrication $400/kgHM (2017 $), from R58 Table S-1 | Table 2: all four values verbatim. Caption: "Fuel cycle costs from table S-1 in 2017 cost basis report". The fragment's "$400/kgU" is the same as $/kgHM for UO2. | Verified |
| R8 OSTI 10129674 | GE11 3.47 wt%, 7 rods (4 at 4.0, 3 at 3.0 wt% Gd2O3); SPC 9x9 3.71 wt%, 9 rods at 3.0; CASMO hot 40/70% void and cold (300 K) k-inf | Tables 1 and 2: SPC 1.06942 / 1.05373 / 1.11977; GE11 1.06681 / 1.04807 / 1.12496. Bundle descriptions and 300 K match. The VIM cold OCR is garbled, as stated. | Verified |
| R46 ORNL/TM-2020/1835 | Gd peaking near 10 GWd/MTU (sec. 2, p. 6); peaks "at consistent burnups" (sec. 3.2, p. 12); MVC and DTC trends (pp. 13 to 14); blade worth falls with enrichment (spectral hardening) | All verbatim. Also on p. 6, not mentioned by RES-LIT-003: the lattices were designed for "kinf at BOC to 1.1" (bears on F-0450). | Verified |
| R50 DOE-HDBK-1019/2-93, Module 3 (NTC copy) | Xenon "about 40 to 50 hours" (p. 40); samarium "approximately 20 days (500 hours)" (p. 46) | Both verbatim, at those printed pages. The copy does not print the handbook number, as RES-LIT-003 says. Identification is accepted from QA-CIT-004. | Verified |
| R51 J. Nucl. Eng. 7(2), 29 (2026) | 12 to 14 Gd rods (Table 1); depletes fully about 13 GWd/MT (Fig. 8); "behave similarly"; no Gd2O3 wt% | Table 1: 14 / 14 / 14 / 12 (SVEA-96, ATRIUM-10, GE-12, an unlabelled GE-12 variant). "...after the gadolinium depletes fully, which occurs around 13 GWd/MT" and "behave similarly": verbatim. The text is inconsistent on GE-8 (12 against 14) and also mentions 13 rods, as the access note says. No wt% given. | Verified |
| R61 ORNL/TM-2024/3350 | 2, 4, 6, 8 wt% Gd2O3 steps (Table 1) | Table 1: "2, 4, 6, 8 wt % Gd" for a 20-rod BWR case at 10 to 20 wt% U-235, raised as needed for keff < 0.94. It is a criticality scoping study, not a design study, and the unit may be Gd rather than Gd2O3. | Partly verified (F-0452) |
| R10 MITNE-194 | Burns "as a cylinder with decreasing radius" (sec. 5.3); no burnout formula | Sec. 5.3.1 ("Options Used"): "gadolinia burns as a cylinder with decreasing radius leading to a depleted outer region". There is no formula, as stated. | Verified (locator 5.3.1, F-0454) |
| R56 INL/JOU-21-61443 | Onion-skin (sec. 2.2, pp. 11 to 12); Gd2O3 up to about 10 wt% because of residual absorption (sec. 3.3.1, p. 21) | P. 12: "...progressively burn out moving from the outside to the innermost volume in an onion-skin fashion." P. 21: content "limited (typically up to [about 10 wt%])", for the residual absorbers in its decay chain. Authors and date (May 2022): verified. | Verified |

### Priority group 2: the basis fragment DOCS-FRAG-MC01-LIB

| Fragment ref | Statement | Finding | Status |
|---|---|---|---|
| [1] R11 sec. 2.1 | Lower fresh k-inf, single peak below ~20 GWd/t, then follows the Gd-free curve; lighter peaks earlier and higher | As group 1. | Verified |
| [1, 3] R11, R55 | Residual "at most about 0.5% Δk in published designs" after burnout | R11 is misread (F-0449). R55 sec. 4, p. 67: "always less (by as much as 0.5%)", increasing with loading. This is for PWRs and holds throughout burnup, not only after it. | Partly verified (F-0449) |
| [2] R56 | Outside-in burning; about 10 wt% upper limit | As group 1. The developers' reading (hold-down from rod count) is correctly flagged as their own. | Verified |
| [4] R51 | 12 to 14 rods in modern 10x10 | As group 1. | Verified |
| [5, 6] R52+R53, R61 | "Design studies use 2 to 8 wt% Gd2O3" | Design studies give 4 to 8 (3 to 8 in R53's summary). Only R61, a criticality scoping study, gives 2. | Partly verified (F-0452) |
| [5] R52+R53 | Fresh lattices have hot k-inf about 1.03 to 1.05; the library sits inside this range | The window is a target and filter in LEU+ optimisation studies, and is not unique (F-0450). "Inside" is false for 19 of 32 types. | **Misread / overstated** (F-0450) |
| [5] R53 | Real designs add gadolinia as enrichment rises | Pp. 38 to 39, verbatim. | Verified |
| [4, 9, 10] R51, R46, R54 | Peaks about 10 to 14 GWd/t near 5 wt% | R46 "near 10 GWd/MTU" (no wt% stated). R51 about 13 (no wt%). R54 base lattice 12 rods at 5% Gd2O3 (slide 6), with the peak region at 13.23 to 14.33 MWd/kgU (slides 9 to 10). "Consistent with" is fair. | Verified (R54 locator, F-0454) |
| [7] R50 | Xenon about 2 days, samarium about 20 days | As group 1. Arithmetic: 4.6 MWt / 0.18 tHM = 25.6 kW/kg, so 2 d = 0.051 GWd/t and 20 d = 0.511 GWd/t, which is < 0.6. | Verified |
| [8] R58 via R59 | Unit costs | As group 1. | Verified |
| [9] R46 | Identification | Authors, number and March 2021 match the source. | Verified |
| [10] R54 | ENUSA, Córdoba, 27 to 30 Oct 2009, not peer reviewed | Matches the slides. | Verified |
| [11] R1 | Linear reactivity model | Record-level, verified in QA-CIT-004. The 0.02 statement is the Researcher's own calculation (Appendix A), reproduced. | Verified (identification) |
| [12] R8 | Fresh cold-minus-hot about 0.05 to 0.06 | Recomputed from Tables 1 and 2: 0.050 to 0.058 at 40% void and 0.053 to 0.061 at 45% (interpolated). | Verified |

### Priority group 3: SPEC-COMP-MC01-FUELLIB 3.9 check 5

| Ref | Use in check 5 | Finding | Status |
|---|---|---|---|
| R11 | Heavier loadings peak later and lower | Verified (sec. 2.1, p. 6). Its "heavier" means more rods *and* higher concentration. At the library's fixed 12 rods, "`k0` falls as Gd rises" comes from the assumed −0.002·w term, not from R11. | Partly verified (F-0453) |
| R12 | "consistent" | R12 varies only the void (QA-CIT-004). It has no loading comparison. | **Misread** (F-0453) |
| R13 | "consistent" | Re-read today. Eight Gd rods of "identical composition"; only the void varies (0, 40, 70%). It has no loading comparison. | **Misread** (F-0453) |
| R1 to R4 | Linear fall in the linear reactivity model | Verified in QA-CIT-004. They support the linear fall only, not the enrichment and Gd trends that check 5 also lists. The sentence attributes them correctly to "the linear fall". | Verified |

### Other references in RES-LIT-003 not in priority groups 1 to 3

I did not re-fetch R57 or R60. They support only stated directions (R57: enrichment delays Gd depletion, PWR; R60: about 0.12 per wt%, cold, flooded, spent fuel), and RES-LIT-003 grades both as indirect or Weak. R54 is checked above.

## Quality and security

- **Grades.** Most grades are fair. RES-LIT-003 labels its own interpretations clearly ("my interpretation", "Assumed, no published source found"), and the fragment keeps those labels. Three grades are too high: the BOL window (F-0450), the residual-penalty size (F-0449) and "Strong" for 2 to 8 wt% (F-0452).
- **Source types.** These are labelled correctly: R54 (vendor slides, not peer reviewed), R55 (PWR), R60 (dated, cold spent-fuel conditions), R59 (secondary carrier of R58) and R50 (training handbook). R61 is described in RES-LIT-003 as a "criticality scoping study", which is correct. The fragment then groups it under "design studies" (F-0452).
- **Context the record leaves out.** R52, R53 and R46 are LEU+ studies (5 to 10 wt%) above the library's 4.2 to 4.9 wt% range. RES-LIT-003 notes this for R61 but not for R52 and R53 (F-0450).
- **Security.** Not applicable. No secrets or code paths are involved.

## House standards (docstrings, voice, terms)

- RES-LIT-003 is in the first person and in plain language. Section 10 defines its terms.
- The fragment follows the Writer note: third person, "the developers".
- The appendix code has no comments on units in places. For example, Appendix B divides by 1.3, which is the enrichment span 4.9 − 3.6 and not k_ref. This is a readability note only. A reader can confuse it with k_ref = 1.30. I raise no finding.

## Notebook audit (reproduced: yes, for Appendices A, B and C of RES-LIT-003)

I extracted the three code blocks unchanged and ran them with `python3 -I` (Python 3.13.18, NumPy 2.5.3).
- **Appendix A:** reproduced line for line:
  - k_U0 = 1.3180 / 1.2555;
  - hold-downs 0.2780 / 0.1855 (0.0348 and 0.0371 per rod);
  - gaps 0.0625 to 0.0775 (0.1042 to 0.1292 per wt%);
  - n = 0.351;
  - chord 0.0287, LSQ slope −0.00891, intercept 1.2972, maximum deviation 0.0208;
  - R8 cold-minus-hot 0.0613 / 0.0581 (GE11) and 0.0530 / 0.0503 (SPC).
- **Appendix B** (not assigned; run because it supports α): 0.0407 to 0.0568 per wt%, matching "0.041 to 0.057".
- **Appendix C:** reproduced line for line:
  - 3.6 wt%: 7.267 / 5.014 / 1746.1 / 0.3143;
  - 4.2 wt%: 8.568 / 6.246 / 2029.0 / 0.3652;
  - 4.5 wt%: 9.219 / 6.871 / 2171.6 / 0.3909;
  - 4.9 wt%: 10.087 / 7.712 / 2362.6 / 0.4253.

  An independent SWU implementation, V(x) = (1 − 2x)·ln((1 − x)/x), which is the same function, gives the same feed and SWU. Derived values:
  - ratio 0.8606 against the model's 0.8462;
  - scale factors 3.56 (A) and 3.50 (B);
  - additive B = 1.249 M$;
  - 1.3·C(3.6)/C(4.2) = 1.119 and 1.3·C(4.9)/C(4.2) = 1.514.

  All match.
- **Rule arithmetic** (my check, not in the appendices):
  - k_U0(3.6) = 1.288 against B's 1.2555 (gap 0.0325): matches.
  - E_bo = 4.8 / 9.6 / 14.4 / 19.2: matches.
  - b(4.9) = 0.0085273, which is 0.00853 and not 0.00852 (F-0454).
  - s = 2.5 gives E_bo(8) = 20.0, which is not "under" 20 (F-0454).
  - `k0` over the library grid with the F-0411 rule set: 1.002 to 1.049 for the Gd types; 19 of 32 are below 1.03 (F-0450).
- I did not audit CALC-017. It is not among my inputs.

## Test coverage

Not applicable to a citation review. Check 5 of 3.9 tests the −0.002·w term rather than a published trend (F-0453). The test should be read with that in mind.

## Load and lean (the load I assumed; lean findings)

Not applicable. This is a research and documentation review with no product code. No lean findings.

## Findings raised

| ID | Severity | Type | Summary |
|---|---|---|---|
| F-0449 | minor | citation | R11 p. iii "< 0.5% Δk" is a sum of validation penalty factors, not a residual after burnout. Cite only R55 (PWR, throughout burnup) and lower the grade. |
| F-0450 | minor | citation | The 1.03 to 1.05 window is an LEU+ optimisation filter, not unique (R52 1.05 to 1.15; R46 about 1.1). The fragment's "inside the published design range" is false for 19 of 32 types. |
| F-0451 | minor | citation | R52 "sustain kinf" quote drops "with higher Gd2O3 loading". It does not support b(e) flattening with enrichment. |
| F-0452 | minor | citation | "Strong" for 2 to 8 wt%: the 2 wt% end rests on R61 alone, a criticality scoping study (possibly wt% Gd). Design studies give 3 or 4 to 8. Grade it Moderate. |
| F-0453 | minor | citation | 3.9 check 5: R12 and R13 do not vary the Gd loading. "`k0` falls with Gd at fixed rods" tests the assumed −0.002·w term, not R11. |
| F-0454 | polish | citation | b(4.9) = 0.00853; "s ≤ 2.5 keeps 8 wt% under 20" gives exactly 20.0; R54 slides 9 to 10; R10 sec. 5.3.1; R53 says BOC. |

F-0455 to F-0458 are unused.

**What I could not do.**
- I did not open R58 Table S-1 itself. I relied on R59, as RES-LIT-003 does.
- I did not re-fetch R1 to R4 or R12. I used QA-CIT-004 for them.
- I did not check R57 or R60, which are outside the priority groups.
- Page and slide numbers come from markers in machine-extracted text, not from page images.
- R11 sec. 3.4 stays unread, as in F-0413. I did not try to obtain it.

**Proposed glossary entry.**
- **Penalty factor (burnup credit):** a margin added in a criticality-safety analysis to cover nuclides whose cross sections lack validation data. It is not a physical change in reactivity.
