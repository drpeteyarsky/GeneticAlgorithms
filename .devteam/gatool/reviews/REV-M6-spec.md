---
id: REV-M6-spec
type: review
author_role: qa-reviewer
milestone: M6.3
version: 1
status: draft
owner: team
inputs: [D-0011 (M6.3 part 1 and M5.5 confirmations), SPEC-REV3-DELTA v10, BN-M6-spec-rev3 v2, docs/gatool/spec.md revision 3 (working tree) and revision 2 (git show HEAD:docs/gatool/spec.md), F-0173, F-0182, F-0183, F-0184, F-0186, F-0187, SPEC-TECH-001 v11 (Section 5), CALC-run_matrix v3, BN-M5.5, REV-M5-reruns, commits 981212c and 37af2ca (my own detached worktrees)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---
# QA review REV-M6-spec of spec revision 3 (from delta version 10) and the M5.5 fixes
Verdict: **pass**

No major or minor issue. Every delta item is in revision 3 as the delta gives it, or is a note by the delta's own marking. Every rerun figure equals the notebook's. F-0173, F-0182 and F-0183 are closed. F-0184's notebook part is confirmed. I raised no new finding.

## Summary (first person)

I did three things.
1. I compared spec revision 3 (the working tree's `docs/gatool/spec.md`, 645 lines) with revision 2 (`git show HEAD:docs/gatool/spec.md`, 489 lines) and with delta version 10, by script and by reading.
2. I followed `run_matrix` version 3's Section 9 from a clean start, in a new detached worktree at 981212c, and reran the 240 `cp+spe` row check and the two new cells of Section 7.7.
3. I checked technical v11 Section 5 rows 2c and 6g, and the repo at the M5.5 tests commit 37af2ca, in a second new detached worktree.

My worktrees and outputs are under `/home/user/gatool-proto/qa-m5/d3/`: `wt-981` (981212c), `wt-37a` (37af2ca), `scripts/`, `out/`, `expected/` and `logs/`. Both worktrees stayed clean (`git status --porcelain` empty). I changed nothing in the repo or in `results/`, and I made no commit. I used one compute process at a time, with the BLAS thread variables at 1.

## Spec compliance

### Item 1: spec revision 3 against delta version 10 (match)

**Method.**
- (a) Every revision 2 line that is not in revision 3 word for word must be a delta anchor or an editorial edit. There are 30 such lines. `difflib` shows them as 35 change blocks, with no line moved. I matched each block to its delta item.
- (b) Every revision 3 line that is not in revision 2 must be delta text. 116 of these lines occur word for word in delta version 10. I read the other 27 one by one. Each is a revision 2 line with a delta change in it, or a heading the delta names.
- (c) Every quoted block of delta Sections 1 to 11 must be in revision 3. I compared whitespace-normalized text for each multi-line block: Δ1 (Section 12 items 6 to 16), Δ2.3, Δ3.3, Δ3.4, Δ6.1, Δ7.1, Δ9.1, Δ9.2, Δ11.3 and Δ11.4. All are **equal**. I checked every single-line text and table row by (b) or by reading.

**Match or finding, per delta item.**

| Delta item | Revision 3 | Result |
|---|---|---|
| Δ0 (items 1 to 16, Pete's answers table) | none | match: not spec text |
| Δ1, status line | line 3 | match: it begins with Δ1's first two sentences, then revision 2's sentences unchanged, then "Revision 3 adds ..." (Δ12 edit 1) |
| Δ1, Section 12 items 6 to 16 | S12, after "Pete also asked ..." | match: equal to the quoted block |
| Δ2.1 | S2.1 item 3 | match |
| Δ2.2, row and command line | Table 3 after `run.data`; paragraph after Table 3 | match |
| Δ2.3 | S6.2, after S6.1 | match: equal, including "(Section 8.5 covers ...)" (version 10) |
| Δ2.4, E13 to E16 and paragraph | Table 14; paragraph after it | match |
| Δ2.5, E8 condition | Table 14 E8 | match: the "E8:" label is in the Code column; the Reason cell is unchanged |
| Δ2.6 | S7.3, after Table 15 | match |
| Δ3.0 | none | match: not spec text |
| Δ3.1 | Table 1, CP row | match: first clause replaced; "plus D_max;" as the delta's "; ..." gives it; rest unchanged |
| Δ3.2, seven cells | Table 12, "In the tool" | match: all seven equal; "Today" cells unchanged except Δ12 edit 6 |
| Δ3.3 | S6.3 | match: equal |
| Δ3.4 | S6.4 | match: equal; item 2 ends at "as before.", without the F-0111 sentence |
| Δ3.4, note (version 10) | none | match: note by the delta's marking |
| Δ3.5, `cp.fresh_gene`, `cp.sig_fresh`, sentence | Table 8; sentence after it | match |
| Δ3.6, Table 13 and paragraph | S6.1 | match: the paragraph "The descriptor names are not fixed ..." is replaced; "A test with a synthetic ..." is unchanged |
| Δ3.7, E12, E17, paragraph, W6, W7 | Tables 14 and 15 | match |
| Δ3.8, Table 11 rows | Table 11 | match |
| Δ3.8, W1 sentence | Table 15, W1 | match (see the remark below) |
| Δ3.8, [D16] note (version 10) | none | match: note by the delta's marking; S9.1 (c) says it |
| Δ4 | none | match: not spec text |
| Δ5.1, row and paragraph | Table 10; paragraph after it | match |
| Δ6.1, paragraph and Table 7 row | S5.3; Table 7 | match: equal |
| Δ7.1 | S8.4, after S8.3 | match: equal |
| Δ7.2, E9 condition | Table 14 E9 | match |
| Δ8.1 | S8.2, after item 4: the lead-in "**Fresh counts per type.**", then the four bullets | match: items 1 to 3 keep their revision 2 words, apart from Δ9.3, Δ9.4 and Δ10.1 |
| Δ9.1 | S8.5 heading, S8.5.1 heading and text | match: equal, with "Section 8.5.2" and "Section 8.2" |
| Δ9.2 | S8.5.2 | match: equal |
| Δ9.3 | S8.2 item 1 | match: ", and a cycle-length flag" after "settling residual"; the sentences "`efpd_extrapolated` is true ..." end the item. The delta's "..." marks the elision, and BN-M6-spec-rev3 records the placement |
| Δ9.4 | end of S8.2 item 3, once | match |
| Δ10.1 | S8.2 item 1, history | match: "the feasibility count (...)" |
| Δ11.1 | S8.1, command and TOML `[fuel]` | match |
| Δ11.2 | S8.2 item 4 | match |
| Δ11.3 | S8.3 items 8 to 11 | match: equal to the delta's one line, split into list lines |
| Δ11.4 | end of S9.1, (a) to (c) as paragraphs | match: equal |
| Δ12 edits 1 to 8 | status line; S2.2 item 1; Table 3 caption; "### 6.1 Generalizing Fuel Types A and B"; S6.1 status note; Table 12 `DESIGN_UD` "Today" cell; S12 heading; S13 item 1 | match: each as given |

**Nothing else in revision 2 changed.** The 30 revision 2 lines that changed are exactly the anchors of Δ1, Δ2.1, Δ3.1, Δ3.2, Δ3.5, Δ3.6, Δ3.7, Δ3.8, Δ5.1, Δ6.1 (paragraph and Table 7), Δ2.5, Δ7.2, Δ9.3 with Δ10.1, Δ9.4, and Δ12 edits 2, 3, 6, 7 and 8. Every other revision 2 line is in revision 3 unchanged and in the same order.

**No editorial edit deletes or rewords a revision 2 requirement.**
- Edits 2, 5, 6 and 8 add a dated status note and keep revision 2's words. Each revision 2 line is still in the new line, whole.
- Edit 4 adds a heading.
- Edits 3 and 7 replace a table caption and a section heading. Neither is a requirement.
- Edit 1 moves delta text, not revision 2 text.

**Remark, no finding.** One character in revision 3 comes from neither the delta nor an editorial edit: a full stop after W1's revision 2 condition "(Table 2)", which is there so that Δ3.8's added sentence can follow. It changes no word and no meaning, and BN-M6-spec-rev3 discloses it.

**Not in scope, for information.** S6.4 item 10 still cites "Section 11, item 4 (c)" and "Section 11, item 4 (b)", which are delta numbers. That is as delta version 10 gives the text, and F-0199 holds it. I found no other delta number in the applied text.

### Item 2: calculation audit, F-0183 and F-0184's notebook part (match)

**Clean start.** I made a new worktree with `git worktree add --detach /home/user/gatool-proto/qa-m5/d3/wt-981 981212c`, as Section 9 now says.
- `git diff --stat 73bf5bc 981212c -- gatool ssga toybwr tests benchmarks` is empty.
- `git status --porcelain` is empty before and after.
- I did not open the Engineers' script folders. I recreated every script from the notebook's own code blocks with a small extractor (`qa-m5/d3/tools/extract2.py`): `matrix_check.py`, `c10_table.py`, `s92.py`, `settle240.py`, `s92_report.py`, `part5_240.py` and `welch_demo.py`.
- I then ran Section 9's commands with `W` = my worktree and compare's `--out` set to a scratch folder.

| Check | What I ran | Compared with | Result |
|---|---|---|---|
| Section 7.7 cell (a) | `part5_240.py` | the notebook's printed output | `diff`: only line 1 differs, the worktree path. Every figure of all 17 rows is equal, `git_commit` 73bf5bc included: **match** |
| Section 7.7 cell (b) | `welch_demo.py` | the notebook's printed output | `diff`: only line 1 differs, the worktree path. All 75 t values, means and SDs are equal, and "4 of 4 Welch lines ... reproduced exactly": **match** |
| 240 `cp+spe` row, C-1.0 | `matrix_check.py`, then `c10_table.py` | the table of Section 7.2 | all 43 lines byte-identical. The row reads 10 files, 10 complete, all pass, 7 of 10 extrapolated, summary 7 of 10, 10 W4 files, waves [0,1,2,3] [4,5,6,7] [8,9], 1.84 (1.78 to 1.94) min. 410 run files, all OK: **match** |
| 240 `cp+spe` row, compare | `gatool compare` for blocks 240 and 240-demo into a scratch folder | the committed `comparison.txt` of each block | both byte-identical. The `cp+spe` row reads F_ref 799.838 ± 0.677, 7 of 10 extrapolated: **match** |
| 240 `cp+spe` row, part 5 | cell (a) | the compare table's "Mean best F_ref by generation" | 797.0569 and 799.8378 equal 797.057 and 799.838. All 12 block 240 rows agree at compare's 3 decimals: **match** |
| Section 7.5 (560 and 764), extra | version 2's `s92.py` for 560, then 764 (1 worker each), then `s92_report.py` | the text of Section 7.5 | identical, apart from the notebook's version note and its heading level (`####` against the script's `##`). Every figure of both cores, all 12 combinations, parts 1 to 5 and the verdict table is equal: **match** |

Section 7.5 has no 240 row, because it covers 560 and 764 only. I read the task's "240 `cp+spe` row check" as the 240 `cp+spe` cell of C-1 that REV-M5-reruns item 2 checked: its C-1.0 line (Section 7.2), its compare row, and now its part 5 row (Section 7.7). I also reran the whole of Section 7.5, so that the check holds whichever row was meant.

**F-0183: closed.** Section 9 names a worktree a reader can make (981212c). Its `git worktree add` command works as written. Every script reads its run files there, and every figure reproduces. The scripts can be recreated from the notebook alone. Section 9's compare command uses the placeholder `<name>=...`, and Section 6.7 gives the code that fills it in, so the notebook stands alone.

**F-0184, notebook part: confirmed.** Section 7.7 has both cells, each with its code, its printed output and its source commits (981212c, and `git_commit` 73bf5bc of the run files). Both reproduce from a clean start. Cell (a) agrees with the committed compare tables. The report part is checked at M6.3 part 2, as the task says. I did not change F-0184's file. During my run (16:55Z) the Technical Writer, its finder, set it to closed, with a line that the report quotes Section 7.7. My confirmation covers the notebook part only.

### Item 3: F-0173 and F-0182 (both closed)

**F-0173: closed.** Technical v11 Section 5:
- The sentence above the table now says that a "keep" row whose Reason cell reads "not in product code: no marker" needs no `shortcut:` marker and no build-note reason.
- Row 2c's Reason cell ends "not in product code: no marker", and so does row 6g's.
- Both rows are still "Keep" with their reasons, and no other row changed meaning.

So P-8 step 2 can accept both rows as the finding asked.

**F-0182: closed.** At 37af2ca (my worktree `wt-37a`):
- `git show --stat 37af2ca` changes two files only: `tests/gatool/data/fuel3.toml` is deleted (6 lines), and `tests/gatool/test_validation.py` gains 2 lines. `tests/gatool/data/` now holds only `bwr_toy_data_3types.json`.
- Row 4's marker is at `tests/gatool/test_validation.py:123-124`, directly above line 125, which loads `bwr_toy_data_3types.json` in `test_e12_missing_descriptors`.
- The marker names its limit (synthetic type C, for tests of generality only) and points to the real case (`test_cores.py::test_fuel_library`, which exists at line 96). Its trigger is live: "replace if toybwr ships a multi-type test file".
- `git grep -n fuel3 -- ':!.devteam'` finds only the 4 lines in `.quickdev/gatool/bundle/` that F-0201 holds. Nothing under `gatool/`, `ssga/`, `tests/` or `benchmarks/` mentions it.
- The repo's working tree has no change under `tests`, `gatool` or `ssga` against 37af2ca.
- `python3 -m pytest -q -p no:cacheprovider tests/gatool/test_validation.py tests/gatool/test_genes.py` at 37af2ca: 84 passed in 109 s (1 process), as BN-M5.5 gives.

**`git grep -n "shortcut:" 37af2ca -- gatool ssga benchmarks tests`** gives 11 markers, the same 11 places as at 73bf5bc, except that `fuel3.toml:2` is now `test_validation.py:123`.

| Marker | Register row (technical v11 Section 5) |
|---|---|
| `gatool/settings.py:77` | 1a |
| `gatool/fom.py:92` | 1c |
| `gatool/fom.py:67` | 1d |
| `gatool/settings.py:39` | 2a |
| `gatool/settings.py:641` | 3d |
| `tests/gatool/test_validation.py:123` | 4 |
| `gatool/settings.py:493` | 6c |
| `gatool/loop.py:119` | 6d |
| `gatool/runner.py:131` | 6f |
| `gatool/runner.py:290` | no row: a shortcut the tool added (no lock on one output folder), recorded in the build notes, as REV-M5-reruns found |
| `tests/gatool/test_presets.py:131` | no row: the `ssga` selection F compared to 1e-9 (F-0122), as REV-M5-reruns found |

Nine markers map to a register row, and every "keep" row with product code has its marker. The other two are not README §4 shortcuts, so the register has no row for them. Each names its limit and an upgrade trigger, and both are unchanged since REV-M5-reruns accepted them. I raise no finding for them. If the Team Lead reads "every marker maps to a row" strictly, the fix is two "for information" rows in technical Section 5.

For information, `gatool/loop.py:119` (row 6d) still has no upgrade trigger in the comment itself. Technical v11 row 6d now gives one ("change only if the spec defines the split", F-0198). F-0198 is not among my inputs, so I do not judge it here.

## Quality and security

The reruns read the committed run files and wrote only to `/home/user/gatool-proto/qa-m5/d3/`. compare's output went to a scratch folder. No secrets, and no side effects on the repo beyond the two `git worktree add` entries in its worktree list.

## House standards (docstrings, voice, terms)

- Every recreated script has a module docstring with its usage. Section 7.7's two cells say what each reads and why.
- The new spec text is the delta's, so its voice is the delta's. The editorial status notes are short and dated.
- The terms that only delta Section 0 item 7 defines are left to the glossary, version 3 (BN-M6-spec-rev3, Known limitations). The glossary is not among my inputs, so I did not check it.

## Notebook audit (reproduced: yes)

`run_matrix` version 3 reproduced from a clean start, in a new worktree at 981212c, with scripts taken from the notebook alone:
- Section 7.2, all 41 rows;
- the block 240 and 240-demo compare tables;
- Section 7.7, cells (a) and (b);
- Section 7.5 in full, both cores.

Every figure is equal at its printed digits. Section 9 now works as written.

## Test coverage

Not part of this task, except F-0182's test file (84 passed at 37af2ca).

## Load and lean (the load I assumed; lean findings)

The load I assumed: one reviewer reruns read-only notebook scripts by hand, on a 4-core machine shared with group B, with one compute process. Cells (a) and (b) take seconds, and C-1.0 under a minute. `s92.py` took 6.2 minutes (560) and 8.1 minutes (764) with one worker, against 3 to 5 minutes with two in the notebook.

Lean: F-0182's fix deletes dead test data and adds a two-line comment. Nothing to raise.

## Findings raised

None. F-0206 to F-0208 are unused.

- **F-0173**: closed by me (finder).
- **F-0182**: closed by me (finder).
- **F-0183**: closed by me (finder).
- **F-0184**: notebook part confirmed here. Its finder closed the file during my run; the report part is still for M6.3 part 2.
