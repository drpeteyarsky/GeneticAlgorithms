---
id: RCR-001
type: review
author_role: architect
milestone: M2.7
version: 1
status: in-review
owner: team
inputs: [SPEC-TECH-001 (v2, v3), CALC-002 (v2), F-0060, F-0120, PLAN-MS-001 (v2), D-0007]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner]
---

# RCR-001 Root-cause review: why SPEC-TECH-001 section 11 kept missing

## 1. Scope
Three findings landed in section 11 (timing protocol) of SPEC-TECH-001:
- **F-0060.** The 8-cycle protocol did not fit the notebook budget. After v2, it was reopened because CALC-004's entry points were not stated and a quoted ratio was wrong.
- **F-0061.** Default-thread timings stalled.
- **F-0120.** The 25% spread rule would flag half of CALC-002's configurations, including the headline case.

I wrote section 11 in v1 and v2, so I am reviewing my own work. My inputs were F-0060 and F-0120, CALC-002 v2 with its recorded outputs, and SPEC-TECH-001 v2. F-0061 was not among my D-0007 inputs; I know it only through SPEC-TECH-001 v2 and CALC-002. Section 3 checks every number and threshold of v2's sections 11.1 to 11.5 against CALC-002 v2. Section 4 says what changes so this does not happen again. SPEC-TECH-001 v3 section 11.6 holds the same check for the v3 numbers.

**Terms.** *IQR* is the 75th minus the 25th percentile of a set of timed repeats. *RSE* is the relative standard error of a median: how far a median is expected to move between reruns, as a fraction of it. I estimate it as RSE ≈ 0.93 × (IQR / median) / √n for n repeats, which assumes normally distributed timings (SPEC-TECH-001 v3 section 11.6). A *dry run* is applying a rule to measurements already in hand, to see what it would do, before it is used to judge anything.

## 2. Why the section kept missing
1. **I wrote the rules before anything was measured.** When I wrote v2, my copy of CALC-002 had no outputs, and its Conclusions cell said PENDING (SPEC-TECH-001 v2 section 1.2). I still set:
   - the spread limit (25%);
   - the repeat count (7, taken over from D-0004);
   - the per-candidate budget (about 20 minutes).
   None of these was checked against data. CALC-002 v2 later recorded the dispersions, and on those numbers the 25% range rule flags 12 of 24 configurations, including the headline (F-0120).
2. **I quoted a number second-hand.** I took the 8-cycle ratio, "7.5 to 8.1", from the F-0060 triage note. That note quotes an earlier CALC-002 run that is not recorded. I wrote "I quote no numbers from it [CALC-002] here" in the same paragraph, and then quoted a CALC-002 number that did not come from the notebook. The recorded values differ: the time ratios are 6.93 to 11.18 (F-0060 reopen). The stall figure in rule 5 ("about 80 times, 119 s against 1.51 s", from F-0061) has the same problem: CALC-002 v2 gives "10 to 35 times" in its Conclusions and records no stall in its tables.
3. **I wrote the scope by reference.** v2's section 11.2 said "the same rules apply" for CALC-004. Section 11.1 had no rule on entry points or cycles, so it was unclear whether the Team Lead's one-cycle and 8-cycle decision covered CALC-004. That is the reopen half of F-0060.
4. **I picked a statistic that one repeat can trip.** With 7 repeats, the range (max − min) is set by a single slow repeat. CALC-002's own numbers show this: on the 240 core at P = 16, the range is 62.6% of the median, while IQR / median is 3.5%. A rule on the range measures the machine's worst moment, not the median's precision.
5. **No step checked the rules against the data before they were used.** A dry run of rule 3 on CALC-002's item 1 table takes a few minutes. It would have shown the 12 flags and the headline problem. No dry run was asked for, so the protocol was first found wanting by the Engineer at the next review. The same gap left proceed rule (b) exposed to noise (F-0128).
6. **The budget was never worked out.** "About 20 minutes per candidate" was a target, not a result. It happens to hold under v2's rules (about 10.2 minutes per version, so about 20.4 minutes for v0 plus one candidate, by the arithmetic below), but v2 showed no arithmetic. So nobody could see that it depends on the number of candidates in a session, or on reruns.

## 3. Check of every number in v2 sections 11.1 to 11.5 against CALC-002 v2
Basis: **measured** (read from a recorded CALC-002 output), **derived** (computed from measured numbers), **customer** (set by Pete in the behaviour layer) or **chosen** (a team choice; its reason given). "Verdict" says whether the v2 number stands against CALC-002 v2, and what v3 does.

| v2 number | Section | Basis in v2 | Check against CALC-002 v2 | Verdict, and v3 |
|---|---|---|---|---|
| one BLAS thread | 11.1 r1 | chosen, with reason (F-0061) | Conclusions 6: four threads help only for large products (0.65 to 0.95 of the one-thread time at 560 and 764, P ≥ 64), and are otherwise within the noise | stands |
| one warm-up | 11.1 r2 | chosen | Method step 2 uses the same | stands |
| at least 7 repeats | 11.1 r2 | chosen (D-0004) | with 7 repeats the median's RSE ranges from 0.4% to 23% across the 24 configurations (derived from the item 1 IQRs) | too few for short, noisy configurations; v3 keeps 7 as a floor and adds a minimum of 10 s of timed time in all (derived, v3 11.6) |
| spread (max − min) / median ≤ 25% | 11.1 r3 | chosen, with no data | item 1: 12 of 24 configurations above 25%, including the headline (27.1%) | **wrong**; v3 judges IQR / median ≤ 0.25 (derived from the gap between 22.5% and 45.0% in item 1). 3 of 24 above; the headline (20.9%) is judged |
| rerun once, then flag | 11.1 r3 | chosen | not testable from CALC-002 (it did not rerun) | the rerun stands. "Not used for a pass/fail call" was unsafe, because it could silently remove the headline. v3 sends flagged configurations to the Team Lead |
| about 80 times (119 s against 1.51 s, 560 core, P = 75) | 11.1 r5 | measured elsewhere (F-0061) | not in CALC-002 v2. Its Conclusions 6 say 10 to 35 times; its limitation cell says 43 s to 136 s where the median was 1 s to 4 s; its recorded default-thread median at 560, P = 75 is 1.36 s, not 1.51 s | **not traceable**; v3 quotes CALC-002's wording. The two CALC-002 statements (10 to 35 times, against 43 to 136 s over 1 to 4 s) do not fully agree with each other; I note this for the Engineer and do not change it |
| P = 1, 10, 75, 100, 300 | 11.2 | customer (75, 100: B-10.8) and chosen | CALC-002 timed P = 1, 16, 64, 75, 256, not these sizes; per-loading cost levels off above P ≈ 64 (Conclusions 1) | stands |
| 1.10 | 11.2 | customer (B-10.8) | — | stands. v3 adds the noise check: the ratio's RSE is at most about 4.5%, so the chance of a false fail is about 1.3%, and a reading above 1.10 is rerun once |
| 2% for the checks alone | 11.2 | chosen, with no data | CALC-002 does not measure checks | stands as a choice; CALC-004 measures it |
| "the same rules apply" (CALC-004 entry points and cycles) | 11.2 | — | — | **ambiguous** (F-0060 reopen); v3 states CALC-004's entry points, P and cycles in 11.2 itself |
| "Conclusions were pending … I quote no numbers" | 11.3 | — | CALC-002 v2 has Conclusions | stale; v3 quotes recorded values only, each with its cell |
| 8-cycle time 7.5 to 8.1 times the one-cycle time | 11.3 | measured, second-hand (triage note) | ratio table after item 1: 6.93 to 11.18 in all; 6.93 to 8.34 where the one-cycle median is ≥ 0.1 s; dense-product ratio 7.58 to 8.47 (item 2); time over product ratio 0.87 to 1.08 (sanity check 5) | **wrong**; v3 uses the finder's text (7.6 to 8.5 times the products, time within 13%). The proxy conclusion stands |
| headline: 240 core, P = 75, one cycle | 11.3 | customer (B-10.2) and chosen | sanity check 5 supports one cycle as a proxy | stands |
| `default_rng(2026)`, nested populations | 11.3 | chosen | the same as CALC-002's configuration cell | stands |
| grid P = 1, 16, 64, 75, 256 on three cores; 8 cycles on 240, and on 560 and 764 at P = 1, 16; long-run cell | 11.3 | customer (B-10.2) and chosen (F-0060 decision) | the same as CALC-002's `POPS` and `FULL8` | stands |
| about 20 minutes per candidate | 11.3 | chosen, not derived | under v2's rules: 8 runs × Σ medians, at both thread settings, over 24 configurations ≈ 613 s ≈ 10.2 minutes per version, so about 20.4 minutes for v0 plus one candidate (derived from item 1) | holds by luck, with no margin for reruns; v3 derives the budget under the v3 rules: 20.4 minutes for one candidate alone, 12.8 for four per session |
| setup cost from the median of 7 builds | 11.3 | chosen | item 3: builds take 3 to 26 ms, under 1% of an evaluation | stands |
| proceed (a): headline speed-up ≥ 1.3 | 11.3 | chosen (D-0004 note 6) | with 7 repeats and the headline's IQR / median of 20.9%, the speed-up's RSE ≈ 10.4% (derived), which matches the "about 10% rerun spread" in the F-0080 triage note | stands as the bar (Pete decides it under F-0080); v3's repeat rule brings the RSE to about 3.7% |
| proceed (b): ≥ 1.0 at P = 75; no P ≥ 16 below 0.95 (560, 764) | 11.3 | chosen (D-0004 note 6) | 560, P = 64, one cycle: IQR / median 20.8%; with v3's n = 8 the ratio's RSE ≈ 9.7%, so a candidate with no real effect falls below 0.95 about 30% of the time | **noise-sensitive**; v3 counts a slowdown only when the IQR bands do not overlap (F-0128, for the Team Lead) |
| expected speed-ups 1.0 to 2.3x (C1a), 1.6 to 2.1x (C1b), 0.5 to 1.9x (C4), 1.2 to 1.3x (C1) | 11.4 | literature estimate (RES-LIT-002 §1.5, graded Weak) | CALC-002 does not time candidates. Item 3 does bound C1: its flat-start solves take about 5% of the headline time, so C1 alone gives at most about 1.05x per evaluation (derived; v3 11.6) | the literature estimates stand as estimates; v3 adds the C1 bound to 11.4, since 1.2 to 1.3x is per solve at those sites, not per evaluation |
| tie window 5% | 11.5 | chosen | — | stands; v3 explains it as about one standard error of the headline speed-up |
| geometric mean at P = 75 over 560 and 764 | 11.5 | chosen | — | stands |

Summary of the check:
- **Three v2 numbers were wrong or untraceable:** the 25% range rule, the 7.5 to 8.1 ratio, and the "about 80 times" stall figure.
- **One rule was ambiguous:** the scope of 11.2.
- **One rule was noise-sensitive:** proceed rule (b).
- **One target was never derived:** the 20-minute budget.

Every one of these was set before CALC-002 had results, or was copied from a text other than the notebook.

## 4. What changes so it does not happen again
1. **Every number in a protocol carries its basis and its source cell.** SPEC-TECH-001 v3 section 11.6 lists each number of section 11 as measured, derived, customer or chosen, with the CALC-002 cell or the reason. A number with no entry there is not in the spec. I will keep this table current at each revision, and I propose the same rule for any later protocol section (for example the class S limits of 7.5 once CALC-008 lands).
2. **Quote only recorded notebook outputs.** A number from a triage note, a finding or an earlier run that is not recorded is not quoted as a result. Where only such a number exists, the spec says so and asks for the measurement.
3. **Dry-run every threshold before it judges.** A rule that will pass or fail work is applied first to the latest recorded measurements, and the spec states what it would do: how many configurations it flags, and whether the headline is among them. For v3 this is done in section 11.6 against CALC-002, and F-0127 asks for one calibration run on v0 under the new rules. Each judging notebook also repeats the check on its own v0 runs before judging (11.1 rule 8).
4. **State scope explicitly, per notebook.** Section 11.1 now names what it covers and sets no entry points, populations or cycles. Each notebook's subsection (11.2 for CALC-004, 11.3 for CALC-007) states its own. "The same rules apply" is not used for anything a reader must act on.
5. **Choose statistics that match the decision.** For a median-based decision, judge the precision of the median (IQR and the number of repeats), not the extremes. Report the extremes for information.
6. **Derive budgets.** Every runtime budget in the spec carries its arithmetic (sections 11.2 and 11.3), so a change of rule shows its cost at once.
7. **Sequence: measure, then specify.** When a protocol depends on a profile that is still running, the spec marks the protocol numbers as provisional and names the notebook that will set them, as 7.5 already does for the class S limits (F-0082). I propose that the Planner treat "protocol numbers confirmed against the profile" as a done-when item of the milestone that writes the protocol.

## 5. Findings and follow-up
- F-0060, F-0120: fixed in SPEC-TECH-001 v3 (fixed-pending-confirmation; the Engineer confirms).
- F-0127 (new, calc-notebook): calibration run of the v3 rules on v0.
- F-0128 (new, design-concern): proceed rule (b) made noise-aware; the Team Lead accepts or reverts.
- For the Engineer, not a finding: CALC-002 v2's two descriptions of the default-thread stalls ("10 to 35 times" in Conclusions 6, and "43 s to 136 s where the median was 1 s to 4 s" in the limitation cell) do not fully agree. A one-line clarification at its next version would let section 11.1 rule 6 quote one figure.
