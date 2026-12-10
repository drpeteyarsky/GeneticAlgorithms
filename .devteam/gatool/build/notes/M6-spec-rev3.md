---
id: BN-M6-spec-rev3
type: build-note
author_role: architect
milestone: M6.2
version: 1
status: draft
owner: team
inputs: [D-0010 (A5), SPEC-REV3-DELTA v9, docs/gatool/spec.md revision 2, F-0143]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, technical-writer, liaison]
---
# Build note M6.2: spec revision 3 from delta version 9

## 1. What was done

The developers applied delta version 9 (`01-spec/spec-rev3-delta.md`, `status: approved`) to `docs/gatool/spec.md` (revision 2).  The result is revision 3, which is not committed.  Every new text was cut from the delta file by a script and pasted unchanged.  Each anchor in revision 2 had to occur exactly once, or the script stopped.  However, five pieces of the delta could not be applied as written and are not in revision 3.  F-0186 names them, with options.  F-0187 lists text in revision 3 that the delta leaves out of date or brings in from the delta's own numbering.  No other text of the spec changed.

## 2. Where each delta item landed

"Δn" is a delta section, and "S" a section of spec revision 3.

| Delta item | Operation | Spec revision 3 | Remark |
|---|---|---|---|
| Δ0, items 1 to 15, and the table of Pete's answers | none | none | About the delta, not spec text (D-0010).  Version 9's item 6 fix (F-0143) and item 15 stay in the delta |
| Δ1, status line | first sentence replaced | Status line | The rest of the status line is unchanged, so revision 2's sentences follow the new ones (F-0187, item 4) |
| Δ1, "Add to Section 12", items 6 to 16 | added | S12, after its last paragraph ("Pete also asked ..."), as items 6 to 16 | Item 16 is decision #20 (2026-12-10, check-in 3), new in delta version 9 |
| Δ2.1 | replaced | S2.1, item 3 | |
| Δ2.2, table row | added | Table 3, after `run.data` | |
| Δ2.2, "Command line: ..." | added | Paragraph directly after Table 3 | The delta gives no position.  It is placed next to the table it belongs to |
| Δ2.3 | added | New S6.2, "A Choice of Fresh Fuel Types for One Problem", after the end of revision 2's Section 6 | Section 6 has no 6.1 (F-0187, item 4) |
| Δ2.4, rows E13 to E16 | added | Table 14, after E12 | |
| Δ2.4, "Every one of E13 to E16 ..." | added | First paragraph after Table 14 | |
| Δ2.5 | condition replaced | Table 14, E8 "Condition" cell | The delta's "E8:" label is left out, because the Code column holds it.  The Reason cell is unchanged |
| Δ2.6 | added | S7.3, paragraph after Table 15 | The heading names Section 7.3 but no operation.  Adding the quoted text is the only operation the section allows |
| Δ3.0 | none | none | Reasons for the delta's layout, not spec text |
| Δ3.1 | first clause replaced | Table 1, CP genome row, "What it sets" | The delta's "; ..." keeps the semicolon before the rest of the cell |
| Δ3.2 | seven cells replaced | Table 12, "In the tool" column | The delta's short label "`n_A`, `n_B` in results" is revision 2's row "`n_A`, `n_B` in the CPGA, reference GA and SPECPGA results".  The "Today" column is unchanged |
| Δ3.3 | added | New S6.3, "Fuel Data: Descriptors and Assembly Loadings", after S6.2 | |
| Δ3.4 | added | New S6.4, "The Fresh Genes", after S6.3 | A blank line before item 12 is added so that the list renders.  This is formatting only |
| Δ3.5, row `cp.fresh_gene` | added | Table 8, directly before `cp.sig_fresh` | The delta gives no position.  The row order follows the delta's table |
| Δ3.5, `cp.sig_fresh` | meaning replaced | Table 8 | |
| Δ3.5, sentence after Table 8 | replaced | Sentence after Table 8 | |
| Δ3.6, Table 13 | replaced | Table 13: caption, table and the paragraph "Revision 2 called these two descriptors ..." | |
| Δ3.6, paragraph after Table 13 | replaced | Paragraph after Table 13 ("The CP fresh gene does not depend ...") | Revision 2's "A test with a synthetic three- or four-type data file ..." paragraph is unchanged |
| Δ3.7, E12 and E17 | E12 replaced; E17 added | Table 14, E12 row; E17 after E16 | |
| Δ3.7, "E17, like E13 to E16, ..." | added | Second paragraph after Table 14 | |
| Δ3.7, W6 and W7 | added | Table 15, after W5 | The heading says "add W6", but its table also gives W7, which is applied as given |
| Δ3.8, Table 11 | two rows replaced | Table 11, `cpga` and `specpga` | |
| Δ3.8, "W1 (add)" | added | Table 15, W1 row, after its condition | A full stop now ends revision 2's text, "(Table 2)", so that the added sentence can follow |
| Δ3.8, "[D16] The stored `specpga` results ..." | **not applied** | none | F-0186, item 4.  Its content is in S9.1, item (c) |
| Δ4 | none | none | Note on the delta's numbering |
| Δ5.1, table row | replaced | Table 10, `spe.frozen_design` | |
| Δ5.1, "The default is resolved ..." | added | Paragraph directly after Table 10, before "For example, ..." | |
| Δ6.1, paragraph | replaced | S5.3, the paragraph after Table 6, now four blocks: the layout sentence, the rule paragraph with rules 1 to 3, the rule 3 reasons, and the user-guide sentence | The whole revision 2 paragraph is replaced.  Its last sentence on W3 is gone (F-0187, item 5) |
| Δ6.1, Table 7 | second row replaced | Table 7 | |
| Δ7.1 | added | New S8.4, "Resuming a Run", after S8.3 | |
| Δ7.2 | condition replaced | Table 14, E9 "Condition" cell | The "E9:" label is left out, as for E8.  The Reason cell is unchanged |
| Δ8.1 | **not applied** | none | F-0186, item 2.  S8.2 items 1 and 3 keep "fresh count per type" |
| Δ9.1 | **not applied** | none | F-0186, item 1: no spec section named |
| Δ9.2 | **not applied** | none | F-0186, item 1: no spec section named |
| Δ9.3 | added | S8.2 item 1: ", and a cycle-length flag" after "settling residual" in the per-design list.  The remaining sentences ("`efpd_extrapolated` is true ...") are at the end of item 1 | The delta's leading "..." marks the place of the first part |
| Δ9.4 | **not applied** | none | F-0186, item 3: one sentence for two items |
| Δ10.1 | replaced | S8.2 item 1, history: "feasibility count" now carries its definition | |
| Δ11.1 | added | S8.1: the command after the `--preset ssga` line; in the TOML example, a `[fuel]` table with `fresh_types` after `[run]` | The delta gives no position in either block |
| Δ11.2 | added | S8.2, new item 4, "Failed seeds" | Revision 2's Section 8.2 has items 1 to 3, so this is a new item, as Δ7.1 item 1 cites it |
| Δ11.3 | added | S8.3, items 8 to 11, after item 7 | The delta gives the four tests on one line.  They are split into list lines here, with the text unchanged |
| Δ11.4 | added | End of S9.1, after "... exact reproduction is not required." | Items (a), (b) and (c) are separate paragraphs, with the text unchanged |

## 3. Checks

1. A line comparison of revision 2 with revision 3 shows that the only revision 2 lines changed or removed are the anchors that the table above names.  These are the status line, S2.1 item 3, Table 1's CP row, the S5.3 paragraph, Table 7 row 2, Table 8 `cp.sig_fresh` and the sentence after Table 8, Table 10 `spe.frozen_design`, Table 11's two rows, the seven Table 12 cells, Table 13 with its caption and the paragraph after it, Table 14's E8, E9 and E12, Table 15's W1, and S8.2 item 1.  Every other revision 2 line is unchanged.
2. The decision #20 item that revision 3 adds as S12 item 16 is taken from D-0010's wording.  `log/decisions.md` was not among the inputs of this task, so the developers did not read the decision log itself.
3. No commit was made.  The other modified files in the repo were not touched by this task.

## 4. Known limitations

- Revision 3 does not yet hold Δ8.1, Δ9.1, Δ9.2, Δ9.4 or the unquoted sentence in Δ3.8 (F-0186).  Until F-0186 is resolved, the status line names outputs (per-type fresh counts in Section 8.2) whose rules are not all in Section 8.2.
- Revision 3 carries delta numbering and terms that only the delta defines (F-0187).
