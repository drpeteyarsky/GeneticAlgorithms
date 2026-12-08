---
id: QA-CIT-003
type: review
author_role: qa-reviewer
milestone: M2.5
version: 1
status: draft
owner: team
inputs: [RES-LIT-002 (v2), RES-LIT-001 (v3), RES-BEN-001 (v2), QA-CIT-002, F-0008, F-0050, F-0051, F-0052, F-0053, F-0054]
visible_to: [team-lead, liaison, researcher, architect, test-engineer, qa-reviewer]
---

# QA review QA-CIT-003 of the citation fixes in RES-LIT-002 v2, RES-LIT-001 v3 and BM-10
Verdict: pass

## 0. Summary

- F-0050 to F-0054 are all fixed as suggested. I confirmed and closed each one in its Resolution section.
- The BM-10 side of F-0008 is now confirmed in `research/benchmarks.md` v2. F-0008 stays closed, with a note added.
- The new text in sections 2.4 and 5 of the addendum adds no citation claim without a source.
- I raised no new findings. F-0095 to F-0099 are not used.
- No proposed value changes. 0.22 delta-k and about 8.5 MWt stand as in QA-CIT-002.

## 1. What I checked and how

I worked on 2026-12-01. I compared each finding's suggested fix with the revised text, and I re-fetched the sources where the fix rests on a new fact the Researcher reported:
- R49 (ANP-3224NP Rev. 2, Table 2-1): the Monticello row and the "(X)" marks.
- R40 (core.ac.uk copy): the cover page and the thesis title page.
- R45 (arXiv abstract page and the OpenAlex record for its DOI).

I did not re-fetch R20, R36, R37, R38, R39, R43 or R46. The revised text now quotes them in the words I verified in QA-CIT-002, so I checked the wording against that record. As before, PDFs were read through a text-extraction fetch.

I reran Appendix B (`worth_cpr.py`, v2) with `python3 -I` from a clean scratch folder (Python 3.13.18, standard library only). Its output is identical to the printed output, line for line.

## 2. Findings re-checked

| Finding | Where I checked | Result |
|---|---|---|
| F-0050 | RES-LIT-002 v2 Sec. 1.4 C6 (a), (b); Sec. 4; change note | R20 quoted as two orders of magnitude in execution time. R40 quoted as "can be an order of magnitude more computationally efficient" (abstract re-fetched). "Similar accuracy" is labelled as the Researcher's reading. **Closed.** |
| F-0051 | Sec. 1.4 C3, C4; Sec. 4; Sec. 1.5 grade line | The unaccelerated baseline is given for R38 and R39 only. R37 is against a standard Wielandt shift. R36 and R43 name no baseline. The C4 grade rests on R38 and R39. **Closed.** |
| F-0052 | Sec. 1.4 C4, C6 (e), C7 (b); Secs. 2.1, 2.5; Sec. 6 (R40, R45) | All five points fixed. R40 author order confirmed from the cover page (Henry, Sims), with Sims alone on the thesis title page. R45 DOI confirmed; OpenAlex gives volume 184(11), pages 2478-2488, which the Researcher could not find. I recorded these for an optional later edit. **Closed.** |
| F-0053 | Sec. 3; Sec. 6 (R49); Appendix B | The R49 description matches Table 2-1 (17 plants A to Q; C, G, H, I, J, K and L marked "(X)", Europe, fuel licensing only; Monticello 484 FA, 2004 MWt, 4.1 / 7.3 MWt/FA, "added for comparison purposes only"). Monticello is kept in the statistics, and section 3 says so. The 17-plant sensitivity is printed and reproduces. The OLMCPR grade rests on R30 alone. My finding's "Effect" line was wrong: without Monticello the 0.90 median is 8.56 MWt (8.6, not 8.5), as the Researcher says. **Closed.** |
| F-0054 | RES-LIT-001 v3 Sec. 5, first bullet; change note | The linear-fall statement is attributed to R4 only. R2 and R3 are described as applying the model. **Closed.** |
| F-0008 (BM-10 side) | `research/benchmarks.md` v2, BM-10 row and change note | 1.02959 is attributed to R27 only. R26's own 1.02986 and 1.02975 are given. Grade Weak. This matches RES-LIT-001 v3 Sec. 7.3, and no other line quotes the value. **Confirmed; stays closed.** |

## 3. Spot check: new text in sections 2.4 and 5 of the addendum

- **Section 2.4, "What the sources compute".** This says that R8 and R9 are 2D single-assembly lattices with reflective boundaries and the blade at one corner. That matches what I verified in QA-CIT-002: R8 has white reflective boundaries with the blade in the inter-bundle gap at the upper-left corner; R9 is reflective on all sides with the blade in the wide-wide gap at the north-west corner. The mapping to "every assembly sits next to one blade" is labelled as the Researcher's reading, as it is in RES-LIT-001 section 4.
- **Section 2.4, model facts, mapping and omissions.** These are code facts from the Team Lead (D-0005) and statements labelled as the Researcher's interpretation. They carry no citation. The "insertion" bullet points back to RES-LIT-001 section 4, which says the same.
- **Section 5.** This only restates the D-0005 code facts and their effect. It contains no citation.
- **Result:** no new citation claim without a source.

**Outside the spot-check scope (an observation, not a finding).** In the version 2 note in section 1.5, the model's two-term Chebyshev scheme is called "standard theory, as in R23", with "I saw only the book record". So that claim is labelled at record level, the same treatment QA-CIT-002 accepted for R23. I checked the algebra. The extrapolation g = 2/(2 - beta) maps [0, beta] onto [-rho, rho] with rho = beta/(2 - beta). The weights 1/(1 - rho^2/2) and then 1/(1 - rho^2 w/4) are the usual Chebyshev semi-iterative recurrence for that interval. I see no error.

## 4. What I could not do

- I did not re-fetch sources whose quoted words I had already verified in QA-CIT-002 (see section 1).
- The R49 table was read through text extraction, as before. The Monticello row and the footnotes came back intact, and the values agree with Appendix B.
- I did not rerun Appendix A. It was not assigned, and F-0040 still routes those scripts to a calculation notebook.

## 5. Findings raised

None. F-0095 to F-0099 are not used.
