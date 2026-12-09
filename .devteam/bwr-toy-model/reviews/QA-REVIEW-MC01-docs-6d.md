---
id: QA-REVIEW-MC01-docs-6d
type: review
author_role: qa-reviewer
milestone: MC-01 (release 2.1.0)
version: 1
status: draft
owner: team
inputs: ["D-0045 (T-MC01-5d)", "workspace docs/bwr-toy/ (manual, user guide, programmer's manual with appendices and symbol table, check_citations.py, both CHANGES.md, both PDFs)", "docs/glossary.md", "release/release-notes-2.1.0.md", "DOCS-FRAG-MC01-LIB (v1.3)", "RES-LIT-003 (v1.2)", SPEC-BEH-001, QA-REVIEW-MC01-docs, "F-0530, F-0540, F-0542, F-0543, F-0544, F-0560, F-0562, F-0563, F-0565, F-0566, F-0567, F-0568, F-0575", "repository at 2a4b439 (read and run only, worktree)"]
visible_to: [team-lead, qa-reviewer, writer, engineer, liaison]
---

# QA review QA-REVIEW-MC01-docs-6d of the Writer's T-MC01-6d fixes to the 2.1.0 workspace docs
Verdict: pass with fixes

## Summary (first person)
This is a delta review. I compared the workspace docs with the docs committed at `2a4b439`, and I ran the code at `2a4b439` in a separate worktree.

I confirmed and closed all six findings I was asked to confirm: F-0530, F-0540, F-0542, F-0543, F-0544 and F-0575. Each fix does what its Resolution says, and every number I recomputed matches.

The fixes for the Beta's seven findings are correct. Every command the Writer changed runs and gives the output the text states. I raised one minor finding: the F-0566 fix reaches Appendix D but not the matching step of section 9, and it leaves a duplicate sentence in Appendix D (F-0610).

The 6d boundary holds.

## Spec compliance
**Confirmations (all closed):**

| Finding | What I checked | Result |
|---|---|---|
| F-0530 | Docstring item 2 and the range check in `check()`. The checker on the workspace programmer's manual. A scratch copy with `ToyBWR._cycle` cited as lines 871–954 (the table gives 876–959). | Item 2 and the code now apply the rule to every kind of symbol. Workspace manual: 32 step rows, 0 table failures, 353 citations, 0 failures, 0 uncited names, exit 0. `make_listings.py --check`: 0 differ. Scratch copy: the new checker reports 1 failure and exits 1. The `2a4b439` checker passes the same copy. |
| F-0540 | Manual row 10a against Table J-2 and the fragment v1.3. | The agreed wording is in place, and the PDF has it. |
| F-0542 | PENDING marks in the shipped docs. The guide's counts against my own runs at `2a4b439`. | There are 0 marks in the shipped documents. The marks still found are history lines in the CHANGES files, notes and fragments, which do not ship. My runs: `tests` gave 275 passed, 1 skipped; `toybwr/tests` gave 474 passed, 9 skipped (the same in a copy with `toybwr/` only). These equal the guide's 276, 483 and "skips 9". |
| F-0543 | J.2 and H.8. | "now" is gone, the sentence is deleted, and H.8 is unchanged. |
| F-0544 | Table J-2 row `k0`, the release-notes row and sentence. | J-2 gives 0 to −0.005 (the fragment's sign). The notes give 0 to 0.005 for their +0.002 hold-down and say "Two coefficients have no range: the cost scaling and the cold swing." |
| F-0575 | I recomputed C(e) from the formulas as written in the fragment v1.3 and J.5. | 3.6 wt%: 1746.1 \$/kgU, 0.3143 M\$. 4.2 wt%: 2029.0 \$/kgU, 0.3652 M\$. 4.5 wt%: 2171.6 \$/kgU, 0.3909 M\$. 4.9 wt%: 2362.6 \$/kgU, 0.4253 M\$. These equal Appendix C and Table J-3 to every printed digit, and the ratio is 0.861. The rule 1.3·C(e)/C(4.2) matches `cost_Musd` of all 40 library types in all three data files. |

**The Beta's findings (reviewed, not confirmed; the Beta confirms after the next docs commit):**
- **F-0560.** Fixed together with F-0542; the counts are correct (see above).
- **F-0562.** Section 11 and Appendix F now say 2.1.0 and name Appendix J with its contents. The manual's section 5 header reads 2.1.0.
- **F-0563.** I ran section 10 steps 1 to 4 as written on `ToyBWR()` and on `fresh_types=["E45G4", "E46G4"]`. In both cases `m.decode(X[0])` has shape (1, 60), there are three rows of 8 values, `n_lim` is 8, the SDM parts print, and the grid is (9, 9). Appendix E step 1 matches section 10.
- **F-0565.** The section 6.5 one-liner gives `60c2dbcdee2c` for E45G4, E46G4. This equals the 12 characters after `.types.` in `m.version` and in `result["model_version"]`. Appendix D's note on `.types.` is correct.
- **F-0566.** In a copy with `toybwr/` only, `python -m pytest tests` gives `ERROR: file or directory not found: tests` and `no tests ran`, as the new table row says. `python -m pytest toybwr/tests` gives 474 passed, 9 skipped. One gap remains (F-0610).
- **F-0567.** A script outside the repository fails with `No module named 'toybwr'` when run from the root. It builds the model when run with `PYTHONPATH=<root>`, as sections 1 and 2 and Appendix A now say.
- **F-0568.** J.5 "The cost basis" and Table J-3 follow the fragment v1.3. The values are correct (see F-0575). "Tails assay" is in the glossary, the manual's glossary appendix and guide Appendix G. The release notes point to J.5.

**The 6d boundary:**
- Guide Table 7 says `L_efpd` is capped at 880.43 EFPD, and points to manual Section 4.7, which states the two-step extrapolation.
- Against `2a4b439`, the guide has no changed line in sections 2.2, 3.1, 4.2 or 8. Every hunk of the diff falls in sections 1, 2 ("What you need"), 5.1, 6.5, 9, 10, 11, Appendices A, D, E and F, and the glossary.
- Both PDFs were rebuilt from the current Markdown. The manual PDF was built at 21:02:58 (101 pages), after its Markdown at 21:02:54, and contains Table J-3, the new row 10a and the new J.2. The programmer's manual PDF was built at 21:01:27 (73 pages), after its Markdown (20:29) and appendices (20:27). Both are dated December 2026.

## Quality and security
The changed commands have no side effects beyond the reader's own folder. The only environment change the guide asks for is `PYTHONPATH` for one command. I found no secrets or internal ids in the changed text.

## House standards (docstrings, voice, terms)
- The `check_citations.py` docstring is accurate for the new rule, and the new comment explains why.
- The changed text keeps the customer's voice, "the developers", and stays GA-agnostic ("an optimizer").
- The changed text has no new version note outside Appendix H. J.2 is now free of one.
- "Tails assay" is defined where it first appears in J.5 and in the glossaries.

## Notebook audit (reproduced: not assigned)
Not assigned. For F-0575, I reran the cost formulas on their own (see the table above).

## Test coverage
The guide's counts equal my runs at `2a4b439`. Card 2 (F-0561) may add tests. If it does, the counts need a new check in the next round.

## Load and lean (the load I assumed; lean findings)
I assumed one person who runs a script or the checker by hand. The checker change replaces one condition and adds no code path. I have no lean findings.

## Findings raised
- **F-0610** (minor, docs-gap, Writer): the user guide's section 9, "Run the whole test suite", step 1 has no pointer for a copy without the GA code. Appendix D step 3 repeats the new prerequisite note.

Confirmed and closed: F-0530, F-0540, F-0542, F-0543, F-0544 and F-0575. I did not confirm F-0541, as the task says; it waits for the next docs commit.
