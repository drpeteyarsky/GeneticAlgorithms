---
id: RCR-003
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [F-0175, F-0191, F-0192, F-0195, F-0197, F-0201, "D-0011 task text (the Decision 3 card was written before class_check.py could compute its option A; the tool's builders did not receive the card text)"]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, planner, liaison]
---

# QA review RCR-003 of the class-check and Decision 3 findings (root-cause review, short)
Verdict: pass with fixes

"Pass with fixes" here means: each finding has a ruling or a fix in hand, but the process that produced them needs three changes. I did reading only, from the six findings and the Team Lead's task text. I ran nothing. I raise no new finding.

**Terms.**
- *Decision card:* the text that puts a customer-owned choice to Pete, with its options.
- *Mode:* one way of judging class S that a Decision 3 option defines (A, B, C, A2, C2), as `class_check.py` carries it out.
- *Smooth gain:* how much an output moves per pcm of a uniform k-eff shift on every solve, with no rod-search step flip (F-0191).

## 1. Causes and process changes

### Cause F: the decision was framed before its options were computed on the judged sets
**Explains:** F-0175, F-0191, F-0201, and F-0197.
- Decision 3's options were written on the premise that the problem lies in the rodded outputs. CALC-008 Part E then showed step flips moving ARO k-eff and `L_efpd`, and smooth-gain failures with no flip (F-0175).
- The revised card was written before `class_check.py` could compute its option A2. A2 assumed v0 is a poor reference on sensitive loadings. When the tool ran it, v0 used at most 0.14 of a limit there, so A2 removed nothing (F-0191). On loading 333 it was stricter (F-0201).
- In the end no verdict of any admissible candidate or adoptable PL variant differed between modes, and the card was withdrawn. The question did not need to be asked.
- The counts on the card were loading runs over both signs, including a few runs with no flip, and were labelled "loadings" that failed through a flip (F-0197). Nobody checked the card's numbers against their cells before it went out.

This is RCR-001 item 7 ("measure, then specify"), applied to a customer decision card instead of a spec rule.

**Process change F. Evidence before the card.** No decision card goes to the customer until the tool that will apply the rule has computed every option on the judged sets. The card carries a table: for each admissible candidate (and adoptable variant), its verdict under each option, with the notebook cell cited. If no verdict differs between options, the card is not posed, and the facts go on record for the gate. Before the Liaison posts the card, QA checks every number on it against its cell, including its unit and what it counts (for example loadings or loading runs).

### Cause G: the rule the tool carries out lived only in a dispatch note, and the builders did not receive it
**Explains:** F-0192, and part of F-0191.
- The revised modes were defined in D-0010 notes section 1.1. That section was listed as an input to the Test Engineer but was missing from the run folder. The Test Engineer worked from the task text and had to choose four details (F-0192).
- One of those choices, the rod positions on a sensitive loading, decides part of F-0191's result. The other reading would have removed the smooth rod-search response that fails under A2.
- So the card and the tool ran in opposite directions: the card had no numbers from the tool (cause F), and the tool had no text from the card. This is RCR-002 cause C (define each rule once, in the document that owns it) for a class rule. The owner of class S rules is SPEC-TECH-001 7.5.

**Process change G. Rule into its owning section before the tool is built.** A rule that a tool will carry out is written into its owning spec section (here 7.5) before the tool task starts. It is marked provisional while the customer has not chosen. The tool task lists that section as an input, and the tool's docstring cites it. A dispatch whose listed input is missing from the run folder is corrected before the work goes on; the agent reports the gap rather than choosing.

### Cause H: the check tool was tested against an assumed interface, not real exports, and it degrades silently
**Explains:** F-0195.
- `class_check.py` reads seam cap hits only from a result key, `n_solve_unconverged`, that no D-0009 candidate export has. Each export reports caps in `_last_solve_info["capped"]` instead.
- So every candidate's cap condition came back "not observable", and the verdict string did not change. Only the `incomplete` list showed it. The Engineer found it through the CALC-007 driver, not through the tool.

**Process change H. Test the check tool on real exports.** Before a check tool judges any candidate, its tests include one run on a real export of each kind it will judge (here, a D-0009 seam candidate). That test fails if any judged condition comes back "not observable". A verdict with an unobserved condition reads "incomplete", not a class.

## 2. Mapping

| Finding | Cause | Process change |
|---|---|---|
| F-0175 | F | F |
| F-0191 | F (main); G (part) | F; G |
| F-0192 | G | G |
| F-0195 | H | H |
| F-0197 | F | F (QA checks the card's numbers and units) |
| F-0201 | F | F |

## 3. Proposed glossary entries
- **Decision card:** the text that puts a customer-owned choice to Pete, with its options and, under process change F, each admissible candidate's verdict under each option.
- **Smooth gain:** how much an output moves per pcm of a uniform k-eff shift on every solve, with no rod-search step flip.
