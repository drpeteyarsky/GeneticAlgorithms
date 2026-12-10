---
id: REV-M6-docs
type: review
author_role: qa-reviewer
milestone: M6.3
version: 5
status: draft
owner: team
inputs: [D-0015 (group K closeout: F-0249 and C-4 on the whitespace edits), DOCS-GEN-001 v8 (user guide), DOCS-GEN-002 v10 (manual), GLOSSARY v7, F-0249, F-0224, commits 5255b47 and b0a6184 (read only), D-0015 (M6.3 confirmations: F-0244 and C-4 on the changed text), DOCS-GEN-003 v5 (report), DOCS-GEN-001 v7 (user guide), DOCS-GEN-002 v9 (manual), GLOSSARY v6, docs/appendices/ (make_listings.py, PM-J.md), F-0241, F-0242, F-0243, F-0244, commits 1a02008 and 5255b47 and 73bf5bc (ssga/cpga.py) (read only), D-0014 (M6.3 confirmations and calculation audit, N2), DOCS-GEN-003 v4 (report), DOCS-GEN-001 v6 (user guide), DOCS-GEN-002 v8 (manual), GLOSSARY v5, CALC-run_matrix v5, TEST-PLAN-001 v8 (P-9), F-0230, F-0233, F-0236, F-0237, tests/gatool/check_listings.py at e8460ad and db54290, commits 981212c, 1a02008 and 73bf5bc (ssga/cpga.py) (read only), docs/gatool/spec.md at 1673cee (Table 20), D-0013 (M6.3 confirmations and calculation audit), DOCS-GEN-003 v3 (report), DOCS-GEN-002 v7 (manual), GLOSSARY v4, DOCS-GEN-001 v5, CALC-run_matrix v4, TEST-PLAN-001 v7 (P-9), TEST-RESULTS-M5 v2, F-0204, F-0205, F-0215, F-0218 to F-0220, F-0229, F-0231, tests/gatool/check_listings.py at 5a6748e and e8460ad, commits 37af2ca, 981212c and b3da7a8 (read only), D-0012 (M6.3 part 2, M5.5 confirmations), DOCS-GEN-001 v5 (user guide), DOCS-GEN-002 v6 (programmer's manual), docs/appendices/, GLOSSARY v3, DOCS-GEN-003 v2 (report), TEST-PLAN-001 v6 (C-4, C-6, P-13), TEST-RESULTS-M5 v2, REV-M5, CALC-run_matrix v3, CALC-PRESET-MATCH, CALC-TOYBWR-IDENTITY, BN-M4.4 with its addendum, BN-M4.5, BN-M6-spec-rev3 v3, SPEC-REV3-DELTA v11, docs/gatool/spec.md at 0d2c745 and 1673cee, REV-M4.6, F-0164, F-0174, F-0184, F-0185, F-0199, F-0210 to F-0213, BRIEF-001 v2, UC-001]
visible_to: [team-lead, qa-reviewer, technical-writer, test-engineer, liaison, release-manager]
---
# QA review REV-M6-docs of the general documentation, the glossary and the report (M6.3 part 2)

Version 5 (2026-12-10, D-0015 group K) adds the section "Group K closeout (2026-12-10)" at the end. It closes F-0249 and gives the overall verdict for the M6 docs: **pass**. Nothing above that section has changed since version 4.

Version 4 (2026-12-10, D-0015) adds the section "D-0015 confirmations (2026-12-10)" at the end, with its own verdict, **pass with fixes**. Nothing above that section has changed since version 3.

Version 3 (2026-12-10, D-0014) adds the section "D-0014 confirmations (2026-12-10)" at the end, with its own verdict, **pass with fixes**. Nothing above that section has changed since version 2.

Version 2 (2026-12-10, D-0013) adds the section "D-0013 confirmations (2026-12-10)" at the end, with its own verdict, **pass with fixes**. Nothing above that section has changed since version 1.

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

## D-0013 confirmations (2026-12-10)

Verdict (version 2): pass with fixes

No blocker or major problem. I closed F-0218, F-0219 and F-0220. The F-0204 cell of CALC-run_matrix v4 reproduces at every printed digit. The parts of report v3 that changed equal the notebook. I raised one new minor finding (F-0236, the P-9 script) and one polish finding (F-0237, a repeated phrase in the manual). I did not close F-0215, because its finder closes it. My reading of its diff is in item 4 below.

### Summary (first person)

I did four things:
1. I read the three fixes the Writer made for my M6.3 findings.
2. I reran the new notebook cell in my own detached worktree.
3. I applied C-6 to the parts of the report that changed.
4. I read the `check_listings.py` diff against F-0215 and P-9.

Environment:
- Worktrees: `/home/user/gatool-proto/qa-d0013-j2/wt-981` at 981212c and `/home/user/gatool-proto/qa-d0013-j2/wt-e84` at e8460ad, both made with `git worktree add --detach`. `git status --porcelain` was empty in both before and after every run.
- Software: Python 3.13.18, numpy 2.5.3 and scipy 1.18.1, the versions in the notebook's Section 9.
- Scripts: I took `welch_ref.py` and `times_s.py` from the text printed in the notebook, and did not use the Engineer's run folder. They are in `/home/user/gatool-proto/qa-d0013-j2/scripts/`, with outputs in `.../out/` and `.../out/run2/`.

The documents I read are at b3da7a8. The workspace files are the same as that commit; `git status` is clean. I committed nothing.

### 1. Confirmations by reading

| Finding | What I read | Result |
|---|---|---|
| F-0218 (manual Sections 11 and 12) | Manual v7, Sections 11, 12 and 13, against `git ls-tree` and `git show` of `tests/gatool/` at 37af2ca, and `git grep -n "shortcut:"` at 73bf5bc and 37af2ca; `test_plan_m5.py` docstring and tests at 37af2ca; the usage lines of `check_s92.py` and `check_listings.py` at 37af2ca; Results M5 v2 (P-1 steps 1 and 4) | **Closed.** `data/` holds only `bwr_toy_data_3types.json`. Row 4's marker is at `test_validation.py:123`, and that line holds the comment. All 11 register markers are at the lines the manual gives. The `test_plan_m5.py` row matches the file (T21 to T37, ED-8, ED-9, T5's rule-3 check, the skips, T29 and T37). 656 passed, 6 skipped and 5 deselected in 1083 s with 2 workers equals Results M5 v2. Both script rows match their usage lines |
| F-0219 (report captions, Section 3.1, sweep) | Report v3, all 27 captions (Tables 1 to 26, 9a, 18a, 18b) and Section 3.1; UG Section 8.4 item 3; run_matrix v4 Section 7.5 part 4 | **Closed.** Tables 19 to 22 give the parameter set, both identifiers and the pointer to Tables 14 and 16. "The same at 8 and at 24 cycles" equals part 4, where the stored flag and the flags at 8 and 24 cycles agree in all 24 rows. Table 7 and the Section 3.1 sentence are as F-0219 asked. The Writer's sweep list matches every caption: each gives P, I and X, or says why one does not apply |
| F-0220 (glossary v4, report Appendices A and B) | Glossary v4 diff against v3; spec revision 3 Sections 3, 5.2, 5.3, 5.5 to 5.7, 6.2, 6.4, 10.3 and 11; UG Sections 3.4, 8.1 to 8.3 and 10.2; PM Sections 7 and 10; report v3 Section 4.2 and Appendix A; report v2 Appendix B at 28baf1f | **Closed.** All 25 new entries cover every term in item 1, plus seed scatter, SE and generation offset. Each agrees with the place it is defined, examples included: `top_k_elite` 10; w_minus 160 and x_c 0.5; `cp.dmax` 2.0; 20 draws and 10 parts; the debut at 25; (25, 25, 10) to (26, 24, 10); regions 8, 8, 0 and 44; SE 0.1857 is consistent with −1.43 SE and the gap 799.7874 − 800.0533. By script, the glossary has 117 entries and no term twice. "Data-file order" cites Sections 5.7 (Table 10) and 6.4, and both use the term. Appendix A names GLOSSARY v4. Appendix B is gone, and all 16 of its v2 terms have entries |

A note on F-0220, not a finding: the three entries taken from the report cite "report version 2, Appendix B", and report v3 no longer has that appendix. The glossary already cites "report version 1, Appendix B" this way for 10 entries as a record of where a term was proposed. Report v3 Section 4.2 defines SE and the generation offset, if the glossary owner wants a source a reader can open.

### 2. Calculation audit of CALC-run_matrix v4

**Section 7.7 cell (c) (F-0204): reproduced.** I ran `python3 -I welch_ref.py <wt-981>` twice from a clean start, into `out/` and `out/run2/`, and the two outputs were byte-identical (`cmp`). Each output equals the notebook's printed output line for line. The only difference is the worktree path in the first line. The cell's own sanity check passed: it rebuilt the committed Welch line of `cp+ss+spe` against `ref`, F_ref +0.51. Every printed figure equals the notebook:

| Figure | `cp+ss+spe_pbpr-worst` | `ref` | t (mine = notebook) |
|---|---|---|---|
| F_ref | 800.886 ± 0.699 | 799.236 ± 0.277 | +6.94 |
| EFPD | 849.922 ± 52.696 | 470.523 ± 35.126 | +18.94 |
| cost | 28.820 ± 0.473 | 25.030 ± 1.447 | +7.87 |
| PBPR | 0.997 ± 0.031 | 0.998 ± 0.010 | −0.10 |
| SDM | 0.013 ± 0.003 | 0.039 ± 0.007 | −10.74 |

I also checked the result without `gatool.compare`. I read `reported` from the 20 run files with the standard library and computed t = (mean_a − mean_b) / sqrt(s_a²/10 + s_b²/10). All 15 means and SDs and all 5 t values come out the same. From the same files: the demonstration has 10 of 10 designs extrapolated and 2 of 10 over the PBPR limit. `cp+ss+spe` has 9 of 10 extrapolated and 7 of 10 over the limit. `ref` has 0 of 10 extrapolated and 4 of 10 over the limit.

**F-0205 sentences.** The last bullet of Section 7.7 "What the cells show" and Section 8 item 7 match cell (b)'s printed row:
- `ref_heuristics-off`: the smallest \|t\| is 3.46 (PBPR); the others are 18.25, 11.43, 13.48 and 11.09.
- `cp_heuristics-off`: +8.62, +5.26, +12.77 and −9.22 pass the line; PBPR −2.08 does not.

**Section 7.3 (F-0222).** The cell takes seconds, so I reran `times_s.py` too, twice. Its output is byte-identical between runs and equals the notebook's printed output exactly (`diff` empty). The S-Table 20 table of Section 7.3 equals the cell's first table, including the two new lower bounds of 57 and 90 s. The text's 56.667 s and 89.603 s equal the unrounded lines. The seed-hours 19.7 and 36.5 equal the cell. By script, all 41 "Minutes per seed" figures of Section 7.2 equal the cell's last list.

### 3. C-6 on the parts of report v3 that changed

I read `git diff 28baf1f b3da7a8` of the report and checked each changed number against run_matrix v4 or the run files.

| Changed part | Source | Result |
|---|---|---|
| Table 7, 240 column ("57–73 s", "90–100 s") | run_matrix v4 Section 7.3, cell `times_s.py` | Equal |
| Table 18b (15 means ± SD, 5 t values) | Section 7.7 cell (c) | Equal at every printed digit. The extrapolated counts (10 of 10, 0 of 10) equal the run files and Table 18 |
| Section 6 item 1 (t +6.94, +18.94, +7.87, −10.74, −0.10; +0.51) | Cell (c); 240 `comparison.txt` | Equal |
| Summary (800.886 against 799.236, t +6.94; 0.997 against 0.998, t −0.10; 2 of 10 against 7 of 10; +1.96 and −2.04) | Cells (b) and (c); run files | Equal |
| Section 10 items 5 and 9 | Cell (c); Section 8 item 8 | Equal; item 9 lists no open request |
| Every "CALC-run_matrix v4" citation | The sections cited exist in v4 with those contents | Equal. One "v3" citation remains, in Section 3.2 ("1.5 to 2.3 times"). F-0229 records it as left for the Team Lead's ruling under F-0230, so I raise nothing on it |

**Do Section 6 item 1 and the Summary say more than the cell shows?** No. Both say the demonstration leads `ref` in F_ref beyond the seed scatter, with PBPR within it, which is what cell (c) shows. Both limit the claim to this one demonstration, spec Section 10.3 item 4 (a). Both say the worst-state rule is a penalty, with 2 of 10 designs still over the limit, and that all 10 designs are extrapolated. Run_matrix v4 Section 8 item 8 limits the claim the same way. One point of reading, with no finding: the Summary says SPE on the CP genome "keeps a lead", which is the spec's own word. With the default averaging, `cp+ss+spe`'s lead over `ref` is within the scatter (t +0.51). Section 6 item 1 says so, and the Summary does not. The Summary's claim is still true as written, because it is about the worst-state demonstration only.

### 4. `tests/gatool/check_listings.py`, 5a6748e to e8460ad (F-0215, P-9 v7)

**What the diff does.**
- `table_kind` reads a table's line column when its heading is "Lines" or "Line", alone or with a note in brackets, and takes an appendix named in the note.
- It reads a "Lines at <commit>" heading as whole-listing line counts. `count_row` checks each count.
- It lists as "not checked": a table it cannot read (another "Line..." heading, or a column of ranges under another heading); a row whose cell is not a range, whose cell count is wrong, or whose counts cannot be paired with its modules; and, as before, a bare "line" reference with no module.
- It prints the cross-references read per document. It exits 1 on any failure or "not checked" entry, 0 otherwise, and 2 on a usage error.
- The docstrings of the module, `table_kind`, `count_row` and `check_refs` describe this behaviour.

**Against F-0215's Expected and P-9 v7.** The diff does what F-0215 asks: it reads "Lines (Appendix J)", takes the appendix from the heading, and reports any table it cannot read. The exit rule matches v7's added pass clause, "no table or reference as not checked". I ran the e8460ad script in `wt-e84` on manual v7 (the workspace file, equal to b3da7a8) with the e8460ad appendices. The appendices are unchanged between e8460ad and b3da7a8 (`git diff --stat` empty). The run gave:
- 14 modules, each listing OK;
- 118 cross-references read, and 11 line-count rows checked;
- `failures: 0; not checked: 0`, exit 0;
- two NOTE lines (`debut`, `genome_record`), as at 28baf1f.

In a negative check, I changed the manual's Section 5 `Layout` row to 9000–9001. The script then gives one FAIL and exits 1, so the Section 5 table is now read. As far as I can judge, F-0215's own fix holds. Its finder confirms it by P-9.

**What the script still does not see (F-0236, minor, test engineer).**
- The script has no rule for a reference in the `<module>.py:<n>` form. Manual v7 uses that form for Section 4.4 (`settings.py:641`, rewritten by F-0231) and for the 11 rows of the Section 12 register.
- A copy of manual v7 with `settings.py:9641` and `settings.py:9039` passes with `failures: 0; not checked: 0`. `settings.py` has 708 lines.
- So the reference that F-0215's run listed as "not checked" at line 250 is now not seen at all. It is not checked.
- The values in the manual are right today, because I checked all 11 markers by `git grep`. The gap is that P-9 cannot catch drift in them later.
- This also bears on the Test Engineer's confirmation of F-0231. "Not checked: 0" at e8460ad does not mean that line 250 is checked.

Minor points with no finding: the patch drops one of the two blank lines before `if __name__`. `table_kind`'s second loop marks as "not read" any table with a column of number ranges such as "2 to 4". That would fail loudly, not silently, and it fires on nothing in the current docs.

### F-0229 and F-0231

Neither is mine to confirm. The Engineer confirms F-0229, and the Test Engineer confirms F-0231 by P-9. My item 3 covers the report figures that F-0229 names, and all of them equal run_matrix v4. For F-0231, see the last bullets of item 4 and F-0236.

### Notebook audit (reproduced: yes, Section 7.7 cell (c) and Section 7.3 cell `times_s.py`)

Both cells give the notebook's output from a clean start, twice, byte-identical. The new cells name their inputs (the committed run files at 981212c, with `time_s` in seconds), state their method (Section 5 item 7) and keep their sanity checks. Section 9 gives the commands. I did not rerun any other cell, and version 4 changes none of their figures.

### Load and lean (the load I assumed; lean findings)

I assumed one reader of each document, and one person who runs `check_listings.py` before a docs commit. No load issue applies. The script's new code is the smallest code that reads the two table kinds and lists the rest, with no unused option, so I found no lean issue in it. The report's removal of Appendix B takes out a copy of the glossary.

### Findings (version 2)

- **Closed:** F-0218, F-0219, F-0220 (a dated line in each finding).
- **Raised:** **F-0236** (minor, defect, product, test-engineer): `check_listings.py` does not read `<module>.py:<n>` references, so 12 references of manual v7 are neither checked nor listed as "not checked". **F-0237** (polish, docs-gap, documentation, technical-writer): manual v7's opening paragraph repeats "Version 6 lists".
- **Not closed by me:** F-0215 (its finder closes it; my reading of the diff is in item 4), F-0229 (Engineer) and F-0231 (Test Engineer).

## D-0014 confirmations (2026-12-10)

Verdict (version 3): pass with fixes

No blocker or major problem. I closed F-0236 and F-0237. The F-0230 cell of CALC-run_matrix v5 reproduces at every printed digit, and its basis sentence describes what it does. The parts of report v4 and user guide v6 that changed equal run_matrix v5 and name its basis. The D_max sentence in user guide v6 and glossary v5 says no more than F-0233's Resolution and `ssga/cpga.py`. I raised one minor finding, F-0244: the new D_max source in user guide v6 is a line reference that `check_listings.py` lists as "not checked", so P-9 does not pass at the third docs commit 1a02008. It is a text fix. F-0245 is not used.

### Summary (first person)

I did four things:
1. I read the `check_listings.py` diff for F-0236 and reran my two cases and the real manual v8 with the new script.
2. I read manual v8's opening for F-0237.
3. I reran run_matrix v5's new Section 7.3 cell `ratio_s.py` from a clean start (F-0230).
4. I applied C-6 to the parts of report v4, user guide v6 and glossary v5 that changed, and read the D_max sentence against its source.

Environment:
- Worktrees, all made with `git worktree add --detach` under `/home/user/gatool-proto/qa-d0014-n2/`: `wt-981212c`, `wt-db54290`, `wt-1a02008` and `wt-73bf5bc`. `git status --porcelain` was empty in each before and after every run.
- Software: Python 3.13.18. No cell I ran imports numpy or scipy.
- Scripts and outputs: `scripts/ratio_s.py`, which I cut from the text printed in the notebook, and `out/` (logs, manual copies and both runs of the cell). I did not use the Engineer's or the Test Engineer's run folders.
- The workspace files I read equal commit 1a02008 (I checked the manual by `cmp`). Product code is unchanged from 73bf5bc to 1a02008 (`git diff --quiet 73bf5bc 1a02008 -- gatool ssga toybwr` exits 0). I committed nothing.

### 1. F-0236: `check_listings.py`, e8460ad to db54290

**What the diff does.** `git diff e8460ad db54290` changes only `tests/gatool/check_listings.py`:
- It adds rule 4 (d) and the function `path_refs`. These read a backquoted `<path>.py:<n>` or `<path>.py:<a>-<b>` in prose or in a table body row, outside headings and fenced blocks.
- A path that names a listed module (`settings.py` is `gatool/settings.py`) resolves inside that module's listing through `Docs.resolve`, the same range check as a bare reference with a known module, with no symbol check.
- Any other path is taken from the checkout's root. A file with no listing passes when the range lies within its length, and the script prints a `READ` line with the line it read. A missing file or a line past the end is a FAIL.
- A backquoted text with `.py:` and a digit that is not in that form, or a short path that matches more than one module, is "not checked".
- The docstrings of the module, `check_refs` and `path_refs` describe this. The second blank line before `if __name__` is restored.

This is what F-0236's Expected asked for, and what test plan v8 (Section 0, version 8 item 1, and P-9 step 2) records.

**My reruns** (db54290 script, run from the root of `wt-1a02008`, with `--docs` the eleven `PM-*.md` files; the script at 1a02008 equals db54290's by `cmp`):

| Document | Result | Exit |
|---|---|---|
| Real manual v8 | 130 cross-references, 11 line-count rows, `failures: 0; not checked: 0`; two `READ` lines: `test_validation.py` line 123 of 325 and `test_presets.py` line 131 of 148, each a `# shortcut:` comment; the two usual NOTE lines (`debut`, `genome_record`) | 0 |
| Real manual v7 (b3da7a8) | Same counts, `failures: 0; not checked: 0` | 0 |
| My case 1 on v7 and on v8: `settings.py:9641` in Section 4.4 | One FAIL: "lines 9641 to 9641 lie outside the listing of gatool/settings.py (1 to 708)" | 1 |
| My case 2 on v7 and on v8: `settings.py:9039` in register row 2a | One FAIL, the same message for 9039 | 1 |
| v8 with `tests/gatool/test_presets.py:149` | One FAIL: "past the end of tests/gatool/test_presets.py (148 lines)" | 1 |
| v8 with `tests/gatool/test_missing.py:123` | One FAIL: "no such file in the checkout" | 1 |

Each copy differs from its source manual in one line only (`diff`). So both of my cases are now caught, in prose and in the register table, and the real manual passes. **F-0236 closed.**

**The full P-9 command.** Test plan v8 P-9 step 2 also passes the user guide in `--docs`, and these paths are the script's defaults. With them, the script at 1a02008 gives `failures: 0; not checked: 1`, exit 1. The one entry is user guide v6 line 379, "lines 336 to 338: no module or appendix named or implied". That is the new D_max paragraph (F-0233), whose source reads "`ssga/cpga.py` at 73bf5bc, function `decode`, lines 336 to 338". The script cannot tie a bare range to a backquoted path with a slash. With user guide v5 the same run gives 0 and 0. This is not F-0236's defect: the script reports the reference, as F-0215 asked, and does not skip it silently. The fix is in the text, so I raised **F-0244** (minor, docs-gap, Technical Writer). I checked on a copy of user guide v6 that "function `decode`, Appendix J, lines 336 to 338" is read and checked inside `decode`, and that the run then gives 0 and 0, exit 0. P-9 step 3, `make_listings.py --check`, exits 0 at 1a02008. It prints "2 test-tree reference(s) ... left out" and "0 table row(s) do not match".

Points with no finding:
- `path_refs` is not called on a table's header row, because `check_refs` reads the header and moves on. A `path:N` reference in a header row would go unseen. No header row in the P-9 documents holds one.
- A path is joined to the checkout's root as written, so a path with `..` would be read from outside the checkout. The script only reads and prints one line, and the docs are the team's own, so I see no harm at the expected load.

### 2. F-0237: manual v8's opening

The opening paragraph now reads "Version 6 lists the three `ssga/` modules of Appendix J whole, ...", and "Version 6 lists Version 6 lists" no longer occurs anywhere in the manual. `git diff b3da7a8 1a02008` of the manual changes the frontmatter (version 8; D-0014 and F-0237 among the inputs), the deleted words, and the new version 8 note at the head of the paragraph, which says what changed. No other text changes. **F-0237 closed.**

### 3. Calculation audit of CALC-run_matrix v5, Section 7.3 cell `ratio_s.py` (F-0230)

**Reproduced.** I cut `ratio_s.py` from the notebook text and ran `python3 -I ratio_s.py <wt-981212c>` twice from a clean start, from `/tmp`, into `out/run1/` and `out/run2/`. The two outputs are byte-identical (`cmp`). Each equals the notebook's printed output exactly (`diff` empty, 12 lines):

| Row | Core | Measured mean (min) | Estimate midpoint (min) | Ratio (unrounded) |
|---|---|---|---|---|
| `ref`, `af`, `ss` | 560 | 9.14 | 5 | 1.8 (1.8286) |
| `ref`, `af`, `ss` | 764 | 16.78 | 7.5 | 2.2 (2.2373) |
| `cp` | 560 | 10.16 | 6 | 1.7 (1.6932) |
| `cp` | 764 | 18.12 | 9.5 | 1.9 (1.9075) |
| `cp+spe` | 560 | 11.79 | 8 | 1.5 (1.4744) |
| `cp+spe` | 764 | 20.16 | 12.5 | 1.6 (1.6125) |

Range: 1.5 to 2.2 (unrounded 1.4744 to 2.2373).

**Independent check.** With a separate short script (standard library only), I read `time_s` from the same 100 run files, pooled each row as the cell does, and divided by the midpoints. All six means, unrounded ratios and two-digit ratios came out the same. Rounding the means to 0.01 min first would not change any two-digit ratio.

**Inputs.** The cell's estimate strings equal spec revision 3 Table 20 at 1673cee (`git show`): "about 5", "about 6", "about 8" on 560, and "about 7 to 8", "about 9 to 10", "about 12 to 13" on 764. Its six means equal the 560 and 764 means of the S-Table 20 table above it and of `times_s.py`'s printed output.

**Basis sentence.** The cell's lead-in, its docstring, Section 5 item 8 and the Section 7.3 sentence all say that the cell divides each row's measured mean per-seed time from `time_s` (pooled as in `times_s.py`) by the midpoint of the row's estimate as spec Table 20 prints it, with "about a" taken as a and "about a to b" as (a + b) / 2. That is what the code does (`midpoint`, `main`). The cell rounds once, at the end, to two significant digits. The lead-in puts "rounded once at the end" right after "the row's measured mean per-seed time", where it could be read as rounding the mean. Section 5 item 8 and the docstring say plainly that the ratio is rounded, and either reading gives the same six figures, so I raise nothing. The sentence "1.5 to 2.2" equals the cell's printed range. Section 8 item 9 says the same. The change note's statement that no other figure changes agrees with the diff from v4 (`git diff 80be07e 40159a8`): only the header, the version 5 lines of Sections 2, 3, 5 and 8, the Section 7.3 sentence, the new cell, and Section 9's command, script folder and record of the version 5 run are added or changed.

This confirms the cell. The Engineer, as finder, closes F-0230 (its triage), so I leave its status as it is.

### 4. C-6 on the parts of report v4, user guide v6 and glossary v5 that changed

I read `git diff db54290 1a02008` of the three documents (word diff).

| Changed part | Source | Result |
|---|---|---|
| Report v4 Section 3.2: "each spec Table 20 row's measured mean per-seed time is 1.5 to 2.2 times the midpoint of that row's estimate (CALC-run_matrix v5, Section 7.3)" | run_matrix v5 Section 7.3, cell `ratio_s.py` | Equal. It names the basis (row mean over the estimate's midpoint) and the cell's section. The old "1.5 to 2.3" and the "v3" citation are gone |
| Report v4: Table 1 source, Table 7 source, the Section 3.2 source line, the Files table row and reference 6 now name v5 | run_matrix v5 | Correct. Reference 6 adds that a "v4" citation refers to a section v5 does not change. I checked all 27 remaining "v4" citations in the body (the frontmatter's input list aside): they cite Section 4 (assumptions 1 and 6), Sections 7.1, 7.2 and 7.4 to 7.7, and Section 8 items 6 and 8. `git diff 80be07e 40159a8` of the notebook changes none of these; v5 changes only the header and Sections 2, 3, 5 (item 8), 7.3, 8 (item 9) and 9. Table 1's source cites "v5, Sections 3 and 7.1", and v5 changes Section 3 but not 7.1. That citation is still true, so I raise nothing |
| User guide v6 Section 11.4: "Per spec Table 20 row, the measured mean per-seed time is 1.5 to 2.2 times the midpoint of the row's estimate (CALC-run_matrix v5, Section 7.3)" | Same cell | Equal; names the basis and the source. The sentence before it ("7.55 to 11.79" and "13.90 to 21.65" minutes over the 12 combinations) did not change, and it equals the per-configuration list of `times_s.py` (minimum `af+ss`, maximum `cp+spe` on 560; `af+ss` and `cp+af+ss+spe` on 764) |
| User guide v6 and report v4: any other ratio to spec Table 20 | grep of "times the", "2.3 times", "1.5 to 2." | None. No "1.5 to 2.3" remains in the report, the user guide, the manual or the glossary |
| User guide v6 Section 6.7, new D_max paragraph, right after the `[cp]` table | F-0233's Resolution | The two sentences equal the Architect's sentence word for word, with only "center-to-center" and "neighboring" in American spelling (script, after joining lines). The parenthesis adds the source: `ssga/cpga.py` at 73bf5bc, `decode`, lines 336 to 338, F-0233 |
| Glossary v5, D_max entry | F-0233's Resolution | The new text equals the same two sentences. It replaces only "The sources define it by these settings only." Its source adds "PM Appendix J", which holds `ssga/cpga.py` whole. The version 5 note says no other entry changes, and the diff agrees |

**The D_max sentence against its source** (`ssga/cpga.py` at 73bf5bc, read in `wt-73bf5bc`):
- `decode` spans lines 291 to 485 (manual Section 5 table; the listing in Appendix J agrees). Lines 336 to 338 are `if age == 2 and dist[j] > g.dmax:`, `reason[k] = POOR` and `continue`. So a bundle is not placed when the chosen location is farther than `g.dmax` from its target.
- `age` is `cl.ref_age[k]`, and the module docstring (lines 10 to 18) defines reference age 2 as "loaded once-burned". A once-burned bundle in the reference cycle is one finishing its second cycle, so the sentence's wording fits.
- `dist` (line 323) is the straight-line distance from the bundle's target (`tx`, `ty`, folded into the quarter core) to each location centre. `j` is the nearest free location allowed by rule (3), or by its fallback. The centres are `ii + 0.5` and `jj + 0.5` in node units (`CLayout`, lines 125 to 127), and the class docstring says they are in pitches. So D_max is a distance in pitches, and one pitch is the spacing of two neighbouring locations.
- `Genome` holds one `dmax` float (lines 216 to 218), and `DMAX_B` is 0.5 to 4.0 pitches (line 53), which matches spec Table 8's range [0.5, 4].
- The sentence ends with "discharged instead". The module docstring's rule (4) says the same. Rule (5) (lines 347 to 357) can still put such a bundle into an empty Region 2 location. The sentence does not say the bundle is never placed later, so it says no more than its source. The Writer left out the Architect's rule (5) detail, as F-0233 records.

So the sentence says no more than F-0233's Resolution and its source. **Not checked:** that `gatool`'s `cp` genome decodes through `ssga/cpga.py`'s `decode`, which the Architect asked QA to confirm. `gatool`'s genome code is not among my inputs. Manual v8 says that `CPGenome` wraps `cpga.CLayout` and that the `ssga/` modules own the decoders (Sections 2 and 3), which is consistent, but I did not read that code. The glossary entry now begins "The CP genome's one gene per design" and then says "the CP genome's one global gene". That clash is F-0242's subject (the Writer raised it), so I raise nothing on it.

### Notebook audit (reproduced: yes, Section 7.3 cell `ratio_s.py`)

The cell gives the notebook's output from a clean start, twice, byte-identical. It names its inputs (the committed run files at 981212c, `time_s` in seconds, and spec Table 20's strings copied from 1673cee), states its basis and rounding, and Section 9 gives its command. Its docstring covers usage, what it prints and the errors it raises. I did not rerun any other cell, because version 5 changes none of their figures.

### Load and lean (the load I assumed; lean findings)

I assumed one reader of each document and one person who runs `check_listings.py` before a docs commit. No load issue applies: `path_refs` reads each referenced test file once per reference, and the manual has two. The new script code adds one function and two patterns, with no unused option, so I found no lean issue. `ratio_s.py` repeats `times` from `times_s.py`. A notebook cell must stand alone, so this is not a lean finding.

### Findings (version 3)

- **Closed:** F-0236 and F-0237 (a dated line in each finding).
- **Raised:** **F-0244** (minor, docs-gap, documentation, technical-writer): user guide v6 line 379 cites "lines 336 to 338" with no appendix, so `check_listings.py` lists it as "not checked" and P-9 does not pass at 1a02008. The smallest fix is to add "Appendix J,".
- **Confirmed, not closed by me:** F-0230 (the cell reproduces; the Engineer closes it). F-0233 is closed by its finder, and my reading of the D_max sentence against its source is in item 4.
- F-0245 is not used.

## D-0015 confirmations (2026-12-10)

Verdict (version 4): pass with fixes

No blocker, major or minor problem. I closed F-0244: P-9 step 2 now passes at the fourth docs commit 5255b47. Every changed passage of user guide v7, manual v9, report v5 and glossary v6 says what its finding asked. Each agrees with `ssga/cpga.py` at 73bf5bc and with what `make_listings.py --check` prints, and nothing else in their text changed. I raised one polish finding, F-0249: the frontmatter `inputs` of the user guide, the manual and the glossary do not name D-0015 or its findings. The fix is to the frontmatter only. F-0250 is not used.

### Summary (first person)

I did two things:
1. I reran my P-9 step 2 command of F-0244 at 5255b47, and P-9 step 3 (`make_listings.py --check`).
2. I applied C-4 to the changed text only. I read `git diff --word-diff 1a02008 5255b47` of the four documents, and I read the cited lines of `ssga/cpga.py` at 73bf5bc.

Environment:
- Worktrees, made with `git worktree add --detach` under `/home/user/gatool-proto/qa-d0015-p2/`: `wt-5255b47` and `wt-73bf5bc`. `git status --porcelain` was empty in each after every run. Logs are in `logs/`, and my one scratch copy is in `scratch/`.
- Software: Python 3.13.18.
- The workspace files I reviewed equal commit 5255b47 (`git diff --quiet 5255b47 --` on each). Product and test code are unchanged from 1a02008 to 5255b47 (`git diff --quiet 1a02008 5255b47 -- gatool ssga toybwr benchmarks tests` exits 0). Product code is unchanged from 73bf5bc, apart from the test tree (`git diff --stat 73bf5bc 5255b47 -- ssga gatool benchmarks toybwr` prints nothing). I committed nothing.

### 1. F-0244: P-9 at the fourth docs commit

From the root of `wt-5255b47`, with the same command as in F-0244:

`python3 -I tests/gatool/check_listings.py . --manual .devteam/gatool/docs/general/programmers-manual.md --docs .devteam/gatool/docs/appendices/PM-*.md .devteam/gatool/docs/general/user-guide.md`

| Run | Result | Exit |
|---|---|---|
| P-9 step 2, as above | 131 cross-references (130 in the manual, 1 in the user guide), 11 line-count rows, `failures: 0; not checked: 0`. The two `READ` lines (`test_validation.py:123`, `test_presets.py:131`) and the two usual NOTE lines (`debut`, `genome_record`) are as in version 3 | 0 |
| P-9 step 2 with the script's defaults | Same result | 0 |
| P-9 step 3, `make_listings.py --check` | "note: 2 test-tree reference(s) (`tests/...:N`) left out; they are checked by tests/gatool/check_listings.py at P-9" and "== 0 table row(s) do not match" | 0 |
| Step 2 with a scratch copy of user guide v7 whose Section 6.7 reads "Appendix J, lines 9336 to 9338" (one line differs, by `diff`) | One FAIL: "lines 9336 to 9338 lie outside the listing of ssga/cpga.py (1 to 793)"; `failures: 1; not checked: 0` | 1 |

The last row shows that the reference is now read and checked, not only counted. A wrong range in that sentence would fail P-9. **F-0244 closed** (a dated line in the finding). F-0243 is the same fix. The Test Engineer confirms it by P-9, as its Resolution says, so I leave its status as it is.

### 2. C-4 on the changed text

| Changed text | Finding asked | Agrees with source | Result |
|---|---|---|---|
| User guide v7, Section 6.7: the source now reads "(`ssga/cpga.py` at 73bf5bc, function `decode`, Appendix J, lines 336 to 338; F-0233)" | F-0243 and F-0244: a form that `check_listings.py` reads; F-0244 proposed exactly this one | Lines 336 to 338 at 73bf5bc are `if age == 2 and dist[j] > g.dmax:`, `reason[k] = POOR`, `continue`, inside `decode`, which runs from line 291 to its `return` at lines 437 to 439 (`write_back` starts at 442). Version 3 and F-0244 gave `decode` as 291 to 485; that is the span of the manual's Section 5 row for `decode` and `express` together, and both ranges hold lines 336 to 338. Appendix J at 5255b47 shows the same line 336 | Pass. Only "Appendix J," is added. The two sentences before it are unchanged |
| User guide v7, Section 7.6: "plus one D_max gene per genome." | F-0242: "per genome" in place of "per design" | Line 217 (`Genome` docstring: "dmax (float)"), line 220 (`__slots__` holds one `dmax`) and line 226 (`self.dmax = float(dmax)`): one value per genome | Pass |
| Glossary v6, "CP genome": "plus one D_max gene per genome." | F-0242 | Same lines | Pass |
| Glossary v6, "D_max": first sentence now "The CP genome's one gene in each genome, in pitches, ..." | F-0242: "per genome" or "one global gene in each genome" | Same lines. It now agrees with the entry's later sentence, "the CP genome's one global gene". The later sentence and its source are unchanged | Pass. The words "the CP genome's ... in each genome" repeat "genome", but the meaning is clear and correct, so I raise nothing |
| Manual v9, Appendices section: "With `--check`, the script leaves out every reference into the test tree (`tests/`) and prints one note line in their place.  The script `tests/gatool/check_listings.py` checks those references at P-9 (F-0232, F-0236)." | F-0241 item 1 | `make_listings.py` (lines 288 to 292) counts backquoted `tests/...:N` references and prints one note line. The manual's only two test-tree references are in that form (`test_presets.py:131`, `test_validation.py:123`), and the step 3 run prints "2 ... left out" and lists neither. P-9 step 2 checks both (the two `READ` lines above) | Pass |
| Report v5, Appendix A: "The glossary of `gatool` is `docs/glossary.md`." and "The glossary also holds ..." | F-0241 item 2: name the glossary without a version | No source line; text only | Pass. No "GLOSSARY v4" remains in the report body. The frontmatter still lists GLOSSARY v4 among the inputs, which F-0241 records as correct |

**Nothing else changed.** Besides the passages above, the diff from 1a02008 changes only:
- the `version` line of each frontmatter (report 5, user guide 7, manual 9, glossary 6);
- one new version note in each document: the head of the opening paragraph of the user guide and the manual, a new line under the report's title, and a new paragraph in the glossary's opening. Each note names the findings it fixes and says that no number changes. The diff agrees.

No number, line range, command, option or printed line changed in any of the four documents. `make_listings.py` and `PM-J.md` are unchanged from 1a02008 (the only change in `docs/appendices/` is `_lessons.md`, which is not among my inputs).

**One gap, outside the body text.** The frontmatter `inputs` of user guide v7, manual v9 and glossary v6 do not name D-0015 or the findings their version notes name. Their earlier versions did so for D-0014. I raised **F-0249** (polish, docs-gap, Technical Writer). The report is left out of it, because F-0241 records that its inputs stay unchanged on purpose.

### House standards

The new text is plain, short and in the user documents' voice (no "you" or "we" in any changed line). It adds no new term of art. "Genome" and "D_max" already have glossary entries.

### Load and lean (the load I assumed; lean findings)

I assumed one reader of each document and one person who runs P-9 before a docs commit. The change is text only, so no load or lean issue applies.

### Findings (version 4)

- **Closed:** F-0244 (a dated line in the finding).
- **Raised:** **F-0249** (polish, docs-gap, documentation, technical-writer): the frontmatter `inputs` of user guide v7, manual v9 and glossary v6 do not list D-0015 and its findings.
- **Confirmed by reading, already closed by their finder:** F-0241 (items 1 and 2) and F-0242.
- **Supported, not closed by me:** F-0243 (the Test Engineer confirms by P-9; my run above passes).
- F-0250 is not used.

## Group K closeout (2026-12-10)

Overall verdict for the M6 docs (version 5): **pass**

F-0249 is closed, and I found nothing new. No finding I raised in this review is open. The fifth docs commit b0a6184 changes only frontmatter, version notes and sentence spacing.

### Summary (first person)

I did three things:
1. I confirmed F-0249 by reading the frontmatter `inputs` of user guide v8, manual v10 and glossary v7.
2. I applied C-4 to what changed between the fourth docs commit 5255b47 and the fifth, b0a6184, in these three documents.
3. I reran P-9 step 2 and step 3 at b0a6184.

Environment:
- Worktree: `/home/user/gatool-proto/qa-d0015-k2/wt-b0a6184`, made with `git worktree add --detach` at b0a6184. `git status --porcelain` was empty after every run. I removed the worktree when done. The logs stay in `/home/user/gatool-proto/qa-d0015-k2/logs/`.
- Software: Python 3.13.18.
- The workspace files I reviewed equal commit b0a6184 (`git diff --quiet b0a6184 --` on each file). I committed nothing.

### 1. F-0249: the frontmatter `inputs`

| Document | `inputs` at b0a6184 now starts | Result |
|---|---|---|
| User guide v8 | "D-0015 (group K: F-0224, F-0249), F-0224, F-0249, D-0015 (F-0242, F-0243, F-0244), F-0242, F-0243, F-0244, D-0014 (M6.1: ..." | Pass |
| Manual v10 | "D-0015 (group K: F-0249), F-0249, D-0015 (F-0241 item 1), F-0241, D-0014 (M6.3: ..." | Pass |
| Glossary v7 | "D-0015 (group K: F-0249), F-0249, D-0015 (F-0242), F-0242, D-0014 (M6.1: ..." | Pass |

Each holds the words the Expected section of F-0249 proposed, at the head of the field, after its own group K sources. The rest of each field is unchanged. **F-0249 closed** (a dated line in the finding).

### 2. C-4 on the changes from 5255b47 to b0a6184

**`git diff -w`.** For each of the three documents, `git diff -w 5255b47 b0a6184` shows only these lines:
- the `version` line (user guide 7 to 8, manual 9 to 10, glossary 6 to 7);
- the `inputs` line (item 1 above);
- the version note. In the user guide (line 14) and the manual (line 14), the note is a new sentence pair at the head of the existing version paragraph. In the glossary it is a new paragraph of two lines (a note and a blank line) above the version 6 note.

Each note says what changed and names its findings, and the diff agrees with it. The user guide note's "Sections 7.6 and 9.3" is right: line 480 lies in Section 7.6 and lines 599 to 605 lie in Section 9.3.

**The whitespace.** Apart from those lines, only the user guide changes, on lines 480, 599 to 601, 603 and 605. By a character comparison of each changed line (a short script), every edit inserts one space after a full stop that ends a sentence. There are 16 insertions: 3 on line 480 and 13 on lines 599 to 605, two of them after a bold lead-in ("fitness.**" and "**The default problem.**"). No character is removed or replaced. This is what F-0224's Resolution describes.

**No number, line range or citation changed.** Line counts are unchanged in the user guide (853) and the manual (427), so no line reference into them moves. The glossary grows from 142 to 144 lines, and P-9 does not read it. No line-number reference into the glossary exists in the documents P-9 reads.

### 3. P-9 at b0a6184

From the root of the worktree:

| Run | Result | Exit |
|---|---|---|
| Step 2: `python3 -I tests/gatool/check_listings.py . --manual .devteam/gatool/docs/general/programmers-manual.md --docs .devteam/gatool/docs/appendices/PM-*.md .devteam/gatool/docs/general/user-guide.md` | 131 cross-references (130 in the manual, 1 in the user guide), 11 line-count rows, `failures: 0; not checked: 0`. The two `READ` lines (`test_validation.py:123`, `test_presets.py:131`) and the two usual NOTE lines (`debut`, `genome_record`) are as in version 4 | 0 |
| Step 2 with the script's defaults (`check_listings.py .`) | Same result | 0 |
| Step 3: `make_listings.py --check` | "note: 2 test-tree reference(s) ... left out" and "== 0 table row(s) do not match" | 0 |

This equals my version 4 results at 5255b47.

### House standards

The new version notes are plain and short, in the third person ("Version 8 puts ..."), with no "you" or "we". They add no term of art. The Liaison's AC-7 voice check on these versions is recorded in F-0224.

### Load and lean (the load I assumed; lean findings)

I assumed one reader of each document and one person who runs P-9 before a docs commit. The change is frontmatter, notes and whitespace only, so no load or lean issue applies.

### Findings (version 5)

- **Closed:** F-0249 (a dated line in the finding).
- **Raised:** none. F-0250 is not used.
- F-0224 was closed by its finder, the Liaison. My diff check above agrees with its Resolution.
