---
id: RCR-002
type: review
author_role: qa-reviewer
milestone: M3
version: 3
status: in-review
owner: team
inputs: [RCR-001, QA-RERUN-CALC-005, RES-LIT-002 (v3), CALC-005 (v2), CALC-011 (v1), SPEC-TECH-001 (v4, section 11), F-0101, F-0145, F-0146, F-0154, F-0156, F-0157, "v2 addendum: SPEC-TECH-001 (v5.1, section 11), QA-RERUN-CALC-011, F-0161, F-0177, F-0179, F-0180, F-0181", "v3 addendum: SPEC-TECH-001 (v6, section 11), F-0164, F-0186, F-0187, F-0189, F-0190, F-0199, F-0204, F-0205"]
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

## 7. Addendum (version 2, dispatch D-0010, 2026-12-01): five findings since RCR-002
Five more findings on the timing protocol have landed since version 1: F-0161, F-0177, F-0179, F-0180 and F-0181. The Team Lead did not order a new review. These findings are the planned output of the R10 calibration (CALC-011 v1, QA's WT-Q rerun, CALC-011 v2). For each finding I say whether one of the causes in section 2 covers it. Where none does, I name a new cause and give one process change. I did reading only, against SPEC-TECH-001 v5.1 section 11 and QA-RERUN-CALC-011. The verdict stays **pass with fixes**. I raise no new finding.

**Terms used here.**
- *Sampling unit:* the smallest thing that is repeated independently in a timing design. Under SPEC-TECH-001 v5.1 rule 2c it is one series, run in one fresh pair of worker processes.
- *Error model:* the assumed sources of scatter in a judged number, with how each one shrinks as the design repeats things. For example, SPEC-TECH-001 11.6.1 (3) assumes that the within-series noise falls with more pairs and that the offset of each worker pair (σ_b) falls with more series.

### 7.1 Mapping

| Finding | What it is | Covered by an existing cause? | Process change |
|---|---|---|---|
| F-0161 | The F-0157 ruling names no gap for two judged thresholds: the 1.10 budget of 11.2, and 1.0 at P = 75 in 11.3 (b). | **Yes, cause B.** Process change B asks for the resolving power to be written next to the gap of every effect judged. Where a judged threshold has no gap, that step cannot be done, which shows the gap is missing. The Architect found it this way while writing v5. | Process change B, as it stands. |
| F-0177 | A/A series medians scatter between series far more than one series' 2 × RSE allows (7 of 28 beyond 2 × RSE in both runs). Each fresh worker pair carries its own offset. | **No.** Cause B was about noise against the size of the effect. It took one series' 2 × RSE as the resolving power of a median, and process change B even names that formula. That formula assumes a single source of noise. Nobody tested it against independent repeats. | **New cause D, process change D** (7.2). |
| F-0180 | Part of the A/A offset belongs to the configuration and repeats between sessions (σ_c about 0.026). So it may not average down over k series. No recorded series alternated spawn order or export path, so the data cannot say where it comes from. | **No, cause D again, one level up.** v5.1 fixed F-0177 with a new error model, a fresh offset per series. That model was also written before it was tested against repeats across sessions, and the calibration held two factors fixed that the judged design will vary. | **Process change D** (7.2). It covers this case because it requires the calibration to vary every factor the judged design varies. |
| F-0179 | No rule sets the pair minimum (now k and n_s) for judged configurations that CALC-011 did not measure: CALC-004, the M3.6 item 2 series, and the M4 re-times. | **Yes, cause C.** Process change C says that a derived bound states the range of n, or the cases, where it holds. Stating that the CALC-011 calibration holds only for its 24 grid configurations and the A/A cases shows the gap at once. The Planner found it from that scope. | Process change C, with one clarification. When a precision value holds only for measured cases, the rule that owns it also says what an unmeasured case uses. The D-0010 ruling on F-0179 (nearest measured configuration, pooled σ_b, at least 3 series) is such a rule. |
| F-0181 | The χ² check of 11.6.1 (10) needs k ≥ 3, but the least-time design rule of 11.6.1 (9) often gives k = 1 or 2. So the safeguard is off exactly where σ_b is set lowest. | **No.** Each rule was defined once, as cause C asks, and each is right on its own. The fault is in how they combine. No step checked the rule set as a whole for each judged configuration. | **New cause E, process change E** (7.2). |

### 7.2 New causes and process changes

**Cause D: the error model behind a precision formula was assumed, not tested against independent repeats.**
**Explains:** F-0177 and F-0180.
- v4 and v5 judged a median on 2 × RSE from within one series. That assumes that call-to-call noise is the only source of scatter. The A/A data show a second source, an offset per worker pair, which within-series RSE cannot see (F-0177).
- v5.1 added that offset as σ_b, fresh for each series, so it averages down as 1/√k. CALC-011 v2 then found that about half of its variance repeats per configuration across sessions (F-0180). In every recorded series, R started first and ran from the same export path. So the calibration could not separate a configuration effect from a start-order or path effect.
- In both cases a formula was written, and a design was sized from it, before anyone checked that the scatter of independent repeats matches the formula.

**Process change D.** Test the error model before it judges. Before a precision formula judges anything, a notebook cell checks it against independent repeats of the unit it claims to average over. These are fresh worker pairs and, where the formula is meant to hold across sessions, separate sessions. The cell compares the observed scatter of the repeat estimates with the formula's standard error, using a named statistic. Examples are the standard deviation of (estimate − true value) / SE, which should be about 1, or the χ² check of SPEC-TECH-001 11.6.1 (10). The calibration varies every factor that the judged design will vary, such as spawn order and export path. Until the check passes, a reading made with the formula is reported as unresolved or as direction only.

**Cause E: rules were checked one at a time, not as a set.**
**Explains:** F-0181.
- 11.6.1 (9) picks the least-time (k, n_s), and that pushes k down. 11.6.1 (10) runs only when k ≥ 3. Each rule is sound alone. Together they switch the safeguard off where it matters most, at the long-call configurations with the lowest σ_b.

**Process change E.** Dry-run the whole rule set for each judged configuration. When a rule set includes a safeguard with a precondition (for example k ≥ 3), the dry run lists, for every judged configuration, the design that the rules choose and whether each safeguard runs. The safeguard's precondition is then written into the design rule as a constraint. Otherwise the rule says plainly where the safeguard does not run, and the Team Lead accepts that. This widens RCR-001 item 3 (dry-run every threshold), which process change B already widened to resolving power.

### 7.3 One correction to process change B
Process change B (section 2) says: "For a median that is 2 × RSE, and for a band test it is δ." That sentence restates a formula, which process change C forbids, and F-0177 has made it wrong. It now reads: **resolving power as defined in SPEC-TECH-001 11.6.1 (5)**. At v5.1 that is 2 × SE for the judged series design. The glossary entry in section 6 should be read the same way.

### 7.4 Note on what worked
F-0177, F-0180 and F-0181 were all found from recorded calibration data before any candidate was judged. That is RCR-001 item 7 ("measure, then specify") and the R10 calibration doing their job. Causes D and E explain why the v5 and v5.1 designs needed a calibration run to expose these problems. Process changes D and E aim to catch the same kind of problem when the rule is written.

One related item from the same dispatch: I reopened F-0164 in D-0010. Part of the reason is that SPEC-TECH-001 v5.1 11.4 paraphrases RES-LIT-002 v3's precision wording, and that wording changed in v4. That is a cause C case: a paraphrase drifted when its source changed.

### 7.5 Proposed glossary entries
- **Sampling unit:** the smallest part of a timing design that is repeated independently. Its scatter sets how precise the judged number is. Here it is one series in a fresh pair of worker processes.
- **Error model:** the stated sources of scatter in a measured number, and how each one shrinks as the design repeats things. It is checked against independent repeats before it judges anything (process change D).

## 8. Addendum 2 (version 3, dispatch D-0011, 2026-12-01): seven more timing findings
Seven more timing findings have landed: F-0186, F-0187, F-0189, F-0190, F-0199, F-0204 and F-0205. I map each to causes A to E. I did reading only, against SPEC-TECH-001 v6 section 11 and the findings themselves, with their rulings. I ran nothing. **All seven fit an existing cause, so I name no new cause.** The verdict stays **pass with fixes**. I raise no new finding here (F-0213 comes from my F-0164 check, not from this mapping).

**Term used here.**
- *Rule set:* all the rules, rulings and schedule items that together decide how one judged configuration is timed and judged: SPEC-TECH-001 11.1, 11.3, 11.6.1 and 11.7, the Team Lead's rulings, and the timing worker that carries them out.

### 8.1 Mapping

| Finding | What it is | Cause | Process change |
|---|---|---|---|
| F-0186 | The timing worker always starts and warms up R first. Rule 2 still said "R first", and rule 2c asks for alternation. | **E.** Two rules of one set contradicted each other, and the tool that runs them carried out only one. Nobody ran the set through the worker. | **Process change E, with the Team Lead's extension:** the Engineer dry-runs the whole rule set through the worker before WT-2 opens. This catches F-0186 directly. |
| F-0187 | An export-path offset at 560 / P = 16 (−0.147, SE 0.025), which repeats over three sessions. | **D.** The judged design runs R and C from different folders, but S1 and S2 never varied the path. S3 varied it, as process change D asks, and found the offset before any candidate was judged. So D worked here. v6's export slots make the judged design vary path the same way the calibration did. | **Process change D, as it stands.** |
| F-0189 | Splitting WT-2 by candidate (a D-0010 ruling) did not fit rule 2c's interleaving or rule 5's "same session". | **E.** A ruling changed one part of the rule set, the schedule, without a check against the rules it touches. | **Process change E, with one clarification:** the dry run is repeated whenever a ruling changes any rule or the window plan, and its output lists, per window, the versions, the series order and the planned time. |
| F-0190 | "Upper 90% bound" in the pre-stated D-0010 rule had two readings, which gave two different case verdicts. | **C.** A decision rule was stated in words, not as a formula, exactly as "+/- 40%" was in F-0146. | **Process change C, with the Team Lead's clarification:** a pre-stated decision rule names its statistic exactly (which percentile, one- or two-sided), as a formula or code, before the data. This applies to rules in dispatch notes as well as in the spec. |
| F-0199 | The k ≥ 3 floor (the F-0181 fix) roughly tripled the cost of the optional long-run cell. | **E.** The floor was checked for the default grid, not for every configuration it reaches. The Architect found the gap while writing v6, so E's dry run caught it, but only after the ruling. | **Process change E, with one clarification:** "every judged configuration" includes optional and conditional cells, and the dry run states the time of each. |
| F-0204 | The rule for configurations CALC-011 did not measure leaves out CALC-014 from its scope sentence, and does not say where an unmeasured configuration's R median comes from. | **C.** A rule was defined once, but not completely: its scope and one of its inputs were left to the reader. | **Process change C, as clarified in 7.1 (F-0179):** a rule states its scope by list, and the source of every input it uses. |
| F-0205 | 11.3 says the χ² check and the slot difference catch an underestimated σ_c, but 11.6.1 (10) itself says σ_c adds no scatter between series, and σ_c cancels in D. | **C.** 11.3 restated what the safeguards of 11.6.1 (10) and (12) detect, and the restatement contradicts their definition. This is a paraphrase drift inside the spec itself. | **Process change C, as it stands:** 11.3 cites 11.6.1 and does not restate it. |

### 8.2 What the pattern shows
- **Cause C explains three of the seven.** The "define once" rule now holds inside 11.6.1. It still leaks in three places: decision rules written in dispatch notes (F-0190), rules whose inputs are not all stated (F-0204), and other spec sections that restate 11.6.1 (F-0205). I suggest that when an 11.6.1 rule changes, the Architect searches the spec for sentences that describe that rule, and replaces each with a citation. QA checks this in each spec review.
- **Cause E explains three.** The Team Lead's extension (dry run through the worker before WT-2) covers F-0186. My two clarifications above (repeat after any ruling; include optional cells, the window plan and times) cover F-0189 and F-0199. Without them, a dry run through the worker would not have caught either.
- **Cause D worked as intended** in F-0187: varying the path in the calibration found the offset before any candidate was judged.
- **Process changes A and B** have no new case in this round.

### 8.3 Proposed glossary entry
- **Rule set:** all the rules, rulings, schedule items and tools that together decide how a configuration is timed and judged. It is dry-run as a whole before it judges anything (process change E).
