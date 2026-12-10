---
id: REV-M2-spec
type: review
author_role: qa-reviewer
milestone: M2
version: 6
status: draft
owner: team
inputs: [D-0008 (QA task B, REV-M2-spec v6; the Architect's items 1 to 9 of group A), BRIEF-001 version 2, PLAN-MS-001 v9, SPEC-REV3-DELTA v8 and v7, SPEC-BEH-001 v8 and v7, SPEC-TECH-001 v8 and v7, REV-M2-spec v5, REV-M4.4, BN-M4.4 (with its addendum), BN-M4.5a, NOTE-TOYBWR-220 (with its 08:18Z update), F-0105, F-0111, F-0122, F-0123, F-0128, F-0134, F-0136, gatool at 88d908d (read-only git show, for the names in technical Sections 3.7 and 9.1)]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison]
---
# QA review REV-M2-spec of the three M2 documents (spec revision 3 delta, behaviour, technical), version 6
Verdict: pass

## Summary (first person)
This review covers the Architect's version 8 of the delta, behaviour and technical documents. I compared each one with its version 7 line by line (`diff` of the copies in my run folder). I checked each of the Architect's nine items that D-0008 names. I checked the F-0105 text against NOTE-TOYBWR-220's 08:18Z update. I checked the names that Sections 3.7 and 9.1 take from the code against the code at 88d908d (read-only `git show` and `git grep`). I ran no tool and no test.

What I found:
- **All nine items are done as their rulings ask.** Every figure in the F-0105 text matches the 08:18Z note.
- **F-0111 is closed.** The two remaining points and the optional pointer are fixed with the wording I asked for.
- **F-0134 is closed.** Decision #18 is named as Pete's M3 go-ahead. It changes no spec text.
- **Every other v8 change is text.** No customer decision, acceptance criterion or quotation of Pete's words changed. The brief is unchanged.
- **No new finding** on the documents. No major or blocker is open.

**For the Team Lead.** Delta v8 Section 9.1 is customer-owned text that Pete confirmed (decision #15). Version 8 adds measured facts to it: the A and B figures and the toybwr thread's view of GA designs far past the window. It changes no decision, and plan v9 says "Pete hears it at the next contact". So that contact should name the new Δ9.1 paragraph. Otherwise the user guide would quote Δ9.1 text that Pete has not seen.

## Spec compliance

### The Architect's items 1 to 9 (D-0008 group A)

| # | Item | Where in v8 | Result |
|---|---|---|---|
| 1 | F-0111's remaining fixes: the old-gene bullet limited to the `cpga` preset; B-3.31 "at the freeze"; item 10's pointer | Δ3.4 item 2, third bullet; B-3.31; Δ3.4 item 10; Δ0 item 14; Section 3's source line; behaviour note 11 | pass. The bullet reads "the old gene, where the fresh genes are open (the `cpga` preset), draws its two values uniformly". B-3.31 reads "with no exact check at the freeze". Item 10 points to Section 11 item 4 (b) and to technical test 10. No other words changed. |
| 2 | F-0134: one clause on decision #18 (Pete's M3 go-ahead, no spec text) | Δ0 item 1; behaviour note 11; technical version 8 note; the inputs of all three | pass. Plan v9's M3 row agrees ("M3 go-ahead given (decision #18)"). Δ0 item 2 ("D6 to D17") and the Section 0 table are rightly unchanged. |
| 3 | F-0105: the 08:18Z answer in delta 9.1, [B7] (h), T14, Section 6 item 4 and risk 5, quoted from NOTE-TOYBWR-220 | Those five places; Δ9.1's source line; technical Section 11's last paragraph | pass. I checked every figure against the note (below). |
| 4 | F-0122: test 10's 1e-9 reading for `ssga`'s selection F | Technical test 10; Section 8 item 6; M4.3b row | pass. Test 10 says `best_F`, `mean_F` and `app_F` against the stored `*_F_ss` to 1e-9 absolute, and every other field exactly. It gives the reason (the order of terms, up to 2 ulp, no selection changes) and says the test's `shortcut:` comment names F-0122. This is option 1 as ruled. The finder has already closed F-0122 against the built test. |
| 5 | F-0123: the "n/a" display in Section 3.7 | Technical Section 3.7, "Runs without a flag"; M4.6 row | pass. The text matches the code at 88d908d. `compare.py` line 251 prints `n/a: <k> of <n> seeds carry no flag ...`, and `[x]` is printed only when the flag is true (line 274). `runner.py` line 395 maps the flag to `yes`, `no` or `n/a` (`{True: "yes", False: "no", None: "n/a"}`). The text also corrects the finding's "marks no seed": in a mixed configuration, a seed whose flag is true is still marked. |
| 6 | F-0128: option 1 cited | Section 9.1 introduction, parts 2 and 3, "What a failure does"; alternative 32; M4.5 and M4.5c rows | pass. Every seed must pass parts 2 and 3. A failure is a result that goes to the Team Lead. Options 2 and 3 are Pete's, with M4.5's numbers. Pete's S§9.2 quotation is word for word unchanged. |
| 7 | F-0136: option 2 in Section 9.1 part 1, with a named callable | Section 9.1 part 1; Section 11 `run_matrix` row; M4.5c row | pass. No new run-file key. The named callables exist at 88d908d: `RefGenome.report` (genomes.py line 90) and `CPGenome.report` (line 226), both with `keep_loadings=True`; `check_ref(lay, loadings)` (line 252); `check_cp(cl, dec, loadings)` (line 281); and `ssga.cpga.express(cl, g)` (cpga.py line 460). `runner._design` calls `comp.report(g)` and stores its record, as the text says. The added rule that the re-applied result equal the stored `valid` and `invalid_reasons` is stricter than the ruling, but it follows from the stored fields and does not change S§9.2. |
| 8 | The M4.5 worktree and M4.5-commit text in Sections 7.3 and 8 | Section 7.3 items 3, 5 and new item 6; Section 8 step 1, items 3 and 5; Section 3.11; glossary "M4.5 commit"; risks 6 and 12 | pass. It agrees with plan v9 (the M4.5 split and the worktree), with BN-M4.4's addendum and with BN-M4.5a: the commit 73bf5bc; `gatool/`, `ssga/` and `toybwr/` changed only by the record and text changes; the driver imports from its own checkout. The reason given (workspace commits move HEAD, and `git_commit` records HEAD) is sound. Section 8 item 3 keeps "Any later change ... that can change a number forces a rerun". |
| 9 | Sections 4 and 12 to plan v9 | Section 4 rows M4.3b to M4.6, new rows M4.5a, M4.5b and M4.5c; Section 12; [B6] | pass. The M4.5a, M4.5b and M4.5c rows match plan v9's table and done-when criteria. In Section 12, risks 2a, 4 and 11 are closed, 12 and 13 are new, 5a stands, and the design's own risks are renumbered 14 to 16, as plan v9's risk list gives. The freeze figures (t −0.90 to +0.85; +0.10 to −1.43 SE; 9 of 10 extrapolated; 63,308 and 1,052 rows) agree with BN-M4.4. |

### F-0105's text against NOTE-TOYBWR-220, update 08:18Z
I checked each figure in delta Δ9.1, [B7] (h), T14, Section 6 item 4 and risk 5:
- **The design sets.** Shipped reference and regression loadings plus 300 random-key loadings per core (321 on 240; 311 on 560 and 764), and no GA designs. Three sets: the default problem, `["E45G4","E46G4"]` (11-step window) and `["A","B"]` (7-step window). Spearman is taken over the extrapolated rows only. All of these match.
- **The default problem.** Medians +14, +92, +187, +300 and +370 EFPD, pooled over the three cores (267 rows). Spearman 0.970 on 560 (67 rows) and 0.962 on 764 (197 rows). These match.
- **`["A","B"]`.** Medians +7, +52, +127, +189 and +291 EFPD, and +406 beyond 6 steps. Spearman 0.692 on 560 (306 rows), 0.526 on 764 (307 rows) and 0.969 on 240 (216 rows). These match.
- **The library pair.** 0.980 on 764 (29 rows), and too few rows on 240 and 560. This is in [B7] (h) only, which is enough. Δ9.1 says "Two of their sets matter here", which is a fair choice for Pete.
- **The correction.** The 03:41Z "+145 at 2-3 steps" was pooled over all sets. This matches.
- **The toybwr thread's view.** GA designs far past the window on 560 and 764 probably behave like the A and B set. `L_extrap_efpd` there measures "how reactive" a design still is, not a predicted length. Δ9.1 and Section 6 item 4 paraphrase this faithfully. Section 6 item 4 writes the amount as `L_efpd − window_efpd`. For an extrapolated design this equals toybwr's `L_extrap_efpd` ([B7] (f)), so the meaning is the same.
- The F-0056 sentence on `eoc` is kept word for word in Δ9.1. The M3.4b `specpga` span (+14 to +187 EFPD) in Section 6 item 4 is unchanged and still right.

### Every other v8 change: text only, no decision changed
- **Status and history** (plan v8 to v9; M4.3b and M4.4 accepted; the freeze stands at 88d908d; the M4.4 notebooks done; risk 8's mitigation built). These agree with plan v9, REV-M4.4 and BN-M4.4.
- **Text slip.** Section 6 item 6 now points to risk 6, which is the right risk for toybwr changes.
- **Section 8 item 5's added clause** (a toybwr change on main now touches only M4.5) follows from the freeze standing.
- **Section 8 step 1's import rule** moves from the repo's `toybwr/` to the M4.5 worktree's `toybwr/`. This is the Team Lead's planning decision in plan v9 (risk 12), not a customer decision. The worktree's `toybwr/` is the same tree as 576c314's, and BN-M4.4's addendum and BN-M4.5a both say `toybwr/` is unchanged.
- **Test 10's data and milestone columns** gain M4.3b, which matches F-0122.

I found no change to a customer decision, an acceptance criterion, B-rule behaviour or Pete's quoted words. The only customer-owned text with new content is Δ9.1, which holds measured facts (see "For the Team Lead" above).

## Quality and security
- No code and no secrets. My review was read-only. The `git` commands I used were `show`, `grep` and `branch -r --contains`.
- Section 9.1 part 1's check against the stored `valid` and `invalid_reasons` adds a guard against a wrong genome rebuild. It is good practice.

## House standards (docstrings, voice, terms)
- **Voice.** All three documents use the first person. Pass.
- **Terms.** "M4.5 commit" is defined in the technical glossary and where it first appears (Section 8 item 3). "Detached worktree" is used without a glossary entry. It is a standard git term and is explained in context ("outside the repo working tree"), so I raise no finding. I propose a glossary entry to the Writer: "detached worktree: a second checkout of one commit, outside the repository's working folder, that no branch moves".
- **Docstrings.** Not applicable.

## Notebook audit (reproduced: not assigned)
No notebook was in scope.

## Test coverage
- Test 10 now states the exact form of the `ssga` tolerance (F-0122).
- Section 9.1 part 1 now has a callable that a test plan can name. The Test Engineer confirms F-0136 in test plan v3.
- No gap that I can make concrete.

## Load and lean (the load I assumed; lean findings)
- **Load assumed.** One person runs the tool, with up to 4 worker processes on one machine, in chunks under the 2-hour session limit (unchanged from v5). The worktree rule adds no load.
- **Lean.** No finding. Part 1 reuses `report(g)` and part 2's re-evaluation (rung 2), and no new run-file key is added.

## Findings raised

| Id | Severity | Owner | Routed to | Summary | Status after this review |
|---|---|---|---|---|---|
| F-0111 (mine) | minor | team | architect | The old-gene bullet, B-3.31 and item 10's pointer are fixed as asked | closed |
| F-0134 (mine) | polish | team | architect | Decision #18 is named (the M3 go-ahead; no spec text) | closed |
| F-0105 | minor | team | — | The 08:18Z answer is written in all five places, and every figure matches the note. The Architect closed it as finder. | closed (confirmed) |
| F-0122, F-0128 | minor | team | — | The rulings are written in as decided | closed (unchanged) |
| F-0123, F-0136 | polish, minor | team | — | Text confirmed against the ruling and the code at 88d908d. The finders close them. | unchanged (fixed-pending-confirmation) |

No new finding from this review.
