---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 5
status: draft
owner: team
inputs: [D-0007 (QA task for REV-M2-spec v5), BRIEF-001 version 2, SPEC-REV3-DELTA v7 and v6, SPEC-BEH-001 v7 and v6, SPEC-TECH-001 v7 and v6, REV-M2-spec v4, F-0098, F-0099, F-0105, F-0106, F-0107, F-0111, F-0112, F-0117, docs/cpga/report.md]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical), version 5
Verdict: pass with fixes

## Summary (first person)
This is my review of the Architect's version 7 of `01-spec/spec-rev3-delta.md`, `01-spec/behaviour.md` and `01-spec/technical.md`. I compared each document with its version 6 sentence by sentence. Version 6 is commit d0f71ec and version 7 is commit bd226f9, which is also the working tree. I used read-only `git show` and `git diff` for this.

**A gap in my inputs.** The task asks me to check v7 against "the Architect's items 1 to 9", which it says it gives. They were not in my task file. I rebuilt the list from the D-0007 triage lines of the eight findings I was given, and from the version 7 notes that the documents carry. The Team Lead should compare my nine rows below with the real task. If an item is missing from my list, I have not checked it.

What I found:
- All nine items are done as their triages ask, except F-0105, which stays open on purpose (below).
- **F-0111 is reopened (minor).** The two fixes it asked for are in. But the new third bullet of Δ3.4 item 2 says that the old gene draws uniformly "(the `cpga` and `specpga` presets)". `specpga` is `cp+spe`, so its generation 0 holds the frozen design, as the bullet just above says. B-3.31 also still says "no exact check on any toybwr version", the wording F-0111 changed in the delta. Both are one-phrase fixes, and neither changes a decision.
- **F-0105.** Version 7 writes no new accuracy figures. Delta 9.1, technical [B7] (h), T14, Section 6 item 4 and risk 5 are word for word version 6's. So there are no figures for me to check against the toybwr thread's answer. The commit that carries v7 also changes the toybwr interface note, and its message mentions "toybwr F-0105 answer". That note is not among my inputs, so I did not read it. If the answer is there, F-0105's five-place text update is no longer blocked. It must be done before check-in 2.
- **Every other change is text, with no decision changed.** Most are status updates (M4.1d and M4.2b done, plan v8), the interface as built, and the Team Lead's choices on F-0106 and F-0107 written in. One technical rule is new, the `n_feasible` exclusion. It follows from delta Section 10, which Pete confirmed (decision #15).
- **One new polish finding, F-0134.** All three documents say version 6 was approved "on decisions #8 to #18", but none of them names a decision #18.
- No major finding is open.

## Spec compliance

### The Architect's items, rebuilt from the D-0007 triages

| # | Item (from the triage or version note) | Where in v7 | Result |
|---|---|---|---|
| 1 | Approval of version 6 by the Team Lead (D-0007). The three documents become version 7 with `status: approved`. The delta stays `owner: customer`. | Front matter of all three; delta Δ0 items 1 and 13; behaviour note 10; technical version 7 note and [B2] | pass. "Decisions #8 to #18" cites a #18 that none of the three documents names (F-0134, polish). |
| 2 | F-0111: both wording fixes as the finding gives them, with no decision changed | Δ3.4 items 2 and 10; Δ11 item 4 (c); Section 3's and Section 11's source lines; Δ0 item 13 | Item 10 and item 4 (c) pass. Item 2 is mostly right, but its old-gene bullet names `specpga` wrongly. B-3.31 keeps the old "on any toybwr version". F-0111 is reopened (below). |
| 3 | F-0098: test 8b names all eight `cp` combinations | Technical Section 9, test 8b | pass. The eight names match S-Table 2 as F-0098 lists them, and 8a with 8b cover 12. I did not open `tests/gatool/test_genes.py` (not my input) to check `CP_COMBOS`; the Test Engineer confirms. |
| 4 | F-0099: the S§9.2 settling procedure and the generation-0 improvement figure, from the CPGA report Section 3.1 and the convergence script | New technical Section 9.1, parts 2 and 5; M4.5 row; `run_matrix` row of Section 11; glossary | pass. The settling test (8 against 24 cycles, \|ΔF\| < 0.01, \|ΔEFPD\| < 2 EFPD), the consistency check first, the generation-0 improvement, and what a failure does are all stated. I checked the CPGA report's figures that Section 9.1 and the glossary quote: 3 of 5 CPGA designs settle, seeds 0 and 2 change by −0.012 and +0.028, and the BOC exposure changes by 0.15 to 0.34 GWd/t. All agree with report Section 3.1. I could not check `TOL_F` and `TOL_EFPD` in the script, which was not my input. The "every seed" reading is put to the Team Lead in F-0128, and alternative 32 records the other readings. |
| 5 | F-0117: how the reference-pattern comparison is run and reported on 560 and 764 | Section 9.1, parts 3 and 4; risk 5a; alternative 32 | pass. All four of F-0117's Expected items are there. Pete's criterion is unchanged, and the window-end line is "for information, not a pass criterion". The Cell R1 figures (396.90 and 461.49 EFPD past the window; 4.1 and 4.7 steps) agree with F-0117. |
| 6 | F-0105: write the toybwr thread's answer into delta 9.1 and four technical places, or leave the finding open | Δ0 item 13 ("Not changed"); technical version 7 note | pass as "left open": all five places are unchanged from v6, and both version notes say why. No figure was written, so there is no quotation to check. |
| 7 | F-0106: record the Team Lead's reading; the recordings check comes first at M4.4; no copy into the repo | Section 8, item 1 and step 2 (b); M4.4 row; Section 10 item 30; risk 11; Section 11 | pass. The check names the two folders, the command, "differences: 0" and Cell R2's counts (547 calls; 32,110 + 32,250 = 64,360 rows, which add up). |
| 8 | F-0107: option 1 as decided | Section 8 step 4; test 16; M4.4 row; risk 2a; alternative 31 | pass. The rerun covers the Welch figures only, the new seeds join the first 10, and a generation outside two standard errors fails the preset. B-3.31 already says that a failed figure is rerun, which agrees. |
| 9 | F-0112: moot. The M4.2b row says it was built on 2.2.0, and the 2.1.0 route is removed | Section 4 rows M4.1d and M4.2b; Section 3.2 milestone paragraph; fact 9; Section 9 introduction; test 10's data column | pass. No text is left that lets M4.2b run on 2.1.0. F-0112 was already closed in REV-M4.2b. |

### F-0111 confirmation: reopened
What is fixed:
- Δ3.4 item 2 now has three bullets: the loading gene with open fresh genes (among the *pickable* types, item 7), closed fresh genes (`spe.frozen_design`), and the old gene. The checkerboard, periphery and burnup clauses are unchanged.
- Δ3.4 item 10: `cpga` gives revision 2's numbers wherever the default problem's evaluations are unchanged, and `specpga` does so on toybwr 2.0.0 and 2.1.0. On 2.2.0, `specpga` is verified by Δ11 item 4 (c). Its bit-for-bit regression test runs on 2.1.0 only.
- Δ11 item 4 (c) now reads "no exact check at the freeze".

What is still wrong:
1. **Δ3.4 item 2, third bullet:** "the old gene (the `cpga` and `specpga` presets) draws its two values uniformly". Δ3.8's Table 11 makes `specpga` the `cp+spe` variant with only the gene changed. Its first SPE stage therefore keeps the fresh genes closed, and generation 0 holds `spe.frozen_design`. That is what the second bullet says, and what technical R13 item 1 says ("not where the fresh genes are closed ... no draw"). The user guide is told to quote this sentence (M4.6 row), so a `specpga` user would expect uniform fresh fuel in generation 0 and see all A. Fix: "the old gene, where the fresh genes are open (the `cpga` preset), draws ...". My own Expected text in F-0111 did not name the presets; the Architect added the parenthesis.
2. **B-3.31** still says "with no exact check on any toybwr version". It cites Δ11 item 4 (c), whose words F-0111 changed. The behaviour note 10 says that B-3.24 and B-3.25 "already say the same", but it does not mention B-3.31. Fix: "with no exact check at the freeze".
3. Optional: Δ3.4 item 10's pointer for `cpga`'s bit-for-bit test "against the stored runs" is Section 11, item 4 (b). That item compares toybwr 2.0.0 with the frozen version, not with the stored runs. Technical test 10 is the comparison with the stored runs.

### Every other change: text only, no decision changed
I went through every changed sentence of the three documents. They fall into these groups:
- **Status and history.** Plan v7 → v8; M4.1d and M4.2b done, with their commits and results; M4.2a and M4.3a accepted; risks 1, 3 and 3a closed; risk numbering moved by one; the [B6] and [B7] rows; the notebooks' status. These record facts from build notes and plan v8, which I did not have. I checked only that they agree with one another and with F-0112's Resolution (f0cfd33 before eb8ba5c; 531 passed). They do.
- **Interface as built (Sections 3.2 and 3.4).** `resolve_fuel(cfg, m, m0, frozen=None)`; `pickable(record)` replaces `gene_table`; `RefGenome` and `CPGenome` take `model0` as a trailing keyword. REV-M4.2b recorded that the Team Lead accepted these two differences. `resolve_fuel` no longer lists E6 and E17. Both are still specified elsewhere: E6 under R1, R2 and R4, and E17 "before any model is built" in Section 3.2's other responsibilities. No rule is lost.
- **The `n_feasible` rule (Section 8, item 6; tests 10 and 18; M4.1d and M4.4 rows).** Every comparison of a run file with the stored runs leaves out the history's `n_feasible`. I checked the reason against delta Section 10.1, which Pete confirmed with the rest of the delta (decision #15). It drops the prototype's `f_k < 1e-3` term and says "No stored result uses this count". So the stored runs' count can never match, and leaving it out of the comparison follows. Step 3 (a), frozen code against frozen code, still compares it, so Δ11 item 4 (b)'s "bit-identical" holds there in full. S§9.1's preset match uses no feasibility count. I accept this as a technical consequence, not a new decision. **For the Team Lead:** test 10 and the M4.4 identity checks are now "bit-identical except one history column". The documents say so openly. Check-in 2 should not describe them as fully bit-identical.
- **Section 9.1 and the M4.5 row (F-0099, F-0117).** The done-when changed from "S§9.2 checks pass" to "pass, or each failure is reported in `run_matrix` and raised as a finding to the Team Lead". This does not soften Pete's criterion: a failure is still a failure, and the Team Lead decides whether it goes to Pete. It does let M4.5 finish with a failed S§9.2 part. That is a planning choice. F-0099's and F-0117's triages gave it to the Architect, and F-0128 asks the Team Lead about it.
- **Risk 2a** adds "If it fails, the Team Lead puts F-0097 to Pete at check-in 2". F-0097 was not among my inputs. I take it as copied from plan v8.
- **The Δ0 item 13 and behaviour note 10 summaries** match the text changes.

I found no change to a customer decision, an acceptance criterion or Pete's wording in the S§9.1 and S§9.2 quotations. Brief version 2 is unchanged.

### F-0105's figures
Not written in v7, so there is nothing to compare with the toybwr thread's answer. Delta 9.1, [B7] (h), T14, Section 6 item 4 and risk 5 are identical to v6 (I checked them in the sentence diff). Section 9.1 part 4 uses toybwr's step bins and Cell R1's distances, not the disputed medians or rank correlations, so it does not depend on F-0105's answer. F-0105 is correctly `in-progress`. It is the finder's to close, before check-in 2.

## Quality and security
- **Trust boundaries.** The E6, E12 and E17 rules are unchanged. Only the function that reports them is renamed in the text. Pass.
- **Freeze evidence outside the repo.** Section 8 step 2 (b) now checks the recordings before the freeze, and risk 11 records where they live. This closes the gap my v4 review accepted. Pass.
- **Section 9.1's consistency check.** Each settling re-evaluation is first required to reproduce the run file's F_ref and EFPD. This guards against comparing the wrong genome or configuration. It is good practice. Pass.
- No secrets, no code. No side effects: the review is read-only.

## House standards (docstrings, voice, terms)
- **Voice.** All three documents are in the first person ("I wrote the literal reading", "I state the one I use"). Pass.
- **Terms.** Settling test, settling residual and generation-0 improvement are defined in the technical glossary and where they first appear in Section 9.1. Pass.
- **Readability.** "Decisions #8 to #18" cannot be traced inside the documents (F-0134).
- **Docstrings.** Not applicable (no code).

## Notebook audit (reproduced: not assigned)
No notebook was in scope. I checked the quoted CPGA-report figures and Cell R2's row sum by hand.

## Test coverage
- Test 8b now names all eight `cp` combinations (F-0098). Test 10 and test 18 state the `n_feasible` exclusion. Test 16 states F-0107's rule.
- Section 9.1 is a notebook procedure, not a unit test. That is right for a long-run check. No gap that I can make concrete.

## Load and lean (the load I assumed; lean findings)
- **Load assumed.** Unchanged from version 4: one person runs the tool, with up to 4 worker processes on one machine, in chunks under the 2-hour session limit. Section 9.1 adds 120 designs per core, each evaluated at 8 and 24 cycles, inside the notebook. The CPGA report gives one full 75 × 75 run at about 90 s on four cores, so 240 single-design evaluations per core are small. Pass.
- **Lean.** No finding. Section 9.1 reuses the CPGA mission's settling test and tolerances (rung 2), and no new option or run-file key is added.

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0111 (mine) | minor | team | architect | The two fixes are in. Still wrong: Δ3.4 item 2's old-gene bullet names `specpga`, whose generation 0 holds the frozen design, and B-3.31 still says "on any toybwr version". Optional: Δ3.4 item 10's pointer | reopened (reopen_count 1) |
| F-0134 (new) | polish | team | architect | "Approved on decisions #8 to #18": no decision #18 is named in the three documents | open |
| F-0098, F-0099, F-0117 | minor | team | — | Text confirmed against the triage. Their finders confirm and close. | unchanged |
| F-0105 | minor | team | — | v7 correctly writes no figures. The text update is still owed before check-in 2. | unchanged (in-progress) |
| F-0106, F-0107, F-0112 | minor | team | — | Already closed. The v7 text agrees with their Resolutions. | closed |
