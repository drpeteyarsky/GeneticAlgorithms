---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M3
version: 6
status: approved
owner: team
inputs: [BRIEF-001, UC-001, DECISIONS (#1 to no. 14), docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, SPEC-REV3-DELTA v4, SPEC-BEH-001 v4, SPEC-TECH-001 v4, REV-M2-spec v3, REV-M3-prototypes, REV-M4.1, BN-M3.4, BN-M3.5, BN-M4.1 v2, BN-M4.2a, NOTE-TOYBWR-220 (with its 03:41Z update), CALC extrapolation_exposure, CALC loading_gene, F-0001 to F-0076, D-0004, D-0005]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Milestones
Track: **standard** from D-0005 (fast track of decision #7 left on a trigger set in plan v5; reasons below)
Team: lean (decision #7) — roster in 02-plan/team.md (no Researcher, no Planner, no Beta Tester; Technical Writer kept)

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
| M2 | — | The technical design covers everything the prototype left open, including Pete's check-in 1 answers. | Delta, behaviour and technical v5 accepted by me: D-0005 items written in (F-0050 with F-0064, F-0053 with F-0062, F-0055 with F-0073, the 2.2.0 root-cause pass, F-0063, F-0065, F-0076); QA review of v5 has no open major; Pete's part 2 answers written in; delta and amended AC-4 (F-0051) confirmed by Pete (M2 gate). | v4 accepted as the base for part 2 (D-0005); v5 ordered (D-0005 A); part 2 sent (M2 gate) |
| M3 | — | The project's riskiest assumptions are tested before the full build. | M3.1 to M3.5b each give a proceed or re-plan decision, after QA reran their notebooks; Pete gives the M3 go-ahead. | M3.1 to M3.3 proceed; M3.4 re-plan (done, D-0005); M3.5 proceed with M3.5b; M3.4b and M3.5b ordered; QA reruns in D-0005 group B |
| M3.1 | M3 | The n-dimensional fresh gene keeps the defaults exact. | See version 4. | done: proceed (D-0002); the gene itself is no longer needed (technical v4) |
| M3.2 | M3 | The fuel selection works on the real 2.1.0 interface. | See version 4. | done: proceed, with M3.2b (D-0002) |
| M3.2b | M3 | The cap shares and the preset identity hold on the toybwr commit M4 builds against. | See version 4; F-0061 (single-run band) fixed and confirmed. | done: proceed; F-0044, F-0045 closed; F-0061 open (text fix in D-0005) |
| M3.3 | M3 | Long runs survive the cloud session's 2-hour limit. | See version 4. | done: proceed (D-0002) |
| M3.4 | M3 | toybwr 2.2.0's extrapolation cannot change the presets (F-0053). | See version 5. | done: **re-plan** (D-0005). Counts in `build/calcs/extrapolation_exposure.md`; QA rerun of one preset count in D-0005 group B |
| M3.4b | M3 | On the 2.2.0 build, the four presets that never reach the cap are unchanged, and `specpga`'s change is measured. | In `/home/user/gatool-proto/m3.4b` (436fc20 with 0aa00f4's `toybwr/`): `reference`, `cpga`, `afga`, `ssga` seeds 0 and 1 identical to the stored runs in every paired field; row-level: every loading of `specpga` seed 0 and `cpga` seed 0 (M3.4's runs) re-evaluated on 2.2.0 gives bit-identical outputs where 2.1.0's `L_efpd` is below the old cap, and `L_efpd` at or above the cap with `L_extrapolated` true at it; `specpga` seeds 0 to 9 on 2.2.0 with the S§9.1 comparison against the stored runs and the extrapolated designs counted; 560 and 764 short runs for information; `build/calcs/extrapolation_220_build.md` (C13); QA reran one row-level case and one `specpga` seed. No result enters the report (pre-release build). | ordered (D-0005 A) |
| M3.5 | M3 | The loading gene works and the presets' old gene stays exact. | See version 5. | done: **proceed with M3.5b** (D-0005); (a), (c) pass; (b) shows the bias (F-0064); QA rerun in D-0005 group B |
| M3.5b | M3 | An even first-generation type draw removes the loading gene's bias on the default problem. | On `proto/m3.5`, toybwr 2.1.0, provisional loadings: `cp` and `cp+spe` at defaults, 240 default problem, seeds 0 to 9, old gene against v4 loading gene against even-draw loading gene (F_ref, EFPD, cost, PBPR, SDM, share of A at generation 0 and in the reported designs); short runs under S1, S2 and the one-type problem with the even draw; notebook (C13); QA reran `cp` seed 0. **Proceed with option A** if the even-draw gene's paired F_ref difference to the old gene for `cp` is not significantly negative (t above −2.26, 9 degrees of freedom); otherwise option B of question 2. | ordered (D-0005 A) |
| M4 | — | The tool meets AC-1 to AC-9 (AC-4 as amended, F-0051; AC-3 as Pete answers F-0053). | M4.1 to M4.6 accepted; general docs exist. | in progress |
| M4.1 | M4 | The ported code is hardened and the shortcut register is settled. | See version 5. | **accepted** (D-0005): QA pass after M4.1c (F-0046, F-0047, F-0049, F-0052 closed) |
| M4.1b | M4 | The branch carries the released toybwr 2.1.0, and the W1 rule holds. | See version 4. | done; its identifiers are superseded at M4.1d |
| M4.1c | M4 | E9, the summary and compare are safe in any folder; the dirty flag covers toybwr. | See version 5. | done (3cfbf1c); closed by QA |
| M4.1d | M4 | The branch carries toybwr 2.2.0, and its interface is the one we designed for. | origin/main with the released toybwr 2.2.0 merged, no change to `toybwr/`; recorded: `MODEL_VERSION`, toybwr commit, three default-problem identifiers, loading keys and method, `L_extrapolated`, `L_extrap_efpd`, no cap; compared with technical v5 [B7] (any other difference: stop and report); test 18 with a 2.1.0-format file under 2.2.0 (`ref`, and `cp` on the old gene; F-0066); full suite; `cpga` seed 0 identical to the stored run; `fuel_loadings()` gives a value for every type of every released file. | ordered (D-0005 D): when 2.2.0 is on main, the Architect's v5 is back and M4.3a has returned |
| M4.2a | M4 | The user picks the fresh types per problem; fuel data is read and recorded, never hard-coded. | See version 5, plus QA's review REV-M4.2a with no open major. | built (436fc20; five presets identical on seeds 0 and 1; F-0008, F-0019, F-0042, F-0048 closed); QA review in D-0005 group B |
| M4.2b | M4 | The CP fresh gene is the assembly loading gene as Pete decides; the presets keep the old gene. | As technical v5 specifies, with Pete's answers to questions 1 and 2 and the M3.5b decision: the default gene (option A: even first-generation draw; option B: old gene without a selection); override with W7 (or fill-only, as Pete answers F-0055); old gene pinned; one-type rule; W6 (with F-0065); E12 (a), E17; R5 by F-0066; tests on synthetic libraries and on the repo's toybwr 2.2.0; `cpga` bit-identical to the stored runs on seeds 0 and 1 on 2.2.0, and `specpga` on seeds 0 and 1 on toybwr 2.1.0 (on 2.2.0 it reaches the old cap, F-0053); F-0003, F-0026, F-0054, F-0065, F-0066 confirmed. | after Pete's answers and the M3 go-ahead (D-0006); may start on 2.1.0 before M4.1d |
| M4.3a | M4 | Validation, outputs, resume and compare are complete, apart from the extrapolation flags. | See version 5 (technical v4 Section 4 row M4.3a); the five presets identical on seeds 0 and 1. | ordered (D-0005 A) |
| M4.3b | M4 | Extrapolated cycle lengths are flagged and counted; one BLAS thread per worker whatever the import order. | As technical v5 specifies: `efpd_extrapolated` from `L_extrapolated` (no fallback), `L_extrap_efpd` recorded if v5 asks, `window_efpd` in every run file, counts in summary and compare; F-0063 as the Architect decides; tests 14, 15 on 2.2.0 and a synthetic file. | after M4.1d and M4.2b (D-0006) |
| M4.4 | M4 | The integrated tool reproduces the presets, and the numbers are frozen. | Technical v5 Section 8: at-cap count and row-level check against 2.1.0 (F-0062); identity of `reference`, `cpga`, `afga`, `ssga` seed 0 between 2.0.0 and the frozen version; `specpga` as Pete answers question 3 (recommended: all 10 stored seeds bit-identical on toybwr 2.1.0, re-baselined on the frozen version with the S§9.1 comparison shown); preset match S§9.1 for the four presets; freeze record (gatool commit, toybwr version and commit, three identifiers); `VERIFIED_240_IDS` as v5 specifies; F-0062 confirmed by its finder; I declare the freeze. Check-in 2 follows. | after M4.3b |
| M4.5 | M4 | The 10-seed results exist for the report. | AC-6 as Pete answers question 2: 12 x 10 seeds on 240, 560 and 764 (plus the 40 old-gene seeds on 560 and 764 if he takes the add-on); the S§10.3 item 4 demonstrations; one model identifier per table; every run file carries the frozen commit; compare tables with extrapolation counts; QA reran one cell per core. | planned |
| M4.6 | M4 | The general docs exist. | Version 5's criteria, plus: the default gene and its first-generation draw as decided, the override and W7, the extrapolation's measured accuracy and its effect on the fitness (F-0056), how `specpga` is verified. | planned |
| M5 | — | The product is verified and no finding is open. | Test plan executed; QA reran the preset-match and run-matrix notebooks; all findings closed by their finders; source-listing appendices generated by script from the final code. | planned |
| M6 | — | Appendices and the report are walked through and confirmed. | Verification and performance report compiles Tables 16 to 20 and all new results; glossary appendix; lessons learned in `docs/appendices/_lessons.md`. | planned |
| M7 | — | The customer signs off the delivery. | PR 18 open with code, tests, results and docs; release notes; customer sign-off logged. | planned |

## Single task per minor milestone (lean team, no Planner)

Rows of tasks already done are in versions 4 and 5.

| ID | Role | Inputs | Output | Done when |
|---|---|---|---|---|
| M2 v5 | Architect | the three v4 documents; D-0005 task and Notes; NOTE-TOYBWR-220; BN-M3.4, BN-M3.5, BN-M4.2a; the findings named in D-0005; 2.2.0 code at 0aa00f4 (read only) | the three documents v5; Resolutions | D-0005 A's done-when. |
| M2-QA v5 | QA Reviewer | the three v5 documents, D-0005, the decision log, REV-M2-spec v3 | REV-M2-spec v4 | Every item checked; F-0073 to F-0076 closed or reopened; no open major. |
| M3.4b | Engineer | F-0053, F-0061, F-0062, F-0063; BN-M3.4; M3.4's scripts and runs; 436fc20; 0aa00f4's `toybwr/` | `build/calcs/extrapolation_220_build.md`; `build/notes/M3.4b.md`; F-0061 text fix | Criteria in the table above. |
| M3.5b | Engineer | F-0050, F-0064, F-0065; BN-M3.5; `loading_gene.md`; `proto/m3.5` | commits on `proto/m3.5`; notebook; `build/notes/M3.5b.md` | Criteria in the table above. |
| M4.3a | Engineer | technical, behaviour, delta v4; decisions #9, #10; F-0014, F-0015, F-0023, F-0048; BN-M3.3, BN-M4.2a; repo at 436fc20 | commits; `build/notes/M4.3a.md` | Criteria in the table above. |
| QA reruns and REV-M4.2a | QA Reviewer | the four M3.4/M3.4b/M3.5/M3.5b notebooks and notes; F-0061; BN-M4.2a; repo at 436fc20 (detached worktree) | dated paragraphs in REV-M3-prototypes; `reviews/REV-M4.2a.md` | Each rerun matches or has a finding; F-0061 closed or reopened; REV-M4.2a has a verdict. |
| M4.1d | Engineer | technical v5; NOTE-TOYBWR-220; BN-M4.1b, BN-M4.2a, BN-M4.3a, BN-M3.4b; F-0066; repo | merge commit; `build/notes/M4.1d.md` | Criteria in the table above. |
| M4.2b, M4.3b | Engineer | from D-0006 | code, tests, build notes | Criteria in the table above. |
| Test plan | Test Engineer | brief v2, use cases, delta v5 with Pete's answers, behaviour v5, technical v5 Section 9, plan v6 | `tests/test-plan.md` | Every AC, behaviour row and use case has a test or check with its milestone. |
| M4.4, M4.5, M4.6, M5, M6, M7 | as version 4 | as version 4, on toybwr 2.2.0, with this version's criteria | as version 4 | as version 4 |

## Parallel work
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
| Freeze, `specpga` on toybwr 2.1.0 (question 3, option 1) | 10 | about 2 min | about 5 to 10 min |
| Only if Pete takes the add-on (question 2): `cp` and `cp+spe` with the old gene on 560 and 764 | 40 | 5 to 13 min | about 2 h |

No block uses a fuel selection (S§10.3, AC-6). Linear extrapolation adds no depletion step, so it does not change these times (M3.4b measures it on the 2.2.0 build). Every M4.5 script sets the BLAS thread variables before numpy loads until M4.3b fixes F-0063.

## Check-in plan (standard track from D-0005)
1. **Check-in 1.**
   - Part 1: answered (decisions #8 to #14).
   - Part 2: the M2 gate (D-0005 Notes). Pete confirms the delta and AC-4, and answers question 2 (the default gene) and question 3 (`specpga`'s verification). He is also told, for information, about progress, toybwr 2.2.0, F-0056 and the return to the standard track.
2. **M3 go-ahead** (new, short), after M3.4b, M3.5b and QA's reruns. It gives:
   - the outcome of the first-generation fix, and whether option B was needed;
   - `specpga`'s numbers on the 2.2.0 build;
   - the request to proceed with M4.2b, M4.3b and the freeze.
3. **Check-in 2, at M4.4 exit, before the long runs:** the numerics freeze on toybwr 2.2.0, the identity results (four presets on 2.0.0 against 2.2.0; `specpga` as decided), the preset match. About 10 hours of computing starts here (about 12 with the add-on).
4. **M7:** sign-off.

Escalations go to the customer whenever they arise.

## Risks (ranked, D-0005)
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
  - Code at 0aa00f4 on `claude/project-thread-xhmbvl`, not released.
  - Interface (NOTE-TOYBWR-220): `fuel_loadings(types=None)`, `loading_basis`, `L_extrapolated`, `L_extrap_efpd`, no cap.
  - Slope rule final; the default 240 problem bit-identical.
  - The 560 and 764 reference cycle lengths change (880.43 to 1081.68 and 1146.28 EFPD).
  - Our two questions are answered: yes, a per-loading flag; yes, the default problem stays bit-identical.
  - M3.4b uses the build, read only, under `/home/user/gatool-proto/`. The Liaison tells me when 2.2.0 is released on main.
- **Freeze.** The freeze is on toybwr 2.2.0 or later (decision #7). The 2.1.0 identifiers of M4.1b are superseded at M4.1d. No result made on 2.1.0 enters the report, except the `specpga` identity check if Pete takes option 1 of question 3, which is verification evidence, not a result.
- toybwr is never changed by this team.
- **F-0001.** Closed by decision #7 (option 2). Its identity check runs 2.0.0 against the frozen version for the four presets that never reach the cap; `specpga` follows Pete's answer to question 3.
