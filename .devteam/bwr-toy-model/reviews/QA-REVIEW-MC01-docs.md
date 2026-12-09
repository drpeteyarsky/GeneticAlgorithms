---
id: QA-REVIEW-MC01-docs
type: review
author_role: qa-reviewer
milestone: MC-01 (release 2.1.0)
version: 1
status: draft
owner: team
inputs: ["D-0043 (T-MC01-5c)", "repository claude/project-thread-gibxdl at 2a4b439 (docs commit; code commit E 517b1d2, listings faa1018)", "release/release-notes-2.1.0.md (v2)", "DOCS-FRAG-MC01-LIB (v1.2)", "RES-LIT-003 (v1.1)", "CALC-017 (v1.3) and CALC-017-library-table.md", "build/notes/T-MC01-3", "SPEC-COMP-MC01-FUELLIB (v1.3)", SPEC-BEH-001, "SPEC-TECH-001 (4.2 to 4.4)", QA-REVIEW-MC01, F-0475, F-0500, F-0501, "build/logs/T-MC01-3e/docs-commit.txt"]
visible_to: [team-lead, qa-reviewer, writer, engineer, liaison]
---

# QA review QA-REVIEW-MC01-docs of the 2.1.0 documentation (docs commit 2a4b439) and commit E (517b1d2)
Verdict: pass with fixes

## Summary (first person)
I reviewed the 2.1.0 docs at docs commit 2a4b439 in a separate worktree. I also reviewed commit E (`5bd114a..517b1d2`) and confirmed three findings. The numbers in the docs are exact. Table J-1 equals the CALC-017 table and all three data files, the ranges equal the fragment, and the A and B comparison equals CALC-017. Every 2.1.0 message and every new user-guide example I ran gives the output the text states. `check_citations.py` and `make_listings.py --check` pass, and the 12 citations I followed point at the right code. Commit E is correct and tested, and `toybwr` imports nothing from `ssga`.

I raised five findings. One is major: the user guide was committed with its workspace frontmatter, which is full of internal ids (F-0541). Four are minor or polish:
- Section 5 row 10a says every coefficient is assumed, which contradicts the fragment and Table J-2 (F-0540).
- The guide still holds PENDING test-count placeholders (F-0542).
- Appendix J.2 carries a version note (F-0543).
- The research record gives the further hold-down term a range in one place and "no range given" in another, and the docs follow the latter (F-0544).

None of them changes a number or the code. F-0475, F-0500 and F-0501 are confirmed and closed.

## Spec compliance
**Item 1, claims against fragment v1.2.**
- **Appendix J.5 and Table J-2** state each fact and each assumption with the same strength as the fragment. Each grade in Table J-2 matches the fragment's table: α weak (estimated); n weak, assumed; H12 assumed; the 0.002 term assumed with no range; s weak; r weak to moderate for the size and weak for the form; C moderate; G assumed. The BOC window, the 19-of-32 statement, the residual's PWR-only basis and the "developers' own reading" caveats are as the fragment words them. J.5 opens with "All values of the library are assumed", which is the fragment's sentence.
- **Section 4.3.** The new sentence "At the same enrichment, more gadolinia gives a later and lower peak (Appendix J, Reference J1)" is no stronger than the fragment. The fragment's caveat (rods and concentration change together) is kept in J.5.
- **Section 5 row 10.** No change in strength. **Row 10a:** the Source cell "Scaling rules and their coefficients: assumed, no published source found" and the Reasoning cell "every coefficient is the developers' assumption" contradict the fragment, which grades C Moderate from the unit costs of [8], s Weak and consistent with [4, 9, 10], and r Weak to moderate. This understates the evidence, so it is not an overclaim. It does contradict Table J-2 and the release notes: **F-0540**.
- **Release notes.** The grades sentence ("most coefficients are graded weak or assumed; the cost scaling is graded moderate, and the size of the residual penalty weak to moderate") and the coefficient table match the fragment. The sensitivity sentence "The developers' sensitivity check spans the ranges in the table, and no shipped value uses the range ends" matches CALC-017 cell 42. The cell varies α, n, H12, s, r and G one at a time over exactly the table's ranges at four corner types, and the shipped values are the central ones. The same cell also varies the further hold-down term over 0 to 0.005 (from RES-LIT-003 LR-4.1). The fragment, Table J-2 and the release notes say that term has "no range given". That conflict sits in the research record: **F-0544**, routed to the Researcher.

**Item 2, numbers.**
- Table J-1 equals `CALC-017-library-table.md` value by value: 42 rows, every descriptor and curve value and the `library` flag, 0 differences, checked by script. It also equals the `fuel_types` records of `bwr_toy_data.json`, `bwr_toy_data_560.json` and `bwr_toy_data_764.json` (0 differences in each).
- The coefficient ranges in Table J-2 and the release notes equal the fragment: 0.04 to 0.06; 0 to 0.5; 0.27 to 0.33; 1.8 to 2.9 with the 2.5 note; 0 to 0.001; 0 to 0.01 M$; "no range given" for the 0.002 term and C.
- The A and B comparison (J.6 and the release notes) gives a rule line of 1.2880 against B's 1.2555, a gap of 0.0325, with a rule cost of 1.119 M$ against 1.1 M$. These equal CALC-017 cell 40's output exactly.
- `k0` 1.002 to 1.049, `E_bo` 4.8 to 19.2 and the cost of 1.39 M$ at 4.5 wt% all agree with Table J-1.

**Item 3, messages and examples.** I ran all of them at 2a4b439. All of them match the text.
- **Manual 8.7, Python side:** all 11 descriptor messages, the inventory messages for a library type and for an undefined type (with "may use: A, B"), and the missing-descriptor message.
- **Manual 8.7, `fresh_types` messages:** all 7 of them (3, a bare string, a non-str element, `[]`, a duplicate, an undefined name with the full sorted list, a file with no fresh entry).
- **Manual 8.7, other 2.1.0 messages:** the `evaluate_loading(fresh)` message, the `reference_keys()` message under a choice, and the index message with the range `0..41` and 42 names under `"all"`.
- **Command line:** `--fresh-types` with `--reference`; an empty name (`E45G4,,E46G4` and `""`); no value (argparse usage); a bad name. Each exits 2. The stated order (empty name, then `--reference`, then names) holds, and when the option is given twice the last value wins.
- **User guide sections 2.1 to 2.5:**
  - The section 2.1 outputs are exact: `['E45G4', 'E46G4'] ['A', 'B', 'E45G4', 'E46G4'] 108` and `42 1308`.
  - The 560 and 764 cores give 182 and 247 candidates for one type.
  - `["A", "B"]` gives 108 candidates, a selection part, and the shape message for keys sized 78.
  - The section 2.2 loading example runs and prints two costs per call and the identifier with its selection part.
  - The section 2.3 descriptor example prints exactly `40 ['E42G4', 'E43G4', 'E44G4'] ['E42G0', 'E42G2', 'E43G0', 'E43G2']`.
  - The selection part `60c2dbcdee2c` equals the first 12 hex digits of SHA-256 of "E45G4,E46G4" and does not depend on order.
  - The glossary example `.types.0df3d3f8e58a` for `["E45G4"]` is correct.
- **H.8:** the claim that a 2.0.0 data file is reported as `.local` is true (`bwr-toy-2.1.0+data.4b40e548443b.local`).

**Item 4, programmer's manual.**
- `check_citations.py` reports "32 step rows, 0 table failures; 353 citations, 0 failures ... 0 uncited Section 20 names", exit 0.
- `make_listings.py --check` reports "8 files, 0 differ; 0 modules at HEAD differ from 517b1d2".
- I followed 12 citations of the new material into the source at the pinned commit, and each range starts and ends where the text says. They are: C 97–108 `json_error`; C 299 `DESCRIPTOR_KEYS`; C 310–368 `_check_descriptors`; C 441–482 `_check_inventory`; C 485–511 `check_data`; C 514–560 `check_fresh_types` (returns None or the sorted names, as stated); C 712–813 `as_loading` (holds the `fresh_types` check); B 359–489 `__init__`; B 450 `fresh_types` on the default problem; B 477 `_selection`; B 807–848 `evaluate_loading`; D 56–77 `_identifier`.

**Item 6, commit E.**
- `git diff 5bd114a..517b1d2` touches `cli.py` (one comment line), `model.py` (the F-0486 branch and the docstring) and `test_fuel_library.py` (one parametrized test).
- The F-0486 branch is placed before the existing no-reference check, so the default-problem message does not change. Its text equals SPEC-COMP-MC01-FUELLIB v1.3 section 3.3 word for word.
- The docstring names both causes, and the test pins the exact message and the `ValueError` base for `("E45G4",)`, `"all"` and `("A", "B")`.
- `test_fuel_library.py` gives 64 passed, and `test_isolation.py` gives 9 passed.
- No `toybwr` module imports `ssga`. A static grep finds no import, and a live run with `fresh_types="all"` leaves no `ssga` module in `sys.modules`.

## Quality and security
- **Item 5, house rules.**
  - **GA-agnostic:** the new manual text names no GA. The new guide text mentions the GA code only in its existing section 13 and in the existing test-suite step.
  - **Voice:** I found no "I", "we" or "our" in the new text. The self-reference is "the developers", and the text is in the active voice. The manual keeps the staff-document register. The guide and the release notes address the reader as they did at 2.0.0.
  - **Two spaces:** every new prose sentence has two spaces after it. New table cells follow the convention of the table they sit in: single spaces in the glossary and Section 5 tables, which held 56 single-spaced rows before this commit, and two spaces in Table J-2. I raised no finding for this.
  - **Version notes:** Appendix H.8 holds them, except one note left in J.2 (**F-0543**).
  - **Glossary:** each of the 20 new or changed glossary entries (17 new, 3 changed) is defined in plain words with a correct example. They are identical in `docs/glossary.md`, manual Appendix I and guide Appendix G. The manual leaves out only the four "(GA code)" entries, as the GA-agnostic rule requires.
- **Internal ids.** The manual has no new internal ids; its 10 CALC ids in Appendix G.5 date from before this commit. The user guide, though, was committed with its workspace frontmatter, which lists dozens of F-, D-, CALC- and SPEC- ids and `status: draft` (**F-0541**, major). It also still carries the `PENDING (count, TEST-RESULTS-2.1.0)` placeholders in section 9 (**F-0542**).
- **Security:** a docs-only commit plus a one-branch code change. I found no secrets and no new side effects.

## House standards (docstrings, voice, terms)
The `reference_keys` docstring names both errors and the spec section. The new test has a docstring that states its spec link and its cases. The `cli.py` comment is now accurate. I give the voice and terms results under Quality and security above.

## Notebook audit (reproduced: not assigned)
I checked the text of CALC-017 v1.3 for F-0475 and F-0500 (cells 0, 2, 19, 20, 45, 46) and the outputs of cells 40 and 42 against the docs. I did not rerun the notebook.

## Test coverage
The F-0486 branch is pinned by an exact-message test over three selections. The 2.1.0 messages the docs quote are covered by `test_fuel_library.py`, and I also reproduced each of them by hand (item 3). I found no gap in what commit E adds.

## Load and lean (the load I assumed; lean findings)
The load I assumed is one user running scripts or an optimizer in one process, as in the brief. Commit E adds a single `if` on a call that is not on the hot path. I found no lean findings.

## Findings raised
- **F-0540** (minor, docs-gap, Writer): Section 5 row 10a calls every coefficient assumed. The fragment and Table J-2 grade C moderate and α, n, s and r weak to weak-to-moderate.
- **F-0541** (major, docs-gap, Writer): the user guide was committed with its workspace YAML frontmatter, which holds internal ids and `status: draft`.
- **F-0542** (minor, docs-gap, Writer): the user guide lines 816 and 999 hold `PENDING (count, TEST-RESULTS-2.1.0)` placeholders.
- **F-0543** (polish, docs-gap, Writer): Appendix J.2 has a version note ("now reads"; "The earlier statement ... no longer holds") that belongs in H.8 only.
- **F-0544** (minor, citation, Researcher): RES-LIT-003 LR-4.1 and CALC-017 give the further hold-down term a range of 0 to −0.005. Section 9, the fragment, Table J-2 and the release notes say "no range given".

Confirmed and closed: **F-0475**, **F-0500**, **F-0501**.

Not checked: the two PDFs against their Markdown sources; the figures J-1 to J-8 against the data, beyond the notebook cell that draws them; and the full test suite (I ran `test_fuel_library.py` and `test_isolation.py` only).
