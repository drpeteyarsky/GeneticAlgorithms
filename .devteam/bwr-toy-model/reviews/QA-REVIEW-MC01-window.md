---
id: QA-REVIEW-MC01-window
type: review
author_role: qa-reviewer
milestone: MC-01 (release 2.1.0)
version: 1.1
status: draft
owner: team
inputs: ["D-0046 (T-MC01-5e)", "repository at 72096bf (docs commit), code commit G c3b975a, diff a440f31..c3b975a (read and run only, worktree /tmp)", "toybwr/, docs/bwr-toy/, docs/glossary.md", release/release-notes-2.1.0.md, "SPEC-COMP-MC01-FUELLIB (v1.4)", "SPEC-TECH-001 (v7.23)", SPEC-BEH-001, build/calcs/CALC-019-depletion-window-prototype.ipynb, "build/notes/T-MC01-3 (T-MC01-3g, T-MC01-3i)", build/logs/T-MC01-3j/docs-commit.txt, "D-0047 (T-MC01-5f): docs commit cf839e9", build/logs/T-MC01-3k/docs-commit.txt, "DOCS-FRAG-MC01-LIB (v1.3)", QA-REVIEW-MC01-docs-6d, findings/F-0541, findings/F-0610]
visible_to: [team-lead, qa-reviewer, writer, engineer, liaison]
---

# QA review QA-REVIEW-MC01-window of commit G (depletion window, F-0564) and the 2.1.0 docs commit 72096bf
Verdict: pass with fixes

## Summary (first person)
I reviewed code commit G (`c3b975a`) against SPEC-COMP-MC01-FUELLIB v1.4. I reran CALC-019 from a clean start, and I reviewed the docs delta at `72096bf` against `2a4b439`. I worked in a detached worktree and a scratch folder under `/tmp`. I made no commits.

The code does what v1.4 says. Both suites pass, and the F-0564 messages print exactly as specified. CALC-019 reproduces: every figure except timing is identical to the stored notebook. The Engineer's build check matches it, and so do v1.4 and the docs.

The docs describe the window, the `"all"` limitation, the range of use and the cost as v1.4 and CALC-019 state them. Every message and example I ran prints as shown, and `check_citations.py` passes.

I found one major docs problem, F-0650. Two new sentences (manual 4.7, guide Table 7) and one older sentence in the manual say that a loading at the cap has a true cycle length at or above the cap. The model's own longer window disproves this, so it is the docs side of F-0635.

I confirmed and closed F-0541 and F-0610.

## Spec compliance
**1. Code, `git diff a440f31..c3b975a`.** Three files changed: `toybwr/model.py`, `toybwr/checks.py` and `toybwr/tests/test_fuel_library.py`. Nothing else changed: no data file, no `ssga/*.py`, no `version.py` or `cli.py`, and no change to E-L15's expression or message. `grep` finds no `import ssga` or `from ssga` under `toybwr/`.

| Item (v1.4) | Result |
|---|---|
| Constant | `LIBRARY_N_STEPS = 11` at `model.py:61`, right after `_CORE_FILES`. Its attribute docstring is the 3.4.1 text, word for word. It is not in `__all__`. |
| Rule | `model.py:473–475` holds the two lines of 3.4.1 item 1, word for word, in the same place: after the problem inventory, before `_validate()`. `ft` is `d["fuel_types"]` (line 451) and `sel` comes from `check_fresh_types` (line 391). I checked N and the cap for the default problem, `["A","B"]`, `["A"]`, `["B"]`, `["E45G4"]`, `["A","E45G4"]` and `"all"`: they give 7, 7, 7, 7, 11, 11, 11 and caps of 880.43 or 1271.74 EFPD, as the table in 3.4.1 item 2 says. |
| E-L15 at the effective N | `_validate` runs after the window is set. `"all"` builds on all three cores at N = 11 (T-25). With `LIBRARY_N_STEPS` set to 13, building fails with the E-L15 message (T-25). |
| F-0564 branch | `checks.py` matches the four rows of 3.3. The casefold test is reached only for an undefined name, so a defined `All` can be chosen (T-26). `["E45G4","ALL"]` keeps the full-list message. Both `python -m toybwr --fresh-types ALL --random 1` and `python -m ssga.bwr_toy --fresh-types ALL --random 1` print the one `error:` line from 3.3 and exit with 2. |
| Docstrings | `__init__`, `evaluate_patterns` and `_cycle_length` carry the action 3 sentences. `evaluate_patterns` also lists `search_converged` with shape (P, n_steps + 1), which is correct (`_finish_diagnostics`). `check_fresh_types` `Raises` names the new hints. |
| Moved test values | The only test whose expected values move is T-12, the one item 3 lists. It is split into T-12a and T-12b. T-12b uses a lower bound of state 7's exposure, not section 7's "≥ the default's `L_efpd`". The Engineer recorded this as F-0635, and the data support it (see F-0650). No other existing assertion changed. |

**2. CALC-019, rerun.** I ran `jupyter nbconvert --execute` from a clean start on a fresh export of `2a4b439`, with `TOYBWR_SRC` set to a new folder. It took 12 minutes, because another suite ran at the same time, and exited with 0. I compared every code cell's output with the stored notebook. The only differences are the source path, `tar` notices, wall times and the timing columns of cell 4. The sweep table, identity, E-L15, rule (b), rule comparison, lock and GA-consumer cells are all identical.
- **N = 7 and N = 11 columns** (at cap, extrapolated, `L_efpd` min/median/max and IQR) equal the T-MC01-3g table, v1.4, and the T-MC01-3i build check row for row, on all nine cases.
- **E-L15 margins.** The lowest hot k-inf is 0.41 at N = 7, 0.12 at N = 11 (0.1207 to 0.1234 over the three cores), 0.05 at N = 12 and −0.02 at N = 13. It is always a burned B bundle near 37 GWd/t, as v1.4 3.4.1 and 3.4.2 state.
- **Exposures.** The highest nodal exposure ranges from 51.9 to 65.0 GWd/t at N = 7 and from 57.8 to 67.3 GWd/t at N = 11. v1.4 and the docs say "52 to 65" and "58 to 68". The lowest nodal hot k-inf at any N up to 25 is 0.424, which is the docs' "0.42".
- **Timing.** My ratios do not reproduce the stored 0.94 to 1.54, because the run shared the CPUs with a test suite. This is not a result of the notebook's method, so I raised no finding. The docs' "up to about 1.5 times" rests on the stored clean run.

**3. Docs delta (`2a4b439..72096bf`).**
- **Window text** (manual 4.6, 4.7, Table 7, 8.1 CLI row, H.8, J; guide 2.2, 3.1, 3.4, Table 7, 10, 15.4, 15.5; programmer's manual 4.4, Eq. 11 to 14; glossary). The text matches v1.4 3.4.1. It gives 7 steps for the default problem and for A or B choices, and 11 for any choice with a library type. It gives the 880.43 and 1271.74 EFPD caps, 8 and 12 states, and `n_lim` counting 8 of 12 states. It says no data key sets the window, and that the file value is in `m.data["cycle"]["n_steps"]`. The identity text is correct: same numbers for states 0 to 7, and the same cycle length when the cycle ends within the 7 steps. **Exception: F-0650.**
- **F-0635.** No doc says that a choice's `L_efpd` is at least the default's 7-step value. The three "true cycle length at or above the cap" sentences make the same kind of claim against the cap, and they are false (F-0650).
- **`"all"` limitation.** The docs give the medians 58/60, 135/140 and 184/191, 100 % at 1271.74 EFPD, and the user's duty to control the fresh count. They say the window stops at 11 because E-L15 fails from 13 (−0.02 against 0.12). This is neither stronger nor weaker than 3.4.2.
- **Range of use.** The docs give 0 to 40 GWd/t stated, 52 to 65 at 7 steps, 58 to 68 at 11 steps, k-inf positive and 0.42. This equals 3.4.3.
- **Cost sentence.** "Up to about 1.5 times as much as a 7-step evaluation of the same loading" equals v1.4 3.4.1 ("0.94 to 1.54"; CALC-019's like-for-like ratio).
- **Messages and examples.** All four F-0564 messages, the full-list case and the CLI `error:` line print exactly as printed. The guide 6.5 one-liner prints `60c2dbcdee2c`, which equals the identifier's `.types.` part. Guide section 10 step 1 on `["E45G4","E46G4"]` gives `keff` of shape (1, 12), and `m.data["cycle"]["n_steps"]` is 7. The test counts in guide section 9 (276: 275 passed and 1 skipped; 508: 499 passed and 9 skipped) equal my runs.
- **Citations.** `check_citations.py` at `72096bf` reports 32 step rows, 0 table failures, 356 citations, 0 failures and 0 uncited names. `make_listings.py --check` reports 0 differ. I checked twelve citations of the changed material by hand against `c3b975a`, and all land on the right lines:
  - `model.py`: `LIBRARY_N_STEPS` (A 61), `dE` (B 473), `n_steps` (B 475), `_validate` (500–518), `__init__` (364–498), `_solve` (520–556), `_finish_diagnostics` (558–581), `kinf_cold` (647–652), `_cycle` (888–971), counted states (921), `_cycle_length` extrapolation (1014–1019).
  - `checks.py`: `check_fresh_types` (C 514–571).
- **House rules.** The changed text addresses "you", or speaks of "the developers" in the manual. It stays GA-agnostic ("an optimizer", "whatever generates the loadings"). I found no internal ids (F-, D-, CALC-, SPEC-, "decision #", "rule (a)") in any added line. The version statements on the window are in Appendix H.8. Elsewhere, the window text describes behaviour, not a change. Two "New in version 2.1.0" phrases in the programmer's manual were already there at `2a4b439`, so they are outside this delta.

**4. Confirmations.** I closed F-0541: the guide and the glossary start at their headings, and no shipped Markdown file holds a workspace-record block. I closed F-0610: section 9 step 1 has the pointer, and Appendix D step 3 no longer repeats it. In a copy with `toybwr/` only, the error the guide gives appears as printed.

## Quality and security
The change is one module constant and one line of rule. It adds no input path. The F-0564 checks apply `str.casefold` to values the code has already checked to be `str`. The rule reads `library` with `is True`, so a missing key or `false` both give the file's own window. I found no secrets and no side effects. Neither the notebook rerun nor my scratch scripts wrote anything into the repository.

## House standards (docstrings, voice, terms)
- The docstrings are present and accurate, and the rule line has a comment that explains why.
- The test docstrings name their T-rows. T-12b's docstring names its deviation and F-0635.
- The glossary gains "Depletion window", which is defined where it first appears in manual 4.6 and guide 2.2.

## Notebook audit (reproduced: yes)
CALC-019 reproduced from a clean start. Every non-timing output is identical to the stored notebook (see item 2). The timing columns differ under CPU contention, as expected for wall-clock figures.

## Test coverage
- `python -m pytest toybwr/tests`: 499 passed and 9 skipped. `python -m pytest tests`: 275 passed and 1 skipped. Both equal the build note.
- T-12a/b, T-19, T-20, T-22, T-23, T-25 and T-26 test what v1.4 asks for.
- The GA-side half of T-26 is not in `tests/`. F-0636 already records this, and I checked the behaviour by hand (above). T-21 and T-24 belong to the Test Engineer.
- T-12b's weaker bound is correct (F-0635). Section 7's bound fails on the data.

## Load and lean (the load I assumed; lean findings)
I assumed one person who runs a script or an optimizer in one process, as before. The rule runs once per model build, and an evaluation costs up to about 1.5 times more on a library choice, as the docs state. The change adds no helper, option or abstraction: it uses the existing `n_steps` attribute and `_fail`. I have no lean findings.

## Findings raised
- **F-0650** (major, docs-gap, Writer). Manual 4.7 and guide Table 7 (new), and the manual's core-size paragraph (older), say that a loading at the cap has a true cycle length at or above the cap. On the same loadings, the longer window ends below the cap for many of them. Examples: 560 default, cap 880.43 but at most 761 EFPD at 11 steps; 560 reference loading, 839.32 EFPD; 240 `"all"`, one loading at 1250.97 EFPD with 17 steps. The fix replaces the three sentences and rebuilds the manual PDF.

Confirmed and closed: F-0541 and F-0610.

## Addendum v1.1: confirmation of F-0650 at docs commit cf839e9 (D-0047, T-MC01-5f)
Verdict for this addendum: pass. I confirmed and closed F-0650.

I read `cf839e9` in a detached worktree under `/tmp` and made no commits.
- **The three places.** Manual 4.7 and guide Table 7 now give the bound that holds. A loading at the cap is still above the target k-eff at the last depletion state, so its true cycle length is at least N·ΔE: 684.78 EFPD with 7 steps and 1076.09 EFPD with 11 steps. It can be below or above the cap. The manual's core-size paragraph now says "not resolved by the 7-step window". The Writer also fixed Table B-1 ("880 EFPD (the cap)") and the Appendix C and D paragraphs ("reaches the cap of 880 EFPD"), and added the bound to the 2.1.0 history item.
- **The figures.** Both bounds use the factor that gives the caps (39.1304 EFPD per GWd/t). They agree with CALC-019 and my rerun, and every case listed in F-0650 lies at or above them.
- **Search.** I ran `grep` over docs/, the glossary and the 2.1.0 release notes, and `pdftotext` on both manual PDFs and the slides PDF. No user doc claims that the cap or the 7-step value is a lower bound. The one remaining "at least 880" is in the presentation narration, which F-0672 records. The slides PDF holds no extractable text, so F-0672 must cover slide 12 by eye. The release notes and the changelog in the Release Manager's later commit `66ecb11` give the same correct bound.
- **PDF.** The manual PDF is rebuilt (105 pages, 1,914,897 bytes), and its text matches the new Markdown.
- **Diff `72096bf..cf839e9`.** Five files, all under docs/: the manual (Markdown and PDF), the programmer's manual (Markdown and PDF) and the user guide. The diff holds only the listed fixes (F-0650, F-0660, F-0665 and F-0666). The added lines hold no internal ids and keep each document's voice. I judged only F-0650 and the house rules here. The finders of the other three findings confirm those.
- **Log note, not a finding.** The commit log calls the new manual bullet a "Section 9 advice bullet", but it sits in the limitations list just before Section 13.

New findings: none (F-0679 to F-0681 unused).

