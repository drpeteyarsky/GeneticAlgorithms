---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M5.5
version: 12
status: approved
owner: team
inputs: [D-0013, TEST-RESULTS-M6 v1, REV-M6-docs, F-0204, F-0205, F-0209, F-0214, F-0215, F-0218 to F-0220, F-0222, F-0223, D-0012, D-0011, TEST-RESULTS-M5 v1, REV-M5, REV-M5-reruns, F-0188, F-0199, F-0201, F-0210 to F-0213, D-0010, decision 20 (check-in 3 option A), REV-M4.5, CALC run_matrix v2, SPEC-TECH-001 v9, TEST-PLAN-001 v4, F-0143, F-0148, F-0152 to F-0158, F-0164, F-0167, F-0168, BRIEF-001 version 2, UC-001, DECISIONS (1 to 20), docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, SPEC-REV3-DELTA v4, SPEC-BEH-001 v4, SPEC-TECH-001 v4, REV-M2-spec v3, REV-M3-prototypes, REV-M4.1, BN-M3.4, BN-M3.5, BN-M4.1 v2, BN-M4.2a, NOTE-TOYBWR-220 (with its 03:41Z update), CALC extrapolation_exposure, CALC loading_gene, F-0001 to F-0086, F-0100, BN-M3.4b, BN-M3.5b, BN-M4.3a, CALC extrapolation_220_build, CALC loading_gene_draw, NOTE-TOYBWR-220 (05:10Z update), D-0004, D-0005, D-0006, D-0007, D-0008, REV-M2-spec v4, REV-M2-spec v5, REV-M4.2b, REV-M4.3b, REV-M4.4, BN-M4.4, NOTE-TOYBWR-220 (08:18Z update), F-0122 to F-0140, REV-M3-prototypes v4, REV-M4.2a, REV-M4.3a, TEST-PLAN-001 v1, BN-M4.1d, BN-M4.2b, CALC extrapolation_220_build v2, CALC loading_gene_gaussian, F-0095 to F-0117]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Milestones
Track: **standard** from D-0005 (fast track of decision #7 left on a trigger set in plan v5; reasons below)
Team: lean (decision #7) — roster in 02-plan/team.md (no Researcher, no Planner, no Beta Tester; Technical Writer kept)

Version 12 (D-0013). M5.5 is almost done, and M6.3 has reported. No re-plan: the work follows version 11, with these changes.

**What changed.**
- **M5.5:** every M5 finding is closed except two new minor ones from P-9 (F-0214, F-0215). P-9 passed at 28baf1f, with a supplement for one table the script skipped (F-0215). AC-7's listing part is met.
- **M6.2 done:** spec revision 3 is committed (0d2c745, then 1673cee with F-0199's edit).
- **M6.3 reported:** REV-M6-docs "pass with fixes" and P-10 (71 of 83 rows pass) raised six findings, all minor, all text or notebook prose. No number of the tool changes; no product-code change; nothing is rerun but one read-only notebook cell (F-0204).
- **One last fix round (D-0013 groups H and I),** then the finders' confirmations (group J). P-10's inputs widen to the stored module folders and the spec, so that its five not-checkable rows are checked.
- **The M5→M6 gate is declared in advance** in D-0013, on stated conditions. The voice check and the M6.4 walk-through follow without another dispatch from me unless a condition fails.
- **F-0209 is customer-owned** (polish). It goes to Pete as one walk-through question; nothing waits on it.
- **My lessons appendix exists** (`docs/appendices/_lessons.md`, version 1).

Version 11's text follows; where it differs from the above, version 12 holds.

Version 11 (D-0012). M5.1 to M5.4 are done, and M5.5 is under way. No re-plan: the work follows version 10 and D-0011, with these changes.

**What changed.**
- **M5.2 done.** Test plan v5 ran at the M5 commit 531e477: every id passes except P-9 (C-5). P-1: 656 passed, 6 skipped. P-2 5/5, so AC-3 is met. P-5 reproduces `run_matrix` v2 with 0 differences. S§9.2 on 560 and 764 is recorded as decision #20 says. REV-M5: pass with fixes (F-0210 to F-0213, text only).
- **P-9 fails on one real gap, F-0188 (raised to major).** The three `ssga` modules have excerpts only in Appendix J. AC-7 asks for one listing appendix per module, so the Writer lists them whole (D-0012 G1), and the Test Engineer reruns P-9 with a widened `check_listings.py` (E2). AC-7 is not met until then. Grouping several modules under one appendix letter (A, J) goes to Pete as a walk-through question.
- **No product-code change.** Risk 14 did not happen at M5. The listings stay generated from 73bf5bc, and nothing is rerun.
- **M6.2:** spec revision 3 is complete in the working tree (delta v10, technical v11). F-0199 adds one editorial edit (delta v11), made after a first spec commit, so that the second commit's diff shows exactly that edit (G2).
- **Commits added:** the M5.5b tests commit (`check_listings.py` only) and the second spec commit. The docs commit now also waits for G1.
- **Rulings.** F-0201: checks for `fuel3` name the delivered paths; the quick-dev bundle stays (closed). F-0210 to F-0213: fixed in results-M5 v2 and confirmed by QA at F1.
- **The M5→M6 gate** moves to D-0013, when every M5 finding is closed by its finder.

Version 10's text follows; where it differs from the above, version 11 holds.

Version 10 (D-0010). M4 is done, and M5 starts. Pete answered check-in 3 (decision #20, option A). No re-plan: the work follows version 9, with these changes.

**What changed.**
- **M4.5 accepted.** REV-M4.5 passed with fixes (F-0125 closed; F-0148 polish, moot in v2). `run_matrix` v2 rebuilds the CP genome as technical v9 says (F-0154), and all 240 designs on 560 and 764 are consistent; no verdict changed. F-0153 and F-0154 are closed. My calculation audit of v2 is QA's rerun of the two changed cells (D-0010 A2) and the Test Engineer's recomputation of every figure (P-5).
- **M4 accepted; the M4→M5 gate is passed (my gate).** The build is complete at the M4.5 commit 73bf5bc, the general docs exist (M4.6 v3), and no team-owned major is open.
- **Decision #20: S§9.2 is recorded as not met on 560 and 764.** Pete chose "A: Record it as it is". The report gives the numbers and the reasons and reports settling as a measurement, as his CPGA report did. No more runs. F-0155 to F-0158 close on it. Risk 5a happened as forecast and is closed by this decision.
- **M2:** technical v9 (text fixes, D-0009) stands; v10 and delta v9 make the last text fixes (F-0143, F-0168, decision #20) as M6.2 applies the delta to the spec.
- **M5 is split into five minor milestones** (table below). The Test Engineer executes test plan v5 and walks the use cases (no Beta Tester). QA reruns the notebooks. The Writer generates the listings.
- **M6 writing starts beside M5,** as documents only: the report draft (M6.1) and spec revision 3 (M6.2). The reviews and the walk-through follow M5 (M6.3, M6.4).
- **No product-code change in M5** unless a defect needs one. F-0152 stays deferred and rides in any such commit. F-0168 is recorded in technical v10, with no code change.
- **Rulings.** F-0167: the third rebuild line stands (`g.dec["converged"]` from the run file). "No findings open" at M5→M6 counts `deferred` as not open.

Version 9's text follows; where it differs from the above, version 10 holds.

Version 9 (D-0008). Every D-0007 group returned, and the freeze stands. No re-plan: the work follows version 8, with these changes.

**What changed.**
- **The freeze stands** from 2026-12-09 (REV-M4.4's date), at commit 88d908d, on toybwr 2.2.0 (576c314). All five conditions of D-0007 hold. `specpga` passed S§9.1 (t −0.90 to +0.85; generations +0.10 to −1.43 SE; 9 of 10 reported designs extrapolated), so `cp+spe` is listed under the frozen 240 identifier, and F-0097 is moot (AC-3 met for all five presets).
- **Accepted:** M4.2b (REV-M4.2b pass with fixes), M4.3b (REV-M4.3b pass), M4.4 (REV-M4.4 pass). M2 v7 stands (REV-M2-spec v5 pass with fixes); v8 makes text fixes only (F-0111, F-0134, F-0105's answer, and my rulings on F-0122, F-0123, F-0128, F-0136).
- **Check-in 2** was sent (variant 3 (a), with the W1 line). Pete's answer is decision #19, pending.
- **M4.5 is split in three.** M4.5a makes the M4.5 commit before the runs: the hall of fame in R12's form (F-0125 with F-0137), `list`'s status text (F-0139), option help (F-0140), test 16's docstring (F-0138), and the run driver `benchmarks/gatool_matrix.py`. None of it may change a number; the Engineer proves it leaf by leaf against 88d908d, and BN-M4.4 gets a dated addendum (technical Section 8 item 3). M4.5b runs the matrix on that commit. M4.5c writes `run_matrix` and commits the results.
- **The long runs run in a detached worktree at the M4.5 commit,** outside the repo tree, because workspace commits share the branch and every run file records HEAD (risk 12).
- **Rulings.** F-0122: option 1 (`ssga`'s selection F compared to 1e-9). F-0128: option 1 (every seed must pass S§9.2 parts 2 and 3; a failure is a result that comes to me, and I decide whether it goes to Pete). F-0136: option 2 (part 1 reapplies the checker; no new run-file key).
- **F-0105 answered** by the toybwr thread (08:18Z): the medians are the default problem pooled over three cores; the random A/B set's ranking (0.53 to 0.69 on 560 and 764) still stands, and GA designs far past the window there probably behave like it. Written into delta 9.1 as measured fact (v8); Pete hears it at the next contact.
- **M4.6:** drafts accepted; version 2 fills the freeze record and the F-0105 text, applies the README §4 patch (F-0100) and the glossary; QA reviews it (REV-M4.6) beside the runs.

Version 8's text follows; where it differs from the above, version 9 holds.

Version 8 (D-0007). Every D-0006 group returned, and Pete gave the M3 go-ahead (decision #18). No re-plan: the work follows version 7, with these changes.

**What changed.**
- **M2 accepted; delta, behaviour and technical approved at v6** on decisions #8 to #18. REV-M2-spec v4 passed with fixes, with no open major. v7 makes text fixes only (F-0111, F-0112, F-0098, F-0099 with F-0117, F-0105, the interface as built).
- **M3 closed.** Every prototype rerun matched (REV-M3-prototypes v4); F-0061 closed; decision #18 "Go ahead".
- **M4.1d accepted.** The merged `toybwr/` equals 576c314's; the interface matches [B7]; no cap. Risk 1 closed.
- **M4.2a accepted** (REV-M4.2a pass with fixes: F-0109 to M4.3b; F-0116 fixed at M4.2b).
- **M4.3a accepted** (REV-M4.3a pass; F-0110 to M4.3b). Its Delta 10 change to the history's `n_feasible` means every comparison with the stored runs leaves `n_feasible` out.
- **M4.2b built** (eb8ba5c); accepted after REV-M4.2b.
  - `cpga` is exact; M3.5b's `cp` seed 0 is reproduced (F_ref 799.424513); `specpga` on 2.2.0 is unchanged by M4.2b apart from the record format.
  - Gaussian check: A share 0.472, under 0.7. Risk 3a closed.
- **R4b:** `specpga` on the 2.2.0 build passes both parts of S§9.1 (closest: generation 75, at −1.43 SE).
- **F-0107: option 1.** S§9.1's 10-more-seeds rerun covers the Welch figures only; a generation outside two standard errors fails the preset.
- **F-0106:** nothing at the freeze runs on toybwr 2.1.0. The freeze replays M3.4b's recordings, which live outside the repo (risk 11).
- **F-0097** (customer, conditional): put to Pete only if `specpga` fails at the freeze.
- **F-0117** (new): the 560 and 764 reference patterns are extrapolated 4 to 5 steps, so S§9.2's bar is probably too high there. The criterion stays; the `run_matrix` notebook reports it (risk 5a).
- **Freeze declaration.** D-0007 declares the freeze in advance, to take effect on five stated conditions (D-0007 Notes); otherwise it comes back to me.
- **Check-in 2** text is in D-0007's Notes. It is sent when the freeze stands and the toybwr thread has answered F-0105. Pete's answer is decision #19 (and #20 for AC-3, if asked).

Version 7's text follows; where it differs from the above, version 8 holds.

Version 7 (D-0006). Pete answered part 2 (decisions #15 to #17) and D-0005's group A returned. No re-plan: the work follows version 6, with these changes.

**What changed.**
- **Decision #15.** Delta v4 and the amended AC-4 are confirmed as written: the override with W7, E17, extrapolation with no upper limit. Brief version 2 carries the new AC-4.
- **Decision #16 (option 2, not my recommendation).** `specpga` is verified by the S§9.1 statistical match on the frozen toybwr only. There is no exact check on 2.1.0, and no AC-3 clause.
  - At the freeze, the 2.1.0 `specpga` run and its budget line go.
  - Once 2.2.0 is merged, `specpga`'s bit-identity test case holds for 2.1.0 only.
  - If `specpga` passes S§9.1 at the freeze, `cp+spe` joins the frozen identifier in `VERIFIED_240_IDS`.
- **Decision #17 and M3.5b: option A, final.** The even first draw removes the bias: `cp` paired F_ref +0.056 against the old gene (t +0.40, 10 seeds), and generation 0 is 0.507 A against 0.857. There is no fallback and no add-on, so M4.5's budget drops the 40-seed block. F-0086 settles the details (Architect v6).
- **M3.4b: M3.4's inference holds on the 2.2.0 build.**
  - The four presets are identical, and the 63,308 rows below the old cap are bit-identical.
  - `specpga`'s figures match the stored runs (all |t| below 1). The generation rule is applied in Cell R4b (D-0006 A).
- **M4.3a built** (0b4b57b): 483 tests passed, the presets are exact, every error and warning code built so far is tested. It is accepted after REV-M4.3a. F-0100 (docs) is queued for M4.6.
- **F-0081:** keep the one-line k-eff fallback for the flag (option 2), so the flag exists on any toybwr version.
- **toybwr 2.2.0** passed its team's checks; release and tag commit 576c314 (its `toybwr/` equals 433a6d5's, which M3.4b used); not on main, awaiting Pete's sign-off. Final accuracy: median overestimate +14, +92, +187, +300, +370 EFPD at 0-1, 1-2, 2-3, 3-4, 4-6 steps past the window.
- **M3 gate.** The M3 go-ahead to Pete is still needed. It goes after QA's reruns (D-0006 group B, items 1 and 2), with the text in D-0006's Notes. M4.2b starts after the go-ahead and the Architect's v6.

Version 6's text follows; where it differs from the above, version 7 holds.

Version 6 (D-0005). This is a re-plan after the M3.4 and M3.5 prototypes. Version 5's decisions stand unless changed here.

**What the prototypes showed.**
- **M3.4 (F-0053).** On toybwr 2.1.0, every preset has evaluations past the depletion window. The 240 reference pattern itself is past it, at 717.42 EFPD against a 684.78 EFPD window. Only `specpga` reaches the 2.1.0 cap:
  - 7,269 evaluations at the cap, 840 of them in the last scored cycle;
  - the reported design at the cap in 5 of 10 seeds.

  toybwr 2.2.0 keeps rows below the old cap bit-identical, so `reference`, `cpga`, `afga` and `ssga` cannot change. `specpga` will change, and it cannot pass decision #7's identity check on 2.2.0. Technical v4 Section 8 tests "past the window", which is the wrong test (F-0062).
- **M3.5.** The mechanics work: (a) 36/36 runs pass, and (c) the old gene keeps `cpga` and `specpga` bit-identical even when A and B carry a `gd2o3_wt_pct`. But on the 240 default problem the loading gene finds worse `cp` designs:
  - F_ref is 0.92 lower (paired t −2.53, 5 seeds);
  - the cycles are A-heavy and long, and PBPR is 1.09.

  The library-wide scale makes generation 0 86 % A (F-0064). For `cp+spe` the difference is small. Risk 4's condition is met for `cp`.
- **toybwr 2.2.0** has code at 0aa00f4 on its branch (not released). The names are as proposed. There is no cap, and it adds `L_extrap_efpd` and the `loading_basis` block. The default 240 problem is bit-identical.

**My decisions.**
- **Standard track.** Plan v5 named "M3.4 finds preset evaluations past the window" as a trigger, and for `specpga` it changes numbers. The interface trigger did not fire. Check-in 1 part 2 becomes the M2 gate. An M3 go-ahead to Pete follows after M3.4b, M3.5b and QA's reruns. M4.2b waits for that go-ahead. M4 work done so far stands. M4.3a and M4.1d go ahead, because neither depends on the open questions.
- **Three questions to Pete** at part 2 (D-0005 Notes):
  1. confirm the delta and the amended AC-4, with four named points (override as he worded it, F-0055 with F-0073; E17; no cap; the AC-4 text);
  2. the default CP gene (F-0050 merged with F-0064), with my recommendation A: the loading gene with an even first-generation type draw, falling back to option B (the old gene without a selection) if M3.5b does not close the gap;
  3. how `specpga` is verified (F-0053), with my recommendation 1: bit-identical to the stored runs on toybwr 2.1.0, then re-baselined on the frozen version, with the comparison shown.

  For information: F-0056 (the fitness rewards extrapolated lengths) with toybwr's measured accuracy.
- **Two new prototypes,** each to settle one question with evidence before M4.2b and M4.4:
  - **M3.4b** checks M3.4's inference on the 2.2.0 build, and measures `specpga` there;
  - **M3.5b** tests the even first-generation draw over 10 seeds.
- **The freeze check is rewritten** (F-0062, Architect v5). Step 2 (c) counts evaluations at the 2.1.0 cap and adds a row-level check that 2.2.0 equals 2.1.0 below the old cap. Step 3 requires `efpd_extrapolated` equal, and covers the four presets that never reach the cap. `specpga` follows Pete's answer.
- **Root-cause pass on the 2.2.0 interface.** F-0066, F-0067 and F-0075 (merged into F-0066) and F-0074 land in one area. The Architect checks every 2.2.0 touchpoint against the note and the 2.2.0 code in v5, and the provisional marks and the cap branch go.
- **M4.2a** is built (436fc20). It is accepted after QA's review (REV-M4.2a, D-0005 group B). **M4.1** is accepted (D-0004 group B).
- **M4.2b may start on toybwr 2.1.0** with synthetic libraries and the table route, once Pete has answered and the M3 go-ahead is given, if 2.2.0 is still not on main. Its 2.2.0 tests then run after M4.1d.

Notebook format: Jupyter is not installed, so calculation notebooks are Markdown files with fenced code blocks and the C13 sections (house standard B0.2 item 4).

## Milestone table

| ID | Parent | Instrumental goal | Local acceptance criteria | Status |
|---|---|---|---|---|
| M2 | — | The technical design covers everything the prototype left open, including Pete's check-in 1 answers. | Delta, behaviour and technical v6 accepted by me: D-0005 items written in (F-0050 with F-0064, F-0053 with F-0062, F-0055 with F-0073, the 2.2.0 root-cause pass, F-0063, F-0065, F-0076), and D-0006's (decisions #15 to #17, F-0081, F-0086); QA review of v6 has no open major; Pete's part 2 answers written in; delta and amended AC-4 (F-0051) confirmed by Pete (M2 gate). | **accepted** (D-0007); delta, behaviour, technical approved at v6 on decisions #8 to #18; v7 done (REV-M2-spec v5 pass with fixes); v8 text fixes ordered (D-0008 A), QA confirms (REV-M2-spec v6, D-0008 B); technical v9 (D-0009); last text fixes at M6.2 (delta v9, technical v10) |
| M3 | — | The project's riskiest assumptions are tested before the full build. | M3.1 to M3.5b each give a proceed or re-plan decision, after QA reran their notebooks; Pete gives the M3 go-ahead. | **closed** (D-0007): every rerun matched (REV-M3-prototypes v4); M3 go-ahead given (decision #18) |
| M3.1 | M3 | The n-dimensional fresh gene keeps the defaults exact. | See version 4. | done: proceed (D-0002); the gene itself is no longer needed (technical v4) |
| M3.2 | M3 | The fuel selection works on the real 2.1.0 interface. | See version 4. | done: proceed, with M3.2b (D-0002) |
| M3.2b | M3 | The cap shares and the preset identity hold on the toybwr commit M4 builds against. | See version 4; F-0061 (single-run band) fixed and confirmed. | done: proceed; F-0044, F-0045, F-0061 closed |
| M3.3 | M3 | Long runs survive the cloud session's 2-hour limit. | See version 4. | done: proceed (D-0002) |
| M3.4 | M3 | toybwr 2.2.0's extrapolation cannot change the presets (F-0053). | See version 5. | done: **re-plan** (D-0005); QA rerun matched |
| M3.4b | M3 | On the 2.2.0 build, the four presets that never reach the cap are unchanged, and `specpga`'s change is measured. | In `/home/user/gatool-proto/m3.4b` (436fc20 with 0aa00f4's `toybwr/`): `reference`, `cpga`, `afga`, `ssga` seeds 0 and 1 identical to the stored runs in every paired field; row-level: every loading of `specpga` seed 0 and `cpga` seed 0 (M3.4's runs) re-evaluated on 2.2.0 gives bit-identical outputs where 2.1.0's `L_efpd` is below the old cap, and `L_efpd` at or above the cap with `L_extrapolated` true at it; `specpga` seeds 0 to 9 on 2.2.0 with the S§9.1 comparison against the stored runs and the extrapolated designs counted; 560 and 764 short runs for information; `build/calcs/extrapolation_220_build.md` (C13); QA reran one row-level case and one `specpga` seed. No result enters the report (pre-release build). | done: **proceed** (D-0006); Cell R4b: `specpga` passes both parts of S§9.1 on the build (D-0007); QA reruns matched |
| M3.5 | M3 | The loading gene works and the presets' old gene stays exact. | See version 5. | done: **proceed with M3.5b** (D-0005); QA reruns matched |
| M3.5b | M3 | An even first-generation type draw removes the loading gene's bias on the default problem. | On `proto/m3.5`, toybwr 2.1.0, provisional loadings: `cp` and `cp+spe` at defaults, 240 default problem, seeds 0 to 9, old gene against v4 loading gene against even-draw loading gene (F_ref, EFPD, cost, PBPR, SDM, share of A at generation 0 and in the reported designs); short runs under S1, S2 and the one-type problem with the even draw; notebook (C13); QA reran `cp` seed 0. **Proceed with option A** if the even-draw gene's paired F_ref difference to the old gene for `cp` is not significantly negative (t above −2.26, 9 degrees of freedom); otherwise option B of question 2. | done: **proceed with option A** (t +0.40; decision #17); QA rerun matched; F-0086 closed |
| M4 | — | The tool meets AC-1 to AC-9 (brief version 2: AC-4 as amended, decision #15; AC-3 unchanged, `specpga` by statistical match on the frozen version, decision #16). | M4.1 to M4.6 accepted; general docs exist. | **accepted** (D-0010): M4.1 to M4.6 accepted; the M4→M5 gate passed |
| M4.1 | M4 | The ported code is hardened and the shortcut register is settled. | See version 5. | **accepted** (D-0005): QA pass after M4.1c (F-0046, F-0047, F-0049, F-0052 closed) |
| M4.1b | M4 | The branch carries the released toybwr 2.1.0, and the W1 rule holds. | See version 4. | done; its identifiers are superseded at M4.1d |
| M4.1c | M4 | E9, the summary and compare are safe in any folder; the dirty flag covers toybwr. | See version 5. | done (3cfbf1c); closed by QA |
| M4.1d | M4 | The branch carries toybwr 2.2.0, and its interface is the one we designed for. | origin/main with the released toybwr 2.2.0 merged, no change to `toybwr/`; recorded: `MODEL_VERSION`, toybwr commit, three default-problem identifiers, loading keys and method, `L_extrapolated`, `L_extrap_efpd`, no cap; compared with technical v5 [B7] (any other difference: stop and report); test 18 with a 2.1.0-format file under 2.2.0 (`ref`, and `cp` on the old gene; F-0066); full suite; `cpga` seed 0 identical to the stored run; `fuel_loadings()` gives a value for every type of every released file. | **accepted** (D-0007): merge f0cfd33 + 1ff3b51; `toybwr/` identical to 576c314; identifiers as expected; no cap; suite passed; F-0095 fixed at M4.2b |
| M4.2a | M4 | The user picks the fresh types per problem; fuel data is read and recorded, never hard-coded. | See version 5, plus QA's review REV-M4.2a with no open major. | **accepted** (D-0007): REV-M4.2a pass with fixes; F-0109 to M4.3b; F-0116 fixed at M4.2b |
| M4.2b | M4 | The CP fresh gene is the assembly loading gene with an even first-generation draw (decision #17); the presets keep the old gene. | As technical v6 specifies: the loading gene as default with the even first-generation draw in v6's random-number form (F-0086); override with W7 (decision #15); old gene pinned; one-type rule; W6 (with F-0065); E12 (a), E17; R5 by F-0066; tests on synthetic libraries and on the repo's toybwr 2.2.0; `cpga` bit-identical to the stored runs on seeds 0 and 1, and `specpga` on seeds 0 and 1 while on toybwr 2.1.0 (not on 2.2.0, decision #16); M3.5b's even-draw `cp` seed 0 reproduced; Gaussian-mutation information check (`build/calcs/loading_gene_gaussian.md`); F-0003, F-0026, F-0054, F-0065, F-0066, F-0086 confirmed. | built (eb8ba5c, on 2.2.0; 531 passed; `cpga` exact; M3.5b's `cp` seed 0 reproduced; Gaussian A share 0.472); accepted after REV-M4.2b (D-0007 A) |
| M4.3a | M4 | Validation, outputs, resume and compare are complete, apart from the extrapolation flags. | See version 5 (technical v4 Section 4 row M4.3a); the five presets identical on seeds 0 and 1; QA's review REV-M4.3a with no open major. | **accepted** (D-0007): REV-M4.3a pass; F-0110 to M4.3b; F-0100 queued for M4.6 |
| M4.3b | M4 | Extrapolated cycle lengths are flagged and counted; one BLAS thread per worker whatever the import order. | As technical v6 specifies: `efpd_extrapolated` from `L_extrapolated`, with the one-line k-eff fallback on a toybwr before 2.2.0 (F-0081), `L_extrap_efpd` not recorded (technical alternative 17), `window_efpd` in every run file, counts in summary and compare; F-0063 as the Architect decides; tests 14, 15 on 2.2.0 and a synthetic file. | **accepted** (D-0008): built 3bee2b0; REV-M4.3b pass; F-0025, F-0109, F-0110 closed |
| M4.4 | M4 | The integrated tool reproduces the presets, and the numbers are frozen. | Technical v6 Section 8: at-cap count and row-level check against 2.1.0 (F-0062); identity of `reference`, `cpga`, `afga`, `ssga` seed 0 between 2.0.0 and the frozen version; `specpga` seeds 0 to 9 on the frozen version against the stored 10 by S§9.1 as pass or fail (decision #16; a failure is reported as toybwr's change, with the extrapolated count, and does not stop the freeze); preset match S§9.1 for the four presets; freeze record (gatool commit, toybwr version and commit, three identifiers); `VERIFIED_240_IDS` as v5 specifies; F-0062 confirmed by its finder; I declare the freeze. Check-in 2 follows. | **accepted; the freeze stands** (D-0008) from 2026-12-09 at 88d908d: all steps pass, `specpga` passes S§9.1, REV-M4.4 pass (items 1 to 7 match); F-0053, F-0062 closed; addendum for the M4.5 commit (M4.5a) |
| M4.5 | M4 | The 10-seed results exist for the report. | AC-6: 12 x 10 seeds on 240, 560 and 764 at defaults (loading gene with the even draw; no add-on, decision #17); the S§10.3 item 4 demonstrations; one model identifier per table; every run file carries the frozen commit; compare tables with extrapolation counts; QA reran one cell per core. | **accepted** (D-0010): 410 run files on 73bf5bc (results commit 981212c); REV-M4.5 pass with fixes; `run_matrix` v2 (all 240 designs consistent, no verdict changed); S§9.2 not met on 560 and 764, recorded as Pete decided (decision #20) |
| M4.5a | M4.5 | The long runs start on one commit, with every run-file record final and a tested driver. | The M4.5 commit: hall of fame in R12's form (F-0125), `list` status (F-0139), option help (F-0140), test 16 docstring (F-0138), `benchmarks/gatool_matrix.py` with a unit test and a smoke wave; leaf-by-leaf comparison with 88d908d shows only the allowed differences; full suite and test 10 pass; clean status; BN-M4.4 addendum; REV-M4.5a (reading) finds no change that can move a number. | done: M4.5 commit 73bf5bc (REV-M4.5a) |
| M4.5b | M4.5 | The 410 seeds of AC-6 and S§10.3 item 4 exist on the M4.5 commit. | Blocks 240, 240-demo, 560, 764 complete in a detached worktree at the M4.5 commit, in chunks under 2 hours with resume; every run file carries the M4.5 commit (no `-dirty`) and its core's frozen identifier; chunk log in `build/notes/M4.5.md`. | done: 410 seeds, 15.8 h of chunk wall time (seeds on 560 and 764 took 1.5 to 2.3 times S-Table 20's estimates; F-0153 closed) |
| M4.5c | M4.5 | The matrix is checked and reported. | `build/calcs/run_matrix.md` (C13) as technical v8 Sections 9.1 and 11 define it (F-0128 option 1; F-0136 option 2); compare tables per block; S§9.2 failures reported and raised as findings; `results/gatool/` committed; REV-M4.5 (QA reran one cell per core) with no open major. | done: `run_matrix` v2 (D-0009 J); REV-M4.5 pass with fixes; F-0154 closed; F-0155 to F-0158 closed on decision #20 |
| M4.6 | M4 | The general docs exist. | Version 5's criteria, plus: the default gene and its even first-generation draw (decision #17, with the delta's plain sentence on generation 0), the override and W7, the extrapolation's measured accuracy (05:10Z figures) and its effect on the fitness (F-0056), how `specpga` is verified (decision #16); F-0100 (README §4 rows 1e, 6e, 8, 9, 10; resume; summary times). | drafts accepted (D-0008); **accepted** at v3 (D-0009; REV-M4.6, F-0145 to F-0147 closed); v4 at M5.4 (F-0164, measured times, decision #20 sentence) |
| M5 | — | The product is verified and no finding is open. | Test plan executed; QA reran the preset-match and run-matrix notebooks; all findings closed by their finders (`deferred` polish counts as not open); source-listing appendices generated by script from the final code. | in progress: M5.1 to M5.4 done; M5.5 nearly done (F-0214, F-0215 left); gate declared in advance in D-0013 |
| M5.1 | M5 | The M5 tests exist and the plan follows decision #20. | Test plan v5 (approved): decision #20 in Section 8.1 item 2 and P-5 step 5; run_matrix v2's figures; Section 12 current. `tests/gatool/test_plan_m5.py` (T21 to T37), `check_s92.py`, `check_listings.py` with docstrings, dry-run in a scratch worktree; P-1 steps 1 to 3 map every id; no product file changed; the Liaison makes the M5 commit. | done: M5 commit 531e477 |
| M5.2 | M5 | Test plan v5 is executed on the M5 commit. | P-0 to P-9 and P-11 by Section 13, in a detached worktree at the M5 commit; `tests/results-M5.md` (C11) with one row per id, the commits and identifiers, and an AC-by-AC verdict; S§9.2 cells on 560 and 764 recorded "not met; recorded as Pete decided (decision #20)"; a finding for each failure. | done: all pass but P-9 (F-0188); REV-M5 pass with fixes (F-0210 to F-0213) |
| M5.3 | M5 | QA's reruns confirm the frozen numbers and the matrix. | P-12: FZ-2a, one FZ-2b case, FZ-2c, FZ-3b, FZ-4 equal to the notebooks and BN-M4.4; C-1 of `run_matrix` v2 for 240 `cp+spe`, 560 `cp+af`, 764 `cp+ss+spe` equal at the printed digits; C-3 register reviewed; F-0148 closed or reopened. `reviews/REV-M5-reruns.md`. | done: every rerun reproduced its notebook (REV-M5-reruns) |
| M5.4 | M5 | The listings and docs are final for the frozen code. | Appendices A to K generated by script from 73bf5bc, each stating its commit; every cross-reference resolves (P-9 confirms); user guide and manual v4 (F-0164; measured times beside S-Table 20; decision #20 sentence); glossary v2. | done (docs commit fab0dbf), except Appendix J: excerpts only (F-0188, major); manual v6 lists the three `ssga` modules whole (D-0012 G1) |
| M5.5 | M5 | Every M5 finding is fixed and confirmed by its finder. | Fixes routed by triage; finders confirm by rerunning their check; regression tests where useful; QA's REV-M5 of `tests/results-M5.md` with no open major; any product-code fix forces the affected reruns (T§8 item 3) and new listings. | nearly done: P-9 pass at 28baf1f (F-0188 closed); F-0214 (Writer, I1) and F-0215 (Test Engineer, H2) left; confirmed in J1 (D-0013) |
| M6 | — | Appendices and the report are walked through and confirmed. | Verification and performance report compiles Tables 16 to 20 and all new results; glossary appendix; lessons learned in `docs/appendices/_lessons.md`. | in progress: M6.2 done; M6.1 and M6.3 in their last fix round (D-0013); M6.4 conditions in D-0013 |
| M6.1 | M6 | The verification and performance report exists. | `docs/general/report.md` (DOCS-GEN-003) in Pete's voice: S§10.2 Tables 16 to 20 (Table 20 with measured times beside the estimates); the freeze and preset match; 12 x 10 seeds on three cores with one identifier and extrapolation counts per table; the S§10.3 item 4 demonstrations; S§9.2 on 560 and 764 as not met, with numbers and reasons (decision #20); generation-0 improvement; extrapolation accuracy; glossary appendix; every number sourced, none computed in the report. | v2 done; v3 in D-0013 (I1: F-0204, F-0205, F-0219, F-0220, F-0222, F-0223) |
| M6.2 | M6 | The spec is revision 3. | Delta v9 (F-0143; Section 12 item 16 recording decision #20) applied verbatim to `docs/gatool/spec.md`; mapping note `build/notes/M6-spec-rev3.md`; technical v10 (F-0168 recorded; decision #20 line); F-0143, F-0167, F-0168 closed by the Architect. | **done**: spec commits 0d2c745 and 1673cee (F-0199 edit); delta v11; mapping note v3; F-0209 (customer, polish) to Pete at M6.4 |
| M6.3 | M6 | The documents are checked. | QA: C-4 (docs; F-0164 confirmed), C-6 (report against the notebooks), spec revision 3 against delta v9; Test Engineer: P-10 spot-check; no open major. | reported: REV-M6-docs pass with fixes (F-0218 to F-0220); P-10 71 of 83 rows pass (F-0222, F-0223); fixes and confirmations in D-0013 (H, I, J) |
| M6.4 | M6 | Pete walks the package through. | Liaison's voice check (AC-7); walk-through of the report, user guide, programmer's manual with listings and glossary, spec revision 3; my lessons learned. | planned: package and conditions in D-0013 Notes; lessons appendix v1 written |
| M7 | — | The customer signs off the delivery. | PR 18 open with code, tests, results and docs; release notes; customer sign-off logged. | planned |

## Single task per minor milestone (lean team, no Planner)

Rows of tasks already done are in versions 4 and 5.

| ID | Role | Inputs | Output | Done when |
|---|---|---|---|---|
| M2 v5 | Architect | the three v4 documents; D-0005 task and Notes; NOTE-TOYBWR-220; BN-M3.4, BN-M3.5, BN-M4.2a; the findings named in D-0005; 2.2.0 code at 0aa00f4 (read only) | the three documents v5; Resolutions | D-0005 A's done-when. |
| M2-QA v6 | QA Reviewer | the three v6 documents, D-0005, D-0006, the decision log, brief v2, REV-M2-spec v3 | REV-M2-spec v4 | Every item checked; F-0073 to F-0076 closed or reopened; no open major. |
| M3.4b | Engineer | F-0053, F-0061, F-0062, F-0063; BN-M3.4; M3.4's scripts and runs; 436fc20; 0aa00f4's `toybwr/` | `build/calcs/extrapolation_220_build.md`; `build/notes/M3.4b.md`; F-0061 text fix | Criteria in the table above. |
| M3.5b | Engineer | F-0050, F-0064, F-0065; BN-M3.5; `loading_gene.md`; `proto/m3.5` | commits on `proto/m3.5`; notebook; `build/notes/M3.5b.md` | Criteria in the table above. |
| M4.3a | Engineer | technical, behaviour, delta v4; decisions #9, #10; F-0014, F-0015, F-0023, F-0048; BN-M3.3, BN-M4.2a; repo at 436fc20 | commits; `build/notes/M4.3a.md` | Criteria in the table above. |
| QA reruns and REV-M4.2a | QA Reviewer | the four M3.4/M3.4b/M3.5/M3.5b notebooks and notes; F-0061; BN-M4.2a; repo at 436fc20 (detached worktree) | dated paragraphs in REV-M3-prototypes; `reviews/REV-M4.2a.md` | Each rerun matches or has a finding; F-0061 closed or reopened; REV-M4.2a has a verdict. |
| M4.1d | Engineer | technical v5; NOTE-TOYBWR-220; BN-M4.1b, BN-M4.2a, BN-M4.3a, BN-M3.4b; F-0066; repo | merge commit; `build/notes/M4.1d.md` | Criteria in the table above. |
| M2 v6 | Architect | the three v5 documents; decisions #15 to #17; D-0006 task; BN-M3.4b, BN-M3.5b; F-0081, F-0086; toybwr 576c314 (read only) | the three documents v6; Resolutions | D-0006 A's done-when. |
| M3.4b R4b | Engineer | M3.4b notebook and runs; S§9.1 | Cell R4b in `extrapolation_220_build.md` v2 | S§9.1 verdict for `specpga` on the 2.2.0 build. |
| REV-M4.3a | QA Reviewer | BN-M4.3a; technical v5; repo at 0b4b57b (detached worktree) | `reviews/REV-M4.3a.md` | A verdict; full suite and slow presets run once. |
| M4.2b | Engineer | technical, behaviour, delta v6; decisions #15 to #17; BN-M3.5b; `proto/m3.5` (read only); repo | commits; `build/notes/M4.2b.md`; `build/calcs/loading_gene_gaussian.md` | Criteria in the table above. |
| M4.3b | Engineer | technical, behaviour, delta v6; BN-M4.1d, BN-M4.2b, BN-M4.3a; REV-M4.2a, REV-M4.3a; F-0009, F-0014, F-0015, F-0063, F-0081, F-0095, F-0109, F-0110; repo at eb8ba5c | commits; `build/notes/M4.3b.md` | Criteria in the table above. |
| REV-M4.2b | QA Reviewer | technical v6; BN-M4.1d, BN-M4.2b, BN-M3.5b; `loading_gene_gaussian.md`; F-0026, F-0054, F-0112, F-0116; eb8ba5c (detached worktree) | `reviews/REV-M4.2b.md` | A verdict; reruns match; F-0116, F-0026, F-0112 closed or reopened. |
| M2 v7 | Architect | the three v6 documents; REV-M2-spec v4; F-0003, F-0098, F-0099, F-0105 to F-0107, F-0111, F-0112, F-0117; docs/cpga/report.md; the toybwr thread's answer to F-0105 | the three documents v7 (approved); Resolutions | D-0007 A's done-when. |
| REV-M4.3b | QA Reviewer | technical v6/v7; BN-M4.3b; F-0025, F-0063, F-0081, F-0109, F-0110; the M4.3b commit (detached worktree) | `reviews/REV-M4.3b.md` | A verdict; F-0025, F-0109, F-0110 closed or reopened. |
| M2-QA v7 | QA Reviewer | the three v7 and v6 documents; REV-M2-spec v4; the findings v7 answers | REV-M2-spec v5 | Every item checked; F-0111 closed or reopened; no open major. |
| Test plan v2 | Test Engineer | brief v2, use cases, the three v7 documents, plan v8, test plan v1; F-0097 to F-0099, F-0107, F-0117 | `tests/test-plan.md` v2 | F-0098, F-0099 closed or reopened; C-1 has a procedure and a pass rule. |
| M4.6 | Technical Writer | brief v2, use cases, the three v7 documents, build notes M3.3 and M4.1 to M4.3b, F-0015, F-0100, F-0105, glossary, code and CLI help at the M4.3b commit | `docs/general/user-guide.md`, `docs/general/programmers-manual.md` drafts | Criteria in the table above; freeze items as placeholders. |
| M4.4 | Engineer | technical v7 (or v6 with D-0007's rulings); test plan; REV-M4.2b, REV-M4.3b; BN-M3.4, M3.4b, M4.1d, M4.2b, M4.3b; M3.4's and M3.4b's notebooks, scripts and recordings; F-0053, F-0062, F-0106, F-0107, F-0117; S§9.1; repo | freeze commit; `build/notes/M4.4-freeze.md`; `build/calcs/toybwr_identity.md`; `build/calcs/preset_match.md` | Criteria in the table above, apart from the declaration. |
| REV-M4.4 | QA Reviewer | the freeze record and both notebooks; technical Section 8; F-0062, F-0106, F-0107; the freeze commit (detached worktree) | `reviews/REV-M4.4.md` | A verdict and a match-or-finding line for each of D-0007 F's items 1 to 7. |
| M4.5a | Engineer | technical, behaviour, delta v7; test plan v2; REV-M4.2b, REV-M4.3b, REV-M4.4; BN-M4.4, M4.3b, M3.3; F-0122, F-0125, F-0137 to F-0140; S§10.3 and Table 20; repo | the M4.5 commit; `build/notes/M4.5a.md`; BN-M4.4 addendum | Criteria in the table above. |
| M2 v8 | Architect | brief v2; the three v7 documents; REV-M2-spec v5; BN-M4.4, NOTE-TOYBWR-220 (08:18Z); F-0105, F-0111, F-0122, F-0123, F-0128, F-0134, F-0136; repo read only | the three documents v8 (approved); Resolutions | D-0008 A's done-when. |
| M2-QA v8 and REV-M4.5a | QA Reviewer | the three v8 and v7 documents; REV-M2-spec v5; BN-M4.4 addendum, BN-M4.5a; the diff 88d908d to the M4.5 commit; F-0105, F-0111, F-0122, F-0123, F-0128, F-0134, F-0136, F-0138 to F-0140 | REV-M2-spec v6; `reviews/REV-M4.5a.md` | Items checked; F-0111, F-0134, F-0138 closed or reopened; no open major. |
| Test plan v3 | Test Engineer | brief v2, use cases, the three v8 documents, plan v9, test plan v2; BN-M4.4, BN-M4.5a; F-0097, F-0122, F-0128, F-0136 | `tests/test-plan.md` v3 | F-0097, F-0136 closed or reopened; every M5 test and walk has a procedure and pass rule. |
| M4.5b | Engineer | technical v8; BN-M4.4 addendum, BN-M4.5a, BN-M3.3; S§9.2, S§10.3, Table 20; the M4.5 commit (worktree) | run folders of four blocks; `build/notes/M4.5.md` | Criteria in the table above. |
| M4.5c | Engineer | technical v8; test plan v3; BN-M4.5; Cell R1 of `extrapolation_220_build.md`; F-0117, F-0123, F-0128, F-0136; CPGA report and convergence script | `build/calcs/run_matrix.md`; compare tables; commit of `results/gatool/` | Criteria in the table above, apart from REV-M4.5. |
| M4.6 v2 | Technical Writer | brief v2, use cases, the three v8 documents; BN-M4.4 addendum, BN-M4.5a, BN-M4.3b, NOTE-TOYBWR-220; the v1 drafts; glossary; F-0100, F-0105, F-0123, F-0137, F-0139, F-0140; CLI help at the M4.5 commit | the two docs v2; `docs/glossary.md` v1; README §4 status table | D-0008 D's done-when. |
| REV-M4.6 | QA Reviewer | brief v2, use cases, the three v8 documents; the docs v2; BN-M4.4 addendum, BN-M4.5a; F-0100, F-0105, F-0123, F-0139, F-0140; the M4.5 commit (read only) | `reviews/REV-M4.6.md` | A verdict; F-0100 closed or reopened. |
| REV-M4.5 | QA Reviewer | technical v8; test plan v3; BN-M4.5a, BN-M4.5; `run_matrix.md`; F-0125 and the M4.5 findings; the M4.5 commit (worktree); `results/gatool/` | `reviews/REV-M4.5.md` | A verdict and a match-or-finding line for D-0008 F's items 1 to 5; F-0125 closed or reopened. |
| Test plan | Test Engineer | brief v2, use cases, delta, behaviour and technical v6, plan v7 | `tests/test-plan.md` | Every AC, behaviour row and use case has a test or check with its milestone. |
| M5.1 | Test Engineer | test plan v4; technical v9, behaviour, delta v8; brief v2, use cases; `run_matrix` v2; BN-M4.4, BN-M4.5a, BN-M4.5; F-0141, F-0148, F-0154 to F-0158, F-0167; repo at HEAD (own worktree) | test plan v5; three M5 files in `tests/gatool/` (uncommitted); P-1 map | Criteria in the table above. |
| M5.2 | Test Engineer | test plan v5 and the P-1 map; technical v9/v10, behaviour, brief, use cases; user guide (as committed), manual and appendices; the four notebooks; BN-M4.4, BN-M4.5a, BN-M4.5; F-0155 to F-0158; the M5, results, M4.5, freeze, 576c314 and dbd6484 commits (own worktrees) | `tests/results-M5.md`; findings | Criteria in the table above. |
| M5.3 | QA Reviewer | `toybwr_identity.md`, `preset_match.md`, `run_matrix.md` v2; build notes; REV-M4.4, REV-M4.5; technical v9 Sections 5, 8, 9.1; test plan v4 C-3, P-8, P-12; F-0148, F-0154; the commits the notebooks name (own worktrees) | `reviews/REV-M5-reruns.md`; F-0148 closed or reopened | Criteria in the table above. |
| M5.4 | Technical Writer | docs v3, glossary v1; F-0152, F-0164; REV-M4.6; technical v9 Sections 7.3, 11, 13; test plan v4 Section 12; `run_matrix` v2 Section 7.3; BN-M4.5, BN-M4.5a; 73bf5bc read only | `docs/appendices/` and their script; docs v4; glossary v2 | Criteria in the table above. |
| M6.1 | Technical Writer (second agent) | brief v2, use cases; spec rev 2 Sections 9, 10; delta v8 Section 9.1; technical v9; behaviour B-4.10; `run_matrix` v2, `preset_match.md`, `toybwr_identity.md`; BN-M4.4, BN-M4.5a, BN-M4.5; REV-M4.5; `results/gatool/` (read only); the CPGA and SPECPGA reports (form) | `docs/general/report.md` v1 | Criteria in the table above. |
| M6.2 | Architect | delta v8, technical v9, behaviour v8; spec rev 2; F-0143, F-0167, F-0168; BN-M4.5; `run_matrix` v2; 73bf5bc's driver (read only) | delta v9; spec rev 3 (repo tree, uncommitted); mapping note; technical v10; three findings closed | Criteria in the table above. |
| M5.5, M6.1, M6.3, M6.4, M7 | as D-0013 orders (groups H, I, J, K; D-0013 supersedes D-0012 for what is left) | as D-0013 lists | as the table above | as the table above |

## Parallel work
**Version 11 (D-0012):**
- **Now:** E2 stage 1 (Test Engineer; computing, at most 2 workers) beside group D (D1, D2 documents; D3 QA, 1 worker).
- **G1** (Writer, Appendix J) after D1; **G2** (Architect, F-0199) after the first spec commit.
- **Commits by the Liaison, kept apart:** the first spec commit (after D3), the second spec commit (after G2), the M5.5b tests commit (`check_listings.py` only, after E2 stage 1), the docs commit (after D1, D2 and G1).
- **Then, in parallel:** E2 stage 2 (P-9) and F2 (P-10), which may share one spawn (at most 2 workers in all), and F1 (QA, reading only).
- **D-0013:** the M5→M6 gate, then the voice check, my lessons appendix and the walk-through (M6.4).
- At most two computing agents at once, as before.

**Version 10 (D-0010):**
- **Group A, now, in parallel:** M5.1 (Test Engineer; computing, 2 workers), M5.3 (QA; computing, 2 workers), M5.4 (Technical Writer), M6.1 (a second Technical Writer agent), M6.2 (Architect). Only M5.1 and M5.3 compute.
- **Commits by the Liaison only, kept apart:** the M5 commit (M5.1's three test files), the docs commit (M5.4), the spec commit (M6.2). Before the M5 commit, `gatool/`, `ssga/`, `toybwr/` and `requirements.txt` equal 73bf5bc.
- **Group B,** after the M5 commit: M5.2 (Test Engineer; 2 workers while M5.3 runs, then 4); P-9 once the docs commit exists.
- **D-0011,** after M5.2 and M5.3: M5.5 (fixes and confirmations), QA's REV-M5, the M5→M6 gate, then M6.3 and M6.4.
- At most two computing agents at once; long steps under `nohup` with a PROGRESS.md, so that a restarted session resumes.

**Version 9 (D-0008):**
- **Group A, now:** M4.5a (repo working tree, alone; 4 workers) and the Architect's v8 (documents).
- **Group B,** after both: QA's REV-M2-spec v6 and REV-M4.5a, and the Test Engineer's plan v3 (reading only; may run beside group C).
- **Group C,** after M4.5a (comparison passing, commit pushed) and decision #19 "Go ahead": M4.5b in a detached worktree at the M4.5 commit, then M4.5c. The only computing agent while it runs; respawned between chunks if needed.
- **Group D,** after group A: the Writer's M4.6 v2 (beside group C). **Group E,** after D: QA's REV-M4.6 (reading only).
- **Group F,** after M4.5c: QA's REV-M4.5 (4 workers, alone).
- **D-0009,** after groups E and F: the M4→M5 gate, and whether any S§9.2 result goes to Pete.
- One computing agent at a time throughout; one committer in the repo tree at a time (M4.5a, then the Liaison, then M4.5c for `results/gatool/` only).

**Version 8 (D-0007):**
- **Group A, now:** M4.3b (repo working tree), QA's REV-M4.2b (detached worktree) and the Architect's v7 (documents). At most two computing agents.
- **Group B,** after M4.3b: QA's REV-M4.3b.
- **Group C,** after the Architect: QA's REV-M2-spec v5 and the Test Engineer's plan v2 (reading only).
- **Group D,** after v7 and REV-M4.3b: the Technical Writer (M4.6), beside M4.4.
- **Group E,** after REV-M4.2b and REV-M4.3b with no open major: M4.4, alone in the repo working tree (4 workers when nothing else computes).
- **Group F,** after M4.4: QA's REV-M4.4. Then the freeze stands on D-0007's conditions, and check-in 2 goes to Pete.
- **D-0008,** after Pete's answer: M4.5 (long runs), M5 test-writing beside it, M4.6 finished with the freeze record.

**Version 7 (D-0006):**
- **Group A, now:** the Architect (v6) and the small M3.4b follow-up (Cell R4b).
- **Group B,** after R4b: QA's reruns and F-0061 first. These gate the **M3 go-ahead**, which is sent when every rerun matches. REV-M4.2a and REV-M4.3a follow, in detached worktrees.
- **Groups C and E,** after the Architect: QA's v6 review and the test plan, in parallel.
- **Group F (M4.2b),** after the go-ahead and v6.
- **Group D (M4.1d),** after toybwr 2.2.0 is on main and v6.
- F and D share the repo working tree, one at a time, in whichever order their inputs arrive. M4.3b (D-0007) follows both.
- At most two computing agents at once.

Version 6's plan, for reference:
- **D-0005 group A, now, in parallel:**
  - Architect (v5, documents only);
  - M3.5b and M3.4b under `/home/user/gatool-proto/` (2 workers each);
  - M4.3a in the repo working tree, alone there.

  Nothing in group A measures time.
- **Group B,** after M3.4b and M3.5b: QA reruns the prototype notebooks and reviews M4.2a. Nothing else computes while it runs.
- **Group C,** after the Architect: QA reviews v5.
- **Group D,** when toybwr 2.2.0 is on main, the Architect's v5 is back and M4.3a has returned: M4.1d.
- **Group E,** after Pete's part 2 answers and brief v2: the test plan.
- **Check-in 1 part 2** (the M2 gate): sent now (D-0005 Notes). The **M3 go-ahead** follows after groups A and B (D-0006).
- **Repo order,** one Engineer at a time in the repo working tree: M4.3a, then M4.1d and M4.2b in whichever order their inputs arrive (M4.2b on 2.1.0 first if 2.2.0 is late), then M4.3b. The Engineer commits only the paths named (and, in M4.1d, the merge commit); the Liaison pushes. PR 18 at M7.
- **Later stages.** M4.6 starts after M4.3b and runs beside M4.4 and M4.5. M5 test-writing runs beside M4.5. Any fix after the freeze that changes numbers forces a rerun of the affected cells.

## Long-run budget

| Block | Seeds | Per seed | Wall time on 4 cores |
|---|---|---|---|
| 240 core, 12 combinations x 10 | 120 | 1 to 2 min | 0.5 to 1 h |
| 240 core, item 4 demonstrations (5 configurations x 10) | 50 | 1 to 2 min | 0.25 to 0.5 h |
| 560 and 764 cores, 12 x 10 each | 240 | 5 to 13 min | about 8 to 9 h |
| Freeze, `specpga` S§9.1 on the frozen version (decision #16; plus 10 seeds per failing figure) | 10 (20) | about 2 min | about 10 to 20 min |

Decision #16 drops the 2.1.0 `specpga` block, and decision #17 drops the add-on (40 old-gene seeds on 560 and 764).

**Measured (version 10; BN-M4.5, `run_matrix` v2 Section 7.3):** 240 48 min, 240-demo 23 min, 560 307 min, 764 567 min of chunk wall time, about 15.8 h in all. On 560 and 764 the seeds took 1.5 to 2.3 times S-Table 20's estimates (about 56 seed-hours). The report gives the measured times beside the estimates (F-0153). M5 adds about 3 to 4 h of testing (P-1, P-2, UW-1 and QA's reruns), with two agents at 2 workers each.

No block uses a fuel selection (S§10.3, AC-6). Linear extrapolation adds no depletion step, so it does not change these times (M3.4b measures it on the 2.2.0 build). Every M4.5 script sets the BLAS thread variables before numpy loads until M4.3b fixes F-0063.

## Check-in plan (standard track from D-0005)
1. **Check-in 1.**
   - Part 1: answered (decisions #8 to #14).
   - Part 2: the M2 gate (D-0005 Notes); answered (decisions #15 to #17). Pete confirms the delta and AC-4, and answers question 2 (the default gene) and question 3 (`specpga`'s verification). He is also told, for information, about progress, toybwr 2.2.0, F-0056 and the return to the standard track.
2. **M3 go-ahead: done** (decision #18, "Go ahead"; sent with the corrections of F-0105 item 3 and F-0111's SPE line). Version 7's text: after M3.4b, M3.5b and QA's reruns (D-0006 group B, items 1 and 2). Text in D-0006's Notes; his answer is decision #18. It gives:
   - the outcome of the first-generation fix, and whether option B was needed;
   - `specpga`'s numbers on the 2.2.0 build;
   - the request to proceed with M4.2b, M4.3b and the freeze.
3. **Check-in 2 (version 8: text in D-0007's Notes).** Sent when the freeze stands on D-0007's five conditions and the toybwr thread has answered F-0105. It asks one question, whether to start the long runs, and gives: the freeze record; toybwr 2.2.0 changes nothing else (row-level replay; four presets exact); `specpga`'s S§9.1 result, with the W1 consequence of a pass stated as our reading of decision #16 (he may object); if `specpga` fails, F-0097's AC-3 question (A recommended: met for four presets, `specpga` reported as toybwr's change); the long-run plan (about 10 hours); the 560 and 764 reference patterns' extrapolation and its effect on S§9.2 (F-0117). His answer is decision #19 (#20 for AC-3).
   Version 7's text: **Check-in 2, at M4.4 exit, before the long runs:** the numerics freeze on toybwr 2.2.0, the identity results (four presets on 2.0.0 against 2.2.0; `specpga` as decided), the preset match. About 10 hours of computing starts here (no add-on, decision #17).
4. **Check-in 3: done** (decision #20, option A, as recommended): S§9.2 recorded as not met on 560 and 764, settling reported as a measurement, no more runs. Text in D-0009's Notes.
5. **M6 walk-through** (M6.4): the report, user guide, programmer's manual with listings and glossary, and spec revision 3, after M6.3's reviews.
6. **M7:** sign-off.

Escalations go to the customer whenever they arise.

## Risks (ranked, D-0013)
Version 12 changes:
- Risk 10 (documentation volume) stays the main schedule risk: one more Writer pass (report v3, manual v7, glossary v4), then the voice check.
- Risk 17 unchanged: the walk-through question on grouped appendices stands.
- New risk 18: **a check passes because it skipped something** (F-0215). Mitigation: the fixed script reports every table it cannot read as "not checked", and P-9 passes only with zero "not checked" entries.

Version 11 changes:
- Risk 14 did not happen at M5: no defect needed a code change. It stays open until M7 (F-0152 and F-0198 stay deferred).
- Risk 16 is partly realised as wording only: placements and editorial edits (F-0186, F-0187, F-0199). Mitigation: each is listed for Pete at M6.4; QA checks revision 3 (D3) and the F-0199 diff (F1).
- New risk 17: **Pete reads AC-7's "one appendix per module" strictly** and objects to appendices that group modules (A, J). Effect: the Writer splits them and the manual's references change; P-9 runs again. Mitigation: a walk-through question; the split is a scripted change of the listings.
- Risk 10 (documentation volume) stays the main schedule risk: the docs commit now waits for G1 as well as D1 and D2.

Version 10 changes:
- Risk 5a closed: it happened (S§9.2 part 3 fails on 560 for all 12 and on 764 for 2), went to Pete at check-in 3, and decision #20 records it.
- Risks 12 and 13 closed: all 410 run files carry 73bf5bc, and the matrix is complete (C-1.0 passes).
- New risk 14: **M5 finds a defect that needs a product-code change.**
  - Effect: the frozen code moves; the cells the change touches must be rerun (T§8 item 3), and the listings are generated again.
  - Mitigation: the suite passed at 73bf5bc (BN-M4.5a); M5 changes no product code unless a defect needs it; F-0152 rides in any such commit; D-0011 decides the scope.
- New risk 15: **sessions restart during M5's long steps** (P-1, P-2, UW-1, QA's preset match).
  - Mitigation: every long step runs under `nohup` with a log; each computing agent keeps a PROGRESS.md and resumes from it when respawned.
- New risk 16: **spec revision 3 differs from the delta Pete confirmed.**
  - Mitigation: the Architect applies the delta verbatim with a mapping note and raises a finding where an item cannot be applied; QA checks revision 3 against delta v9 (M6.3); Pete walks it through at M6.4.
- Risk 10 (documentation volume) is now the main schedule risk: listings, docs v4 and the report run in parallel at M5.4 and M6.1, documents only.

Version 9 changes:
- Risk 2a closed: `specpga` passed S§9.1 at the freeze.
- Risk 11 closed: the freeze is done; the recordings are no longer needed.
- Risk 4 closed: the freeze's steps 2 and 3 (a) passed.
- New risk 12: **M4.5's run files split across commits.** `git_commit` records HEAD, and workspace commits share the branch.
  - Effect: the run_matrix check "every file carries the frozen commit" fails, and the matrix is not one setup.
  - Mitigation: M4.5b runs in a detached worktree at the M4.5 commit; the M4.5 commit is recorded in BN-M4.4's addendum; M4.5c and QA check every file.
- New risk 13: **the agent running the long runs stops before the matrix is done** (context or session limits).
  - Effect: blocks are left part-done.
  - Mitigation: the driver resumes (complete seeds skipped, partial ones rerun); the agent ends only between chunks and hands over the next command; the Liaison respawns the same assignment.
- Risk 5a stands. If a combination fails S§9.2 part 3 on 560 or 764, the finding comes to me, with the window-end line, and D-0009 decides whether it goes to Pete.

Version 8 changes:
- Risk 1 closed: toybwr 2.2.0 is on main, and its `toybwr/` equals 576c314's (M4.1d).
- Risk 3a closed: Gaussian A share 0.472 (M4.2b).
- Risk 2a stands, with a lower likelihood: R4b passes both parts on the build, and M4.2b left `specpga`'s path unchanged. If it fails, F-0097 goes to Pete in check-in 2.
- New risk 5a: **the 560 and 764 reference patterns are extrapolated 4 to 5 steps** (F-0117).
  - Effect: S§9.2's bar is probably too high on those cores, and combinations may fail it for that reason.
  - Mitigation: the criterion stays as written; the `run_matrix` notebook reports the reference pattern's extrapolation and whether it explains a failure; Pete is told at check-in 2.
- New risk 11: **M3.4b's 2.1.0 recordings live outside the repo** (`/home/user/gatool-proto/m3.4b-work/rows210/`, 37 MB; F-0106).
  - Effect: if lost, the freeze's row-level check waits.
  - Mitigation: the M4.4 Engineer checks them first, and remakes them by M3.4b's notebook if needed.
- Risk 4's trigger is unchanged. If the freeze's step 2 or 3 (a) fails, M4.4 stops, and I go to Pete through the Liaison.

Version 7 changes to the list below:
- Risk 2 is closed (Pete answered: decisions #15 to #17).
- Risk 3 is closed (M3.5b passed).
- New risk 2a: **`specpga` fails S§9.1 on the released 2.2.0.**
  - Effect: decision #16 reports it as toybwr's change, and the freeze goes on; `specpga` keeps W1 on the frozen version.
  - Mitigation: M3.4b's figures (all |t| below 1) and Cell R4b; S§9.1's 10-more-seeds rerun.
- New risk 3a: **the Gaussian mutation reintroduces the A bias** (F-0086 item 5).
  - Effect: `cp` with `cp.mutation = gaussian` (a non-default demonstration) leans to A.
  - Mitigation: M4.2b's information check; a finding to me above 0.7 A.
- Risk 1: the release commit is now known (576c314). M4.1d compares main with it.

1. **toybwr 2.2.0 is late, or the released code differs from 0aa00f4.**
   - Effect: M4.1d, M4.2b's 2.2.0 tests, M4.3b, the freeze and the long runs wait.
   - Mitigation: M4.3a now; M4.2b may start on 2.1.0; M3.4b tests the 2.2.0 build now; M4.1d compares the release with technical v5 [B7].
   - Trigger: any difference beyond [B7]: stop and re-plan.
2. **Pete's answers to questions 2 and 3 come late, or differ from my recommendations.**
   - Effect: M4.2b and the M4.4 freeze wait.
   - Mitigation: each option is written in v5's boxes so that the Architect switches text only; the gene is one setting.
3. **The even first-generation draw does not close the loading gene's gap** (M3.5b).
   - Effect: option B applies (the old gene without a selection), and the loading gene is used only on selections.
   - Mitigation: Pete pre-approves the fallback at part 2; the M3 go-ahead reports it.
4. **toybwr 2.2.0 changes more than `specpga`** (rows below the old cap not bit-identical).
   - Effect: the identity check fails for other presets too.
   - Mitigation: M3.4b's row-level check and the four presets on the 2.2.0 build; the freeze repeats it on the release.
   - Trigger: any of the four differs: re-plan and go to Pete.
5. **Extrapolated lengths distort the 560 and 764 results** (F-0056; overestimates of 145 to 406 EFPD beyond two steps).
   - Effect: rankings there rest partly on overestimates.
   - Mitigation: Pete is told at part 2; summary and compare flag and count them; the report states the measured accuracy.
6. **toybwr changes on main again after 2.2.0.** The freeze records the toybwr commit; the dirty flag covers `toybwr/` (F-0047).
7. Long runs under the 2-hour background limit (resume tested in M3.3; chunks under 2 hours).
8. **BLAS thread oversubscription** when numpy loads before gatool (F-0063). Mitigation: a rule in M4.5's driver now, the fix in M4.3b.
9. Reruns after late fixes (numerics freeze at M4.4 exit).
10. Documentation volume (listings generated by script at the end of M5).

## Dependency on toybwr
- **2.1.0.** toybwr 2.1.0 is on main (b1a28ca) and in our branch (781c2a6, M4.1b). M4.3a and M3.5b build and test on it.
- **2.2.0 (MC-02, another team).**
  - Version 8: released and merged to main (PR 20, merge c705670; release 576c314); in our branch at f0cfd33 (M4.1d), `toybwr/` identical to 576c314's. Open question to the toybwr thread: F-0105 (which designs the 05:10Z accuracy figures cover).
  - Version 7: passed the toybwr team's checks; release and tag commit 576c314 (`toybwr/` equal to 433a6d5's and, but for a two-line comment, 0aa00f4's); branch at 758a31e (docs only since); awaiting Pete's sign-off; not on main.
  - Code at 0aa00f4 on `claude/project-thread-xhmbvl`, not released (version 6 text).
  - Interface (NOTE-TOYBWR-220): `fuel_loadings(types=None)`, `loading_basis`, `L_extrapolated`, `L_extrap_efpd`, no cap.
  - Slope rule final; the default 240 problem bit-identical.
  - The 560 and 764 reference cycle lengths change (880.43 to 1081.68 and 1146.28 EFPD).
  - Our two questions are answered: yes, a per-loading flag; yes, the default problem stays bit-identical.
  - M3.4b uses the build, read only, under `/home/user/gatool-proto/`. The Liaison tells me when 2.2.0 is released on main.
- **Freeze.** The freeze is on toybwr 2.2.0 or later (decision #7). The 2.1.0 identifiers of M4.1b are superseded at M4.1d. No result made on 2.1.0 enters the report (decision #16 removed the 2.1.0 `specpga` check).
- toybwr is never changed by this team.
- **F-0001.** Closed by decision #7 (option 2). Its identity check runs 2.0.0 against the frozen version for the four presets that never reach the cap; `specpga` is verified by S§9.1 on the frozen version (decision #16).
