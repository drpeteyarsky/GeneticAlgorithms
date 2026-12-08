---
id: RES-REV-M4.7-001-ADD-01
type: review
author_role: researcher
milestone: M4.7
version: 1
status: in-review
owner: team
inputs: ["D-0021 (Researcher task: Part 5.2 wording check)", "DOCS-FRAG-M4.7-provenance-and-rationale (v4: Part 5.2; Checks for the Researcher, v4 note)", "RES-LIT-002 (v4.3: sections 1.2, 1.4, 4; Appendix A, coarse_error.py and its output)", "RES-LIT-001 (v3.1: sections 7, 10)"]
visible_to: [team-lead, writer, researcher, architect, qa-reviewer, liaison]
---

# RES-REV-M4.7-001, addendum 01: Part 5.2, "test cores like the model's"

This addendum belongs to my review note RES-REV-M4.7-001. It answers one question from the Writer's v4 note (D-0020) and the Team Lead's D-0021 task: does the Part 5.2 sentence claim no more than its source?

The sentence under review (fragment v4, Part 5.2, second bullet under "Why nodal and CMFD methods were not adopted"):

> "On test cores like the model's, one node per assembly in finite differences differs from the fine-mesh answer by about 200 to 400 pcm in k-eff and up to about 8% in node power (RES-LIT-002 sec. 1.2). A nodal method would move the model's numbers by about that much, far beyond the decision #9 allowance."

## 1. Result

**The sentence overclaims. I give corrected wording in section 4.** The numbers are copied correctly, but the sentence leaves out two conditions that the source puts on them. The Writer's suggested alternative, "published two-group test cores", would be wrong: the test cores are neither published nor two-group.

## 2. What RES-LIT-002 sec. 1.2 actually holds

I re-read sec. 1.2, the `coarse_error.py` script and its printed output (Appendix A).

| Point | What the source says | Where |
|---|---|---|
| Who produced the numbers | My own estimate, not a published result. The section labels it "*My estimate*", and the grade is **Weak** ("my calculation on a square test core; literature agrees qualitatively"). | Sec. 1.2, "My estimate" and "Grade" |
| Published evidence | Only qualitative: finite differences at assembly mesh need many more unknowns than nodal methods for the same accuracy (R40), nodal power errors are about 1% at assembly-size nodes (R41), and nodal accuracy is "much higher" (R20). I could not read a published table of the finite-difference error at one node per assembly. | Sec. 1.2, "Literature" |
| The test core | An 8 x 8 square quarter core (64 nodes), one energy group, the model's hot constants (D = 1.3 cm, Σa = 0.013 /cm, 15.24 cm assemblies), mirror on two sides and albedo 0.85 on the outer two. k-inf is flat inside each assembly. | Appendix A, `coarse_error.py` docstring and constants |
| The reference ("fine-mesh answer") | Richardson extrapolation of 4 x 4 and 8 x 8 sub-nodes per assembly. | Appendix A |
| Which loadings give 200 to 400 pcm | Only strongly mixed loadings: a 1.20 / 1.00 checkerboard (+217 pcm, max node power error 2.9%) and three random loadings, k-inf 0.95 to 1.25 with 15% of assemblies rodded (+295 to +398 pcm, max 5.8% to 7.6%). | Sec. 1.2 table; Appendix A output |
| A uniform loading | +6 pcm, max node power error 0.17%. | Same |
| Sign | One node per assembly is **high** in k-eff in every case. | Same |
| What follows for nodal methods | "Any candidate that changes the discretisation ... will change k-eff by hundreds of pcm and node powers by several percent on GA loadings." Marked as my interpretation. | Sec. 1.2, "What I conclude"; sec. 4, third bullet |

## 3. Where the sentence goes beyond the source

1. **It reads as a published result.** "On test cores like the model's ... differs from the fine-mesh answer by ..." states the figures as established fact. They are one researcher's calculation, graded Weak. Part 5.1 states its evidence strength; this sentence does not.
2. **"Test cores like the model's" is fair only in part.** It is fair on the physics: one group, the model's own hot constants and boundary albedo, and a size close to the 240-assembly quarter core (64 against 60 nodes). It is not fair on the shape: the test core is square, not the model's core outline, and only hot constants were used. "Small square test cores with the model's one-group hot constants" is accurate.
3. **It drops the loading condition, and this is the main overclaim.** The 200 to 400 pcm and 8% figures hold only for strongly mixed loadings. On a uniform loading the same test gave about 6 pcm. As written, the sentence suggests the error is that large for the model in general. It also sits awkwardly beside the model's own measured error (about 81 pcm on a two-zone test core, under 7 pcm on uniform ones, per the Writer's note on CALC-006 and the M4.2 fragment). With the condition stated, the two sets of figures agree: small on uniform cores, larger as the loading gets more mixed. I have not seen CALC-006 or the M4.2 fragment, so I have not checked those figures. My own 6 pcm uniform result is consistent with "under 7 pcm", and RES-LIT-001 sec. 10 records about 80 pcm for my two-zone slab test (BM-07).
4. **The second sentence inherits the same gap.** "A nodal method would move the model's numbers by about that much" is my interpretation in the source, and it holds for mixed loadings. It is still enough for the conclusion: decision #9 must hold on every regression loading and every difficult loading, so a change of hundreds of pcm on mixed loadings rules a nodal method out, even though the change on a uniform core would be small.

The figures themselves are copied correctly. "About 200 to 400 pcm" covers 217 to 398 pcm, and "up to about 8%" covers a maximum of 7.6%. The citation (RES-LIT-002 sec. 1.2) points to the right place.

## 4. Corrected wording for the Writer

Replace the second bullet under "Why nodal and CMFD methods were not adopted" with:

> - Both change the discretisation, so they change the answers. Published studies agree that finite differences with one node per assembly are much less accurate than nodal methods (R20, R40, R41), but the developers found no published table of the error's size. They estimated it themselves on a small square test core with the model's one-group hot constants and edge albedo (RES-LIT-002 sec. 1.2; an estimate, with weak evidence). On strongly mixed loadings (a checkerboard, and random loadings with some rodded assemblies), one node per assembly gave a k-eff about 200 to 400 pcm higher than a fine-mesh answer, and node powers up to about 8% off. On a uniform loading the difference was only about 6 pcm. A nodal method comes much closer to the fine-mesh answer, so on mixed loadings it would move the model's numbers by about that much: far beyond the decision #9 allowance, which every loading must meet.

Notes on this wording:
- R20, R40 and R41 are already in the 5.4 reference list, so no new reference is needed.
- "Weak" is the grade term the manual's provenance table defines ("Evidence grade"). If the Writer prefers a parallel to Part 5.1, a separate line works too: "**Strength of the evidence.** Strong that nodal methods are much more accurate than finite differences at one node per assembly (R20, R40, R41, R42). Weak for the size of the error (the developers' own estimate on one square test core)." These are the grades RES-LIT-002 sec. 1.2 gives.
- Do not use "published two-group test cores". It would misstate the source.
- If the Writer wants a pointer to the model's own measured error, add: "The model's own coarse-mesh error on its test cores is stated in 'Known limits'." (or the section that carries the M4.2 fragment). I have not checked where that text lands in the manual.

## 5. Proposed glossary entry

| Term | Definition (plain language) | Example |
|---|---|---|
| Fine-mesh answer | The result of the same diffusion problem solved with each assembly split into many small nodes, used as the accurate reference when measuring the error of one node per assembly. | 8 x 8 sub-nodes per assembly, extrapolated. |

## 6. Findings

None raised. The correction is within the Writer's task (T-M4.7-6/7 wording) and needs no change to customer-owned material. F-0295 is unused.
