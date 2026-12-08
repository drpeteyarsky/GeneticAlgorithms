---
id: QA-REVIEW-M4.14
type: review
author_role: qa-reviewer
milestone: M4.14
version: 1.2
status: in-review
owner: team
inputs: ["D-0036 (Phase D step 6; T-M4.14-5)", "D-0038 (T-M4.14-11)", "log/decisions.md row 22", "01-spec/components/programmers-manual.md (v1: sections 2 to 4, done checks 1 to 8; v2.1: sections 4 to 6, done checks 9 to 12)", "docs commit 3, d614576 (parent 74b4848), read by git archive", "build/logs/D-0038-eng/docs-commit-3.txt", "docs commit 4416000 on toybwr-hardening (parent dbafa59, T2), read by git archive", "T2 dbafa59 (tag 2.0.0), read by git archive", "docs/bwr-toy/manual/bwr-toy-manual.md at 4416000", "build/logs/D-0036-eng/docs-commit.txt"]
visible_to: [team-lead, writer, engineer, test-engineer, architect, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M4.14 of the programmer's manual (T-M4.14-5)
Verdict: **pass** (v1, on `4416000`); **pass** (v1.1, on docs commit 3, `d614576`: the source appendices and citations of decision #22, section 4); **pass** (v1.2, on docs commit 4, `7a5a22f`, section 5)

The programmer's manual matches the code at T2. Every code reference resolves, every signature and claim I checked is right, and the Section 17 example runs as printed. It has no line pointers and no internal ids. I found nothing to fix.

## 1. What I reviewed, and on what

- **The document.** `docs/bwr-toy/programmers-manual/bwr-toy-programmers-manual.md` (582 lines, new in `4416000`). As the spec says, there is no PDF of it.
- **The code.** The docs commit changes nothing under `toybwr/`, so the code is T2 (`dbafa59`, tag `2.0.0`). I used `git archive` exports of `/home/user/ga-team` and made no git writes.
- **Environment.** Python 3.13, Linux, run from the root of the export.

## 2. Done checks (spec section 4)

| # | Check | Result |
|---|---|---|
| 1 | Every equation mapped | **Pass.** Table 3 (Section 19) has a row for each of Eq. 1 to 15 of the user manual at `4416000`. Each row names a function that exists. |
| 2 | Every method mapped | **Pass.** Table 3 also has rows for the unnumbered methods of manual 4.1 to 4.10: the outline, the loading order and the control cells (4.1); decoding and encoding (4.2); the standalone solve (4.4); rod groups, rod order, sequence mode and the critical search (4.5); exposures at the target (4.6); and the stuck-rod choice (4.9). The control-cell text also has its own Section 8. |
| 3 | Every public name named | **Pass.** All 14 names in `toybwr.__all__`, every public `ToyBWR` attribute and method of the interface, and every result key are in the Section 20 index and in the section that explains them. |
| 4 | Every code reference resolves | **Pass.** I wrote a script that imports `toybwr` at T2 and resolves every backticked name (329 tokens). All resolve. The only tokens that are not code names are the notation `ToyBWR.attribute` and `ToyBWR.method`, and data file names, which exist in `toybwr/data` and `toybwr/tests/data`. Two data keys, `geometry.quarter_grid` and `geometry.core_radius_nodes`, are not in any shipped file. The manual correctly calls them a legacy form that no shipped file uses, and the code accepts them (`toybwr/checks.py` and `ToyBWR.__init__`). |
| 5 | Correct | **Pass, for the rows and claims I read in the code.** These include the octant assertion on the blade set; the `rod_fraction` formulas; the Illinois search with its 1.1 extrapolation factor and the clip to [0.05·x_max, x_max]; `_cycle_length` (the −1e-4 slope floor and the limit of 2·dE); `_SEAM_MAX_ITER` = 5000; the signatures of `haling_shape`, `critical_search` and `state_solve`; and `_finish_diagnostics` adding `model_version`. Section 8's counts match the model: 22 cells in the base core's quarter, 17 with a blade, 10 rod groups and 11 nodes never rodded. |
| 6 | The example runs | **Pass.** I ran the Section 17 example as printed from the repository root, both from standard input and as a file, with default threads and with one thread. The output matches the printed output exactly, ending with "model: bwr-toy-2.0.0+data.4b40e548443b" and "L_efpd 545.7 cv 0.0". It takes about 0.85 s. |
| 7 | Stand-alone | **Pass, for the parts QA checks.** There are no line numbers, no decision numbers, no finding, dispatch or task ids, and no spec section numbers. It cites the user manual by section, equation and table, and names "the project lead" as the user manual does. Whether the two Beta Tester changes can be made from it is for T-M4.14-6. |
| 8 | Agrees with the user manual | **Pass.** It repeats few numbers. Apart from the example output, the counts in Section 8 agree with the user manual's Figure 1 caption and Appendix B. |

## 3. Other observations (not findings)

- The test-file table lists every test module except `toybwr/tests/__init__.py`, which is empty. That is reasonable.
- It spells "center" throughout (5 uses), as the user manual does.

## Findings

None.

## 4. v1.1: the source appendices and citations (decision #22; T-M4.14-11)

I reviewed docs commit 3, `d614576` (parent `74b4848`), against PROGMAN v2.1. I used `git archive` exports of `/home/user/ga-team`. The only git commands I ran were reads: `git show`, `git rev-parse` and `git archive`. That includes the ones `make_listings.py` runs itself.

| Check | Result |
|---|---|
| 9. Listings exact | **Pass.** See 4.1 |
| 10. Citations resolve | **Pass.** `check_citations.py` exits 0, and a mutation test shows that it catches failures (4.2) |
| 11. Coverage | **Pass.** No Section 20 name is left uncited. Every section from 4 to 17 has citations. I followed 30 citations by eye, 17 of them step citations (4.3) |
| 12. The PDF | **Pass.** See 4.4 |
| Header ids note (5.3 item 6) | **Pass.** It is in all seven appendix headers, Markdown and PDF |
| 6. The example runs | **Pass.** The Section 17 example is unchanged from `74b4848`, and it still prints "L_efpd 545.7 cv 0.0" at T2 |
| 7. Stand-alone | **Pass.** The manual text has no PENDING, no finding, dispatch, task or spec ids, no decision numbers, no "centre" and no "user manual". Internal ids appear only inside the listings, which the spec allows, and the ids note says so |

### 4.1 Listings (check 9)
- **Fresh runs.** I copied `make_listings.py` into two empty folders and ran it with `--repo /home/user/ga-team`. Both runs wrote 8 files: the seven appendices and `symbol-table.md`. Both are byte-identical to each other and to the committed `appendices/` folder, trailing spaces included (`diff -r` and `cmp`). `--check` on the export reports "8 files, 0 differ". The tag `2.0.0` resolves to `dbafa5964614…`.
- **Independent compare.** My own script reads `git show 2.0.0:toybwr/<file>` and strips the `w + 2` prefix of every line. For each line, it checks that the prefix is exactly the right-aligned real line number and that the rest is byte-identical to the source line. All 1,971 lines match:
  - A: `model.py` 1–327;
  - B: `model.py` 328–974;
  - C: `checks.py` 1–804;
  - D: `version.py` 1–67;
  - E: `cli.py` 1–90;
  - F: `__init__.py` 1–30;
  - G: `__main__.py` 1–6.
  The split ranges of `model.py` cover the file once, with no gap and no overlap.
- **Headers.** Each SHA-256 in a header matches the file at the tag and the table in spec 5.3. Each header gives the tag, the commit, "Lines a to b of n", the regeneration sentence and the ids note.

### 4.2 The checker (check 10)
- On the export, `check_citations.py` reports 32 step rows, 0 table failures, 325 citations, 0 failures and 0 uncited Section 20 names, and exits 0.
- **Mutation test.** In a copy, I moved one citation's start past its anchor and added a bare "lines 400–410". The checker reported both and exited 1.

### 4.3 Citations followed by eye (check 11)
I read each citation's sentence against the cited lines at the tag. Each range lands on the code the sentence describes, not merely on a line that contains the anchor.
- **Step citations (17):**
  - `ToyBWR._cycle`: `stuck-cell` 905–915 (the score, unbladed cells set to −inf, the two cold solves, k_stuck, R and sdm); `cold-map` 903–904; `depletion` 891–898 (predictor-corrector, or the start-of-step shape); `violations` 916–919.
  - `ToyBWR.rod_fraction:fraction` 631–636 (both modes, then the mask by `_node_bladed`).
  - `ToyBWR.critical_search`: `search-loop` 712–735; `first-guess` 707 (the clip to [0.05·xmax, xmax]).
  - `ToyBWR._cycle_length:extrapolation` 968–973 (the end case with the −1e-4 slope floor and the 2·dE limit, and the never-reaches case).
  - `ToyBWR.__init__`: `bladed-cells` 407–414; `rod-groups` 417–425 (the mirror, the octant assertion and `cell_group` = −1).
  - `ToyBWR._solve:cap-count` 518–520; `ToyBWR._exposure_at_target:interpolation` 938–941.
  - I also checked `_cycle:efpd`, `state-loop`, `cycle-length`, `peak-power` and `haling-target` against their sentences.
- **Symbol citations (13):** `kinf_two_mode` A 87–102, `core_data_path` A 62–80, `DATA_PATH` A 56, `checks.as_keys` C 484–507, `checks._batch` C 453–476, `ToyBWRInputError` C 32–39, `MODEL_VERSION` D 18, `__version__` D 19, `main` E 16–90, `ToyBWR.version` B 458, `ToyBWR.decode` B 553–571, `ToyBWR._cycle_length` B 943–974 and `ToyBWR._finish_diagnostics` B 523–546. Each range runs from its `def`, `class` or assignment line to the last line of the definition.
- Every section from 4 to 17 has at least one citation. Section 18 (the tests) has none, which is correct, because the tests are not listed.

### 4.4 The PDF (check 12)
- **Build.** I rebuilt it from the export with its `build_pdf.py`, which imports `build()` from the manual's `build_pdf.py`. The result has 66 pages, and its `pdftotext` text is identical to the committed PDF (504,052 bytes).
- **No lost lines.** I parsed the PDF's listing text and rejoined each continuation onto its line. All 1,971 source lines are present, in order, each under its own number, and each equals the source with whitespace ignored. There are 124 continuation lines. Each starts with the mark ↪ and has no line number. I viewed page 41, which has several wraps: the numbers stay aligned and nothing runs past the margin.
- **Table 3.** It is set smaller than the other tables: 7.5 pt text and 7 pt code on page 27, against 9 pt and 8.8 pt for Tables 1 and 2. The class is added only to the table whose caption starts with "Table 3.".
- **Links.** There are 65 link annotations, all to named destinations, and all resolve. There are no URI links and no link to a `.md` file. The `#listing-a` to `#listing-g` targets land on the pages that hold each appendix heading (A p. 34, B p. 40, C p. 50, D p. 62, E p. 63, F and G p. 65).

**Verdict, v1.1: pass.** I found nothing to fix, so I raised no F-0397.

## 5. v1.2: docs commit 4, `7a5a22f` (parent `d614576`)

I worked from exports only. The commit changes three files: the programmer's manual Markdown, its `build_pdf.py` and its PDF.

- **Scripts.**
  - `check_citations.py` exits 0: 326 citations, 0 failures, 0 uncited Section 20 names. That is one more citation than before: the new 8.2 citation `ToyBWR._cycle:stuck-cell` (Appendix B, lines 905–915).
  - `make_listings.py --check --repo /home/user/ga-team` reports 0 of 8 files differ, so the listings are unchanged.
- **Text changes.**
  - Table 7's `cv` row now says that the cited step makes the violations and that the sum is taken in the return statement.
  - 16.4 now points to the manual's Section 8.6, which does define MAJOR.MINOR.PATCH.
  - Section 1 adds the ids sentence.
  - No PENDING, internal ids, "centre" or "user manual" are in the Markdown.
- **Citation links.**
  - The PDF has 510 link annotations: 445 citation links to `L-x-n` destinations and 65 other internal links. All resolve, and there are no URI links and none to `.md`. The 445 includes both fragments of citations that wrap across a line.
  - 326 link rectangles start with the cited first line number, one for each citation. The other 119 are the leading or trailing fragments of wrapped citations, and they carry the same destination.
  - I checked all 134 `L-` destinations against the listing pages. Each is on the page that holds its line, and each sits about 58 pt (about six listing lines) above that line's number. So a click shows the line near the top of the view, a little below the window's top edge. That is acceptable, and I note it only.
  - I sampled 12 links by eye (for example `L-b-545`, `L-b-614` `def rod_fraction`, `L-d-18` `MODEL_VERSION`, `L-b-889` and `L-b-332` `class ToyBWR`). Each lands on its line.
- **Bookmarks.** There are 28: Sections 1 to 20, Source Appendices, and Appendices A to G, each at its page.
- **Validity.** Since `dbafa59`, only `docs/` changed, except `README.md`. Its programmer's manual row was added in `74b4848`, under the rule "only docs/ and README.md". This commit does not touch it.
- **Must-not-ship.** `git ls-tree` holds none of the listed files.

**Verdict, v1.2: pass.** I raised no F-0397.

