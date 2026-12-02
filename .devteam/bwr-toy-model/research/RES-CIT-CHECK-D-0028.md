---
id: RES-CIT-CHECK-D-0028
type: review
author_role: researcher
milestone: M5
version: 1
status: in-review
owner: team
inputs: ["D-0028", "docs/bwr-toy/manual/bwr-toy-manual.md (Appendix E.3, E.4; Appendix G.2, G.4, G.5)", "RES-LIT-001 (v3.2: sections 3, 7.1, 9, 12)", "RES-PROV-SRC-001 (v1.1: rows 1 to 3)", "RES-LIT-002 (v4.4: section 1.4, C6 and C7; section 6)"]
visible_to: [team-lead, writer, researcher, liaison, qa-reviewer]
---

# Note to the Writer: two citation checks in the voiced manual (D-0028)

I checked two citations in the manual against the research records. One stands as written. The other needs a small correction.

## 1. E.4, "D" bullet: "(R15, R25; Section E.3)"

**Sentence.** "The hot value of 1.3 cm lies between the published thermal D2 (about 0.4 cm) and fast D1 (about 1.4 to 1.5 cm), close to D1, which is expected when most leakage is by fast neutrons. The cold value of 1.1 cm is in the same range (R15, R25; Section E.3)."

**Verdict: confirmed.** The citation stands.

**Basis.**
- RES-LIT-001 section 3 gives the published two-group values. R15 gives D1 = 1.388 to 1.447 and D2 = 0.375 to 0.392 (Tables 2.1 and 3.4). R25 gives D1 = 1.5 cm and D2 = 0.4 cm. So "about 0.4 cm" and "about 1.4 to 1.5 cm" are right, and both sources are needed for the ranges. Section E.3 of the manual repeats these values correctly.
- RES-LIT-001 section 3 and section 9, and RES-PROV-SRC-001 rows 1 and 3, cite R15 and R25 for both the hot value (1.3 cm) and the cold value (1.1 cm). They place both between D2 and D1.

**One optional wording change.** The clause "which is expected when most leakage is by fast neutrons" is my reasoning in RES-LIT-001 section 3 ("what one expects"). R15 and R25 do not say it. The citation at the end of the bullet could be read as covering it. If you want to keep the sources apart from the reasoning, you could write: "...close to D1. On the developers' reading, that is expected when most leakage is by fast neutrons. The cold value of 1.1 cm is in the same range (R15, R25; Section E.3)." This is not required. The bullet's grade (Weak, in "Strength of the evidence") already treats the comparison as indirect.

## 2. G.2, third bullet: "(the developers' reading of R18, R19 and R36)"

**Sentence.** "Nodal and CMFD coupling depend on each loading's flux, so each loading would need its own matrix (the developers' reading of R18, R19 and R36)."

**Verdict: corrected.** Drop R18.

**Corrected citation:** "(the developers' reading of R19 and R36)".

**Basis.**
- **R18 was never read.** RES-LIT-001 section 12 lists R18 as "not read; citation confirmed from the reference list of R19". Section 7.1 cites it only as the paper that introduced CMFD, through R19. A "reading" of R18 cannot be claimed. R18 is still cited correctly in the bullet before ("A CMFD-accelerated nodal method..."), so it stays in G.4.
- **R19 supports the CMFD part.** RES-LIT-001 section 7.1: Sutton [R19] describes CMFD coupling coefficients that are recomputed from a nodal expansion method, so that the CMFD solution matches it. Coupling that is recomputed from the solution depends on the flux.
- **R36 supports the CMFD part.** RES-LIT-002 section 1.4, C7(b): PARCS updates the coupling corrections with nodal two-node problems at a chosen outer-iteration interval [R36, Secs. 1 and 4.2].
- **The rest is the developers' inference, not the sources' words.** For nodal methods, RES-LIT-002 section 1.4, C6(c), marks the flux-dependent coupling as my interpretation, with no source. For CMFD, C7(c) draws the conclusion that each loading has its own matrix, so the shared inverse is lost. No source states this for a batch of loadings. The phrase "the developers' reading of" already says this, so it should stay.

**Where the record is.** RES-PROV-SRC-001 does not cover this sentence. Its basis is RES-LIT-002 section 1.4 (C6 and C7) and RES-LIT-001 section 7.1. The G.5 provenance table already lists RES-LIT-002 sections 1.4 and 1.5 for G.2, so no change to G.5 is needed.
