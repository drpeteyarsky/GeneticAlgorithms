---
id: REV-M6-docs
type: review
author_role: qa-reviewer
milestone: M6.3
version: 1
status: draft
owner: team
inputs: [D-0012 (M6.3 part 2, M5.5 confirmations), DOCS-GEN-001 v5 (user guide), DOCS-GEN-002 v6 (programmer's manual), docs/appendices/, GLOSSARY v3, DOCS-GEN-003 v2 (report), TEST-PLAN-001 v6 (C-4, C-6, P-13), TEST-RESULTS-M5 v2, REV-M5, CALC-run_matrix v3, CALC-PRESET-MATCH, CALC-TOYBWR-IDENTITY, BN-M4.4 with its addendum, BN-M4.5, BN-M6-spec-rev3 v3, SPEC-REV3-DELTA v11, docs/gatool/spec.md at 0d2c745 and 1673cee, REV-M4.6, F-0164, F-0174, F-0184, F-0185, F-0199, F-0210 to F-0213, BRIEF-001 v2, UC-001]
visible_to: [team-lead, qa-reviewer, technical-writer, test-engineer, liaison]
---
# QA review REV-M6-docs of the general documentation, the glossary and the report (M6.3 part 2)

Verdict: pass with fixes

No blocker and no major. Three minor docs-gap findings: F-0218 (manual), F-0219 (report), F-0220 (glossary). Each is a text fix.

## Summary (first person)

I reviewed the user guide v5 and the programmer's manual v6 against C-4 (P-13), item by item. I reviewed the glossary v3, and I reviewed the report v2 against C-6 and the notebooks. I confirmed six findings that I raised, and I checked the spec diff of F-0199. The docs are at commit 28baf1f, and the spec is at 0d2c745 and 1673cee. I read text and git history only. I ran no test and no tool command. Where I compared numbers, I used short scripts on the Markdown tables, kept in `/tmp/qa/` outside the repository.

Results:
- **C-4: pass.** Every item of M4.6's list is present in the user guide or the manual. Each use case's good outcome can be followed from the user guide. The voice is Pete's: "the developers", with no "you" or "we" (I checked by grep). F-0164's fix is in, word for word, so I closed it. One gap is in the manual's description of the tests, which still describes them at 73bf5bc (**F-0218**, minor).
- **Glossary: pass with fixes.** Every term has one entry. About 20 terms of art have no entry, three of them from the report's own Appendix B. One citation is wrong (**F-0220**, minor).
- **C-6: pass with fixes.** The report compiles spec Tables 16 to 20, the preset match, the matrix, the demonstrations and the generation-0 improvements. Every number I could trace equals its notebook. It reads "not met" for S§9.2 on 560 and 764 as decision #20 records it, and it has no placeholder. Five tables do not name their parameter set or identifier, and the stored tables do not say why they give no extrapolated count (**F-0219**, minor).
- **Item 4: all five closed:** F-0174, F-0210, F-0211, F-0212 and F-0213.
- **Item 5: pass.** `git diff 0d2c745 1673cee -- docs/gatool/spec.md` holds exactly F-0199's two replacements. The mapping note BN-M6-spec-rev3 v3 lists the edit.

## Spec compliance

### C-4: user guide v5 and programmer's manual v6 against M4.6's list

REV-M4.6 checked user guide v2/v3 and manual v2/v3 against the code at 73bf5bc. Since then, the product code has not changed: Results M5 v2 records `git diff --quiet 73bf5bc 37af2ca -- gatool ssga toybwr` exiting 0. So I reread every item in the current text, and I read `git diff d88b22f HEAD` of the two documents to see what changed after REV-M4.6's confirmation. The changes since then are the following:
- the F-0164 sentence;
- the measured per-seed times;
- the spec Section 9.2 status lines;
- the citations moved to spec revision 3's numbers;
- in the manual, Appendices A to K and Appendix J as whole listings.

None of them touches a command, option, parameter, error, warning or printed line.

| C-4 item | Where | Result |
|---|---|---|
| Every command | UG 5.1 to 5.5 (`list`, `check`, `run`, `compare`); PM 3.3 | Match |
| Every option | UG 5.4 table and quoted `run --help`; `compare` in UG 5.5 | Match (unchanged since REV-M4.6) |
| Every parameter | UG 6.2 to 6.9 against spec Tables 3 to 10 | Match (unchanged since REV-M4.6) |
| Every error | UG 13.1: E1 to E17, E12 (c) retired; the set equals spec Table 14's | Match |
| Every warning | UG 13.2: W1 to W7; equals spec Table 15's | Match |
| Every module | PM 3.1 to 3.10 (the ten modules of `gatool/`), 3.11 (driver), 5 (`ssga/`), Appendices A to K | Match. P-9 (Results M5 v2, stage 2) checks the listings and ranges; I did not repeat it |
| Rule 3 worked example | UG 10.2 | Match; now cites spec Section 5.3 |
| Resume | UG 11.1 to 11.4; PM 7 | Match |
| Selection (also `["A", "B"]`) | UG 7.2, 7.3 | Match |
| Loading gene and generation 0 | UG 7.6 | Match. The quote of spec Section 6.4 item 2 equals spec revision 3 word for word (script: all 5 quoted lines found verbatim) |
| W7 | UG 7.5 | Match |
| Old gene | UG 3.2, 7.7 | Match |
| W6 | UG 7.8 | Match |
| Extrapolation and accuracy | UG 9.1 to 9.3 | Match. The quote of spec Section 8.5.1 equals spec revision 3 word for word (script: 5 of 5 lines); the follow-on sentence names the right sections (8.2 and 8.5.2) |
| `specpga`'s verification | UG 12; PM 13 | Match (t −0.90 to +0.85; +0.10 to −1.43 SE; 9 of 10 extrapolated, as BN-M4.4 and CALC-PRESET-MATCH Cell R1) |
| Import-order rule | UG 5.6; PM 8 | Match |
| F-0100's items | UG 8.2 to 8.4, 11, 15 item 12; PM 3.8 | Present, unchanged since REV-M4.6 |
| F-0164 | UG 11.4; PM 3.11 | Fixed with the Expected wording; **closed** |
| Spec Section 9.2 status | UG 12, 15 item 2; PM 13 | "do not meet ... for any combination ... decision #20", which agrees with spec Section 12 item 16 |
| Measured per-seed times | UG 11.4; PM 3.11 | Equal to CALC-run_matrix v3 Section 7.3 and its Section 7.2 means (for example, 560 `ref`, `af` and `ss` average 9.14 min; 7.55 to 11.79 min on 560; 13.90 to 21.65 min on 764) |

**Use cases (each good outcome can be followed from the user guide):**
- **UC-001.** UG 14.1, 4 and 8 give the run, the run files and the summary. The run file carries `model_version` (UG 8.2). The mistakes (no `--workers`, E9) are named.
- **UC-002.** UG 14.2 gives W1 on the larger core and the run. E1 is named.
- **UC-003.** UG 14.3 gives `--set` and TOML, W3, the record in `config` (UG 8.2), E6 and E11.
- **UC-004.** UG 14.4 and 7.2 to 7.10 cover both genomes over the selection (UG 7.3, 7.10) and the per-type counts. E13, E17 and E15 are named.
- **UC-005.** UG 14.5 and 8.4 cover the table blocks, Welch t, the generation table and the figure, and the refusal of mixed identifiers.
- **UC-006.** UG 10.1 gives W3, and `valid` in every cycle.

**Voice.** Neither document uses "you", "your", "we" or "our". The only standalone "I" is the Appendix I row of the manual. Both say "the developers". I found no change since REV-M4.6 that breaks AC-7's voice.

**Gap (F-0218).** The manual's Sections 11 and 12 describe the tests and the register at 73bf5bc. The shipped tests differ:
- `fuel3.toml` is gone (37af2ca), and register row 4's marker is now at `tests/gatool/test_validation.py:123`;
- `test_plan_m5.py` (87 nodes) has no row;
- the suite count at 37af2ca is 656, not 569.

The source for all of this is Results M5 v2 and test plan v6. Section 12 sends a reader to a file that does not exist.

### Glossary v3

- **Once each.** No term has two entries, and terms that are close to each other (settled and settling test; selection and `fresh_types`; pickable and unpickable) are kept apart with cross-references.
- **Accuracy.** The entries I traced agree with their sources:
  - the bar 781.9015, margin −1.3142 and window-end line 781.2613 (run_matrix 7.5);
  - fitness elite 784.8019 against reported 782.684 (run_matrix 7.5, report Table 13);
  - settled 4 of 120 on 560;
  - over the PBPR limit, 10 of 10 on 764;
  - per-seed time 9.14 min;
  - seed-hours, about 56;
  - the old cap, 880.43 EFPD.
  The spec sections that the "Source:" notes cite for old cap, default model, depletion window, snap order and fresh type of the problem all use the term.
- **Gaps (F-0220).**
  - About 20 terms of art have no entry, among them reference genome, Region 0 to 3, the three heuristics, batch map, equilibrium cycle, never-silent mutation, D_max, gene group, stage, fresh slice, frozen design, frozen shuffle, CP reference state, appeal elite, asymmetric form, selection fitness, data file, fuel table, run file and summary.
  - Report v2 also proposes three terms that v3 lacks: seed scatter, standard error and generation offset.
  - "Data-file order" cites spec Section 6.3, which does not use the term.
  - The report's Appendix A still names "GLOSSARY v2".

### C-6: the report v2 against the notebooks

| C-6 item | Report | Source | Result |
|---|---|---|---|
| Spec Section 10.2, Tables 16 to 19 | Tables 3 to 6 | spec revision 3 | Data rows equal the spec's, byte for byte (script) |
| Spec Table 20 | Table 7 | spec Table 20; run_matrix 7.3 | Equal; M4.5 columns equal 7.3; ranges agree with 7.2 |
| Freeze checks | Table 8 | BN-M4.4 steps 2, 3 (a); toybwr_identity | Equal (64,360 / 63,308 / 1,052 rows; 880.49 to 1194.48 EFPD) |
| Preset match (FZ-3b, FZ-4) | Tables 9, 9a, Section 4.2 | CALC-PRESET-MATCH Cell R1, R2 | Every t, offset, mean and SD equal; `specpga` 9 of 10 extrapolated, with seeds; 561 passed on 88d908d equals BN-M4.4 step 5 |
| The matrix (C-1) | Tables 10 to 16 | the committed compare tables | Not among my inputs (see below). Extrapolated counts equal run_matrix 7.2 for all 36 rows (script) |
| Demonstrations (C-2) | Tables 17, 18, 18a | run_matrix 7.7 cell (b); compare table | Table 18a equals cell (b) in all 25 t values. Table 18's F_ref, EFPD, cost, PBPR and SDM (mean ± SD) equal cell (b)'s for all 8 rows. Extrapolated counts equal 7.2 |
| S§9.2 verdict, parts 2 to 4 | Tables 19 to 23 | run_matrix 7.5 | All cells equal (script, 0 differences over 12 × 2 cores per table) |
| Generation-0 improvement | Tables 24, 25 | run_matrix 7.5 part 5; 7.7 cell (a) | All cells equal; 764 `cp+af` seed 0 negative, as 7.5 gives. Table 12's generation-0 and generation-75 columns equal Table 24 rounded to three decimals |
| Each table: parameter set, one identifier, extrapolated count | captions | – | Present for Tables 9 to 18a, 24 and 25. Missing for Tables 7 and 19 to 22. Tables 3 to 6 give no count and no reason (**F-0219**) |
| `specpga` with its extrapolated count | Table 9, Section 4.2 | Cell R1, R2 | Present |
| S§9.2 on 560 and 764 reads "not met" (decision #20) | Section 1, 7.1, Table 19 | spec Section 12 item 16; run_matrix 7.5 | "not met" in all 24 cells; Section 7.1 cites decision #20, option A; settling is reported as a measurement, as the decision asks |
| Every number names its source | every table and its prose | – | Every table has a "Source:" line, and the prose that follows a table uses that table's figures. The figures I checked in the prose all equal their sources: 235 of 236 and 130 (run_matrix 8 item 3); residuals 0.08 to 8.2 and 0.01 to 0.56; 56, 19.7, 36.5, 14.6 and 15.8 hours; +14 to +52; +1.39 to +5.34; 795.7719 to 799.9702; SD ranges 1.5574 to 2.3328 and 0.9685 to 1.0953 |
| No placeholder | – | grep | None; Section 10 item 9 says so and names F-0204 as an open request, not a placeholder |
| Glossary appendix | Appendix A | – | Present; names v2 (F-0220, item 3) |

**What I could not check.** The values in Tables 10, 11 and 13 to 16 come from the committed compare tables. These are `results/gatool/<block>/comparison/comparison.txt` at 981212c, and they are not among my inputs. I checked these tables only where a notebook gives the same quantity:
- the extrapolated counts (all 36 rows);
- the default rows `ref`, `cp` and `cp+ss+spe` (cell (b), 5 figures each);
- generation 0 and generation 75 of Table 12 (cell (a)).

All of these agree. Test plan C-6 gives the Test Engineer the spot-check of numbers, and that check should cover these tables. I also could not check REV-M4.5's items, which report Sections 2.4 and 7.4 cite (410 files with 0 problems; 511 cells), because REV-M4.5 is not among my inputs.

### Item 4: confirmations by reading

| Finding | What I read | Result |
|---|---|---|
| F-0174 | Test plan v6: T19 and T29 Steps and Expected; C-3 row; Results M5 v2, M5.5 rows T19 and T29 | **Closed** |
| F-0210 | Results M5 v2: M5.2 P-8 row (reading for 2c and 6g; F-0182 for row 4; F-0174 and the P-1 map for 1b and 1f; Finding column), AC-9 row; M5.5 P-8 rerun and AC-9 line | **Closed** |
| F-0211 | Results M5 v2: T37 row; P-1 step 2's pointer; Appendix A (52 id rows, counted) | **Closed** |
| F-0212 | Results M5 v2: T5 (20 passed, 3 skipped), T36 (282 passed, 3 skipped, all named), the sentence above the P-1 table | **Closed** |
| F-0213 | Results M5 v2: Summary and AC-6 row use "not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed)" | **Closed** |

### Item 5: the spec diff of F-0199 (read only)

- `git diff 0d2c745 1673cee` changes one file, `docs/gatool/spec.md`, and one line, S6.4 item 10.
- A character comparison of the two commits finds exactly two edits: "Section 11, item 4 (c)" becomes "Section 9.1, item (c)", and "Section 11, item 4 (b)" becomes "Section 9.1, item (b)".
- Making those two replacements on 0d2c745 gives 1673cee exactly.
- BN-M6-spec-rev3 v3 lists the edit in four places: its version line, the Δ3.4 row, the "Δ12, edit 9" row, and "Placements for Pete" item 15. Delta v11 Section 0 records edit 9 as well.
- One stale line: the note's version line and F-0199's Resolution both say "not committed". That was true when they were written; the Liaison has since committed the spec at 1673cee. This needs no fix by the team, and I raise no finding on it.

## Quality and security

The documents contain no secrets, credentials or personal data, and they show no command that writes outside a folder the user names. The report states its limitations: settling, extrapolation, the thermal limit, ten seeds, two fresh types and the measuring setup.

## House standards (docstrings, voice, terms)

- **Voice.** All three documents are in Pete's voice with "the developers". The report and the user guide open with "The purpose of the current work is". The manual does too.
- **Terms.** All three define their key terms where they first appear, but the glossary misses about 20 (F-0220).
- **Docstrings.** This is not a code delivery, so docstrings are out of scope.

## Notebook audit (reproduced: not assigned)

I did not rerun any notebook. I audited the report against CALC-run_matrix v3 (Sections 7.2, 7.3, 7.5, 7.6, 7.7, 8), CALC-PRESET-MATCH (Cells R1, R2) and CALC-TOYBWR-IDENTITY / BN-M4.4 (steps 2 and 3). Every figure the report takes from them is equal.

## Test coverage

This review adds no tests. P-13 (C-4) and C-6 are review checks, and I ran them as this file records. C-5 (P-9) passes under Results M5 v2, stage 2, and I relied on it for the listings and line ranges. F-0218 records that the manual does not yet describe the test files added at M5.

## Load and lean (the load I assumed; lean findings)

- **Load.** I assumed one reader of each document and one user who runs the tool. No load issue applies to documentation.
- **Lean.** No lean finding applies. The report's Appendix B duplicates the glossary for 13 terms, and F-0220 item 3 asks to cut it.

## Findings raised

- **F-0218** (minor, docs-gap, documentation, technical-writer): programmer's manual Sections 11 and 12 describe the tests at 73bf5bc. `fuel3.toml` and its marker are gone, and the row-4 marker is now at `test_validation.py:123`. `test_plan_m5.py` and the M5 scripts are not listed, and the suite count is old.
- **F-0219** (minor, docs-gap, documentation, technical-writer): report Tables 7 and 19 to 22 do not name their parameter set or identifier, and Tables 19 to 22 do not give or point to an extrapolated count. Tables 3 to 6 do not say that the stored runs carry no flag.
- **F-0220** (minor, docs-gap, documentation, technical-writer): about 20 terms of art are missing from glossary v3, including three from report Appendix B. The "Data-file order" entry has a wrong citation. Report Appendix A names GLOSSARY v2.
- **Closed:** F-0164, F-0174, F-0210, F-0211, F-0212, F-0213 (dated lines in each finding).
- F-0221 is not used.
