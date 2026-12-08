---
id: QA-REVIEW-M4.8-docs
type: review
author_role: qa-reviewer
milestone: M4.8
version: 1.2
status: in-review
owner: team
inputs: ["D-0031 (QA task, B3; addendum v1.1)", "toybwr-hardening at dd78c52 (docs commit) and cdbb624 (B2a), read by git archive", "01-spec/technical.md (v7.15: 6.6.1, 12, 12.1.2)", "01-spec/components/diffusion-verification.md (v1.4, for F-0296 item 2)", "findings/F-0296.md", "findings/F-0307.md (item 5)", "findings/F-0323.md", "findings/F-0340.md", "findings/F-0356.md", "findings/F-0357.md"]
visible_to: [team-lead, writer, engineer, test-engineer, architect, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M4.8-docs of the 2.0.0 docs (T-M4.8-8)
Verdict: pass with fixes (v1.1); **pass** on docs commit 2, `25ca531` (v1.2, section 7)

The shipped docs match the code at the docs commit, and their #17 text matches SPEC-TECH-001 v7.15 12.1.2. No PENDING mark and no team header shipped. Every example I ran works. I found five small fixes, all in F-0360: one minor and four polish (item 5 was added in v1.1). None changes a number or blocks M4.8.

## 1. What I reviewed, and on what

- **The docs commit.** `dd78c52` on `toybwr-hardening` ("T-M4.8-7: docs for 2.0.0"). I used a `git archive` export of `/home/user/ga-team` and made no git writes.
- **The shipped docs.** `README.md`, `docs/bwr-toy/manual/bwr-toy-manual.md` and its PDF, `docs/bwr-toy/user-guide/bwr-toy-user-guide.md`, `docs/bwr-toy/report.md` and `docs/glossary.md`.
- **The code these docs describe.** Between the tag `2.0.0` (`c477d3b`) and `dd78c52`, nothing in `toybwr/` outside its tests changes, and nothing in `ssga/` or `requirements.txt` changes. So the docs were checked against the 2.0.0 model code.
- **B2a.** Since then the branch has gained `cdbb624` (B2a), which changes only `toybwr/tests/test_physics.py`. I compared that file's syntax trees with docstrings and comments set aside, and its code is identical at `dd78c52` and `cdbb624`. B2a changes no doc, and no result below depends on it.
- **Environment.** Python 3.13, Linux, one BLAS thread for the suites.

## 2. Results

| Check (D-0031 and addendum) | Result |
|---|---|
| Names, keys and defaults (manual 7, 8.3 to 8.5; guide 14) | **Pass.** Each Table 6 name exists with the signature shown. One difference is not a finding: `toybwr.main` also takes a keyword-only `default_data`, which only `ssga.bwr_toy` uses. Every Table 6 (continued) method signature matches. Table 7 lists exactly the 23 keys that `evaluate_patterns` returns, with matching shapes and types (`n_lim` and `model_version` are one value per call). Every shipped value in Table 5 matches `toybwr/data/bwr_toy_data.json`. So do `core_data_path(300)`'s message and its refusal of `560.0` and `True`. |
| Command line (manual 8.5; guide 8) | **Pass.** `python -m toybwr --reference` prints `model: bwr-toy-2.0.0+data.4b40e548443b` on the error stream and one row (728.1, 0.0, 24, 28.80, 1.262, 2.469, −0.0083, 2.095), with exit code 0. `--version` prints the identifier only. A missing `--data` file gives one `error:` line and exit code 2. |
| Numbers (manual 11, 12.1, 13; guide 1) | **Pass, for the ones I recomputed.** On 2.0.0, the reference pattern gives 728 EFPD, 24 fresh assemblies, 28.80 M$, PBPR 1.262, RPF 2.47 and SDM −0.0083. Its BOC rodded peak is 1.64, its Haling target peak 1.52, and its peaks run 1.51 to 1.76 from BOC to 15 GWd/t, then 2.47 at 17.5 GWd/t. The 12.1 dominance ratios are also right: I recomputed the 2.0.0 hot rodded maps of all 370 stored loadings per core, and the per-type maxima on the 240-assembly core are 0.979 (hot ARO), 0.985 (hot rodded) and 0.988 (cold), so "0.979 to 0.988" holds on 2.0.0; on the 764-assembly core the largest flat-start value is 0.99964. I did not recompute the CALC-006 flux errors (9.39 × 10⁻⁵, 9.47 × 10⁻⁵, 1.11 × 10⁻⁵, 3.47 × 10⁻⁵); see section 4. |
| Manual section 9 and Appendix B.1 examples | **Pass.** Section 9 runs as written: 100 loadings, all six arrays of shape (100,). B.1 runs once `keys` is given, as its comment says ((5, 247) keys): the reference loading of the 764-assembly core gives 880.4 EFPD and 76 fresh assemblies. |
| The other examples | **Pass.** I ran all 36 Python blocks of the user guide in order, as one session from the repository root, and every one ran. Every "You should see" output I compared matches, for example `[0] True`, `(4,)`, `(2, 8, 191)`, the 764 shape message, `(75,) (75, 8, 60)`, `True True True` / `True`, `[0.] [0]` and `182 140`. Of the manual's six blocks, four ran. The other two need input the reader supplies: the 8.7 example uses a placeholder file `my_core.json`, and B.1 needs `keys`. |
| 10.1, the 13 unit-test statements (F-0307 item 5) | **Confirmed, with one wording point.** Each statement has its test in `tests/test_bwr_toy.py` (15 tests, 15 passed in 13 s), and each test checks what its statement says. The exception is statement 2's "a full square with no symmetry": that test runs on the quarter-core outline with `symmetry="none"`, not on a square (F-0360 item 2). "All of them pass (`python -m pytest tests`)" holds: the whole suite gave 228 passed and 1 skipped (`tests/test_bwr_toy_adapter.py:694`, version-gated), exit code 0. `python -m pytest -rs toybwr/tests` gave 397 passed and 8 skipped, with the same skip reasons and counts as the guide's table in section 9. |
| Figures (F-0357 item 1) | **Pass.** Running the committed `make_figures.py` on the export reproduces all three figures byte for byte, and it prints `bwr-toy-2.0.0+data.4b40e548443b`. |
| PDF against the Markdown | **Pass, with one layout point.** The PDF has 88 pages and is titled "Toy Boiling Water Reactor Core-Loading Model". All 82 level-1 and level-2 headings and all 17 table and figure captions of the Markdown appear in it. The equations render, with no raw LaTeX in the PDF text, and pages 8 and 9 look right. Table 12-1's values and digits match the Markdown, and its header repeats on its second page. Its flat-start column wraps each value over two lines (F-0360 item 4). |
| #17 wording against SPEC-TECH-001 v7.15 12.1.2 | **Pass.** See section 3. |
| No PENDING mark and no team header (addendum) | **Pass.** Section 3 gives the details. |
| Glossary | **Pass.** `docs/glossary.md`, the manual's Appendix H and the guide's appendix all have the terms 12.1 uses (dominance ratio, warm start, Chebyshev acceleration), and the entries SPEC-TECH-001 13 proposes. |
| `report.md` and `README.md` | **Pass with a fix.** The README's new rows and its Quick Start lines are right, and `python -m toybwr --reference` runs. The report still gives the proof-of-concept model's parameters, for example type B and a hot worth of 0.16, without saying near its top that it predates 2.0.0 (F-0360 item 1). |
| CALC-014 | **Not rerun, as D-0031 says.** The tag `2.0.0` is on `c477d3b`, and the model code and data are unchanged at `dd78c52`, so none of CALC-014's inputs changed. I cite T-M4.12-11 and my M5 note (QA-REVIEW-M5). |

## 3. Decision #17, PENDING marks and headers

**The manual: 12.1 and Table 12-1, against 12.1.2 items 1, 2, 3 and 5.**
- Every fact and number of item 1 is in the manual's 12.1, with the same digits:
  - eight maps of the 764-assembly core, sets 330 to 335, 339 and 340;
  - the 1 × 10⁻⁴ limit;
  - 2.2234 × 10⁻⁴ on set 330, warm started, "about 2.2 times the limit";
  - 1.9026 × 10⁻⁴ on set 333 from a flat start;
  - k-eff within 1 × 10⁻⁶ (largest difference 8.6 × 10⁻⁸);
  - every other map meets 1 × 10⁻⁴;
  - decision #17 accepts the measured values, and the verification holds each map to its own value;
  - a new method gets no exception (decision #14).
- **Table 12-1.** All eight rows match item 2: the flat dominance ratio, the flat value and the warm value, at five significant figures. The extra figure in brackets, the dominance ratio of the warm solve, matches SPEC-TECH-001 6.6.1 for every row, as 12.1.2 allows.
- The text says that sets 331 and 339 meet the limit from a flat start. 12.1.2 allows this.
- The optional history sentence (item 3) is left out. 1.008 × 10⁻⁴ appears nowhere in the manual, so it is not presented as a 2.0.0 figure.
- 1.4665 × 10⁻⁴ appears only as set 330's flat value, never as the worst flat value (item 5).

**The guide: 15.1, against 12.1.2 item 4.** The guide's sentence is item 4 word for word, except that "the customer" reads "the project lead". The manual makes the same change and uses "project lead" for Pete throughout. That fits the manual's style and keeps the facts and the decision, so I accept it. The guide does not introduce the term, so I raised that as polish (F-0360 item 3).

**PENDING marks.** I searched every text file of `docs/` and `README.md` at `dd78c52` for "PENDING" and "provisional":
- No "PENDING" appears anywhere.
- The only "provisional" hits are the literature review's novelty conclusion (in `docs/literature-review/` and `docs/sexual-selection-ga/`), which has nothing to do with #17.
- The PDF text has no "PENDING" and no "provisional" either.
- `docs/fragments/`, `docs/bwr-toy/manual/CHANGES.md` and `docs/bwr-toy/voice-pass-notes.md` are not in the commit.

**Headers.**
- `docs/glossary.md`, the user guide, `report.md` and `README.md` start with their own title, with no YAML block.
- The manual starts with a block holding only `title`, `subtitle` ("…Model Version 2.0.0") and `date` ("December 2026"), which is the block `build_pdf.py` reads. The PDF's title comes from it.
- No team field (`id`, `type`, `author_role`, `visible_to` and so on) is in any shipped doc.

## 4. What I did not check

- **The CALC-006 flux errors** the manual quotes beyond 12.1.2 (the largest values outside the eight maps, and the 240 and 560 figures) are not recomputed. CALC-006 was not among my inputs. The values agree with the 12 guidance in SPEC-TECH-001 where that gives them.
- **Every number in the manual's appendices B to G.** I spot-checked the numbers named in section 2; the rest I did not recompute.
- *(v1.1)* F-0310, F-0311 and F-0314 were left out of the first pass and are now confirmed on head `cdbb624` (section 5).

## 5. Findings and confirmations

| Finding | Result |
|---|---|
| F-0360 (new) | T-M4.8-8: five small fixes for the Writer (one minor, four polish; item 5 added in v1.1). All five fixed in `25ca531`; closed (v1.2). |
| F-0357 | Confirmed, closed. Figures 2 and 3 are redrawn on 2.0.0 and reproduce byte for byte. Both caption marks are gone, and section 11's sentence now gives the 2.0.0 peak (1.64), which I recomputed. No PENDING mark shipped. `docs/fragments/` and the two record files are not in the commit, by intent. |
| F-0323 | Confirmed, closed. Section 6 gives the details. |
| F-0296 item 2 | Confirmed. SPEC-COMP-M4.2-VERIF v1.4, 5 assertion 2 and 6.3, points to SPEC-TECH-001 6.4 V-13 and 6.6.1 as final. Its 1.x bounds (1.008e-4 flat at 1.0085e-4, 1.0296e-4 warm at 1.02965e-4) agree with 6.6.1 rule 6. With items 1, 3 and 4 confirmed in D-0023, I close F-0296. |
| F-0356 item 3 | Confirmed for the Architect: the manual and the guide match 12.1.2, and no PENDING (decision #17) mark remains. The Architect closes F-0356. |
| F-0340 | Confirmed, closed. Both records now name `f729ca8`. At `f729ca8` and at the head `cdbb624`, `tests/test_integration_workers.py` hashes to `b2d43810…bd31697`. |
| F-0310 | Confirmed, closed (v1.1). Table 12-2 agrees with CALC-014 Step 9. 13.5 gives the corrected reason. The CALC-014 name is the same in FINAL and SPEC-TECH 6.10. The PDF rebuilt from `cdbb624` has 88 pages and the same text as the shipped PDF. One wording point in 13.5 went to F-0360 as item 5. |
| F-0311 | Confirmed, closed (v1.1). The tag-to-B diff holds exactly FINAL 7 item 1's six files. The `_2.0.0` pin test passes 7 of 7 and fails when the decision or commit is changed. |
| F-0314 | Confirmed, closed (v1.1). Item 1 as F-0311. CALC-006 removes its export. CALC-009 v1.2 counts 300 distinct cv values. The tag record lists the extra skip. |
| F-0307 item 5 | The 10.1 check is done (section 2). The examples are run. |

## 6. F-0323 in detail

I exported `f729ca8` (before the fix) and `ebc0cc7` (the fix, which changes `benchmarks/analyze.py` only).
- **The failing case.** I made the raw file of the finding with `run --seeds 2 --pop 6 --gens 1 --problems BWR-cost BWR-margin T1` (exit 0).
  - Before the fix, `analyze` exits 1 with "Data cannot be log-scaled because all values are <= 0", and writes no figure.
  - After the fix, it exits 0 and writes `fig2-convergence.png`. Its `results.md` has a "# Figures" section that names the four empty panels (BWR-cost and BWR-margin, median best critical c and median best s), each "not plotted; every plotted median is infinite".
- **No result moves.** On the shipped `results/bwr-toy/raw.json.gz`, the two commits' `results.md`, `significance.json`, `model_versions.json` and `fig2-convergence.png` are byte-identical.
- **Docstrings.** The new functions (`_axis_scale`, `_fig1_panels`, `_fig2_panels`, `figure_notes`) have docstrings that say what each does.

## 7. Docs commit 2, `25ca531` (v1.2, D-0032)

I checked `25ca531` on `toybwr-hardening`, the commit after `cdbb624`, through a `git archive` export, with no git writes.

**What the commit changes: docs only.** Against `cdbb624`, the export differs in exactly five files:
- the manual `.md` and `.pdf`;
- `report.md`;
- the user guide;
- `docs/glossary.md`.

Nothing in `toybwr/`, `ssga/`, `benchmarks/`, `tests/` or `requirements.txt` changes.

**No model number changed.** I compared the number tokens of the five Markdown files before and after.
- The only removals are the internal decision ids (#3, #4, #5, #9, #13, #14, #16, #17) and numbers whose following punctuation changed ("0.16" becomes "0.16.", "0.277" becomes "0.277.", "2.0.0" becomes "2.0.0,").
- The added numbers are all correct:
  - 728 EFPD in the Figure 3 caption is the reference L_efpd of 728.1;
  - the guide's suite count of 229 (228 passed, 1 skipped) is my run of section 2;
  - the remaining additions are in the guide's new B0 example and in references to sections.
- Every Table 12-1 value is unchanged.

**F-0360.** All five items are fixed, and F-0360 is closed:
1. `report.md` opens with a note that it describes the proof-of-concept model before 2.0.0.
2. 10.1 statement 2 now reads "the same outline with no symmetry (reflective on every side)".
3. "Project lead" is explained in the guide and defined in all three glossaries.
4. Table 12-1 is on PDF page 52, and no value wraps.
5. 13.5 now gives "all 300 `cv` values differ" as the reason.

**PDF.** The PDF has 88 pages. I rebuilt it from the commit's Markdown with `build_pdf.py`, in a scratch copy, and the rebuilt PDF's text is identical to the shipped PDF's. All 82 headings and all 17 captions are present.

**Marks, headers and decision ids.**
- No "PENDING" appears, as a whole word, in any `.md` of `docs/`, in `README.md` or in the PDF text.
- No `#<digit>` appears in any `.md` of `docs/`, in `README.md` or in the PDF text.
- Only the manual has a header, and it holds title, subtitle and date only. The guide, glossary, report and README start with their title.

**F-0362 a3, "no per-loading signal".** The manual (12.1, last paragraph) and the guide (15.1) now add two things. First, the scope: deeply rodded hot maps at the beginning of the cycle, with the eight misses on the 764-assembly core. Second, the sentence "the model gives no per-loading signal of this error: each of these solves meets its own stopping test, so the diagnostic keys do not flag it". This is consistent with SPEC-TECH-001 v7.16:
- 6.6.1 records that no solve reaches its cap and that `n_solve_unconverged` is 0 on all evaluations.
- 12.1.2 item 1 describes the same maps.
- The diagnostic keys flag only solves at the cap and rod searches out of tolerance (manual 8.4).

12.1.2 does not itself hold this sentence. It also still quotes "(decision #17)", "(decision #14)" and "the customer", which the docs now leave out on purpose (F-0362 a4). The facts, digits and substance of both decisions are kept, so the docs meet 12.1.2's rule, but its quoted text no longer matches word for word. I raised F-0365 (polish, Architect) to align 12.1.2.

**Other changes I checked.**
- Section 12.1 and 12.2 now say "the project lead" decided. That matches `log/decisions.md` row 14, where the customer chose to keep today's numbers and require a new method to pass outright.
- The guide's new B0 lock-message example matches a real run. I changed `_v0.json`'s commit in a scratch copy, and the two tests the guide names failed. The failure printed the guide's line `assert '111111111111...1111111111111' == '2de313f9fd1e...46afc47066b52'`, with `-` for the expected value and `+` for the file's value.
- The figure itself is unchanged. The new Figure 3 caption names its solid grey line at 1.000 and its dashed end-of-cycle line at 728 EFPD; both are in the figure.

**Verdict on `25ca531`: pass.** F-0360 is closed. F-0365 is open (polish, Architect, spec text only).
