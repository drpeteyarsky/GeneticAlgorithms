---
id: BN-M6-spec-rev3
type: build-note
author_role: architect
milestone: M6.2
version: 4
status: draft
owner: team
inputs: [D-0016 (decision 26, F-0209), SPEC-REV3-DELTA v12, F-0209, decision 26 (2026-12-10), docs/gatool/spec.md second spec commit 1673cee, D-0012 (F-0199, option A), SPEC-REV3-DELTA v11, F-0199, docs/gatool/spec.md first spec commit 0d2c745, D-0011 (F-0186, F-0187 rulings), SPEC-REV3-DELTA v10, D-0010 (A5), SPEC-REV3-DELTA v9, docs/gatool/spec.md revision 2, F-0143, F-0186, F-0187]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer, liaison]
---
# Build note M6.2: spec revision 3 from delta version 10

Version 2 (D-0011).  The developers applied delta version 10's new and changed items to revision 3.  Every row of Section 2 now lands in the spec, or is a note by the delta's own marking.  Section 5 lists each placement and editorial edit for Pete's walk-through.

Version 3 (D-0012).  Delta version 11 adds one editorial edit, Δ12 edit 9 (F-0199, option A).  The developers applied it to revision 3 after its first commit (0d2c745), and nothing else.  `git diff 0d2c745 -- docs/gatool/spec.md` shows exactly its two replacements, in S6.4 item 10.  The spec is not committed.

Version 4 (D-0016).  Delta version 12 adds one editorial edit, Δ12 edit 10 (F-0209), which Pete confirmed in decision 26 (2026-12-10).  The developers applied it to revision 3 after its second commit (1673cee), and nothing else.  `git diff 1673cee -- docs/gatool/spec.md` shows exactly its two replacements, in Table 8 (row `cp.mutation`) and in S10.2 (the sentence after Table 19).  The spec is not committed.

## 1. What was done

Version 1 (D-0010).  The developers applied delta version 9 (`01-spec/spec-rev3-delta.md`, `status: approved`) to `docs/gatool/spec.md` (revision 2).  The result is revision 3, which is not committed.  Every new text was cut from the delta file by a script and pasted unchanged.  Each anchor in revision 2 had to occur exactly once, or the script stopped.  However, five pieces of the delta could not be applied as written and were left out.  F-0186 named them, with options.  F-0187 listed text in revision 3 that the delta left out of date or brought in from the delta's own numbering.

Version 2 (D-0011).  The Team Lead ruled on F-0186 and F-0187 in D-0011.  The developers wrote the rulings into delta version 10, which places text and makes editorial edits only (delta Section 0, item 16, and the new delta Section 12).  Then they applied version 10's new and changed items to revision 3 by a script (`_runs/D-0011-architect-c1/scripts/apply_spec.py`), and nothing else.  The script cuts each quoted block from the delta file, or checks that each inserted string occurs in the delta word for word, and stops if any spec anchor does not occur exactly once.  Revision 3 is still not committed.

## 2. Where each delta item landed

"Δn" is a delta section, and "S" a section of spec revision 3.

| Delta item | Operation | Spec revision 3 | Remark |
|---|---|---|---|
| Δ0, items 1 to 16, and the table of Pete's answers | none | none | About the delta, not spec text (D-0010).  Item 16 records version 10 |
| Δ1, status line | first sentence replaced; its "Revision 3 adds ..." sentence then moved (Δ12, edit 1) | Status line | Version 2: the status line now reads: the status sentence, revision 2's sentences, then "Revision 3 adds ..." at the end (F-0187, item 4) |
| Δ1, "Add to Section 12", items 6 to 16 | added | S12, after its last paragraph ("Pete also asked ..."), as items 6 to 16 | Item 16 is decision #20 (2026-12-10, check-in 3), new in delta version 9 |
| Δ2.1 | replaced | S2.1, item 3 | |
| Δ2.2, table row | added | Table 3, after `run.data` | Table 3's caption now names `[fuel]` (Δ12, edit 3) |
| Δ2.2, "Command line: ..." | added | Paragraph directly after Table 3 | The delta gives no position.  It is placed next to the table it belongs to |
| Δ2.3 | added | New S6.2, "A Choice of Fresh Fuel Types for One Problem", after the end of revision 2's Section 6 | Version 2: item 6 reads "(Section 8.5 covers cycle lengths past the window)" (delta version 10; F-0186, item 1).  Revision 2's Section 6 text is now S6.1 (Δ12, edit 4) |
| Δ2.4, rows E13 to E16 | added | Table 14, after E12 | |
| Δ2.4, "Every one of E13 to E16 ..." | added | First paragraph after Table 14 | |
| Δ2.5 | condition replaced | Table 14, E8 "Condition" cell | The delta's "E8:" label is left out, because the Code column holds it.  The Reason cell is unchanged |
| Δ2.6 | added | S7.3, paragraph after Table 15 | The heading names Section 7.3 but no operation.  Adding the quoted text is the only operation the section allows |
| Δ3.0 | none | none | Reasons for the delta's layout, not spec text |
| Δ3.1 | first clause replaced | Table 1, CP genome row, "What it sets" | The delta's "; ..." keeps the semicolon before the rest of the cell |
| Δ3.2 | seven cells replaced | Table 12, "In the tool" column | The delta's short label "`n_A`, `n_B` in results" is revision 2's row "`n_A`, `n_B` in the CPGA, reference GA and SPECPGA results".  The "Today" column is unchanged, except the dated status note of Δ12, edit 6 |
| Δ3.3 | added | New S6.3, "Fuel Data: Descriptors and Assembly Loadings", after S6.2 | |
| Δ3.4 | added | New S6.4, "The Fresh Genes", after S6.3 | A blank line before item 12 is added so that the list renders.  This is formatting only.  Version 2: item 10 reads "(Section 8.5)" (F-0186, item 1), and item 2 no longer ends with "(Wording limited ... F-0111.)", which delta version 10 keeps as a note (F-0187, item 2).  Version 3: item 10 reads "Section 9.1, item (c)" and "Section 9.1, item (b)" (Δ12, edit 9; F-0199) |
| Δ3.4, note after the quoted text (version 10) | none | none | A note to the reader by the delta's own marking (F-0187, item 2) |
| Δ3.5, row `cp.fresh_gene` | added | Table 8, directly before `cp.sig_fresh` | The delta gives no position.  The row order follows the delta's table |
| Δ3.5, `cp.sig_fresh` | meaning replaced | Table 8 | |
| Δ3.5, sentence after Table 8 | replaced | Sentence after Table 8 | |
| Δ3.6, Table 13 | replaced | Table 13: caption, table and the paragraph "Revision 2 called these two descriptors ..." | |
| Δ3.6, paragraph after Table 13 | replaced | Paragraph after Table 13 ("The CP fresh gene does not depend ...") | Revision 2's "A test with a synthetic three- or four-type data file ..." paragraph is unchanged |
| Δ3.7, E12 and E17 | E12 replaced; E17 added | Table 14, E12 row; E17 after E16 | |
| Δ3.7, "E17, like E13 to E16, ..." | added | Second paragraph after Table 14 | |
| Δ3.7, W6 and W7 | added | Table 15, after W5 | The heading says "add W6", but its table also gives W7, which is applied as given |
| Δ3.8, Table 11 | two rows replaced | Table 11, `cpga` and `specpga` | Version 10's heading names both operations |
| Δ3.8, "W1 (add)" | added | Table 15, W1 row, after its condition | A full stop now ends revision 2's text, "(Table 2)", so that the added sentence can follow |
| Δ3.8, "[D16] The stored `specpga` results ..." | none | none | Version 2: a note to the reader by the delta's own marking (version 10; F-0186, item 4).  Its content is in S9.1, item (c) |
| Δ4 | none | none | Note on the delta's numbering |
| Δ5.1, table row | replaced | Table 10, `spe.frozen_design` | |
| Δ5.1, "The default is resolved ..." | added | Paragraph directly after Table 10, before "For example, ..." | |
| Δ6.1, paragraph | replaced | S5.3, the paragraph after Table 6, now four blocks: the layout sentence, the rule paragraph with rules 1 to 3, the rule 3 reasons, and the user-guide sentence | The whole revision 2 paragraph is replaced.  Its last sentence on W3 is gone; W3's row in Table 15 still says it, so no action (F-0187, item 5) |
| Δ6.1, Table 7 | second row replaced | Table 7 | |
| Δ7.1 | added | New S8.4, "Resuming a Run", after S8.3 | |
| Δ7.2 | condition replaced | Table 14, E9 "Condition" cell | The "E9:" label is left out, as for E8.  The Reason cell is unchanged |
| Δ8.1 | added | S8.2, after item 4: the lead-in paragraph "**Fresh counts per type.**", then the four bullets | Version 2 (F-0186, item 2).  Items 1 to 3 are unchanged and keep "fresh count per type" |
| Δ9.1 | added | New S8.5, "Extrapolated Cycle Lengths", after S8.4, as S8.5.1, "How the Toy Model Gives a Cycle Length Past Its Window" | Version 2 (F-0186, item 1).  Its references read "Section 8.5.2" and "Section 8.2", as delta version 10 gives them |
| Δ9.2 | added | S8.5.2, "Which Figures Use the Cycle Length", after S8.5.1 | Version 2 (F-0186, item 1) |
| Δ9.3 | added | S8.2 item 1: ", and a cycle-length flag" after "settling residual" in the per-design list.  The remaining sentences ("`efpd_extrapolated` is true ...") are at the end of item 1 | The delta's leading "..." marks the place of the first part |
| Δ9.4 | added | End of S8.2 item 3, once | Version 2 (F-0186, item 3) |
| Δ10.1 | replaced | S8.2 item 1, history: "feasibility count" now carries its definition | |
| Δ11.1 | added | S8.1: the command after the `--preset ssga` line; in the TOML example, a `[fuel]` table with `fresh_types` after `[run]` | The delta gives no position in either block |
| Δ11.2 | added | S8.2, new item 4, "Failed seeds" | Revision 2's Section 8.2 has items 1 to 3, so this is a new item, as Δ7.1 item 1 cites it |
| Δ11.3 | added | S8.3, items 8 to 11, after item 7 | The delta gives the four tests on one line.  They are split into list lines here, with the text unchanged |
| Δ11.4 | added | End of S9.1, after "... exact reproduction is not required." | Items (a), (b) and (c) are separate paragraphs, with the text unchanged |
| Δ12, edit 1 | sentence moved | Status line: "Revision 3 adds ..." now follows revision 2's last sentence, "... (hardening, tests and documentation)." | Version 2 (F-0187, item 4) |
| Δ12, edit 2 | status note added | End of S2.2, item 1 | Version 2.  Revision 2's words are kept |
| Δ12, edit 3 | caption replaced | Table 3 caption: "`[run]`, `[fuel]` and `[ga]`" | Version 2 |
| Δ12, edit 4 | heading added | "### 6.1 Generalizing Fuel Types A and B", directly under the Section 6 heading | Version 2.  Revision 2's Section 6 text is now S6.1 |
| Δ12, edit 5 | status note added | S6.1, a paragraph after the opening paragraph, before Table 12 | Version 2.  Revision 2's opening paragraph is kept |
| Δ12, edit 6 | status note added | Table 12, `DESIGN_UD` row, end of the "Today" cell | Version 2.  Revision 2's words are kept |
| Δ12, edit 7 | heading replaced | S12 heading: "Pete's Decisions (2026-12-08 to 2026-12-10)" | Version 2 |
| Δ12, edit 8 | status note added | End of S13, item 1 | Version 2.  Revision 2's words are kept |
| Δ12, edit 9 | two references replaced | S6.4 item 10: "Section 9.1, item (c)" and "Section 9.1, item (b)" | Version 3 (F-0199, option A).  Made after the first spec commit, 0d2c745 |
| Δ12, edit 10 | two phrases replaced | Table 8, row `cp.mutation`: "(CPGA revision 3)" and "(CPGA revisions 1 and 2)"; S10.2, the sentence after Table 19: "(CPGA revision 2)", "reproduces CPGA revision 3" and "reproduces CPGA revision 2" | Version 4 (F-0209, decision 26).  Made after the second spec commit, 1673cee.  Table 19's row label "CPGA (revision 2)" is unchanged |

## 3. Checks

1. Version 1: a line comparison of revision 2 with revision 3 showed that the only revision 2 lines changed or removed were the anchors that the table above names.
2. Version 2: a line comparison of revision 2 (`git show HEAD:docs/gatool/spec.md`) with revision 3 as it now stands (`scripts/check_rev2.py` in the run folder) finds five more revision 2 lines that are not present word for word.  Three of them (S2.2 item 1, S8.2 item 3 and S13 item 1) are still held whole inside the new line, with text added at the end.  The other two are the Table 3 caption and the S12 heading, which the Team Lead ruled to replace (Δ12, edits 3 and 7).  No revision 2 requirement was deleted or reworded.
3. Every text that version 2 inserted was cut from delta version 10, or checked to occur in it word for word, by the script.
4. Version 1: the decision #20 item that revision 3 adds as S12 item 16 is taken from D-0010's wording.  `log/decisions.md` was not among the inputs of either task, so the developers did not read the decision log itself.
5. No commit was made.  The other modified files in the repo were not touched by this task.

## 4. Known limitations

- Version 3: S6.4 item 10 no longer cites the delta numbers "Section 11, item 4 (c)" and "Section 11, item 4 (b)".  Δ12 edit 9 replaced them with "Section 9.1, item (c)" and "Section 9.1, item (b)" (F-0199, closed).
- F-0187 item 3: the terms that only delta Section 0 item 7 defines ("old cap", "default model", "snap order", "depletion window", "fresh type of the problem" and "data-file order") are not defined in the spec.  The glossary, version 3, defines them (D-0011, assignment D1).

## 5. Placements for Pete

Pete confirms these at the M6 walk-through.  None changes a meaning.

1. Delta Sections 9.1 and 9.2 go in a new Section 8.5, "Extrapolated Cycle Lengths", as Sections 8.5.1 and 8.5.2.
2. The references to that text now read "Section 8.5" (Sections 6.2 item 6 and 6.4 item 10), "Section 8.5.2" and "Section 8.2" (in Section 8.5.1).
3. The four per-type fresh-count rules go after Section 8.2 item 4, under "**Fresh counts per type.**"; items 1 to 3 are unchanged.
4. The extrapolated-count sentence goes once, at the end of Section 8.2 item 3 (the compare table).
5. The [D16] sentence after the W1 text stays in the delta as a note; Section 9.1 (c) already says it.
6. The delta note "(Wording limited ... F-0111.)" leaves Section 6.4 item 2.
7. The status line now ends with the "Revision 3 adds ..." sentence, after revision 2's sentences.
8. Section 2.2 item 1 gets a dated status note: toybwr 2.1.0 has the descriptors, and 2.2.0 adds loadings.
9. Table 3's caption names `[fuel]`.
10. Revision 2's Section 6 text gets the heading "6.1 Generalizing Fuel Types A and B".
11. Section 6.1 gets a dated status note after its opening paragraph: the planned toybwr update came as 2.1.0 and 2.2.0.
12. Table 12's `DESIGN_UD` "Today" cell gets a dated status note: the data files now hold the values as numbers.
13. Section 12's heading becomes "Pete's Decisions (2026-12-08 to 2026-12-10)".
14. Section 13 item 1 gets a dated status note: "this revision" is revision 2.
15. Section 6.4 item 10 now cites "Section 9.1, item (c)" and "Section 9.1, item (b)" in place of the delta numbers "Section 11, item 4 (c)" and "Section 11, item 4 (b)" (F-0199).
16. Table 8 (row `cp.mutation`) and Section 10.2 (the sentence after Table 19) now say "CPGA revision 3", "CPGA revisions 1 and 2" and "CPGA revision 2" where they name revisions of the CPGA, not of the spec (F-0209).  Confirmed by Pete in decision 26 (2026-12-10).
