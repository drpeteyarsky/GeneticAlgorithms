---
id: RCR-002
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [RCR-001, QA-RERUN-CALC-005, RES-LIT-002 (v3), CALC-005 (v2), CALC-011 (v1), SPEC-TECH-001 (v4, section 11), F-0101, F-0145, F-0146, F-0154, F-0156, F-0157]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner, researcher]
---

# QA review RCR-002 of the timing-precision findings (root-cause review)
Verdict: pass with fixes

"Pass with fixes" here means: RCR-001's seven recommendations still hold, but three of them need a wider scope (section 4), and I raise one new finding (F-0164). I did reading only. I ran nothing.

## 1. Scope
Since RCR-001, four findings have dealt with how precise our timing numbers are:
- **F-0101** (reopened): RES-LIT-002 v3 says "good to about +/- 40%". Two recorded runs do not support it.
- **F-0145**: the warm-start time ratio at n = 196 is reversed in two quiet runs.
- **F-0146**: CALC-005 tests a factor 1.3, but RES-LIT-002 states +/- 40%. Neither document defines the band.
- **F-0157**: in CALC-011's A/A run, the band is too wide for the band tests to resolve 5%.

Two related findings, F-0154 and F-0156, are also in scope.

**Terms.**
- *Timing ratio*: a method's time divided by a baseline time from the same run.
- *Repeat spread*: how much a timed number moves between repeats. It is stated as a defined statistic, for example IQR / median.
- *RSE*: the relative standard error of a median, ≈ 0.93 × (IQR / median) / √n (SPEC-TECH-001 11.6).
- *δ*: the A/A band half-width, max(1 − Q1, Q3 − 1) of the pair ratios (SPEC-TECH-001 11.1 rule 2a).
- *Resolving power*: the smallest effect a measurement can tell apart from no effect. For a median it is 2 × RSE. For a band test it is δ.

## 2. Causes

### Cause A: precision figures were written before any repeat spread was measured
**Explains:** F-0101, F-0145, F-0146, and F-0164 (new).

- RES-LIT-002's times come from one run. Each time is the best of 3 calls (CALC-005 Method step 2), and no spread was recorded. The thread count was not recorded either.
- The "+/- 40%" caveat in v3 came from two *unrecorded* development runs, mentioned in passing in F-0101. It then went into three sections as a stated precision. The two recorded CALC-005 runs (v1 07:20, v2 13:34; both quiet, both one-thread) differ by up to a factor 3.1 (Wielandt at n = 196: 3.87 against 12.03). They differ by more than a factor 1.4 in 5 of 18 ratios.
- F-0145 has the same root. The 0.79 warm-start ratio at n = 196 is one run's value. The "1.2 to 1.3x" quoted next to it is really a step ratio (95 / 121 steps), so it is deterministic, but it was presented as a time factor. Two reruns give 1.02 and 1.06.
- CALC-005's own 1.3 rule was also "set before the run", with no spread to base it on (CALC-005 Assumptions). That is half of F-0146.

This is the same failure as RCR-001 cause 1 ("I wrote the rules before anything was measured"), in a different document. RCR-001's fixes were written for SPEC-TECH-001 section 11 only. They never reached RES-LIT-002 or CALC-005.

**Process change A.** No precision figure without a measured repeat spread in a notebook. A sentence such as "good to X%", "within a factor Y" or "about Z times" counts as a result. It needs at least two recorded, independent runs, or a recorded repeat series. It also needs the spread statistic, named and computed in a notebook cell, and the sentence cites that cell. Without this, the text gives **direction only** and says the precision is unmeasured. This applies to every document, including literature reviews and calc notebooks, not only the spec.

### Cause B: call-to-call noise is as large as the effects being stated or judged, and nobody compared the two
**Explains:** F-0145, F-0157, F-0101.

- Single calls are noisy. In CALC-011 (one thread, idle machine), v0's own IQR / median at the headline is 16.7%, and the pair ratios' is 19.6% (n = 63). Pairing removes little of it, because the noise is call-to-call, not drift (CALC-011 Conclusions item 5). CALC-002 had already shown 20.9% per version at the headline.
- **F-0145.** The warm-start effect at n = 196 is about 21% fewer steps. That is the same size as one call's noise. A single best-of-3 ratio cannot show it.
- **F-0157.** The v4 band tests judge gaps of 0.10 and 0.05 by the IQR band of single pairs. At the headline that band has δ = 0.144, so it can never resolve 5%. The median resolves 5% only just (2 × RSE = 4.6%).
- **F-0101.** A ratio of two single-run times carries the noise of both, so factors of 2 to 3 between quiet runs are not surprising.

Was the noise larger than anyone assumed?
- **The spec: no.** The per-call noise was known from CALC-002, and v4 rule 2a predicted the wide-band case. What was missing was a step that compared that noise with each gap *before* the rule was written. The prediction was left for the calibration run to find.
- **RES-LIT-002: yes.** Its 40% figure understated the spread between runs by a factor of 2 or more.

**Process change B.** Before stating or judging any effect, write down the measurement's resolving power next to the gap it must resolve, with the cell it comes from. For a median that is 2 × RSE, and for a band test it is δ. If the resolving power is not clearly smaller than the gap, there are two options:
- raise n until it is; or
- state the number as direction only, or as unresolved.

For effects below about 25%, do not quote a single-run time ratio as a factor.

### Cause C: precision rules were stated in words, restated in several places, and drifted apart
**Explains:** F-0146, F-0156, and F-0154 item 1.

- **F-0146.** "+/- 40%" is never defined. It can mean 0.6 to 1.4 times the ratio, or within a factor 1.4. The notebook judges a factor 1.3, which is a third rule. The two readings give different verdicts on a real case (float32 at n = 64, 0.68 of the stated ratio).
- **F-0156.** The dispatch D-0008 paraphrased rule 2 as "10 s per side". The spec says the 10 s is on the reference side. Two texts meant to state one rule gave different pair counts for fast candidates.
- **F-0154 item 1.** A noise bound was derived at one case (n ≈ 54) and then stated for all cases. It is wrong by a factor of about 3 where the 7-pair floor binds.

**Process change C.** Each precision rule or band is defined **once**, with its formula, in the document that owns it:
- spec rules in SPEC-TECH-001 11.6;
- the literature's precision statement in the notebook that measures it.

Every other text (dispatches, notebooks, reviews) cites that definition by section and does not paraphrase it. A notebook that checks a stated precision uses exactly that rule, in code. A derived bound states the range of n, or the case, where it holds.

## 3. Check of RCR-001's recommendations

| RCR-001 section 4 item | Still holds? | Evidence from this round | Change I propose |
|---|---|---|---|
| 1. Every number carries its basis and source cell | **Holds** | It worked. F-0154 was found by checking the 11.6 basis table. But SPEC-TECH-001 v4 11.4 still quotes RES-LIT-002's time factors with no basis and no precision note. One of them is stale: "3 to 16x" where RES-LIT-002 v3 says 3 to 24x (F-0164). | Widen the scope to RES-LIT-002 and the calc notebooks. A number copied from another document carries that document's precision note with it. |
| 2. Quote only recorded notebook outputs | **Holds; it was broken** | The F-0101 fix put "+/- 40%" from unrecorded development runs into RES-LIT-002 v3 (cause A). | Make it explicit that this covers precision and spread figures, not only values (process change A). |
| 3. Dry-run every threshold before it judges | **Holds, but it is not enough** | CALC-011 was this dry run, and it caught F-0157 before any candidate was judged. But the dry run asked "how many configurations are flagged?", not "can this test resolve its gap?". | Add resolving power (2 × RSE and δ against each gap) to every dry run (process change B). |
| 4. State scope explicitly, per notebook | **Holds** | F-0156 came from a dispatch paraphrase, not from the spec. | Extend it to dispatches: cite the rule, do not restate it (process change C). |
| 5. Choose statistics that match the decision | **Holds; v4 departed from it** | The v4 band tests judged a median-based decision on single-pair IQR (F-0157). The Team Lead's ruling (median ± 2 × RSE) now restores the match. | None beyond process change B. |
| 6. Derive budgets | **Holds** | CALC-011 confirms the budgets of 11.2 and 11.3 (876 s against 847 s paired, including builds). | None. |
| 7. Sequence: measure, then specify | **Holds** | The spec side worked: the rule 2a values were provisional until CALC-011. RES-LIT-002 did the opposite: it stated a precision first and measured it afterwards. | Apply it to literature and research documents too (process change A). |

**Summary.** None of RCR-001's recommendations is wrong. Inside SPEC-TECH-001, they caught F-0154 and F-0157 before anything was judged. The new findings came from places those recommendations did not reach: the literature addendum, a calc notebook's own rule, and a dispatch. They also came from one question the dry run did not ask: how small an effect the test can resolve.

## 4. Fixes asked for
1. Apply process changes A to C from now on. I suggest the Planner adds A and B as a done-when item for any task that states a timing factor or a precision.
2. **F-0164** (new, minor, to the Architect): SPEC-TECH-001 v4 11.4 quotes RES-LIT-002's time-based factors with no precision note. One is stale ("3 to 16x"). C1's "1.2 to 1.3x per solve" is a step ratio.
3. The fixes already ruled for F-0101, F-0145, F-0146 and F-0157 are consistent with these causes. I do not ask for more on them.

## 5. Findings raised
| ID | Severity | Routed to | Summary |
|---|---|---|---|
| F-0164 | minor | architect | SPEC-TECH-001 v4 11.4 carries RES-LIT-002's single-run time factors with no precision caveat. "3 to 16x" is stale (v3: 3 to 24x). C1's "1.2 to 1.3x" is a step ratio, not a time ratio. |

## 6. Proposed glossary entries
- **Repeat spread:** how much a timed number moves between repeated runs, stated as a named statistic (for example IQR / median) computed in a notebook.
- **Resolving power:** the smallest effect a timing measurement can tell apart from no effect: 2 × RSE for a median, δ for a band test.
