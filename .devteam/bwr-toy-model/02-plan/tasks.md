---
id: PLAN-TASKS-001
type: task-plan
author_role: planner
milestone: M4
version: 6.5
status: in-review
owner: team
inputs: ["D-0036 (dispatch: assignments and notes)", "findings/F-0387 (item (b))", SPEC-BEH-001 v5.6, PLAN-TASKS-001 v6.4, "D-0035 (dispatch: assignments and notes)", "log/decisions.md (rows 19 and 20)", "findings/F-0383 (Team Lead ruling, D-0035)", PLAN-TASKS-001 v6.3, "D-0034 (dispatch: assignments, task ids and notes section 4)", "log/decisions.md (row 18)", PLAN-TASKS-001 v6.2, PLAN-MS-001 v5, "D-0016 (Planner assignment text, which states decision #16 and the T0 of 23:15 UTC on 1 December)", PLAN-TASKS-001 v6.1, PLAN-MS-001 v5, "findings/F-0255 (Team Lead ruling and D-0016 triage)", "findings/F-0256 (D-0016 triage)", SPEC-TECH-001 v7.1, "D-0015 (Planner assignment text, with the Team Lead's F-0251 ruling and the D-0014 items it quotes)", PLAN-TASKS-001 v6, "findings/F-0251 (Team Lead ruling, D-0015)", SPEC-TECH-001 v7, D-0014 (Planner assignment text, T-M3-2), PLAN-TASKS-001 v5.3, PLAN-MS-001 v5, SPEC-TECH-001 v6.3, "findings/F-0244 (with the Team Lead's D-0013 v2 ruling)", team roster (02-plan/team.md), PLAN-TASKS-001 v5.2, findings/F-0239 (with the Team Lead's D-0012 v2 answer), findings/F-0240, log/decisions.md (row 14), D-0013 (Planner assignment text), PLAN-TASKS-001 v5.1, SPEC-TECH-001 v6.1, PLAN-MS-001 v4 (with the D-0012 section 5 note), F-0204, F-0212, F-0225, D-0012 (assignment text), PLAN-TASKS-001 v5, PLAN-MS-001 v4, team roster (02-plan/team.md), SPEC-TECH-001 v6, F-0189, F-0193, F-0199, D-0011 (assignment text, items 1 to 8; T-M2.3-12 notes)]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Task plan

## Change summary (version 6.5, dispatch D-0036)

I revised version 6.4 for D-0036 (task T-M2.3-28). My inputs were: this file v6.4; F-0387; and the D-0036 dispatch. Here is what changed, and why.

1. **F-0387 (b): the SDM wording is fixed.** Section 6.14's decision #20 entry said that no random loading violates SDM. It now uses the SPEC-BEH-001 v5.6 wording, which the Team Lead accepted in D-0036: a few random loadings violate SDM, and every one of them also violates bundle power (SPEC-BEH-001 v5.6). I made the same correction in T-M4.8b-7 and T-M6-2b, which point the Writer and the Release Manager to that wording.
2. **M4.13 is accepted** (T-M4.13-12, D-0036). The internal step `2.0.0-dev.2` is in, at commits 37be9f9 and bd7a810 with its tag. T-M4.13-1 to -10 and -12 are done. T-M4.13-11 (confirmations) runs in P2: QA confirms F-0387 (a) to (d), F-0377, F-0378 and F-0385 as each is handed over. The F-0387 fixes, item (a) (CALC-015 v1.1) and item (d) (a docstring-only commit to `ssga/reference_ga.py`, with an AST compare, before T2), are fixes under T-M4.13-11, not new tasks.
3. **P2 and D follow D-0036** (section 6.14):
   - repository writes now start after bd7a810;
   - the validity rule after T2 adds `docs/` and `README.md`;
   - the tag message cites decisions #17 to #20;
   - REL-BRANCH v5.2 records the `2.0.0-dev.2` tag and the docstring commit;
   - the CPGA notice also names the docstring change;
   - WT-g runs outside the Engineer's windows;
   - `make_figures.py` takes the cell map from the model;
   - the Writer clears the six PENDING marks after the figures and T2;
   - the docs commit strips the team headers;
   - QA checks that no PENDING mark, team header or internal id ships, and that Figure 1 matches `cell`/`cell_bladed`;
   - the Beta read includes using `cell_bladed` from GA code.
4. **Time (D-0036 notes, section 5):** P2 about 1.5 to 2 h; D about 3 h, overlapping P2 by about 1 h; rework and sweep about 1 h. That is about 4.5 to 5 h to Pete's card (T-M7-1b), then T-M7-2.
5. **New task T-M2.3-28** (this revision; done). No new finding.

## Change summary (version 6.4, dispatch D-0035), kept for the record

I revised version 6.3 for D-0035 (task T-M2.3-27). My inputs were: this file v6.3; F-0383 with the Team Lead's ruling; the D-0035 dispatch; and `log/decisions.md` rows 19 and 20. Here is what changed, and why.

1. **Pete's G18 answers** (section 6.14):
   - **Decision #19:** F-0376 option (A). `cell` and `n_cells` follow the decision #18 cells, bladed or not (240: 17 → 22 cells). A new public attribute, `cell_bladed`, flags the cells that have a blade. There is no GA code change, and EXT-CPGA-001's names and calls stay the same; only their values change.
   - **Decision #20:** accept, with SDM non-binding. SDM is computed as today and documented as non-binding on 2.0.0. The stuck rod is the symmetric set among bladed cells. The 764 slow set becomes {330, 331, 332, 333, 340}, held to its measured values; sets 334, 335 and 339 go back to 1e-4. No data change.
2. **G18 is passed.** T-M4.13-5 is done (proceed on decisions #19 and #20), and so is T-M4.13-1. D-0035 is P1.
3. **The F-0383 ids are in** (the Team Lead's ruling, option 1):
   - T-M4.13-11 (M4.13 finder confirmations);
   - T-M4.12b-17 (accept M4.12b);
   - T-M4.9b-10 (accept M4.9b and hold the M4→M5 gate again);
   - T-M4.8b-14 (the Liaison's voice pass) and T-M4.8b-10 (accept M4.8b);
   - T-M4.14-7 (accept M4.14);
   - T-M5b-5 (rework fixes), T-M5b-6 (confirmations) and T-M5b-7 (the finding sweep and the M5→M6 gate).

   T-M4.8b-13 now depends on T-M4.8b-14, and T-M7-1b on T-M5b-7. The order table no longer has steps without ids. The gaps that remain (T-M4.12b-1 to -4, T-M4.14-2 and -4) are intentional, per the ruling.
4. **D-0035's additions are written into the tasks:**
   - T-M4.13-2 (items 1 to 4 on the answers), -6, -7, -8 (5 seeds per core, as information; cite CALC-016), -9 (stop on a V-13 difference) and -10 (three extra checks);
   - T-M4.12b-13 (the notice names the `cell`/`n_cells` change and `cell_bladed`);
   - T-M4.9b-4 (I-1 and I-4 must pass unchanged with the new counts);
   - T-M6-2b (the F-0312 numbers, the SDM statement and the five-map table);
   - T-M4.8b-7 and T-M4.14-3 (crossover regions, SDM, decision #17 wording).
5. **F-0383 is closed** by me as finder.

## Change summary (version 6.3, dispatch D-0034), kept for the record

I revised version 6.2 for D-0034 (task T-M2.3-26). My inputs were: this file v6.2; milestones.md v5; `log/decisions.md` row 18; and the D-0034 dispatch. Here is what changed, and why.

1. **Decision #18.** Pete chose "Fix it in 2.0.0 now" (2026-12-08 03:08Z). The control cells are re-centred on the core centre, and only cells with four assemblies in the full core carry a blade. This is the second number-moving step in 2.0.0. It follows the hot worth's pattern: an internal step `2.0.0-dev.2` (new M4.13), then the final `2.0.0` again (M4.12b), with the local tag `2.0.0` moved. The released identifier stays `2.0.0` (D-0034 notes, section 3).
2. **Reopened under decision #18:** M4.12, M4.8 and M4.9. Their v6.2 tasks stay as the record of the first 2.0.0 (tag on `c477d3b`). The rework is in new blocks M4.12b, M4.8b and M4.9b.
3. **New section 6.14** holds the D-0034 tasks exactly as the dispatch names them:
   - M4.13: T-M4.13-2 to T-M4.13-10, plus the Team Lead's T-M4.13-5 (proceed, G18) and T-M4.13-12 (acceptance);
   - M4.12b: T-M4.12b-5, -6, -13 and -14;
   - M4.9b: T-M4.9b-4, -5, -6, -7 and -12;
   - M4.8b: T-M4.8b-7, -8, -12 and -13;
   - M4.14 (programmer's manual): T-M4.14-1, -3, -5 and -6;
   - M5b to M7: T-M5b-1, T-M6-2b, T-M7-1b and T-M7-2.

   Its order table follows the notes, section 4: P0, G18, P1, P2, D, rework, M5b/M6, T-M7-1b, T-M7-2.
4. **T-M7-2 (the pull request, D-0033) is held** until T-M7-1b. It then runs as in D-0033, on the new head.
5. **Steps without a task id.** Notes section 4 names some steps that D-0034 gives no id: the Team Lead's acceptances of M4.12b, M4.9b, M4.8b and M4.14; the M5→M6 gate; the finding sweep; the rework cycle; and the Liaison's voice pass. I list them in 6.14's order table as steps, not as tasks, and I raised **F-0383** so that the Team Lead can give them ids. I added no task of my own beyond T-M2.3-26, which the dispatch names.
6. **milestones.md v6** (also T-M2.3-26): new rows M4.13, M4.12b, M4.8b, M4.9b, M4.14 and M5b; M4.12, M4.8, M4.9 and M4 marked reopened; T-M7-2 marked held; and the three F-0263 text gaps fixed (the gate row, the M3 row and change-note item 3).

The schedule of 6.13 stays as the record of the first 2.0.0. D-0034's own estimate is in 6.14: about 9 to 10 h of team time, plus Pete's answers. I did not make my own cycle count for it, because the dispatch did not ask for one.

## Change summary (version 6.2, dispatch D-0016), kept for the record

I revised version 6.1 for D-0016. My inputs were: this file v6.1; milestones.md v5; F-0255 with the Team Lead's ruling and D-0016 triage; F-0256 with the D-0016 triage; SPEC-TECH-001 v7.1; and the D-0016 Planner assignment text. The assignment points to `log/decisions.md` row 16, but that file was not staged to me. I worked from the assignment text, which states decision #16, and from milestones.md v5 section 5, which records Decision 2 as answered by decision #16 with option C. Here is what changed, and why.

1. **Decision #16: no per-loading convergence.** Pete chose gate option B at **T0 = 23:15 UTC on 1 December**: the build proceeds without per-loading convergence (PL). So:
   - T-M3-3 is done at T0. T-M3-5 is triggered: decision #16 answers Decision 2 with option C.
   - **M4.11 is not run.** Every M4.11 task is superseded by decision #16 (6.8). There is no `2.0.0-dev.2`, no CALC-013 and nothing for R12 to drop.
   - **M4.12 runs on `2.0.0-dev.1`.** P1 and P2 now apply to M4.12: T-M4.12-1 starts after the `2.0.0-dev.1` baseline (T-M4.5-6), and T-M4.12-14 waits for M4.5's acceptance (T-M4.5-15). P3 and P4 point at M4.5 in place of M4.11.
   - The batch-dependence bound of the running version is the option C one throughout. T-M4.10-16 keeps the B-8.2 ceiling (6.9 item 6), and T-M4.12-7 gives the number that the manual states.
2. **6.13 is re-clocked from T0.** The option C table of v6.1 is the plan from K8 on (cycles C8 to C20), now in full detail. K1 to K7 are unchanged, apart from the new Writer task in K1. The cycle rules are unchanged (the Team Lead accepted my count: F-0256 item 2, option (a)).
   - The pull request opens at **T0 + 14.3 h, about 13:33 UTC on 2 December**. That is 8 h 27 min before 22:00.
   - With 15 minutes per link in the four long chains (K3, K5, C9 and C12), it opens at about T0 + 15.5 to 16 h. **The latest is about T0 + 16 h, about 15:15 UTC.**
   - The table with PL and the R12 drop points are removed. They stay in version 6.1 of this file for the record. R12's row in 6.13 reads "closed by decision #16".
3. **WT-m and WT-n are removed,** with their pre-checks (T-M4.11-20, and the one inside T-M5-4) and the product-layout A/A run that opened each. T-M5-4 is superseded. The M4 windows are now WT-a0, WT-a, WT-s, WT-b, WT-d, WT-g and WT-h. Only WT-b, WT-d and WT-h have a pre-check.
4. **F-0255 under decision #16:**
   - Item 1 is moot: there is no WT-m, so there is no c_m. **WT-h's bar is B_h = 1.10 at every judged row** (T-M4.9-6). SPEC-TECH-001 v7.1 11.2 already states this as its option C case (c_m = 1).
   - Item 2 stands (option (b)). **T-M4.5-7 (CALC-009) now reports the number of solves and iterations per call site**, 1.0.0 against `2.0.0-dev.1`, at the 11.2 entry points. T-M4.9-6 cites them beside WT-h. If any count changes by more than 2% at an entry point, CALC-004 (final) says in words that the 1.10 budget also covers the hot-worth work change. That is information, not a new bar.
   - I also added one recounted entry point to T-M4.5-8, the independent check of CALC-009. The Team Lead can drop that.
   - The Architect (finder) confirms F-0255 against v7.2 (T-M3-16).
5. **New Technical Writer task T-M4.8-11:** F-0144's option C wording on batch dependence, drafted in K1 as `docs/fragments/M4.8-batch-dependence.md`. T-M4.8-7 puts it into the manual. Pete sees it in the M7 package (T-M7-1). T-M4.8-5 takes its batch-dependence statement from this fragment.
   - **T-M4.8-7 now also waits for T-M4.12-7,** because the batch-dependence number of the final version comes from that CALC-012 rerun. Both run in C9, and M4.8 stays off the critical path.
6. **F-0256 is closed** by me as finder, with the reason "moot under decision #16". My closure is in the finding.
7. **T-M2.8-5** runs in K1: the Test Engineer fixes the label, then the Architect confirms F-0136. I mark the task done when F-0136 closes.
8. **Spec version.** T-M3-15 has returned, so the M4 tasks and the M5 to M7 outline now cite SPEC-TECH-001 v7.1. Where v7.2 will change the text that a task uses (11.2 for WT-h; 7.7 for CALC-009 and CALC-014), the task cites "v7.2 when it returns". I added **T-M3-16** for v7.2 (dispatched in D-0016, as F-0255's triage note says). No M4 task waits for it, because the F-0255 ruling and decision #16 state each rule this plan uses.
9. **New tasks:** T-M2.3-24 (this revision; done), T-M2.3-25 (the Team Lead's review of v6.2), T-M3-16 (spec v7.2) and T-M4.8-11 (the option C fragment). T-M2.3-23 is done (D-0016).
10. **New finding F-0263** (Team Lead; requirement-mismatch; minor). milestones.md v5 section 5 records decision #16, but sections 3a and 4, the M4.11 row and the gate row still describe the build with per-loading convergence and the gate as open.

**What I did not have:** `log/decisions.md` (row 16), F-0144 and SPEC-BEH-001 v5. milestones.md v5 says that B-1.9 and B-8.0 take the option C wording in SPEC-BEH v5. T-M4.8-11 lists F-0144 and SPEC-BEH-001 as its inputs and quotes their wording; it does not write new wording of its own.

Rules I kept from version 6.1:
- no repository writes before M4.1;
- the timing rule: one T task per window, and no H or L work beside one;
- independent checking;
- a confirmation task for every open team finding;
- the gate (T-M3-3, now answered), the single check-in (T-M4.12-12), the appendices (T-M6-1) and the sign-off (T-M7-1) are the only customer steps on the path.

## Change summary (version 6.1, dispatch D-0015), kept for the record

I applied the Team Lead's D-0015 ruling on F-0251 to version 6. My inputs were: this file v6; milestones.md v5; the team roster; F-0251 with the ruling; SPEC-TECH-001 v7; and the D-0015 Planner assignment text, which quotes the D-0014 items I lacked. **My staged copy of SPEC-TECH-001 was v7.** The M4 tasks therefore cite v7 and the ruling, and T-M3-15 lists the tasks that I re-cite at the next revision. While I worked, the Architect's note in F-0251 (D-0015) reported v7.1 written, and its choices agree with this plan (item 5 below). No M4 task waits for v7.1, because the ruling states each rule in full. Here is what changed, and why.

1. **Overlaps P1 to P4 are taken** (dependencies changed; the tags stay in order):
   - **P1.** T-M4.11-1 depends on T-M4.5-6, not T-M4.5-15. T-M4.11-14 also waits for T-M4.5-12.
   - **P2.** T-M4.12-1 depends on T-M4.11-7 and the keep decision (T-M4.11-19). T-M4.12-8 also waits for T-M4.11-8, and T-M4.12-14 for T-M4.11-17.
   - **P3.** T-M4.8-7 takes its numbers from the `2.0.0-dev.2` baseline (T-M4.11-7), which 7.6 makes bit-identical to `_2.0.0`.
   - **P4.** T-M4.9-1 and T-M4.9-11 depend on T-M4.11-17, and T-M4.9-2 follows T-M4.9-1. T-M4.9-3 also needs the 2.0.0 commit (T-M4.12-5) and names the CPGA commit (moved from T-M4.9-1). T-M4.9-4 waits for T-M4.12-17 and T-M4.8-10.
2. **Cuts C1 to C3 are taken:**
   - **C1.** WT-z is not run. T-M4.12-18 and T-M4.12-9 are superseded. CALC-014 has no speed-up section, because per-loading convergence is not a "solver step" under 7.7 (ruling item 5). WT-z2 then has nothing to rerun, so it is dropped from T-M5-4.
   - **C2.** The timing part of WT-n moves to M5 (T-M5-4), with its A/A run and its pre-check. T-M4.11-21 is superseded, and T-M4.11-11 keeps its H part.
   - **C3.** T-M5-4's CALC-007 rerun is dropped.
   - WT-c stays folded into WT-d (ruling item 4).
3. **The schedule is rescaled to dispatch cycles** (6.13). A cycle is one group run plus its return and the Team Lead's acceptance, about 0.6 h. Window lengths are kept. I added one rework cycle each at M4.4, M4.11 and M4.9, and two in M5.
   - **Critical path from authorisation at 23:30 UTC on 1 December:**
     - with per-loading convergence, **16.3 h**: the pull request opens at about **15:48 UTC on 2 December**;
     - without it, **14.3 h** (about 13:48 UTC), so 2.0 h less.
   - **Where I differ from the Team Lead's count:** his is about 17 to 18 h with per-loading convergence; mine is 0.7 to 1.7 h shorter. I chain tasks of different roles inside one group run wherever no Team Lead decision sits between them, as D-0012's group GS-lean and D-0013's Engineer run did. If the long chains take 15 minutes per link rather than fitting in 0.6 h, my count rises to about 17.5 to 18 h, which is his. My "2 h less without it" agrees with his.
   - The Est. h column of the task tables is v6's. I kept it for the record; the cycle table in 6.13 replaces it.
4. **R12 drop points, recomputed** (6.13). These are clock times on 2 December for a 22:00 UTC pull request, with no margin:
   - **T-M4.11-1 by 11:18 UTC.** The Team Lead's figure was 10:00. **It moves 1 h 18 min later**, which is more than an hour, so I report it. On my path T-M4.11-1 is reached at 05:06.
   - **T-M4.11-17 by 14:06 UTC.** The Team Lead's figure was 14:00, so it moves 6 minutes. On my path T-M4.11-17 is reached at 07:54.
   - **A drop brings the pull request back inside the window only up to 13:18 UTC.** After a drop, M4.12 runs on `2.0.0-dev.1`, which takes 8.7 h from its first cycle to the pull request. So the second point (14:06) can never meet the ruling's condition. At that point, per-loading convergence stays and the Liaison reports the slip. I raised this as **F-0256** item 1.
   - **Under a drop, there is no Decision 2 card.** The manual carries F-0144's option C wording (T-M4.8-5), and Pete sees it in the M7 package (T-M7-1). T-M4.11-19 and T-M3-5 now say this.
5. **The M4 standing pre-check is defined** (general rules of section 6, ruling item 2). It runs before WT-b, WT-d, WT-m, WT-n and WT-h:
   - one short unpaired series of each version in the window, at 240 / P = 75;
   - it passes when t_ref / t_test ≥ 0.80 (ratio of pooled medians);
   - on a fail, the judged series do not start and a finding is raised. Everything else is information.

   The series is 5 fresh processes × (1 warm-up + 5 timed calls), and the byte-identical A/A copy gets no series of its own. Both are the Architect's v7.1 choices as F-0251's note gives them, and they match my plan.

   The suite-runtime windows (WT-a0, WT-a, WT-s, WT-g) get none. The four pre-check tasks that remain in M4 (T-M4.3-12, T-M4.4-15, T-M4.11-20, T-M4.9-12) each name their reference and test versions. T-M5-4 holds the WT-n pre-check. The tasks cite SPEC-TECH-001 v7 11.3, and v7.1 11.3 when it returns.
6. **The other rulings, written into the tasks:**
   - **Item 3.** The product-layout A/A stands as I planned it, and its bound is information (F-0246 option 1).
   - **Item 6.** T-M4.9-6 (WT-h) compares 2.0.0 against main as built. It passes at a ratio of at most 1.10 × c_m, where c_m is WT-m's measured cost. Under option C, c_m = 1 (the Architect's note in F-0251). Per-loading convergence is judged once, at M4.11.
7. **Spec version.** The M4 tasks and the M5 to M7 outline now cite SPEC-TECH-001 v7, not v6.3. I added **T-M3-15** (the Architect's v7.1; dispatched in D-0015) so that the re-citation has a task.
8. **T-M2.8-5 / F-0136.** The task is not done: F-0136 is deferred. I kept it as a small L task for the Test Engineer, with the Architect confirming, at any time before M4.2. It is off the critical path (cycle K1), and T-M4.2-1 keeps the dependency.
9. **New tasks:**
   - T-M2.3-22: this revision (done);
   - T-M2.3-23: the Team Lead's review of v6.1;
   - T-M3-15: spec v7.1 (dispatched).

   T-M2.3-21 is done (D-0015).
10. **F-0251 is closed.** My confirmation is in the finding.
11. **New finding F-0256** (Team Lead; design-concern; major). Its items:
    1. the second drop point cannot act;
    2. the difference from the Team Lead's count.

Rules I kept from version 6:
- no repository writes before M4.1;
- the timing rule: one T task per window, and no H or L work beside one;
- independent checking;
- a confirmation task for every open team finding;
- the gate (T-M3-3), the single check-in (T-M4.12-12), the appendices (T-M6-1) and the sign-off (T-M7-1) are the only customer steps on the path.

## Change summary (version 6, dispatch D-0014, T-M3-2), kept for the record

I refined the M4 tasks for the lean M4 path of milestones.md v5 section 3a. My inputs were: this file v5.3; milestones.md v5; the team roster; SPEC-TECH-001 v6.3; F-0244 with the Team Lead's D-0013 v2 ruling; and the D-0014 Planner assignment text. The D-0014 assignment list and its notes section 2 were not passed to me, and spec v7 has not returned (F-0251 item 7). M4 can start the moment Pete authorises the build (T-M3-3). Nothing in M4 starts before his answer. Here is what changed, and why.

1. **M3 is complete** (milestones.md v5), subject to Pete's gate answer:
   - M3.3 accepted: v0's solver stays. C4 was the only admissible candidate and failed the 1.3x bar (M = 0.15). M4.6 is skipped.
   - M3.6 accepted: per-loading convergence on v0's method is adopted (c = 1.038 [0.998, 1.078]; class S; R3 met; decision #15). M4.11 lands it as `2.0.0-dev.2`.
   - T-M3-1 and T-M3-13 are done (milestones.md v5, proposal presented). T-M3-2 is done by this version. T-M3-3 waits for Pete.
   - Decision 2 is not needed while M4.11 lands. T-M3-14 is answered (decision #15, option A).
   - I did not change the status of each M3 task one by one. Section 5's note says that the milestone record stands for them.
2. **Only the chosen path is left in M4** (section 6): M4.1, then M4.10; then M4.4 with M4.2, M4.3, M4.7 and M4.8 alongside; then M4.5 (`2.0.0-dev.1`), M4.11 (`2.0.0-dev.2`), M4.12 (`2.0.0`) and M4.9. Every M4.6 task is superseded, and WT-e and WT-f are dropped.
3. **The lean rule.** Three steps become short notes that cite an accepted M3 prototype and its QA record, not new work:
   - T-M4.1-2 cites M3.1;
   - T-M4.10-2 cites M3.5. T-M4.10-3 and T-M4.10-4 are superseded (folded into T-M4.10-2 and T-M4.10-1);
   - T-M4.11-2 cites M3.6 and the lean `Lv` export. T-M4.11-3 is superseded.

   T-M4.11-5 carries `Lv`'s row-stop code into `toybwr.ToyBWR._solve`.
4. **Timing windows, in order:** WT-a0, WT-a, WT-s, WT-b, WT-d, WT-m, WT-n, WT-z, WT-g, WT-h (table in 6.13).
   - **Standing pre-check.** Each judged window (WT-b, WT-d, WT-m, WT-n, WT-z, WT-h) opens only after a passed pre-check in its own short window straight before it. New tasks: T-M4.3-12, T-M4.4-15, T-M4.11-20, T-M4.11-21, T-M4.12-18 and T-M4.9-12. The pre-check's content is set by the D-0014 notes section 2, which I did not have (F-0251 item 2).
   - **Headline A/A in the product layout.** WT-m and WT-n each open with one (T-M4.11-9, T-M4.11-11), under the rule that 11.1 rule 2c fixes for WT-AA (F-0251 item 3).
   - **Not in the D-0014 window list,** so I changed them, and the Team Lead can reverse each (F-0251 item 4):
     - WT-c (T-M4.3-7) is superseded. Its judged CALC-004 reading runs once in WT-d (T-M4.4-8) on the hardened 1.0.0, and M4.3's acceptance reads it.
     - WT-z2 is dropped. QA's timing rerun of CALC-014 moves to T-M5-4. T-M4.12-11 keeps the H part.
   - **WT-z is kept as D-0014 lists it,** although SPEC-TECH-001 7.7 asks for the CALC-014 speed-up only if a solver step landed (F-0251 item 5). It is the first cut in 6.13.
5. **Sizes are now in hours for M4 to M7.** S is up to 0.5 h, M is 0.5 to 1.5 h and L is 1.5 to 3 h. Every M4 task carries an Est. h. The day sizes of v5.3 could not express a one-day target. The hours are my estimates, not measurements.
6. **Schedule (6.13).** I give the critical path as 33.6 hours from Pete's authorisation to the pull request. That is longer than the 2 December window of 18:00 to 22:00 UTC allows.
   - **Run in parallel** (P1 to P4: overlap M4.11 with M4.5's checks, M4.12 with M4.11's checks, the manual's final numbers with M4.12, and M4.9's preparation with M4.12): 26.45 hours.
   - **Cuts** (C1 to C3: WT-z, the timing part of WT-n, T-M5-4's CALC-007 rerun): 26.35 hours.
   - **R12, option C** (drop M4.11): 23.15 hours with P1 to P4 and C1 to C3.
   - **The R12 drop point** is marked at T-M4.11-1 and T-M4.11-19 in clock time. On my estimates it was already passed when I wrote this (F-0251 item 1).
7. **F-0244 is closed.** My confirmation against the D-0013 v2 ruling is in the finding. T-M3.3-38 and T-M3.3-41 now carry the ruling for the record (single pass condition; the reduced WT-AA writes a CALC-007 section).
8. **Other M4 changes:**
   - T-M4.10-16's bound is the B-8.2 ceiling until M4.11 lands. Decision 2 no longer revises it.
   - T-M4.11-V closes F-0144 once T-M4.11-18 shows R3 in the product (milestones.md v5 section 5).
   - T-M4.11-19 sends Decision 2 back to Pete if M4.11 is dropped.
   - T-M4.7-5 and T-M4.8-5 carry the v0-stays rationale and the decision #14 flux-error statement (SPEC-TECH-001 v6.3 12).
9. **New tasks:**
   - T-M2.3-20 (this revision; done) and T-M2.3-21 (the Team Lead's review of v6);
   - the six pre-check tasks of item 4.
10. **New finding F-0251** (Team Lead; major). Its items:
    1. the schedule does not fit the window on my estimates, and option C brings Decision 2 back;
    2. the standing pre-check's content, and which windows count as "judged";
    3. the product-layout A/A is not in the spec;
    4. WT-c and WT-z2;
    5. WT-z against 7.7;
    6. CALC-004's basis on 2.0.0;
    7. the inputs I did not have.

Rules I kept from version 5.3:
- no repository writes before M4.1;
- the timing rule: one T task per window, and no H or L work beside one;
- independent checking;
- a confirmation task for every open team finding;
- no M4 task depends on an undecided customer option. The gate (T-M3-3) and the single check-in (T-M4.12-12) are the only customer steps on the M4 path.


## Change summary (version 5.3, dispatch D-0013), kept for the record

I revised version 5.2 for D-0013. My inputs were: Pete's answer to Decision 1 (decision #14, option B); the Team Lead's D-0012 v2 answer to F-0239; F-0240; and the D-0013 Planner assignment text. SPEC-BEH-001 and the milestones are unchanged. Every task I changed or added carries a machine or window mark. Here is what changed, and why.

1. **Decision 1 is answered (decision #14, option B).** A faster method is admissible only if it passes the V-13 flux check outright. Today's numbers stay, and the V-13 miss is documented.
   - T-M3-4 is triggered. Its record part is done (decision log row 14). Its spec part is open: my inputs do not say which spec version carries the answer (F-0244 item 3).
   - **T-M3.3-12 and T-M3.3-16 no longer wait for Decision 1.** Their **Waits for** marks are gone. Both still depend on T-M3-4, so the selection is judged under the spec that carries decision #14.
   - Pete did not choose option C ("fix now"). The re-run clauses in T-M3-4 and T-M3.3-10 therefore do not apply.
2. **The admissible set is C4 only.**
   - C1 and C1b are not admissible. They are not timed in any window. Their pre-check ratios are reported for information (T-M3.3-38).
   - **T-M3.3-34 is superseded.** It decided whether to admit C1 and C1b on CALC-012 v3, and decision #14 now settles that. CALC-012 v3 (T-M3.2-14) stays, because PL's R3 verdict rests on it. T-M3.3-12 no longer depends on T-M3.3-34. The B-10.7 clause for a C1 or C1b pick is dropped from T-M3.3-12 and T-M3-1.
   - T-M3.3-11 still gives the C1 and C1b verdicts, for the record only.
   - The D-0013 text does not name these consequences. I made them, and the Team Lead can reverse each one (F-0244 item 4).
3. **The pre-check (F-0239 answered).** T-M3.3-38 now carries the Team Lead's rule:
   - a process is slow if its median is more than 1.3 × v0's pooled median at the same configuration;
   - the limits are read on the ratio of pooled medians, as a point value;
   - the versions are v0, cheb-v0, L1, Lb, L4, Lv and Lp at both P;
   - the results go in the CALC-007 section "Pre-check (F-0225)", with raw times in `build/prototypes/solver/precheck-D-0012/`.

   The window keeps my id WT-PC; D-0012 v2 calls it **WT-pre**. Under D-0013, L1's ratio is information. It is not clear whether L1's parts of the pass rule still decide the pass, or whether L4 gets a limit (F-0244 item 1). Until the Team Lead answers, T-M3.3-38 states the pass or fail under both readings, and chooses neither.
4. **One Engineer run after the pre-check holds three reduced windows**, one after another, with no computation between them and only — tasks alongside:
   - **WT-AA2:** new **T-M3.3-41**, the reduced A/A run. The D-0013 text calls this window WT-AA. I named it WT-AA2 so that it is not confused with v5's WT-AA (T-M3.3-25, done).
   - **WT-2:** T-M3.3-10, timing **lean C4 only**, against its own v0 series.
   - **WT-P:** T-M3.6-5. The 11.7 item 2 series (PL on C1 against C1) is not run, because C1 is not timed in a window.

   Each window is reduced as the D-0013 Engineer group A task sets it. That task was not among my inputs, so the three tasks cite it and do not restate its counts (F-0244 item 2).
5. **T-M3.3-13 (WT-3) is "not needed" if v0 stays.** WT-3 then does not open, and T-M3.3-14 depends on T-M3.3-12 instead. I dropped the v5.1 clause "unless the Team Lead asks for v0's default-thread runs alone", because D-0013 states the rule without it.
6. **T-M3.6-8 waits for F-0240 only.** Its Decision 2 mark is gone (F-0244 item 5). I added **T-M3-14** to handle Pete's answer to F-0240, as T-M3-4 and T-M3-5 do for Decisions 1 and 2; the Team Lead can drop it. The working assumption is option A, so PL's cost series runs in WT-P now.
7. **Kept, as the Team Lead asked:**
   - T-M3.3-40, which now also holds the Engineer run of item 4 on a fail;
   - T-M3-12, with the F-0239 row done and an F-0244 row added;
   - T-M3-13, which the Team Lead does together with T-M3-1. Its done-when now names C4 as the only admissible candidate.
8. **F-0239 is closed.** My confirmation is in the finding. I checked the Team Lead's answer as the finding records it, because the WT-pre text itself was not passed to me.
9. **New finding F-0244** (Team Lead; spec-gap-technical; major). Its items:
   - the pass rule still names L1 (item 1);
   - texts I did not have (item 2);
   - the spec version that carries decision #14 (item 3);
   - the consequences of decision #14 that I planned without a text (item 4);
   - T-M3.6-8 and Decision 2 (item 5).
10. **New tasks:** T-M2.3-18 (this revision; done), T-M2.3-19 (the Team Lead's review of v5.3), T-M3.3-41 (WT-AA2) and T-M3-14 (F-0240 trigger).
11. **What I could not see:**
    - the D-0012 v2 WT-pre text;
    - the D-0013 assignment list, including the Engineer's group A task and the group letters;
    - which spec version carries decision #14;
    - whether the pre-check has already run;
    - whether T-M3.3-32 and T-M3.3-35 to T-M3.3-39 have returned. I left their statuses as v5.2 had them.

Rules I kept from version 5.2:
- no repository writes before M4.1;
- the timing rule: one T task per window, and no H or L work beside one;
- independent checking;
- a confirmation task for every open team finding;
- no task depends on an undecided customer option. Only T-M3.6-8 carries a **Waits for** mark (F-0240).


## Change summary (version 5.2, dispatch D-0012), kept for the record

I added the D-0012 work to version 5.1. It comes from the Team Lead's ruling on F-0225 (option 1: lean exports, an identity rule and a pre-check before WT-2), the D-0012 assignment text, SPEC-TECH-001 v6.1 and the section 5 note in milestones.md. SPEC-BEH-001 stays at v4. No milestone, acceptance criterion or customer decision changes. What changed, and why:

1. **Why WT-2 moves.** F-0225 found that the D-0009 exports' `_solvers.chebyshev` and `_solvers.lanczos` loops carry a fixed per-step cost that v0 does not have. Timed as built, PL and C1 would look 2 to 4 times slower than v0 for a reason unrelated to the method. The Team Lead ruled that new **lean exports** are built beside the D-0009 ones, which stay unchanged, and that WT-2 stays closed until a **pre-check** passes. A lean export is a copy of a D-0009 export with fast paths in the solve loop: C1 uses v0's loop with warm starts; the row-stop variants keep scalar constants and do mask work only on test steps; C1b uses the same lean loop in float32; C4 uses a tridiagonal eigensolver.
2. **New tasks (D-0012).** Each has inputs, output, done-when, depends-on and a machine or window mark:
   - **T-M3.3-35:** build the lean exports and their slot exports (Engineer, M, L);
   - **T-M3.3-36:** check them under the identity rule (Test Engineer, M, L; H only for a full recheck);
   - **T-M3.3-37:** QA's review of the lean code and the identity checks (QA Reviewer, S, L);
   - **T-M3.3-38:** the pre-check (Engineer, S, T), in its own window **WT-PC**, straight before WT-2 in the same timing session. **WT-2 opens only on a passed pre-check;**
   - **CALC-011 v3.1 (Engineer, L):** I placed it on T-M3.3-32, whose output becomes v3.1. That is my reading, open in F-0239 item 4;
   - **T-M3.3-39:** SPEC-TECH-001 v6.2 (Architect, S, —);
   - **T-M2.3-16:** this revision, with my confirmations of F-0204 and F-0212 (done).
3. **Tasks I added that the list does not name.** Each follows from a text I have, and each is flagged so the Team Lead can drop it:
   - **T-M3.3-40:** the Team Lead's call if the pre-check fails (contingent, —). The ruling says WT-2 stays closed, but no task said who decides what happens next.
   - **T-M3-12:** finder confirmations for D-0012 (F-0225, F-0239).
   - **T-M3-13:** milestones.md v5 (Team Lead). The F-0212 note puts the full revision "at T-M3-2", but T-M3-2 is my task and its output is `tasks.md`. T-M3-2 now depends on T-M3-13.
   - **T-M2.3-17:** the Team Lead's review of v5.2.
4. **Changed tasks.**
   - **T-M3.3-10 (WT-2)** times the lean `c1`, `c1b` and `c4`. It depends on a passed T-M3.3-38, and on T-M3.3-35, T-M3.3-37 and T-M3.3-39.
   - **T-M3.6-5 (WT-P)** times the lean `pl-cheb-v0` and `pl-c1`, with the lean `c1` as item 2's reference.
   - **T-M3.3-11, T-M3.6-9 and T-M3.2-14** carry a verdict over where a lean export is bit-identical to its D-0009 export, and use T-M3.3-36's full recheck where it is not (identity rule).
   - **T-M3.3-32** now outputs CALC-011 v3.1 and is dispatched in D-0012.
   - **T-M3.3-33** has returned (SPEC-TECH-001 v6.1).
   - Section 2.1 (timing rule) and section 3 (groups and windows) now carry WT-PC and the D-0012 order.
5. **Order of this dispatch (section 3, "D-0012 order").** In short: the — tasks start at once; the lean build, its identity checks and QA's review run as light compute before WT-PC; then WT-PC, WT-2 and WT-P run back to back with only — tasks alongside; any full recheck (H) that cannot finish before WT-PC runs after WT-P closes.
6. **Confirmations.**
   - **F-0204: closed.** SPEC-TECH-001 v6.1 names CALC-014's speed-up section in the 11.1 scope sentence and in rule 2b. Rule 2b now limits the nearest-R-median search to the same core and takes the R median from CALC-002 (one-thread median, or its per-loading-cost estimate).
   - **F-0212: closed.** The section 5 note in milestones.md carries all three items: WT-2 no longer waits for Decision 1; Decision 3 is withdrawn, with the five-mode rule; the candidates are C1, C1b and C4. Risk R2 in section 4 still names Decision 3. Option 2 did not ask for that change, so it goes to T-M3-13.
7. **New finding F-0239** (Team Lead; spec-gap-technical; major). The pre-check's pass rule does not define a "slow" process. It also does not say which statistic the 0.95 and 0.90 limits are read on, or whether lean `c1b`, `c4` and `pl-c1` run in the pre-check. T-M3.3-38 does not start until items 1 and 2 are answered. The finding also records that the D-0012 assignment list was not in my inputs.
8. **What I could not see.**
   - The D-0012 assignment list. I planned from the assignment text and the F-0225 ruling.
   - The contents of spec v6.2. T-M3.3-39 says only what D-0012 must put in it, so far as F-0225 shows.
   - The D-0012 group letters other than mine (C). Section 3 gives the order by dependency instead.
   - Whether T-M3.3-30, T-M3.3-31, T-M3.3-9 and T-M3.6-3 have returned. F-0225 cites a D-0011 dry run of the worker, but no status, so I left them as v5.1 had them.

Rules I kept from version 5.1:
- no repository writes before M4.1;
- the timing rule, now with WT-PC: one T task per window, no H or L work beside one;
- independent checking (the Test Engineer checks the lean exports; QA reviews them before the pre-check);
- a confirmation task for every open team finding;
- no task depends on an undecided customer option;
- only T-M3.3-12, T-M3.3-16 and (under its condition) T-M3.6-8 carry a **Waits for** mark.


## Change summary (version 5.1, dispatch D-0011), kept for the record

I revised the plan for the Team Lead's notes on v5 (T-M2.3-12, D-0011), the D-0011 rulings in F-0189, F-0193 and F-0199, and SPEC-TECH-001 v6. SPEC-BEH-001 stays at v4. What changed, and why:

1. **v5 approved with notes (T-M2.3-12, done).** The six tasks that name inputs by name only (T-M3.3-25, T-M3.3-26, T-M3.1-14, T-M3-7, T-M4.10-6, T-M2.8-12) are accepted as they are. T-M4.10-6 keeps "the five items of F-0173"; the Team Lead gives that finding to the Engineer when M4.10 is dispatched.
   - The note says "the first five have returned or are done". T-M4.10-6 is an M4 task and cannot have returned, so I read the five as the other five: T-M3.3-25, T-M3.3-26, T-M3.1-14, T-M3-7 and T-M2.8-12. I marked them returned. The Team Lead should correct me if that is the wrong reading.
2. **The timing session starts now (T-M3.3-10).**
   - T-M3.3-10 no longer carries a **Waits for** mark, and no longer depends on T-M3-4.
   - It runs on the assumption that Pete does not choose "fix now" (option C of Decision 1). If he does, I re-plan M3.3 and M3.6, and WT-2 and WT-P are run again (T-M3-4 says so).
   - T-M3.3-12 and T-M3.3-16 still wait for Decision 1.
   - T-M3.3-10 still depends on T-M3.3-9 and T-M3.6-3, both H and dispatched in D-0010, so that the machine is free. My inputs do not show that they returned. If they are still running, WT-2 opens when they return.
3. **Candidate set: C1, C1b and C4 (F-0193 ruling).** C1a and C1a+C1b are not admissible and are dropped from the timing.
   - **WT-2 is one window** holding the three candidates. Their series are interleaved, and each candidate has its own v0 series (SPEC-TECH-001 v6 11.1 rule 2c). It is no longer split.
   - **WT-P follows straight after WT-2.** Its 11.7 item 2 series is PL on C1 only: C4 has no PL variant, and PL on C1b fails R3 (F-0193).
   - T-M3.3-10, T-M3.6-5, T-M3.3-11, T-M3.6-9, T-M3.6-8 and section 3 now say so.
4. **Decision 3 is withdrawn (D-0011).**
   - T-M3.4-3, T-M3.4-5, T-M3.3-11 and T-M3.6-9 no longer carry a **Waits for** mark.
   - They use the rule that SPEC-TECH-001 v6.1 writes into 7.5: a class S verdict is final only when all five `class_check.py` modes give it.
   - T-M3-6 becomes "record the withdrawal, and re-pose only if a verdict differs between modes". It is no longer a trigger on Pete's answer.
   - No task now waits for Decision 3. Section 2.3 says so.
5. **New tasks (D-0011 item 5).** Each has inputs, output, done-when, depends-on and a machine or window mark:
   - **T-M3.3-30:** the timing-worker change for F-0186 and F-0187 (Engineer, L, before WT-2);
   - **T-M3.3-31:** QA's review of it (QA Reviewer, L, before WT-2);
   - **T-M3-9:** the F-0195 fix (Test Engineer, L then H, after WT-P). F-0195 was withheld from my role, so the task cites it by name only;
   - **T-M3.2-14:** CALC-012 v3 for F-0194 and F-0202 (Test Engineer, H). It also carries the C1 and C1b admission evidence that the F-0193 ruling asks for;
   - **T-M3.4-7:** CALC-008 labels for F-0197 (Test Engineer, H);
   - **T-M3.3-32:** the CALC-011 note for F-0190 (Engineer, L);
   - **T-M2.8-13:** RCR-002 addendum 2 and RCR-003 (QA Reviewer, —);
   - **T-M3-10:** the M3 gate briefing prep (Engineer, —, after WT-P);
   - **T-M3-11:** finder confirmations of this dispatch.
6. **Tasks I added that the list does not name.** Each follows from a text I have, and each is flagged so the Team Lead can drop it:
   - **T-M3.3-33: SPEC-TECH-001 v6.1** (Architect, —). The D-0011 texts say v6.1 writes the five-mode rule into 7.5 (item 4), the CALC-003 tolerances and the near-miss rule into 6.9 (F-0193), and option 2 for the long-run cell into 11.3 (F-0199). Several tasks depend on it, so it needs a task. If v6.1 is already dispatched, this task only records it.
   - **T-M3.2-15: QA rerun of CALC-012 v3** (H). Rule 2.1 item 5: QA reruns every notebook that a decision rests on, and the C1 and C1b admission rests on CALC-012 v3.
   - **T-M3.3-34: the Team Lead's admission call on C1 and C1b** (—), on CALC-012 v3 under the v6.1 near-miss rule, as the F-0193 ruling says. T-M3.3-12 depends on it.
   - **T-M2.3-14** (this revision) and **T-M2.3-15** (the Team Lead's review of v5.1).
   - Confirmation rows in T-M3-11 for **F-0165** and **F-0167**. Spec v6 fixed both and names their confirmers, and v5 had no task for either.
7. **F-0199, option 2 (T-M3.3-13, WT-3).** The long-run cell is timed for information only: one series per configuration, no rule (b) verdict, about 44 minutes for v0 and the selected candidate. The default-thread runs of v0 and the selected candidate (about 5 minutes) run in the same window (v6 11.1 rule 6). Rule (b) on 8 cycles is judged on the default grid's two 8-cycle P = 16 configurations, which T-M3.3-10 times.
8. **Planned figures (D-0011 item 7).** T-M3.3-10 now uses v6's figures: 2,292 s per candidate, 2,332 s with the profile run, and the cap of 2,500 s. "About 2,000 s" is gone from every open task. (T-M3.3-18 has returned, so its wording stays.) The 2,292 s includes the candidate's 11.7 headline series (86 s, v6 11.3). That series runs in WT-P, and only for C1.
9. **F-0189 confirmed and closed (D-0011 item 8).** I checked SPEC-TECH-001 v6 11.1 rules 2c and 5, and 11.7, against the resolution. Each carries it. My confirmation is in the finding. Section 1 ("timing session") and section 3 now use v6's terms: the window is the unit of "the same session".
10. **Status brought up to date** from the D-0011 texts, F-0193 and SPEC-TECH-001 v6:
    - **Done:** T-M2.3-12 (v5 approved with notes); T-M2.3-13 (F-0179 closed, as its note already said).
    - **Returned:** T-M3.3-18 (spec v6); T-M3.3-23 (QA-RERUN-CALC-011 v2 addendum, cited in v6); T-M3.3-25 (CALC-011 v3); T-M3.3-26, T-M3.1-14, T-M3-7 and T-M2.8-12 (item 1); T-M3.2-12, T-M3.3-20 and T-M3.6-4 (CALC-012 v2 has a section for every export, F-0193).
    - I left every other task as v5 had it, because my inputs do not show that it returned. That includes T-M3.3-9, T-M3.6-3 and T-M3.4-4 (D-0010), and T-M3.2-10, T-M3.2-11 and T-M3.2-13.
11. **New finding F-0212** (Team Lead; requirement-mismatch; minor). milestones.md v4 still says that the start of WT-2 waits for Decision 1, that class S verdicts and the removal of "provisional" wait for Decision 3, and that M3.3 times the four candidates of 11.4 and their combinations. D-0011 changed all three. The plan follows D-0011.
12. **What I could not see.** F-0195 was withheld by the access matrix. F-0186, F-0187, F-0190, F-0194, F-0197 and F-0202 were not among my inputs, nor was any SPEC-TECH-001 v6.1 text. I worked from the D-0011 assignment text and the rulings in F-0193 and F-0199. Tasks that need their detail cite them by name and do not restate them: T-M3.3-30, T-M3.3-31, T-M3.3-32, T-M3.2-14, T-M3.4-7, T-M3-9 and T-M3.3-33.

Rules I kept from version 5:
- no repository writes before M4.1 (`git archive` and `git ls-remote` only read);
- the timing rule: one T task per window, and no H or L work beside one. WT-2 and WT-P run with only — tasks alongside;
- independent checking, now covering CALC-012 v3 and the worker change;
- a confirmation task for every open team finding;
- no task depends on an undecided customer option;
- only the tasks the Team Lead named carry a **Waits for** mark (now T-M3.3-12, T-M3.3-16, and T-M3.6-8 under its condition).

## Change summary (version 5, dispatch D-0010), kept for the record

I revised the plan for the Team Lead's notes on v4 (T-M2.3-10, D-0010), the D-0010 rulings on F-0166, F-0179, F-0180 and F-0181, and SPEC-TECH-001 v5.1. SPEC-BEH-001 stays at v4. What changed, and why:

1. **v4 approved with notes (T-M2.3-10, done).** The extra dependency of T-M3.3-18 on QA's check T-M3.3-23 is accepted. T-M3.3-23 now also covers the new CALC-011 v3 section (item 2).
2. **Rule-2c A/A calibration (F-0180, option 1).** New **T-M3.3-25** makes CALC-011 v3. It is an Engineer task, machine mark T, in a timing window of its own, **WT-AA**, before T-M3.3-18.
   - It runs A/A series in the rule-2c form: spawn order alternated, and R and C swapped between the two export paths.
   - It tests whether part of the A/A offset repeats within a configuration (σ_c).
   - WT-AA runs alone. No other T, H or L task runs while it is open, including the H work dispatched now (item 6).
   - The decision rule, and the fallback if the offset survives, are in D-0010 notes section 3. I cite them there and do not restate them.
   - T-M3.3-23 (QA) re-executes the new section from its stored raw times. T-M3.3-18 depends on T-M3.3-25 and T-M3.3-23.
3. **Spec v6 (T-M3.3-18) now has more to set.** I changed its inputs, output and done-when:
   - at least 3 series at every threshold-judged configuration, with the pooled σ_b (F-0181);
   - the variance model, with or without σ_c, from CALC-011 v3 under the D-0010 section 3 rule (F-0180);
   - the answer to F-0179: option 1 with a floor of 3 series, and the headline values for the M3.6 item 2 series.

   F-0179 can no longer stay open for M4. T-M4.3-2 now depends on T-M3.3-18 (spec v6) by name. I confirm F-0179 as its finder in new T-M2.3-13.
4. **The M3.3 timing session (D-0010 notes, section 3).**
   - The judged configurations run k ≥ 3 series. This costs about 2,000 s per candidate, not 846 s.
   - WT-2 may be split into several windows by candidate. Each candidate's series and its own v0 series stay in one window. WT-P follows the last WT-2 window.
   - T-M3.3-10 stays **one** task across its windows, so its start is still the only part of it that waits for Decision 1. I changed T-M3.3-10, T-M3.6-5 and section 3 to match.
   - Splitting WT-2 by candidate does not fit two things in SPEC-TECH-001 v5.1: rule 2c interleaves the candidates' series, and 11.7 says "in the M3.3 session". I raise **F-0189** for the Architect to settle in spec v6 (T-M3.3-18).
5. **New tasks (D-0010, item 2).** Each has inputs, output, done-when, depends-on and a machine or window mark:
   - T-M3.3-25: CALC-011 v3, the rule-2c A/A calibration (Engineer, T, WT-AA).
   - T-M3.3-26: `class_check.py` with the re-posed Decision 3 modes (Test Engineer, L).
   - T-M3.1-14: the F-0184 fix (Test Engineer, L), with its finder's confirmation T-M3.1-15. Both come before M4.1 copies the generator (T-M4.1-1).
   - T-M3-7: the F-0174 fix (Engineer, —), with its finder's confirmation T-M3-8.
   - T-M3.2-10: CALC-006 v2 to spec v5 (Test Engineer, H). QA reruns it in T-M3.2-11 (H).
   - T-M3.2-12: CALC-012 v2 to spec v5 6.9 (Test Engineer, L/H). Its later sections are T-M3.3-20 (one per candidate) and T-M3.6-4 (one per PL variant). QA reruns its v0 sections in T-M3.2-13 (H).
   - T-M2.8-12: the RCR-002 addendum (QA, —).
   - T-M2.3-11 (this revision), T-M2.3-12 (the Team Lead's review of v5) and T-M2.3-13 (my confirmation of F-0179).
   - Finder confirmations for team findings that had none:
     - F-0180 and F-0181 (Engineer, T-M3.3-27);
     - F-0177 (QA, T-M3.3-28, as SPEC-TECH-001 v5.1 section 14 says);
     - F-0166 (Engineer, T-M3.3-29).
6. **Dispatched now (D-0010):** T-M3.3-9 and T-M3.4-4. T-M3.6-3 is also dispatched, and starts after T-M3.3-9 returns. I added T-M3.3-9 to T-M3.6-3's **Depends on**. All three are H. None runs while WT-AA is open.
7. **F-0166, option 1.** I added to T-M3.3-9's done-when: "the CALC-007 method section carries the code-review note of build-note-D-0009". I added the same for the M3.6 section to T-M3.6-3.
   - T-M3.6-3 is a Test Engineer task. The F-0166 triage note says the Engineer copies the note into the M3.6 section. So I named the Engineer on T-M3.6-3 for that one part.
   - T-M3.3-4 and T-M3.6-2 have returned. Their review notes are in the build note, and the two tasks above now carry them into CALC-007.
8. **F-0173.** I added its five items to the done-when of T-M4.10-6, the M4.10 model-side test task. I could not read F-0173: the access matrix withheld it from my role. So the task names the items by reference ("the five items of F-0173") and does not list them. If the Team Lead meant another M4.10 task by "the product-test task", only that line moves.
9. **Decision 3 is re-posed (F-0175).** It still pauses the same four tasks: T-M3.4-3, T-M3.4-5, T-M3.3-11 and T-M3.6-9. Through those, any class S selection and any PL adoption wait too. It pauses nothing new.
   - T-M3.3-11 and T-M3.6-9 now depend on T-M3.3-26, so that they judge with the re-posed modes. Both already wait for Decision 3, so this adds no pause.
   - T-M3.3-26 itself does not wait for Decision 3.
   - I could not read F-0175. The re-posed options are cited by reference.
   - Decision 1 marks are unchanged: the start of T-M3.3-10, T-M3.3-12 and T-M3.3-16.
10. **Notebook versions.** CALC-006 v2 is now made in M3.2 (T-M3.2-10), so the M4.2 versions move up by one: T-M4.2-5 makes v3, T-M4.2-6 makes v4, and T-M4.2-8 reruns v4. CALC-012 v2 (T-M3.2-12) holds the v0 sections. T-M3.3-20 and T-M3.6-4 add later sections to v2 rather than making new versions.
11. **Spec v5.1 terms.** SPEC-TECH-001 v5.1 (F-0177) replaced v5's "median ± 2 × RSE with a pair minimum". A judged configuration now runs k series of n_s pairs, each series in a fresh worker pair (rule 2c), and is judged on M ± 2 × SE (11.6.1 (3)). I updated these places:
    - rule 2.1 item 2 and the notebook done-when of 2.2;
    - the terms in section 1;
    - the M4 rule on judged timings;
    - every timing task I changed (T-M3.3-10, T-M3.6-5, T-M3.3-18, T-M4.3-2).

    Returned and dispatched tasks keep their wording.
12. **Status brought up to date** from milestones.md (its D-0010 entries), F-0166, F-0180 and F-0181:
    - **Done:**
      - M2.6 accepted: T-M2.6-6, T-M2.6-7 and T-M2.6-11 (F-0101 and F-0145 closed);
      - M2.8 accepted: T-M2.8-4 (F-0154 closed) and T-M2.8-8;
      - M3.1 accepted: T-M3.1-8, T-M3.1-9, and T-M3.1-10 to T-M3.1-12 (F-0150 and F-0155 closed).
    - **Returned:**
      - T-M3.3-21 and T-M3.3-22 (QA-RERUN-CALC-011 and CALC-011 v2 exist);
      - T-M3.3-3 to T-M3.3-8 and T-M3.6-2 (build-note-D-0009; T-M3.3-9 and T-M3.6-3 are dispatched on them);
      - T-M3.4-2 (T-M3.4-4 is dispatched on it).

    I left every other D-0009 task as v4 had it, because my inputs do not show that it returned.
13. **What I could not see.** These inputs were withheld or not passed to me:
    - F-0173 and F-0175 (withheld by the access matrix);
    - F-0174 and F-0184 (not among my inputs);
    - sections 2 to 4 of the D-0010 notes. The assignment says the Liaison passes them, but my run folder does not hold them.

    I worked from the assignment text for each of them. Where a task needs their detail, it cites them by name and does not restate them: T-M3.3-25 (the WT-AA rule), T-M3.3-26 (the re-posed modes), T-M3.1-14, T-M3-7, T-M4.10-6 and T-M2.8-12. The Team Lead should check these six tasks against the notes.
14. **One mismatch I noted but did not raise.** SPEC-TECH-001 v5.1 6.10 lists "CALC-006 v2" among the M4 notebooks that instrument `toybwr`. The new CALC-006 v2 is made in M3 on the v0 export. The Architect can align 6.10 in spec v6. I had only one finding id, F-0189, so I did not raise this as a finding.

Rules I kept from version 4:
- no repository writes before M4.1 (a `git ls-remote` reads only);
- the timing rule: one T task per window, and no H or L work beside one;
- independent checking, now covering CALC-011 v3, CALC-006 v2 and CALC-012 v2;
- a confirmation task for every open team finding;
- no task depends on an undecided customer option;
- only the tasks the Team Lead named carry a **Waits for** mark.

## Change summary (version 4, dispatch D-0009), kept for the record

I revised the plan for the Team Lead's D-0009 rulings, milestones.md v4 and SPEC-TECH-001 v5. SPEC-BEH-001 stays at v4. What changed, and why:

1. **Team Lead's rulings.**
   - **F-0147:** the spec v4 order stands (hot worth, then a class S solver, then per-loading convergence), and milestones.md v4 agrees. No task changed. I confirmed and closed the finding.
   - **F-0148:** the M3.6 cost series is the CALC-007 section "M3.6: per-loading convergence cost (11.7)". QA reruns it with CALC-007 (T-M3.3-15). No task changed. Closed.
   - **F-0149:** milestones.md v4 adds the batch set to M4.1 and the CALC-012 rerun to M4.12. T-M4.1-7 and T-M4.12-7 stand. Closed.
   - **F-0157:** every band condition is now judged on the median's two-standard-error interval, median ± 2 × RSE (SPEC-TECH-001 v5 11.6.1). Each judged configuration also gets a pair minimum (11.1 rule 2b). I changed the notebook done-when (2.2) and every judged timing task to match. T-M3.3-18 now depends on CALC-011 v2 (new T-M3.3-22) and on QA's rerun record QA-RERUN-CALC-011 (T-M3.3-21), and it produces SPEC-TECH-001 v6 with the counts.
2. **F-0159 (the CPGA input).** The remote-tracking ref `origin/claude/project-thread-iijlec` is stale. It points at a commit that holds only the CPGA spec. I now name the CPGA input by commit: `8f657667efee`, the PR 10 head. Its tree equals the tree of main's B0 commit `2de313f9`. This changes rule 2.1 item 1, T-M3.5-1, T-M3.5-5, T-M4.10-9 and T-M4.9-3. New task T-M4.9-11 rechecks the CPGA branch tip with `git ls-remote` before M4.9 starts. The Engineer confirms (T-M3.5-10).
3. **New or changed tasks from D-0009.**
   - RCR-002, QA reading (new T-M2.8-11).
   - QA reruns in D-0009 group B, all H:
     - CALC-006 v1 (T-M3.2-6);
     - CALC-012 v1 (T-M3.2-9; its mark changes from L to H);
     - CALC-008 v1 (new T-M3.4-6);
     - CALC-003 (new T-M3.1-9).
   - The CALC-011 v2 "pairs needed" section (new T-M3.3-22). Engineer, L, no window, no new timing.
   - `class_check.py` (T-M3.3-8, changed) gains three things:
     - the three rodded-output modes of Decision 3;
     - the per-loading cycle-length limit (the box limit, F-0152);
     - an optional V-13 check on the adversarial set.

     T-M3.3-9, T-M3.6-3 and T-M3.6-9 report what it gives.
   - CALC-008 v2 now includes the stopping-margin evidence (T-M3.4-2, changed).
   - F-0150: CALC-003 v2, with `cost` and BWR-cost `s` exact (new T-M3.1-10, checked by QA in new T-M3.1-13).
   - F-0155: the generator fix (new T-M3.1-11, confirmed by its finder in new T-M3.1-12).
   - F-0150 and F-0155 must close before M4.1 (T-M4.1-1).
   - T-M2.8-5 (F-0136) now runs at any time before M4.2. T-M4.2-1 depends on it.
   - F-0146 is deferred to the backlog. No task waits for it.
4. **Customer decisions with Pete (milestones.md v4 section 5; section 2.3 below).** Only the tasks the Team Lead named carry a **Waits for** mark:
   - Decision 1 (F-0142, F-0143): T-M3.3-12, T-M3.3-16, and the start of WT-2 (T-M3.3-10).
   - Decision 2 (F-0144): T-M3.6-8, and only if per-loading convergence fails its adoption rule.
   - Decision 3 (F-0153): T-M3.4-3, T-M3.4-5, T-M3.3-11 and T-M3.6-9. So any class S selection or per-loading convergence adoption waits too, through **Depends on**.

   No other task carries the mark. Downstream tasks wait only through their **Depends on** fields. No task assumes a particular answer: `class_check.py` reports all three Decision 3 options, and runs the V-13 check whichever answer Decision 1 gets. Each answer becomes a spec change for the Architect:
   - Decision 1: new T-M3-4.
   - Decision 2: new T-M3-5.
   - Decision 3: T-M3.4-3, after the Team Lead records the answer in new T-M3-6.

   These three tasks start when Pete answers. They are how an answer is handled, not work that waits. F-0135 is still open too, and no task depends on its answer (T-M2.8-7, unchanged).
5. **Status brought up to date from milestones.md v4 and SPEC-TECH-001 v5.** I changed no deliverable of a returned or dispatched task, apart from the input name F-0159 corrects.
   - **Returned (D-0008):**
     - T-M3.1-1 to T-M3.1-7;
     - T-M3.2-1 to T-M3.2-4 (T-M3.2-4 raised F-0142 to F-0144);
     - T-M3.2-8 (CALC-012 v1; its R1 result is F-0144);
     - T-M2.6-9 (F-0100 to F-0102 fixes);
     - T-M3.3-1, T-M3.3-2, T-M3.3-17 (rule 8 report: F-0157);
     - T-M3.4-1 (F-0152, F-0153);
     - T-M3.5-1 to T-M3.5-5;
     - T-M2.6-5, T-M2.6-10 (F-0101 reopened).
   - **Done:**
     - T-M2.6-3 (F-0040 closed);
     - T-M2.8-6 (spec v5, section 14);
     - T-M2.3-8 (v3 reviewed; F-0147 to F-0149 triaged);
     - the step-order part of T-M2.8-8.
   - **Dispatched in D-0009:**
     - the tasks of item 3;
     - T-M3.3-21 (window WT-Q);
     - T-M3.3-3 to T-M3.3-8 (candidates and `class_check.py`);
     - T-M3.6-2 (per-loading convergence variants);
     - T-M3.5-6 and T-M3.5-9 (QA reviews);
     - T-M2.8-4 (F-0154);
     - new T-M2.6-11 (RES-LIT-002 v4 for F-0101 and F-0145).
   - **New for SPEC-TECH-001 v5:**
     - T-M2.8-9 (spec v5, returned);
     - T-M2.8-10 (finder confirmations of F-0156, F-0158, F-0163 and F-0164);
     - T-M3.3-24 (the Engineer confirms F-0157 after v6).
6. **Independent checking extended.**
   - QA reruns CALC-003 (T-M3.1-9) and checks CALC-003 v2 (T-M3.1-13).
   - QA re-executes the CALC-011 v2 "pairs needed" section (new T-M3.3-23). The pair minimums rest on it, so I made T-M3.3-18 depend on this check too (rule 2.1 item 5). The Team Lead named only CALC-011 v2 and QA-RERUN-CALC-011 as inputs, so I flag the extra dependency here.
7. **New finding F-0179 (Architect; spec-gap-technical; minor).**
   - Rule 2b sets the pair minimums at T-M3.3-18 from CALC-011 v2. Several judged configurations are not CALC-011 configurations, for example:
     - CALC-004's `evaluate_patterns` points at P = 75 and 100;
     - its checks-alone points;
     - the M3.6 series with per-loading convergence.
   - The spec does not say how their minimums are set.
   - The M3 tasks do not wait for it. The M4 timing tasks need the answer before WT-b.

Rules I kept from version 3:
- no repository writes before M4.1 (a `git ls-remote` reads only);
- the timing rule;
- independent checking;
- a confirmation task for every open team finding;
- no task depends on an undecided customer option.

## Change summary of version 3 (dispatch D-0008), kept for the record

I revised the plan for milestones.md v3, SPEC-TECH-001 v4, SPEC-BEH-001 v4, decisions #12 and #13 as those documents record them, and the answers to my findings F-0132, F-0133 and F-0134. What changed, and why:

1. **The order of the number-moving steps follows spec v4, not milestones.md v3.**
   - SPEC-TECH-001 v4 (2.3, 5.6) orders the internal steps: hot worth (M4.5), then a class S solver (M4.6), then per-loading convergence (M4.11). milestones.md v3 (section 1, M4.6, M4.11, section 3) puts per-loading convergence before a class S solver.
   - I planned on the spec's order. A class S M4.6 now follows M4.5, and M4.11 follows M4.6 when a class S method is selected, or M4.5 when none is.
   - I raised **F-0147** so the Team Lead can either align milestones.md or revert the spec. If the spec is reverted, only the "Depends on" fields of T-M4.6-1, T-M4.11-1 and T-M4.12-1 change, and the baseline order and dev.N numbers follow the landing order (SPEC-TECH-001 5.6).
2. **Folded in milestones.md v3.**
   - **M2.8** (spec v4): new tasks T-M2.8-1 to T-M2.8-8.
   - **M3.6** (per-loading convergence prototype): new tasks T-M3.6-1 to T-M3.6-10. Its cost series is a timing task of its own (window WT-P), run in the M3.3 session right after the CALC-007 grid (WT-2). The F-0021 option B variants leave T-M3.3-7 and move to T-M3.6-2.
   - **M4.11** is now the internal per-loading convergence step. It depends on M3.6 adopting per-loading convergence, not on there being no class S method. Its report is CALC-013, and its check-in and notice tasks change (item 4).
   - **M4.12** (final version 2.0.0): new block T-M4.12-1 to T-M4.12-17. It covers CALC-014, the single check-in with Pete, and the single notice to the GA developers and the CPGA thread.
   - **M4.4** gains the identifier in saved GA results (T-M4.4-13, T-M4.4-14). **M4.5 and M4.6** are internal steps (`2.0.0-dev.N`), tagged on the team branch and never merged.
   - **The single pull request at M7.** T-M7-2 is the one pull request. T-M7-3 is superseded, because the notice goes out once, before the pull request (T-M4.12-13).
   - **Risks R10 to R12** are mapped to tasks in section 2.4.
3. **Folded in SPEC-TECH-001 v4.**
   - **Internal step identifiers and baselines (5.5 to 5.7, 7.6).** The baselines are `_v0`, `_1.1.0` (only under 7.3 (b)), one `_2.0.0-dev.N` per step and `_2.0.0`. All of them stay in the repository.
   - **Paired-timing rule (11.1 rule 2).** Every judged timing task now uses paired timings and judges the median pair ratio with its Q1 and Q3. The provisional paired-rule values are confirmed from CALC-011 at T-M3.3-18.
   - **CALC-012 as a standing check.** It is built in M3.2 (T-M3.2-8) and rerun on every candidate in M3.3 (T-M3.3-20), in M3.6 (T-M3.6-4), at M4.6 (T-M4.6-18), at M4.11 (T-M4.11-18) and at M4.12 (T-M4.12-7). The M4.12 rerun is the spec's (6.9 item 5); see F-0149.
   - **The optimizer-neutral review** of 9.11 is done in M3.5 (T-M3.5-9) and in M4.10 (T-M4.10-15).
   - **Other v4 items placed:**
     - float32 counts as class S unless shown otherwise (T-M3.3-8, T-M3.3-9);
     - the open statement of the class S outlook (T-M3.3-14);
     - the batch set file is copied at M4.1 (T-M4.1-7);
     - `test_batch_dependence.py` comes at M4.10 (T-M4.10-16);
     - the `.modified` suffix (T-M4.4-5);
     - the writer items of 12 (T-M4.8-5).
4. **Decision #12: one release, one check-in, one notice.**
   - The step check-ins (T-M4.5-10, T-M4.6-12, T-M4.11-12) now make a one-page summary for the single M4.12 check-in (T-M4.12-12).
   - The step notices (T-M4.5-11, T-M4.6-13, T-M4.11-13) are superseded by T-M4.12-13.
   - The "merge and tag" tasks now tag an internal step on the team branch.
5. **Notebook ids (F-0133).**
   - T-M3.3-17 produces CALC-011.
   - CALC-012 joins M3.2 and is rerun as in item 3.
   - The M4.11 report is CALC-013 (T-M4.11-8).
   - M4.12 produces CALC-014 (T-M4.12-8).
   - The M3.6 cost series has no id of its own. I planned it as a section of CALC-007, because SPEC-TECH-001 11.3 budgets it inside the CALC-007 session (F-0148).
6. **F-0134.** T-M2.6-8 closes without running, and window WT-0 is gone.
7. **D-0008 tasks marked dispatched, with their windows as D-0008 sets them:**
   - T-M3.1-1 to T-M3.1-7;
   - T-M3.2-1 to T-M3.2-4;
   - T-M3.4-1;
   - T-M3.3-1, T-M3.3-2 and T-M3.3-17 (CALC-011, window WT-C);
   - the CALC-005 confirmation rerun (new T-M2.6-10, window WT-1a) and QA's rerun (T-M2.6-5, window WT-1).

   I also marked as dispatched the D-0008 work that milestones.md v3 names: the Researcher's fixes of F-0100 to F-0102 (new T-M2.6-9) and the Engineer's confirmations of F-0060 and F-0120 (T-M2.7-2). I did not change what any dispatched task must deliver, except two things the Team Lead asked for: T-M3.3-17's notebook id, and the mark of a task as dispatched.
8. **Section 2.3: every customer decision is made (#13).** The open-decision table now lists the decided options. I dropped the tasks and task branches for the options not chosen:
   - T-M3.2-5 is superseded. It was the option C report; under the decided recommendation, CALC-012 measures the effect.
   - The F-0021 B variants in T-M3.3-7 moved to M3.6.
   - F-0125 B and C and F-0126 B and C are gone from M3.5, M4.10, M4.8 and M4.9.
   - The **Decision** fields are gone.

   One customer finding is still open with Pete: **F-0135**, a no-slowdown bar at P = 1. No task depends on its answer. M3.3 reports P = 1, and the selection draft gives the selection under both options (T-M3.3-12). The P = 1 timings are already judged configurations of the default grid, so either answer needs no new timing run.
9. **New confirmation tasks** for open team findings in spec v4:
   - F-0154 (Engineer, T-M2.8-4);
   - F-0136 (Architect, after the Test Engineer's fix, T-M2.8-5);
   - F-0021, F-0022, F-0023 and F-0080 (Architect, as finder, T-M2.8-6).
10. **My findings.** I confirmed and closed F-0132 (against spec v4), F-0133 and F-0134 (against the Team Lead's answers), each in its Resolution. I raised three new ones:
    - **F-0147:** the order of the steps (item 1);
    - **F-0148:** no notebook id for the M3.6 cost series;
    - **F-0149:** milestones.md v3 does not carry two CALC-012 items of spec v4, the batch-set file at M4.1 and the rerun at M4.12.

Rules I kept from version 2:
- no repository writes before M4.1;
- the timing rule (one timing task per window; no H or L work beside one);
- independent checking, now extended to CALC-011 to CALC-014;
- a confirmation task for every open team finding.

## 0. About this plan

I turned each open minor milestone of `02-plan/milestones.md` (PLAN-MS-001 v4) into tasks. The Team Lead sets the milestones; I did not change any of them. In version 4, milestones.md and SPEC-TECH-001 v5 agree on everything I plan from: F-0147 and F-0149 are settled.

- **Full detail:** M2 (M2.3 to M2.8) and M3 (M3.1 to M3.6 and the M3 gate).
- **Full detail (v6):** M4, for the lean path of milestones.md v5 section 3a, with hours, windows and the critical path (section 6). M4.6 is skipped.
- **(v6.1)** The F-0251 ruling applied: overlaps P1 to P4 and cuts C1 to C3 taken, the schedule rescaled to dispatch cycles, the R12 drop points recomputed and the M4 standing pre-check defined (sections 6 and 6.13).
- **(v6.5)** F-0387 (b) fixed; M4.13 accepted; D-0036's P2 and D order and time in section 6.14.
- **(v6.4)** Decisions #19 and #20 and the F-0383 ids applied (section 6.14).
- **(v6.3)** Decision #18 applied: M4.12, M4.8 and M4.9 reopened; the D-0034 rework tasks in section 6.14; T-M7-2 held until T-M7-1b.
- **(v6.2)** Decision #16 applied: M4.11 superseded, WT-m and WT-n removed, WT-h's bar set to 1.10, the CALC-009 counts and the option C wording task added, and 6.13 re-clocked from T0 = 23:15 UTC as the option C plan.
- **Lighter detail (until v5.3):** M4.1 to M4.12, one block per milestone. Version 6 replaced it at T-M3-2.
- **Outline:** M5, M6 and M7.

## 1. How to read a task

Each task has:

- **ID:** `T-<milestone>-<n>`. Numbers are never reused. New tasks get the next free number, so numbers do not always follow the order of work. The **Depends on** field gives the order.
- **Role:** only roles in `02-plan/team.md`. A finder confirmation names the finder's role (section 7).
- **Size:** S (under half a day), M (one to two days), L (three to five days). Nothing is larger than L.
- **Machine mark** (timing rule, SPEC-TECH-001 11.1 rule 4):
  - **T, timing run.** Needs the machine to itself: no other notebook, test run or computation runs while it runs. Every T task has its own timing window.
  - **H, heavy compute.** Long or multi-threaded numerical work. It may share the machine with other H or L work, never with a T task.
  - **L, light compute.** Short test runs, small scripts and quick notebook cells. Pauses during a T task.
  - **—, no compute.** Writing, review and decisions. May run at any time, including during a T task.
- **Group:** the parallel group or timing window the task runs in (section 3). Tasks in the same group may run at the same time.
- **Inputs:** documents by workspace path or by id. Repository files are marked `repo:`. They are read-only before M4.1.
- **Status:** given only when the task is done, dispatched, returned, closed or superseded. **Dispatched** means a dispatch has sent it to its role and it has not returned; I do not change its deliverable.
- **Waits for** (v4): given only on a task that waits for one of Pete's open customer decisions (section 2.3). A task without it never waits for a customer answer, except through its **Depends on** field.
- **Trigger** (v4): given on a task that starts when Pete answers. It handles the answer and does not pause other work.

**Terms I use** (proposed glossary entries, for the Writer to consider):

- **Timing run:** a measurement of wall-clock time that a decision rests on. It follows SPEC-TECH-001 11.1: one BLAS thread, paired timings, an idle machine, enough pairs and a stability check.
- **Heavy compute run:** a long or multi-threaded calculation that would disturb a timing run if it ran alongside one.
- **Parallel group:** a set of tasks that may share the machine at the same time without breaking the timing rule.
- **Timing window:** a slot that holds exactly one timing run and no other computation.
- **Timing session:** consecutive timing windows on one machine with no other computation between them. SPEC-TECH-001 11.1 rule 5 and 11.7 require some comparisons to be made "in the same session". From spec v6 (F-0189), "the same session" means the same timing window for each compared pair of versions. So the window, not the session, is what a comparison must stay inside.
- **Workspace export:** a read-only copy of one commit of the repository, made with `git archive` into the workspace. It lets M3 run code without writing to the repository.
- **Flagged configuration:** a timed configuration whose IQR / median of the pair ratios stays above the stability limit after one rerun (SPEC-TECH-001 11.1 rule 3). The Team Lead decides what to do with it.
- **Unresolved configuration:** one whose median is on one side of a bar while its two-standard-error interval reaches the other side (11.2, 11.3 (a) and (b), 11.7; v5, F-0157; v4 used the IQR band). It is rerun once, then goes to the Team Lead.
- **Internal step:** a model version on the team branch with one approved change, tagged but never merged to main (SPEC-TECH-001 1.3).
- **Two-standard-error interval:** median ± 2 × RSE of a series of pair ratios (SPEC-TECH-001 v5 11.6.1). RSE is the relative standard error of the median. A value is clearly above or below a threshold only when the whole interval is.
- **Pair minimum:** the least number of pairs at which a judged configuration's 2 × RSE is below the gap it must resolve (11.1 rule 2b in v5). SPEC-TECH-001 v5.1 replaces it with a series count k and pairs per series n_s (next entries).
- **Series (v5.1):** one fresh R worker and one fresh C worker, started for that series only, then pairs under 11.1 rule 2. Each series' processes exit when it stops (11.1 rule 2c).
- **M and SE (v5.1):** M is the mean of the medians of a configuration's k series, and SE is its standard error, which includes the between-series offset σ_b (11.6.1 (3)). The judged interval is M ± 2 × SE.
- **Configuration offset σ_c (F-0180):** the part of the between-series offset that repeats within one configuration, from session to session. Unlike the rest of σ_b, it does not average down over k series. WT-AA (T-M3.3-25) tests whether it survives rule 2c.
- **Customer decision with Pete:** an open question that only Pete can answer (Decisions 1 and 2 of D-0009, and F-0135; Decision 3 was withdrawn in D-0011). The tasks that wait for one are marked **Waits for**.
- **Admissible candidate (v5.3):** a faster solve method that may be selected. Under decision #14 it must pass the V-13 flux check outright. Today only C4 is admissible.
- **Pre-check (v5.2; WT-PC, called WT-pre in D-0012 v2):** a short fresh-process timing run before WT-2. It checks that the lean exports carry no fixed per-step cost that v0 does not have (F-0225). WT-2 opens only if it passes.
- **Dispatch cycle (v6.1):** one group run, its return and the Team Lead's acceptance; about 0.6 h on the D-0014 record (F-0251 ruling). Section 6.13 counts the schedule in cycles.
- **T0 (v6.2):** the time of Pete's gate answer, 23:15 UTC on 1 December (decision #16). Section 6.13 counts the schedule from it.
- **B_h (v7.1; v6.2):** the bar that WT-h's CALC-004 rerun on 2.0.0 is judged against. Under decision #16 it is 1.10 at every judged row.
- **R12 drop point (v6.1; superseded in v6.2 by decision #16, since there is no per-loading convergence to drop):** the latest clock time at which a named task must be reached for the pull request to open by 22:00 UTC on 2 December with per-loading convergence kept. If it is missed, per-loading convergence drops to option C, but only if dropping brings the pull request back inside 18:00 to 22:00 UTC.
- **M4 standing pre-check (v6.1):** before each judged M4 window, one short unpaired series of each version in the window at 240 / P = 75. It passes when t_ref / t_test ≥ 0.80 (ratio of pooled medians); everything else is information (F-0251 ruling, item 2).
- **Class check mode (v5.1):** one of the five ways `class_check.py` judges rodded outputs (T-M3.3-26). Under SPEC-TECH-001 v6.1 7.5, a class S verdict is final only when all five modes give it.

## 2. Rules this plan keeps

### 2.1 From milestones.md v4 and SPEC-TECH-001 v5

1. **Repository rule.**
   - No M2 or M3 task writes to the repository. M3 code and data live in `build/prototypes/` and `build/calcs/` of the workspace. The first repository write is T-M4.1-5 (the team branch).
   - M3 gets code only from workspace exports made with `git archive` (SPEC-TECH-001 7.3). This means:
     - `build/prototypes/v0/` for M3.1 and M3.2;
     - `build/prototypes/split/` for M3.5;
     - `build/prototypes/solver/` for M3.3 and M3.6, with v0, each candidate and each per-loading-convergence variant as separate exports.

     No `git worktree` and no clone are made before M4.1. From M4.1 on, worktrees are allowed.
   - **The CPGA code is named by commit, not by ref (F-0159).** It is commit `8f657667efee`, the PR 10 head, which `git ls-remote` reported as the CPGA branch tip. That commit is already in the local object store, and its tree equals the tree of main's B0 commit `2de313f9`. It is read with `git archive` or `git show` into `build/prototypes/cpga/`, with no fetch.
     - Do not use the remote-tracking ref `origin/claude/project-thread-iijlec`. It is stale: it points at `89e4ec68e567`, which holds only the CPGA spec. A `git fetch` to refresh it would write to the repository.
     - Before M4.9, T-M4.9-11 rechecks the branch tip with `git ls-remote`, which reads and writes nothing in the repository.
   - **Nothing merges to main before the single pull request at M7** (decision #12 (2)). Internal steps are tags on the team branch.
2. **Timing rule.**
   - Each T task runs alone in its own timing window. No window holds two T tasks, or a T task together with an H or L task.
   - Only — tasks may run during a window.
   - Judged timings are paired (SPEC-TECH-001 11.1 rule 2).
   - Judged timings are judged on the interval M ± 2 × SE over k series of fresh worker pairs (SPEC-TECH-001 v5.1 11.1 rules 2b and 2c, 11.6.1 (3); F-0157, F-0177). Each judged configuration runs the k and n_s that spec v6 sets, with at least 3 series wherever a threshold is judged (F-0181, D-0010).
   - A heavy-compute (H) group, such as D-0009 group B, never runs while a window such as WT-Q is open.
   - WT-AA (v5) runs alone. The H work dispatched in D-0010 pauses or has not started while it is open.
   - WT-2 and WT-P (v5.1, D-0011) run with only — tasks alongside. Every H or L task that is not finished when WT-2 opens pauses, or does not start, until WT-P closes.
   - (v5.2, D-0012) WT-PC, the pre-check window, comes straight before WT-2 in the same timing session, with only — tasks alongside. The rule above applies from the moment WT-PC opens. WT-2 opens only on a passed pre-check (F-0225 ruling).
   - (v5.3, D-0013) WT-PC is the window that D-0012 v2 calls WT-pre. After it, one Engineer run holds three windows in turn: WT-AA2 (T-M3.3-41), WT-2 (T-M3.3-10) and WT-P (T-M3.6-5). Each window holds one T task, with only — tasks alongside, and each is reduced as the D-0013 Engineer group A task sets it.
3. **Model version sequence** (SPEC-TECH-001 v5 5.5, 5.6; the order ruled in F-0147):
   - v0, then 1.0.0, internal. 1.0.0 is built in this order: the package split (M4.10, bit-identical), then the checks (M4.3), then the stamp (including saved GA results), the seam and the diagnostics (M4.4).
   - Optionally, a class N solver change (M4.6) after M4.4. It is 1.1.0 if it lands before the hot worth; otherwise it takes the next `2.0.0-dev.N`.
   - `2.0.0-dev.1`: the hot worth (M4.5).
   - Next `2.0.0-dev.N`: a class S solver (M4.6), if M3.3 selects one.
   - Next `2.0.0-dev.N`: per-loading convergence (M4.11), if M3.6 adopts it. **(v6.2) Not built (decision #16):** `2.0.0-dev.1` is the last internal step.
   - `2.0.0`, the final version (M4.12): the only version GA users see.

   N is given in landing order, so conditional steps leave no gaps. Each number-moving step has its own baseline and before/after notebook (CALC-009, CALC-010, CALC-013). Pete receives them all at one check-in (T-M4.12-12), together with CALC-014.
4. **Notebook ids** (milestones.md v4 section 1; SPEC-TECH-001 v5 6.10). Each lives at `build/calcs/CALC-0nn-<name>.ipynb` and follows template C13:
   - CALC-003: regression noise floor.
   - CALC-004: timing overhead.
   - CALC-005: research addendum checks.
   - CALC-006: diffusion verification.
   - CALC-007: solver candidates. It also holds the M3.6 cost section "M3.6: per-loading convergence cost (11.7)" (F-0148, confirmed in D-0009).
   - CALC-008: class S derived limits. v2 adds the adversarial set, the box limit of cycle length, stopping margins and step-change rates.
   - CALC-009: before/after hot worth.
   - CALC-010: before/after solver.
   - CALC-011: timing calibration on v0 (`CALC-011-timing-calibration.ipynb`). v2 adds the "pairs needed" section, from recorded raw times only (F-0157).
   - CALC-012: batch dependence, a standing check (`CALC-012-batch-dependence.ipynb`).
   - CALC-013: before/after per-loading convergence (`CALC-013-before-after-per-loading-convergence.ipynb`). **(v6.2) Not made (decision #16).**
   - CALC-014: final-version report (`CALC-014-final-version-report.ipynb`).

   CALC-002 stays the v0 record and is not reopened.
5. **Independent checking.**
   - The Test Engineer produces the expected values and acceptance checks for code the Engineer builds. This covers CALC-001, CALC-005, CALC-006, CALC-008 and CALC-012, the class checks used in CALC-007 and M3.6, the checks of CALC-009, CALC-010, CALC-013 and CALC-014, and the split checks of M3.5 and M4.10.
   - QA reruns every notebook that a decision or a customer-facing claim rests on. That covers CALC-003 (from v4; the lock tolerances rest on it, T-M3.1-9) and CALC-005 to CALC-014.
   - CALC-011 is rerun in its own window (T-M3.3-21), because the paired-rule values rest on it. Its v2 "pairs needed" section and its v3 WT-AA section are re-executed by QA from the stored raw times, with no timing (T-M3.3-23).
   - QA reruns CALC-006 v2 (T-M3.2-11) and the v0 sections of CALC-012 v2 (T-M3.2-13) (v5).
   - (v5.1) QA reviews the timing-worker change before WT-2 (T-M3.3-31) and reruns CALC-012 v3 (T-M3.2-15).
6. **Findings close only when their finder confirms the fix.** Section 7 lists a confirmation task for every open team finding.

### 2.2 Notebook done-when, used throughout

A notebook task is done when all of the following hold:

- The notebook follows C13, with the frontmatter table in the first cell and the Conclusions cell filled in.
- `jupyter nbconvert --to notebook --execute --inplace <file>` runs it from a clean kernel without error.
- It names the repository commit (or workspace export), the model identifier where one exists, and the data hashes it ran on.
- If it holds judged timings, they follow 11.1:
  - paired series of fresh worker pairs (rules 2 and 2c, v5.1), each with its median ratio, Q1, Q3, IQR / median, RSE and n_s. A series replaced under rule 3 is reported too;
  - for each judged configuration: k, M, s_k, SE and the interval M ± 2 × SE, computed exactly as in SPEC-TECH-001 11.6.1 (3), with the check of 11.6.1 (10). The verdict comes from the interval, not from the IQR band. δ is reported, not judged (F-0157, F-0177);
  - for each judged configuration, the k and n_s that spec v6 sets (11.1 rule 2b; at least 3 series wherever a threshold is judged, F-0181), and whether they were reached. If not, the notebook states the resolving power reached (2 × SE), and the configuration goes to the Team Lead;
  - each version's own n, median, Q1, Q3, IQR / median, min, max and range / median;
  - (v5.1, spec v6) for tasks planned from v5.1 on: the window, each series' spawn order and R's export slot, and the slot difference D of 11.6.1 (12) for each judged configuration;
  - load averages before and after;
  - any flagged or unresolved configuration, listed (rules 3 and 8).

One exception (v4): a notebook section built only from stored raw times may be executed on its own, so that the timing cells are not rerun outside a window. This covers the CALC-011 v2 "pairs needed" section and the analysis part of the CALC-011 v3 WT-AA section (v5). The section states how to execute it alone, and the full notebook is executed only inside a timing window.

Tasks that returned or were dispatched before v5 keep the v4 wording of this list (median ± 2 × RSE and a pair minimum). Their judged timings, if any, were planned under spec v5.

### 2.3 Customer decisions (all made at the M2 gate, decision #13) and the tasks they shape

| Finding | Decided option | Where the plan carries it |
|---|---|---|
| F-0021 batch dependence | Committee recommendation:<br>- measure now with seeded batches and rank flips (CALC-012), kept as a standing check;<br>- prototype per-loading convergence (M3.6) and fold it into the final version if it meets the class S limits, reaches round-off, costs at most 5% and causes no delay;<br>- otherwise option C (document the CALC-012 effect) | T-M3.2-8, T-M3.2-9, T-M3.3-20, all of M3.6, T-M4.6-18, all of M4.11, T-M4.12-7, T-M4.8-5. **(v6.2) Decision #16: option C.** M4.11 is superseded; T-M4.8-11, T-M4.8-5, T-M4.8-7 and T-M4.12-7 carry the option C statement |
| F-0022 single 1D loading | A: a batch of one | T-M4.3-2, T-M4.3-5, T-M4.3-6, T-M4.3-9 |
| F-0023 silent iteration caps | B: diagnostic keys `n_solve_unconverged` and `search_converged`, plus a quick-start sentence | T-M4.4-2, T-M4.4-3, T-M4.4-5, T-M4.4-6, T-M4.4-8, T-M4.4-10, T-M4.8-5 |
| F-0080 adoption bar | B on paired medians: class N 1.1x or more; class S 1.3x or more; the median's two-standard-error interval above 1.0 (v5, F-0157; was Q1 above 1.0); float32 is class S unless shown otherwise | T-M3.3-8, T-M3.3-9, T-M3.3-12, T-M3.3-14 |
| F-0125 package place and name | A: top-level `toybwr/` in this repository, one pull request | M3.5, M4.10, T-M7-2 |
| F-0126 future of `ssga.bwr_toy` | A: permanent thin adapter, no warnings | T-M3.5-3, T-M4.10-7 (the "no warning" check), T-M4.8-5 |
| Decision #12 | One final version for GA users; one pull request; `toybwr` optimizer-neutral | M4.4 (saved-result stamp), M4.5, M4.6, M4.11 (internal steps), M4.12, T-M3.5-9, T-M4.10-15, T-M7-2 |
| Decision #13 (other) | Version stamp in every saved GA result | T-M4.4-13, T-M4.4-14 |

**(v5.3, D-0013) Decision 1 is answered: decision #14, option B.** A faster method is admissible only if it passes V-13 outright, and only C4 qualifies so far. No task waits for Decision 1 any more. **F-0240** (customer) asks whether that rule also covers per-loading convergence. Only T-M3.6-8 waits for it, and the working assumption is option A.

**Open with Pete since D-0009: Decisions 1 and 2 (Decision 1 answered in D-0013); Decision 3 withdrawn in D-0011** (milestones.md v4 section 5; SPEC-TECH-001 v5 14.1).
- Only the tasks below carry a **Waits for** mark. Each is marked exactly as the Team Lead set it in D-0009, or (v5.3) in D-0013 for F-0240.
- Every other task goes on, and no task assumes an answer. `class_check.py` reports every Decision 3 option side by side, as re-posed in D-0010 (F-0175) once T-M3.3-26 is done. It runs the V-13 check whichever answer Decision 1 gets.
- **v5:** Decision 3 is re-posed (F-0175, D-0010). It pauses the same tasks as before and nothing new.
- **v5.1 (D-0011):** Decision 3 is withdrawn. No task waits for it. Class S verdicts follow the rule SPEC-TECH-001 v6.1 writes into 7.5 (all five `class_check.py` modes). The start of WT-2 no longer waits for Decision 1; the session runs on the assumption that Pete does not choose "fix now" (option C).
- When Pete answers, the Team Lead records the answer and the Architect writes it into the spec (the **Trigger** tasks).

| Decision | Findings | Tasks that wait (**Waits for**) | Trigger tasks when Pete answers |
|---|---|---|---|
| 1. Loadings above the Chebyshev bound β; one V-13 flux miss | F-0142, F-0143 | **None (v5.3): answered as decision #14, option B.** Until v5.2, T-M3.3-12 and T-M3.3-16 waited for it | T-M3-4 (v5.3: triggered; the record is done, and the spec part is open): the Team Lead records the answer; the Architect writes it into the spec (14.1 items). If the answer is "fix now" (option C), I re-plan M3.3 and M3.6, and WT-2 and WT-P are run again |
| 2. Batch dependence above B-8.2 on power-shape outputs | F-0144 | **None (v5.3):** T-M3.6-8 waits for F-0240 only (D-0013). Until v5.2, it waited for this answer if per-loading convergence failed its adoption rule | T-M3-5: the Team Lead records the answer; the Architect writes it into the spec (6.9 R1, the option C statement, the 6.9 item 6 bound, 2.5, 11.7, 7.7 item 8, 12). **(v6.2) Answered by decision #16 (option C); T-M3-5 triggered** |
| F-0240 (v5.3): does decision #14 ("pass V-13 outright") also cover per-loading convergence? | F-0240 | T-M3.6-8 | T-M3-14: the Team Lead records the answer; the Architect writes it into the spec (2.5, 6.4 V-13, 11.7) |
| 3. How the 0.5% bundle-power allowance applies to rodded outputs when the rod search steps differently (re-posed in D-0010, F-0175) | F-0153, F-0175 | **None (v5.1): withdrawn in D-0011.** T-M3.4-3, T-M3.4-5, T-M3.3-11 and T-M3.6-9 use the v6.1 7.5 rule instead | T-M3-6 (v5.1): the Team Lead records the withdrawal, and re-poses only if a verdict differs between modes |

**Also still open with Pete:** F-0135, whether a faster method must also show no clear slowdown at P = 1. No task depends on its answer.
- M3.3 times P = 1 on every core as part of the default judged grid (11.3). It reports the P = 1 speed-ups next to the headline.
- T-M3.3-12 states the selection under both options. If the two selections differ, the M3 gate proposal (T-M3-1) says so, and Pete's answer at the gate settles it.
- The Team Lead records the answer when it comes (T-M2.8-7).

### 2.4 Risks and where tasks test them (milestones.md v4 section 4)

| Risk | Tested by | Response task |
|---|---|---|
| R1 physics error or DR above β | T-M3.2-3 | **Occurred:** F-0142, F-0143. Pete answered Decision 1 as decision #14 (option B): a new method must pass V-13 outright (v5.3). Response: T-M3-4; the optional V-13 check of `class_check.py` (T-M3.3-8) |
| R2 rod-search amplification | T-M3.4-1, T-M3.4-2 | **Occurred:** F-0153; F-0152 fixed in spec v5. Decision 3 was withdrawn in D-0011: a class S verdict is final only when all five `class_check.py` modes give it (v6.1 7.5), and a case where they differ goes back to the Team Lead (T-M3-6). Response: T-M3.4-3; `class_check.py` reports all five modes (T-M3.3-26) |
| R3 silent drift | T-M3.1-5, T-M4.1-7, every lock run | lock failure before any tag |
| R4 no candidate fast enough | T-M3.3-10, T-M3.3-12 | T-M3.3-16 (keep v0; M4.6 skipped) |
| R5 checks over budget | T-M4.3-3 | T-M4.3-4 |
| R6 lock tolerance above ceiling | T-M3.1-4, T-M3.1-6 | finding to the Team Lead |
| R7 CPGA broken | T-M3.5-5 (on commit `8f657667efee`, F-0159), T-M4.10-9, T-M4.9-11 (branch-tip recheck), T-M4.9-3, T-M4.9-4 | fix before the pull request; one notice (T-M4.12-13) |
| R8 split breaks a caller | T-M3.5-4 to T-M3.5-6 | T-M3.5-8 |
| R9 no judged headline | T-M3.3-17, T-M3.3-21 | T-M3.3-18, T-M3.3-19 |
| R10 timing noise too large for 1.1x or 5% | T-M3.3-17 (A/A paired run), T-M3.3-21, T-M3.3-25 (WT-AA, v5) | **Occurred:** F-0157, F-0177, F-0180. Response: judging on M ± 2 × SE over k series of fresh worker pairs (v5.1), at least 3 series where a threshold is judged (F-0181); σ_b and series counts from CALC-011 v2 and the σ_c test of CALC-011 v3 (T-M3.3-22, T-M3.3-25, T-M3.3-23), set in spec v6 (T-M3.3-18); T-M3.6-5 states the smallest cost it can resolve; T-M3.6-6; F-0179 (answered in v6) for configurations CALC-011 did not measure |
| R11 batch dependence grows or flips ranks | T-M3.2-8, T-M3.3-20, T-M3.6-4, T-M4.6-18, T-M4.11-18 | **Measured:** v0 exceeds B-8.2 on power-shape outputs (560, 764), with no rank flips: F-0144, with Pete as Decision 2. A candidate failing R2 is not admissible (T-M3.3-12); M3.6 is the fix. **(v6.2) Decision #16: option C;** the manual documents the effect (T-M4.8-11, T-M4.8-7) |
| R12 a late step delays the final version | T-M3-1 (M4 path), T-M4.11-19 (superseded) | **(v6.2) Closed by decision #16:** per-loading convergence is not built, so there is nothing to drop and no drop point (6.13). M4.6 was skipped, so no class S solver can slip either |

## 3. Parallel groups and timing windows

Groups run in the order listed. A group starts when the dependencies of its tasks are met. A task marked — may run in any group. When a T window opens, everyone stops running code on the measuring machine until it closes.

**The M3.3 timing session (v5.1, D-0011).** WT-2 and WT-P run back to back and start now. WT-3 and WT-4 follow later, with other work between them. From spec v6 (11.1 rules 2c and 5, 11.7; F-0189, closed), "the same session" means the same timing window for each compared pair of versions, so each comparison stays inside one window:
- **WT-2 is one window** (no longer split). It holds the three admissible candidates C1, C1b and C4. Their series are interleaved: series 1 of each candidate, then series 2 of each, and so on. Each candidate has its own v0 series in the same window (rule 2c).
- **WT-P follows straight after WT-2.** It holds every M3.6 series of 11.7, and each pair that 11.7 compares runs inside it. Its item 2 series is PL on C1 only.
- **Only — tasks run while WT-2 or WT-P is open.** Every H or L task that is not finished when WT-2 opens pauses, or does not start, until WT-P closes. This includes the D-0010 H tasks, if they are still running, and every new H or L task of D-0011 except the three that come before WT-2 (group GS).

WT-AA (v5) was a window of its own before T-M3.3-18, and is not part of that session.

**D-0012 order (v5.2; F-0225 ruling).** WT-PC, WT-2 and WT-P are one timing session, run back to back with no computation between them. I could see only my own group letter (C), so I give the order by dependency:
1. **At once (—):** T-M2.3-16 (this revision, group C), T-M3.3-39 (spec v6.2), T-M2.3-17 (review of v5.2, after T-M2.3-16), and the Team Lead's answer to F-0239.
2. **Light compute before WT-PC (GS-lean; L):** T-M3.3-35 (lean exports), then T-M3.3-36's identity part, then T-M3.3-37 (QA review). T-M3.3-32 (CALC-011 v3.1, L) may run alongside them. Tasks in this step may run in parallel with each other and with the GS tasks of v5.1 (T-M3.3-30, T-M3.3-31). None runs while a window is open.
3. **Heavy compute (H), only if it ends before WT-PC opens:** T-M3.3-36's full recheck of any lean export that is not bit-identical. Otherwise it waits until WT-P closes (G2). WT-PC does not wait for it.
4. **WT-PC (T):** T-M3.3-38, the pre-check. It opens when steps 2 and F-0239 items 1 and 2 are done, and when T-M3.3-9 and T-M3.6-3 (H, D-0010) have returned, so that the machine is free.
5. **On a pass, straight on:** WT-2 (T-M3.3-10), then WT-P (T-M3.6-5). **On a fail:** the session stops, nothing else is timed, and the Team Lead decides (T-M3.3-40).
6. **After WT-P (G2 onward):** as in v5.1, plus any full recheck left from step 3, then T-M3-12.

**D-0013 order (v5.3).** I could not see the D-0013 group letters other than A (mine), so I give the order by dependency:
1. **At once (—):** T-M2.3-18 (this revision, group A), my F-0239 confirmation (done), T-M2.3-19, and the Team Lead's answer to F-0244 item 1. That answer is needed before the pre-check is read, not before it runs.
2. **WT-PC (WT-pre; T):** T-M3.3-38, as in the D-0012 order above.
3. **One Engineer run, straight on after a passed pre-check:** WT-AA2 (T-M3.3-41), then WT-2 (T-M3.3-10, lean C4 only), then WT-P (T-M3.6-5). Each window is reduced as the D-0013 Engineer group A task sets it. Only — tasks run alongside, and no computation runs between the windows. **On a fail:** none of the three opens until T-M3.3-40 decides. T-M3.3-40 also says whether WT-AA2, which times v0 only, still runs.
4. **After WT-P:** as in the D-0012 order. T-M3.3-34 is superseded and drops out of G2.


| Group | Kind | Tasks (machine mark) |
|---|---|---|
| G0 (done or returned) | as dispatched | T-M2.7-1, T-M2.3-4, T-M2.7-3, T-M2.6-1, T-M2.6-2, T-M2.8-1, T-M2.3-7, T-M2.3-8, T-M2.6-3, T-M2.8-6, T-M2.8-9. From D-0008: T-M3.1-1 to T-M3.1-7, T-M3.2-1 to T-M3.2-4, T-M3.2-8, T-M3.3-1, T-M3.3-2, T-M3.3-17 (WT-C), T-M3.4-1, T-M3.5-1 to T-M3.5-5, T-M2.6-5 (WT-1), T-M2.6-9, T-M2.6-10 (WT-1a). From D-0009 (v5): T-M2.3-9, T-M2.6-11, T-M2.8-4, T-M3.1-9 to T-M3.1-11, T-M3.3-3 to T-M3.3-8, T-M3.3-21 (WT-Q), T-M3.3-22, T-M3.4-2, T-M3.6-2. Done by the Team Lead (v5): T-M2.3-10, T-M2.6-6, T-M2.6-7, T-M2.8-8, T-M3.1-8, T-M3.1-12. From D-0010 (v5.1): T-M2.3-11, T-M2.3-12 (Team Lead), T-M2.3-13, T-M2.8-12, T-M3.1-14, T-M3-7, T-M3.2-12, T-M3.3-18, T-M3.3-20, T-M3.3-23, T-M3.3-25 (WT-AA), T-M3.3-26, T-M3.6-4 |
| D-0008 (still dispatched) | as D-0008 sets it | —: T-M2.7-2 |
| D-0009 (dispatched; my inputs do not show them returned) | groups as D-0009 sets them, never inside a window | **Group B (H):** T-M3.2-6, T-M3.2-9, T-M3.4-6. **Group E (—):** T-M3.5-10. **Other.** L: T-M3.5-6 (test reruns). —: T-M2.8-11, T-M3.5-6 (reading), T-M3.5-9 |
| D-0010 (dispatched; my inputs do not show them returned) | H, never inside a window | T-M3.3-9 (H); T-M3.4-4 (H); T-M3.6-3 (H), after T-M3.3-9 returns. T-M3.3-10 waits for T-M3.3-9 and T-M3.6-3. T-M3.4-4 pauses while WT-2 or WT-P is open |
| D-0011 group A | no compute | —: T-M2.3-14 (done) |
| D-0012 group C | no compute | —: T-M2.3-16 (done): F-0204 and F-0212 confirmations, version 5.2 |
| D-0013 group A | no compute | —: T-M2.3-18 (this run): F-0239 confirmation, this version |
| G1 | shared, no timing | —: T-M2.3-2, T-M2.3-15, T-M2.4-2, T-M2.4-3, T-M2.7-6, T-M2.8-10, T-M2.8-13, T-M2-4, T-M3.1-13, T-M3.1-15 (reading), T-M3.2-7, T-M3.3-24, T-M3.3-27, T-M3.3-28, T-M3.3-33, T-M3.6-1, T-M3-8, T-M3-11 (rows whose fix is in). L: T-M2.8-5 (CALC-001 relabel; any time before M4.2). H: T-M3.2-10. Its L and H tasks run only outside WT-2 and WT-P |
| GS-lean (v5.2, D-0012; before WT-PC) | light compute, no timing | L: T-M3.3-35 (lean exports), then T-M3.3-36 (identity checks, L part), then T-M3.3-37 (QA review). T-M3.3-36's H part (full recheck of any export that is not bit-identical) runs here only if it ends before WT-PC opens; otherwise in G2. —: T-M3.3-39 (spec v6.2), T-M2.3-17 |
| GS (before WT-2; v5.1) | light compute, no timing | L: T-M3.3-30 (worker change), then T-M3.3-31 (QA review); T-M3.3-32 (CALC-011 note, F-0190). All three end before WT-2 opens. If T-M3.3-32 is not finished by then, it pauses until WT-P closes |
| WT-PC (v5.2, D-0012; WT-pre in D-0012 v2) | timing window (session start) | T-M3.3-38 (T): the pre-check. Alongside it, only — tasks. Passed: the D-0013 Engineer run (WT-AA2, WT-2, WT-P) starts straight after. Failed: the session stops, and T-M3.3-40 (—) decides |
| WT-AA2 (v5.3, D-0013) | timing window (first of the D-0013 Engineer run) | T-M3.3-41 (T): the reduced A/A run on v0. Alongside it, only — tasks |
| WT-2 | timing window, one (straight after WT-AA2; v5.3) | T-M3.3-10 (T). (v5.3) Lean C4 only, with its own v0 series, reduced as the D-0013 Engineer group A task sets it. Alongside it, only — tasks |
| WT-P | timing window (straight after WT-2) | T-M3.6-5 (T), reduced as the D-0013 Engineer group A task sets it; no 11.7 item 2 series (v5.3). Alongside it, only — tasks |
| G2 (after WT-P; v5.1) | shared, no timing | H (v5.2): T-M3.3-36's full recheck, if it did not end before WT-PC. H: T-M3.2-11, T-M3.2-13, T-M3.2-14 (CALC-012 v3), T-M3.2-15 (after T-M3.2-14), T-M3.4-4 (dispatched; resumes), T-M3.4-7 (CALC-008 labels). L then H: T-M3-9 (F-0195). —: T-M3-10 (briefing prep), T-M3.4-3, T-M3.4-5, T-M3-11 (remaining rows), T-M3-12 (D-0012 rows) |
| G3 | shared, no timing | L: T-M3.3-11, T-M3.6-9 (v5.1: neither waits for Decision 3). —: T-M3.5-7, T-M3.5-8, T-M3-6 |
| G4 | shared, no timing | L: T-M3.6-7. —: T-M3.3-19, T-M3.3-29, T-M3.6-6, T-M3.3-12 (v5.3: no longer waits for Decision 1) |
| WT-3 | timing window (v5.3: does not open if v0 stays) | T-M3.3-13 (T; about 44 minutes for the long-run cell, information only (F-0199 option 2), plus about 5 minutes of default-thread runs) |
| G5 | no compute | T-M3.3-14 (—) |
| WT-4 | timing window | T-M3.3-15 (T, includes the M3.6 section) |
| G6 | no compute | T-M3.3-16 (v5.3: no longer waits), T-M3.6-8 (v5.3: waits for F-0240 only), T-M3.6-V, T-M3.6-10, T-M3-1 to T-M3-3, T-M3-13 (milestones.md v5; the Team Lead does it together with T-M3-1) (—) |
| any | no compute, on Pete's answer | T-M2.8-7 (F-0135), T-M3-4 (Decision 1; triggered in v5.3), T-M3-5 (Decision 2), T-M3-14 (F-0240; v5.3) |

A group's H and L tasks may start before WT-2 opens only if they will finish before it opens. Because the session starts now, I planned them after WT-P.

M3.5 runs outside windows only (milestones.md: "light compute, not alongside a timing run").

**M4 windows and streams (v6, D-0014; v6.1, D-0015; v6.2, D-0016).** Section 6.13 holds them in full. In short:
- **Streams:** M4.1, then M4.10, alone. After T-M4.10-14, M4.4, M4.3 and M4.2 run in parallel (L and H), with M4.7 and M4.8 (—, short L tasks) running from the gate onward. Then M4.5 and M4.12, one at a time ((v6.2) M4.11 is not run, decision #16). M4.9 comes last.
- **Windows, one at a time and in this order (v6.2):** WT-a0 (T-M4.1-3), WT-a (T-M4.1-8), WT-s (T-M4.10-10), WT-b (T-M4.3-3), WT-d (T-M4.4-8), WT-g (T-M4.9-5), WT-h (T-M4.9-6). There is no window in M5.
- **Standing pre-check (v6.1; v6.2):** before each judged window (WT-b, WT-d, WT-h), in its own short window straight before it. Its content is in the general rules of section 6.
- **Dropped:** WT-c (folded into WT-d), WT-e and WT-f (M4.6 skipped), WT-z and WT-z2 (C1, v6.1), and (v6.2) WT-m and WT-n with their pre-checks (decision #16).
- **During any M4 window:** H and L work pauses.
- **Series counts in M4 (F-0179; v5):** unchanged. Every judged M4 timing runs the k and n_s of 11.1 rule 2b, with at least 3 series wherever a threshold is judged (F-0181). T-M4.3-2 computes the CALC-004 counts before WT-b.

## 4. M2: open work

### M2.3: plan

**T-M2.3-1: Write the task plan (version 1)**
- Status: **done** (D-0006).

**T-M2.3-2: Align the check-in plan with the tasks and decision #12**
- Role: Customer Liaison · Size: S · Machine: — · Group: G1
- Inputs: `02-plan/checkins.md` (I did not read it), this file, `02-plan/milestones.md` v4
- Output: `02-plan/checkins.md` (revised)
- Depends on: T-M2.3-10 (v4: was T-M2.3-8)
- Done when: `checkins.md` has:
  - the M3 gate (T-M3-3);
  - **one** check-in before the pull request (T-M4.12-12), with every step summary (T-M4.5-10, T-M4.6-12 if class S, T-M4.11-12 if adopted) and the CALC-014 summary;
  - the M5, M6 and M7 gates;
  - **one** notice to the GA developers and the CPGA thread, before the pull request (T-M4.12-13), carrying the 5.8 requests;
  - no check-in or notice for an internal step;
  - the route by which Pete's answers reach the Team Lead: F-0135, and Decisions 1 to 3 of D-0009 (v4; v5.1: Decision 3 withdrawn in D-0011, and any case re-posed under T-M3-6).

**T-M2.3-3: Review and accept the task plan (version 1)**
- Status: **done** (D-0007).

**T-M2.3-4: Revise the task plan to version 2**
- Status: **done** (D-0007).

**T-M2.3-5: Review and accept the task plan (version 2)**
- Role: Team Lead · Machine: — · Group: G0
- Status: **done** (D-0008). F-0132 to F-0134 triaged and answered.

**T-M2.3-6: Confirm F-0110, F-0111 and F-0113 (finder)**
- Status: **done** (D-0007). All three are closed.

**T-M2.3-7: Revise the task plan to version 3**
- Role: Planner · Size: M · Machine: — · Group: G0 (D-0008 group D)
- Inputs: brief v5, `01-spec/behaviour.md` v4, `01-spec/technical.md` v4, `02-plan/milestones.md` v3, `02-plan/team.md`, this file v2, F-0132 to F-0134
- Output: this file (v3); Resolution entries in F-0132 to F-0134; findings F-0147 to F-0149
- Depends on: T-M2.8-1
- Done when:
  - every open minor milestone of milestones.md v3, including M2.8, M3.6 and M4.12, has tasks with inputs, output, done-when, depends-on and a machine or window mark;
  - no task depends on an undecided customer option;
  - the D-0008 tasks are marked dispatched;
  - F-0132 to F-0134 each carry my confirmation.
- Status: **done** by this version.

**T-M2.3-8: Review and accept the task plan (version 3)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0147 to F-0149
- Output:
  - a decision on PLAN-TASKS-001 v3;
  - triage of F-0147 to F-0149, including the step order (F-0147, with T-M2.8-8);
  - M2.3 marked done in `02-plan/milestones.md`, once the check-in plan is revised (T-M2.3-2).
- Depends on: T-M2.3-7
- Done when: the plan is approved or returned with notes, and F-0147 to F-0149 are triaged.
- Status: **done** (D-0009). F-0147 ruled, F-0148 and F-0149 confirmed; the M2.3 mark moves to T-M2.3-10.

**T-M2.3-9: Revise the task plan to version 4 (new)**
- Role: Planner · Size: M · Machine: — · Group: D-0009 group D
- Inputs: brief v5, `01-spec/behaviour.md` v4, `01-spec/technical.md` v5, `02-plan/milestones.md` v4, `02-plan/team.md`, this file v3, F-0142, F-0143, F-0144, F-0147, F-0148, F-0149, F-0157, F-0159
- Output: this file (v4); confirmations in F-0147 to F-0149; Resolution in F-0159 (fixed-pending-confirmation); finding F-0179
- Depends on: T-M2.3-8, T-M2.8-9
- Done when:
  - every task added or changed by D-0009 has inputs, output, done-when, depends-on and a machine or window mark;
  - only the tasks the Team Lead named carry a **Waits for** mark;
  - F-0147 to F-0149 carry my confirmation;
  - F-0159 is fixed.
- Status: **done** by this version.

**T-M2.3-10: Review and accept the task plan (version 4) (new)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0159, F-0179
- Output:
  - a decision on PLAN-TASKS-001 v4;
  - triage of F-0179;
  - M2.3 marked done in `02-plan/milestones.md`, once the check-in plan is revised (T-M2.3-2).
- Depends on: T-M2.3-9
- Done when: the plan is approved or returned with notes, F-0179 is triaged, and the extra dependency of T-M3.3-18 on T-M3.3-23 is accepted or removed.
- Status: **done** (D-0010). v4 approved with notes; F-0179 ruled (option 1 with a floor of 3 series); the extra dependency accepted.

**T-M2.3-11: Revise the task plan to version 5 (new)**
- Role: Planner · Size: M · Machine: — · Group: D-0010 group A
- Inputs: this file v4, `02-plan/milestones.md` v4, `02-plan/team.md`, `01-spec/technical.md` v5.1, F-0166, F-0179, F-0180, F-0181, the D-0010 assignment (items 1 to 8). F-0173 and F-0175 were withheld from my role. The D-0010 notes sections 2 to 4 were not in my run folder.
- Output: this file (v5) with a change summary; finding F-0189
- Depends on: T-M2.3-10
- Done when:
  - every task added or changed by D-0010 has inputs, output, done-when, depends-on and a machine or window mark;
  - WT-AA runs alone;
  - only the tasks of D-0010 item 7 wait for Decision 3;
  - only the start of T-M3.3-10, plus T-M3.3-12 and T-M3.3-16, wait for Decision 1.
- Status: **done** by this version.

**T-M2.3-12: Review and accept the task plan (version 5) (new)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0189, the D-0010 notes sections 2 to 4
- Output: a decision on PLAN-TASKS-001 v5; triage of F-0189
- Depends on: T-M2.3-11
- Done when:
  - the plan is approved or returned with notes;
  - F-0189 is triaged;
  - the six tasks that cite inputs I could not read are checked against the D-0010 notes: T-M3.3-25, T-M3.3-26, T-M3.1-14, T-M3-7, T-M4.10-6 and T-M2.8-12.
- Status: **done** (D-0011). v5 approved with notes (items 1 to 8 of D-0011); F-0189 triaged (v6's reading accepted); the six tasks accepted as they are.

**T-M2.3-13: Confirm F-0179 (finder) (new)**
- Role: Planner · Size: S · Machine: — · Group: G2
- Inputs: `findings/F-0179.md`, SPEC-TECH-001 v6 (11.1 rule 2b, 11.6.1), this file (T-M4.3-2, T-M3.6-5, section 3)
- Output: status in F-0179; the next plan version, if the v6 wording needs a task change
- Depends on: T-M3.3-18
- Done when: F-0179 is closed, or reopened with a reason. To close it, every judged configuration that F-0179 lists must have a stated rule for k and n_s in v6.
- Note (D-0010, after spec v6): F-0179 is closed. Spec v6 changes T-M4.3-2's inputs: 11.2 also asks it to compute the CALC-004 time against the 20-minute notebook budget (the Team Lead decides if it is over), and the between-series term is the pooled σ_p = 0.0372 with σ_c = 0 (11.6.1 (7)), not "the pooled σ_b"; the optional long-run cell of 11.3 also takes the F-0179 rule (F-0199).
- Status: **done** (F-0179 closed, as the note says). (v5.1) Under F-0199 option 2 the long-run cell runs one series per configuration for information only, so the F-0179 rule no longer applies to it (T-M3.3-13).

**T-M2.3-14: Revise the task plan to version 5.1 (new; D-0011)**
- Role: Planner · Size: M · Machine: — · Group: D-0011 group A
- Inputs: this file v5, `02-plan/milestones.md` v4, `02-plan/team.md`, `01-spec/technical.md` v6, F-0189, F-0193, F-0199, the D-0011 assignment (items 1 to 8). F-0195 was withheld from my role.
- Output: this file (v5.1) with a change summary; my confirmation in F-0189; finding F-0212
- Depends on: T-M2.3-12
- Done when:
  - every change in items 2 to 7 of D-0011 is in the plan with inputs, output, done-when, depends-on and a machine or window mark;
  - WT-2 and WT-P run with only — tasks alongside;
  - F-0189 carries my confirmation or a reopening.
- Status: **done** by this version.

**T-M2.3-15: Review and accept the task plan (version 5.1) (new; D-0011)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0212
- Output: a decision on PLAN-TASKS-001 v5.1; triage of F-0212
- Depends on: T-M2.3-14
- Done when:
  - the plan is approved or returned with notes;
  - F-0212 is triaged;
  - the tasks I added beyond the D-0011 list (T-M3.3-33, T-M3.2-15, T-M3.3-34, and the F-0165 and F-0167 rows of T-M3-11) are kept or dropped;
  - my reading of "the first five" in D-0011 item 1 is confirmed or corrected;
  - the tasks that cite inputs I could not read are checked against them: T-M3.3-30, T-M3.3-31, T-M3.3-32, T-M3.2-14, T-M3.4-7, T-M3-9 and T-M3.3-33.
- Status (v5.2): F-0212 was triaged in D-0012 (option 2). My inputs do not show the approval of v5.1 itself; T-M2.3-17 covers v5.2.

**T-M2.3-16: Revise the task plan to version 5.2; confirm F-0204 and F-0212 (finder) (new; D-0012)**
- Role: Planner · Size: S · Machine: — · Group: D-0012 group C (after spec v6.1 returned)
- Inputs: this file v5.1; `01-spec/technical.md` v6.1; `02-plan/milestones.md` (v4, with the D-0012 section 5 note); `findings/F-0204.md`, `F-0212.md`, `F-0225.md`; the D-0012 assignment text. The D-0012 assignment list was not among my inputs.
- Output: this file (v5.2) with a change summary; my confirmations in F-0204 and F-0212; finding F-0239
- Depends on: T-M3.3-33 (spec v6.1)
- Done when:
  - F-0204 and F-0212 each carry my confirmation or a reopening;
  - every D-0012 task is in the plan with inputs, output, done-when, depends-on and a machine or window mark;
  - WT-2 opens only on a passed pre-check, and WT-PC, WT-2 and WT-P run with only — tasks alongside.
- Status: **done** by this version (F-0204 and F-0212 closed).

**T-M2.3-17: Review and accept the task plan (version 5.2) (new; D-0012)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0239
- Output: a decision on PLAN-TASKS-001 v5.2; triage of F-0239
- Depends on: T-M2.3-16
- Done when:
  - the plan is approved or returned with notes;
  - F-0239 is triaged; items 1 and 2 before T-M3.3-38 starts;
  - the tasks I added beyond the D-0012 text (T-M3.3-40, T-M3-12, T-M3-13) are kept or dropped;
  - my readings of "CALC-011 v3.1" (T-M3.3-32) and "spec v6.2" (T-M3.3-39) are checked against the D-0012 assignment list.
- Status (v5.3): F-0239 was triaged and answered in D-0012 v2, and my readings were confirmed (F-0239 item 4). My inputs do not show the approval of v5.2 itself; T-M2.3-19 covers v5.3.

**T-M2.3-18: Revise the task plan to version 5.3; confirm F-0239 (finder) (new; D-0013)**
- Role: Planner · Size: S · Machine: — · Group: D-0013 group A
- Inputs: this file v5.2; `findings/F-0239.md` (with the Team Lead's D-0012 v2 answer); `findings/F-0240.md`; `log/decisions.md` (row 14); the D-0013 Planner assignment text. The D-0012 v2 WT-pre text and the D-0013 assignment list were not among my inputs.
- Output: this file (v5.3) with a change summary; my confirmation in F-0239; finding F-0244
- Depends on: T-M2.3-16; decision #14
- Done when:
  - F-0239 carries my confirmation or a reopening;
  - every change of the D-0013 Planner item is in the plan with a machine or window mark.
- Status: **done** by this version (F-0239 closed).

**T-M2.3-19: Review and accept the task plan (version 5.3) (new; D-0013)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0244, the D-0013 assignment list
- Output: a decision on PLAN-TASKS-001 v5.3; triage of F-0244
- Depends on: T-M2.3-18
- Done when:
  - the plan is approved or returned with notes;
  - F-0244 is triaged. Item 1 must be answered before the T-M3.3-38 result is read;
  - T-M3.3-41, T-M3.3-10 and T-M3.6-5 are checked against the D-0013 Engineer group A task;
  - the changes I made without a text are kept or reversed: T-M3.3-34 superseded, no 11.7 item 2 series, C1 and C1b verdicts kept for the record, and T-M3-14 added.

**T-M2.3-20: Refine the M4 tasks to version 6; confirm F-0244 (finder) (new; D-0014)**
- Role: Planner · Size: M · Machine: — · Group: D-0014 group A
- Inputs: this file v5.3; `02-plan/milestones.md` v5; `02-plan/team.md`; `01-spec/technical.md` v6.3; `findings/F-0244.md` (with the D-0013 v2 ruling); the D-0014 Planner assignment text. The D-0014 assignment list and notes section 2 were not among my inputs.
- Output: this file (v6) with a change summary; my confirmation in F-0244; finding F-0251
- Depends on: T-M3-1, T-M3-13 (milestones.md v5)
- Done when:
  - every M4 task on the chosen path has inputs, output, done-when, depends-on, size and a machine or window mark;
  - the critical path is stated in hours against the 2 December window, with the R12 drop point;
  - F-0244 carries my confirmation.
- Status: **done** by this version (F-0244 closed). This task is T-M3-2.

**T-M2.3-21: Review and accept the task plan (version 6) (new; D-0014)**
- Role: Team Lead · Size: S · Machine: — · Group: any, before T-M4.1-1
- Inputs: this file; F-0251; the D-0014 assignment list and notes section 2
- Output: a decision on PLAN-TASKS-001 v6; triage of F-0251
- Depends on: T-M2.3-20
- Done when:
  - the plan is approved or returned with notes;
  - F-0251 is triaged. Item 1 (schedule and R12) is answered before T-M4.11-1; item 2 (the pre-check) before WT-b opens;
  - the changes I made beyond the D-0014 text are kept or reversed: WT-c folded into WT-d, WT-z2 moved to T-M5-4, the reading of "judged window", and the six pre-check tasks;
  - the options P1 to P4 and C1 to C3 of 6.13 are taken or declined.
- Status (v6.1): **done** (D-0015). F-0251 is ruled: P1 to P4 and C1 to C3 taken, the WT-c fold kept, WT-z2 dropped with C1, my reading of "judged window" kept minus WT-z, and the pre-check defined. Version 6.1 carries the ruling (T-M2.3-22).

**T-M2.3-22: Apply the F-0251 ruling: version 6.1; confirm F-0251 (finder) (new; D-0015)**
- Role: Planner · Size: M · Machine: — · Group: D-0015 group A
- Inputs: this file v6; `02-plan/milestones.md` v5; `02-plan/team.md`; `findings/F-0251.md` (with the Team Lead's D-0015 ruling); `01-spec/technical.md` v7; the D-0015 Planner assignment text
- Output: this file (v6.1) with a change summary; my confirmation in F-0251; finding F-0256
- Depends on: T-M2.3-21
- Done when: 6.13 gives the rescaled path with and without per-loading convergence from 23:30 UTC, and the two drop-point clock times; F-0251 is closed or reopened.
- Status: **done** by this version (F-0251 closed).

**T-M2.3-23: Review and accept the task plan (version 6.1) (new; D-0015)**
- Role: Team Lead · Size: S · Machine: — · Group: any, before D-0016 (the M4 start)
- Inputs: this file; F-0256
- Output: a decision on PLAN-TASKS-001 v6.1; triage of F-0256
- Depends on: T-M2.3-22
- Done when:
  - the plan is approved or returned with notes;
  - the cycle count of 6.13 is accepted, or rescaled where it differs from the Team Lead's own;
  - F-0256 is triaged. Item 1 (the second drop point) is answered before T-M4.11-1.
- Status (v6.2): **done** (D-0016). F-0256 is triaged as moot under decision #16, for me to close. My cycle count stands (F-0256 item 2, option (a)).

**T-M2.3-24: Apply decision #16 and F-0255: version 6.2; close F-0256 (finder) (new; D-0016)**
- Role: Planner · Size: M · Machine: — · Group: D-0016 group A
- Inputs: this file v6.1; `02-plan/milestones.md` v5; `findings/F-0255.md` and `findings/F-0256.md` (with the D-0016 triage); `01-spec/technical.md` v7.1; the D-0016 Planner assignment text. `log/decisions.md` row 16 was not among my inputs.
- Output: this file (v6.2) with a change summary; my closure of F-0256; finding F-0263
- Depends on: T-M2.3-23
- Done when: 6.13 is the option C plan clocked from T0 = 23:15 UTC; M4.11, WT-m and WT-n are superseded; the CALC-009 counts and the batch-dependence wording task are in; F-0256 is closed.
- Status: **done** by this version (F-0256 closed).

**T-M2.3-25: Review and accept the task plan (version 6.2) (new; D-0016)**
- Role: Team Lead · Size: S · Machine: — · Group: any, during K1
- Inputs: this file; F-0263
- Output: a decision on PLAN-TASKS-001 v6.2; triage of F-0263
- Depends on: T-M2.3-24
- Done when:
  - the plan is approved or returned with notes;
  - my choices beyond the D-0016 text are kept or reversed: T-M4.8-7 waits for T-M4.12-7; T-M4.5-8 recounts one entry point; T-M4.12-8 depends on T-M4.5-7; T-M5-4 is superseded;
  - F-0263 is triaged.

**T-M2.3-26: Plan v6.3 and milestones.md v6 for decision #18 (D-0034 P0)**
- Role: Planner · Size: S · Machine: — · Group: D-0034 P0
- Inputs: this file v6.2; `02-plan/milestones.md` v5; `log/decisions.md` (row 18); the D-0034 dispatch
- Output: this file (v6.3); `02-plan/milestones.md` v6; finding F-0383
- Depends on: none (dispatched in D-0034)
- Done when: the D-0034 task blocks and the order of the notes, section 4, are in; M4.12, M4.8 and M4.9 are marked reopened under decision #18; the D-0033 T-M7-2 task is marked held.
- Status: **done** (v6.3).

**T-M2.3-27: Plan v6.4 for D-0035 and the F-0383 ids; close F-0383 (finder)**
- Role: Planner · Size: S · Machine: — · Group: D-0035 P1a
- Inputs: this file v6.3; `findings/F-0383.md` (ruling); `log/dispatch/D-0035.md`; `log/decisions.md` rows 19 and 20
- Output: this file (v6.4); F-0383 closed
- Depends on: none (dispatched in D-0035)
- Done when: written; F-0383 closed.
- Status: **done** (v6.4).

**T-M2.3-28: Plan v6.5 for D-0036 and F-0387 (b)**
- Role: Planner · Size: S · Machine: — · Group: D-0036 P2a
- Inputs: this file v6.4; `findings/F-0387.md`; `log/dispatch/D-0036.md`
- Output: this file (v6.5)
- Depends on: none (dispatched in D-0036)
- Done when: F-0387 (b) is fixed, and D-0036's ids, order and time are in.
- Status: **done** by this version.

### M2.4: research and cost profile

**T-M2.4-1: Finish CALC-002**
- Status: **done** (D-0004; CALC-002 v2 in review). It stays the v0 record and is not reopened (F-0133).

**T-M2.4-2: Confirm that QA's check of RES-LIT-002 v2 is on record**
- Role: QA Reviewer · Size: S · Machine: — · Group: G1
- Inputs: `research/literature-addendum-01.md` (RES-LIT-002 v2), `reviews/QA-CIT-003.md`
- Output: a note in `reviews/QA-CIT-003.md`, or a new check if none exists
- Depends on: none
- Done when: a QA record shows that every cited claim of RES-LIT-002 v2 was checked. If the record exists, the task closes at once.

**T-M2.4-3: Accept CALC-002 and close M2.4**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: CALC-002 v2, the T-M2.4-2 record, SPEC-TECH-001 v4 11.1, 11.6
- Output: M2.4 marked done in `02-plan/milestones.md`
- Depends on: T-M2.4-2, T-M2.7-6
- Done when: M2.4 meets its acceptance criteria, and CALC-002 is recorded as a v0-only record (11.1 rule 9).

### M2.5: spec confirmations

**T-M2.5-1**
- Status: **superseded** by T-M2.7-2 (v2). M2.5 closes with M2.7 (T-M2.7-6).

### M2.6: research numbers reproduce

**T-M2.6-1: Build CALC-005, the research addendum checks**
- Role: Test Engineer · Machine: H, with T timed cells · Group: G0
- Status: **returned** (D-0006 group B). The timed cells ran alone (F-0134 answer: 07:20:25 to 07:20:34, load average 0.35). Its findings F-0100 to F-0102 are being fixed (T-M2.6-9).

**T-M2.6-2: Add the BM-07-2D values to CALC-001 (F-0020)**
- Status: **done**. CALC-001 v2 reproduces 137 of 137 checks (SPEC-TECH-001 v4 6.1).

**T-M2.6-3: Confirm F-0040 (finder)**
- Role: Researcher · Size: S · Machine: — · Group: G1
- Inputs: CALC-005 (the version from T-M2.6-10), `findings/F-0040.md`, `research/literature-addendum-01.md`
- Output: status in `findings/F-0040.md`
- Depends on: T-M2.6-10
- Done when: the Researcher records one of two things for each RES-LIT-002 number: it is reproduced in CALC-005, or its finding is open with a stated next step.
- Status: **done** (D-0009). F-0040 is closed (milestones.md v4; SPEC-TECH-001 v5 section 14).

**T-M2.6-4: Confirm F-0020 (finder)**
- Role: Architect · Machine: —
- Status: **done**. SPEC-TECH-001 v4 section 14 records F-0020 as confirmed and closed. T-M2.8-8 checks the finding file.

**T-M2.6-5: Rerun CALC-005**
- Role: QA Reviewer · Size: M · Machine: T · Group: **WT-1** (as D-0008 sets it)
- Inputs: CALC-005 (the version from T-M2.6-10)
- Output: a QA rerun record (C0 type `review`) naming CALC-005 and its version
- Depends on: T-M2.6-10
- Done when:
  - a clean-kernel rerun, alone on the machine, gives the same numbers to the precision the notebook states;
  - the solver-sketch ratios agree within the spread the notebook reports;
  - every Conclusion still follows from the numbers;
  - any difference is raised as a finding.
- Status: **returned** (D-0008). CALC-005 v2 reproduced in WT-1 (milestones.md v4).

**T-M2.6-6: Fix any new CALC-005 finding, then have its finder confirm it (contingent)**
- Role: Test Engineer (fix). The finder confirms: the Researcher for findings from T-M2.6-3, the QA Reviewer for findings from T-M2.6-5. · Size: S each · Machine: L · Group: G1
- Inputs: findings raised by T-M2.6-3 or T-M2.6-5
- Output: CALC-005 (new version); the finder's status in each finding
- Depends on: T-M2.6-3, T-M2.6-5
- Done when: every new finding against CALC-005 is closed by its finder. If there are none, this task closes at once. A fix that touches the timed cells reruns them in a timing window of their own.
- Status: **done** (M2.6 accepted, D-0010).

**T-M2.6-7: Accept M2.6**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: the T-M2.6-3, T-M2.6-5, T-M2.6-6, T-M2.6-10 and T-M2.6-11 records
- Output: M2.6 marked done; a record that the hot worth 0.22 (B-7.5) and the CPR numbers (B-11.6) are final
- Depends on: T-M2.6-3, T-M2.6-5, T-M2.6-6, T-M2.6-10, T-M2.6-11
- Done when: M2.6 meets its acceptance criteria. It gates M4.2 (the V-05 judgement) and M4.5. F-0146 is deferred to the backlog as polish (D-0009) and does not hold M2.6.
- Status: **done** (D-0010, milestones.md: M2.6 accepted; F-0101 and F-0145 closed).

**T-M2.6-8: Rerun CALC-005's timed cells alone (contingent, F-0134)**
- Status: **closed, not needed** (F-0134: no overlap). Window WT-0 is removed.

**T-M2.6-9: Fix F-0100 to F-0102 (new)**
- Role: Researcher · Size: S · Machine: — · Group: D-0008
- Inputs: `findings/F-0100.md` to `F-0102.md` (I did not read them), `research/literature-addendum-01.md`
- Output: the fixes those findings ask for; Resolution entries in F-0100 to F-0102
- Depends on: T-M2.6-1
- Done when: each finding is `fixed-pending-confirmation` with its fix stated.
- Status: **returned** (D-0008). F-0101 was reopened at T-M2.6-10 and goes on in T-M2.6-11.

**T-M2.6-10: Confirming rerun of CALC-005 for F-0100 to F-0102 (finder; new)**
- Role: Test Engineer · Size: S · Machine: T · Group: **WT-1a** (as D-0008 sets it)
- Inputs: CALC-005, the T-M2.6-9 fixes
- Output: CALC-005 (new version); status in F-0100 to F-0102
- Depends on: T-M2.6-9
- Done when: the notebook done-when of 2.2 holds, the timed cells ran alone with load averages recorded, and each finding is closed or reopened with a reason.
- Status: **returned** (D-0008): CALC-005 v2; F-0101 reopened.

**T-M2.6-11: RES-LIT-002 v4 for F-0101 (reopened) and F-0145; finder confirmations (new)**
- Role: Researcher (fix); the finder of each finding (confirms) · Size: S · Machine: — · Group: D-0009
- Inputs: `findings/F-0101.md`, `findings/F-0145.md` (I did not read either), `research/literature-addendum-01.md`, CALC-005 v2
- Output: `research/literature-addendum-01.md` (RES-LIT-002 v4); status in F-0101 and F-0145
- Depends on: T-M2.6-10
- Done when: RES-LIT-002 v4 carries each fix, and each finding is closed by its finder or reopened with a reason. If a confirmation needs a CALC-005 rerun with timed cells, it gets a timing window of its own.
- Status: **done** (D-0010, milestones.md: F-0101 and F-0145 closed).

### M2.7: spec v3

**T-M2.7-1: Write spec v3 and RCR-001**
- Status: **returned** (D-0007).

**T-M2.7-2: Confirm F-0060 and F-0120 (finder)**
- Role: Engineer · Size: S · Machine: — · Group: D-0008
- Inputs: `findings/F-0060.md`, `findings/F-0120.md`, `01-spec/technical.md` (11.1 to 11.3, 11.6), RCR-001
- Output: status `closed` (or reopened with a reason) in both findings
- Depends on: T-M2.7-1
- Done when: both findings carry the Engineer's confirmation.
- Status: **dispatched** (D-0008, per milestones.md v3 M2.7).

**T-M2.7-3: Confirm F-0112 (finder)**
- Status: **done** (D-0007, closed).

**T-M2.7-4: Decide on F-0128 and triage F-0127**
- Status: **done**. F-0128 option 1 (closed; restated in paired terms in spec v4 11.3). F-0127 option 1, as CALC-011 with an A/A paired run (F-0133 answer).

**T-M2.7-5: Confirm F-0128 (finder)**
- Status: **done**. SPEC-TECH-001 v4 section 14 records F-0128 as closed.

**T-M2.7-6: Accept M2.7 (and close M2.5)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: spec v3, RCR-001, the T-M2.7-2 record
- Output: M2.7 and M2.5 marked done in `02-plan/milestones.md`
- Depends on: T-M2.7-2
- Done when: the M2.7 acceptance criteria hold.

### M2.8: spec v4 for decisions #12 and #13 (new)

**T-M2.8-1: Write SPEC-BEH-001 v4 and SPEC-TECH-001 v4**
- Role: Architect · Size: L · Machine: — · Group: G0 (D-0008 group A)
- Status: **returned** (both layers v4, in review). Spec v4 also raised F-0135 (customer) and F-0136 (citation), and fixed F-0132 and F-0154.

**T-M2.8-2: Confirm F-0132 (finder)**
- Role: Planner · Size: S · Machine: — · Group: G0
- Status: **done** in this version (closed; see the F-0132 Resolution).

**T-M2.8-3: Confirm F-0133 and F-0134 (finder)**
- Role: Planner · Size: S · Machine: — · Group: G0
- Status: **done** in this version (both closed).

**T-M2.8-4: Confirm F-0154 (finder)**
- Role: Engineer · Size: S · Machine: — · Group: G1
- Inputs: `findings/F-0154.md`, `01-spec/technical.md` v4 11.2, 11.3, 11.6
- Output: status in `findings/F-0154.md`
- Depends on: T-M2.8-1
- Done when: F-0154 is closed, or reopened with a reason.
- Status: **done** (D-0010, milestones.md: F-0154 closed).

**T-M2.8-5: Fix and confirm F-0136 (CALC-001 calls the BM-07-2D check "V-07")**
- Role: Test Engineer (fix); Architect (finder, confirms) · Size: S · Machine: L · Group: G1, at any time **before M4.2** (moved in D-0009). T-M4.2-1 depends on it.
- Inputs: `findings/F-0136.md`, CALC-001 v2, SPEC-TECH-001 v4 6.4
- Output: CALC-001 (new version, label only); status in F-0136. The F-0020 triage note is the Team Lead's text, so the Architect asks the Team Lead to correct it
- Depends on: T-M2.8-1
- Done when:
  - CALC-001 names the check V-05;
  - it still passes 137 of 137 checks;
  - the notebook done-when of 2.2 holds;
  - the Architect closes F-0136.
- Status (v6.2, D-0016): **runs in K1.** The Test Engineer fixes the label, then the Architect confirms and closes F-0136. I mark this task done when F-0136 closes. T-M4.2-1 keeps the dependency.
- Status (v6.1, D-0015): **open, not done.** F-0136 is deferred. It is a citation-label slip in CALC-001 (the BM-07-2D check is called "V-07"; it should be V-05), and no value is affected. The task stays as a small L task for the Test Engineer, with the Architect confirming, at any time before M4.2. It is off the critical path; 6.13 places it in cycle K1. T-M4.2-1 keeps the dependency.

**T-M2.8-6: Close the decided customer findings (finder)**
- Role: Architect · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md` (#13), spec v4 section 14 and SPEC-BEH-001 v4 section 16
- Output: status in F-0021, F-0022, F-0023 and F-0080
- Depends on: T-M2.8-1
- Done when: each finding records Pete's option and the spec items that carry it, and is closed. If the Architect already closed them in D-0008, this task closes at once.
- Status: **done** (SPEC-TECH-001 v5 section 14: all four closed in their files).

**T-M2.8-7: Record Pete's answer to F-0135 (no task waits for it)**
- Role: Team Lead (records); Architect (writes it into the next spec version) · Size: S · Machine: — · Group: any
- Inputs: Pete's answer, through the Liaison
- Output: `log/decisions.md`; `findings/F-0135.md`; the next spec version (11.3 (b) and B-10.1 if option B)
- Depends on: Pete's answer
- Done when: the answer is recorded and the spec says whether P = 1 has a no-clear-slowdown bar. Until then, M3.3 reports both options (T-M3.3-12). If the answer arrives after T-M3.3-16, the Team Lead applies it to the selection already reported under both options.

**T-M2.8-8: Review spec v4; rule on the step order; accept M2.8**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `01-spec/behaviour.md` v4, `01-spec/technical.md` v5, F-0147, the T-M2.8-4 to T-M2.8-6 and T-M2.8-10 records
- Output: M2.8 marked done; the order of the number-moving steps recorded (spec v4's, or reverted)
- Depends on: T-M2.8-1, T-M2.8-4, T-M2.8-6, T-M2.8-9
- Done when:
  - the M2.8 acceptance criteria hold;
  - F-0132 is confirmed (done);
  - F-0020 is closed in its file;
  - the step order is settled, so milestones.md and the spec agree.
- Status: the step order part is **done** (D-0009: the v4 order stands, F-0147). Acceptance waits only for the Engineer's confirmation of F-0154 (T-M2.8-4), as milestones.md v4 says.

  Changed in v4: nothing in M3 waits for this task now. M3.5 and M3.6 waited only for the step order, which is ruled. WT-2 waits for the paired rule through T-M3.3-18 (spec v6).
- Status (v5): **done** (D-0010, milestones.md: M2.8 accepted).

**T-M2.8-9: Write SPEC-TECH-001 v5 (new)**
- Role: Architect · Size: L · Machine: — · Group: D-0009
- Status: **returned** (D-0009). It carries:
  - F-0148, F-0150, F-0152 and F-0158;
  - the F-0157 principle;
  - the D-0009 rulings on F-0156, F-0163 and F-0164;
  - the open item of Decision 3, with no option chosen.

  It raised F-0160 (customer, polish) and F-0161 (team, minor).

**T-M2.8-10: Finder confirmations of the spec v5 fixes (new)**
- Role: Engineer (F-0158, F-0163; F-0156 if the Engineer raised it, otherwise its finder); QA Reviewer (F-0164) · Size: S · Machine: — · Group: G1
- Inputs: `findings/F-0156.md`, `F-0158.md`, `F-0163.md`, `F-0164.md` (I did not read them); `01-spec/technical.md` v5 (9.3, 9.4, 11.1 rule 2, 11.2, 11.3, 11.4, 11.6)
- Output: status in each finding
- Depends on: T-M2.8-9
- Done when: each finding is closed by its finder, or reopened with a reason. F-0156 was ruled with no spec change, so its finder only checks that 11.1 rule 2 still says "on the reference side".

**T-M2.8-11: RCR-002 reading by QA (new; D-0009)**
- Role: QA Reviewer · Size: S · Machine: — · Group: D-0009
- Inputs: RCR-002 (I did not read it); `01-spec/technical.md` v5 (11.1 to 11.7, 11.6.1); F-0157; F-0164
- Output: QA's record on RCR-002, in the form D-0009 sets
- Depends on: T-M2.8-9
- Done when:
  - QA has recorded, for each cause RCR-002 names, whether spec v5 carries its corrective action, with the section;
  - any gap is a finding;
  - nothing is run.

  I did not read RCR-002 or the D-0009 group text for this task, so I planned it as a reading review. The Team Lead's dispatch sets its exact deliverable.
- Status: **dispatched** (D-0009).

**T-M2.8-12: RCR-002 addendum by QA (new; D-0010)**
- Role: QA Reviewer · Size: S · Machine: — · Group: G1
- Inputs: RCR-002 and QA's T-M2.8-11 record (I did not read either); `01-spec/technical.md` v5.1 (0.00; 11.1 rules 2 to 2c; 11.6.1); F-0177, F-0180, F-0181; the form the D-0010 notes set
- Output: an addendum to QA's RCR-002 record
- Depends on: T-M2.8-11
- Done when:
  - QA has recorded, for each cause RCR-002 names, whether spec v5.1 carries its corrective action, with the section;
  - QA has recorded whether the F-0180 and F-0181 rulings, which spec v6 will carry, change any of those answers;
  - any gap is a finding;
  - nothing is run.

  I could not read the D-0010 notes, so I planned this as a reading addendum. The dispatch sets its exact deliverable.
- Status: **returned** (D-0011 item 1).

**T-M2.8-13: RCR-002 addendum 2 and RCR-003 by QA (new; D-0011)**
- Role: QA Reviewer · Size: M · Machine: — · Group: G1
- Inputs: RCR-002 with QA's record and its first addendum (T-M2.8-11, T-M2.8-12); `01-spec/technical.md` v6 (11.1 rules 2a to 2c, 5 and 6; 11.3; 11.6.1; 11.7) and v6.1 when it exists (T-M3.3-33); the subject and form the D-0011 dispatch sets for RCR-003. I did not read RCR-002, either QA record or the D-0011 notes.
- Output: a second addendum to QA's RCR-002 record; RCR-003
- Depends on: T-M2.8-12
- Done when:
  - the second addendum records, for each cause RCR-002 names, whether spec v6 carries its corrective action, with the section;
  - RCR-003 covers what the D-0011 dispatch asks of it;
  - any gap is a finding;
  - nothing is run.

  I planned both as reading and writing, as D-0011 marks them (—). The dispatch sets the exact deliverables.

### M2 gate

**T-M2-1: Present the M2 gate to Pete and record his answers**
- Status: **done** (decisions #12 and #13).

**T-M2-2: Write Pete's answers into the spec**
- Status: **superseded** by T-M2.8-1 (spec v4) and T-M2.8-6 (closing the findings).

**T-M2-3: Re-plan the decision-marked tasks**
- Status: **done** by this version (section 2.3).

**T-M2-4: Confirm F-0125 and F-0126 (finder)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md`, spec v4 9.10
- Output: status in `findings/F-0125.md` and `findings/F-0126.md`
- Depends on: T-M2.8-1
- Done when: both findings carry Pete's answer (A) and are closed.

## 5. M3: riskiest assumptions (full detail)

**(v6, D-0014) M3 is complete, subject to Pete's gate answer** (milestones.md v5): M3.1, M3.2, M3.4 and M3.5 accepted earlier; M3.3 accepted (v0's solver stays; C4 failed the 1.3x bar); M3.6 accepted (per-loading convergence on v0's method adopted; decision #15). Where a task below still shows an earlier status, the milestone record stands for it. I did not re-mark each M3 task, because no further M3 work depends on it.

Workspace locations for M3:

- `build/prototypes/v0/`: the v0 export (M3.1, M3.2).
- `build/prototypes/regression/`: the B0 baseline, its generator and the lock prototype.
- `build/prototypes/adversarial/`: the adversarial-set generator and the stored set.
- `build/prototypes/batch/`: the CALC-012 batch set `bwr_toy_batch_set.json` (SPEC-TECH-001 6.9 item 2).
- `build/prototypes/solver/`: one export per version under test (`v0/`, each candidate, and each per-loading-convergence variant `pl-<method>/`), and the timing worker.
- `build/prototypes/split/`: the package-split prototype (M3.5).
- `build/prototypes/cpga/`: the export of the CPGA code at commit `8f657667efee` (PR 10 head; its tree equals main's B0 commit `2de313f9`), with `COMMIT.txt` (F-0159).

M4.1 copies the M3 artefacts into the repository:

| Workspace file | Repository path (M4.1) |
|---|---|
| `build/prototypes/regression/make_bwr_regression_baseline.py` | `tests/make_bwr_regression_baseline.py` |
| `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz` and `.json` | `toybwr/tests/data/` (same names) |
| `build/prototypes/regression/test_bwr_toy_regression.py` | `tests/test_bwr_toy_regression.py` |
| `build/prototypes/adversarial/make_bwr_adversarial_set.py` | `tests/make_bwr_adversarial_set.py` |
| `build/prototypes/adversarial/bwr_toy_adversarial_set.npz` | `toybwr/tests/data/bwr_toy_adversarial_set.npz` |
| `build/prototypes/batch/bwr_toy_batch_set.json` | `toybwr/tests/data/bwr_toy_batch_set.json` (6.9 item 2; F-0149) |

### M3.1: regression lock prototype (risk R3)

The tasks T-M3.1-1 to T-M3.1-7 have **returned** (D-0008; milestones.md v4: B0 bit-identical, lock prototype and CALC-003 done). Their inputs, outputs and done-when stand as in version 2 of this plan and as D-0008 set them.

| ID | Task | Role | Mark | Status |
|---|---|---|---|---|
| T-M3.1-1 | Export v0 into the workspace (`build/prototypes/v0/`, `COMMIT.txt`) | Engineer | L | returned |
| T-M3.1-2 | Write the baseline generator prototype | Test Engineer | L | returned |
| T-M3.1-3 | Generate B0 on v0 | Test Engineer | L | returned |
| T-M3.1-4 | Check that a second run of B0 is bit-identical | Test Engineer | L | returned |
| T-M3.1-5 | Prototype the regression lock and show it tells a change from noise | Test Engineer | L | returned |
| T-M3.1-6 | Build CALC-003, the regression noise floor | Test Engineer | H | returned |
| T-M3.1-7 | Independent review of the generator | Engineer | L | returned |

**T-M3.1-8: Accept M3.1**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: the T-M3.1-3 to T-M3.1-7 outputs; the QA rerun record of CALC-003 (T-M3.1-9)
- Output: M3.1 marked done
- Depends on: T-M3.1-4, T-M3.1-5, T-M3.1-6, T-M3.1-7, T-M3.1-9
- Done when: the M3.1 acceptance criteria hold, and QA's CALC-003 rerun returned clean (milestones.md v4). F-0150 and F-0155 need not be closed for this task. They must close before M4.1 (T-M4.1-1).
- Status: **done** (D-0010, milestones.md: M3.1 accepted; CALC-003 rerun clean; F-0150 and F-0155 closed). F-0184 is fixed in D-0010 before M4.1 copies the generator (T-M3.1-14).

**T-M3.1-9: QA rerun of CALC-003 (new; D-0009 group B)**
- Role: QA Reviewer · Size: M · Machine: H · Group: D-0009 group B (never while a timing window is open)
- Inputs: CALC-003 v1; B0; the v0 export; SPEC-TECH-001 v5 7.4
- Output: a QA rerun record for CALC-003 v1
- Depends on: T-M3.1-6
- Done when:
  - a clean-kernel rerun reproduces every measured spread per key and variant (reversed batch order, BLAS 1 and 4 threads, and the second numpy version where available);
  - it reproduces every lock tolerance derived from them;
  - the `cost` spread is exactly 0 (the basis of F-0150);
  - every Conclusion still follows;
  - any difference is a finding.
- Status: **done** (milestones.md, D-0010: rerun clean).

**T-M3.1-10: CALC-003 v2: `cost` and BWR-cost `s` exact (F-0150) (new)**
- Role: Test Engineer (builds v2 and, as SPEC-TECH-001 v5 section 14 says, confirms F-0150) · Size: S · Machine: H (a full execute reruns the noise-floor cases) · Group: D-0009, never inside a window
- Inputs: CALC-003 v1; SPEC-TECH-001 v5 7.4 ("Why `cost` is exact"); `findings/F-0150.md` (I did not read it); the lock prototype (T-M3.1-5)
- Output: `build/calcs/CALC-003-regression-noise-floor.ipynb` (v2); the lock prototype's tolerance table updated; status in F-0150
- Depends on: T-M3.1-6, T-M2.8-9
- Done when:
  - the tolerance table gives `cost` and BWR-cost `s` as exact (tolerance 0), like `n_fresh` and `n_lim`;
  - every other tolerance is unchanged from v1;
  - the lock prototype compares both exactly and still passes on B0;
  - the notebook done-when of 2.2 holds;
  - F-0150 is closed by its finder, or reopened with a reason.
- Status: **done** (milestones.md, D-0010: F-0150 closed).

**T-M3.1-11: Fix the baseline generator (F-0155) (new)**
- Role: Test Engineer · Size: S · Machine: L · Group: D-0009, never inside a window
- Inputs: `findings/F-0155.md` (I did not read it); `build/prototypes/regression/make_bwr_regression_baseline.py`; B0; the v0 export
- Output: the fixed generator in `build/prototypes/regression/`; Resolution in F-0155 (fixed-pending-confirmation)
- Depends on: T-M3.1-4
- Done when:
  - the generator carries the fix F-0155 asks for;
  - run on the v0 export, it gives a B0 bit-identical to the stored B0. If the fix changes B0's content by design, the difference is stated in F-0155, and the Team Lead has approved the new B0 before M4.1;
  - the lock prototype (T-M3.1-5) still passes;
  - the generator still needs only names that exist on main (SPEC-TECH-001 7.3).
- Status: **done** (milestones.md, D-0010: F-0155 closed).

**T-M3.1-12: Confirm F-0155 (finder) (new)**
- Role: the finder named in F-0155 · Size: S · Machine: — (reading), L if the finder reruns the generator · Group: G1, never inside a window
- Inputs: the T-M3.1-11 outputs; `findings/F-0155.md`
- Output: status in F-0155
- Depends on: T-M3.1-11
- Done when: F-0155 is closed, or reopened with a reason.
- Status: **done** (milestones.md, D-0010: F-0155 closed).

**T-M3.1-13: QA check of CALC-003 v2 (new)**
- Role: QA Reviewer · Size: S · Machine: — · Group: G1
- Inputs: CALC-003 v1 and v2; the T-M3.1-9 record
- Output: an addendum to the T-M3.1-9 rerun record
- Depends on: T-M3.1-9, T-M3.1-10
- Done when: QA confirms that v2 differs from v1 only in the `cost` and `s` rows and the text that explains them, and that every other recorded output equals the one QA reproduced in T-M3.1-9. If v2 changed anything else, QA reruns it (H) and records that.

**T-M3.1-14: Fix the baseline generator (F-0184) (new; D-0010)**
- Role: Test Engineer · Size: S · Machine: L · Group: G1, never inside a window
- Inputs: `findings/F-0184.md` (I did not read it); `build/prototypes/regression/make_bwr_regression_baseline.py` (with the F-0155 fix); B0; the v0 export; the lock prototype (T-M3.1-5)
- Output: the fixed generator in `build/prototypes/regression/`; Resolution in F-0184 (fixed-pending-confirmation)
- Depends on: T-M3.1-11
- Done when:
  - the generator carries the fix F-0184 asks for, and keeps the F-0155 fix;
  - run on the v0 export, it gives a B0 bit-identical to the stored B0. If the fix changes B0's content by design, F-0184 states the difference, and the Team Lead approves the new B0 before M4.1;
  - the lock prototype still passes;
  - the generator still needs only names that exist on main (SPEC-TECH-001 7.3).
- Status: **returned** (D-0011 item 1).

**T-M3.1-15: Confirm F-0184 (finder) (new)**
- Role: the finder named in F-0184 · Size: S · Machine: — (reading); L if the finder reruns the generator · Group: G1, never inside a window
- Inputs: the T-M3.1-14 outputs; `findings/F-0184.md`
- Output: status in F-0184
- Depends on: T-M3.1-14
- Done when: F-0184 is closed, or reopened with a reason. M4.1 does not copy the generator before this (T-M4.1-1).

### M3.2: solver verification spike (risk R1, AC-3) and the F-0021 measurement

T-M3.2-1 to T-M3.2-4 have **returned** (D-0008), with their deliverables as D-0008 set them:

| ID | Task | Role | Mark | Status |
|---|---|---|---|---|
| T-M3.2-1 | Write the adversarial-set generator (three DR searches) | Test Engineer | H | returned |
| T-M3.2-2 | Generate and store the adversarial set | Test Engineer | H | returned |
| T-M3.2-3 | Build CALC-006 v1 | Test Engineer | H | returned |
| T-M3.2-4 | Raise customer-owned findings for a physics error or a DR above β (contingent) | Test Engineer | — | returned: F-0142, F-0143, F-0144 raised; the Team Lead sent them to Pete as Decisions 1 and 2 (D-0009) |

Note on T-M3.2-3. Spec v4 moves V-14 (b), batch against alone, from CALC-006 to CALC-012 (6.4, 6.9 item 7). If CALC-006 v1 measures V-14 (b) under v3's recipe, its table stays for information. CALC-006 v2 (T-M3.2-10, v5; was T-M4.2-5) cites CALC-012 for V-14 (b).

**T-M3.2-5: Report the V-14 spread against F-0021**
- Status: **superseded**. F-0021 is decided (#13); CALC-012 measures the effect (T-M3.2-8), and its rule R1 raises any customer-owned finding.

**T-M3.2-6: Rerun CALC-006 v1 and regenerate the adversarial set**
- Role: QA Reviewer · Size: M · Machine: H · Group: D-0009 group B (never while a timing window is open)
- Inputs: CALC-006 v1, the T-M3.2-1 script and its seeds
- Output: a QA rerun record for CALC-006 v1 and the adversarial set
- Depends on: T-M3.2-3
- Done when:
  - a clean rerun reproduces every pass/fail verdict and the DR table;
  - this includes the numbers F-0142 and F-0143 rest on: the loadings above β per core and solve, and the one V-13(a) flux failure;
  - it also includes the V-14 table that F-0144 cites;
  - regeneration gives an identical set.
- Status: **dispatched** (D-0009).

**T-M3.2-7: Accept M3.2**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Inputs: the T-M3.2-3, T-M3.2-4, T-M3.2-6, T-M3.2-8 to T-M3.2-13 outputs
- Output: M3.2 marked done
- Depends on: T-M3.2-4, T-M3.2-6, T-M3.2-8, T-M3.2-9, T-M3.2-10, T-M3.2-11, T-M3.2-12, T-M3.2-13 (the last four added in v5)
- Done when: the M3.2 acceptance criteria hold, including CALC-012 v1, and CALC-006 v2 and CALC-012 v2 with their QA reruns (v5). The customer findings F-0142 to F-0144 are raised and with Pete. Accepting M3.2 does not wait for his answers (milestones.md v4 section 5).

**T-M3.2-8: Build CALC-012 v1, the batch-dependence measurement (new; F-0021, decision #13)**
- Role: Test Engineer · Size: M · Machine: L (about 5 minutes of compute; never inside a window) · Group: G1
- Inputs: SPEC-TECH-001 v4 6.9, 7.4, 7.7 (random-loading seeds); `build/prototypes/v0/`; the adversarial set (T-M3.2-2); CALC-002 (instrumentation design); CALC-003 (lock tolerances)
- Output:
  - `build/calcs/CALC-012-batch-dependence.ipynb` (v1, on the v0 export, importing `ssga.bwr_toy`);
  - `build/prototypes/batch/bwr_toy_batch_set.json` (the seeds and batches per core).
- Depends on: T-M3.2-2, T-M3.1-6, T-M2.8-1
- Done when:
  - The notebook done-when of 2.2 holds.
  - Per core, up to 8 seed loadings are chosen as 6.9 item 1 says. These are the largest-DR loading of each search, plus the loadings with the most iterations when evaluated alone.
  - 10 batches of P = 75 are built per core with the 6.9 item 2 seeds. Each is evaluated as built, reversed and reshuffled, and every distinct loading is also evaluated alone.
  - It reports every item of 6.9 item 3: per-key largest and median differences, for seeds and fillers separately; the objectives; rank flips (all, and beyond the lock tolerance); Kendall tau; best-loading change; top-10% overlap; iterations per solve.
  - Rule R1 is applied: every difference within the B-8.2 ceiling. If v0 fails R1, a customer-owned finding with options (B-8.3) has gone to the Team Lead.
  - A rerun from the stored batch set repeats every number exactly.
- Status: **returned** (D-0008). R1 failed on power-shape outputs (560, 764): F-0144.

**T-M3.2-9: QA rerun of CALC-012 v1**
- Role: QA Reviewer · Size: S · Machine: H (changed in v4, as D-0009 sets it) · Group: D-0009 group B (never while a timing window is open)
- Inputs: CALC-012 v1, the batch set
- Output: a QA rerun record for CALC-012 v1
- Depends on: T-M3.2-8
- Done when: a clean rerun repeats every table exactly (the evaluation is deterministic, 6.9 R2), including the F-0144 table and the rank-flip counts, and the R1 verdict stands.
- Status: **dispatched** (D-0009).

**T-M3.2-10: CALC-006 v2 to spec v5 (new; D-0010)**
- Role: Test Engineer · Size: M · Machine: H · Group: G1, never inside a window
- Inputs: CALC-006 v1; the adversarial set and its script; the v0 export; `01-spec/technical.md` v5.1 6.4, 6.6, 6.7 and 6.9 item 7; QA's rerun record of CALC-006 v1 (T-M3.2-6), if it has returned; the scope the D-0010 notes set
- Output: `build/calcs/CALC-006-diffusion-verification.ipynb` (v2), on the v0 export
- Depends on: T-M3.2-3, T-M2.8-9
- Done when:
  - every V-item that v1 covers is judged by its rule in 6.4 of spec v5.1;
  - V-14 (b) is cited from CALC-012 (6.9 item 7) and not measured again;
  - the numbers F-0142, F-0143 and F-0144 rest on are repeated. If any differs from v1, the difference is stated and raised as a finding to the Team Lead;
  - every change from v1 is listed in the notebook;
  - the notebook done-when of 2.2 holds.

**T-M3.2-11: QA rerun of CALC-006 v2 (new; D-0010)**
- Role: QA Reviewer · Size: M · Machine: H · Group: G2, never inside a window
- Inputs: CALC-006 v2; the adversarial set and its script
- Output: a QA rerun record for CALC-006 v2
- Depends on: T-M3.2-10
- Done when: a clean rerun reproduces every pass/fail verdict and the DR table, including the numbers F-0142 and F-0143 rest on. Any difference is a finding.

**T-M3.2-12: CALC-012 v2 to spec v5 6.9 (new; D-0010)**
- Role: Test Engineer · Size: M · Machine: L/H. The v0 sections are L, about 5 minutes (6.9). A full execute, once the candidate and PL sections are in, is H. · Group: G1, never inside a window
- Inputs: CALC-012 v1; the batch set; the adversarial set; the v0 export; `01-spec/technical.md` v5.1 6.9 (items 1 to 5, rules R1 to R3) and 7.4; CALC-003 v2 (lock tolerances; `cost` and `s` exact); QA's rerun record of CALC-012 v1 (T-M3.2-9), if it has returned
- Output: `build/calcs/CALC-012-batch-dependence.ipynb` (v2), with the v0 sections. It is laid out to take later sections: one per candidate (T-M3.3-20) and one per PL variant (T-M3.6-4), each naming its export.
- Depends on: T-M3.2-8, T-M3.1-10
- Done when:
  - the v0 sections report every item of 6.9 item 3 as spec v5.1 states it, from the stored batch set;
  - rule R1 is applied to v0, and the F-0144 table is repeated, or a difference is stated and raised as a finding;
  - rules R2 and R3 are each written once, use the CALC-003 v2 lock tolerances, and are called by every later section;
  - a rerun from the stored batch set repeats every number exactly;
  - the notebook done-when of 2.2 holds.
- Status: **returned** (F-0193: CALC-012 v2 holds a section for every export of build-note-D-0009). Its R2 and R3 results are F-0193; F-0194 is about its tolerances.

**T-M3.2-13: QA rerun of CALC-012 v2, v0 sections (new; D-0010)**
- Role: QA Reviewer · Size: S · Machine: H · Group: G2, never inside a window
- Inputs: CALC-012 v2; the batch set
- Output: a QA rerun record for CALC-012 v2
- Depends on: T-M3.2-12
- Done when: a clean rerun of the v0 sections repeats every table exactly, including the F-0144 table and the rank-flip counts, and the R1 verdict stands. The PL sections are rerun in T-M3.6-7.

**T-M3.2-14: CALC-012 v3 for F-0194 and F-0202, with the C1 and C1b admission evidence (new; D-0011)**
- Role: Test Engineer · Size: M · Machine: H · Group: G2, after WT-P closes, never inside a window
- Inputs:
  - CALC-012 v2 and the batch set `build/prototypes/batch/bwr_toy_batch_set.json`;
  - the exports `build/prototypes/solver/v0/`, `c1/`, `c1b/`, `c4/` and the PL exports;
  - `01-spec/technical.md` v6.1 6.9 (CALC-003's tolerances named; the near-miss rule) (T-M3.3-33);
  - CALC-003 v2 (lock tolerances);
  - `findings/F-0193.md` (with the Team Lead's ruling), `F-0194.md` and `F-0202.md`. I read only F-0193.
- Output: `build/calcs/CALC-012-batch-dependence.ipynb` (v3); Resolution in F-0194 and F-0202 (fixed-pending-confirmation)
- Depends on: T-M3.2-12, T-M3.3-20, T-M3.6-4, T-M3.3-33; T-M3.3-36 (v5.2)
- (v5.2, D-0012) CALC-012 v3 stays on the D-0009 exports. For a lean export that T-M3.3-36 found bit-identical, its CALC-012 verdicts carry over (F-0225 identity rule), and the notebook says so. For one that is not, T-M3.3-36's full recheck adds its own CALC-012 v3 section (R2, or R3 for a PL variant).
- Done when:
  - R2 and R3 use the tolerances that v6.1 6.9 names, and each is still written once and called by every section;
  - every item F-0194 and F-0202 ask for is in the notebook, each named where it is met;
  - for C1 and C1b, the notebook gives, per key and core, the evidence the v6.1 near-miss rule needs: the excess over v0, that key's B-8.2 ceiling, whether the excess lies within it, and any added rank flip. It marks each key where v0 itself already exceeds B-8.2 (on today's figures, C1: 560 `rpf_states`; C1b: 764 power shapes). It makes no admission call; that is the Team Lead's (T-M3.3-34);
  - C4 keeps its R2 and R3 verdicts, rerun under the v6.1 tolerances;
  - the C1a and C1a+C1b sections stay for the record, marked not admissible (D-0011), and `pl-c1b` and `pl-c1a+c1b` are marked "cannot be adopted (R3)";
  - a rerun from the stored batch set repeats every number exactly;
  - the notebook done-when of 2.2 holds.

**T-M3.2-15: QA rerun of CALC-012 v3 (new; D-0011; added under rule 2.1 item 5)**
- Role: QA Reviewer · Size: S · Machine: H · Group: G2, never inside a window
- Inputs: CALC-012 v3; the batch set; the exports it names
- Output: a QA rerun record for CALC-012 v3
- Depends on: T-M3.2-14
- Done when: a clean rerun repeats every table and every R2, R3 and near-miss evidence table exactly. Any difference is a finding.

  The Team Lead did not list this task. I added it because the C1 and C1b admission rests on CALC-012 v3 (rule 2.1 item 5).

### M3.4: class S limits and rod-search amplification (risk R2, F-0082)

**T-M3.4-1: Build CALC-008 v1 on the regression loadings**
- Role: Test Engineer · Size: L · Machine: H · Group: D-0008
- Status: **returned** (D-0008). It raised F-0152 (fixed in spec v5) and F-0153 (customer; Decision 3).

**T-M3.4-2: Extend to CALC-008 v2 with the stored adversarial set and the stopping-margin evidence (changed in v4)**
- Role: Test Engineer (builds; confirms F-0152 as SPEC-TECH-001 v5 section 14 says) · Size: L · Machine: H · Group: D-0009, never inside a window
- Inputs: CALC-008 v1; the adversarial set; SPEC-TECH-001 v5 7.5 (the box limit, the rodded-output open item, "What CALC-008 v1 measured") and 6.10
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (v2); status in F-0152
- Depends on: T-M3.4-1, T-M3.2-2, T-M2.8-9
- Done when:
  - Every check of v1 is repeated on the adversarial set for all three cores.
  - Part A3 gives the box limit of cycle length (7.5) for every adversarial loading, with the largest value per core. It also lists the loadings where the box limit and the closed form differ by more than 3%, with the branch (mid, end, never critical). F-0152 is closed by its finder, or reopened with a reason.
  - **Stopping-margin evidence**, per core and solve type, on the adversarial set as on the regression loadings in v1 (parts C3 and C4):
    - the distribution of stopping margins: the smallest, and the count of search solves within 1 pcm of `search_tol_dk`;
    - the step-change rates under small uniform shifts (a fine scan from −1 to +1 pcm);
    - the rodded-output changes that a step change causes.
  - The Conclusions state which 7.5 limits hold under each of the three Decision 3 options (A, B, C), and choose none.
  - The notebook done-when of 2.2 holds.
- Status: **returned** (D-0010 dispatches its QA rerun, T-M3.4-4).

**T-M3.4-3: Confirm the class S limits and close F-0082 (finder) (changed in v5.1)**
- Role: Architect · Size: S · Machine: — · Group: G2
- (v5.1) No **Waits for** mark: Decision 3 is withdrawn (D-0011).
- Inputs: CALC-008 v2 with the F-0197 labels (T-M3.4-7); the T-M3.4-4 record; SPEC-TECH-001 v6.1 7.5 (the five-mode rule) and 14.1 (T-M3.3-33); `findings/F-0082.md`, `F-0153.md`, `F-0168.md`, `F-0176.md`
- Output:
  - the next version of `01-spec/technical.md`. "Provisional" is removed from 7.5. The five-mode rule of v6.1 stays the rodded-output rule;
  - status in `findings/F-0082.md`, and in F-0168 and F-0176, which spec v6 says wait for this task;
  - a note in `findings/F-0153.md` that 7.5 carries the v6.1 rule.
- Depends on: T-M3.4-2, T-M3.4-4 (v4: the limits are confirmed on a reproduced notebook), T-M3.4-7, T-M3.3-33 (v5.1; was T-M3-6)
- Done when:
  - the 7.5 limits match CALC-008 v2 under every one of the five modes, and F-0082 is closed;
  - F-0168 and F-0176 are fixed or closed, as their findings ask;
  - if CALC-008 v2 shows a limit that does not hold under some mode, the Architect says which, and re-specifies the class S handling of the rod search, and I re-plan M3.3 and M3.6.

**T-M3.4-4: Rerun CALC-008 v2**
- Role: QA Reviewer · Size: M · Machine: H · Group: G2
- Inputs: CALC-008 v2
- Output: a QA rerun record for CALC-008 v2
- Depends on: T-M3.4-2
- Done when: a clean rerun reproduces every limit and verdict, including the box limits and the stopping-margin tables.
- Status: **dispatched** (D-0010). It pauses while WT-AA is open, and (v5.1) while WT-2 or WT-P is open.

**T-M3.4-5: Accept M3.4 (changed in v5.1)**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- (v5.1) No **Waits for** mark: Decision 3 is withdrawn (D-0011).
- Inputs: the T-M3.4-2 to T-M3.4-4, T-M3.4-6 and T-M3.4-7 outputs
- Output: M3.4 marked done
- Depends on: T-M3.4-3, T-M3.4-4, T-M3.4-6, T-M3.4-7
- Done when: the M3.4 acceptance criteria hold, with the rodded-output rule of SPEC-TECH-001 v6.1 7.5 (a class S verdict is final only when all five `class_check.py` modes give it). This gates the class S judgements in T-M3.3-11 and T-M3.6-9.

**T-M3.4-7: CALC-008 labels for F-0197 (new; D-0011)**
- Role: Test Engineer · Size: S · Machine: H · Group: G2, after WT-P closes, never inside a window
- Inputs: CALC-008 v2; `findings/F-0197.md` (I did not read it); the T-M3.4-4 record, if it has returned
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (the version F-0197 asks for, with the labels fixed); Resolution in F-0197 (fixed-pending-confirmation)
- Depends on: T-M3.4-2
- Done when:
  - every label F-0197 names is fixed;
  - a clean execute gives every number, limit and verdict of v2 unchanged. If any number changes, the change is stated and raised as a finding to the Team Lead;
  - the notebook lists every change from v2;
  - the notebook done-when of 2.2 holds.

  I planned it from the D-0011 text alone ("CALC-008 labels", H). F-0197 sets what the labels are.

**T-M3.4-6: QA rerun of CALC-008 v1 (new; D-0009 group B)**
- Role: QA Reviewer · Size: M · Machine: H · Group: D-0009 group B (never while a timing window is open)
- Inputs: CALC-008 v1; the regression loadings (B0 cases); the v0 export
- Output: a QA rerun record for CALC-008 v1
- Depends on: T-M3.4-1
- Done when:
  - a clean rerun reproduces every limit, ratio and verdict of v1, including the numbers F-0152 and F-0153 rest on;
  - those numbers are the A3 cycle-length table, the smallest stopping margin, the step-change shifts and the rodded-power changes;
  - any difference is a finding.
- Status: **dispatched** (D-0009).

### M3.3: solver-speed prototype (risk R4, AC-9)

**T-M3.3-1: Build the prototype solver seam and the per-version exports**
- Role: Engineer · Size: M · Machine: L · Group: D-0008
- Status: **returned** (D-0008). Deliverable as in version 2: `build/prototypes/solver/v0/`, `seam.patch`, `cheb-v0/`.

**T-M3.3-2: Instrument the seam and build the timing worker (paired mode)**
- Role: Engineer · Size: M · Machine: L · Group: D-0008
- Status: **returned** (D-0008, with the paired mode of SPEC-TECH-001 v4 11.1 rule 2). Output: `build/prototypes/solver/timing_worker.py`.

**T-M3.3-17: Run the v0 timing calibration, CALC-011 (F-0127)**
- Role: Engineer · Size: M · Machine: T · Group: **WT-C** (as D-0008 sets it)
- Inputs: the T-M3.3-2 worker; `build/prototypes/solver/v0/` and a second identical v0 export for the A/A run; SPEC-TECH-001 v4 11.1 (rules 2, 2a, 3, 8), 11.2, 11.3, 11.6
- Output: `build/calcs/CALC-011-timing-calibration.ipynb` (F-0133)
- Depends on: T-M3.3-2
- Done when:
  - The notebook done-when of 2.2 holds.
  - It covers items 1 to 5 of F-0127: the default grid of 11.3 (24 judged configurations) under rules 2 and 3 with every raw time kept; a second pass of the headline case and of the 560 core at P = 64; the CALC-002 recomputation; the wall time against the budgets; and a conclusion.
  - It runs the A/A paired run of rule 2a (headline and 560 core at P = 64, one cycle). It reports the median ratio, Q1, Q3, n, δ and 2 × RSE.
  - If the headline case is flagged, more than 3 of the 24 configurations are flagged, or the A/A run fails rule 2a, the Engineer has reported to the Team Lead and the Architect.
- Status: **returned** (D-0008): CALC-011 v1. Its rule 8 report is F-0157 (the A/A band cannot resolve 5%), ruled option 1 in D-0009.

**T-M3.3-21: QA rerun of CALC-011**
- Role: QA Reviewer · Size: M · Machine: T · Group: **WT-Q** (alone on the machine)
- Inputs: CALC-011 v1
- Output: the QA rerun record **QA-RERUN-CALC-011**, with every raw time kept, because CALC-011 v2 uses it as a second sample (F-0157)
- Depends on: T-M3.3-17
- Done when, on the same machine:
  - call and iteration counts repeat exactly;
  - the A/A median ratio agrees with CALC-011's within its stated 2 × RSE (SPEC-TECH-001 v5 11.6.1). δ is compared for information. Any difference is raised as a finding;
  - the flag list repeats, or the difference is explained;
  - the raw times of every pair are stored where T-M3.3-22 can read them.
- Status: **returned** (QA-RERUN-CALC-011 exists: SPEC-TECH-001 v5.1, F-0180).

**T-M3.3-22: CALC-011 v2, the "pairs needed" section (new; F-0157)**
- Role: Engineer · Size: M · Machine: L (analysis of stored times; **no window, no new timing**) · Group: D-0009, never inside a window, after WT-Q closes
- Inputs: CALC-011 v1 and its recorded raw times; the raw times of QA-RERUN-CALC-011; SPEC-TECH-001 v5 11.1 rules 2a and 2b, 11.3, 11.6.1, 11.7; F-0157; F-0161
- Output: `build/calcs/CALC-011-timing-calibration.ipynb` (v2), with a new section "pairs needed"
- Depends on: T-M3.3-17, T-M3.3-21
- Done when:
  - The section reads only stored raw times. It runs no timing cell, and it can be executed on its own (2.2, exception). Its frontmatter says how to execute it, and names both samples.
  - For each of the 24 judged configurations of 11.3 and the A/A series, it gives:
    - q_r, the pair-ratio IQR / median, from v1, from the WT-Q rerun, and the larger of the two;
    - 2 × RSE at the recorded n;
    - the pair minimum n > (1.86 × q_r / g)² for each gap that applies (0.10; 0.05). The gaps F-0161 proposes are shown separately.
  - Every formula is exactly the one in 11.6.1 (1) and (7).
  - It gives the pair minimum of the 11.7 headline series (gap 0.05), and the added session time of the minimums against the 11.3 budget.
  - It lists any configuration whose minimum the session budget cannot hold.
  - It lists the judged configurations of other notebooks it does not cover (F-0179).
  - The Conclusions propose counts for T-M3.3-18 and choose no option the Team Lead has not ruled.
- Status: **returned** (CALC-011 v2 exists, F-0180, F-0181). It raised F-0180 and F-0181.

**T-M3.3-25: The rule-2c A/A calibration, CALC-011 v3 (new; F-0180 option 1, D-0010)**
- Role: Engineer · Size: M · Machine: T · Group: **WT-AA** (alone on the machine)
- Inputs:
  - the T-M3.3-2 timing worker;
  - `build/prototypes/solver/v0/` and its `v0-aa` copy;
  - CALC-011 v2, with its 56 recorded A/A series;
  - SPEC-TECH-001 v5.1 11.1 rules 2, 2a, 2c, 3 and 4, and 11.6.1 (1), (3) and (7) to (10);
  - `findings/F-0180.md`;
  - the decision rule, and the fallback if the offset survives, in the D-0010 notes section 3.
- Output: `build/calcs/CALC-011-timing-calibration.ipynb` (v3), with a new section for the rule-2c A/A calibration. Every raw time is kept.
- Depends on: T-M3.3-22
- Done when:
  - Every A/A series runs in the rule-2c form. Each series has its own fresh pair of worker processes, and the spawn order alternates. R and C swap between the two export paths (`v0` and `v0-aa`), so that each path runs on each side equally often.
  - It runs the configurations and series counts that D-0010 section 3 sets. F-0180 proposes 6 to 8 series at the headline and at two or three rule (b) configurations, such as 560 / P = 64 and 764 / P = 64.
  - For each series it reports the median, Q1, Q3, RSE and n_s, the spawn order and the path on each side.
  - For each configuration it reports M, s_k, SE and the check of 11.6.1 (10).
  - It splits σ_b into σ_p and σ_c by the method CALC-011 v2 used, with the new series beside the 56 recorded ones. It also tests whether the configuration means stay apart under alternation.
  - It applies the D-0010 section 3 decision rule, and states its outcome: whether σ_c survives, and, if so, that the section 3 fallback applies. It sets no spec value; T-M3.3-18 does that.
  - The analysis part of the section can be executed on its own from the stored raw times (2.2, exception), for T-M3.3-23.
  - The notebook done-when of 2.2 holds, with load averages before and after each configuration.
  - No other T, H or L task ran while WT-AA was open. The notebook records when the window opened and closed.
- Status: **returned** (CALC-011 v3 exists: SPEC-TECH-001 v6; D-0011 item 1). It raised F-0186 and F-0187.

**T-M3.3-23: QA check of the CALC-011 v2 "pairs needed" section and the CALC-011 v3 section (new in v4; changed in v5)**
- Role: QA Reviewer · Size: S · Machine: L (no timing) · Group: G2, never inside a window, after WT-AA closes
- Inputs: CALC-011 v2 and v3; the raw times of CALC-011 v1, of QA-RERUN-CALC-011 and of WT-AA (T-M3.3-25); the D-0010 notes section 3
- Output: an addendum to QA-RERUN-CALC-011
- Depends on: T-M3.3-22, T-M3.3-25
- Done when:
  - QA executes the v2 "pairs needed" section on its own from the stored raw times, and gets the same q_r, 2 × RSE and pair minimums, and the same σ_b, b̂ and (k, n_s);
  - QA executes the analysis part of the v3 section on its own from the WT-AA raw times, and gets the same per-series and per-configuration statistics, σ_p, σ_c and decision-rule outcome;
  - QA confirms that the formulas are those of 11.6.1;
  - any difference is a finding.
- Status: **returned** (QA-RERUN-CALC-011 v2 addendum exists: SPEC-TECH-001 v6).

**T-M3.3-18: Confirm F-0127; set the series design and the variance model; answer F-0179 (spec v6); decide on any calibration report (changed in v5)**
- Role: Architect (confirms; writes SPEC-TECH-001 v6); Team Lead (confirms the F-0161 gaps; decides on any open calibration report) · Size: M · Machine: — · Group: G2
- Inputs:
  - CALC-011 v2 and v3;
  - QA-RERUN-CALC-011 with the T-M3.3-23 addendum;
  - `findings/F-0127.md`, `F-0157.md`, `F-0161.md`, F-0177, F-0179, F-0180, F-0181, F-0189;
  - SPEC-TECH-001 v5.1 11.1 rules 2a to 2c, 11.3, 11.6.1 and 11.7;
  - the D-0010 notes section 3 (the WT-AA decision rule and fallback; the timing session).
- Output:
  - SPEC-TECH-001 v6, carrying:
    - each value of 11.1 rule 2a, confirmed or replaced;
    - σ_b: the pooled value (F-0181);
    - the variance model, with or without a repeating configuration term σ_c (F-0180). It follows from the D-0010 section 3 rule applied to CALC-011 v3;
    - k and n_s for every judged configuration of rule 2b;
    - the F-0179 rule;
    - the 11.3 budget, rechecked;
  - status in `findings/F-0127.md` and `F-0161.md`;
  - the Team Lead's decision record on the F-0161 gaps, and on anything else that needs one.
- Depends on: T-M3.3-21, T-M3.3-22, T-M3.3-23, T-M3.3-25 (v5)
- Done when:
  - F-0127 is closed. No paired-rule value, σ_b, k or n_s of the M3.3 and M3.6 configurations is provisional.
  - Every threshold-judged configuration has k ≥ 3, with the pooled σ_b, so that the check of 11.6.1 (10) always runs (F-0181).
  - The variance model follows the WT-AA outcome under the D-0010 section 3 rule. If the fallback applies, v6 states it and what it changes.
  - F-0179 is answered as D-0010 ruled it. A configuration that CALC-011 did not measure takes the within-series term of the nearest measured CALC-011 configuration: the same core and P where possible, otherwise the nearest R median. It uses the pooled σ_b, and at least 3 series where a threshold is judged. The M3.6 item 2 series take the headline values.
  - The 11.3 per-candidate budget is restated for the chosen design: about 2,000 s per candidate on CALC-011 v2's numbers (D-0010).
  - F-0189 is answered in v6, or ruled by the Team Lead. F-0189 is about splitting WT-2 by candidate, against rule 2c's interleaving and 11.7's "in the M3.3 session".
  - The gaps for the 11.2 budget and the 11.3 (b) threshold at P = 75 are confirmed, and F-0161 is closed by its finder.

  The M3.3 timing session (WT-2) does not start before this task ends. Spec v6 writes in no answer to Decisions 1 to 3 that Pete has not given. If the WT-AA outcome changes the series design of WT-2 or WT-P (the fallback), I re-plan T-M3.3-10 and T-M3.6-5 before WT-2 opens.
- Status: **returned** (SPEC-TECH-001 v6). F-0127 and F-0161 are closed in v6; F-0189 is answered (option 1) and I closed it in v5.1. The case reading of the variance model is with the Team Lead (F-0190); no v6 number depends on it. v6 raised F-0199. The fallback applies at no configuration, so T-M3.3-10 and T-M3.6-5 need no re-plan for it.

**T-M3.3-24: Confirm F-0157 (finder) (new)**
- Role: Engineer · Size: S · Machine: — · Group: G2
- Inputs: `findings/F-0157.md`, SPEC-TECH-001 v6 (11.1 rule 2b, 11.6.1)
- Output: status in F-0157
- Depends on: T-M3.3-18
- Done when: F-0157 is closed, or reopened with a reason.

**T-M3.3-27: Confirm F-0180 and F-0181 (finder) (new; D-0010)**
- Role: Engineer · Size: S · Machine: — · Group: G2
- Inputs: `findings/F-0180.md`, `F-0181.md`; CALC-011 v3; SPEC-TECH-001 v6 (11.1 rules 2b and 2c, 11.6.1 (3), (7), (9) and (10))
- Output: status in F-0180 and F-0181
- Depends on: T-M3.3-18
- Done when: each finding is closed, or reopened with a reason. To close F-0180, v6's variance model must match the WT-AA outcome. To close F-0181, every threshold-judged configuration in v6 must have k ≥ 3 with the pooled σ_b.
- Note (v5.1): spec v6 leaves the case reading of F-0180 to the Team Lead's ruling on F-0190. If the Engineer needs that ruling to close F-0180, this task also depends on it.

**T-M3.3-28: Confirm F-0177 (finder) (new)**
- Role: QA Reviewer (the confirmer SPEC-TECH-001 v5.1 section 14 names) · Size: S · Machine: — · Group: G2
- Inputs: `findings/F-0177.md` (I did not read it); SPEC-TECH-001 v6 (11.1 rules 2a to 2c, 11.6.1); CALC-011 v2 and v3
- Output: status in F-0177
- Depends on: T-M3.3-18
- Done when: F-0177 is closed, or reopened with a reason.

**T-M3.3-29: Confirm F-0166 (finder) (new; D-0010)**
- Role: Engineer · Size: S · Machine: — · Group: G4
- Inputs: `findings/F-0166.md`; CALC-007 (method section and the M3.6 section); `build/prototypes/solver/build-note-D-0009.md`
- Output: status in F-0166
- Depends on: T-M3.3-9, T-M3.6-3
- Done when: both CALC-007 sections carry the code-review note of build-note-D-0009, and F-0166 is closed, or reopened with a reason.

**T-M3.3-30: Change the timing worker for F-0186 and F-0187, and make the slot exports (new; D-0011)**
- Role: Engineer · Size: M · Machine: L · Group: GS, before WT-2, never inside a window
- Inputs: `build/prototypes/solver/timing_worker.py` (T-M3.3-2); `findings/F-0186.md` and `F-0187.md` (I did not read either); SPEC-TECH-001 v6 11.1 rules 2 and 2c (spawn order; export slots; the fixed cycle of four series; candidates interleaved within a window) and 11.6.1 (12); `repo:` the commits of v0 and of each export timed in WT-2 and WT-P, read with `git archive` only
- Output:
  - `build/prototypes/solver/timing_worker.py` (revised), with its tests;
  - slot exports `build/prototypes/solver/slot-a/<name>` and `slot-b/<name>` for v0, `c1`, `c1b`, `c4`, `pl-cheb-v0` and `pl-c1`, each with `COMMIT.txt` (as v6 11.1 rule 2c gives the layout);
  - Resolution in F-0186 and F-0187 (fixed-pending-confirmation).
- Depends on: T-M3.3-25 (returned)
- Done when:
  - **F-0186:** the worker can start either R or C first, and the worker started first also warms up first (v6 11.1 rule 2);
  - **F-0187:** every version is exported twice by `git archive`, into two slot folders at the same depth, with folder names of equal length where practical. In each series, R and C run from different slots. Spawn order and R's slot follow the fixed cycle of four series of rule 2c;
  - with several candidates in one window, the worker interleaves their series (series 1 of each, then series 2 of each), each against its own fresh R worker, in the same candidate order in every configuration;
  - per series it records the spawn order and R's slot, and per configuration it computes the slot difference D by 11.6.1 (12), exactly as written there;
  - the two slot copies of each version are byte-identical trees;
  - a short smoke run (L, outside any window, nothing judged) shows the cycle of four and the per-series record;
  - each finding carries what F-0186 and F-0187 ask for;
  - nothing is written to the repository.

**T-M3.3-31: QA review of the worker change (new; D-0011)**
- Role: QA Reviewer · Size: S · Machine: L · Group: GS, after T-M3.3-30, before WT-2, never inside a window
- Inputs: the T-M3.3-30 outputs; SPEC-TECH-001 v6 11.1 rules 2 and 2c, 11.6.1 (12); F-0186, F-0187
- Output: a QA review record of the worker change
- Depends on: T-M3.3-30
- Done when:
  - QA confirms, from the code and the worker's tests, that spawn order and warm-up order follow rule 2, that the cycle of four of rule 2c is implemented as written, and that candidates are interleaved within a window;
  - QA confirms that the slot copies of each version are byte-identical and at equal depth, and that `COMMIT.txt` names the right commit;
  - QA confirms that D is computed by 11.6.1 (12);
  - QA's own reruns are short (L), and nothing is judged;
  - any gap is a finding. WT-2 does not open while a gap from this review is open, unless the Team Lead rules otherwise.

**T-M3.3-32: CALC-011 note for F-0190 (new; D-0011)**
- Role: Engineer · Size: S · Machine: L · Group: GS (before WT-2), or after WT-P closes; never inside a window
- Inputs: CALC-011 v3; `findings/F-0190.md` (I did not read it) with the Team Lead's ruling on it; SPEC-TECH-001 v6 11.6.1 (7)
- Output: `build/calcs/CALC-011-timing-calibration.ipynb` **v3.1** (v5.2: the note F-0190 asks for); Resolution in F-0190 (fixed-pending-confirmation)
- Depends on: T-M3.3-25 (returned); the Team Lead's ruling on F-0190, if the note records it
- (v5.2, D-0012) D-0012 dispatches CALC-011 v3.1 (Engineer, L). I read it as this task's deliverable, because this is the only planned CALC-011 work that is Engineer and L. I did not see the D-0012 assignment list, so the reading is open in F-0239 item 4. It runs in GS-lean or GS, ends before WT-PC opens, or pauses until WT-P closes. No window waits for it.
- Status: **dispatched** (D-0012, as CALC-011 v3.1).
- Done when:
  - the note says what F-0190 asks for. If it adds a computed value, that value comes from a cell run on the stored WT-AA raw times only (2.2, exception), with no new timing;
  - every other recorded output of CALC-011 v3 is unchanged;
  - the notebook done-when of 2.2 holds for the part that is executed.

  Spec v6 says no number depends on the reading of F-0190, so neither WT-2 nor WT-P waits for this task.

**T-M3.3-33: Write SPEC-TECH-001 v6.1 (new; added in v5.1 from the D-0011 texts)**
- Role: Architect · Size: M · Machine: — · Group: G1
- Inputs: `01-spec/technical.md` v6; the D-0011 rulings in F-0193 (6.9) and F-0199 (11.3), and D-0011 item 4 (Decision 3 withdrawn; 7.5); CALC-003 v2
- Output: `01-spec/technical.md` v6.1; F-0199 closed by its finder (the Architect)
- Depends on: none
- Done when:
  - **7.5:** the open item on rodded outputs is replaced by the rule that a class S verdict is final only when all five `class_check.py` modes give it; 14.1 shows Decision 3 as withdrawn;
  - **6.9:** R2 and R3 name CALC-003's tolerances, and the near-miss rule is written as the F-0193 ruling states it;
  - **11.3:** the optional long-run cell runs for information only, one series per configuration, with no rule (b) verdict; rule (b) on 8 cycles is judged on the default grid's two 8-cycle P = 16 configurations (F-0199 option 2). F-0199 is closed;
  - v6.1 writes in no answer to Decisions 1 or 2.

  The Team Lead did not list this task. I added it because the D-0011 texts say v6.1 carries these three items, and T-M3.4-3, T-M3.3-11, T-M3.6-9, T-M3.3-13 and T-M3.2-14 depend on it. If v6.1 is already dispatched, this task only records it.
- Status (v5.2): **returned** (SPEC-TECH-001 v6.1). It also answers F-0204 (option 1), which I closed in D-0012. Whether F-0199 is closed is not in my inputs; its row in T-M3-11 stays.

**T-M3.3-34: Admit or not C1 and C1b (Team Lead; new; added in v5.1 from the F-0193 ruling)**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: CALC-012 v3 (T-M3.2-14) and its QA rerun record (T-M3.2-15); SPEC-TECH-001 v6.1 6.9 (the near-miss rule); `findings/F-0193.md`
- Output: a decision record on the admission of C1 and of C1b; a note in F-0193
- Depends on: T-M3.2-14, T-M3.2-15
- Done when: C1 and C1b are each admitted or not, with the evidence per key. Any excess on a key where v0 already exceeds B-8.2 is recorded as a B-10.7 matter for the customer, to go to Pete only if the pick is C1 or C1b and PL does not remove the excess (F-0193 ruling). No timing waits for this; T-M3.3-12 does.
- Status (v5.3): **superseded** (D-0013). Under decision #14, C1 and C1b are not admissible, because they do not pass V-13 outright. Nothing depends on this task any more. CALC-012 v3 (T-M3.2-14) stays for PL's R3 verdict (F-0244 item 4).

**T-M3.3-35: Build the lean exports (new; D-0012, F-0225 option 1)**
- Role: Engineer · Size: M · Machine: L · Group: GS-lean, before WT-PC, never inside a window
- Inputs: `findings/F-0225.md` (with the Team Lead's ruling); the D-0009 exports `build/prototypes/solver/c1/`, `c1b/`, `c4/`, `pl-cheb-v0/`, `pl-c1/` and their shared `_solvers.py`; `build/prototypes/solver/investigate-F-0225/` (profiles and `micro_step.py`); SPEC-TECH-001 v6.1 11.4, 2.4, 2.5 and 11.1 rule 2c (export slots, equal-length names)
- Output:
  - lean exports of C1, C1b, C4, `pl-cheb-v0` and `pl-c1` in `build/prototypes/solver/`, beside the D-0009 exports, each with its tests and a `COMMIT.txt` naming the D-0009 export it derives from;
  - slot exports of each lean version in `slot-a/` and `slot-b/`, in the layout of T-M3.3-30;
  - a build note `build/prototypes/solver/build-note-D-0012.md` listing, per export, the fast path used and what was left on the general path.
- Depends on: T-M3.3-3, T-M3.3-5, T-M3.3-6, T-M3.6-2 (all returned); T-M3.3-30 (slot layout)
- Done when:
  - **the D-0009 exports are unchanged** (byte-identical trees before and after);
  - **C1:** the solve uses v0's loop with warm starts and Python-float g, rho and w;
  - **row-stop variants (`pl-cheb-v0`, `pl-c1`):** the loop keeps scalar constants, and mask and compaction work happen only on test steps;
  - **C1b:** the same lean loop in float32, with its float64 polish unchanged;
  - **C4:** a tridiagonal eigensolver (for example `scipy.linalg.eigh_tridiagonal`) on the same steps as before;
  - public `power_iteration`, `solve_core` and the importance solve are untouched, as in T-M3.6-2;
  - outputs are deterministic, and the existing tests pass in each export;
  - every lean version folder name in the WT-PC, WT-2 and WT-P windows has the same length as the others (v6.1 11.1 rule 2c). A name that cannot meet this is reported to the Team Lead before WT-PC;
  - nothing is written to the repository.

**T-M3.3-36: Check the lean exports under the identity rule (new; D-0012)**
- Role: Test Engineer · Size: M · Machine: L for the identity checks; H for a full recheck · Group: GS-lean for the L part; the H part before WT-PC only if it ends before WT-PC opens, otherwise G2. Never inside a window.
- Inputs: the T-M3.3-35 outputs; the D-0009 exports and their saved outputs in `build/prototypes/solver/outputs/`; the regression cases (7.1) and the stored adversarial set; `class_check.py` (T-M3.3-26); CALC-012 v2 and the batch set; the D-0009 bit-identity selfcheck and determinism digests; `findings/F-0225.md`
- Output: a CALC-007 section "Lean exports: identity (F-0225)" in `build/calcs/CALC-007-solver-candidates.ipynb`; for an export that is not bit-identical, its saved outputs in `build/prototypes/solver/outputs/<lean name>/` and its class and CALC-012 sections
- Depends on: T-M3.3-35
- Done when:
  - **identity (L):** for each lean export, every output on the regression cases and the adversarial set is compared bit for bit with its D-0009 export's saved outputs, and the section states "bit-identical" or lists the first differing keys and cases;
  - the D-0009 bit-identity selfcheck, the determinism digests and the existing tests pass on each lean export;
  - **bit-identical exports:** the section records that their class and CALC-012 verdicts carry over (F-0225 identity rule);
  - **not bit-identical (H):** the export is checked again in full: the accuracy, robustness and rank runs of T-M3.3-9 (or T-M3.6-3 for a PL variant), `class_check.py` under all five modes, and its CALC-012 v3 section (R2, or R3 for a PL variant). Its results enter T-M3.3-11, T-M3.6-9 and T-M3.2-14 in place of the D-0009 ones;
  - the notebook done-when of 2.2 holds.

**T-M3.3-37: QA review of the lean exports and their identity checks (new; D-0012)**
- Role: QA Reviewer · Size: S · Machine: L · Group: GS-lean, after T-M3.3-36's identity part, before WT-PC, never inside a window
- Inputs: the T-M3.3-35 outputs and build note; the T-M3.3-36 identity section; `findings/F-0225.md`
- Output: a QA review record of the lean exports
- Depends on: T-M3.3-35, T-M3.3-36 (identity part)
- Done when:
  - QA confirms, from the code, that each fast path is the one the ruling names, and that no row's stopping test reads another row in the row-stop variants;
  - QA confirms that the D-0009 exports are unchanged, and that each lean slot pair is byte-identical;
  - QA reruns the identity comparison (L) and gets the same verdict per export;
  - any gap is a finding. WT-PC does not open while a gap from this review is open, unless the Team Lead rules otherwise.

**T-M3.3-38: The pre-check before WT-2 (new; D-0012, F-0225 ruling)**
- Role: Engineer · Size: S · Machine: T · Group: **WT-PC**, straight before WT-2 in the same timing session
- Inputs: the lean slot exports (T-M3.3-35) and v0; `build/prototypes/solver/investigate-F-0225/fresh_timing.py` with the unchanged `timing_worker.Worker`; SPEC-TECH-001 v6.1 11.1 rules 1 and 4 (one BLAS thread; idle machine); `findings/F-0225.md` (ruling) and F-0239 (as the Team Lead answers it)
- Output: a CALC-007 section "Pre-check before WT-2 (F-0225)" in `build/calcs/CALC-007-solver-candidates.ipynb`, with every raw time kept, and a pass or fail statement
- Depends on: T-M3.3-35, T-M3.3-36 (identity part), T-M3.3-37; F-0239 items 1 and 2 answered; T-M3.3-9 and T-M3.6-3 returned (so that the machine is free)
- **(v6) Ruled in D-0013 v2 (F-0244 item 1).** The pass rule is one condition: Lv's ratio t_v0 / t is at least 0.80 at 240 / P = 75 (pooled medians, point value). L1's ratio, the ratios of Lb, L4, Lp and cheb-v0, and all slow-process counts are information only. The 8-process set is v0, cheb-v0 and Lv at P = 1. L4 has no limit. This replaces the two readings below and the three-part pass rule of the done-when. Status: **returned** (M3.3 and M3.6 accepted, milestones.md v5).
- **(v5.3, D-0013; F-0239 answered in D-0012 v2.)** The window is WT-PC, which D-0012 v2 calls WT-pre. Where this block and the done-when below differ, this block holds. The pass rule is otherwise as the D-0012 v2 WT-pre text sets it. That text was not among my inputs (F-0244 item 2).
  - **Output:** the CALC-007 section is named "Pre-check (F-0225)". Raw times go in `build/prototypes/solver/precheck-D-0012/`.
  - **Versions:** v0, cheb-v0, L1 (lean `c1`), Lb (lean `c1b`), L4 (lean `c4`), Lv (lean `pl-cheb-v0`) and Lp (lean `pl-c1`), at 240 / P = 75 and 240 / P = 1. Lb, L4 and Lp are reported only.
  - **Statistic:** for each version and configuration, the ratio of pooled medians, v0 ÷ the version, as a point value with no interval. A pooled median is the median of all calls of one version at one configuration in the pre-check.
  - **Slow process:** a process whose median over its calls is more than 1.3 × v0's pooled median at the same configuration. This part applies to the 8-process runs at P = 1 of cheb-v0 and L1. It fails if either has 2 or more slow processes out of 8 while v0 has fewer than 2. v0's pooled median at P = 1 includes its own 8-process run (my reading of F-0239 item 2).
  - **C1 and C1b are information (D-0013).** It is open whether L1's ratio limit and slow-process count still decide the pass, and whether L4 now gets a limit (F-0244 item 1). Until the Team Lead answers, the section states the pass or fail under two readings and chooses neither:
    - (a) the D-0012 v2 rule as written;
    - (b) the same rule with L1's ratio limit and slow-process count reported as information only.

    If the readings agree, the session goes on. If they differ, the Engineer run of WT-AA2, WT-2 and WT-P does not start until the Team Lead reads the result (T-M3.3-40).
  - **On a fail:** the D-0013 Engineer run (WT-AA2, WT-2 and WT-P) does not start until T-M3.3-40 decides.
- Done when:
  - fresh-process runs at 240 / P = 75 and 240 / P = 1, 5 × 5 calls per version, one BLAS thread;
  - 8 fresh processes per version at 240 / P = 1, to look for the slow mode, each process marked slow or not by the test F-0239 settles;
  - the versions are at least v0, lean C1 and lean `pl-cheb-v0`, plus any others that the answer to F-0239 item 3 adds;
  - the section reports t_v0 / t per version and P, read as F-0239 settles, and the count of slow processes per version;
  - **pass** only if all hold: lean C1 has t_v0 / t ≥ 0.95 at both P; lean `pl-cheb-v0` (PL on v0's method) has t_v0 / t ≥ 0.90 at P = 75; no version other than v0 is slow in 2 or more of its 8 processes, while v0 is slow in at most 1;
  - the window records its start and end times and load averages, and only — tasks ran while it was open;
  - on a pass, WT-2 opens straight after. On a fail, nothing else is timed, and the section goes to the Team Lead (T-M3.3-40).

**T-M3.3-39: Write SPEC-TECH-001 v6.2 (new; D-0012)**
- Role: Architect · Size: S · Machine: — · Group: GS-lean (no compute; any time)
- Inputs: `01-spec/technical.md` v6.1; `findings/F-0225.md` (ruling); the D-0012 assignment list (not among my inputs)
- Output: `01-spec/technical.md` v6.2
- Depends on: none
- Done when: v6.2 carries what D-0012 assigns to it. From the F-0225 ruling I expect it to name the lean exports as the versions WT-2 and WT-P time, and to state the identity rule and the pre-check. It writes in no answer to Decisions 1 or 2. The Team Lead checks this done-when against the assignment list (T-M2.3-17). T-M3.3-10 depends on it, so that WT-2 is timed under the spec that names what it times.

**T-M3.3-40: Decide after a failed pre-check (Team Lead; contingent; new; added in v5.2)**
- Role: Team Lead · Size: S · Machine: — · Group: any, after WT-PC
- Inputs: the T-M3.3-38 section; `findings/F-0225.md`
- Output: a decision record: for example more engine work and a new pre-check, or another route
- Depends on: T-M3.3-38
- Done when: if the pre-check passed, this task closes at once. If it failed, the decision is recorded, and I re-plan WT-2 and WT-P to it. WT-2 does not open before that.
- (v5.3, D-0013; kept) The decision also covers the whole D-0013 Engineer run: whether WT-AA2 (T-M3.3-41), which times v0 only, still runs. If the two readings of T-M3.3-38 differ (F-0244 item 1), this task records the reading the Team Lead applies.

  The Team Lead did not list this task. I added it because the ruling keeps WT-2 closed on a fail but names no next step.

**T-M3.3-41: The reduced A/A run (WT-AA2) (new; D-0013)**
- Role: Engineer · Size: S · Machine: T · Group: **WT-AA2**, the first window of the D-0013 Engineer run, straight after a passed WT-PC (WT-pre)
- Inputs:
  - the D-0013 Engineer group A task, which sets this run's configurations and series counts. It was not among my inputs (F-0244 item 2);
  - the timing worker as changed for F-0186 and F-0187 (T-M3.3-30, reviewed in T-M3.3-31), and the slot exports of v0;
  - CALC-011 v3.1 (T-M3.3-32) and the WT-AA method of T-M3.3-25;
  - SPEC-TECH-001 (version in force) 11.1 rules 2, 2c, 3 and 4, and 11.6.1.
- Output: the A/A section that the group A task names, with every raw time kept. I expect a new section of `build/calcs/CALC-011-timing-calibration.ipynb`. **(v6) Ruled in D-0013 v2 (F-0244 item 2): the reduced WT-AA writes a CALC-007 section,** not a CALC-011 one. It may run after a failed pre-check, because it times v0 only. Status: **returned** (milestones.md v5; name-offset bound |g| ≤ 0.055, F-0246).
- Depends on: T-M3.3-38 passed (or T-M3.3-40 rules that this window runs); T-M3.3-30, T-M3.3-31, T-M3.3-32
- Done when:
  - the A/A series run in the rule-2c form, in the configurations and counts that the group A task sets: fresh worker pairs, alternating spawn order, and R's slot crossed with spawn order;
  - each series reports its median, Q1, Q3, RSE, n_s, spawn order and slot, and each configuration reports M, s_k, SE and the check of 11.6.1 (10), as in T-M3.3-25;
  - the analysis part can be executed on its own from the stored raw times (2.2, exception);
  - the notebook done-when of 2.2 holds;
  - the window records its start and end times and its load averages. Only — tasks ran while it was open, and WT-2 opens straight after it closes.

T-M3.3-3 to T-M3.3-7 have **returned** (D-0009; build-note-D-0009, F-0166). Their deliverables stood as below. Their review notes for T-M3.3-4 sit in the build note, and T-M3.3-9 carries them into CALC-007 (F-0166).

**T-M3.3-3: Implement candidate C1 (warm starts everywhere)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 11.4 (C1), 2.4
- Output: `build/prototypes/solver/c1/`
- Depends on: T-M3.3-1
- Done when:
  - warm starts are added only at the 11.4 sites, and only from the same loading;
  - two runs give bit-identical outputs;
  - the existing tests pass in the export.

**T-M3.3-4: Implement candidate C1a (adaptive per-loading bound)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 11.4 (C1a), 2.3, 2.4
- Output: `build/prototypes/solver/c1a/`
- Depends on: T-M3.3-3
- Done when:
  - each row has its own β_p, capped at the model's β, with the model's β as the fallback;
  - no row's bound or stopping rule reads another row, and code review in the CALC-007 method section confirms it;
  - the output is deterministic, and the existing tests pass.

**T-M3.3-5: Implement candidate C1b (float32 iteration with a float64 polish)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 11.4 (C1b)
- Output: `build/prototypes/solver/c1b/`
- Depends on: T-M3.3-3
- Done when:
  - a float32 copy of A⁻¹ is built once at model build;
  - the float64 steps run until the float64 stopping test holds;
  - the output is deterministic, and the existing tests pass.

**T-M3.3-6: Implement candidate C4 (batched Lanczos or LOBPCG)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 11.4 (C4)
- Output: `build/prototypes/solver/c4/`
- Depends on: T-M3.3-3
- Done when:
  - the method uses the symmetrised operator with full re-orthogonalisation, a deterministic start, per-row stopping and a flux rescaled to mean 1;
  - the existing tests pass.

**T-M3.3-7: Implement the combination candidates**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: T-M3.3-3 to T-M3.3-6
- Output: at least `build/prototypes/solver/c1a+c1b/`, plus any other combination the smoke runs suggest
- Depends on: T-M3.3-4, T-M3.3-5, T-M3.3-6
- Done when: each combination meets the same determinism, per-row and existing-test conditions as its parts.
- Changed in v3: the per-row-stopping variants moved to T-M3.6-2.

**T-M3.3-8: Write the independent class checks (changed in v4)**
- Role: Test Engineer · Size: L · Machine: — while drafting, then L · Group: D-0009, never inside a window
- Inputs: SPEC-TECH-001 v5 7.4, 7.5 (the box limit; the rodded-output open item with options A, B and C), 6.4 V-13, 6.6, 6.9; SPEC-BEH-001 v4 B-8.2, B-10.4; the B0 format; the adversarial set; CALC-008 (class S limits, when final); F-0142, F-0143
- Output: `build/prototypes/solver/class_check.py`, with its own tests in `build/prototypes/solver/test_class_check.py`
- Depends on: T-M3.1-3, T-M3.2-2, T-M2.8-9. The class S part uses the provisional limits until T-M3.4-3.
- Done when: given a candidate's saved outputs and those of the version it replaces, the script reports:
  - class N, S or outside, per key, case and state;
  - **three rodded-output modes (Decision 3, F-0153).** It gives the class S verdict under each option of the 7.5 open item, side by side, and chooses none:
    - A: rodded outputs judged at the replaced version's rod positions where the search step pattern differs, with those loadings listed;
    - B: strict 0.5% on every output as produced;
    - C: ARO and Haling powers only.

    `keff_rod` and `rod_x` keep their 7.5 rows in every mode;
  - **the per-loading cycle-length limit (F-0152).** `L_efpd` and `shortfall` are judged against the box limit of 7.5: the largest change `_cycle_length` gives over the 2^(S+1) corners of the ±2.0e-4 box around the replaced version's hot ARO k-eff values. The closed form is reported for explanation only;
  - **an optional V-13 check (Decision 1, F-0142, F-0143).** When asked, it runs V-13(a) of 6.4 on the candidate over the adversarial set and reports pass or fail per core and solve type, with the worst |Δk| and max |Δφ|. The V-13 result is reported apart from the class verdict and never changes it. Whether it gates a candidate is set by the spec once Decision 1 is answered (T-M3-4), so the script is the same whatever Pete chooses;
  - for a float32 candidate, class S unless the class N check passes in full at one and four BLAS threads and in reversed batch order (7.5, decision #13);
  - cap hits and rod searches that did not converge;
  - whether counts and costs are identical. `cost` and BWR-cost `s` are compared exactly (7.4, F-0150);
  - Kendall tau and top-10% overlap, with a flag when tau is below 0.99 or the overlap below 90% for a class S candidate (7.5).

  Its tests show that it flags each of the following:
  - a planted 21 pcm difference;
  - a planted 0.6% bundle-power difference;
  - a float32 candidate with no four-thread run;
  - a planted cycle-length change just above a loading's box limit;
  - a planted rodded-power change from a changed step pattern, which modes A, B and C judge differently as 7.5 describes;
  - a planted V-13 flux miss above 1e-4.
- Status: **returned** (D-0010 dispatches T-M3.3-9 and T-M3.6-3 on it). Decision 3 is re-posed (F-0175); T-M3.3-26 revises the modes.

**T-M3.3-26: `class_check.py` with the re-posed Decision 3 modes (new; F-0175, D-0010)**
- Role: Test Engineer · Size: M · Machine: — while drafting, then L · Group: G1, never inside a window
- Inputs: `build/prototypes/solver/class_check.py` and `test_class_check.py` (T-M3.3-8); Decision 3 as re-posed in D-0010 and `findings/F-0175.md` (I could not read F-0175); SPEC-TECH-001 v5.1 7.5; CALC-008 v2
- Output: `build/prototypes/solver/class_check.py` and `test_class_check.py` (revised)
- Depends on: T-M3.3-8
- Done when:
  - the script gives the class S verdict under each option of Decision 3 as re-posed, side by side, and chooses none;
  - every other check of T-M3.3-8 is unchanged, and its tests still pass;
  - for each re-posed option, a planted rodded-output case that the options judge differently is flagged as that option says;
  - it runs on saved outputs alone, with no new solves, so that T-M3.3-11 and T-M3.6-9 can apply it to the saved outputs of T-M3.3-9 and T-M3.6-3.

  It does not wait for Decision 3.
- Status: **returned** (D-0011 item 1). D-0011 item 4 refers to the revised script's five modes.

**T-M3.3-9: Run accuracy, robustness and rank agreement for every candidate (CALC-007, accuracy sections)**
- Role: Engineer · Size: L · Machine: H · Group: G3
- Inputs: T-M3.3-3 to T-M3.3-8; the regression cases (7.1, all control variants); the adversarial set; SPEC-TECH-001 v4 11.3 items 5 to 7, 7.7 seeds; `build/prototypes/solver/build-note-D-0009.md` (v5, F-0166)
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (method, accuracy, robustness and rank sections); saved outputs per candidate in `build/prototypes/solver/outputs/`
- Depends on: T-M3.3-7, T-M3.3-8
- Status: **dispatched** (D-0010). H; it pauses while WT-AA is open. T-M3.3-10 waits for it to return (v5.1).
- Done when:
  - **(v5, F-0166 option 1)** The CALC-007 method section carries the code-review note of build-note-D-0009 ("Code review: no row reads another row").
  - Every candidate has a class verdict from `class_check.py`. Class S verdicts are given under all three Decision 3 modes and marked provisional until T-M3.3-11. Cycle length is judged on the box limit.
  - Every candidate has the optional V-13 check run on the adversarial set, and the result is reported. It is not applied until T-M3.3-12.
  - Float32 candidates were also run at four BLAS threads and in reversed batch order.
  - Robustness counts are given per core.
  - Kendall tau and top-10% overlap are given for the 8-cycle P = 75 headline population, and for the 300 random loadings per core of 7.7.
  - Any rank-agreement flag has been raised to the Team Lead as a finding.

**T-M3.3-20: Rerun CALC-012 on every candidate (new; standing check, rule R2)**
- Role: Test Engineer · Size: M · Machine: L · Group: G3
- Inputs: CALC-012 v2 (T-M3.2-12), the batch set, the candidate exports (T-M3.3-3 to T-M3.3-7)
- Output: CALC-012 v2, later sections: one per candidate, each naming its export (v5: sections of v2, not a new version)
- Depends on: T-M3.3-7, T-M3.2-12 (v5; was T-M3.2-8)
- Done when: each candidate has the 6.9 item 3 tables and an R2 verdict (not worse than v0, per key and in rank flips beyond tolerance), computed by the R2 function of the v0 sections.
- Status: **returned** (CALC-012 v2; results in F-0193). The Team Lead ruled C1a and C1a+C1b not admissible; C1 and C1b are settled on CALC-012 v3 (T-M3.2-14, T-M3.3-34).

**T-M3.3-10: Run the CALC-007 default timing grid (paired) (changed in v5.1)**
- Role: Engineer · Size: L · Machine: T · Group: **WT-2**, one window (v5.1, D-0011; it starts the M3.3 session)
- (v5.1) No **Waits for** mark: its start no longer waits for Decision 1 (D-0011 item 2). It runs on the assumption that Pete does not choose "fix now" (option C). If he does, I re-plan M3.3 and M3.6, and this task and T-M3.6-5 are run again (T-M3-4).
- **(v5.2, D-0012; F-0225 ruling) WT-2 times the lean exports, and opens only on a passed pre-check.**
  - The candidates timed are the lean `c1`, `c1b` and `c4` of T-M3.3-35, from their slot exports, not the D-0009 exports (which stay unchanged and are not timed in WT-2). v0 is unchanged.
  - WT-2 opens straight after WT-PC (T-M3.3-38), with no computation between them, and only if the pre-check passed. If it failed, WT-2 stays closed until the Team Lead decides (T-M3.3-40).
  - Wherever the inputs and done-when below say C1, C1b, C4 or `c1`, `c1b`, `c4`, read the lean exports.
  - A lean export that was not bit-identical to its D-0009 export may be timed before its full recheck (T-M3.3-36) ends. Its timing counts toward selection only once that recheck has passed.
- **(v5.3, D-0013; decision #14) WT-2 times lean C4 only, reduced, in the D-0013 Engineer run.**
  - C4 is the only admissible candidate. C1 and C1b are not timed in this or any other window. Their pre-check ratios (T-M3.3-38) are information.
  - WT-2 is the second window of one Engineer run: WT-AA2 (T-M3.3-41), then WT-2, then WT-P (T-M3.6-5), with no computation between them.
  - The configurations, series counts and time budget are as the D-0013 Engineer group A task reduces them (F-0244 item 2). Where the done-when below names C1, C1b, three candidates, interleaving between candidates, the 24 judged configurations or the 2,292 s plan, the group A task's reduced set holds instead. Every other done-when item (series design, what each configuration reports, replacement series, the window record, rule 8) still holds.
  - Pete did not choose option C, so the re-run clause above does not apply.
- Inputs:
  - the timing worker as changed for F-0186 and F-0187 (T-M3.3-30), with QA's review (T-M3.3-31);
  - the slot exports of v0, `c1`, `c1b` and `c4` (T-M3.3-30);
  - SPEC-TECH-001 v6: 11.1 rules 2 to 2c, 3, 5 and 6 (the rule 2a values; the k × n_s table of rule 2b; export slots crossed with spawn order; the window rule); 11.3 (the default grid, without the long-run cell; the budget); 11.6.1, including (10) and (12);
  - `findings/F-0193.md` (the candidate set);
  - the D-0010 notes section 3 (the timing session).
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (timing sections, items 1 to 4)
- Depends on: T-M3.3-9, T-M3.6-3 (so the machine is free), T-M3.3-18, T-M3.3-30, T-M3.3-31, T-M3.6-4. (v5.1: T-M3-4 dropped.) (v5.2) T-M3.3-38 passed (or T-M3.3-40 rules that WT-2 opens), T-M3.3-35, T-M3.3-37, T-M3.3-39. (v5.3) T-M3.3-41 (WT-AA2 closed); the D-0013 Engineer group A task.
- Done when:
  - **Candidates (v5.1, F-0193 ruling).** WT-2 times C1, C1b and C4. C1a and C1a+C1b are not timed: they are not admissible.
  - **One window (v5.1, v6 11.1 rule 2c).** All three candidates run in WT-2. Their series are interleaved: series 1 of each candidate, then series 2 of each, and so on. The candidates run in the same order in every configuration. Each candidate's series runs against its own fresh v0 worker, so each candidate has its own v0 series in the window.
  - Each candidate has its series in each of the 24 judged configurations of the default grid. Each judged configuration runs the k × n_s of the v6 11.1 rule 2b table, with at least 3 series where a threshold is judged (F-0181). The other 13 configurations run one series each. If a configuration cannot reach its k, the notebook states the resolving power it reached (2 × SE).
  - **Series design (v6, F-0186, F-0187).** Each series runs in its own fresh worker pair. The worker started first warms up first. Spawn order and R's export slot follow the fixed cycle of four series of 11.1 rule 2c.
  - Each configuration reports what 11.1 rule 2c lists: the window; k; n_s per series; each series' spawn order, R's slot, median, Q1, Q3 and RSE; M; s_k; SE; the interval M ± 2 × SE; the check of 11.6.1 (10); and the slot difference D of 11.6.1 (12), with each version's own statistics. The rule (a) and (b) verdicts are read from the interval. A failed check of (10), or |D| above 2 × its standard error, is listed for the Team Lead.
  - A series above the stability limit is replaced once by a fresh series in the same window (rule 2c). Every flagged or unresolved configuration is listed for T-M3.3-19.
  - The window records its start and end times and its load averages. Only — tasks ran while it was open.
  - **Time against plan (v5.1, D-0011 item 7).** The timed time per candidate is stated against v6's planned figures: 2,292 s per candidate, 2,332 s with the one instrumented profile run, and the cap of 2,500 s (11.3). The 2,292 s includes the candidate's 11.7 headline series (86 s), which runs in WT-P and only for C1. If unplanned time (replacement series, rule 3 reruns) would take a candidate past 2,500 s, unjudged information runs are dropped first, before precision is cut (11.3).
  - One instrumented profile run per candidate is made in the window (11.3).
  - **Default-thread runs are not in WT-2** (v6 11.1 rule 6). They run once, for v0 and the selected candidate, in WT-3 (T-M3.3-13).
  - P = 1 on each core is reported in the summary next to the headline (11.3 item 2; F-0135).
  - Rule 8 is applied.

**T-M3.3-19: Decide on flagged and unresolved configurations (contingent)**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: the CALC-007 timing sections
- Output: a decision record per configuration: judge on the rerun's medians, rerun later in its own window, or leave the dependent call open
- Depends on: T-M3.3-10
- Done when: every flagged or unresolved configuration has a decision. If there are none, this task closes at once. A "rerun later" gets its own timing window before T-M3.3-12.

**T-M3.3-11: Judge class S against the final limits (changed in v5.1)**
- Role: Engineer · Size: S · Machine: L · Group: G3, never inside a window
- (v5.1) No **Waits for** mark: Decision 3 is withdrawn (D-0011).
- Inputs: the saved outputs from T-M3.3-9; the revised `class_check.py` (T-M3.3-26) with its five modes; the final 7.5 limits (T-M3.4-3) and the five-mode rule of SPEC-TECH-001 v6.1 7.5 (T-M3.3-33)
- Output: the CALC-007 accuracy section (updated)
- Depends on: T-M3.3-9, T-M3.3-26 (v5), T-M3.4-5, T-M3.3-33 (v5.1); T-M3.3-36 (v5.2)
- (v5.3, D-0013) Only C4's verdict counts toward selection (decision #14). The C1 and C1b verdicts are kept for the record only; the Team Lead may drop them (F-0244 item 4).
- (v5.2, D-0012) The verdicts apply to the lean exports that WT-2 times. Where T-M3.3-36 found a lean export bit-identical to its D-0009 export, the verdict on the D-0009 saved outputs carries over (F-0225 identity rule). Where it did not, the verdict is given on the lean export's own saved outputs from T-M3.3-36's full recheck.
- Done when:
  - for C1, C1b and C4, the revised `class_check.py` gives the class S verdict under each of the five modes, on the saved outputs, with the confirmed limits. No solve is rerun;
  - a class S verdict is recorded as final only where all five modes give it (v6.1 7.5);
  - any candidate whose verdict differs between modes is listed, with the modes and the outputs that differ, for the Team Lead (T-M3-6). Its class S verdict stays open;
  - C1a and C1a+C1b keep their provisional verdicts for the record, marked not admissible (D-0011);
  - the "provisional" note is removed from every final verdict.

**T-M3.3-12: Select a method (provisional)**
- Role: Engineer · Size: S · Machine: — · Group: G4
- (v5.3, D-0013) No **Waits for** mark: Decision 1 is answered (decision #14, option B). (v5.1: it no longer waits for Decision 3, which is withdrawn.)
- Inputs: CALC-007; CALC-012 v3 (T-M3.2-14); SPEC-TECH-001 11.3 proceed rule (a) to (d), 11.5, 11.6.1, in the spec version that carries decision #14 (T-M3-4). (v5.3: the admission call T-M3.3-34 is superseded.)
- Output: a selection draft in the CALC-007 Conclusions
- Depends on: T-M3.3-10, T-M3.3-11, T-M3.3-19, T-M3.3-20, T-M3-4 (spec part). (v5.3: T-M3.3-34 dropped; superseded.)
- Done when:
  - (v5.3) Only admissible candidates are considered: C4 alone (decision #14). C4 counts only if it passes V-13 on the adversarial set outright, as the spec states it after decision #14.
  - The 11.5 steps are applied in order with the F-0080 B bars: class N median ≥ 1.1, class S median ≥ 1.3, and in both the whole two-standard-error interval above 1.0 (r_lo > 1.0; v5, F-0157). A class S verdict counts only where T-M3.3-11 recorded it as final.
  - Rule (b) is applied on the 560 and 764 cores, on the interval. On 8 cycles it is judged on the default grid's two 8-cycle P = 16 configurations; the long-run cell gives no rule (b) verdict (F-0199 option 2). Rule (c) is applied with CALC-012 R2 as v6.1 6.9 states it. Rule (d) is applied, together with the V-13 condition as the spec states it after Decision 1.
  - (v5.3) The v5.1 clause on a C1 or C1b pick with a near-miss excess (B-10.7, F-0193 ruling) is dropped: neither can be picked.
  - No selection rests on an undecided flagged or unresolved configuration.
  - The draft names one candidate or "v0 stays". It also says whether the selection would change if P = 1 on each core had a no-clear-slowdown bar under rule (b)'s thresholds (F-0135 option B), and which candidate it would then be.

**T-M3.3-13: Time the long-run cell and the default-thread runs, for information (changed in v5.1; F-0199 option 2)**
- Role: Engineer · Size: M · Machine: T · Group: **WT-3**
- Inputs: the selection draft; the timing worker (T-M3.3-30) and the slot exports of v0 and the selected candidate; SPEC-TECH-001 v6 11.1 rule 6 (default-thread runs) and 11.3 (the long-run cell: 8 cycles; 560 and 764 cores; P = 64, 75 and 256), with the F-0199 option 2 text that v6.1 writes into 11.3 (T-M3.3-33); `findings/F-0199.md`
- Output: the CALC-007 long-run section and default-thread table, both marked "information only"
- Depends on: T-M3.3-12, T-M3.3-33 (v5.1)
- Done when:
  - the long-run cell is timed, paired, for v0 and the selected candidate, **one series per configuration**, in about 44 minutes. It is reported for information only: no rule (b) verdict is read from it (F-0199 option 2);
  - the section says that rule (b) on 8 cycles is judged on the default grid's two 8-cycle P = 16 configurations (T-M3.3-10);
  - the default-thread runs of the one-cycle grid (11.1 rule 6: 1 warm-up and 7 repeats, no minimum time, no stability rule) are made once, for v0 and the selected candidate, in the same window, in about 5 minutes, and reported in their own table for information only;
  - the window records its start and end times and its load averages, and only — tasks ran while it was open;
  - (v5.3, D-0013) if v0 stays, the task is marked **not needed** and WT-3 does not open. (The v5.1 clause "unless the Team Lead asks for v0's default-thread runs alone" is dropped.) If the two F-0135 options select different candidates, both are timed.

**T-M3.3-14: Write the CALC-007 Conclusions**
- Role: Engineer · Size: S · Machine: — · Group: G5
- Inputs: all CALC-007 sections, including the M3.6 section (T-M3.6-5)
- Output: CALC-007 final
- Depends on: T-M3.3-13, T-M3.6-5. (v5.3) If T-M3.3-13 is not needed (v0 stays), T-M3.3-12 takes its place.
- Done when:
  - The notebook done-when of 2.2 holds.
  - The Conclusions give the selection and its class, with the evidence for every proceed-rule item, or the statement that v0 stays, with the timings (B-10.3).
  - They state the class S outlook openly (11.3).
  - They give the P = 1 result under both F-0135 options.
  - (v5.1) They say that the long-run cell and the default-thread runs are information only (F-0199 option 2; 11.1 rule 6), and that C1a and C1a+C1b were not timed because they are not admissible (F-0193).
  - (v5.3) They say that C1 and C1b were not timed in a window because decision #14 makes them inadmissible, and they quote their pre-check ratios as information. If v0 stays, they say that WT-3 did not run.

**T-M3.3-15: Rerun CALC-007**
- Role: QA Reviewer · Size: L · Machine: T · Group: **WT-4**
- Inputs: CALC-007 final (including the M3.6 cost section)
- Output: a QA rerun record for CALC-007
- Depends on: T-M3.3-14
- Done when, on the same machine:
  - iteration and solve counts repeat exactly;
  - every class verdict repeats;
  - every judged median ratio repeats within its 2 × RSE (11.6.1), and the M3.6 cost verdict repeats;
  - the selection under 11.5 does not change.

**T-M3.3-16: Decide whether to proceed to M4.6**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- (v5.3, D-0013) No **Waits for** mark: Decision 1 is answered (decision #14, option B).
- Inputs: CALC-007 final, the T-M3.3-15 record, decision #14 as the spec carries it (T-M3-4)
- Output: a decision record; M3.3 marked done
- Depends on: T-M3.3-15, T-M3-4
- Done when: the decision is one of these:
  - proceed to M4.6 as class N (step 1a, after M4.4);
  - proceed to M4.6 as class S (step 3, after M4.5);
  - keep v0 and skip M4.6.

  If the F-0135 options select differently and Pete has not answered, the record names both outcomes, and the M3 gate settles it.

### M3.6: per-loading convergence prototype (F-0021, decision #13) (new)

Per-loading convergence ("PL") is the per-row stopping of SPEC-TECH-001 v4 2.5, behind the prototype seam of M3.3. It is judged by the class S limits of 7.5, CALC-012 rule R3 (round-off level) and the cost rule of 11.7 (median paired cost ratio ≤ 1.05). The Team Lead adopts it only if it also does not delay the final version.

**T-M3.6-1: Confirm the local goal**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: milestones.md v4 M3.6, SPEC-TECH-001 v5 2.5, 11.7
- Output: note in the dispatch
- Depends on: none (v4: the step order it waited for is ruled, F-0147)
- Done when: the goal and acceptance criteria are restated. If D-0009 restated them when it sent T-M3.6-2, this task closes at once.

**T-M3.6-2: Implement PL variants behind the prototype seam**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 2.5 (rules 1 to 5), 2.4; `build/prototypes/solver/`
- Output: `build/prototypes/solver/pl-cheb-v0/`, and `pl-<candidate>/` for each candidate of T-M3.3-3 to T-M3.3-7 that has no per-row stopping of its own (C4 already stops per row, so its PL variant is C4 itself, and it is recorded as such)
- Depends on: T-M3.3-1, T-M3.3-7, T-M3.6-1
- Done when:
  - each variant stops each row on its own test and compacts the active rows;
  - each variant has a per-row cap flag;
  - public `power_iteration`, `solve_core` and the importance solve are untouched;
  - outputs are deterministic, and the existing tests pass in each export;
  - a code-review note in the CALC-007 M3.6 section confirms that no row's test reads another row.
- Status: **returned** (D-0009; build-note-D-0009). The code-review note is in the build note. T-M3.6-3 carries it into the CALC-007 M3.6 section (F-0166).

**T-M3.6-3: Run the class S check on every PL variant**
- Role: Test Engineer; Engineer (v5, F-0166: copies the code-review note into the M3.6 section) · Size: M · Machine: H · Group: G3
- Inputs: `class_check.py`; the PL exports; the regression cases and the adversarial set; `build/prototypes/solver/build-note-D-0009.md` (v5)
- Output: saved outputs in `build/prototypes/solver/outputs/pl-*/`; class verdicts (provisional) and the code-review note in the CALC-007 M3.6 section
- Depends on: T-M3.6-2, T-M3.3-8, T-M3.3-9 (v5: D-0010 dispatches it after T-M3.3-9)
- Status: **dispatched** (D-0010); it starts after T-M3.3-9 returns. H; it pauses while WT-AA is open. T-M3.3-10 waits for it to return (v5.1).
- Done when:
  - each PL variant is judged against its own method without PL, with cap hits and lost rod-search convergence counted;
  - class S verdicts are given under all three Decision 3 modes, with cycle length on the box limit, and are provisional until T-M3.6-9;
  - the optional V-13 check is run and reported;
  - **(v5, F-0166 option 1)** the CALC-007 M3.6 section carries the code-review note of build-note-D-0009 ("Code review: no row reads another row").

**T-M3.6-4: Rerun CALC-012 on every PL variant (rule R3)**
- Role: Test Engineer · Size: S · Machine: L · Group: G3
- Inputs: CALC-012 v2 (T-M3.2-12), the batch set, the PL exports
- Output: CALC-012 v2, later sections: one per PL variant, each naming its export (v5: sections of v2, not a new version)
- Depends on: T-M3.6-2, T-M3.2-12 (v5; was T-M3.2-8)
- Done when: each variant has the 6.9 item 3 tables and an R3 verdict (round-off level), computed by the R3 function of the v0 sections.
- Status: **returned** (CALC-012 v2; F-0193): `pl-cheb-v0`, `pl-c1`, `pl-c1a` and C4 meet R3; `pl-c1b` and `pl-c1a+c1b` fail it and cannot be adopted (D-0011). CALC-012 v3 reruns R3 under the v6.1 tolerances (T-M3.2-14).

**T-M3.6-9: Judge the PL variants against the final class S limits (changed in v5.1)**
- Role: Test Engineer · Size: S · Machine: L · Group: G3, never inside a window
- (v5.1) No **Waits for** mark: Decision 3 is withdrawn (D-0011).
- Inputs: the T-M3.6-3 outputs; the revised `class_check.py` (T-M3.3-26) with its five modes; the final 7.5 limits (T-M3.4-3) and the five-mode rule of SPEC-TECH-001 v6.1 7.5 (T-M3.3-33)
- Output: the CALC-007 M3.6 section (updated)
- Depends on: T-M3.6-3, T-M3.3-26 (v5), T-M3.4-5, T-M3.3-33 (v5.1); T-M3.3-36 (v5.2)
- (v5.2, D-0012) As in T-M3.3-11: for lean `pl-cheb-v0` and lean `pl-c1`, the verdict carries over where T-M3.3-36 found them bit-identical to their D-0009 exports, and is given on their own saved outputs where it did not.
- Done when:
  - for `pl-cheb-v0` and `pl-c1` (and C4, its own PL variant), the revised `class_check.py` gives the class S verdict under each of the five modes, on the saved outputs, with the confirmed limits. No solve is rerun;
  - a class S verdict is recorded as final only where all five modes give it (v6.1 7.5);
  - any variant whose verdict differs between modes is listed, with the modes and the outputs that differ, for the Team Lead (T-M3-6). Its class S verdict stays open;
  - `pl-c1b`, `pl-c1a` and `pl-c1a+c1b` keep their provisional verdicts for the record: they cannot be adopted (R3, or their method is not admissible; F-0193).

**T-M3.6-5: Time the cost of PL (paired, in WT-P) (changed in v5.1)**
- Role: Engineer · Size: S · Machine: T · Group: **WT-P** (straight after WT-2)
- Inputs: the timing worker as changed for F-0186 and F-0187 (T-M3.3-30, reviewed in T-M3.3-31); the slot exports of `pl-cheb-v0`, v0, `pl-c1` and `c1` (T-M3.3-30); SPEC-TECH-001 v6: 11.1 rules 2b and 2c (the k × n_s table, export slots, the window rule), 11.6.1 (including (10) and (12)), and 11.7 (item 2 takes the headline values, 4 × 65); `findings/F-0193.md`
- Output: the CALC-007 section "M3.6: per-loading convergence cost (11.7)" (F-0148, confirmed)
- (v5.2, D-0012; F-0225 ruling) The PL versions timed are the lean `pl-cheb-v0` and lean `pl-c1` of T-M3.3-35, and item 2's reference is the lean `c1`, each from its slot exports. v0 is unchanged. Wherever this task names `pl-cheb-v0`, `pl-c1` or `c1`, read the lean exports. A lean export not bit-identical to its D-0009 export counts toward adoption only once its full recheck (T-M3.3-36) has passed.
- Depends on: T-M3.3-10, T-M3.6-2, T-M3.3-31 (v5.1); T-M3.3-35, T-M3.3-38 (v5.2); the D-0013 Engineer group A task (v5.3)
- **(v5.3, D-0013) WT-P is reduced, as the third window of the D-0013 Engineer run.**
  - WT-P runs straight after WT-2 in the same Engineer run (WT-AA2, WT-2, WT-P). Its series and counts are as the D-0013 Engineer group A task reduces them (F-0244 item 2). Where the done-when below names other counts, the group A task's counts hold.
  - **No 11.7 item 2 series.** C1 is not admissible and is not timed in a window (decision #14), so `pl-c1` against `c1` is not run. C4 is its own PL variant. The item 1 series (lean `pl-cheb-v0` against v0) stays, together with any item 3 series that the group A task keeps.
  - The series runs now under F-0240's working assumption (option A). Pete's answer changes only T-M3.6-8, not this task.
- Done when:
  - WT-P opens straight after WT-2 closes, with no other computation between them;
  - the judged series of 11.7 item 1 is timed: `pl-cheb-v0` against v0 at the headline, paired, 4 × 65;
  - **(v5.1) the series of item 2 is PL on C1 only:** `pl-c1` against `c1` at the headline, 4 × 65. C4 has no PL variant (it already stops per row), and PL on C1b fails R3 (F-0193), so neither gets an item 2 series;
  - the information series of item 3 are timed, one series each: 560 and 764 at P = 75, and P = 1 on each core;
  - every pair of versions that 11.7 compares runs inside WT-P (v6 11.1 rules 2c and 5);
  - each comparison runs as k series of fresh worker pairs, with spawn order and R's slot on the cycle of four of rule 2c. It reports each series' spawn order, R's slot, median, Q1, Q3 and RSE; the cost ratio c = M and its interval [c_lo, c_hi] = M ∓ 2 × SE (11.6.1 (3)); the check of 11.6.1 (10); and the slot difference D (11.6.1 (12)). The verdict is read from the interval: within (c ≤ 1.05), clearly over (c_lo > 1.05) or unresolved. Any saving is reported as such;
  - if a comparison cannot reach its k within the window (R10), the section states the smallest cost it can resolve (2 × SE);
  - the window records its start and end times and its load averages, and only — tasks ran while it was open.

**T-M3.6-6: Decide on unresolved PL cost series (contingent)**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: the T-M3.6-5 section
- Output: a decision record per unresolved series
- Depends on: T-M3.6-5
- Done when: every unresolved series has a decision. If there are none, this task closes at once.

**T-M3.6-7: QA rerun of the PL evidence outside the timing window**
- Role: QA Reviewer · Size: S · Machine: L · Group: G4
- Inputs: the PL sections of CALC-012 and CALC-007 (class verdicts)
- Output: a QA rerun record
- Depends on: T-M3.6-4, T-M3.6-9
- Done when: the R3 tables repeat exactly and every class verdict repeats. QA reruns the cost series in T-M3.3-15.

**T-M3.6-8: Adopt per-loading convergence or record option C**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- **Waits for: F-0240 only (v5.3, D-0013)**, the scope of decision #14: is PL judged by its own decision #13 rule (option A), or must it also pass V-13 outright (option B)? Until v5.2 this task waited for Decision 2 if PL failed its adoption rule. That wait is removed. If PL fails and Decision 2 is still open, the record names option C, and T-M3-5 supplies its wording later (F-0244 item 5). (v5.1: Decision 3 is withdrawn. The class S condition uses the five-mode rule through T-M3.6-9.)
- (v5.1) PL on C1b cannot be adopted (R3, F-0193). If T-M3.3-16 selects C1b, the record says so and applies 2.5 to that case. If it selects C4, the record notes that C4 already stops per row.
- Inputs: the M3.6 sections of CALC-007 and CALC-012, the T-M3.6-6 and T-M3.6-7 records, the T-M3.3-15 record, the T-M3.3-16 decision (which series is judged: 11.7 item 2); if PL fails its rule, Pete's answer to Decision 2 as the spec carries it (T-M3-5)
- Output: a decision record: adopt, with the method it lands on and its place after M4.5 or after a class S M4.6; or option C, worded as Decision 2's answer sets it
- Depends on: T-M3.6-6, T-M3.6-7, T-M3.3-15, T-M3.3-16; T-M3-14 (Pete's answer to F-0240; v5.3). (v5.3: T-M3-5 dropped as a dependency.)
- Done when: the decision applies all four conditions of 2.5 (class S limits, R3, cost ≤ 1.05 on the interval of 11.6.1, no delay to M4.12), each with its evidence. (v5.3) Under F-0240 option B it also applies V-13 outright; `Lv` does not pass outright (F-0240), so the record is then option C.

**T-M3.6-V: Finder confirmations for M3.6 findings**
- Role: the finder of each finding raised in M3.6 · Size: S · Machine: — · Group: G6
- Output: each finding closed by its finder
- Depends on: T-M3.6-7
- Done when: no M3.6 finding is open unless the Team Lead has deferred it.

**T-M3.6-10: Accept M3.6**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- Inputs: all M3.6 outputs
- Output: M3.6 marked done
- Depends on: T-M3.6-8, T-M3.6-V
- Done when: the M3.6 acceptance criteria hold.

### M3.5: package-split prototype (risk R8, AC-15, AC-2)

All M3.5 tasks are light compute or none, and none runs inside a timing window. F-0125 A and F-0126 A are decided. T-M3.5-1 to T-M3.5-5 have **returned** (D-0008; milestones.md v4: bit-identical, callers pass). T-M3.5-6 and T-M3.5-9 are **dispatched** (D-0009).

**T-M3.5-1: Export main and the CPGA code into the workspace**
- Role: Engineer · Size: S · Machine: L · Group: G0 (returned)
- Inputs (corrected in v4, F-0159): `repo:` main at the B0 commit `2de313f9`; the CPGA code at commit `8f657667efee` (PR 10 head; the CPGA branch tip as `git ls-remote` reported it). It is already in the local object store as the second parent of the B0 merge commit, and its tree equals the B0 commit's tree. Not the remote-tracking ref `origin/claude/project-thread-iijlec`, which is stale (`89e4ec68e567`, CPGA spec only).
- Output: `build/prototypes/split/` and `build/prototypes/cpga/`, each with `COMMIT.txt`
- Depends on: T-M3.1-3
- Done when:
  - both exports match their recorded commits, and `build/prototypes/cpga/COMMIT.txt` names `8f657667efee` and why;
  - only `git archive` and `git show` were used, with no fetch;
  - `git status` in the repository shows no change and no ref moved.
- Status: **returned** (D-0008). The Engineer exported `8f657667efee`, as F-0159 records, so the delivered export already meets the corrected input.

**T-M3.5-2: Apply the split in the export**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 2.1, 9.1 to 9.7, 9.11; `build/prototypes/split/`
- Output: in `build/prototypes/split/`:
  - `toybwr/__init__.py`, `model.py`, `cli.py`, `__main__.py` and `data/`;
  - the adapter `ssga/bwr_toy.py`;
  - `ssga/data/` as byte-identical copies;
  - `split.patch`.
- Depends on: T-M3.5-1
- Done when:
  - `toybwr/model.py` holds v0's model code moved without change, apart from imports. Its module docstring is the neutral one of 9.11, with the harness paragraph moved to the adapter.
  - The adapter holds every name of the 9.4 completeness list and nothing from the 9.3 "must not" list.
  - No file under `toybwr/` imports `ssga`.

**T-M3.5-3: Write the split tests from the spec**
- Role: Test Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v4 7.3, 9.2, 9.4, 9.6 to 9.8, 10.1, 10.2; B0
- Output:
  - in `build/prototypes/split/toybwr/tests/`: `__init__.py`, `conftest.py`, `test_isolation.py`, `test_regression.py`;
  - in `build/prototypes/split/tests/`: `test_bwr_toy_adapter.py` (with the "no warning" check of F-0126 A and the `_f_cost`/`_f_margin` key-equality test of 10.2), `test_bwr_toy_data_copies.py`, `test_toybwr_suite.py`.
- Depends on: T-M3.5-1. Written from the spec alongside T-M3.5-2. (v4: T-M2.8-8 dropped; the step order is ruled.)
- Done when: every row of 9.4, every check of 9.2, 9.7 and 9.8, the `model()` rule of 9.3 and the objective-equality rule of 9.11 has a test, and each test names its spec item.

**T-M3.5-4: Show every B0 case is bit-identical through both names and both data folders**
- Role: Test Engineer · Size: S · Machine: L · Group: G3
- Inputs: B0; T-M3.5-2 and T-M3.5-3 outputs
- Output: `build/prototypes/split/bit-identity.md`
- Depends on: T-M3.5-2, T-M3.5-3, T-M3.1-4
- Done when:
  - `np.array_equal` holds on every array of every B0 case, through both names and both data folders;
  - both CLIs give byte-identical standard output equal to the B0 text, and the same `model:`/`error:` lines and exit codes where 9.7 applies.

**T-M3.5-5: Run every caller on the split**
- Role: Test Engineer · Size: M · Machine: L · Group: G3
- Inputs: `build/prototypes/split/`, `build/prototypes/cpga/` (the export of commit `8f657667efee`, F-0159), `log/external/cpga-interface-usage.md` (EXT-CPGA-001), SPEC-TECH-001 v4 9.6, 9.9
- Output: `build/prototypes/split/callers-check.md`
- Depends on: T-M3.5-2, T-M3.5-3
- Done when, with short settings:
  - the three existing test files pass unchanged;
  - `benchmarks/run_bwr_benchmark.py run` works with pool workers under the default start method and under `spawn`;
  - `benchmarks/run_reference_ga.py` works with two seeds on two workers;
  - the CPGA calls of commit `8f657667efee` (`ssga/cpga.py`, `ssga/pairlog.py`, `benchmarks/run_cpga.py`, `tests/test_cpga.py`) run unchanged on the split, and the note lists them with the commit;
  - the 9.6 pickle round trips work;
  - the adapter, data-copy and isolation tests pass, and `python -m pytest toybwr/tests` passes with `ssga` blocked.

**T-M3.5-6: Independent review of the split prototype**
- Role: QA Reviewer · Size: S · Machine: — (reading), L (test reruns) · Group: G2 (reading), G3
- Inputs: `split.patch`, the T-M3.5-3 tests, SPEC-TECH-001 v4 9.3 to 9.5
- Output: `build/prototypes/split/review-qa.md`
- Depends on: T-M3.5-2, T-M3.5-3
- Done when: QA confirms that the patch moves code without change, that the adapter matches 9.3 including the "must not" list, and that the tests cover every 9.4 row. Any gap is a finding.

**T-M3.5-9: Optimizer-neutral review of the `toybwr` interface on the prototype (new; decision #12 (3))**
- Role: QA Reviewer · Size: S · Machine: — · Group: G3
- Inputs: `build/prototypes/split/toybwr/`, SPEC-TECH-001 v4 9.11, SPEC-BEH-001 v4 B-12.10, B-12.11
- Output: `build/prototypes/split/review-optimizer-neutral.md`
- Depends on: T-M3.5-2
- Done when: each row of the 9.11 table is checked on the prototype, and any GA term, GA state or generational assumption in new `toybwr` text is raised as a finding to the Engineer. Frozen names are listed as frozen, not as findings.

**T-M3.5-10: Confirm F-0159 (finder) (new)**
- Role: Engineer · Size: S · Machine: — · Group: D-0009 group E
- Inputs: `findings/F-0159.md` (with my Resolution), this file v4 (rule 2.1 item 1, T-M3.5-1, T-M3.5-5, T-M4.10-9, T-M4.9-3, T-M4.9-11)
- Output: status in F-0159
- Depends on: T-M2.3-9
- Done when: F-0159 is closed, or reopened with a reason.
- Status: **dispatched** (D-0009 group E).

**T-M3.5-7: Finder confirmations for M3.5 findings**
- Role: the finder of each M3.5 finding · Size: S · Machine: — · Group: G3
- Depends on: T-M3.5-4, T-M3.5-5, T-M3.5-6, T-M3.5-9, T-M3.5-10
- Done when: no M3.5 finding is open unless the Team Lead has deferred it. If there are none, this task closes at once.

**T-M3.5-8: Proceed decision for M4.10; accept M3.5**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Inputs: the T-M3.5-4 to T-M3.5-7 and T-M3.5-9 outputs
- Output: a decision record; M3.5 marked done
- Depends on: T-M3.5-4, T-M3.5-5, T-M3.5-6, T-M3.5-7, T-M3.5-9
- Done when: the M3.5 acceptance criteria hold, including the optimizer-neutral review, and the decision is "proceed to M4.10" or "re-plan" (R8).

### M3 gate

**T-M3-1: Write the full-build proposal**
- Role: Team Lead · Size: M · Machine: — · Group: G6
- Inputs: the M3.1 to M3.6 outputs; the briefing prep (T-M3-10, v5.1)
- Output: the M3 gate proposal
- Depends on: T-M3.1-8, T-M3.2-7, T-M3.4-5, T-M3.3-16, T-M3.5-8, T-M3.6-10, T-M3-10 (v5.1)
- Done when: the proposal states:
  - the solver result, and the selection under both F-0135 options if they differ;
  - Pete's answers to Decisions 1 and 2, and the spec version that carries each (T-M3-4, T-M3-5); that Decision 3 was withdrawn (D-0011), and any case re-posed under T-M3-6;
  - (v5.3) Pete's answer to F-0240 (T-M3-14), or that it is still open;
  - (v5.3) the v5.1 item "any B-10.7 question from the C1 or C1b admission" is dropped: T-M3.3-34 is superseded;
  - the per-loading convergence decision and the split result;
  - the M4 path: which internal steps, in which order, with dev.N in landing order;
  - the expected date of M4.12 (R12);
  - any customer-owned findings from M3.

  (v5.3, D-0013) The Team Lead does T-M3-13 (milestones.md v5) in the same run as this task.
- Status (v6): **done** (D-0014; milestones.md v5: full-build proposal and C17 briefing presented).

**T-M3-2: Refine the M4 tasks**
- Role: Planner · Size: M · Machine: — · Group: G6
- Inputs: the M3 gate proposal, this file, any component specs that exist
- Output: the next version of `02-plan/tasks.md` (v6 or later), with a change summary at the top
- Depends on: T-M3-1; T-M3-13 (v5.2)
- Done when:
  - every M4 task has full detail;
  - only the chosen path is left (M4.6 class N, class S or skipped; M4.11 or option C);
  - the timing windows are reconfirmed.
- Status (v6): **done** by this version (D-0014): only the lean path of milestones.md v5 3a is left; every M4 task has inputs, output, done-when, depends-on, size, Est. h and a machine or window mark; the windows and the critical path are in 6.13.

**T-M3-3: Present the M3 gate to Pete**
- Role: Customer Liaison · Size: S · Machine: — · Group: G6
- Inputs: the M3 gate proposal, the CALC-007 Conclusions
- Output: a gate record in `log/decisions.md`
- Depends on: T-M3-1
- Done when: Pete's answer is recorded. M4 starts only after it.
- Status (v6): open (D-0014 card). Every M4 task waits for it.
- (v6.1) Section 6.13 counts the schedule from an authorisation at 23:30 UTC on 1 December, as the Team Lead set it in D-0015. On Pete's answer, the Team Lead writes D-0016 (the M4 start) from this version.
- Status (v6.2): **done.** Pete chose gate option B at T0 = 23:15 UTC on 1 December (decision #16): proceed without per-loading convergence. Section 6.13 counts from T0.

**T-M3-4: Handle Pete's answer to Decision 1 (F-0142, F-0143) (new)**
- Role: Team Lead (records); Architect (writes the spec change) · Size: S · Machine: — · Group: any
- **Trigger:** Pete's answer, through the Liaison. Nothing pauses for this task except the tasks marked "Waits for: Decision 1".
- Inputs: Pete's answer; `findings/F-0142.md`, `F-0143.md`; SPEC-TECH-001 v5 14.1 (Decision 1 row)
- Output:
  - `log/decisions.md`;
  - status in F-0142 and F-0143;
  - the next spec version, revising the 14.1 items the answer touches: 6.4 V-13, 6.6, 2.4, 11.3 (d), 11.4 (C1a), 12, and 8.8, 5.5, 5.6, 7.6 and 7.7 only if β or the stopping test changes.
- Depends on: Pete's answer
- Done when:
  - the answer is recorded;
  - the spec says whether V-13 on the adversarial set gates new methods, and how the optional V-13 check of `class_check.py` is applied;
  - F-0142 and F-0143 record the answer. Their finder, the Test Engineer, closes them once the spec carries it (section 7).

  If the answer adds a number-moving step (a change to β or to the stopping test), I re-plan M3.3 and M4 before WT-2.

  (v5.1, D-0011) WT-2 and WT-P no longer wait for this answer. They run on the assumption that Pete does not choose "fix now" (option C). If he does, I re-plan M3.3 and M3.6, and T-M3.3-10 and T-M3.6-5 are run again in new windows.
- Status (v5.3): **triggered** (D-0013). Pete chose option B (decision #14): a faster method must pass V-13 outright, and today's numbers are kept. The record part is done (decision log row 14). The spec part is open; my inputs do not show which version carries it (F-0244 item 3). Option C was not chosen, so nothing is run again. The F-0142 and F-0143 status is part of this task.

**T-M3-5: Handle Pete's answer to Decision 2 (F-0144) (new)**
- Role: Team Lead (records); Architect (writes the spec change) · Size: S · Machine: — · Group: any
- **Trigger:** Pete's answer, through the Liaison. (v5.3) No task waits for it: T-M3.6-8 waits for F-0240 only (D-0013). If PL fails its rule, this answer supplies the option C wording in T-M3.6-8's record.
- Inputs: Pete's answer; `findings/F-0144.md`; SPEC-TECH-001 v5 14.1 (Decision 2 row)
- Output: `log/decisions.md`; status in F-0144; the next spec version (6.9 R1, the option C statement and the item 6 pytest bound; 6.4 V-14 (b); 2.5; 11.7; 7.7 item 8; 12). Any change to B-1.9, B-8.2 or B-10.7 is Pete's and goes into SPEC-BEH-001 through the Architect
- Depends on: Pete's answer
- Done when: the answer is recorded, and the spec states the batch-dependence rule and the wording that apply if per-loading convergence is not adopted. The finder of F-0144, the Test Engineer, closes it once the spec carries the answer.
- (v6.1, D-0015) **A drop of M4.11 (R12) no longer triggers this task.** Under a drop, the manual carries F-0144's option C wording (T-M4.8-5), and Pete sees it in the M7 package (T-M7-1). There is no separate card and no wait.
- Status (v6.2, D-0016): **triggered. Decision #16 answers Decision 2 with option C** (milestones.md v5 section 5). The record part is the Team Lead's (`log/decisions.md` row 16). The spec part is T-M3-16 (v7.2). milestones.md v5 says that SPEC-BEH v5 B-1.9 and B-8.0 take the option C wording; that is Pete's text, written through the Architect, and I did not see it. The manual's wording is T-M4.8-11 and T-M4.8-7. F-0144 stays open until Pete's M7 sign-off covers the wording (T-M7-1; section 7).

**T-M3-6: Record the withdrawal of Decision 3; re-pose only if a verdict differs between modes (changed in v5.1)**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- (v5.1) No longer a trigger on Pete's answer: Decision 3 is withdrawn (D-0011).
- Inputs: D-0011 item 4; `findings/F-0153.md`, `F-0175.md`; SPEC-TECH-001 v6.1 7.5 (T-M3.3-33); the lists of mode differences from T-M3.3-11 and T-M3.6-9
- Output: `log/decisions.md` (the withdrawal); a note in F-0153 and F-0175; if needed, a re-posed question for Pete through the Liaison
- Depends on: the record part on nothing; the re-pose part on T-M3.3-11 and T-M3.6-9
- Done when:
  - the withdrawal is recorded, with the v6.1 7.5 rule that replaces it;
  - after T-M3.3-11 and T-M3.6-9: if no candidate or PL variant has a verdict that differs between modes, the task closes and nothing is re-posed;
  - if one does, the Team Lead re-poses the question for that case only. I then re-plan the tasks that would wait for it, and only those.

**T-M3-7: Fix F-0174 (new; D-0010)**
- Role: Engineer · Size: S · Machine: — · Group: G1
- Inputs: `findings/F-0174.md` (I did not read it) and the documents it names
- Output: the fix F-0174 asks for; Resolution in F-0174 (fixed-pending-confirmation)
- Depends on: none that I can see. The D-0010 notes set any order.
- Done when: F-0174 is `fixed-pending-confirmation` with its fix stated, and nothing was run. If the fix turns out to need compute, the Engineer tells the Team Lead first, and the task gets a machine mark of L or H, never inside a window.
- Status: **returned** (D-0011 item 1).

**T-M3-8: Confirm F-0174 (finder) (new)**
- Role: the finder named in F-0174 · Size: S · Machine: — · Group: G2
- Inputs: the T-M3-7 output; `findings/F-0174.md`
- Output: status in F-0174
- Depends on: T-M3-7
- Done when: F-0174 is closed, or reopened with a reason.

**T-M3-9: Fix F-0195 (new; D-0011)**
- Role: Test Engineer · Size: M (my estimate; F-0195 sets the work) · Machine: L, then H · Group: G2, after WT-P closes, never inside a window
- Inputs: `findings/F-0195.md` and the documents it names. F-0195 was withheld from my role, so I planned from the D-0011 text alone ("Test Engineer, L then H, after WT-P").
- Output: the fix F-0195 asks for; Resolution in F-0195 (fixed-pending-confirmation)
- Depends on: T-M3.6-5 (WT-P closed)
- Done when:
  - F-0195 is `fixed-pending-confirmation`, with its fix stated;
  - the L part runs first and the H part after it, both outside any timing window;
  - any notebook it changes meets the notebook done-when of 2.2, and lists its changes;
  - if the fix moves a number that a decision rests on, the Test Engineer tells the Team Lead before going on.

**T-M3-10: M3 gate briefing prep (new; D-0011)**
- Role: Engineer · Size: S · Machine: — · Group: G2, after WT-P closes
- Inputs: the CALC-007 timing sections (T-M3.3-10) and its M3.6 cost section (T-M3.6-5); CALC-012 v2 (and v3 when it exists); the D-0011 dispatch, which sets the briefing's form
- Output: a briefing draft for the M3 gate proposal (C0 type `briefing`), at the path the dispatch sets
- Depends on: T-M3.6-5
- Done when:
  - the draft gives the WT-2 and WT-P results as CALC-007 records them, each with its interval and verdict, and lists every flagged or unresolved configuration;
  - every number in it is quoted from a notebook, with the cell named; it states no new result;
  - it chooses nothing that is the Team Lead's or Pete's call;
  - nothing is run.

  T-M3-1 depends on it. I did not see the dispatch's form for it, so the done-when above is the least it must hold.

**T-M3-11: Finder confirmations of the D-0011 fixes (new; D-0011)**
- Role: the finder of each finding (below) · Size: S each · Machine: — (reading); L or H only if a finder reruns something, never inside a window · Group: G1 or G2, by row
- Output: status in each finding (closed, or reopened with a reason)
- Done when: every row below is closed by its finder or reopened with a reason.

| Finding | What the finder confirms | Finder | Depends on |
|---|---|---|---|
| F-0189 | v6 11.1 rules 2c and 5, and 11.7 | Planner | done in v5.1 (closed) |
| F-0186, F-0187 | the worker change and the slot exports | the finder named in each (spec v6 names the Engineer for F-0187) | T-M3.3-30, T-M3.3-31 |
| F-0190 | the CALC-011 note | the finder named in F-0190 | T-M3.3-32 |
| F-0193 | the C1 and C1b rows, on CALC-012 v3 (group C, as the triage note says) | Test Engineer | T-M3.2-14, T-M3.3-34 |
| F-0194, F-0202 | CALC-012 v3 | the finder named in each | T-M3.2-14 |
| F-0197 | the CALC-008 labels | the finder named in F-0197 | T-M3.4-7 |
| F-0195 | its fix | the finder named in F-0195 | T-M3-9 |
| F-0199 | v6.1 11.3 (option 2) | Architect (finder) | T-M3.3-33 |
| F-0165 (added in v5.1) | v6 11.4: C1a is a speed candidate only | Engineer (spec v6 section 14) | none (v6 exists) |
| F-0167 (added in v5.1) | v6 6.4 V-13: the reference's cap; spec v6 says the Test Engineer reruns V-13 and confirms. If CALC-006 v2 (T-M3.2-10) runs V-13 with the cap, that run serves; otherwise a V-13 rerun (H, outside any window) | Test Engineer | T-M3.2-10 |

  The F-0165 and F-0167 rows are not in the D-0011 list. I added them because spec v6 fixed both, and v5 had no confirmation task for either (rule 2.1 item 6).

**T-M3-12: Finder confirmations of the D-0012 work (new; added in v5.2)**
- Role: the finder of each finding (below) · Size: S each · Machine: — · Group: G2
- Output: status in each finding (closed, or reopened with a reason)
- Done when: every row below is closed by its finder or reopened with a reason.

| Finding | What the finder confirms | Finder | Depends on |
|---|---|---|---|
| F-0204 | v6.1 11.1 scope sentence and rule 2b | Planner | done in v5.2 (closed) |
| F-0212 | the section 5 note in milestones.md | Planner | done in v5.2 (closed) |
| F-0225 | the lean exports, the identity checks and the pre-check result | Engineer | T-M3.3-36, T-M3.3-38 |
| F-0239 | the Team Lead's answer, as written into T-M3.3-38 (and v6.2 if it carries it) | Planner | **done in v5.3 (closed)** |
| F-0244 (v5.3) | the Team Lead's answer, as written into T-M3.3-38, T-M3.3-41, T-M3.3-10, T-M3.6-5 and T-M3.6-8 | Planner | **done in v6 (closed)** |

  The D-0012 text does not list this task. I added it under rule 2.1 item 6. (v5.3) Kept, as D-0013 asks.

**T-M3-13: Revise milestones.md to version 5 (new; added in v5.2 from the F-0212 note)**
- Role: Team Lead · Size: S · Machine: — · Group: G6, in the same run as T-M3-1 (v5.3, D-0013)
- Inputs: `02-plan/milestones.md` v4 with its D-0012 note; `findings/F-0212.md`; the M3 gate proposal (T-M3-1); decision #14 (v5.3)
- Output: `02-plan/milestones.md` v5
- Depends on: done together with T-M3-1 (v5.3: was "after T-M3-1")
- Done when: section 5 drops the WT-2 start from the Decision 1 row and marks Decision 3 withdrawn, with the v6.1 7.5 rule; (v5.3) section 5 records Decision 1 as answered (decision #14, option B) and F-0240 as open or answered; the M3.3, M3.4 and M3.6 status entries follow D-0011, D-0012 and D-0013; risk R2 no longer says "with Pete as Decision 3"; the M3.3 criteria name the admissible candidate on the lean exports: (v5.3) C4 only, under decision #14.

- Status (v6): **done** (milestones.md v5, D-0014).

  The note in milestones.md puts this revision "at T-M3-2", which is my task and writes `tasks.md`. The Team Lead may fold this task into T-M3-2 instead. (v5.3) Kept: the Team Lead does it together with T-M3-1 (D-0013).

**T-M3-14: Handle Pete's answer to F-0240 (new; added in v5.3)**
- Role: Team Lead (records); Architect (writes the spec change) · Size: S · Machine: — · Group: any
- **Trigger:** Pete's answer to the F-0240 card (D-0013 notes 1.2), through the Liaison. Only T-M3.6-8 waits for it.
- Inputs: Pete's answer; `findings/F-0240.md`; `log/decisions.md` (row 14); SPEC-TECH-001 (version in force) 2.5, 6.4 V-13 and 11.7
- Output: `log/decisions.md`; status in F-0240; the next spec version, if the answer changes 2.5 or 6.4
- Depends on: Pete's answer
- Done when:
  - the answer is recorded;
  - the spec states whether PL is judged by its own 2.5 rule alone (option A) or must also pass V-13 outright (option B);
  - F-0240 records the answer and is closed by its finder (the Team Lead) once the spec carries it.

  The Team Lead did not list this task. I added it so that F-0240 has a task that handles the answer, as T-M3-4 and T-M3-5 do for Decisions 1 and 2. The Team Lead can drop it.
- Status (v6): Pete answered **option A** (decision #15; milestones.md v5 section 5). The record part is done. My inputs do not show which spec version carries it; I expect v7.
- Status (v6.1): SPEC-TECH-001 v7 carries it (2.4, 2.5, 11.7, 14.1; decision #15).

**T-M3-15: SPEC-TECH-001 v7.1 for the F-0251 ruling (new; added in v6.1)**
- Role: Architect · Size: S · Machine: — · Group: D-0015 (dispatched)
- Inputs: `findings/F-0251.md` (Team Lead ruling, D-0015); SPEC-TECH-001 v7
- Output: SPEC-TECH-001 v7.1
- Depends on: none (dispatched in D-0015)
- Done when: the spec states (a) the M4 standing pre-check in 11.3 (item 2); (b) the headline A/A in the product layout, with its bound as information (item 3); (c) that per-loading convergence is not a "solver step" under 7.7, so CALC-014 has no speed-up section and WT-z is not run (item 5); (d) in 11.2, WT-h compares 2.0.0 against main as built and passes at a ratio of at most 1.10 × c_m, with c_m WT-m's measured cost (item 6).
- Status: **dispatched** (D-0015). My staged copy of the spec was v7, so the M4 tasks cite v7 and the ruling. The Architect's note in F-0251 reports v7.1 written (change note 0.00000000), with choices that match this plan. No M4 task waits for it: the ruling states each rule in full. When v7.1 returns, I re-cite it in the tasks that use (a) to (d): T-M4.3-12, T-M4.4-15, T-M4.11-20, T-M4.9-12, T-M5-4 (a); T-M4.11-2, T-M4.11-9, T-M5-4 (b); T-M4.12-2, T-M4.12-8 (c); T-M4.9-6 (d).
- Status (v6.2): **returned.** v7.1 was staged to me for D-0016, and the M4 tasks now cite it. Under decision #16, (b) and (d) apply only in their option C form: there is no WT-m, so (b) does not run, and (d) gives B_h = 1.10.

**T-M3-16: SPEC-TECH-001 v7.2 for decision #16 and F-0255 (new; added in v6.2)**
- Role: Architect · Size: S · Machine: — · Group: D-0016 (dispatched, as F-0255's triage note says)
- Inputs: decision #16; `findings/F-0255.md` (the Team Lead's ruling and D-0016 triage); SPEC-TECH-001 v7.1
- Output: SPEC-TECH-001 v7.2; the Architect's confirmation of F-0255 (finder)
- Depends on: none (dispatched in D-0016)
- Done when, for what this plan uses:
  - (a) 11.2 "Basis on 2.0.0" gives B_h = 1.10 at every judged row, with no c_m;
  - (b) 7.7 has CALC-009 report the number of solves and iterations per call site, 1.0.0 against `2.0.0-dev.1`, at the 11.2 entry points, and 11.2 has CALC-004 (final) cite them, with the 2% statement as information;
  - (c) the M4 windows (11.1 rule 2c, 11.3) no longer list WT-m and WT-n, their pre-checks or their A/A run;
  - F-0255 is closed by the Architect against v7.2.

  The rest of what decision #16 changes in the spec (for example 2.5, 5.6, 6.9, 11.7 and 14.1) is set by the Architect's own assignment, which I did not see.
- Status: **dispatched** (D-0016). No M4 task waits for it. When v7.2 returns, I re-cite it in T-M4.5-7, T-M4.12-2 and T-M4.12-8 (7.7) and in T-M4.9-6 (11.2).

## 6. M4: build, verify and document (full detail; refined in v6 at T-M3-2 for the lean path)

**Scope (v6).** Only the lean path of milestones.md v5 section 3a is planned:
1. M4.1, then M4.10;
2. after M4.10: M4.4, with M4.2, M4.3, M4.7 and M4.8 alongside;
3. M4.5 (hot worth, `2.0.0-dev.1`);
4. M4.11 (per-loading convergence on v0's method, `2.0.0-dev.2`), which carries the lean `Lv` code over. **(v6.2) Not run (decision #16);**
5. M4.12 (final `2.0.0`);
6. M4.9 (integration), then M5 to M7.

M4.6 is skipped (D-0014: no admissible candidate passed its bar). Its block is kept below for the record, with every task superseded.

**(v6.1, D-0015)** The F-0251 ruling is applied: P1 to P4 and C1 to C3 are taken, the M4 standing pre-check is defined below, and 6.13 counts the schedule in dispatch cycles from an authorisation at 23:30 UTC on 1 December. The tasks cite SPEC-TECH-001 v7, my staged copy. The Architect's note in F-0251 reports v7.1 written, with choices that match this plan; I re-cite v7.1 at the next revision (T-M3-15).

**(v6.2, D-0016)** Pete chose gate option B at T0 = 23:15 UTC on 1 December (decision #16): the build proceeds without per-loading convergence. M4.11 is superseded (6.8), M4.12 follows M4.5 on `2.0.0-dev.1`, WT-m and WT-n are removed, and WT-h's bar is 1.10 at every judged row (F-0255). 6.13 is the option C plan, clocked from T0. The tasks cite SPEC-TECH-001 v7.1, and v7.2 where it will change the text a task uses (T-M3-16).

**Nothing in M4 starts before Pete authorises the build** at the M3 gate (T-M3-3). Every M4 task depends on it, directly or through its milestone's first task.

Every M4 block runs the five-step cycle of milestones.md section 1:
- **Step 1:** the Team Lead confirms the local goal.
- **Step 2:** the Architect writes the component spec in `01-spec/components/`.
- **Step 3:** someone prototypes the riskiest assumption, then the Team Lead decides whether to proceed.
- **Step 4:** build, tests, QA and a docs fragment.
- **Step 5:** each finder confirms its fixes.

**Lean rule (v6, D-0014).** Where an accepted M3 prototype already covers a minor milestone's component spec or prototype step, that step is a **short note** that cites the prototype and its QA record. It is not new work. This applies in three places:

| M4 step | Covered by | The note cites |
|---|---|---|
| M4.1 step 2 (T-M4.1-2) | M3.1 (accepted, D-0010) | B0 and its metadata; the generator with the F-0155 and F-0184 fixes (T-M3.1-11, T-M3.1-14); CALC-003 v2; QA's rerun record (T-M3.1-9) and its v2 addendum (T-M3.1-13); the batch set (T-M3.2-8) |
| M4.10 steps 2 and 3 (T-M4.10-2; T-M4.10-3 and T-M4.10-4 folded in) | M3.5 (accepted, D-0011) | `split.patch`; `bit-identity.md` (T-M3.5-4); `callers-check.md` (T-M3.5-5); QA's `review-qa.md` (T-M3.5-6) and `review-optimizer-neutral.md` (T-M3.5-9); the proceed decision (T-M3.5-8) |
| M4.11 steps 2 and 3 (T-M4.11-2; T-M4.11-3 folded in). **(v6.2) Superseded: M4.11 is not run (decision #16)** | M3.6 (accepted, D-0014) and the lean `Lv` export (T-M3.3-35) | `Lv` (lean `pl-cheb-v0`) and its identity check (T-M3.3-36) and QA review (T-M3.3-37); the CALC-007 M3.6 section with its class S verdict (T-M3.6-9), cost c = 1.038 [0.998, 1.078] and name-offset bound \|g\| ≤ 0.055 (F-0246); CALC-012's R3 verdict; QA's rerun records (T-M3.6-7, T-M3.3-15); the adoption record (T-M3.6-8) |

**General rules for M4** (kept from v5.3, with v6 changes marked):
- The Test Engineer writes tests from the component spec alongside the build, never after it.
- Docs fragments go to `docs/fragments/` in the workspace.
- Every task that writes to the repository depends on T-M4.1-5.
- Every M4 milestone after M4.1, except M4.10, depends on T-M4.10-14. All code changes from then on land in `toybwr/`.
- **No M4 task merges to main.** Tags are on the team branch. Only T-M7-2 opens the one pull request.
- **Judged timings** (CALC-004 and its QA rerun; (v6.1) CALC-014 has no speed-up section, C1; (v6.2) there is no CALC-013, decision #16) run the k and n_s of SPEC-TECH-001 11.1 rule 2b as series of fresh worker pairs (rule 2c), with at least 3 series wherever a threshold is judged. A configuration that CALC-011 did not measure follows the F-0179 rule of 11.1 rule 2b. Each is judged on M ± 2 × SE (11.6.1 (3)), and the notebook done-when of 2.2 applies. "Unresolved" keeps its rerun-then-Team-Lead path.
- **(v6.1) M4 standing pre-check** (F-0251 ruling, item 2; SPEC-TECH-001 v7.1 11.3 states this M4 form):
  - **Where:** before each judged window: WT-b, WT-d and WT-h ((v6.2) WT-m and WT-n are removed, decision #16). It runs in its own short window straight before the judged one, with no computation between them. The suite-runtime windows WT-a0, WT-a, WT-s and WT-g get none.
  - **What:** one short unpaired series of each version in the window, at 240 / P = 75. Each pre-check task names the reference version (ref) and the version under test (test). The series is 5 fresh processes, each with 1 warm-up and 5 timed calls (the v7 11.3 design at P = 75 only; the Architect's v7.1 choice, as F-0251's note gives it). My planning time is 0.1 h.
  - **Pass rule:** t_ref / t_test ≥ 0.80, the ratio of pooled medians. Everything else is information.
  - **On a fail:** the judged series do not start, the Engineer (or QA, for T-M5-4) raises a finding, and the Team Lead decides.
  - (v6.1) The byte-identical A/A copy in WT-m and WT-n got no series of its own. **(v6.2) Moot:** there is no WT-m or WT-n.
- **(v6; v6.1) Headline A/A in the product layout. (v6.2) Superseded by decision #16:** it opened WT-m and WT-n, which are removed. The v6.1 text follows for the record. WT-m (and WT-n, now in M5 under C2) each open with an A/A run at the headline (240 / P = 75 / 1 cycle): the version under test against a byte-identical copy of itself, laid out as the window lays out its versions (team-branch worktrees or exports, in the two slots of 11.1 rule 2c). It uses the rule 2c cycle of four and 4 × 65 pairs (about 86 s, a planning estimate), and the rule that 11.1 rule 2c fixes for the WT-AA run: if M ± 2 × SE contains 1, the bound \|g\| ≤ \|M − 1\| + 2 × SE is recorded and the window goes on; if it excludes 1, the judged series do not start and the Engineer reports to the Team Lead. The bound is stated beside the 11.7 reading. (v6.1) The Team Lead's ruling keeps this plan, and the bound is information (F-0246 option 1). SPEC-TECH-001 v7.1 11.7 already runs a fresh A/A in the product layout at the start of WT-m; v7.1 writes the M4 run in full (F-0251 item 3; T-M3-15).
- **Decisions.** Decision 1 is answered (#14), F-0240 is answered (#15, option A), **(v6.2) Decision 2 and the gate are answered by decision #16 (option C: no per-loading convergence)**, and Decision 3 is withdrawn. No M4 task waits for a customer answer, except through T-M3-3 (the gate) and the single check-in (T-M4.12-12). **(v6.1) If M4.11 is dropped to option C (R12),** the manual carries F-0144's option C wording (T-M4.8-5), and Pete sees it in the M7 package (T-M7-1). There is no separate card and no wait (F-0251 ruling). **(v6.2)** Under decision #16 this is the plan: T-M4.8-11 drafts the wording, T-M4.8-7 puts it into the manual, and Pete sees it in the M7 package (T-M7-1).

**Sizes and hours (v6).** The day-based sizes of v5.3 cannot express a one-day target. For M4 to M7, I use elapsed team hours:
- **S:** up to 0.5 h;
- **M:** 0.5 to 1.5 h;
- **L:** 1.5 to 3 h. Nothing is larger than L.

**(v6.1)** The Est. h column below is v6's and is kept for the record only. The Team Lead found it too generous (F-0251 ruling): 6.13 now counts dispatch cycles, and its cycle table places every M4 task.

Each task also carries **Est. h**, my estimate of its elapsed hours, including the dispatch and the return. These are my planning estimates, not measurements. The critical path in section 6.13 adds them up. The Team Lead can rescale any of them.

**Machine marks** are as in section 1: T (timing; window named), H, L, —.

Generic step-5 task, in every block as T-M4.n-V: **Finder confirmations.**
- Role: the finder of each finding raised in that milestone · Machine: — or L
- Output: each finding closed by its finder
- Done when: no finding raised in the milestone is open, other than ones the Team Lead has deferred. If there is none, the task closes at once.

### 6.1 M4.1: regression lock in the repository (lock only)

Stream: alone, first. Nothing else in M4 runs alongside it except M4.7 and M4.8 steps 1 to 3 (—).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.1-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.1; M3.1 record | note | restated; F-0150, F-0155 and F-0184 closed | T-M3-3, T-M3.1-15 | S | 0.1 | — |
| T-M4.1-2 | **(v6, lean)** Note: lock and suite layout, citing M3.1 | Architect | the M3.1 items of the lean-rule table; SPEC-TECH-001 v7.1 7.3, 7.6, 6.9, 10 | `01-spec/components/regression-lock-and-suite.md` (short note) | cites the M3.1 prototype and its QA record; fixes the M4.1 file list (the 7.3 table, batch set included) and the test-file split of 10.1 and 10.2 with a per-file runtime budget; states nothing that the cited records do not already show | T-M4.1-1 | S | 0.25 | — |
| T-M4.1-3 | Prototype: does the planned suite fit in 5 minutes on one core? | Test Engineer | the lock prototype; the M3.5 split tests; draft tests | `build/prototypes/suite-timing.md` | estimated suite time on one core, including the model suite in its own subprocess (10.4) | T-M4.1-2 | S | 0.25 | T (WT-a0; not judged, no pre-check) |
| T-M4.1-4 | Proceed decision | Team Lead | T-M4.1-3 | decision record | proceed, or tests re-scoped to the notebooks | T-M4.1-3 | S | 0.05 | — |
| T-M4.1-5 | Create the team branch (first repository write) | Release Manager | `repo:` main, B0 commit `2de313f9` | team branch | branch exists from the B0 commit | T-M4.1-4 | S | 0.1 | — |
| T-M4.1-6 | Test plan | Test Engineer | SPEC-BEH-001 v4; SPEC-TECH-001 v7.1 10; T-M4.1-2 note | `build/test-plan.md` | every B-item that has a test is mapped to a test file on the model side or the GA side | T-M4.1-2 | M | 1.0 | — |
| T-M4.1-7 | Move the M3 artefacts into the repository (lock only) | Test Engineer | `build/prototypes/regression/`, `adversarial/`, `batch/`; the T-M4.1-2 file list | `repo:` the listed files, including `toybwr/tests/data/bwr_toy_batch_set.json` | committed on the team branch; B0, the adversarial set and the batch set byte-identical to the workspace copies; the generator carries the F-0155 and F-0184 fixes; the lock uses the CALC-003 v2 tolerances, with `cost` and BWR-cost `s` exact (F-0150); nothing under `toybwr/` except `toybwr/tests/data/`; no product code changed; B0's real size reported (7.6) | T-M4.1-5 | M | 0.75 | L |
| T-M4.1-8 | Run the full suite on unchanged product code | Test Engineer | team branch | test results entry | all tests pass; total ≤ 5 minutes on one core (target 3) | T-M4.1-7 | S | 0.15 | T (WT-a; not judged, no pre-check) |
| T-M4.1-9 | QA review of the lock | QA Reviewer | T-M4.1-7 files; SPEC-TECH-001 v7.1 7 | review | lock matches 7.3 and 7.4; generator unchanged from M3.1 apart from the `--out` default | T-M4.1-7 | M | 0.6 | L |
| T-M4.1-10 | Docs fragment: confirming the model is healthy (UC-004, lock part) | Technical Writer | B-5.1 to B-5.7 | `docs/fragments/M4.1-health-check.md` | running the suite and reading the lock messages explained | T-M4.1-2 | S | 0.3 | — |
| T-M4.1-V | Finder confirmations | finders | M4.1 findings | finding status | generic | T-M4.1-9 | S | 0.1 | — |
| T-M4.1-12 | Accept M4.1 | Team Lead | all of the above | milestone done | M4.1 acceptance criteria hold, the test plan included | T-M4.1-6, T-M4.1-8, T-M4.1-9, T-M4.1-V | S | 0.1 | — |

### 6.2 M4.10: the model in its own package (right after M4.1)

Stream: alone, after M4.1. The split gets no version of its own. It is the first product change inside 1.0.0 and must be bit-identical against B0. Parallel inside the block: T-M4.10-5, T-M4.10-6, T-M4.10-7 and T-M4.10-12 after the note; T-M4.10-8, T-M4.10-15 and T-M4.10-16 after the build.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.10-1 | Confirm the local goal; **(v6)** record the proceed decision by citing T-M3.5-8 | Team Lead | milestones.md v5 M4.10; T-M3.5-8 record | note | restated; the M3.5 "proceed to M4.10" decision cited (this replaces T-M4.10-4) | T-M4.1-12, T-M3.5-8 | S | 0.1 | — |
| T-M4.10-2 | **(v6, lean)** Note: package split and adapter, citing M3.5 | Architect | the M3.5 items of the lean-rule table; SPEC-TECH-001 v7.1 2.1, 9, 10 | `01-spec/components/package-split.md` (short note) | cites the M3.5 prototype and its QA records; names the file list, adapter contents and test list as the prototype has them; F-0125 A and F-0126 A; the 9.11 neutral-text rule. It replaces the prototype step (T-M4.10-3): M3.5 already showed the patch moves code without change and keeps every B0 case bit-identical | T-M4.10-1 | S | 0.25 | — |
| T-M4.10-3 | Prototype: `split.patch` applies to the team branch | — | — | — | **superseded (v6, lean rule):** covered by M3.5 and cited in T-M4.10-2. The patch is applied in T-M4.10-5 and its bit-identity is checked in T-M4.10-8 | — | — | — | — |
| T-M4.10-4 | Proceed decision | — | — | — | **superseded (v6, lean rule):** T-M4.10-1 cites T-M3.5-8 | — | — | — | — |
| T-M4.10-5 | Build: apply `split.patch` (`toybwr/` with `__init__.py`, `model.py` with the neutral docstring, `cli.py`, `__main__.py`, `data/`; adapter `ssga/bwr_toy.py`; `ssga/data/` copies) | Engineer | T-M4.10-2 note; `build/prototypes/split/split.patch` | team branch commits | GA-side lock passes against B0 bit-identically; three existing test files pass unchanged; no `ssga` import under `toybwr/`; any difference from the patch is stated in the commit message | T-M4.10-2 | M | 1.0 | L |
| T-M4.10-6 | Model-side tests: `toybwr/tests/__init__.py`, `conftest.py`, `test_physics.py`, `test_cycle.py`, `test_data_files.py` (labels part), `test_regression.py`, `test_isolation.py`, `test_cli.py` | Test Engineer | SPEC-TECH-001 v7.1 7.3, 9.8, 10.1; the M3.5 tests; `findings/F-0173.md` | `repo:toybwr/tests/` | written from the spec alongside T-M4.10-5, starting from the M3.5 tests; `python -m pytest toybwr/tests` passes with `ssga` blocked; each file imports only `toybwr`; the five items of F-0173 are each covered by a test that names its item | T-M4.10-2 | M | 1.0 | L |
| T-M4.10-7 | GA-side tests: `tests/test_bwr_toy_adapter.py` (with the "no warning" check and the `_f_cost`/`_f_margin` key equality of 10.2), `tests/test_bwr_toy_data_copies.py`, `tests/test_toybwr_suite.py` | Test Engineer | SPEC-TECH-001 v7.1 9.2 to 9.7, 9.11, 10.2; the M3.5 tests | `repo:tests/` | every 9.4 row, the completeness list, the `model()` rule, CLI equivalence, no warning and objective equality tested; all pass | T-M4.10-2 | M | 0.75 | L |
| T-M4.10-8 | Bit-identity review against B0 | Test Engineer | team branch; B0 | test results entry | every B0 case bit-identical through both names and both data folders; both CLIs byte-identical to the B0 text | T-M4.10-5 | S | 0.25 | L |
| T-M4.10-9 | Callers on the team branch | Test Engineer | workspace export of the team branch; `build/prototypes/cpga/` (commit `8f657667efee`, F-0159) | test results entry | as T-M3.5-5 | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | 0.6 | L |
| T-M4.10-10 | Full suite on the split | Test Engineer | team branch | test results entry | `python -m pytest tests` passes in ≤ 5 minutes on one core, model suite included; `python -m pytest toybwr/tests` passes alone | T-M4.10-6, T-M4.10-7, T-M4.10-8, T-M4.10-16 | S | 0.15 | T (WT-s; not judged, no pre-check) |
| T-M4.10-11 | QA code review | QA Reviewer | commits, tests, T-M4.10-2 note | review | code moved without change; adapter matches 9.3; tests match the spec | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | 0.75 | L |
| T-M4.10-12 | Docs fragment: the `toybwr` package and the GA's way in | Technical Writer | T-M4.10-2 note; SPEC-TECH-001 v7.1 9.5, 9.11, 12 | `docs/fragments/M4.10-package.md` | covers `import toybwr`, `python -m toybwr`, `python -m pytest toybwr/tests`, the data folders, "From GA code" (rebinding rule included), the README rows; neutral wording (9.11) | T-M4.10-2 | S | 0.3 | — |
| T-M4.10-15 | Optimizer-neutral review of the built `toybwr` interface (9.11) | QA Reviewer | team branch `toybwr/`; SPEC-TECH-001 v7.1 9.11; B-12.10; the T-M3.5-9 review | review | every 9.11 row holds on the branch; no GA term or GA state in new names, docstrings or messages; frozen names unchanged | T-M4.10-5 | S | 0.3 | — |
| T-M4.10-16 | `toybwr/tests/test_batch_dependence.py`, the fast CALC-012 subset (6.9 item 6) | Test Engineer | SPEC-TECH-001 v7.1 6.9 item 6; the batch set | `repo:toybwr/tests/test_batch_dependence.py` | 240 core, stored seeds and first batch, as built and reversed, against each seed alone; **(v6)** asserts the B-8.2 ceiling until M4.11 lands (T-M4.11-5 tightens it); **(v6.2)** under decision #16 there is no M4.11, so the bound stays the B-8.2 ceiling, the option C bound of 6.9 item 6; under one second | T-M4.10-5 | S | 0.3 | L |
| T-M4.10-V | Finder confirmations | finders | M4.10 findings | status | generic | T-M4.10-11, T-M4.10-15 | S | 0.1 | — |
| T-M4.10-14 | Accept M4.10 | Team Lead | all | done | M4.10 acceptance criteria hold, the optimizer-neutral review included | T-M4.10-8, T-M4.10-9, T-M4.10-10, T-M4.10-11, T-M4.10-15, T-M4.10-V | S | 0.1 | — |

### 6.3 M4.3: clear errors within the time budget (F-0022 A)

Stream: after M4.10, in parallel with M4.4, M4.2, M4.7 and M4.8. **(v6)** WT-c is not in the lean window list. Its judged CALC-004 reading (T-M4.3-7) is folded into WT-d (T-M4.4-8), which times the hardened 1.0.0 (split, checks, stamp, seam and diagnostics) against main once. M4.3's acceptance reads that result (F-0251 item 4).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.3-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.3 | note | restated | T-M4.10-14 | S | 0.05 | — |
| T-M4.3-2 | Component spec: checks module `toybwr/checks.py`; the CALC-004 series design for WT-b and WT-d | Architect | SPEC-TECH-001 v7.1 4, 3.1, 9.3, 11.1 rule 2b, 11.2 | `01-spec/components/input-checks.md` | every rule of section 4 placed; a 1D loading is a batch of one (F-0022 A); k and n_s of every CALC-004 judged configuration stated by the F-0179 rule (nearest measured CALC-011 configuration, pooled σ_b, at least 3 series where a threshold is judged), with the planned time of WT-b and WT-d. **(v6)** If WT-d's planned time exceeds the 20-minute notebook budget of 11.2, the spec says so and the Team Lead decides before WT-d | T-M4.3-1 | M | 0.75 | — |
| T-M4.3-12 | **(v6; v6.1)** M4 standing pre-check before WT-b | Engineer | the general rules above; SPEC-TECH-001 v7.1 11.3; the timing worker | pre-check record in CALC-004 | ref = main (v0 export), test = the prototype checks build; t_ref / t_test ≥ 0.80 at 240 / P = 75 stated with every raw time kept; on a fail WT-b does not open and a finding is raised | T-M4.3-2; the prototype checks of T-M4.3-3 ready | S | 0.1 | T (WT-b/pre) |
| T-M4.3-3 | Prototype: the checks alone cost ≤ 2% (R5) | Engineer | prototype checks; SPEC-TECH-001 v7.1 11.1, 11.2 | CALC-004 (v1, checks-alone section) | 2.2 holds; checks alone ≤ 2% at P = 75 and 100 on each core | T-M4.3-2, T-M4.3-12 (passed) | M | 0.65 (window about 0.15) | L (prototype), then T (WT-b) |
| T-M4.3-4 | Proceed decision | Team Lead | CALC-004 v1 | record | proceed, or the Architect moves checks out of the hot path | T-M4.3-3 | S | 0.05 | — |
| T-M4.3-5 | Build: `toybwr/checks.py` with `ToyBWRInputError`, entry-point checks, CLI checks (4.4), `core_data_path`, "no input checks" docstrings (4.5); adapter re-export | Engineer | component spec | team branch commits | lock passes against B0; no public signature changes; isolation test passes | T-M4.3-4 | L | 1.5 | L |
| T-M4.3-6 | Error tests: every rule with its message; shipped files pass every load rule; `label` test; 4.7 caller inputs accepted; adapter row for `ToyBWRInputError` | Test Engineer | SPEC-TECH-001 v7.1 4, 9.4; component spec | `repo:toybwr/tests/test_errors.py`, `test_data_files.py` (load-rule part), `tests/test_bwr_toy_adapter.py` (row) | written from the spec before T-M4.3-5 ends; all pass | T-M4.3-2 | M | 1.0 | L |
| T-M4.3-7 | CALC-004 v2: hardened vs main | — | — | — | **superseded (v6):** WT-c is not in the lean window list. Its judged rows run once in WT-d (T-M4.4-8) on the hardened 1.0.0 | — | — | — | — |
| T-M4.3-8 | QA code review | QA Reviewer | T-M4.3-5 commits, tests | review | messages follow 4.1; no check on the hot path | T-M4.3-5, T-M4.3-6 | M | 0.6 | L |
| T-M4.3-9 | Docs fragment: errors and how to handle them | Technical Writer | component spec | `docs/fragments/M4.3-errors.md` | every message family has an example | T-M4.3-2 | S | 0.3 | — |
| T-M4.3-V | Finder confirmations | finders | M4.3 findings | status | generic | T-M4.3-8 | S | 0.1 | — |
| T-M4.3-11 | Accept M4.3 | Team Lead | all; CALC-004 v2 from WT-d | done | criteria hold, including the lock and **(v6)** the CALC-004 reading of WT-d (T-M4.4-8) | T-M4.4-8, T-M4.3-8, T-M4.3-V | S | 0.05 | — |

### 6.4 M4.4: version stamp (with saved GA results), solver seam and diagnostics; internal 1.0.0 (F-0023 B)

Stream: after M4.10, in parallel with M4.3, M4.2, M4.7 and M4.8. Parallel inside the block: T-M4.4-6, T-M4.4-10 and T-M4.4-14 alongside the build.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.4-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.4 | note | restated | T-M4.10-14 | S | 0.05 | — |
| T-M4.4-2 | Component spec: stamp, seam, diagnostics, saved-result stamp | Architect | SPEC-TECH-001 v7.1 2.4, 5 (5.1, 5.7, 5.8), 9.2 | `01-spec/components/version-stamp-seam-diagnostics.md` | names and places per 5.2; seam contract; F-0023 B keys; the 5.7 changes per script; the two 5.7 checks done | T-M4.4-1 | M | 0.75 | — |
| T-M4.4-3 | Prototype: a seam with its own copy of the arithmetic and per-row cap flags is bit-identical | Engineer | the M3.3 seam prototype, ported to `toybwr.model` | note in `build/prototypes/solver/` | lock passes bit-identically with cap reporting on | T-M4.4-2 | S | 0.4 | L |
| T-M4.4-4 | Proceed decision | Team Lead | T-M4.4-3 | record | proceed | T-M4.4-3 | S | 0.05 | — |
| T-M4.4-5 | Build: `toybwr/version.py`, `__version__`; `ToyBWR.version`, `data_sha256`, `data_is_released`, `data_path`; `model_version` with the `.modified` suffix (5.1, 5.4); `--version` and the stderr line; `_solve` "cheb-v0" at every call site; diagnostic keys; adapter re-exports | Engineer | component spec | team branch commits | lock passes against B0; no existing key changes; isolation test passes | T-M4.4-4 | L | 1.5 | L |
| T-M4.4-6 | Tests: `toybwr/tests/test_version.py` (5.1 grammar, 7.6 baseline selection); adapter rows for the version objects and `Problem.model_version`; data-copy guard hash check; seam fast V-13; diagnostics | Test Engineer | SPEC-TECH-001 v7.1 5, 7.6, 9.2, 9.4, 10 | `repo:toybwr/tests/`, `repo:tests/` | written from the spec alongside T-M4.4-5; all pass | T-M4.4-2 | M | 1.0 | L |
| T-M4.4-13 | Build: the identifier in saved GA results (5.7): `make_problems` sets `p.model_version`; `run_benchmark.py` stamps; `analyze.py` `model_versions.json`, the per-problem line, the mixed-identifier refusal and `--allow-mixed-models`; `run_reference_ga.py` JSON keys and the text line | Engineer | component spec | team branch commits | every change additive; files saved before the change load and analyse as before; `ssga/reference_ga.py` and `ssga/problems.py` unchanged | T-M4.4-5 | M | 0.75 | L |
| T-M4.4-14 | Tests: `tests/test_saved_results_stamp.py` (5.7, 10.2) | Test Engineer | SPEC-TECH-001 v7.1 5.7 | `repo:tests/test_saved_results_stamp.py` | the four checks of 5.7 "Tests" written from the spec alongside T-M4.4-13; all pass | T-M4.4-2 | S | 0.4 | L |
| T-M4.4-7 | QA code review | QA Reviewer | commits, tests | review | matches the component spec | T-M4.4-5, T-M4.4-6, T-M4.4-13, T-M4.4-14 | M | 0.6 | L |
| T-M4.4-15 | **(v6; v6.1)** M4 standing pre-check before WT-d | Engineer | the general rules above; SPEC-TECH-001 v7.1 11.3 | pre-check record in CALC-004 | ref = main (v0 export), test = the hardened 1.0.0 candidate; t_ref / t_test ≥ 0.80 at 240 / P = 75 stated with every raw time kept; on a fail WT-d does not open and a finding is raised | T-M4.4-5, T-M4.4-13, T-M4.3-5 | S | 0.1 | T (WT-d/pre) |
| T-M4.4-8 | **(v6: takes over T-M4.3-7)** CALC-004 v2: hardened 1.0.0 (split, checks, stamp, seam, diagnostics) vs main, same solve method, at the 11.2 entry points, paired | Engineer | CALC-004 v1; team branch; v0 export; the T-M4.3-2 series design | CALC-004 (v2) | 2.2 holds; median paired cost ratio ≤ 1.10 at the 11.2 judged points; checks-alone and diagnostics cost stated; unresolved ones rerun once, then to the Team Lead | T-M4.4-15 (passed), T-M4.3-3 | M | 0.9 (window about 0.6) | T (WT-d) |
| T-M4.4-9 | Tag 1.0.0 on the team branch (internal; not merged) | Release Manager | T-M4.4-7, T-M4.4-8 | tag `1.0.0` | lock passes (both readers); suite passes | T-M4.4-7, T-M4.4-8, T-M4.3-11 | S | 0.1 | L |
| T-M4.4-10 | Docs fragment: version identifier, diagnostics, recording the version | Technical Writer | component spec | `docs/fragments/M4.4-version.md` | B-3.4, B-3.5, B-5.3 to B-5.9 and B-6.5 covered, through both names; the quick-start sentence of B-11.8 | T-M4.4-2 | S | 0.3 | — |
| T-M4.4-V | Finder confirmations | finders | M4.4 findings | status | generic | T-M4.4-7 | S | 0.1 | — |
| T-M4.4-12 | Accept M4.4 | Team Lead | all | done | criteria hold | T-M4.4-9, T-M4.4-V | S | 0.05 | — |

Note: the 1.0.0 tag waits for M4.3 (T-M4.3-11), because 1.0.0 includes the split and the checks (5.6 step 1).

### 6.5 M4.2: diffusion verification complete (needs M2.6)

Stream: after M4.10, in parallel with M4.3 and M4.4 (H). Its H tasks pause while any window is open; I added 0.5 h to T-M4.2-5 for that. It is off the critical path; (v6.2) its acceptance comes about 1.8 h before T-M4.9-1 needs it (6.13; 3.4 h in v6.1).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.2-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.2 | note | restated | T-M4.10-14, T-M2.8-5 (F-0136 fixed before M4.2) | S | 0.05 | — |
| T-M4.2-2 | Component spec: verification suite and sparse reference solver | Architect | SPEC-TECH-001 v7.1 6, 10.1 | `01-spec/components/diffusion-verification.md` | fast/slow split and the m limits set; V-13 as the standing gate of decision #14 | T-M4.2-1 | S | 0.4 | — |
| T-M4.2-3 | Prototype: the independent sparse solver agrees with the code at m = 4, and m = 8 dense fits in memory | Test Engineer | CALC-006 v2 | `build/prototypes/sparse-ref/` and a note | agreement ≤ 1e-9 in k at m = 4; m = 8 run time and memory recorded | T-M4.2-2 | M | 1.0 | H |
| T-M4.2-4 | Proceed decision | Team Lead | T-M4.2-3 | record | proceed or re-scope | T-M4.2-3 | S | 0.05 | — |
| T-M4.2-5 | Complete CALC-006: V-01 to V-15, importing only `toybwr`; V-14 (b) cited from CALC-012 | Test Engineer | CALC-001 v2, CALC-006 v2, CALC-012, team branch | CALC-006 (v3) | 2.2 holds; every V-item meets its 6.4 rule, with v0's one V-13 miss documented as decision #14 keeps it; V-05 judged against CALC-001 v2; the 6.7 coarse-mesh numbers stated | T-M4.2-4, T-M2.6-7 | L | 3.0 | H |
| T-M4.2-6 | V-13 (b) on the seam `toybwr.ToyBWR._solve` | Test Engineer | CALC-006 v3; the M4.4 seam | CALC-006 (v4) | V-13 (b) passes, hot and cold, with and without warm starts | T-M4.2-5, T-M4.4-5 | S | 0.5 | H |
| T-M4.2-7 | Fast subset (m ≤ 4) and the fast seam V-13 in pytest | Test Engineer | CALC-006; SPEC-TECH-001 v7.1 10.1 | `repo:toybwr/tests/test_physics.py` (extended) | fast subset passes with `ssga` blocked; the suite stays within its budget | T-M4.2-5, T-M4.2-6 | M | 0.75 | L |
| T-M4.2-8 | QA rerun of CALC-006 | QA Reviewer | CALC-006 v4 | rerun record | verdicts and numbers reproduce | T-M4.2-6 | M | 1.0 | H |
| T-M4.2-9 | Docs fragment: coarse-mesh error in plain numbers (B-8.1) | Technical Writer | CALC-006 6.7 numbers | `docs/fragments/M4.2-coarse-mesh-error.md` | numbers match CALC-006 | T-M4.2-5 | S | 0.3 | — |
| T-M4.2-V | Finder confirmations | finders | M4.2 findings | status | generic | T-M4.2-8 | S | 0.1 | — |
| T-M4.2-11 | Accept M4.2 | Team Lead | all | done | criteria hold | T-M4.2-7, T-M4.2-8, T-M4.2-V | S | 0.05 | — |

### 6.6 M4.5: hot worth as internal step `2.0.0-dev.1` (needs M4.4 and M2.6)

Stream: the first number-moving step, after M4.4. **(v6.2) It is also the last internal step (decision #16): M4.12 follows it on `2.0.0-dev.1`.** Parallel inside the block: T-M4.5-6 alongside T-M4.5-7; T-M4.5-8 and T-M4.5-9 together; T-M4.5-13 alongside.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.5-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.5 | note | restated | T-M4.4-12, T-M2.6-7 | S | 0.05 | — |
| T-M4.5-2 | Component spec: the hot-worth step | Architect | SPEC-TECH-001 v7.1 5.6 step 2, 7.6, 7.7, 9.2 | `01-spec/components/hot-worth-step.md` | exactly the listed changes, in both data folders; identifier `2.0.0-dev.1`; nothing else | T-M4.5-1 | S | 0.25 | — |
| T-M4.5-3 | Prototype: the existing tests pass on 0.22 | Test Engineer | workspace export of the team branch with 0.22 | note | TB and TR pass unchanged, or a finding is raised | T-M4.5-2 | S | 0.3 | L |
| T-M4.5-4 | Proceed decision | Team Lead | T-M4.5-3 | record | proceed | T-M4.5-3 | S | 0.05 | — |
| T-M4.5-5 | Build: 0.16 → 0.22 in the three files of `toybwr/data/` and their copies in `ssga/data/` (same commit), `RELEASED_DATA_SHA256`, `MODEL_VERSION` `2.0.0-dev.1` | Engineer | component spec | step branch | only those changes in the diff; data-copy guard passes | T-M4.5-4 | S | 0.25 | L |
| T-M4.5-6 | Step baseline with the unchanged generator; both readers target it; baseline-metadata test | Test Engineer | generator, T-M4.5-5 | `repo:toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.npz` and `.json` | metadata cites decision #3; B0 kept | T-M4.5-5 | S | 0.3 | L |
| T-M4.5-7 | CALC-009 before/after report (7.7 items 1 to 7), 1.0.0 vs `2.0.0-dev.1` in two worktrees; **(v6.2, F-0255 item 2)** with the solve and iteration counts | Engineer | SPEC-TECH-001 v7.1 7.7, 8.9, 11.1 rule 7, 11.2 (v7.2 7.7 when it returns); `findings/F-0255.md` (ruling, item 2) | `build/calcs/CALC-009-before-after-hot-worth.ipynb` | 2.2 holds; items 1 to 7 present; **(v6.2)** a counts section: for 1.0.0 and for `2.0.0-dev.1`, the number of eigenvalue solves and of power iterations at each call site of 8.9, at every entry point of the 11.2 table (`evaluate_patterns` and the one-cycle `evaluate_population`, each core and P, the same inputs as CALC-004), counted as CALC-002 item 2 counts them; the relative change per entry point, and its largest value, stated; every entry point where a count changes by more than 2% named. No timing: the counts are exact and machine-independent (11.1 rule 7), so they need no window | T-M4.5-5 | L | 1.5 | H |
| T-M4.5-8 | Independent check of CALC-009 | Test Engineer | CALC-009 | check record | reference-loading table and a sample of differences recomputed independently and matching; **(v6.2)** the solve and iteration counts recounted at one 11.2 entry point and equal | T-M4.5-7 | M | 0.75 | H |
| T-M4.5-9 | QA rerun of CALC-009 | QA Reviewer | CALC-009 | rerun record | reproduces | T-M4.5-7 | M | 0.75 | H |
| T-M4.5-10 | One-page summary of CALC-009 for the single check-in (T-M4.12-12) | Customer Liaison | CALC-009, `checkins.md` | summary in the M4.12 check-in pack | sections 1 to 7 summarised; no separate check-in (decision #12) | T-M4.5-8, T-M4.5-9 | S | 0.25 | — |
| T-M4.5-11 | Tell the GA developers before merge | — | — | — | **superseded** (decision #12): one notice, T-M4.12-13 | — | — | — | — |
| T-M4.5-12 | Tag `2.0.0-dev.1` on the team branch (internal; not merged) | Release Manager | all above | tag | lock passes against `_2.0.0-dev.1` (both readers); suite passes; the Test Engineer's existing-test confirmation (5.6) on record | T-M4.5-6, T-M4.5-8, T-M4.5-9 | S | 0.1 | L |
| T-M4.5-13 | Docs fragment: hot worth rationale (AC-14 item 1) | Technical Writer | CALC-005, CALC-009, SPEC-TECH-001 v7.1 12 | `docs/fragments/M4.5-hot-worth.md` | numbers match CALC-005 and CALC-009; manual numbers wait for the final version (T-M4.8-7) | T-M4.5-7 | M | 0.5 | — |
| T-M4.5-V | Finder confirmations | finders | M4.5 findings | status | generic | T-M4.5-9 | S | 0.1 | — |
| T-M4.5-15 | Accept M4.5 | Team Lead | all | done | criteria hold | T-M4.5-12, T-M4.5-V | S | 0.05 | — |

### 6.7 M4.6: the selected solve method — skipped (D-0014)

**Superseded in v6.** M3.3 selected no method: C4, the only admissible candidate, failed the 1.3x bar (M = 0.15, CALC-007 v5), and v0's solver stays (milestones.md v5). Every task T-M4.6-1 to T-M4.6-19 is **superseded**, and windows WT-e and WT-f are dropped. The v5.3 table is not repeated here; it stays in version 5.3 of this file for the record. Steps renumber in landing order: per-loading convergence is `2.0.0-dev.2` (SPEC-TECH-001 5.6).

### 6.8 M4.11: per-loading convergence as internal step `2.0.0-dev.2` — not run (decision #16)

**Superseded in v6.2 (D-0016).** Pete chose gate option B at T0 = 23:15 UTC on 1 December (decision #16): the build proceeds without per-loading convergence. M4.11 is not run. So there is no `2.0.0-dev.2`, no CALC-013, no WT-m, no WT-n and no R12 drop. M4.12 follows M4.5 and runs on `2.0.0-dev.1` (6.9). Every M4.11 task is superseded by decision #16, as listed below. The v6.1 table stays in version 6.1 of this file for the record. The M3.6 adoption record (T-M3.6-8) stays as the M3 record.

| ID | Task (v6.1 title) | Status (v6.2) |
|---|---|---|
| T-M4.11-1 | Confirm the local goal and that M4.11 applies; check R12 drop point 1 | **superseded** (decision #16) |
| T-M4.11-2 | Note: per-row stopping inside `toybwr.ToyBWR._solve`, citing M3.6 and `Lv` | **superseded** (decision #16) |
| T-M4.11-3 | Prototype: port the M3.6 PL variant and run the class S check | **superseded** (v6, lean rule; and decision #16) |
| T-M4.11-4 | Proceed decision | **superseded** (decision #16) |
| T-M4.11-5 | Build: per-row stopping in `_solve`; `MODEL_VERSION` `2.0.0-dev.2`; pytest bound tightened | **superseded** (decision #16). The pytest bound stays the B-8.2 ceiling (T-M4.10-16) |
| T-M4.11-20 | M4 standing pre-check before WT-m | **superseded** (decision #16) |
| T-M4.11-9 | Re-time the cost at the headline, opened with a product-layout A/A (WT-m) | **superseded** (decision #16). WT-m is removed |
| T-M4.11-6 | Class S check, V-13 on the adversarial set | **superseded** (decision #16) |
| T-M4.11-18 | CALC-012 rerun on the product (R3) | **superseded** (decision #16). The final-version rerun stays (T-M4.12-7) |
| T-M4.11-7 | Step baseline `_2.0.0-dev.2` | **superseded** (decision #16) |
| T-M4.11-19 | Keep or drop the step (decision #13, R12) | **superseded** (decision #16; R12 closed, 6.13) |
| T-M4.11-8 | CALC-013 before/after report | **superseded** (decision #16) |
| T-M4.11-21 | Standing pre-check before WT-n | **superseded** (v6.1, C2; and decision #16) |
| T-M4.11-11 | QA rerun of CALC-013, non-timing parts | **superseded** (decision #16) |
| T-M4.11-10 | Independent check of CALC-013 | **superseded** (decision #16) |
| T-M4.11-12 | One-page summary of CALC-013 for the single check-in | **superseded** (decision #16) |
| T-M4.11-13 | Tell the GA developers | **superseded** (decision #12; and decision #16) |
| T-M4.11-14 | Tag `2.0.0-dev.2` on the team branch | **superseded** (decision #16) |
| T-M4.11-15 | Docs fragment: per-loading convergence and batch independence | **superseded** (decision #16). The option C fragment is T-M4.8-11 |
| T-M4.11-V | Finder confirmations; F-0144 closed once R3 holds in the product | **superseded** (decision #16). F-0144 stays open until Pete's M7 sign-off covers the option C wording (T-M7-1; section 7) |
| T-M4.11-17 | Accept M4.11 (or record that it was dropped) | **superseded** (decision #16). The tasks that waited for it now wait for T-M4.5-15 |

### 6.9 M4.12: the final model version 2.0.0 (decision #12)

**(v6.3) Reopened under decision #18 (D-0034).** The tasks below made the first 2.0.0 (tag on `c477d3b`) and stay as its record. The final 2.0.0 is made again in M4.12b (6.14).

Stream: after the last internal step. **(v6.2) That is M4.5 (`2.0.0-dev.1`), under decision #16.** P1 and P2 apply to M4.12: T-M4.12-1 starts once the `2.0.0-dev.1` baseline exists (T-M4.5-6), alongside the end of M4.5, and T-M4.12-14 waits for M4.5's acceptance. **(v6.1, for the record)** P2 is taken: T-M4.12-1 to T-M4.12-7 start on the `2.0.0-dev.2` code and baseline once the step is kept, alongside the end of M4.11 (on `2.0.0-dev.1` after T-M4.5-6 under option C). WT-z is not run (C1).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.12-1 | Confirm the local goal; name the last internal step | Team Lead | milestones.md v5 M4.12; step records; decision #16 | note | last step named: **(v6.2)** `2.0.0-dev.1` (decision #16) | **(v6.2, P1 and P2 on M4.12)** T-M4.5-6 | S | 0.05 | — |
| T-M4.12-2 | Component spec: the final version | Architect | SPEC-TECH-001 v7.1 5.5, 5.6 step 5, 7.6, 7.7 (CALC-014; v7.2 7.7 when it returns) | `01-spec/components/final-version.md` | `MODEL_VERSION` `2.0.0`; baseline `_2.0.0`; lock switch; CALC-014 contents. **(v6.1)** CALC-014 has no speed-up section: per-loading convergence is not a solver step under 7.7 (F-0251 ruling, item 5). **(v6.2)** The per-step table has one step, from CALC-009 (decision #16) | T-M4.12-1 | S | 0.25 | — |
| T-M4.12-3 | Prototype: a baseline generated from a workspace export of the last step with `MODEL_VERSION` 2.0.0 equals the last step's baseline in every number | Test Engineer | generator, last-step export | note | every array bit-identical; only metadata differs | T-M4.12-2 | S | 0.25 | L |
| T-M4.12-4 | Proceed decision | Team Lead | T-M4.12-3 | record | proceed | T-M4.12-3 | S | 0.05 | — |
| T-M4.12-5 | Build: `MODEL_VERSION` `2.0.0` (nothing else) | Engineer | component spec | team branch commit | only that change in the diff; data hashes unchanged from the last step | T-M4.12-4 | S | 0.1 | L |
| T-M4.12-6 | Final baseline `_2.0.0`; both readers target it; bit-identity to the last step's baseline checked before the switch | Test Engineer | generator | `repo:toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json` | every number equals the last step's baseline; all earlier baselines kept; existing tests pass on 2.0.0 (5.6) | T-M4.12-5 | S | 0.3 | L |
| T-M4.12-18 | Standing pre-check before WT-z | — | — | — | **superseded (v6.1, C1):** WT-z is not run | — | — | — | — |
| T-M4.12-9 | CALC-014 speed-up of 2.0.0 against v0 | — | — | — | **superseded (v6.1, C1):** WT-z is not run; per-loading convergence is not a solver step under 7.7 (F-0251 ruling, item 5) | — | — | — | — |
| T-M4.12-7 | CALC-012 rerun on the final version (standing check; F-0149) | Test Engineer | CALC-012, the batch set | CALC-012 (new version, `2.0.0`) | tables of 6.9 item 3 for the final version; **(v6.2)** the number the manual states under option C (decision #16), which T-M4.8-7 puts into the manual | **(v6.1)** T-M4.12-5 | S | 0.4 | L |
| T-M4.12-8 | CALC-014 cumulative report | Engineer | SPEC-TECH-001 v7.1 7.7 (v7.2 7.7 when it returns); CALC-009; the v0 export | `build/calcs/CALC-014-final-version-report.ipynb` | 2.2 holds; items 1 to 7 for v0 vs `2.0.0`; the per-step contribution table ((v6.2) one step: CALC-009); the CALC-012 result (T-M4.12-7); **(v6.1)** no speed-up section (C1); "What one rerun changes"; step reports attached | T-M4.12-6, T-M4.12-7, **(v6.2)** T-M4.5-7 | L | 2.0 | H |
| T-M4.12-10 | Independent check of CALC-014 | Test Engineer | CALC-014 | check record | the reference-loading table and the step contributions recomputed independently and matching | T-M4.12-8 | M | 0.75 | H |
| T-M4.12-11 | QA rerun of CALC-014 | QA Reviewer | CALC-014 | rerun record | reproduces. **(v6.1)** CALC-014 has no timing part (C1), so WT-z2 is dropped | T-M4.12-8 | M | 0.75 | H |
| T-M4.12-12 | The single check-in with Pete: every step summary and the CALC-014 summary together | Customer Liaison | T-M4.5-10, CALC-014, `checkins.md` | check-in record; Pete's answer in `log/decisions.md` | Pete has seen every step report ((v6.2) CALC-009 only) and the cumulative report before the pull request. The 0.5 h assumes Pete answers promptly | T-M4.12-10, T-M4.12-11, T-M4.5-10 | S | 0.5 | — |
| T-M4.12-14 | Tag `2.0.0` on the team branch | Release Manager | all above | tag `2.0.0` | lock passes against `_2.0.0` (both readers); suite passes | T-M4.12-6, T-M4.12-12, **(v6.2, P2 on M4.12)** T-M4.5-15 | S | 0.1 | L |
| T-M4.12-13 | Tell the GA developers and the CPGA thread, once, before the pull request (B-8.9, 5.8) | Customer Liaison | final identifier, CALC-014 "What one rerun changes" | notice | sent once; carries the three 5.8 requests; says no internal step reached main | T-M4.12-14 | S | 0.2 | — |
| T-M4.12-15 | Docs fragment: the final version for GA users | Technical Writer | CALC-014, CALC-012 (final), SPEC-TECH-001 v7.1 12 | `docs/fragments/M4.12-final-version.md` | numbers match CALC-014 and CALC-012; internal steps not described (12) | T-M4.12-8 | S | 0.4 | — |
| T-M4.12-V | Finder confirmations | finders | M4.12 findings | status | generic | T-M4.12-11 | S | 0.1 | — |
| T-M4.12-17 | Accept M4.12 | Team Lead | all | done | M4.12 acceptance criteria hold | T-M4.12-13, T-M4.12-14, T-M4.12-V | S | 0.05 | — |

### 6.10 M4.7: inputs traced to sources; research rationale in the manual

Stream: documentation, from the gate onward, alongside the build (—, with one L task). Off the critical path; (v6.2) its acceptance comes about 3.7 h before T-M4.9-1 needs it (6.13; 5.3 h in v6.1).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.7-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.7 | note | restated | T-M3-3 | S | 0.05 | — |
| T-M4.7-2 | Component spec: provenance table, appendices and data `about` fields | Architect | SPEC-TECH-001 v7.1 8, 12; `research/literature-review.md` section 9 | `01-spec/components/provenance-and-rationale-docs.md` | structure set | T-M4.7-1 | S | 0.25 | — |
| T-M4.7-3 | Prototype: every B-7.1 input has a source or the plain words "assumed, no published source found" | Technical Writer, with the Researcher | `research/literature-review.md`, `research/literature-addendum-01.md`, `research/benchmarks.md` | draft provenance table | no blank row | T-M4.7-2 | M | 0.75 | — |
| T-M4.7-4 | Proceed decision | Team Lead | draft | record | proceed | T-M4.7-3 | S | 0.05 | — |
| T-M4.7-5 | Write the provenance table (B-7.1 to B-7.3), AC-12 appendix (F-0002), AC-13 CPR note (F-0001, F-0005, CALC-005), AC-14 rationale (hot worth; **(v6)** solver choice: v0 kept, with the M3.3 numbers and decision #14's V-13 rule; CPR), CMFD wording (F-0003) | Technical Writer | sources above; `reviews/QA-CIT-002.md`, `QA-CIT-003.md`; CALC-005; CALC-007 v5 | manual sections and appendices on the team branch | every number matches its notebook | T-M4.7-4, T-M3.3-16 (v0 stays) | L | 2.5 | — |
| T-M4.7-6 | Data `about` fields | Engineer (from the Writer's text) | T-M4.7-5 | data files in `toybwr/data/` and their copies in `ssga/data/` (same commit) | data hashes unchanged (`about` is excluded); data-copy guard and lock pass | T-M4.7-5, T-M4.10-14 | S | 0.3 | L |
| T-M4.7-7 | Technical accuracy review | Researcher | T-M4.7-5 | review | no claim beyond its source | T-M4.7-5 | M | 0.75 | — |
| T-M4.7-8 | Citation check of every citation in the docs | QA Reviewer | T-M4.7-5 | QA citation record | every citation checked | T-M4.7-7 | M | 0.75 | — |
| T-M4.7-V | Finder confirmations: F-0001, F-0002, F-0003, F-0005 (Researcher) and new findings | Researcher; finders | findings | status | closed by their finders | T-M4.7-8 | S | 0.1 | — |
| T-M4.7-10 | Accept M4.7 | Team Lead | all | done | criteria hold | T-M4.7-6, T-M4.7-V | S | 0.05 | — |

### 6.11 M4.8: user guide, manual update and glossary appendix

**(v6.3) Reopened under decision #18 (D-0034).** The tasks below stay as the record of the docs at `25ca531`. The rework is M4.8b (6.14).

Stream: documentation, alongside the build. **(v6.2)** P3 applies on `2.0.0-dev.1`: T-M4.8-7 takes its numbers from the `2.0.0-dev.1` baseline and the batch-dependence number from T-M4.12-7. So T-M4.8-7, T-M4.8-8 and T-M4.8-V run alongside M4.12 in C9, off the critical path (6.13). T-M4.8-11 drafts F-0144's option C wording in K1 (decision #16).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.8-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.8 | note | restated | T-M3-3 | S | 0.05 | — |
| T-M4.8-2 | Component spec: user guide, manual and README structure | Architect | SPEC-BEH-001 v4 14, 17; SPEC-TECH-001 v7.1 3, 9.5, 9.11, 12, 13 | `01-spec/components/user-guide-and-manual.md` | outline set, including "From GA code", "Using the results in an optimizer" and the README rows | T-M4.8-1 | S | 0.4 | — |
| T-M4.8-11 | **(v6.2, new; decision #16)** Docs fragment: batch dependence under option C (F-0144's option C wording) | Technical Writer | `findings/F-0144.md` (its option C wording); decision #16 (`log/decisions.md` row 16); SPEC-BEH-001 B-1.9 and B-8.0 (v5 when it carries the option C wording, milestones.md v5 section 5); SPEC-TECH-001 v7.1 6.9; the T-M4.8-2 outline | `docs/fragments/M4.8-batch-dependence.md` | F-0144's option C wording, with no change of meaning; every number in it left as a marked placeholder that names its source (T-M4.12-7: CALC-012 on the final version); Pete's voice; neutral wording (9.11); internal steps not described | T-M4.8-2, T-M3-3 (decision #16) | S | 0.3 | — |
| T-M4.8-3 | Prototype: the UC-001 section's code examples run as written | Technical Writer (draft); Test Engineer (runs them) | draft section | note | every snippet runs on the team branch, through `toybwr` and through `ssga.bwr_toy` where shown | T-M4.8-2, T-M4.4-12 | S | 0.4 | L |
| T-M4.8-4 | Proceed decision | Team Lead | T-M4.8-3 | record | proceed | T-M4.8-3 | S | 0.05 | — |
| T-M4.8-5 | User guide (UC-001 to UC-006, units for every result key, "From GA code", "Using the results in an optimizer", the quick-start diagnostic sentence, recording the version); manual describing `toybwr` for any optimizer; README rows and Quick Start; use-case appendices; Tables 6 and 7 as `toybwr` names (F-0024); batch-dependence statement: **(v6.2)** the T-M4.8-11 fragment (F-0144's option C wording, decision #16), with its number left for T-M4.8-7; Pete sees it in the M7 package (T-M7-1); **(v6)** the flux-error statement of decision #14 (SPEC-TECH-001 v7.1 12); glossary appendix; Pete's voice | Technical Writer | fragments of M4.1 to M4.5, M4.7, M4.10 and M4.12, and (v6.2) `docs/fragments/M4.8-batch-dependence.md` (T-M4.8-11); no M4.11 fragment | docs on the team branch; `docs/glossary.md` | every result key has its unit; Tables 6 and 7 match 3.1 and 3.4; the manual does not name `ssga`; no GA words in new text (9.11); internal steps not described | T-M4.8-4, **(v6.2)** T-M4.8-11 | L | 3.0 | — |
| T-M4.8-6 | F-0024 docstring parts; `toybwr/model.py` neutral docstring (9.11) | Engineer | `findings/F-0024.md` | code docstrings | lock passes (PATCH) | T-M4.8-4, T-M4.10-14 | S | 0.3 | L |
| T-M4.8-7 | Final numbers in the manual (B-8.8, B-11.2); **(v6.2)** the batch-dependence fragment put into the manual with its number | Technical Writer | **(v6.2, P3 on `2.0.0-dev.1`)** the `2.0.0-dev.1` baseline (bit-identical to `_2.0.0` under 7.6); CALC-012 on the final version (T-M4.12-7); `docs/fragments/M4.8-batch-dependence.md` (T-M4.8-11) | manual | every quoted number is that of `2.0.0-dev.1`, which 2.0.0 carries unchanged; T-M4.12-6's bit-identity check confirms it; **(v6.2)** the manual carries F-0144's option C wording, with the batch-dependence number from T-M4.12-7 in place of the placeholder | **(v6.2)** T-M4.5-6, T-M4.8-5, T-M4.8-11, T-M4.12-7 | S | 0.5 | — |
| T-M4.8-8 | QA review: docs against code | QA Reviewer | docs, team branch | review | names, keys, defaults and numbers match | T-M4.8-5, T-M4.8-7 | M | 0.75 | L |
| T-M4.8-V | Finder confirmations: F-0024 (Architect) and new findings | Architect; finders | findings | status | closed | T-M4.8-8 | S | 0.1 | — |
| T-M4.8-10 | Accept M4.8 | Team Lead | all | done | criteria hold | T-M4.8-V, T-M4.8-6 | S | 0.05 | — |

### 6.12 M4.9: integration (last M4 work)

**(v6.3) Reopened under decision #18 (D-0034).** The tasks below stay as the record of the run at `25ca531`. The rerun on the new 2.0.0 is M4.9b (6.14).

Stream: last. WT-g, then WT-h, back to back. **(v6.1; v6.2)** P4 is taken: T-M4.9-11, T-M4.9-1, T-M4.9-2 and T-M4.9-3 start once M4.5 is accepted ((v6.2) M4.11 is not run, decision #16), alongside M4.12's check-in; T-M4.9-4 waits for M4.12 and M4.8.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Est. h | Mark |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.9-11 | Recheck the CPGA branch tip before M4.9 (F-0159) | Engineer | `git ls-remote origin` (read only); `build/prototypes/cpga/COMMIT.txt` | note in `build/prototypes/cpga/` | as v5.3: the tip of `claude/project-thread-iijlec` recorded with the date; if it moved, the new commit is fetched and exported with `git archive`, `COMMIT.txt` updated, and the Team Lead and the Liaison told (R7); the remote-tracking ref is never used as the input by name | **(v6.2, P4)** T-M4.5-15 | S | 0.1 | L |
| T-M4.9-1 | Confirm the local goal | Team Lead | milestones.md v5 M4.9 | note | restated | T-M4.1-12, T-M4.10-14, T-M4.2-11, T-M4.3-11, T-M4.4-12, T-M4.5-15, T-M4.7-10 ((v6.2) no M4.11 dependency, decision #16) | S | 0.05 | — |
| T-M4.9-2 | Component spec: integration test set | Architect | SPEC-TECH-001 v7.1 3.10 to 3.12, 5.7, 9, 10.2; `log/external/cpga-interface-usage.md` | `01-spec/components/integration.md` | test set fixed | T-M4.9-1 | S | 0.25 | — |
| T-M4.9-3 | Prototype: the CPGA usage of EXT-CPGA-001 as a shim test, and the CPGA branch's real calls from a fresh export | Test Engineer | EXT-CPGA-001; `build/prototypes/cpga/` at the commit T-M4.9-11 records; workspace export of the branch at the `2.0.0` commit | shim test draft; note | both run on 2.0.0; **(v6.1)** the CPGA commit integrated against is named (moved here from T-M4.9-1) | T-M4.9-2, **(v6.1, P4)** T-M4.9-11, T-M4.12-5 | S | 0.5 | L |
| T-M4.9-4 | Integration tests through `ssga.bwr_toy`: reference GA, `benchmarks/` scripts, `tests/test_ssga.py`, CPGA shim (in the repository); CPGA branch calls (workspace export) | Engineer | component spec | `repo:tests/` integration tests; run note | all run unchanged on 2.0.0; saved results carry the 2.0.0 identifier | T-M4.9-3, **(v6.1, P4)** T-M4.12-17, T-M4.8-10 | M | 1.0 | L |
| T-M4.9-5 | Full suite on 2.0.0: both lock readers against `_2.0.0`; `toybwr` tests with `ssga` not importable; import-isolation test | Test Engineer | team branch | test results | passes in ≤ 5 minutes on one core | T-M4.9-4 | S | 0.2 | T (WT-g; not judged, no pre-check) |
| T-M4.9-12 | **(v6; v6.1)** M4 standing pre-check before WT-h | Engineer | the general rules above; SPEC-TECH-001 v7.1 11.3 | pre-check record in CALC-004 | ref = main (v0 export), test = 2.0.0; t_ref / t_test ≥ 0.80 at 240 / P = 75 stated with every raw time kept; on a fail WT-h does not open and a finding is raised | T-M4.9-5 | S | 0.1 | T (WT-h/pre) |
| T-M4.9-6 | CALC-004 rerun on 2.0.0 | Engineer | CALC-004 v2; **(v6.2)** CALC-009's solve and iteration counts (T-M4.5-7) | CALC-004 (final) | **(v6.2, decision #16; F-0255)** 2.0.0 against main as built, paired, at the 11.2 judged points. **B_h = 1.10 at every judged row:** pass when c ≤ 1.10; a clear fail when c_lo > 1.10; otherwise unresolved (rerun once under rule 3, then the Team Lead). The checks-alone row is unchanged. There is no c_m (no WT-m). CALC-009's counts are cited beside the WT-h rows; if any count changes by more than 2% at any entry point, the notebook says in words that the 1.10 budget also covers the hot-worth work change (information, not a new bar). Cites SPEC-TECH-001 v7.1 11.2 ("Basis on 2.0.0", its option C case: c_m = 1, B_h = 1.10), and v7.2 11.2 when it returns | T-M4.9-12 (passed), T-M4.5-7 | S | 0.8 (window about 0.6) | T (WT-h) |
| T-M4.9-7 | QA review of integration | QA Reviewer | above | review | criteria met | T-M4.9-5, T-M4.9-6 | S | 0.4 | — |
| T-M4.9-8 | Branch ready for the single pull request | Release Manager | team branch | ready state | clean history; tags 1.0.0, every step tag and 2.0.0 present; all baselines in `toybwr/tests/data/` | T-M4.9-7 | S | 0.25 | — |
| T-M4.9-V | Finder confirmations | finders | M4.9 findings | status | generic | T-M4.9-7 | S | 0.1 | — |
| T-M4.9-10 | Accept M4.9 and hold the M4→M5 gate | Team Lead | all | gate record | M4 criteria hold; general docs exist | T-M4.9-8, T-M4.9-V | S | 0.1 | — |

### 6.13 Schedule: windows, dispatch cycles and critical path (re-clocked from T0 in v6.2)

**(v6.2, D-0016)** Pete chose gate option B at **T0 = 23:15 UTC on 1 December** (decision #16): the build proceeds without per-loading convergence. The option C table of v6.1 is now the plan from K8 on. I re-clocked it from T0 and gave it full detail. The v6.1 table with per-loading convergence and the R12 drop points are removed; they stay in version 6.1 of this file for the record. The cycle rules are unchanged: the Team Lead accepted my count (F-0256 item 2, option (a)).

**Timing windows in M4, one at a time and in this order:**

| # | Window | Task | Judged under 11.1? | Pre-check task | Window h (kept from v6) |
|---|---|---|---|---|---|
| 1 | WT-a0 | T-M4.1-3 (suite-timing prototype) | no | — | 0.15 |
| 2 | WT-a | T-M4.1-8 (full suite, unchanged code) | no | — | 0.15 |
| 3 | WT-s | T-M4.10-10 (full suite on the split) | no | — | 0.15 |
| 4 | WT-b | T-M4.3-3 (CALC-004 v1, checks alone) | yes | T-M4.3-12 | 0.1 + 0.15 |
| 5 | WT-d | T-M4.4-8 (CALC-004 v2, hardened 1.0.0; takes over WT-c) | yes | T-M4.4-15 | 0.1 + 0.6 |
| 6 | WT-g | T-M4.9-5 (full suite on 2.0.0) | no | — | 0.2 |
| 7 | WT-h | T-M4.9-6 (CALC-004 on 2.0.0, B_h = 1.10 at every judged row) | yes | T-M4.9-12 | 0.1 + 0.6 |

Dropped: WT-c (folded into WT-d), WT-e and WT-f (M4.6 skipped), WT-z and WT-z2 (C1), and **(v6.2) WT-m and WT-n, with their pre-checks and A/A runs (decision #16)**. There is no window in M5. During any window, every H and L task pauses; only — tasks go on. Every window length is a planning estimate, not a judged result. T-M4.3-2 replaces the WT-d and WT-h lengths with its computed figure.

**How I count (the F-0251 ruling; unchanged except where marked).**
1. **One dispatch cycle is 0.6 h:** one group run, its return and the Team Lead's acceptance.
2. **The Team Lead's own steps take no cycle.** "Confirm the local goal" is done when the dispatch is written. Proceed and accept decisions are taken at acceptance. So a cycle ends wherever a Team Lead decision or a customer answer sits on the chain.
3. **Between two such points, tasks run as one group in dependency order,** across roles. This is how D-0012's group GS-lean and D-0013's Engineer run worked. Tasks that one role does in one run count once.
4. **Window lengths are kept,** each with its 0.1 h pre-check where it has one. They are added to the cycle that holds the window, because everything else on the machine pauses.
5. **Rework cycles:** one each at M4.4 and M4.9, and two in M5. (v6.2) The M4.11 rework cycle goes with M4.11. The 1.0.0 tag runs in the rework cycle, after any fix.
6. **Each customer step takes one cycle** (the check-in T-M4.12-12, the appendices T-M6-1 and the sign-off T-M7-1). This assumes Pete answers within the cycle.
7. **Compute outside windows fits in its cycle.** This covers the H notebooks: CALC-006, CALC-009 (with its counts) and CALC-014. (v6.2) There is no CALC-013.
8. **P1 to P4 and C1 to C3 are taken.** (v6.2) P1 and P2 apply to M4.12, which starts on the `2.0.0-dev.1` baseline. P3 and P4 point at M4.5 in place of M4.11.

**Cycle table (v6.2): the plan.** Hours are from T0 = 23:15 UTC on 1 December (Pete's gate answer, T-M3-3 = 0). Clock times are UTC on 2 December unless marked. "→" means "then, in the same group run". K1 to K7 are as in v6.1, re-clocked; C8 to C20 are v6.1's option C table in full detail.

| Cycle | Hours | Clock | On the critical path | Alongside, off the path | Ends with (Team Lead) |
|---|---|---|---|---|---|
| K1 | 0.00–0.75 | 23:15 (1 Dec)–00:00 | T-M4.1-1; T-M4.1-2 → T-M4.1-3 (WT-a0), T-M4.1-6; T-M4.1-10 | T-M4.7-1, T-M4.8-1; T-M4.7-2, T-M4.8-2 → T-M4.7-3, **(v6.2)** T-M4.8-11 (option C batch-dependence fragment); T-M2.8-5 (L; pauses during WT-a0) → Architect closes F-0136 | T-M4.1-4, T-M4.7-4 |
| K2 | 0.75–1.50 | 00:00–00:45 | T-M4.1-5 → T-M4.1-7 → T-M4.1-8 (WT-a) and T-M4.1-9 → T-M4.1-V | T-M4.7-5 → T-M4.7-7 → T-M4.7-8 → T-M4.7-V | T-M4.1-12 |
| K3 | 1.50–2.25 | 00:45–01:30 | M4.10 in one run: T-M4.10-1; T-M4.10-2 → T-M4.10-5, -6, -7, -12 → -8, -16, -9, -11, -15 → -10 (WT-s) → -V | — | T-M4.10-14 |
| K4 | 2.25–3.10 | 01:30–02:21 | T-M4.4-1, T-M4.3-1, T-M4.2-1; T-M4.4-2, T-M4.3-2, T-M4.2-2 → T-M4.4-3; the prototype checks → T-M4.3-12 and T-M4.3-3 (WT-b); T-M4.4-6, -14, T-M4.3-6 (tests from the spec) | T-M4.2-3 (H); T-M4.4-10, T-M4.3-9; T-M4.7-6 | T-M4.4-4, T-M4.3-4, T-M4.2-4, T-M4.7-10 |
| K5 | 3.10–4.40 | 02:21–03:39 | T-M4.4-5 → T-M4.4-13; T-M4.3-5 → T-M4.4-15 and T-M4.4-8 (WT-d) → T-M4.4-7, T-M4.3-8 → T-M4.4-V, T-M4.3-V | T-M4.2-5 → T-M4.2-6 (H; pause during WT-d) | T-M4.3-11 |
| K6 | 4.40–5.00 | 03:39–04:15 | M4.4 rework cycle → T-M4.4-9 (tag 1.0.0) | T-M4.2-7, T-M4.2-8 → T-M4.2-V | T-M4.4-12, T-M4.2-11 |
| K7 | 5.00–5.60 | 04:15–04:51 | T-M4.5-1; T-M4.5-2 → T-M4.5-3 | T-M4.8-3 | T-M4.5-4, T-M4.8-4 |
| C8 | 5.60–6.20 | 04:51–05:27 | T-M4.5-5 → T-M4.5-6 → (P1) T-M4.12-1 (names `2.0.0-dev.1`) → T-M4.12-2 → T-M4.12-3; T-M4.5-7 (CALC-009 with the counts) → T-M4.5-8, T-M4.5-9 → T-M4.5-10; T-M4.5-13 → T-M4.5-12 (tag `2.0.0-dev.1`) → T-M4.5-V | T-M4.8-5, T-M4.8-6 | T-M4.5-15, T-M4.12-4 |
| C9 | 6.20–6.80 | 05:27–06:03 | T-M4.12-5 → T-M4.12-6, T-M4.12-7 → T-M4.12-8 → T-M4.12-10, T-M4.12-11, T-M4.12-15 | (P3) T-M4.12-7 → T-M4.8-7 → T-M4.8-8 → T-M4.8-V | T-M4.8-10 |
| C10 | 6.80–7.40 | 06:03–06:39 | T-M4.12-12 (the single check-in with Pete) | (P4) T-M4.9-11; T-M4.9-1; T-M4.9-2 → T-M4.9-3 | Pete's answer recorded |
| C11 | 7.40–8.00 | 06:39–07:15 | T-M4.12-14 (tag `2.0.0`) → T-M4.12-13 (one notice) → T-M4.12-V | — | T-M4.12-17 |
| C12 | 8.00–9.50 | 07:15–08:45 | T-M4.9-4 → T-M4.9-5 (WT-g) → T-M4.9-12 and T-M4.9-6 (WT-h, B_h = 1.10) → T-M4.9-7 → T-M4.9-8 → T-M4.9-V | — | — |
| C13 | 9.50–10.10 | 08:45–09:21 | M4.9 rework cycle | — | T-M4.9-10 (M4→M5 gate) |
| C14 | 10.10–10.70 | 09:21–09:57 | T-M5-1, T-M5-2, T-M5-3 (T-M5-4 superseded: nothing to time, no window) | — | — |
| C15 | 10.70–11.30 | 09:57–10:33 | T-M5-5 → T-M5-6 | — | — |
| C16, C17 | 11.30–12.50 | 10:33–11:45 | M5 rework cycles 1 and 2 | — | T-M5-7 (M5→M6 gate) |
| C18 | 12.50–13.10 | 11:45–12:21 | T-M6-1 (appendices with Pete), T-M6-2, T-M6-3 | — | — |
| C19 | 13.10–13.70 | 12:21–12:57 | T-M7-1 (Pete's sign-off; the M7 package shows F-0144's option C wording) | — | — |
| C20 | 13.70–14.30 | 12:57–13:33 | T-M7-2 (the single pull request) | — | **pull request open at T0 + 14.3 h, about 13:33 UTC** |

**Result.**

| Plan (decision #16; P1 to P4 and C1 to C3 taken) | Hours from T0 | Pull request opens (2 December, UTC) | Margin to 22:00 |
|---|---|---|---|
| Expected (cycle count) | **14.3** | **about 13:33** | 8 h 27 min |
| Latest on the link sensitivity (below) | about 15.5 to 16 | about 14:45 to **15:15** | 6 h 45 min at the late end |

Both are ahead of the 18:00 to 22:00 window, with no M3-style rework. Each M3-style round of timing rework adds a cycle plus its window, about 1.3 h at WT-d or WT-h. Two such rounds on top of the late end still open the pull request at about 17:51 UTC.

**Link sensitivity.** Four cycles hold long chains: K3, K5, C9 and C12, with four to six links each. If each link takes 15 minutes, the top of today's 3 to 15 minute range, those cycles run about 0.3 to 0.4 h over. That puts the path at about 15.5 to 15.9 h, so the latest is about T0 + 16 h (about 15:15 UTC). As the F-0256 ruling did for the count with per-loading convergence, I suggest that the Liaison gives Pete this band: about 13:33 to 15:15 UTC.

**Off the path,** each milestone is accepted before the task that needs it:
- M4.7 at 3.1 h (02:21) and M4.2 at 5.0 h (04:15). T-M4.9-1 needs both at C10 (6.8 h, 06:03).
- M4.8 at 6.8 h (end of C9, 06:03). T-M4.9-4 needs it at C12 (8.0 h, 07:15). If C9's chain runs long, M4.8's acceptance moves into C10 or C11 and still comes first.
- T-M2.8-5 runs in K1, ahead of M4.2 (K4).

**R12 on the schedule.**

| Risk | Status (v6.2) |
|---|---|
| R12: a late number-moving step delays the final version | **closed by decision #16.** Per-loading convergence is not built, so there is nothing to drop and no drop point. The only number-moving step is M4.5 (hot worth), which is on the path above. F-0256 is closed as moot |

Under decision #16, the manual carries F-0144's option C wording (T-M4.8-11, T-M4.8-7), and Pete sees it in the M7 package (T-M7-1). There is no separate card and no wait.

These are planning counts, not measurements. They assume each of Pete's answers (check-in, appendices, sign-off) comes within its cycle. The Team Lead can rescale the cycle length; the clock times then move by the same share.

### 6.14 Decision #18 rework: M4.13, M4.12b, M4.9b, M4.8b, M4.14, then M5b to M7 (new in v6.3, D-0034)

**Decision #18** (`log/decisions.md` row 18; Pete, 2026-12-08 03:08Z: "Fix it in 2.0.0 now"):
- Control cells are centred on the core centre. The cell block is (node + 1) // 2 in each direction: the centre cell holds 1 quarter node, symmetry-plane cells hold 2, and interior cells hold 4.
- A cell has a blade only if it has 4 assemblies in the full core. Other edge assemblies are never rodded. The counts of bladed cells and unrodded nodes are 17/11 (240), 39/11 (560) and 52/14 (764).
- Octant symmetry is kept. No data file changes.
- Pete also asked for a stand-alone programmer's manual, written after the fix and before the PR (M4.14).

**Pete's G18 answers (v6.4, D-0035; `log/decisions.md` rows 19 and 20):**
- **Decision #19** (F-0376 option (A)). `cell` and `n_cells` follow the decision #18 cells, every cell bladed or not (240: 17 → 22 cells). A new additive attribute, `cell_bladed`, gives a boolean per cell. The GA and the CPGA cross over on the corrected cells. There is no GA code change, and EXT-CPGA-001's names and calls are unchanged; only their values change.
- **Decision #20** (accept, SDM non-binding). Build as prototyped, with no data change. SDM is computed as today and documented as non-binding on 2.0.0 (reference SDM +0.014, +0.021 and +0.023 Δk). **(v6.5, F-0387 (b))** A few random loadings violate SDM, and every one of them also violates bundle power (SPEC-BEH-001 v5.6). The stuck rod is the symmetric set among bladed cells. The 2.x V-13 rule holds the 764 slow set {330, 331, 332, 333, 340} to its measured values (worst warm 1.3416e-4, set 340; worst flat 1.2543e-4, set 331). Sets 334, 335 and 339 go back to 1e-4.

**Shape** (D-0034 notes, section 1):
- the internal step `2.0.0-dev.2` (M4.13), with its own baseline, tag and before/after report, CALC-015;
- then the final `2.0.0` again (M4.12b): bit-identical baseline, the local tag `2.0.0` moved from `c477d3b` to the new commit B (T2), and CALC-014 v2.

The released identifier stays `2.0.0` (notes, section 3).

**Repository rule (D-0034).** Writes go only in `/home/user/ga-team` on `toybwr-hardening`, after `25ca531` ((v6.5, D-0036) now after `bd7a810`). Never write `.devteam/` there, and never push. Commit only the named files, with `git status` before each commit. After T2, only `toybwr/tests/`, `tests/`, `benchmarks/analyze.py`, `docs/` and `README.md` may change (v6.5, D-0036).

**Escalation triggers** (notes, section 2). Each goes to the Team Lead, and through the Liaison to Pete, before anyone changes data or bounds:
1. limits: the reference loading's binding limits change, it becomes infeasible, or the F-0312 picture changes materially (T-M4.13-3). No data retuning;
2. decision #17: the slow 764 map set or any of the eight maps' flat or warm values change (T-M4.13-4, CALC-006 v5);
3. interface: a public output changes shape, or something EXT-CPGA-001 lists changes (T-M4.13-2);
4. timing: a WT-h row fails, or stays unresolved after one rerun (T-M4.9b-6).

**Order and time** (D-0034 notes, section 4; (v6.5) P2 onward as D-0036 sets it; the Team Lead's estimates):

| Phase | Tasks | About |
|---|---|---|
| P0 | T-M4.13-2, -3, -4, T-M2.3-26; T-M4.14-1 after T-M4.13-2. **Done** | 1.5 h |
| G18 | T-M4.13-5. **Done (v6.4): proceed on decisions #19 and #20** | — |
| P1 | T-M4.13-6 → T-M4.13-7 (tag `2.0.0-dev.2`) → T-M4.13-8 and T-M4.13-9 → T-M4.13-10 → T-M4.13-12. **Done (v6.5): M4.13 accepted, commits 37be9f9 and bd7a810.** T-M4.13-11 continues in P2 | — |
| P2 (v6.5) | Engineer: the F-0387 (d) docstring commit, CALC-015 v1.1 (F-0387 (a)), then T-M4.12b-5 → T-M4.12b-6 (T2; F-0378 handed over) → T-M4.12b-14 (tag moved; REL-BRANCH v5.2) → T-M4.9b-4 → T-M4.9b-12 → T-M4.9b-6 (WT-h, WT-h2); T-M4.9b-5 (WT-g) after T-M4.9b-4, outside his windows; T-M4.9b-7 and T-M4.13-11 (QA confirmations of F-0387, F-0377, F-0378 and F-0385) after WT-g and WT-h; T-M4.12b-13 after the tag moves → T-M4.12b-17; T-M4.9b-10 | about 1.5 to 2 h |
| D (v6.5) | T-M4.8b-12 (figures, after the tag; may run beside the integration rerun outside the windows) → T-M4.8b-7 and T-M4.14-3 (the six PENDING marks, after the figures and T2); T-M6-2b after T2 and CALC-014 v2 → T-M4.8b-14 (voice and two-space pass) → T-M4.8b-13 (docs commit) → T-M4.8b-8 and T-M4.14-5, and T-M5b-1 and T-M4.14-6, in parallel → T-M4.8b-10 and T-M4.14-7 | about 3 h, overlapping P2 by about 1 h |
| Rework and sweep | T-M5b-5 → T-M5b-6 → T-M5b-7 (the RM's sweep and the M5→M6 gate) | about 1 h |
| M7 | T-M7-1b (one card to Pete), then T-M7-2 (held until then; as D-0033, on the new head) | Pete + 0.5 h |

**(v6.5)** From D-0036's launch to Pete's card is about 4.5 to 5 h of team time (D-0036 notes, section 5). A review finding that moves a number goes to the Team Lead first.

**Machine marks.** WT-g, the pre-check, WT-h and WT-h2 are timing windows. Each runs alone, with only — tasks alongside, and every H and L task pauses while one is open.

#### M4.13: decision #18 control cells as internal step `2.0.0-dev.2`

**Status (v6.5, D-0036): accepted** (T-M4.13-12). The step is at commits 37be9f9 and bd7a810, with the tag `2.0.0-dev.2`. CALC-015, CALC-014 v2, CALC-006 v5 and CALC-012 v5 are reproduced by the TE and QA, and the data hashes are unchanged. T-M4.13-1 to -10 and -12 are done. T-M4.13-11 runs in P2: QA confirms F-0387 (a) to (d), F-0377, F-0378 and F-0385 as each is handed over. The F-0387 (a) and (d) fixes are the Engineer's, before T2.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.13-1 | Confirm the local goal of M4.13 | Team Lead | D-0034 | note | restated | D-0034 | S | — |
| T-M4.13-2 | Component spec `01-spec/components/control-cells.md` (SPEC-COMP-M4.13-CELLS v1), with SPEC-TECH-001 v7.18 (5.6 step list, 3.x geometry text) and SPEC-BEH-001 v5.5 (control-cell description, Figure 1 text), each with a change note. It settles D-0034 items 1 to 6: unbladed nodes never rodded (stuck-rod candidates are bladed cells only); every public output whose shape or meaning changes; today's node weighting kept; the version steps (dev.2 commits A and B; final 2.0.0 commits A and B; tag moved); CALC-015 and CALC-014 v2; what reruns under integration.md 7.2 item 1. **(v6.4, D-0035)** Finished on decisions #19 and #20: `cell`/`n_cells` follow the corrected cells and `cell_bladed` is added, stated in the interface section and in what the CPGA notice must say; SDM computed as today and stated as non-binding, with the stuck rod the symmetric set among bladed cells and no data change; the 2.x V-13 rule names {330, 331, 332, 333, 340} with their measured bounds, sets 334, 335 and 339 back to 1e-4, the 1.x rule unchanged. The Architect closes F-0376 when the spec is out | Architect | `log/decisions.md` row 18; `build/prototypes/cells/liaison-cells.py`; SPEC-TECH-001 v7.17; SPEC-BEH-001 v5.4; components hot-worth-step, final-version (v1.5), integration (v2), version-stamp-seam-diagnostics; `log/external/cpga-interface-usage.md` | SPEC-COMP-M4.13-CELLS v1; SPEC-TECH-001 v7.18; SPEC-BEH-001 v5.5 | items 1 to 6 settled, or item 2 (interface) raised to the Team Lead; **(v6.4)** D-0035 items 1 to 4 written | D-0034 (P0); (v6.4) decisions #19 and #20 | M | — |
| T-M4.13-3 | Prototype the fix in a workspace export of `25ca531`, and the impact note | Engineer | `log/decisions.md` row 18; `liaison-cells.py`; CALC-014; `findings/F-0312.md` | prototype export; `build/prototypes/cells/NOTE-T-M4.13-3.md` | all three cores reported: cells, bladed cells, rod groups and unrodded nodes (17/11, 39/11, 52/14); the reference loading's outputs; which limits bind; the F-0312 four numbers; the rod search converges on the regression set. No data file or other code changed | D-0034 (P0); aligns to T-M4.13-2 when it lands | M | L |
| T-M4.13-4 | Independent cell map (own implementation, node by node, octant symmetry, centre and plane counts, cross-checked with `liaison-cells.py`); V-13 on the prototype against V13_MAP_RECORD (sets 330 to 335, 339, 340); CALC-012 batch-effect maxima as a quick read | Test Engineer | `build/prototypes/cells/`; CALC-006; CALC-012; `toybwr/tests/test_physics.py` (via the export) | `build/prototypes/cells/NOTE-T-M4.13-4.md` | items 1 to 3 reported | T-M4.13-3 (export exists) | M | H |
| T-M4.13-5 | Proceed decision (G18) on the P0 notes, or an escalation to Pete (notes, section 2) | Team Lead | T-M4.13-2, T-M4.13-3, T-M4.13-4 | decision record | proceed recorded, or the escalation sent. P1 does not wait for Pete unless a trigger fires. **(v6.4) Done:** triggers 1 to 3 fired; Pete answered (decisions #19 and #20), and D-0035 is the proceed | T-M4.13-2, T-M4.13-3, T-M4.13-4 | S | — |
| T-M4.13-6 | Commit A of `2.0.0-dev.2` on `toybwr-hardening` after `25ca531`: the decision #18 code in `toybwr/model.py` and `MODEL_VERSION` `2.0.0-dev.2`; no data change; the lock fails on purpose. **(v6.4)** It holds the cell rule, `cell_bladed`, and the rod map, cold rodded map and stuck-rod choice over bladed cells only, made from the prototype aligned to the spec | Engineer | control-cells spec; `release/team-branch.md` | commit A | committed; the failing tests and why recorded | T-M4.13-5 (proceed) | M | L |
| T-M4.13-7 | Commit B of `2.0.0-dev.2`: baseline `_2.0.0-dev.2` (`.npz`, `.json`), both lock readers select it; the V-13 fast set and V13_MAP_RECORD values for 2.x only if the Team Lead has ruled on them (notes, section 2); the T-M4.13-4 cell-map test as a regression test. Annotated local tag `2.0.0-dev.2`. **(v6.4)** Test files and baseline only: `test_physics.py`'s cold-map rebuild (near line 839) takes the cell map from the model; V13_MAP_RECORD for 2.x holds {330, 331, 332, 333, 340} with the NOTE-T-M4.13-4 values; V13_FAST_SET re-stored per core; the cell-map test covers `cell_bladed`; any GA-side test that pins `n_cells` or cell counts updated, with the change listed | Test Engineer | control-cells spec; `build/prototypes/cells/`; `release/team-branch.md` | commit B; tag `2.0.0-dev.2` | suite passes; tagged | T-M4.13-6 | M | L |
| T-M4.13-8 | CALC-015 (`2.0.0-dev.1` → `2.0.0-dev.2`, in the form of CALC-009), then CALC-014 v2 (v0 → the new 2.0.0, numerically `2.0.0-dev.2`): the F-0312 numbers, the reference-loading table, the per-step table (CALC-009, CALC-015), and the solve and iteration counts per entry point for WT-h. **(v6.4)** Builds on CALC-016 (the impact notebook), cited as the prototype record, not duplicated; states which limits bind on each core (SDM does not); the best search run with 5 seeds on each core, each reported, as information only | Engineer | CALC-009; CALC-014 | `build/calcs/CALC-015-*.ipynb` v1; `build/calcs/CALC-014-final-version-report.ipynb` v2 | both written; the notebook done-when of 2.2 holds | T-M4.13-7 (tag) | L | H |
| T-M4.13-9 | CALC-006 v5 (V-13, all cores, the adversarial set) and CALC-012 v5 (batch effect; the final-version tables for the manual) on `2.0.0-dev.2`; CALC-008 only if the spec says it applies; the independent check of CALC-015's reference table. **(v6.4)** If the tag's V-13 values differ from NOTE-T-M4.13-4 at five figures, or the set changes, stop and tell the Team Lead | Test Engineer | `build/calcs/`; control-cells spec | CALC-006 v5; CALC-012 v5; check record | written; 2.2 holds | T-M4.13-7 (tag) | L | H |
| T-M4.13-10 | QA review of commits A and B against the spec; reruns of CALC-015 and CALC-014 v2; read CALC-006 v5 and CALC-012 v5. **(v6.4)** Also: `cell_bladed` matches the rule; no test keeps its own copy of the cell rule; data hashes unchanged. Confirms F-0377 and F-0378 if their finders hand them over | QA Reviewer | control-cells spec; `build/calcs/`; `release/team-branch.md` | `reviews/QA-REVIEW-M4.13.md` | every rerun reproduces or has a finding | T-M4.13-8, T-M4.13-9 | M | H |
| T-M4.13-11 | **(v6.4, F-0383)** Finder confirmations for M4.13 findings. **(v6.5, D-0036)** QA confirms F-0387 (a) to (d), and F-0377, F-0378 and F-0385 when handed over, and checks T2's bit-identity record | finders; QA Reviewer | M4.13 findings; F-0387 | finding status | generic; F-0387 closed or reopened | T-M4.13-10; **(v6.5)** for F-0387: the docstring commit, CALC-015 v1.1, REL-BRANCH v5.2 and this plan | S | — |
| T-M4.13-12 | Accept M4.13 | Team Lead | all of the above | acceptance record | M4.13 criteria hold (milestones.md v6) | T-M4.13-10, T-M4.13-11 | S | — |

#### M4.12b: the final 2.0.0 again (decision #18)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.12b-5 | Commit A of the final version: `MODEL_VERSION` `2.0.0`, nothing else | Engineer | final-version spec; control-cells spec | commit A | committed | T-M4.13-12; **(v6.5)** the F-0387 (d) docstring commit (before T2) | S | L |
| T-M4.12b-6 | Commit B (T2): regenerate `_2.0.0`, bit-identical in every array to `_2.0.0-dev.2` before the switch; the metadata pin test (F-0311 item 2) updated; both lock readers select it. **(v6.5)** F-0378 handed to its confirmer, or closed | Test Engineer | final-version spec; `release/team-branch.md`; F-0378 | commit B (T2) | bit-identity shown; suite passes | T-M4.12b-5 | S | L |
| T-M4.12b-14 | Move the annotated local tag `2.0.0` to T2; record the old commit `c477d3b`, why it moved (decision #18) and the new validity rule in `release/team-branch.md`; lock and suite checks; the integration.md 7.2 item 2 `ls-remote` check; tag message cites decisions #17 and #18. **(v6.5, D-0036)** The tag message cites decisions #17 to #20. REL-BRANCH v5.2 also records the `2.0.0-dev.2` tag at bd7a810 (F-0387 (c)) and the docstring commit, and the validity rule adds `docs/` and `README.md` | Release Manager | `release/team-branch.md`; final-version and integration specs | tag `2.0.0` on T2; record | tag moved; record written | T-M4.12b-6 | S | L |
| T-M4.12b-13 | Corrected notice to the CPGA thread: the 2.0.0 numbers changed before release (control cells); identifier and interface unchanged; rerun on the pushed 2.0.0. **(v6.4)** It states that the `cell`/`n_cells` values change (240: 17 → 22 cells), with names and calls unchanged, and names `cell_bladed`. **(v6.5)** It also says that the docstrings of `ssga/reference_ga.py` changed (the file also exists on the CPGA branch) | Customer Liaison | the tag record; CALC-014 v2 | notice | sent once | T-M4.12b-14 | S | — |
| T-M4.12b-17 | **(v6.4, F-0383)** Accept M4.12b | Team Lead | all of M4.12b | acceptance record | M4.12b criteria hold | T-M4.12b-14, T-M4.12b-13 | S | — |

#### M4.9b: integration and timing on the new 2.0.0

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.9b-4 | Integration on T2: rerun I-1 to I-4 and I-6 to I-7 (integration.md 7.2 item 1); I-4's CPGA values against the earlier run, as information. **(v6.4)** The I-1 shim and the I-4 real calls must pass unchanged with the new cell counts | Engineer | integration spec (v2) | integration run note | every rerun recorded; no code changed | T-M4.12b-14 | M | L |
| T-M4.9b-5 | WT-g on T2: full suite with both lock readers (separate processes), `toybwr` with `ssga` not importable, the isolation test; at most 5 minutes on one core; `tests/TEST-RESULTS-2.0.0.md` v3 | Test Engineer | `release/team-branch.md`; `tests/TEST-RESULTS-2.0.0.md` | WT-g record; TEST-RESULTS v3 | pass recorded | T-M4.9b-4; **(v6.5)** outside the Engineer's windows | S | T (WT-g) |
| T-M4.9b-12 | The M4 standing pre-check before WT-h: t_ref / t_test ≥ 0.80 at 240 / P = 75 | Engineer | input-checks spec; CALC-004 | pre-check record in CALC-004 | pass stated with raw times kept; on a fail WT-h does not open and it goes to the Team Lead | T-M4.9b-4 | S | T (WT-h/pre) |
| T-M4.9b-6 | WT-h (CALC-004 v4): B_h = 1.10 at every judged row, with c / (1 + work change) per row as information (as D-0025), using CALC-015's counts; then WT-h2. A row that fails or stays unresolved after one rule-3 rerun goes to the Team Lead. No code change | Engineer | CALC-004; CALC-015; integration and input-checks specs | `build/calcs/CALC-004-timing-overhead.ipynb` v4 | all judged rows stated; 2.2 holds | T-M4.9b-12 (passed), T-M4.13-8 | M | T (WT-h, WT-h2) |
| T-M4.9b-7 | QA review of the integration rerun, CALC-004 v4's judged readings and WT-g, as in T-M4.9-7 | QA Reviewer | integration spec; CALC-004; `tests/` | `reviews/QA-REVIEW-M4.9b.md` | written | T-M4.9b-5, T-M4.9b-6 | S | — |
| T-M4.9b-10 | **(v6.4, F-0383)** Accept M4.9b and hold the M4→M5 gate again | Team Lead | all of M4.9b; M4.12b | gate record | M4.9b criteria hold | T-M4.9b-7, T-M4.12b-17 | S | — |

#### M4.8b: docs on the new 2.0.0

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.8b-12 | Redraw the manual's Figures 1 to 3 with `make_figures.py` on the new 2.0.0: Figure 1 shows bladed cells and never-rodded assemblies distinctly on each core shown; the k = 1 line of Figure 3 distinct from the gridlines; files to the Writer. **(v6.5, D-0036)** Figure 1 shows the centre cell, the plane cells and the cell outlines of decision #18, with a legend; the script takes the cell map from the model, never from its own copy of the rule | Engineer | `docs/bwr-toy/manual/make_figures.py`; control-cells spec | Figures 1 to 3 | redrawn | T-M4.12b-14 | S | L |
| T-M4.8b-7 | User manual, guide, README rows and glossary: the control cells as decision #18 sets them; every number, table and Figure 1 to 3 caption redone from the new calcs (batch-effect table 12.2, decision #17 Table 12-1 if its values change, the F-0312 numbers, Appendix E, the cycle-length figures); no internal ids; "the developers"; Pete's voice. Handed to the Liaison for the voice pass. **(v6.4)** `cell` and `n_cells` described as the GA's crossover regions and `cell_bladed` as the blade flag, in the guide's "From GA code"; SDM stated as non-binding on 2.0.0 with the reference margin, and any text that says it binds or that about a third of random loadings violate it removed; **(v6.5)** the wording is SPEC-BEH-001 v5.6's: a few random loadings violate SDM, and every one of them also violates bundle power; the five-map decision #17 wording and Table 12-1 from CALC-006 v5. **(v6.5, D-0036)** Clear the three PENDING figure captions (the Figure 1 caption says what is bladed and what is never rodded); check that no public text says "2 x 2" cells starting at the symmetry plane; check F-0385 item 4 (rod search convergence in every mode); then hand to the Liaison (T-M4.8b-14) | Technical Writer | `docs/`; control-cells spec; CALC-014 v2, CALC-015, CALC-012 v5, CALC-006 v5; `release/team-branch.md` | docs ready for the voice pass | no stale number; **(v6.5)** no PENDING mark in docs | section text: T-M4.13-2; numbers: T-M4.13-8, T-M4.13-9; captions: T-M4.8b-12; **(v6.5)** T-M4.12b-6 (T2) | L | — |
| T-M4.8b-14 | **(v6.4, F-0383)** Voice pass on the manual, guide and programmer's manual | Customer Liaison | T-M4.8b-7 and T-M4.14-3 outputs | voiced files | both documents voiced | T-M4.8b-7, T-M4.14-3 | M | — |
| T-M4.8b-13 | The docs commit after T2, docs only: voiced manual, guide, report, README rows and glossary; Figures 1 to 3; the rebuilt manual PDF; the programmer's manual (PDF only if its spec asks); hash to QA and the Beta Tester. **(v6.5)** The team headers are stripped | Engineer | `docs/`; `release/team-branch.md` | docs commit | committed | T-M4.8b-14 | S | L |
| T-M4.8b-8 | QA: docs against the code at the docs commit: every number against CALC-014 v2, CALC-015, CALC-012 v5 and CALC-006 v5; Figure 1 against the code's cell map; the manual's section 9 and Appendix B.1 examples run. **(v6.5, D-0036)** Numbers against CALC-015 v1.1; Figure 1 against `cell`/`cell_bladed` at T2; no PENDING mark, team header or internal id shipped | QA Reviewer | `docs/`; `build/calcs/`; `release/team-branch.md` | `reviews/QA-REVIEW-M4.8b-docs.md` | written | T-M4.8b-13 | M | L |
| T-M4.8b-10 | **(v6.4, F-0383)** Accept M4.8b | Team Lead | all of M4.8b | acceptance record | M4.8b criteria hold | T-M4.8b-8, T-M5b-1 | S | — |

#### M4.14: the programmer's manual (Pete, 2026-12-02)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.14-1 | Component spec SPEC-COMP-M4.14-PROGMAN v1: a stand-alone `docs/bwr-toy/programmers-manual/` mapping each theory section and numbered equation of the user manual to the function and class (by name, not line) that implements it; the coverage list of D-0034; the outline, the equation-map table format and the "done" checks (every equation mapped; every public function named) | Architect | user manual; user-guide-and-manual spec; SPEC-TECH-001; control-cells spec | `01-spec/components/programmers-manual.md` | outline and checks set | T-M4.13-2 | M | — |
| T-M4.14-3 | Write the programmer's manual to SPEC-COMP-M4.14-PROGMAN, drafted from the code at T2, not from the spec; handed to the Liaison for the voice pass. **(v6.4)** It describes `cell`, `n_cells` and `cell_bladed` as decision #19 sets them. **(v6.5, D-0036)** Clear its three PENDING (T2) items, written from the code at T2 | Technical Writer | programmers-manual spec; control-cells spec; the code at T2 | `docs/bwr-toy/programmers-manual/` | meets its done checks; **(v6.5)** no PENDING mark | T-M4.14-1, T-M4.12b-6 (T2) | L | — |
| T-M4.14-5 | QA: the programmer's manual against the code: every equation and function mapping correct; every public function named; every code reference resolves at the docs commit | QA Reviewer | `docs/`; programmers-manual spec | `reviews/QA-REVIEW-M4.14.md` | written | T-M4.8b-13 | M | — |
| T-M4.14-6 | Beta read of the programmer's manual as a downstream developer who must change the rod search or add an optimizer, from the manual and code only; each place a guess was needed reported. **(v6.5)** Includes using `cell_bladed` from GA code | Beta Tester | `docs/`; `release/team-branch.md` | in `reviews/BETA-WALK-M5b.md` | read; guesses reported | T-M4.8b-13 | M | — |
| T-M4.14-7 | **(v6.4, F-0383)** Accept M4.14 | Team Lead | all of M4.14 | acceptance record | M4.14 criteria hold | T-M4.14-5, T-M4.14-6 | S | — |

#### M5b to M7 (after decision #18)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M5b-1 | Re-walk UC-001 to UC-006 on the docs commit: full walk where numbers, figures or control-cell text changed; spot-check the rest | Beta Tester | `docs/`; `release/team-branch.md` | `reviews/BETA-WALK-M5b.md` | every use case walked | T-M4.8b-13 | M | L |
| T-M6-2b | Release notes and manifest v2, 2.0.0 only: the control-cell correction in "What changes in your numbers", in plain words, beside the hot worth; batch-effect and flux rows from CALC-012 v5 and CALC-006 v5; the programmer's manual in the manifest; the follow-up list kept (Figure 3 item dropped if T-M4.8b-12 fixed it). **(v6.4)** Also the F-0312 numbers, the SDM statement and the five-map decision #17 table. **(v6.5, D-0036)** "What changes in your numbers" covers the hot worth, the control-cell correction, SDM no longer binding (the v5.6 wording), the five-map flux table, the batch effect from CALC-012 v5, and, for GA code, `cell`/`n_cells` (same names and calls, new values) and the new `cell_bladed`; the Figure 3 follow-up item dropped | Release Manager | `release/`; `build/calcs/` | release notes v2; manifest v2 | written | T-M4.13-8 (CALC-014 v2), T-M4.13-9, **(v6.5)** T-M4.12b-6 (T2) | S | — |
| T-M5b-5 | **(v6.4, F-0383)** Rework: one fix cycle for the findings of the M4.13 to M4.14 reviews and the Beta walk | as the findings route | the findings | fixes | each fixed; a fix that moves a number goes to the Team Lead first | T-M4.8b-8, T-M4.14-5, T-M5b-1, T-M4.14-6, T-M4.9b-7 | M | L |
| T-M5b-6 | **(v6.4, F-0383)** Finder confirmations | finders | T-M5b-5 fixes | finding status | all closed or deferred by the Team Lead | T-M5b-5 | S | — |
| T-M5b-7 | **(v6.4, F-0383)** Finding sweep, then the M5→M6 gate | Release Manager (sweep); Team Lead (gate) | open findings; the acceptances | sweep record; gate record | sweep clean; gate held | T-M5b-6, T-M4.12b-17, T-M4.9b-10, T-M4.8b-10, T-M4.14-7, T-M6-2b | S | — |
| T-M7-1b | One card to Pete: CALC-015 summary in plain words, any decision #17 change, the programmer's manual, release notes v2; sign-off on the changed numbers and the programmer's manual | Customer Liaison | the M5b/M6 records | sign-off record | Pete signs off | T-M5b-7 | S | — |
| T-M7-2 | The single pull request: held until T-M7-1b, then as D-0033, on the new head (section 8) | Release Manager | M7 release plan v1.4 | pull request | as section 8 | T-M7-1b | S | — |


## 7. Finder confirmations for open team findings

| Finding | Status today (from my inputs) | Finder | Confirmation task |
|---|---|---|---|
| F-0001, F-0005 | in progress (docs part in M4.7) | Researcher | T-M4.7-V |
| F-0002, F-0003 | queued for the Writer (M4.7) | Researcher | T-M4.7-V |
| F-0024 | queued for the Writer (M4.8) | Architect | T-M4.8-V |
| F-0040 | **closed** (D-0009) | Researcher | T-M2.6-3 (done) |
| F-0100, F-0102 | closed at T-M2.6-10, as I read milestones.md v4, which names only F-0101 as reopened | Test Engineer | T-M2.6-10 (returned) |
| F-0101, F-0145 | **closed** (milestones.md, D-0010) | finder of each | T-M2.6-11 (done) |
| F-0146 | **deferred** to the backlog (polish, D-0009) | — | none; M2.6 does not wait for it |
| F-0082 | in progress (CALC-008 v2) | Architect | T-M3.4-3 (v5.1: no longer waits; Decision 3 withdrawn) |
| F-0060, F-0120 | fixed-pending-confirmation | Engineer | T-M2.7-2 (dispatched, D-0008) |
| F-0127 | **closed** in spec v6 (finder) | Architect | T-M3.3-18 (returned) |
| F-0154 | **closed** (milestones.md, D-0010) | Engineer | T-M2.8-4 (done) |
| F-0136 | **deferred** (D-0015); the label fix still runs before M4.2. (v6.2) It runs in K1 | Architect | T-M2.8-5 (K1; done when F-0136 closes) |
| F-0150 | **closed** (milestones.md, D-0010) | Test Engineer | T-M3.1-10 (done) |
| F-0152 | fixed in spec v5 | Test Engineer | T-M3.4-2 (CALC-008 v2 A3) |
| F-0155 | **closed** (milestones.md, D-0010) | finder named in F-0155 | T-M3.1-12 (done) |
| F-0184 | fix returned (T-M3.1-14, D-0011 item 1); before M4.1 copies the generator | finder named in F-0184 | T-M3.1-15 |
| F-0156 | ruled, no spec change | its finder | T-M2.8-10 |
| F-0157 | fixed in v5 in principle, amended in v5.1; counts in v6 | Engineer | T-M3.3-24 |
| F-0177 | fixed in v5.1 in principle; numbers in v6 (SPEC-TECH-001 v5.1 section 14) | QA Reviewer | T-M3.3-28 |
| F-0180 | fixed in v6 (σ_c = 0 at its point value); the case reading waits for F-0190 | Engineer | T-M3.3-27 |
| F-0186 | v6 states the rule; the worker change is planned (T-M3.3-30, D-0011) | finder named in F-0186 | T-M3-11 |
| F-0187 | fixed in v6 (export slots); the worker change and slot exports are planned (T-M3.3-30) | Engineer (spec v6 section 14) | T-M3-11 |
| F-0190 | routed to the Team Lead; CALC-011 note planned (T-M3.3-32, D-0011) | finder named in F-0190 | T-M3-11 |
| F-0193 | in progress; ruled in D-0011 (C1a and C1a+C1b not admissible; C1 and C1b settled on CALC-012 v3) | Test Engineer | T-M3-11, after T-M3.2-14 (group C) |
| F-0194, F-0202 | fix planned: CALC-012 v3 (T-M3.2-14, D-0011) | finder named in each | T-M3-11 |
| F-0195 | fix planned (T-M3-9, D-0011) | finder named in F-0195 | T-M3-11 |
| F-0197 | fix planned: CALC-008 labels (T-M3.4-7, D-0011) | finder named in F-0197 | T-M3-11 |
| F-0199 | ruled option 2 (D-0011); written into v6.1 11.3 (T-M3.3-33) | Architect | closes it in T-M3.3-33 (row in T-M3-11) |
| F-0165 | fixed in v6 (11.4) | Engineer | T-M3-11 (v5.1) |
| F-0167 | fixed in v6 (6.4 V-13 cap) | Test Engineer | T-M3-11 (v5.1) |
| F-0168, F-0176 | open; spec v6 says they wait for T-M3.4-3 | their finders | T-M3.4-3 |
| F-0181 | ruled option 1 (D-0010): k ≥ 3 at threshold-judged configurations, pooled σ_b, in v6 | Engineer | T-M3.3-27 |
| F-0166 | ruled option 1 (D-0010): the code-review note goes into CALC-007 (T-M3.3-9, T-M3.6-3) | Engineer | T-M3.3-29 |
| F-0174 | fix returned (T-M3-7, D-0011 item 1) | finder named in F-0174 | T-M3-8 |
| F-0173 | its five items added to T-M4.10-6 (D-0010) | its finder | T-M4.10-V |
| F-0175 | Decision 3 re-posed (D-0010), then withdrawn (D-0011) | its finder | with F-0153: after T-M3.4-3 and T-M3-6 |
| F-0158, F-0163 | fixed in spec v5 | Engineer | T-M2.8-10 |
| F-0164 | fixed in spec v5; reopened by QA; fixed in v6 | QA Reviewer | T-M2.8-10 |
| F-0161 | **closed** in spec v6 (finder) | Architect | T-M3.3-18 (returned) |
| F-0159 | **fixed-pending-confirmation** in this version | Engineer | T-M3.5-10 (D-0009 group E) |
| F-0132, F-0133, F-0134 | **closed** (v3) | Planner | T-M2.8-2, T-M2.8-3 (done) |
| F-0147, F-0148, F-0149 | **closed** in this version (my confirmations in each file) | Planner | done by T-M2.3-9 |
| F-0179 | **closed** (answered in spec v6) | Planner | T-M2.3-13 (done) |
| F-0189 | **closed** in v5.1 (my confirmation in the finding) | Planner | T-M2.3-14 (done) |
| F-0212 | **closed** in v5.2 (my confirmation in the finding; the R2 residual goes to T-M3-13) | Planner | T-M2.3-16 (done) |
| F-0204 | **closed** in v5.2 (answered in spec v6.1; my confirmation in the finding) | Planner | T-M2.3-16 (done) |
| F-0225 | in progress; ruled option 1 (D-0012): lean exports, identity rule, pre-check | Engineer | T-M3-12, after T-M3.3-38 |
| F-0239 | **closed** in v5.3 (answered in D-0012 v2; my confirmation in the finding) | Planner | T-M2.3-18 (done) |
| F-0244 | **closed** in v6 (D-0013 v2 ruling; my confirmation in the finding) | Planner | T-M2.3-20 (done) |
| F-0251 (v6) | **closed** in v6.1 (ruled in D-0015; my confirmation in the finding). Its spec text is T-M3-15 (v7.1) | Planner | T-M2.3-22 (done) |
| F-0256 (v6.1) | **closed** in v6.2 (moot under decision #16; my closure in the finding) | Planner | T-M2.3-24 (done) |
| F-0255 | in progress: item 1 moot under decision #16 (B_h = 1.10, T-M4.9-6); item 2 option (b) in T-M4.5-7 and T-M4.9-6; the Architect writes v7.2 | Architect | T-M3-16 (confirms against v7.2) |
| F-0263 (v6.2) | **closed** (D-0033; my confirmation in the finding) | Planner | done |
| F-0383 (v6.3) | **closed** in v6.4 (ruled option 1 in D-0035; my closure in the finding) | Planner | T-M2.3-27 (done) |
| F-0021, F-0022, F-0023, F-0080 (customer) | **closed** (T-M2.8-6) | Architect | done |
| F-0125, F-0126 (customer) | decided (#13) | Team Lead | T-M2-4 |
| F-0142, F-0143 (customer) | answered: decision #14, option B (v5.3); the spec part of T-M3-4 is open | Test Engineer | after T-M3-4 |
| F-0240 (customer) | answered: decision #15, option A (milestones.md v5) | Team Lead | T-M3-14 |
| F-0144 (customer) | **(v6.2)** Decision 2 answered by decision #16 (option C). The manual carries its option C wording (T-M4.8-11, T-M4.8-7), and Pete sees it in the M7 package; no separate card. It closes once Pete's sign-off covers the wording | Test Engineer | after T-M7-1 |
| F-0153 (customer) | Decision 3 withdrawn (D-0011); 7.5 takes the five-mode rule (v6.1) | its finder | after T-M3.4-3 and T-M3-6 |
| F-0135 (customer) | open with Pete | Architect | T-M2.8-7 (no task waits for it) |
| F-0160 (customer, polish) | raised in spec v5 (B-7.5 "proposed" mark) | Architect | none planned. It is customer-owned, so the Team Lead routes it. No task waits for it |

Closed, so no task: F-0004, F-0006 to F-0012, F-0020, F-0025, F-0041, F-0050 to F-0054, F-0061, F-0081, F-0110 to F-0113, F-0128.

I did not read F-0150, F-0152, F-0155, F-0156, F-0158, F-0160, F-0161, F-0163 or F-0164. Their finders and states above come from SPEC-TECH-001 v5 section 14 and milestones.md v4. Where those documents name no finder, the row says "its finder". (v5) I also did not read F-0173, F-0174, F-0175, F-0177 or F-0184. Their rows come from the D-0010 assignment, milestones.md and SPEC-TECH-001 v5.1 section 14. F-0175 may be customer-owned; I could not check. (v5.1) I also did not read F-0165, F-0167, F-0168, F-0176, F-0186, F-0187, F-0190, F-0194, F-0195, F-0197 or F-0202. Their rows come from the D-0011 assignment, F-0193, F-0199 and SPEC-TECH-001 v6 section 14.

## 8. M5 to M7 (outline)

(v6) Section 6.13 gives outline hour estimates for these tasks, so that the critical path reaches the pull request. They are not a plan of M5 to M7. (v6.1) 6.13 now counts them in dispatch cycles, with two rework cycles in M5. (v6.2) They are re-clocked from T0 (cycles C14 to C20).

| ID | Task | Role | Output | Done when | Depends on | Mark |
|---|---|---|---|---|---|---|
| T-M5-1 | Walk UC-001 to UC-006 from the docs alone | Beta Tester | beta report and findings | every use case walked | T-M4.9-10 | L |
| T-M5-2 | Test results | Test Engineer | test-results document | every test-plan item has a result | T-M4.9-10 | L |
| T-M5-3 | QA review of code, tests and notebooks; reruns of CALC-006, CALC-008, CALC-009 (with its counts), CALC-012 (final) and CALC-014 (v6: CALC-010 does not exist; M4.6 skipped; (v6.2) CALC-013 does not exist, decision #16) | QA Reviewer | review and rerun records | reproduces | T-M4.9-10 | H |
| T-M5-4 | QA's timing rerun of CALC-013 (window WT-n) | — | — | **superseded (v6.2, decision #16):** there is no CALC-013 and no WT-n, so nothing is timed in M5 | — | — |
| T-M5-5 | Fix the M5 findings | Engineer, Technical Writer, Test Engineer | fixes | each fixed; a fix that moves a number goes to the Team Lead before any change (AC-1) | T-M5-1 to T-M5-3 ((v6.2) T-M5-4 superseded) | L |
| T-M5-6 | Finder confirmations for every M5 finding | finders | finding status | all closed | T-M5-5 | — |
| T-M5-7 | M5→M6 gate | Team Lead | gate record | all findings closed | T-M5-6 | — |
| T-M6-1 | Walk the appendices through with Pete (glossary, AC-12, AC-13, AC-14, use-case appendices) | Customer Liaison | confirmation record | Pete confirms | T-M5-7 | — |
| T-M6-2 | Release notes and manifest | Release Manager | release notes; manifest | complete; release notes describe 2.0.0 only | T-M5-7 | — |
| T-M6-3 | Lessons appendix | Team Lead | `docs/appendices/_lessons.md` | written | T-M5-7 | — |
| T-M7-1 | Pete's sign-off | Customer Liaison | sign-off record | signed; **(v6.2)** the M7 package shows F-0144's option C wording (decision #16; T-M4.8-11, T-M4.8-7), and the sign-off covers it | T-M6-1 to T-M6-3 | — |
| T-M7-2 | Open the single pull request (decision #12 (2), F-0125 A) | Release Manager | pull request | opened; it is the first change to main. **(v6.3) Held (D-0034)** until T-M7-1b; it then runs as in D-0033 (M7 release plan v1.4, steps 1 to 5), on the new head | T-M7-1; **(v6.3)** T-M7-1b | — |
| T-M7-1b | **(v6.3, D-0034)** One card to Pete: see 6.14 | Customer Liaison | — | — | — | — |
| T-M7-3 | Tell the GA developers about the final version | — | — | **superseded**: the one notice is T-M4.12-13, before the pull request | — | — |

## 9. Findings I raised

### In version 6.5

- No new finding. F-0387 (b), the SDM wording in 6.14, is fixed in this version; QA confirms it under T-M4.13-11.

### In version 6.4

- No new finding. **F-0383** is closed: the ids are in section 6.14.

### In version 6.3

- **F-0383** (Team Lead; spec-gap-technical; minor). D-0034's notes, section 4, name steps that have no task id: the Team Lead's acceptances of M4.12b, M4.9b, M4.8b and M4.14; the M5→M6 gate; the finding sweep; the rework cycle; and the Liaison's voice pass (which T-M4.8b-13 waits for). The numbering also leaves gaps (for example T-M4.13-1 and -11, T-M4.14-2 and -4). The plan lists the steps without ids. No task is blocked.

### In version 6.2

- **F-0263** (Team Lead; requirement-mismatch; minor). milestones.md v5 records decision #16 in section 5 (Decision 2 row), but other parts still describe the build with per-loading convergence: section 3a step 4 (M4.11) and its window list (WT-m, WT-n and WT-z), the M4.11 row, risk R12's response ("per-loading convergence is dropped to option C"), and the gate row ("open"). This plan follows decision #16. No task waits for the answer.
- **F-0256** is closed: moot under decision #16. My closure is in the finding.

### In version 6.1

- **F-0256** (Team Lead; design-concern; major). Two items:
  1. on my rescaled path, the second R12 drop point (T-M4.11-17 by 14:06 UTC) can never meet the ruling's condition. After 13:18 UTC, a drop leaves M4.12 to be rebuilt on `2.0.0-dev.1`, which takes 8.7 h to the pull request, so it cannot bring the pull request inside 22:00. I ask whether a projected check at 13:18 UTC should replace it;
  2. my count is 16.3 h with per-loading convergence, against the Team Lead's 17 to 18 h; the reasons and a sensitivity are in 6.13.
- **F-0251** is closed: my confirmation against the D-0015 ruling is in the finding.

### In version 6

- **F-0251** (Team Lead; spec-gap-technical; major). Seven items:
  1. on my estimates the critical path is 33.6 h, 26.35 h with every overlap and cut, and 23.15 h with option C as well. The 2 December window is reached only with option C and Pete's authorisation by about 22:51 UTC on 1 December, and the R12 drop point was already passed when I wrote this. Option C brings Decision 2 back to Pete;
  2. the standing pre-check is not defined in my inputs, nor is which windows count as "judged";
  3. the headline A/A in the product layout is not in SPEC-TECH-001 v6.3;
  4. WT-c and WT-z2 are not in the D-0014 list. I folded WT-c into WT-d and moved WT-z2 to T-M5-4;
  5. WT-z is listed, but 7.7 asks for the CALC-014 speed-up only if a solver step landed;
  6. CALC-004 on 2.0.0 compares "the same solve method", but 2.0.0's `_solve` carries per-row stopping;
  7. inputs I did not have: the D-0014 assignment list and notes section 2, and spec v7.
- **F-0244** is closed: my confirmation against the D-0013 v2 ruling is in the finding.

### In version 5.3

- **F-0244** (Team Lead; spec-gap-technical; major). It has five items:
  - after decision #14, the pre-check's pass rule still judges L1, whose ratio D-0013 makes information. It does not say whether L4 gets a limit. T-M3.3-38 reports both readings until the Team Lead answers.
  - the D-0012 v2 WT-pre text and the D-0013 assignment list, with the Engineer's group A task, were not in my inputs. T-M3.3-41, T-M3.3-10 and T-M3.6-5 therefore cite the group A task by name.
  - I do not know which spec version carries decision #14.
  - I made consequences of decision #14 that the text does not name: T-M3.3-34 superseded, no 11.7 item 2 series, and the C1 and C1b verdicts kept for the record.
  - T-M3.6-8 no longer waits for Decision 2.
- **F-0239** is closed: my confirmation is in the finding.

### In version 5.2

- **F-0239** (Team Lead; spec-gap-technical; major). The pre-check's pass rule (F-0225 ruling) does not define a "slow" process, does not say which statistic the two ratio limits are read on, and does not list every version that runs in the pre-check. The D-0012 assignment list was not in my inputs, so I planned CALC-011 v3.1 and spec v6.2 from their names. T-M3.3-38 waits for items 1 and 2.
- **F-0204** and **F-0212** are closed: my confirmations are in the findings.

### In version 5.1

- **F-0212** (Team Lead; requirement-mismatch; minor). milestones.md v4 does not carry the D-0011 changes:
  - section 5 still lists the start of WT-2 under Decision 1, and the class S verdicts, T-M3.4-3 and T-M3.4-5 under Decision 3;
  - the M3.3 and M3.6 status entries and the M3.4 status entry tie removing "provisional" and the class S verdicts to Pete's Decision 3, which is withdrawn;
  - the M3.3 acceptance criteria say the four candidates of 11.4 and their combinations run. D-0011 times C1, C1b and C4 only (F-0193).

  This plan follows D-0011. No task waits for the answer.
- **F-0189** (v5) is closed: spec v6 carries the resolution (my confirmation is in the finding).

### In version 5

- **F-0189** (Architect; spec-gap-technical; minor). D-0010 allows WT-2 to be split into several windows by candidate. SPEC-TECH-001 v5.1 does not fit that in two places:
  - 11.1 rule 2c interleaves the candidates' series (series 1 of each candidate, then series 2 of each), so that slow drift does not fall on one candidate. With one candidate per window, there is nothing to interleave.
  - 11.3 and 11.7 ask for the candidates and the M3.6 series "in the M3.3 session". This plan's own definition of a session is consecutive windows with no other computation between them.

  I planned each comparison inside one window, and ask the Architect to say in spec v6 (T-M3.3-18) that this meets rules 2c and 5 and 11.7. No task waits for it beyond T-M3.3-18, which WT-2 already waits for.

### In version 4

- **F-0179** (Architect; spec-gap-technical; minor). Ruled in D-0010 (option 1 with a floor of 3 series); spec v6 answers it, and I confirm it in T-M2.3-13. SPEC-TECH-001 v5 11.1 rule 2b gives every judged configuration a pair minimum. 11.6.1 (7) and the 11.6 basis row say the counts are set at T-M3.3-18 from CALC-011 v2. CALC-011 measured only the 11.3 grid and the A/A series. The spec does not say how the minimum is set for the judged configurations that CALC-011 did not measure:
  - CALC-004's `evaluate_patterns` points at P = 75 and 100 and its checks-alone points (11.2);
  - the M3.6 series with per-loading convergence on each candidate (11.7 item 2);
  - the M4 re-times on `toybwr`.

  No M3 task waits for the answer. M4 needs it before WT-b (T-M4.3-2).

### In version 3 (all three closed in version 4)

- **F-0147** (Team Lead; requirement-mismatch; minor). The step order differs between milestones.md v3 and SPEC-TECH-001 v4:
  - milestones.md v3 (section 1, M4.6, M4.11, section 3) puts per-loading convergence before a class S solver;
  - SPEC-TECH-001 v4 (2.3, 5.6) puts it after, with reasons, and says the Team Lead may revert.

  I planned on the spec's order and ask the Team Lead to align milestones.md or revert the spec at T-M2.8-8.
- **F-0148** (Team Lead; calc-notebook; minor). The M3.6 paired cost series (SPEC-TECH-001 11.7) has no notebook id. I planned it as a section of CALC-007, because 11.3 budgets it in the CALC-007 session.
- **F-0149** (Team Lead; design-concern; minor). milestones.md v3 does not carry two CALC-012 items of spec v4:
  - the batch-set file that M4.1 copies (6.9 item 2);
  - the CALC-012 rerun at M4.12 (6.9 item 5), which the D-0008 rerun list also leaves out.

  I planned both: T-M4.1-7 and T-M4.12-7.
