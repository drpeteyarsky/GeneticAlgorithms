---
id: PLAN-TASKS-001
type: task-plan
author_role: planner
milestone: M2.7
version: 2
status: in-review
owner: team
inputs: [BRIEF-001 v5, SPEC-BEH-001 v3, SPEC-TECH-001 v3, PLAN-MS-001 v2, team roster (02-plan/team.md), PLAN-TASKS-001 v1, F-0110, F-0111, F-0112, F-0113, F-0125, F-0126, D-0007]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Task plan

## Change summary (version 2, dispatch D-0007)

I revised the plan for milestones.md v2, SPEC-TECH-001 v3, SPEC-BEH-001 v3, the Team Lead's answers to my findings F-0110, F-0111 and F-0113, and the Architect's resolution of F-0112. What changed, and why:

1. **New minor milestones from milestones.md v2.**
   - **M2.7** (spec v3, in progress): new tasks T-M2.7-1 to T-M2.7-6. They cover the spec, the confirmations of F-0060, F-0120 (Engineer) and F-0112 (me), the Team Lead's call on F-0127 and F-0128, and acceptance.
   - **M3.5** (package-split prototype): new tasks T-M3.5-1 to T-M3.5-8, in `build/prototypes/split/`. All are light compute or none, and none runs inside a timing window.
   - **M4.10** (package split in the repository): new block T-M4.10-1 to T-M4.10-14. It comes right after M4.1. Every later code task now depends on T-M4.10-14 and writes into `toybwr/`.
   - **M4.11** (conditional, F-0021 option B without a class S method): new block T-M4.11-1 to T-M4.11-17, marked F-0021. It runs only if it applies.
2. **Changed milestones.**
   - **M4.1 is the lock only.** T-M4.1-7 no longer writes the new model test files. They move to M4.10 (T-M4.10-6) and are written against `toybwr`. The baseline and the adversarial set now land in `toybwr/tests/data/`. The generators and the GA-side lock land in `tests/`.
   - **M4.4 has no alias.** Q1 is decided (decision #11). I removed the alias from T-M4.4-2, T-M4.4-5, T-M4.4-6 and T-M4.4-10, and removed the Q1 row from section 2.3.
   - **M4.6 class N starts after M4.4.** This follows F-0113 item 2.
   - **M4.9 adds two things.** It now runs the CPGA branch's real calls from a workspace export, and keeps the EXT-CPGA-001 shim test as well. It also runs the `toybwr` tests with `ssga` not importable, and the import-isolation test.
3. **SPEC-TECH-001 v3.**
   - **Paths** now follow sections 2.1, 7.3, 7.6 and 10: `toybwr/tests/data/` for the baselines and the adversarial set, `toybwr/tests/` for the model tests, and `toybwr/checks.py` for the checks.
   - **Timing protocol.** The timing tasks now use the v3 timing rules (section 11.1): at least 7 repeats and at least 10 s of timed repeats; IQR / median judged against 0.25; one rerun; flagged configurations go to the Team Lead. They also use the noise-aware proceed rule (b) of 11.3 (F-0128) and the CALC-004 entry points of 11.2 (F-0060).
   - **New calibration task (F-0127).** I added a v0 timing calibration, T-M3.3-17, with its own window WT-C. I also added a Team Lead decision task for flagged configurations, T-M3.3-19.
4. **F-0112 defaults aligned with the spec.**
   - Item 1: an export, not a clone.
   - Item 2: `_v0` in `toybwr/tests/data/`.
   - Item 3: **changed.** The search now runs once per solve type, three searches in all, with a 30-minute budget guard (T-M3.2-1).
   - Item 4: unchanged.

   I confirmed F-0112 in its Resolution.
5. **Answers to F-0110, F-0111 and F-0113 applied.**
   - Finders and statuses are in section 7. The Researcher is now named for F-0002, F-0003 and F-0005, so the "finder of record" placeholder is gone.
   - The paths I chose are confirmed. The RES and QA documents are now cited by path.
   - The CPGA branch is read only with `git archive` or `git show`, into `build/prototypes/cpga/`.
   - Every timing run has its own window. WT-1 is confirmed for T-M2.6-5.
   - M4.11 and the class N placement are applied as in item 1 above.

   I confirmed all three findings in their Resolutions.
6. **New open customer decisions.** F-0125 and F-0126 are added to section 2.3, planned on option A. The tasks that change carry the finding id.
7. **Status updates.**
   - Superseded: T-M2.5-1 (F-0060 moves to T-M2.7-2; F-0061 is closed).
   - Done: T-M2.3-1, T-M2.3-3 and T-M2.4-1. The D-0006 request that CALC-002 record the machine load is withdrawn, because the Team Lead found no overlap (F-0111).
   - Re-scoped: T-M3-2 now produces version 3 of this plan.
8. **New findings:**
   - F-0132 (Architect): SPEC-TECH-001 5.6 step 1a still lets a class N change land "at any point after the regression lock".
   - F-0133 (Team Lead): notebook ids and the milestone home for the F-0127 calibration and for M4.11's before/after report.
   - F-0134 (Team Lead): CALC-005's timed cells may have run beside CALC-008 v1 in D-0006.

   Section 9 gives my working default for each.

Rules I kept from version 1: no repository writes before M4.1; the timing rule; the version sequence; the final notebook ids; independent checking; a confirmation task for every open team finding. The confirmation tasks now include F-0060, F-0112, F-0120, F-0127 and F-0128.

## 0. About this plan

I turned each open minor milestone of `02-plan/milestones.md` (PLAN-MS-001 v2) into tasks. The Team Lead sets the milestones; I did not change any of them.

- **Full detail:** M2 (M2.3 to M2.7 and the M2 gate) and M3 (M3.1 to M3.5 and the M3 gate).
- **Lighter detail:** M4.1 to M4.11, one block per milestone, following the five-step cycle of milestones.md section 1. I refine M4 after the M3 gate (T-M3-2).
- **Outline:** M5, M6 and M7.

I planned on the recommended option of every open customer decision. Tasks that change if Pete picks another option carry the finding id in the **Decision** field (section 2.3).

## 1. How to read a task

Each task has:

- **ID:** `T-<milestone>-<n>`. Numbers are never reused. New tasks get the next free number, so numbers do not always follow the order of work. The **Depends on** field gives the order.
- **Role:** only roles in `02-plan/team.md`. A finder confirmation names the finder's role (section 7).
- **Size:** S (under half a day), M (one to two days), L (three to five days). Nothing is larger than L.
- **Machine mark** (timing rule, SPEC-TECH-001 11.1 rule 4 and F-0061):
  - **T, timing run.** Needs the machine to itself: no other notebook, test run or computation runs while it runs. Every T task has its own timing window.
  - **H, heavy compute.** Long or multi-threaded numerical work. It may share the machine with other H or L work, never with a T task.
  - **L, light compute.** Short test runs, small scripts and quick notebook cells. Pauses during a T task.
  - **—, no compute.** Writing, review and decisions. May run at any time, including during a T task.
- **Group:** the parallel group the task runs in (section 3). Tasks in the same group may run at the same time.
- **Inputs:** documents by workspace path or by id. Repository files are marked `repo:`. They are read-only before M4.1.
- **Decision:** the open customer finding the task depends on, if any.
- **Status:** given only when the task is done, under way or superseded.

**Terms I use** (proposed glossary entries, for the Writer to consider):

- **Timing run:** a measurement of wall-clock time that a decision rests on. It follows SPEC-TECH-001 11.1: one BLAS thread, medians, an idle machine, enough repeats and a stability check.
- **Heavy compute run:** a long or multi-threaded calculation that would disturb a timing run if it ran alongside one.
- **Parallel group:** a set of tasks that may share the machine at the same time without breaking the timing rule.
- **Timing window:** a parallel group that holds exactly one timing run and no other computation.
- **Workspace export:** a read-only copy of one commit of the repository, made with `git archive` into the workspace. It lets M3 run code without writing to the repository. The v0 export is the export of main at the B0 commit.
- **Flagged configuration:** a timed configuration whose IQR / median stays above 0.25 after one rerun (SPEC-TECH-001 11.1 rule 3). The Team Lead decides what to do with it.

## 2. Rules this plan keeps

### 2.1 From milestones.md v2 and SPEC-TECH-001 v3

1. **Repository rule.**
   - No M2 or M3 task writes to the repository. M3 code and data live in `build/prototypes/` and `build/calcs/` of the workspace. The first repository write is T-M4.1-5 (the team branch).
   - M3 gets code only from workspace exports made with `git archive` (SPEC-TECH-001 7.3, F-0112 item 1). This means `build/prototypes/v0/` for M3.1 and M3.2, `build/prototypes/split/` for M3.5, and `build/prototypes/solver/` for M3.3, with v0 and each candidate as separate exports. No `git worktree` and no clone are made before M4.1. From M4.1 on, worktrees are allowed.
   - The CPGA branch is read only from the remote-tracking ref `origin/claude/project-thread-iijlec`, with `git archive` or `git show`, into `build/prototypes/cpga/`. It is never checked out in the repository (F-0110).
2. **Timing rule.** Each T task runs alone in its own timing window. No window holds two T tasks, and no window holds a T task together with an H or L task (section 3). Only — tasks may run during a window.
3. **Model version sequence** (SPEC-TECH-001 5.6):
   - v0, then 1.0.0. 1.0.0 is built in this order: the package split (M4.10, bit-identical), then the checks (M4.3), then the stamp, seam and diagnostics (M4.4).
   - Then, optionally, 1.x for a class N solver change (M4.6, after M4.4).
   - Then 2.0.0 for the hot worth (M4.5).
   - Then 3.0.0, either for a class S solver (M4.6) or, under F-0021 B with no class S method, for per-loading convergence (M4.11).
   - Each version that changes numbers has its own baseline, its own before/after notebook and a check-in with Pete before merge.
4. **Notebook ids are final** (milestones.md section 1):
   - CALC-003: regression noise floor.
   - CALC-004: timing overhead.
   - CALC-005: research addendum checks.
   - CALC-006: diffusion verification.
   - CALC-007: solver candidates.
   - CALC-008: class S derived limits.
   - CALC-009: before/after hot worth.
   - CALC-010: before/after solver.

   Each lives at `build/calcs/CALC-00n-<name>.ipynb` (CALC-010 at `build/calcs/CALC-010-before-after-solver.ipynb`) and follows template C13. Two notebook homes are not yet assigned, the F-0127 calibration and M4.11's before/after report. I planned on defaults and asked the Team Lead in F-0133.
5. **Independent checking.**
   - The Test Engineer produces the expected values and acceptance checks for code the Engineer builds. This covers CALC-001, CALC-005, CALC-006, CALC-008, the class checks used in CALC-007, the checks of CALC-009 and CALC-010, and the split checks of M3.5 and M4.10.
   - QA reruns every notebook that a decision or a customer-facing claim rests on: CALC-005 to CALC-010.
6. **Findings close only when their finder confirms the fix.** Section 7 lists a confirmation task for every open team finding.

### 2.2 Notebook done-when, used throughout

A notebook task is done when all of the following hold:

- The notebook follows C13, with the frontmatter table in the first cell and the Conclusions cell filled in.
- `jupyter nbconvert --to notebook --execute --inplace <file>` runs it from a clean kernel without error.
- It names the repository commit (or workspace export) and the data hashes it ran on.
- If it holds judged timings, it applies SPEC-TECH-001 11.1 rule 8 to its own v0 or main runs and reports n, IQR / median and any flag per configuration.

### 2.3 Open customer decisions and the tasks they change

| Finding | Planned on | Tasks that change if Pete picks another option |
|---|---|---|
| F-0021 batch dependence | C: document now; change later only if V-14 shows more than the B-8.2 limits | T-M3.2-5, T-M3.3-7, T-M3.3-9, all of M4.6, all of M4.11, T-M4.8-3. If B: per-row stopping is prototyped in M3.3. It then rides with a class S version in M4.6, or, if no class S method is selected, becomes M4.11 (3.0.0). |
| F-0022 single 1D loading | A: a batch of one | T-M4.3-2, T-M4.3-5, T-M4.3-6, T-M4.3-9, T-M4.8-3 |
| F-0023 silent iteration caps | B: diagnostic keys `n_solve_unconverged` and `search_converged` | T-M4.4-2, T-M4.4-3, T-M4.4-5, T-M4.4-6, T-M4.4-8, T-M4.4-10, T-M4.8-3 |
| F-0080 adoption bar for a small speed-up | B: class N at 1.1x or more; class S at 1.3x or more | T-M3.3-12 only |
| F-0125 where the package lives, and its name | A: top-level `toybwr/` in this repository, one pull request | All of M3.5 (T-M3.5-1 to T-M3.5-8); in M4.10, T-M4.10-2, T-M4.10-5, T-M4.10-6, T-M4.10-7, T-M4.10-10 and T-M4.10-12. **Another name:** the name replaces `toybwr` in every path of this plan, with no other change. **B:** M3.5 and M4.10 add the install file and the test that its version equals `MODEL_VERSION` (SPEC-TECH-001 9.10). **C:** the Architect revises section 9, and I re-plan M3.5, M4.1 (where the baseline lives), M4.10, M4.9 and M7 (two pull requests). |
| F-0126 future of `ssga.bwr_toy` | A: permanent thin adapter, no warnings | T-M4.10-2, T-M4.10-5, T-M4.10-7 (the "no warning" check), T-M4.10-12, T-M4.8-2, T-M4.8-5, T-M4.9-4. **B:** the adapter warns through a module `__getattr__`; the GA glue moves to a new GA-side module; the adapter test checks that each warning names the replacement; M4.9 confirms the CPGA, reference GA and benchmarks still run and records the warnings. **C:** only the M4.8 documents change. |

Q1 is decided (decision #11) and F-0081 is closed. Neither has tasks any more.

## 3. Parallel groups and timing windows

Groups run in the order listed. A group starts when the dependencies of its tasks are met. A task marked — may run in any group. When a T window opens, everyone stops running code on the measuring machine until it closes.

| Group | Kind | Tasks (machine mark) |
|---|---|---|
| G0 (now: D-0006 groups B and C, D-0007 groups A and B) | as dispatched | T-M2.7-1 (—, returned); T-M2.3-4 and T-M2.7-3 (—, this run); T-M2.6-1 (H, with timed cells; see F-0134); T-M2.6-2 (L); T-M3.4-1 (H) |
| WT-0 (only if F-0134 says CALC-005's timed cells ran beside other compute) | timing window | T-M2.6-8 (T) |
| G1 | shared, no timing | — tasks: T-M2.3-2, T-M2.3-5, T-M2.4-2, T-M2.4-3, T-M2.6-3, T-M2.6-4, T-M2.6-6, T-M2.7-2, T-M2.7-4 to T-M2.7-6, T-M2-1 to T-M2-4, T-M3.3-8 (drafting). L tasks: T-M3.1-1 to T-M3.1-5, T-M3.1-7. H: T-M3.4-1 continues |
| WT-1 | timing window | T-M2.6-5 (T) |
| G2 | shared, no timing | H: T-M3.1-6, T-M3.2-1, T-M3.2-2, T-M3.2-3. L: T-M3.3-1 to T-M3.3-8, T-M3.5-1 to T-M3.5-3. —: T-M3.1-8 |
| WT-C | timing window | T-M3.3-17 (T): the v0 calibration (F-0127). Alongside it, only — tasks: T-M3.5-6 review reading, T-M3.2-4, T-M3.2-5 |
| G3 | shared, no timing | H: T-M3.4-2, T-M3.2-6, T-M3.3-9. L: T-M3.5-4, T-M3.5-5. —: T-M3.3-18, T-M3.2-4, T-M3.2-5, T-M3.2-7, T-M3.5-6, T-M3.5-7, T-M3.5-8 |
| WT-2 | timing window | T-M3.3-10 (T). Alongside it, only —: T-M3.4-3 |
| G4 | shared, no timing | H: T-M3.4-4. L: T-M3.3-11. —: T-M3.4-5, T-M3.3-19, T-M3.3-12 |
| WT-3 | timing window | T-M3.3-13 (T, about 44 minutes) |
| G5 | no compute | T-M3.3-14 (—) |
| WT-4 | timing window | T-M3.3-15 (T) |
| G6 | no compute | T-M3.3-16, T-M3-1 to T-M3-3 (—) |

M3.5 runs in G2 and G3 only, never inside a window (milestones.md: "light compute, not alongside a timing run").

**M4 windows** (refined after the M3 gate):

- **Streams:**
  - M4.1, then M4.10, run alone and in that order.
  - After T-M4.10-14, M4.2 (H), M4.3 (L) and M4.4 (L) may run in parallel. So may the documentation work of M4.7 and M4.8 (—).
  - M4.5 follows M4.4.
  - Next comes the solver work. A class N M4.6 follows M4.4. A class S M4.6 follows M4.5. Or, under F-0021 B with no class S method, M4.11 follows M4.5.
  - M4.9 comes last.
- **Timing windows, one at a time and in this order:**
  - WT-a0: T-M4.1-3.
  - WT-a: T-M4.1-8.
  - WT-s: T-M4.10-10.
  - WT-b: T-M4.3-3.
  - WT-c: T-M4.3-7.
  - WT-d: T-M4.4-8.
  - WT-e: T-M4.6-7.
  - WT-f: T-M4.6-11.
  - WT-m: T-M4.11-9.
  - WT-n: T-M4.11-11.
  - WT-g: T-M4.9-5.
  - WT-h: T-M4.9-6.

  WT-e and WT-f exist only if M4.6 runs. WT-m and WT-n exist only if M4.11 runs.
- **During any M4 window:** H work (CALC-006 runs, CALC-009, test runs) pauses.
- **M4.3 and M4.4 run alongside:** their timing tasks (WT-b, WT-c, WT-d) still go one at a time.

## 4. M2: open work up to the M2 gate

### M2.3: plan

**T-M2.3-1: Write the task plan (version 1)**
- Role: Planner · Size: M · Machine: — · Group: G0
- Status: **done** (D-0006). PLAN-TASKS-001 v1 and findings F-0110 to F-0113.

**T-M2.3-2: Align the check-in plan with the tasks**
- Role: Customer Liaison · Size: S · Machine: — · Group: G1
- Inputs: `02-plan/checkins.md` (I did not read it), this file
- Output: `02-plan/checkins.md` (updated if needed)
- Depends on: T-M2.3-5
- Done when: `checkins.md` has one check-in for each of these:
  - T-M2-1, the M2 gate, re-presented after M2.7;
  - T-M3-3, the M3 gate;
  - T-M4.5-10, 2.0.0 before merge;
  - T-M4.6-12, 3.0.0 before merge, if class S;
  - T-M4.11-12, 3.0.0 before merge, if M4.11 runs;
  - the M5, M6 and M7 gates.

  It also has a notice to the GA developers and the CPGA thread before each merge that changes numbers: T-M4.5-11, T-M4.6-13 and T-M4.11-13.

**T-M2.3-3: Review and accept the task plan (version 1)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Status: **done** (D-0007). F-0110, F-0111 and F-0113 answered; F-0112 sent to the Architect.

**T-M2.3-4: Revise the task plan to version 2**
- Role: Planner · Size: M · Machine: — · Group: G0 (D-0007 group B)
- Inputs: `00-brief/brief.md` v5, `01-spec/behaviour.md` v3, `01-spec/technical.md` v3, `02-plan/milestones.md` v2, `02-plan/team.md`, this file v1, F-0110 to F-0113, F-0125, F-0126
- Output: this file (v2); Resolution entries in F-0110 to F-0113; findings F-0132 to F-0134
- Depends on: T-M2.7-1
- Done when:
  - Every open minor milestone of milestones.md v2 has tasks with inputs, output, done-when, depends-on and a machine mark. This includes M2.7, M3.5, M4.10 and M4.11.
  - No alias task remains.
  - The tasks that depend on F-0021, F-0022, F-0023, F-0080, F-0125 or F-0126 are marked.
  - F-0110 to F-0113 each carry my confirmation.
- Status: **done** by this version.

**T-M2.3-5: Review and accept the task plan (version 2)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0132 to F-0134
- Output: decision on PLAN-TASKS-001 v2; triage of F-0132 to F-0134; M2.3 marked done in `02-plan/milestones.md`
- Depends on: T-M2.3-4
- Done when: the plan is approved or returned with notes, F-0132 to F-0134 are triaged, and M2.3 meets its acceptance criteria.

**T-M2.3-6: Confirm F-0110, F-0111 and F-0113 (finder)**
- Role: Planner · Size: S · Machine: — · Group: G0
- Inputs: the three findings with the Team Lead's responses
- Output: Resolution entry and status `closed` in each finding
- Depends on: T-M2.3-3
- Done when: each finding is closed, or reopened with a reason.
- Status: **done** in D-0007. All three are closed.

### M2.4: research and cost profile

**T-M2.4-1: Finish CALC-002, the cost profile of today's solver**
- Role: Engineer · Size: S · Machine: T · Group: G0
- Status: **done** (returned in D-0004; CALC-002 v2 in review). The v1 request to record the machine load during its timed cells is withdrawn. The Team Lead found no overlap with other work and ordered no rerun (F-0111). CALC-002's absolute times serve only as a profile.

**T-M2.4-2: Confirm that QA's check of RES-LIT-002 v2 is on record**
- Role: QA Reviewer · Size: S · Machine: — · Group: G1
- Inputs: `research/literature-addendum-01.md` (RES-LIT-002 v2), `reviews/QA-CIT-003.md`
- Output: a note in `reviews/QA-CIT-003.md`, or a new check if none exists
- Depends on: none
- Done when: a QA record shows that every cited claim of RES-LIT-002 v2 was checked. If the record exists, the task closes at once.

**T-M2.4-3: Accept CALC-002 and close M2.4**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `build/calcs/CALC-002-solver-cost-profile.ipynb` (v2), the T-M2.4-2 record, SPEC-TECH-001 v3 11.1, 11.6
- Output: M2.4 marked done in `02-plan/milestones.md`
- Depends on: T-M2.4-2, T-M2.7-6 (milestones.md: CALC-002's timing rules are fixed in M2.7)
- Done when: M2.4 meets its acceptance criteria, and CALC-002 is recorded as a v0-only record (SPEC-TECH-001 11.1 rule 9).

### M2.5: spec confirmations

**T-M2.5-1: Confirm F-0060 and F-0061 (finder)**
- Status: **superseded** by T-M2.7-2. F-0061 is closed. F-0060 was reopened and moved to M2.7. M2.5 closes with M2.7 (T-M2.7-6).

### M2.6: research numbers reproduce

**T-M2.6-1: Build CALC-005, the research addendum checks**
- Role: Test Engineer · Size: L · Machine: H, except the solver-sketch timing cells, which are T (F-0111) · Group: G0 (under way, D-0006 group B)
- Inputs: `research/literature-addendum-01.md` (RES-LIT-002 v2), `reviews/QA-CIT-002.md`, `findings/F-0040.md`, SPEC-TECH-001 v3 8.5, 8.7, 12
- Output: `build/calcs/CALC-005-research-addendum-checks.ipynb`
- Depends on: none
- Done when:
  - The notebook done-when of 2.2 holds.
  - Each RES-LIT-002 number that a model input or a customer note uses is either reproduced or covered by a new finding. These numbers are:
    - hot worth 0.22, with its range 0.19 to 0.28;
    - the interpolation to 45% void;
    - the CPR note values: about 8.5 MWt, a range of 7.4 to 9.8, and an allowance of about 1.8;
    - the solver-sketch ratios.
  - The solver-sketch ratios come from one quiet run at one BLAS thread. The notebook records the load average around those cells. If they ran beside other compute, T-M2.6-8 reruns them (F-0134).
  - The Conclusions say, for each number, whether it reproduces.

**T-M2.6-2: Add the BM-07-2D values to CALC-001 (F-0020)**
- Role: Test Engineer · Size: M · Machine: L · Group: G0 (under way, D-0006 group B)
- Inputs: `build/calcs/CALC-001-benchmark-expected-values.ipynb`, the Researcher's BM-07-2D values (F-0020), SPEC-TECH-001 v3 6.4 (V-05)
- Output: `build/calcs/CALC-001-benchmark-expected-values.ipynb` (new version)
- Depends on: none
- Done when:
  - CALC-001 holds the BM-07-2D FD-reference values at m = 1, 2, 4 and 8, and the analytic value. Each is reproduced to 1e-6 or better.
  - It still passes its 62 earlier checks.
  - The notebook done-when of 2.2 holds.

**T-M2.6-3: Confirm F-0040 (finder)**
- Role: Researcher · Size: S · Machine: — · Group: G1
- Inputs: CALC-005, `findings/F-0040.md`, `research/literature-addendum-01.md`
- Output: status in `findings/F-0040.md`
- Depends on: T-M2.6-1, and T-M2.6-8 if it runs
- Done when: the Researcher records one of two things for each RES-LIT-002 number: it is reproduced in CALC-005, or its finding is open with a stated next step.

**T-M2.6-4: Confirm F-0020 (finder)**
- Role: Architect · Size: S · Machine: — · Group: G1
- Inputs: CALC-001 (new version), `findings/F-0020.md`, SPEC-TECH-001 v3 6.4
- Output: status in `findings/F-0020.md`
- Depends on: T-M2.6-2
- Done when: the Architect records that V-05 can be judged against CALC-001's BM-07-2D values.

**T-M2.6-5: Rerun CALC-005**
- Role: QA Reviewer · Size: M · Machine: T (CALC-005 holds timed cells; F-0111) · Group: WT-1
- Inputs: CALC-005
- Output: a QA rerun record (C0 type `review`) naming CALC-005 and its version
- Depends on: T-M2.6-1, and T-M2.6-8 if it runs
- Done when:
  - A clean-kernel rerun, alone on the machine, gives the same numbers to the precision the notebook states.
  - The solver-sketch ratios agree within the spread the notebook reports.
  - Every Conclusion still follows from the numbers.
  - Any difference is raised as a finding.

**T-M2.6-6: Fix any CALC-005 finding, then have its finder confirm it (contingent)**
- Role: Test Engineer (fix). The finder named in each finding confirms: the Researcher for findings from T-M2.6-3, the QA Reviewer for findings from T-M2.6-5. · Size: S each · Machine: L · Group: G1
- Inputs: findings raised by T-M2.6-3 or T-M2.6-5
- Output: CALC-005 (new version); the finder's status in each finding
- Depends on: T-M2.6-3, T-M2.6-5
- Done when: every finding against CALC-005 is closed by its finder. If there are none, this task closes at once. A fix that touches the timed cells reruns them in a window of their own.

**T-M2.6-7: Accept M2.6**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: the T-M2.6-3 to T-M2.6-6 records
- Output: M2.6 marked done in `02-plan/milestones.md`. A record that the hot worth 0.22 (B-7.5) and the CPR numbers (B-11.6) are final.
- Depends on: T-M2.6-3, T-M2.6-4, T-M2.6-5, T-M2.6-6
- Done when: M2.6 meets its acceptance criteria. It gates M4.2 (the V-05 judgement) and M4.5.

**T-M2.6-8: Rerun CALC-005's timed cells alone (contingent, F-0134)**
- Role: Test Engineer · Size: S · Machine: T · Group: WT-0
- Inputs: CALC-005, the Team Lead's answer to F-0134
- Output: CALC-005 (new version) with the solver-sketch cells rerun and the load averages recorded
- Depends on: T-M2.6-1, F-0134 triage (T-M2.3-5)
- Done when: the timed cells ran with nothing else on the machine, and the Conclusions use those numbers. If the Team Lead says the cells already ran alone, this task closes at once.

### M2.7: spec v3 for AC-15 and the timing protocol (new)

**T-M2.7-1: Write SPEC-BEH-001 v3, SPEC-TECH-001 v3 and the root-cause review RCR-001**
- Role: Architect · Size: L · Machine: — · Group: G0 (D-0007 group A)
- Inputs: brief v5, decision #11, F-0060, F-0112, F-0120, F-0125, F-0126, milestones.md v2
- Output: `01-spec/behaviour.md` v3, `01-spec/technical.md` v3, RCR-001; Resolution entries in F-0060, F-0112, F-0120; findings F-0127, F-0128
- Depends on: none
- Done when: the M2.7 acceptance criteria for the spec hold.
  - Spec v3 gives the package layout, the data files, the adapter, the identity rules, the CLIs, the test split, where the version stamp lives and the import-isolation test.
  - Section 16 lists the open decisions and shows Q1 as decided.
- Status: **returned** (both layers v3, in review). I did not see RCR-001. T-M2.7-6 checks that it exists.

**T-M2.7-2: Confirm F-0060 and F-0120 (finder)**
- Role: Engineer · Size: S · Machine: — · Group: G1
- Inputs: `findings/F-0060.md`, `findings/F-0120.md`, `01-spec/technical.md` v3 sections 11.1 to 11.3 and 11.6, RCR-001
- Output: status `closed` (or reopened with a reason) in both findings
- Depends on: T-M2.7-1
- Done when: both findings carry the Engineer's confirmation.

**T-M2.7-3: Confirm F-0112 (finder)**
- Role: Planner · Size: S · Machine: — · Group: G0
- Inputs: `findings/F-0112.md`, `01-spec/technical.md` v3 sections 6.4, 6.6, 7.3, 7.6
- Output: Resolution entry and status in `findings/F-0112.md`
- Depends on: T-M2.7-1
- Done when: F-0112 is closed, or reopened with a reason.
- Status: **done** in D-0007. It is closed, and the plan now follows the spec on all four items.

**T-M2.7-4: Decide on F-0128 and triage F-0127**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: F-0127, F-0128, SPEC-TECH-001 v3 11.1 rule 8, 11.3 rule (b), 11.6
- Output: decision on the noise-aware proceed rule (b); triage of F-0127, which includes the notebook home for the calibration (see F-0133)
- Depends on: T-M2.7-1
- Done when: the decision on F-0128 is recorded, and F-0127 has a routing and a notebook home.

**T-M2.7-5: Confirm F-0128 (finder)**
- Role: Architect · Size: S · Machine: — · Group: G1
- Inputs: the T-M2.7-4 decision, `findings/F-0128.md`
- Output: status in `findings/F-0128.md`
- Depends on: T-M2.7-4
- Done when: F-0128 is closed. If the Team Lead rejected the change, the Architect has revised 11.3 rule (b) in the next spec version and then closed it.

**T-M2.7-6: Review spec v3 and RCR-001; accept M2.7 (and close M2.5)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `01-spec/behaviour.md` v3, `01-spec/technical.md` v3, RCR-001, T-M2.7-2 to T-M2.7-5 records
- Output: M2.7 and M2.5 marked done in `02-plan/milestones.md`
- Depends on: T-M2.7-1, T-M2.7-2, T-M2.7-3, T-M2.7-5
- Done when: the M2.7 acceptance criteria hold. F-0060 and F-0120 are confirmed by the Engineer, and F-0112 by the Planner. Every M3 task that uses section 11 or the F-0112 items waits for this task.

### M2 gate

**T-M2-1: Present the M2 gate to Pete and record his answers**
- Role: Customer Liaison (presents); Team Lead (records the decisions) · Size: M · Machine: — · Group: G1
- Inputs:
  - `01-spec/behaviour.md` v3;
  - `research/literature-review.md` (RES-LIT-001 v3) and `research/literature-addendum-01.md` (RES-LIT-002 v2);
  - `02-plan/milestones.md` v2, this file and `02-plan/checkins.md`;
  - the sounding-board review of the open decisions (narrated slide video);
  - findings F-0021, F-0022, F-0023, F-0080, F-0125 and F-0126.
- Output: answers recorded in `log/decisions.md`
- Depends on: T-M2.3-2, T-M2.3-5, T-M2.7-6
- Done when: Pete's answers on F-0021, F-0022, F-0023, F-0080, F-0125 and F-0126 are recorded, each with a decision number.

**T-M2-2: Write Pete's answers into the spec and confirm F-0021, F-0022, F-0023 and F-0080 (finder)**
- Role: Architect · Size: M · Machine: — · Group: G1
- Inputs: `log/decisions.md`, `01-spec/behaviour.md` v3, `01-spec/technical.md` v3 (section 9.10 for F-0125 and F-0126)
- Output: the next version of each spec layer (v4 unless another version comes first); status in F-0021, F-0022, F-0023 and F-0080
- Depends on: T-M2-1
- Done when: every [pending] mark is replaced by the option Pete chose, including B-12.4, B-12.7 and B-12.8. The Architect, as finder, records F-0021, F-0022, F-0023 and F-0080 as closed.
- Note: the behaviour layer changes only on these recorded decisions.

**T-M2-3: Re-plan the decision-marked tasks if Pete chose a non-recommended option**
- Role: Planner · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md`, this file, the spec versions from T-M2-2
- Output: `02-plan/tasks.md` (next version, only if needed)
- Depends on: T-M2-1, T-M2-2
- Done when: every task in section 2.3 matches Pete's answer. If he chose every recommended option, this task closes at once. Under F-0125 C, it waits for the Architect's revised section 9.

**T-M2-4: Confirm F-0125 and F-0126 (finder)**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md`, the spec versions from T-M2-2
- Output: status in `findings/F-0125.md` and `findings/F-0126.md`
- Depends on: T-M2-2
- Done when: both findings carry Pete's answer in their Resolution and are closed by the Team Lead, who raised them.

## 5. M3: riskiest assumptions (full detail)

Workspace locations for M3 (confirmed in F-0110):

- `build/prototypes/v0/`: the v0 export (M3.1, M3.2).
- `build/prototypes/regression/`: the B0 baseline, its generator and the lock prototype.
- `build/prototypes/adversarial/`: the adversarial-set generator and the stored set.
- `build/prototypes/solver/`: one export per version under test (`v0/`, and one folder per candidate), and the timing worker.
- `build/prototypes/split/`: the package-split prototype (M3.5).
- `build/prototypes/cpga/`: the export of the CPGA branch (M3.5, refreshed at M4.9). I chose this path; F-0110 says only "into the workspace".

M4.1 copies the M3 artefacts into the repository at the paths of SPEC-TECH-001 v3 7.3 and 6.6:

| Workspace file | Repository path (M4.1) |
|---|---|
| `build/prototypes/regression/make_bwr_regression_baseline.py` | `tests/make_bwr_regression_baseline.py` |
| `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz` and `.json` | `toybwr/tests/data/` (same names) |
| `build/prototypes/regression/test_bwr_toy_regression.py` | `tests/test_bwr_toy_regression.py` |
| `build/prototypes/adversarial/make_bwr_adversarial_set.py` | `tests/make_bwr_adversarial_set.py` |
| `build/prototypes/adversarial/bwr_toy_adversarial_set.npz` | `toybwr/tests/data/bwr_toy_adversarial_set.npz` |

### M3.1: regression lock prototype (risk R3)

**T-M3.1-1: Export v0 into the workspace**
- Role: Engineer · Size: S · Machine: L · Group: G1
- Inputs: `repo:` main branch (read-only)
- Output: `build/prototypes/v0/`, a `git archive` export of main; `build/prototypes/v0/COMMIT.txt` with the commit hash and date
- Depends on: none (CALC-002 has returned)
- Done when:
  - The export matches the recorded commit.
  - `python -m pytest tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py` passes inside the export.
  - `git status` in the repository shows no change, and no worktree was created.

**T-M3.1-2: Write the baseline generator prototype**
- Role: Test Engineer · Size: M · Machine: L · Group: G1
- Inputs: SPEC-TECH-001 v3 3.4, 7.1 to 7.3, 7.6; `build/prototypes/v0/`
- Output: `build/prototypes/regression/make_bwr_regression_baseline.py`
- Depends on: T-M3.1-1
- Done when:
  - The script uses only names that exist on main: `ssga.bwr_toy.ToyBWR`, `DATA_PATH`, `BWR_PROBLEMS` and `python -m ssga.bwr_toy`.
  - It takes `--out DIR`, and its default will be `toybwr/tests/data/` once it is in the repository (7.3).
  - It produces every case of 7.1, in this list:
    - the three cores, each with its reference loading and seeded random loadings, in the batch order 7.1 gives;
    - the five 240-core control variants;
    - `evaluate_loading` with `fresh`;
    - `solve_core` on 5 seeded maps per core;
    - the BWR-cost and BWR-margin triples;
    - the CLI text of `--random 5 --seed 0` for each core.
  - It writes the 7.3 metadata: commit, date, Python, numpy, scipy, platform, `MODEL_VERSION` (none), data hashes computed by the script (5.3), seeds and case list.

**T-M3.1-3: Generate B0 on v0**
- Role: Test Engineer · Size: S · Machine: L · Group: G1
- Inputs: the T-M3.1-2 script, `build/prototypes/v0/`
- Output: `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz` and `.json`
- Depends on: T-M3.1-2
- Done when: every case and key of 7.1 and 7.2 is present, and the metadata names the commit in `COMMIT.txt`.

**T-M3.1-4: Check that a second run of B0 is bit-identical**
- Role: Test Engineer · Size: S · Machine: L · Group: G1
- Inputs: the T-M3.1-3 files
- Output: `build/prototypes/regression/b0-repeat-check.md` (a first-person note with the comparison output)
- Depends on: T-M3.1-3
- Done when: a second run in a fresh process gives byte-equal arrays for every case and identical CLI text. If not, a finding goes to the Team Lead (risk R6).

**T-M3.1-5: Prototype the regression lock and show it tells a change from noise**
- Role: Test Engineer · Size: M · Machine: L · Group: G1
- Inputs: SPEC-TECH-001 v3 7.3, 7.4; SPEC-BEH-001 v3 B-5.6, B-5.7; B0
- Output: `build/prototypes/regression/test_bwr_toy_regression.py` (the GA-side reader of 7.3, through `ssga.bwr_toy`) and `build/prototypes/regression/lock-sensitivity.md`
- Depends on: T-M3.1-3
- Done when:
  - With the 7.4 starting tolerances, the lock passes on v0.
  - It fails with the B-5.6 message when one data value in a workspace copy of a data file is changed.
  - It fails with the B-5.7 message on a patched v0 copy that changes the GA-path solve tolerance from 1e-6 to 1e-5. The B-5.7 message names the case, key, loading, largest difference and both numpy versions.

**T-M3.1-6: Build CALC-003, the regression noise floor**
- Role: Test Engineer · Size: M · Machine: H (runs with 4 BLAS threads) · Group: G2
- Inputs: SPEC-TECH-001 v3 7.4; SPEC-BEH-001 v3 B-8.2; B0; the generator
- Output: `build/calcs/CALC-003-regression-noise-floor.ipynb`
- Depends on: T-M3.1-3
- Done when:
  - The notebook done-when of 2.2 holds.
  - The B0 cases are rerun with the batch order reversed, with 1 and 4 BLAS threads, and with a second numpy minor version, in a workspace virtual environment if one installs.
  - Each key's lock tolerance is max(starting value, 10 × measured spread), and the Conclusions state it.
  - Every tolerance is at or below the B-8.2 ceiling, or a finding has gone to the Team Lead (risk R6).

**T-M3.1-7: Independent review of the generator**
- Role: Engineer · Size: S · Machine: L · Group: G1
- Inputs: the T-M3.1-2 script, SPEC-TECH-001 v3 7.1 to 7.3, 9.4 (the adapter keeps every name the script uses)
- Output: `build/prototypes/regression/review-engineer.md`
- Depends on: T-M3.1-4
- Done when: the Engineer confirms three things:
  - the script calls only names on main;
  - it covers every case of 7.1;
  - it needs no change to run on a branch where those names come through the adapter.

  Any gap is raised as a finding to the Test Engineer.

**T-M3.1-8: Accept M3.1**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: the T-M3.1-3 to T-M3.1-7 outputs
- Output: M3.1 marked done
- Depends on: T-M3.1-4, T-M3.1-5, T-M3.1-6, T-M3.1-7
- Done when: the M3.1 acceptance criteria hold.

### M3.2: solver verification spike (risk R1, AC-3)

**T-M3.2-1: Write the adversarial-set generator**
- Role: Test Engineer · Size: L · Machine: H · Group: G2
- Inputs: SPEC-TECH-001 v3 6.6, 8.8, 8.9; `build/prototypes/v0/`
- Output: `build/prototypes/adversarial/make_bwr_adversarial_set.py`
- Depends on: T-M3.1-1, T-M2.7-6. M3.2 may run alongside the rest of M3.1, since no timing run is active then.
- Done when:
  - For each core, the script builds every set of 6.6 step 2:
    - 300 seeded random-key loadings;
    - the reference loading;
    - decoupled designs;
    - a strong checkerboard;
    - all-fresh-periphery designs.
  - It also runs **three DR searches, one per solve type** (F-0112 item 3, as settled), each ranked by that type's own DR (λ₂/λ₁ of K^½·A⁻¹·K^½):
    - hot all-rods-out at state 0;
    - hot rodded at state 0, after the state-0 critical search;
    - cold stuck-rod, the larger of the two stuck-cell maps.
  - Each search keeps the top 20, from 5,000 random loadings and then 200 single-swap uphill steps. A loading found twice is kept once, so a core has up to 60 search loadings.
  - It reports the DR of all three solve types for every loading.
  - Every random draw is seeded, and the seeds are written out.
  - Budget guard: if the three searches take more than 30 minutes in all, the random sample may drop to 2,000 per type, and the script's output says so.

**T-M3.2-2: Generate and store the adversarial set**
- Role: Test Engineer · Size: S · Machine: H · Group: G2
- Inputs: the T-M3.2-1 script
- Output: `build/prototypes/adversarial/bwr_toy_adversarial_set.npz`. It holds the candidate-id patterns per core and the seeds. A sidecar note records the script hash, the v0 commit and the search size used.
- Depends on: T-M3.2-1
- Done when: a rerun from the seeds gives identical patterns.

**T-M3.2-3: Build CALC-006 v1, the diffusion verification spike**
- Role: Test Engineer · Size: L · Machine: H · Group: G2
- Inputs: SPEC-TECH-001 v3 6.1 to 6.6, 6.9; CALC-001; the adversarial set; `build/prototypes/v0/` (imports `ssga.bwr_toy`)
- Output: `build/calcs/CALC-006-diffusion-verification.ipynb` (v1)
- Depends on: T-M3.2-2. V-05 also needs T-M2.6-2.
- Done when:
  - The notebook done-when of 2.2 holds.
  - It covers V-02, V-10, V-13(a) and V-14 with the pass rules of 6.4, and V-05 if CALC-001 has BM-07-2D.
    - V-13(a) is the public `power_iteration` with β, on the adversarial set. V-13(b) on the seam follows in M4.2 (F-0112 item 4).
    - V-14 runs 100 random loadings per core in cases (a) to (d).
  - The largest DR found against β is reported per core and per solve type.
  - The V-14 spread is reported per result key against the B-8.2 limits.

**T-M3.2-4: Raise customer-owned findings for a physics error or a DR above β (contingent)**
- Role: Test Engineer · Size: S · Machine: — · Group: G3
- Inputs: CALC-006 v1
- Output: findings with `owner: customer` and options (B-8.3, 6.6)
- Depends on: T-M3.2-3
- Done when: every V-13 failure, every DR above β and every physics error is in a customer-owned finding, and the Team Lead has paused the dependent work (M3.3 selection, M4). If there are none, CALC-006's Conclusions say so, and this task closes.

**T-M3.2-5: Report the V-14 spread against F-0021**
- Role: Customer Liaison · Size: S · Machine: — · Group: G3
- Decision: F-0021
- Inputs: the CALC-006 v1 V-14 results, `log/decisions.md`
- Output: a note to Pete as `checkins.md` says; a status note in `findings/F-0021.md`
- Depends on: T-M3.2-3, T-M2-1
- Done when:
  - Under option C, Pete is told the measured effect.
  - If any key exceeds the B-8.2 limits, F-0021 goes back to Pete with option B, and I re-plan M3.3, M4.6 and M4.11.
  - Under option B, the note only reports the spread.

**T-M3.2-6: Rerun CALC-006 v1 and regenerate the adversarial set**
- Role: QA Reviewer · Size: M · Machine: H · Group: G3
- Inputs: CALC-006 v1, the T-M3.2-1 script and its seeds
- Output: a QA rerun record for CALC-006 v1 and the adversarial set
- Depends on: T-M3.2-3
- Done when: a clean rerun reproduces every pass/fail verdict and the DR table, and regeneration gives an identical set.

**T-M3.2-7: Accept M3.2**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Inputs: the T-M3.2-3 to T-M3.2-6 outputs
- Output: M3.2 marked done
- Depends on: T-M3.2-4, T-M3.2-5, T-M3.2-6
- Done when: the M3.2 acceptance criteria hold.

### M3.4: class S limits and rod-search amplification (risk R2, F-0082)

**T-M3.4-1: Build CALC-008 v1 on the regression loadings**
- Role: Test Engineer · Size: L · Machine: H · Group: G0 (under way, D-0006 group C), continuing in G1 and G2
- Inputs: SPEC-TECH-001 7.1, 7.5, 8; `findings/F-0082.md`; `repo:ssga/bwr_toy.py` and the data files (read-only, or through the v0 export)
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (v1)
- Depends on: none
- Done when:
  - The notebook done-when of 2.2 holds.
  - Each derived limit in the 7.5 table is derived from the code's formulas and checked by direct perturbation at the primary limits (20 pcm and 0.5%).
  - The movement of `rod_x`, `keff_rod` and the rodded powers caused by a sub-pcm solve change is measured and stated.
  - The Conclusions say, for each limit, whether it holds, or give the limit the code supports.

**T-M3.4-2: Extend to CALC-008 v2 with the stored adversarial set**
- Role: Test Engineer · Size: M · Machine: H · Group: G3
- Inputs: CALC-008 v1; the adversarial set
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (v2)
- Depends on: T-M3.4-1, T-M3.2-2
- Done when: every check of v1 is repeated on the adversarial set for all three cores, and the Conclusions are updated.

**T-M3.4-3: Confirm the class S limits and close F-0082 (finder)**
- Role: Architect · Size: S · Machine: — · Group: WT-2 (no compute)
- Inputs: CALC-008 v2, SPEC-TECH-001 7.5
- Output: the next version of `01-spec/technical.md`, with "provisional" removed from 7.5; status in `findings/F-0082.md`
- Depends on: T-M3.4-2
- Done when:
  - The 7.5 limits match CALC-008 v2, and F-0082 is confirmed closed.
  - If the rod-search amplification exceeds the limits (R2), the Architect re-specifies class S handling of the rod search instead, and I re-plan M3.3.

**T-M3.4-4: Rerun CALC-008 v2**
- Role: QA Reviewer · Size: M · Machine: H · Group: G4
- Inputs: CALC-008 v2
- Output: a QA rerun record for CALC-008 v2
- Depends on: T-M3.4-2
- Done when: a clean rerun reproduces every limit and verdict.

**T-M3.4-5: Accept M3.4**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: the T-M3.4-2 to T-M3.4-4 outputs
- Output: M3.4 marked done
- Depends on: T-M3.4-3, T-M3.4-4
- Done when: the M3.4 acceptance criteria hold. This gates the class S judgement in T-M3.3-11.

### M3.3: solver-speed prototype (risk R4, AC-9)

**T-M3.3-1: Build the prototype solver seam and the per-version exports**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v3 2.4, 8.8, 8.9; `repo:` main (exported read-only); B0 and the lock prototype
- Output:
  - `build/prototypes/solver/v0/`, a plain `git archive` export of the B0 commit;
  - `build/prototypes/solver/seam.patch`, which adds a private `ToyBWR._solve(which, kin, phi0, tol)` and a `_SOLVER` constant to `ssga/bwr_toy.py` and routes all five call sites of 8.9 through it;
  - `build/prototypes/solver/cheb-v0/`, a fresh export with the patch applied.
- Depends on: T-M3.1-5, T-M2.7-6
- Done when:
  - With `"cheb-v0"`, the lock prototype passes against B0 with bit-identical outputs.
  - The three existing test files pass in the export.
  - The `repo:` tree is unchanged.

**T-M3.3-2: Instrument the seam and build the timing worker**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: CALC-002 (worker design); SPEC-TECH-001 v3 11.1, 11.3, 11.6
- Output: `build/prototypes/solver/timing_worker.py`
- Depends on: T-M3.3-1, T-M2.7-6
- Done when:
  - It runs one fresh process per configuration and version, with the thread variables set before numpy is imported.
  - It applies 11.1 rules 2 and 3. It does one warm-up, then repeats until both at least 7 repeats and at least 10 s of timed time are reached. It reports n, the median, the 25th and 75th percentiles, IQR / median, min, max and range / median, and flags any configuration above 0.25.
  - It records, per call site, the solves, iterations, cap hits, wall times and setup cost. It also records the BLAS thread count actually used and the load average before and after.
  - It interleaves versions configuration by configuration, across the exports in `build/prototypes/solver/` (rule 5).
  - It instruments the seam, not the module-level `power_iteration` (6.10).
  - A smoke run with `"cheb-v0"` reproduces CALC-002's call-site counts exactly.

**T-M3.3-17: Run the v0 timing calibration (F-0127)**
- Role: Engineer · Size: M · Machine: T · Group: WT-C
- Inputs: the T-M3.3-2 worker; `build/prototypes/solver/v0/`; SPEC-TECH-001 v3 11.1 rule 8, 11.2, 11.3, 11.6; the notebook home from T-M2.7-4 (F-0133)
- Output: by default, a calibration section in `build/calcs/CALC-002-solver-cost-profile.ipynb` (v3). The other choice offered in SPEC-TECH-001 6.10 is a notebook whose id the Team Lead assigns.
- Depends on: T-M3.3-2, T-M2.7-4
- Done when:
  - The notebook done-when of 2.2 holds.
  - The default grid of 11.3 (24 judged configurations) runs on v0 under 11.1, plus a second pass of the headline case.
  - Each configuration's n, IQR / median and flag are reported.
  - The budgets of 11.2 and 11.3 are checked against the measured times.
  - The two headline medians agree within about 2 × the RSE of 11.6, or the notebook says they do not.
  - If the headline case is flagged, or more than 3 of the 24 configurations are flagged, the Engineer has reported to the Team Lead and the Architect.

**T-M3.3-18: Confirm F-0127 (finder), and decide on any calibration report**
- Role: Architect (confirms); Team Lead (decides, only if T-M3.3-17 reported) · Size: S · Machine: — · Group: G3
- Inputs: the T-M3.3-17 output, `findings/F-0127.md`
- Output: status in `findings/F-0127.md`; the Team Lead's decision record if one is needed
- Depends on: T-M3.3-17
- Done when: F-0127 is closed, or reopened with the change to 11.1 that the calibration calls for. M3.3 timing (WT-2) does not start before this task ends.

**T-M3.3-3: Implement candidate C1 (warm starts everywhere)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v3 11.4 (C1), 2.4
- Output: `build/prototypes/solver/c1/` (a fresh export with the seam patch and method `"c1"`)
- Depends on: T-M3.3-1
- Done when:
  - Warm starts are added only at the 11.4 sites, and only from the same loading.
  - Two runs give bit-identical outputs.
  - The existing tests pass in the export.

**T-M3.3-4: Implement candidate C1a (adaptive per-loading bound)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v3 11.4 (C1a), 2.3, 2.4
- Output: `build/prototypes/solver/c1a/`
- Depends on: T-M3.3-3
- Done when:
  - Each row has its own β_p, capped at the model's β, with the model's β as the fallback.
  - No row's bound or stopping rule reads another row. Code review in the CALC-007 method section confirms this.
  - The output is deterministic, and the existing tests pass.

**T-M3.3-5: Implement candidate C1b (float32 iteration with a float64 polish)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v3 11.4 (C1b)
- Output: `build/prototypes/solver/c1b/`
- Depends on: T-M3.3-3
- Done when:
  - A float32 copy of A⁻¹ is built once at model build.
  - The float64 steps run until the float64 stopping test holds.
  - The output is deterministic, and the existing tests pass.

**T-M3.3-6: Implement candidate C4 (batched Lanczos or LOBPCG)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 v3 11.4 (C4)
- Output: `build/prototypes/solver/c4/`
- Depends on: T-M3.3-3
- Done when:
  - The method uses the symmetrised operator with full re-orthogonalisation, a deterministic start, per-row stopping, and a flux rescaled to mean 1.
  - The existing tests pass.

**T-M3.3-7: Implement the combination candidates**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Decision: F-0021. If option B, add a per-row-stopping variant of each class S-capable candidate and of `"cheb-v0"` itself (SPEC-TECH-001 6.9). The `"cheb-v0"` variant is what M4.11 would port.
- Inputs: T-M3.3-3 to T-M3.3-6
- Output: at least `build/prototypes/solver/c1a+c1b/`, plus any other combination the smoke runs of T-M3.3-3 to T-M3.3-6 suggest
- Depends on: T-M3.3-4, T-M3.3-5, T-M3.3-6
- Done when: each combination meets the same determinism, per-row and existing-test conditions as its parts.

**T-M3.3-8: Write the independent class checks**
- Role: Test Engineer · Size: M · Machine: — while drafting, then L · Group: G1 (drafting), G2
- Inputs: SPEC-TECH-001 v3 7.5, 6.9; SPEC-BEH-001 B-8.2; the B0 format; the adversarial set; CALC-008 (class S limits, when final)
- Output: `build/prototypes/solver/class_check.py`, with its own tests in `build/prototypes/solver/test_class_check.py`
- Depends on: T-M3.1-3 (the format), T-M3.2-2 (the set). The class S part uses the provisional limits until T-M3.4-3.
- Done when: given a candidate's saved outputs and v0's, the script reports:
  - class N, S or outside, per key, case and state;
  - cap hits and rod searches that did not converge;
  - whether counts and costs are identical;
  - the V-14 spread against v0.

  Its tests show that it flags a planted 21 pcm difference and a planted 0.6% bundle-power difference.

**T-M3.3-9: Run accuracy, robustness and rank agreement for every candidate (CALC-007, accuracy sections)**
- Role: Engineer · Size: L · Machine: H · Group: G3
- Decision: F-0021 (adds the option B variants if chosen)
- Inputs: T-M3.3-3 to T-M3.3-8; the regression cases (7.1, all control variants); the adversarial set; SPEC-TECH-001 v3 11.3 items 5 to 7, 7.7 seeds
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (accuracy, robustness and rank sections), with saved outputs per candidate in `build/prototypes/solver/outputs/`
- Depends on: T-M3.3-7, T-M3.3-8
- Done when:
  - Every candidate has a class verdict from `class_check.py`. Class S verdicts are marked provisional until T-M3.4-5.
  - Robustness counts are given per core.
  - The rerun V-14 spread is given.
  - Kendall tau and top-10% overlap are given for the 8-cycle P = 75 headline population, and for the 300 random loadings per core of 7.7.

**T-M3.3-10: Run the CALC-007 default timing grid**
- Role: Engineer · Size: L · Machine: T · Group: WT-2
- Inputs: the T-M3.3-2 worker; the export of v0 and of every candidate; SPEC-TECH-001 v3 11.1, 11.3 (the default grid, without the long-run cell)
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (timing sections, items 1 to 4)
- Depends on: T-M3.3-9 (so the machine is free and the candidates are final); T-M3.3-18
- Done when:
  - v0 and every candidate are timed in one session, interleaved configuration by configuration.
  - Each of the 24 judged configurations has n, the median, both quartiles, IQR / median, min, max and range / median.
  - Any configuration above 0.25 has had its one rerun in the same session, and every flagged configuration is listed for T-M3.3-19.
  - Default-thread timings of the one-cycle grid appear in their own table, for information only.
  - Rule 8 is applied to the v0 runs.

**T-M3.3-19: Decide on flagged and unresolved configurations (contingent)**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: the CALC-007 timing sections; the flagged configurations (11.1 rule 3) and the unresolved ones (11.3 rule (b))
- Output: a decision record per configuration: judge on the rerun's medians, rerun later in its own window, or leave the dependent call open
- Depends on: T-M3.3-10
- Done when: every flagged or unresolved configuration has a decision. If there are none, this task closes at once. A "rerun later" gets its own timing window before T-M3.3-12.

**T-M3.3-11: Judge class S against the final limits**
- Role: Engineer · Size: S · Machine: L · Group: G4
- Inputs: the saved outputs from T-M3.3-9; the final 7.5 limits (T-M3.4-3)
- Output: the CALC-007 accuracy section (updated)
- Depends on: T-M3.3-9, T-M3.4-5
- Done when: every class S verdict uses the confirmed limits, and the "provisional" note is removed.

**T-M3.3-12: Select a method (provisional)**
- Role: Engineer · Size: S · Machine: — · Group: G4
- Decision: F-0080. I planned on option B: class N at 1.1x or more, class S at 1.3x or more on the headline case, with the other proceed-rule conditions unchanged.
- Inputs: CALC-007; SPEC-TECH-001 v3 11.3 proceed rule (with the noise-aware rule (b), as decided at T-M2.7-4), 11.5; `log/decisions.md`
- Output: a selection draft in the CALC-007 Conclusions
- Depends on: T-M3.3-10, T-M3.3-11, T-M3.3-19, T-M2-1
- Done when: the 11.5 steps are applied in order, no selection rests on an undecided flagged or unresolved configuration, and the draft names one candidate or "v0 stays".

**T-M3.3-13: Time the long-run cell for the selected candidate**
- Role: Engineer · Size: M · Machine: T · Group: WT-3
- Inputs: the selection draft; SPEC-TECH-001 v3 11.3 (8 cycles; 560 and 764 cores; P = 64, 75 and 256)
- Output: the CALC-007 long-run section
- Depends on: T-M3.3-12
- Done when: the long-run cell is timed for v0 and the selected candidate under 11.1, in about 44 minutes. If v0 stays, the task is marked not needed.

**T-M3.3-14: Write the CALC-007 Conclusions**
- Role: Engineer · Size: S · Machine: — · Group: G5
- Inputs: all CALC-007 sections
- Output: CALC-007 final
- Depends on: T-M3.3-13
- Done when:
  - The notebook done-when of 2.2 holds.
  - The Conclusions give either the selection and its class, with the evidence for every proceed-rule item, or the statement that v0 stays, with the timings (B-10.3).

**T-M3.3-15: Rerun CALC-007**
- Role: QA Reviewer · Size: L · Machine: T · Group: WT-4
- Inputs: CALC-007 final
- Output: a QA rerun record for CALC-007
- Depends on: T-M3.3-14
- Done when, on the same machine:
  - iteration and solve counts repeat exactly;
  - every class verdict repeats;
  - every judged speed-up repeats within about two standard errors of the speed-up as 11.6 estimates them;
  - the selection under 11.5 does not change.

**T-M3.3-16: Decide whether to proceed to M4.6 (or M4.11)**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- Inputs: CALC-007 final, the T-M3.3-15 record, `log/decisions.md` (F-0021)
- Output: a decision record; M3.3 marked done
- Depends on: T-M3.3-15
- Done when: the decision is one of these:
  - proceed to M4.6 as class N (step 1a);
  - proceed to M4.6 as class S (step 3);
  - keep v0 and skip M4.6.

  The record also says whether M4.11 applies: it does if Pete chose F-0021 B and no class S method was selected.

### M3.5: package-split prototype (risk R8, AC-15, AC-2) (new)

All M3.5 tasks are light compute or none, and none runs inside a timing window. Every M3.5 task depends on F-0125 (planned on option A). Under another name, the name replaces `toybwr`. Under B, T-M3.5-2 and T-M3.5-3 add the install file and its version test. Under C, I re-plan.

**T-M3.5-1: Export main and the CPGA branch into the workspace**
- Role: Engineer · Size: S · Machine: L · Group: G2
- Decision: F-0125
- Inputs: `repo:` main at the B0 commit; the remote-tracking ref `origin/claude/project-thread-iijlec` (read only)
- Output:
  - `build/prototypes/split/`, a `git archive` export of the B0 commit, with `COMMIT.txt`;
  - `build/prototypes/cpga/`, a `git archive` export of the CPGA branch, with its commit in `COMMIT.txt`.
- Depends on: T-M3.1-3, T-M2.7-6
- Done when:
  - Both exports match their recorded commits.
  - Only `git archive` and `git show` were used. Nothing was checked out, and no worktree or clone was made.
  - `git status` in the repository shows no change.

**T-M3.5-2: Apply the split in the export**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Decision: F-0125, F-0126
- Inputs: SPEC-TECH-001 v3 2.1, 9.1 to 9.7; `build/prototypes/split/`
- Output:
  - in `build/prototypes/split/`: `toybwr/__init__.py`, `toybwr/model.py`, `toybwr/cli.py`, `toybwr/__main__.py` and `toybwr/data/` (the canonical files);
  - the adapter `ssga/bwr_toy.py` as 9.3 describes it, with `ssga/data/` kept as byte-identical copies;
  - `build/prototypes/split/split.patch`, the full change against the export, so that M4.10 can reapply it.

  `toybwr/checks.py` and `toybwr/version.py` are not made here. They are 1.0.0 items that arrive at M4.3 and M4.4 (9.3 item 3).
- Depends on: T-M3.5-1
- Done when:
  - `toybwr/model.py` holds v0's model code moved without change, apart from imports.
  - The adapter holds every name of the 9.4 completeness list, and nothing from the 9.3 "must not" list.
  - No file under `toybwr/` imports `ssga`.

**T-M3.5-3: Write the split tests from the spec**
- Role: Test Engineer · Size: M · Machine: L · Group: G2
- Decision: F-0125, F-0126 (the "no warning" check)
- Inputs: SPEC-TECH-001 v3 7.3, 9.2, 9.4, 9.6 to 9.8, 10.1, 10.2; B0
- Output:
  - in `build/prototypes/split/toybwr/tests/`: `__init__.py`, `conftest.py` (the path rule, the `ssga` blocker and the "own process" exit), `test_isolation.py` (checks 1 to 3 of 9.8) and `test_regression.py` (the model-side reader, here demanding bit-identity);
  - in `build/prototypes/split/tests/`: `test_bwr_toy_adapter.py`, `test_bwr_toy_data_copies.py` and `test_toybwr_suite.py`.
- Depends on: T-M3.5-1, T-M2.7-6. It is written from the spec alongside T-M3.5-2, not after it.
- Done when: every row of 9.4, every check of 9.2, 9.7 and 9.8, and the `model()` rule of 9.3 has a test. Each test names the spec item it checks.

**T-M3.5-4: Show every B0 case is bit-identical through both names and both data folders**
- Role: Test Engineer · Size: S · Machine: L · Group: G3
- Decision: F-0125
- Inputs: B0; T-M3.5-2 and T-M3.5-3 outputs
- Output: `build/prototypes/split/bit-identity.md` (a first-person note with the script output)
- Depends on: T-M3.5-2, T-M3.5-3, T-M3.1-4
- Done when:
  - `np.array_equal` holds on every array of every B0 case. This is checked through `ssga.bwr_toy` and through `toybwr`, built from `ssga/data/` and from `toybwr/data/`.
  - `python -m ssga.bwr_toy` and `python -m toybwr` give byte-identical standard output, equal to the B0 CLI text.
  - Both commands give the same `model:`/`error:` lines and exit codes where 9.7 applies.

**T-M3.5-5: Run every caller on the split**
- Role: Test Engineer · Size: M · Machine: L · Group: G3
- Decision: F-0125, F-0126
- Inputs: `build/prototypes/split/`, `build/prototypes/cpga/`, `log/external/cpga-interface-usage.md` (EXT-CPGA-001), SPEC-TECH-001 v3 9.6, 9.9
- Output: `build/prototypes/split/callers-check.md`
- Depends on: T-M3.5-2, T-M3.5-3
- Done when, inside the split export with short settings:
  - `tests/test_bwr_toy.py`, `tests/test_reference_ga.py` and `tests/test_ssga.py` pass unchanged.
  - `benchmarks/run_bwr_benchmark.py run` works with pool workers, under the default start method and under `spawn`.
  - `benchmarks/run_reference_ga.py` works with two seeds on two workers.
  - The CPGA branch's own calls of the model run unchanged with the split export's `ssga.bwr_toy` and `toybwr` on `sys.path`. The note lists which CPGA calls were run.
  - The pickle round trips of 9.6 work.
  - The adapter, data-copy and isolation tests pass, and `python -m pytest toybwr/tests` passes with `ssga` blocked.

**T-M3.5-6: Independent review of the split prototype**
- Role: QA Reviewer · Size: S · Machine: — (reading), L (reruns of the tests) · Group: G3
- Inputs: `split.patch`, the T-M3.5-3 tests, SPEC-TECH-001 v3 9.3, 9.4, 9.5
- Output: `build/prototypes/split/review-qa.md`
- Depends on: T-M3.5-2, T-M3.5-3
- Done when: QA confirms three things:
  - the patch moves code without change;
  - the adapter matches 9.3, including the "must not" list;
  - the tests cover every 9.4 row.

  Any gap is a finding.

**T-M3.5-7: Finder confirmations for M3.5 findings**
- Role: the finder of each finding raised in M3.5 · Size: S · Machine: — · Group: G3
- Inputs: the M3.5 findings and their fixes
- Output: each finding's status
- Depends on: T-M3.5-4, T-M3.5-5, T-M3.5-6
- Done when: no M3.5 finding is open unless the Team Lead has deferred it. If there are none, this task closes at once.

**T-M3.5-8: Proceed decision for M4.10; accept M3.5**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Decision: F-0125
- Inputs: the T-M3.5-4 to T-M3.5-7 outputs
- Output: a decision record; M3.5 marked done
- Depends on: T-M3.5-4, T-M3.5-5, T-M3.5-6, T-M3.5-7
- Done when: the M3.5 acceptance criteria hold, and the decision is "proceed to M4.10" or "re-plan". On re-plan (risk R8), the Architect revises section 9, and I re-plan M4.10.

### M3 gate

**T-M3-1: Write the full-build proposal**
- Role: Team Lead · Size: M · Machine: — · Group: G6
- Inputs: the M3.1 to M3.5 outputs
- Output: the M3 gate proposal (the Team Lead's briefing document)
- Depends on: T-M3.1-8, T-M3.2-7, T-M3.4-5, T-M3.3-16, T-M3.5-8
- Done when: the proposal states the solver result, the split result and the M4 path. The path says with or without M4.6, which class, and whether M4.11 applies. The proposal also lists any customer-owned findings from M3.

**T-M3-2: Refine the M4 tasks**
- Role: Planner · Size: M · Machine: — · Group: G6
- Inputs: the M3 gate proposal, this file, any component specs that exist
- Output: `02-plan/tasks.md` v3, with a change summary at the top
- Depends on: T-M3-1
- Done when:
  - Every M4 task has full detail.
  - Only the path chosen at T-M3.3-16 is left: the chosen M4.6 path, or M4.11.
  - The timing windows are reconfirmed.

**T-M3-3: Present the M3 gate to Pete**
- Role: Customer Liaison · Size: S · Machine: — · Group: G6
- Inputs: the M3 gate proposal, the CALC-007 Conclusions
- Output: a gate record in `log/decisions.md`
- Depends on: T-M3-1
- Done when: Pete's answer is recorded. M4 starts only after it.

## 6. M4: build, verify and document (lighter detail; refined at T-M3-2)

Every M4 block runs the five-step cycle:

- **Step 1:** the Team Lead confirms the local goal.
- **Step 2:** the Architect writes the component spec in `01-spec/components/`.
- **Step 3:** someone prototypes the riskiest assumption, then the Team Lead decides whether to proceed.
- **Step 4:** build, tests, QA and a docs fragment.
- **Step 5:** each finder confirms its fixes.

General rules for M4:

- The Test Engineer writes tests from the component spec alongside the build, never after it.
- Docs fragments go to `docs/fragments/` in the workspace (confirmed in F-0110).
- Every M4 milestone depends on T-M3-3 (the M3 gate).
- Every task that writes to the repository depends on T-M4.1-5.
- Every M4 milestone after M4.1 except M4.10 depends on T-M4.10-14. All code changes from then on land in `toybwr/`, and model tests land in `toybwr/tests/`.

Generic step-5 task, in every block as T-M4.n-V: **Finder confirmations.**
- Role: the finder of each finding raised in that milestone · Machine: — or L
- Output: each finding closed by its finder
- Done when: no finding raised in the milestone is open, other than ones the Team Lead has deferred.

### M4.1: regression lock in the repository (lock only)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.1-1 | Confirm the local goal | Team Lead | milestones.md v2 M4.1 | note in the dispatch | goal and acceptance criteria restated | T-M3-3 | S | — |
| T-M4.1-2 | Component spec: lock and suite layout | Architect | SPEC-TECH-001 v3 7.3, 7.6, 10 | `01-spec/components/regression-lock-and-suite.md` | M4.1 file list fixed (section 5 table); test-file split of 10.1 and 10.2 and a per-file runtime budget for both sides set | T-M4.1-1 | S | — |
| T-M4.1-3 | Prototype: does the planned suite fit in 5 minutes on one core? | Test Engineer | the lock prototype, draft tests (workspace), the M3.5 split tests | `build/prototypes/suite-timing.md` | estimated suite time on one core, including the model suite in its own subprocess (10.4), with `pytest --durations` output | T-M4.1-2 | S | T (WT-a0) |
| T-M4.1-4 | Proceed decision | Team Lead | T-M4.1-3 | decision record | proceed, or tests re-scoped to the notebooks | T-M4.1-3 | S | — |
| T-M4.1-5 | Create the team branch (first repository write) | Release Manager | `repo:` main, B0 commit | team branch | branch exists from the B0 commit | T-M4.1-4 | S | — |
| T-M4.1-6 | Test plan | Test Engineer | SPEC-BEH-001 v3 (including B-12.x), SPEC-TECH-001 v3 10, component specs | `build/test-plan.md` | every B-item that has a test is mapped to a test file on the model side or the GA side | T-M4.1-2 | M | — |
| T-M4.1-7 | Move the M3 artefacts into the repository (lock only) | Test Engineer | `build/prototypes/regression/`, `adversarial/`; section 5 table | `repo:tests/make_bwr_regression_baseline.py` (`--out` default `toybwr/tests/data/`), `tests/make_bwr_adversarial_set.py`, `tests/test_bwr_toy_regression.py`, `toybwr/tests/data/bwr_toy_regression_baseline_v0.npz` and `.json`, `toybwr/tests/data/bwr_toy_adversarial_set.npz` | committed on the team branch; B0 and the set byte-identical to the workspace copies; the lock uses the CALC-003 tolerances; nothing under `toybwr/` except `toybwr/tests/data/`; no product code changed. The new model test files are **not** written here (they are T-M4.10-6) | T-M4.1-5 | M | L |
| T-M4.1-8 | Run the full suite on unchanged product code | Test Engineer | team branch | test results entry | all tests pass; total ≤ 5 minutes on one core (target 3) | T-M4.1-7 | S | T (WT-a) |
| T-M4.1-9 | QA review of the lock | QA Reviewer | T-M4.1-7 files, SPEC-TECH-001 v3 7 | review | lock matches 7.3 and 7.4; generator unchanged from M3.1 apart from the `--out` default | T-M4.1-7 | M | L |
| T-M4.1-10 | Docs fragment: confirming the model is healthy (UC-004, lock part) | Technical Writer | B-5.1 to B-5.7 | `docs/fragments/M4.1-health-check.md` | running the suite and reading the lock messages are explained; the model-side commands follow in T-M4.10-12 | T-M4.1-2 | S | — |
| T-M4.1-V | Finder confirmations | finders | M4.1 findings | finding status | generic | T-M4.1-9 | S | — |
| T-M4.1-12 | Accept M4.1 | Team Lead | all of the above | milestone done | M4.1 acceptance criteria hold | T-M4.1-8, T-M4.1-9, T-M4.1-V | S | — |

### M4.10: the model in its own package (new; right after M4.1, before M4.2 to M4.6)

The split gets no version of its own. It is the first product change inside 1.0.0 (SPEC-TECH-001 5.6) and must be bit-identical against B0.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.10-1 | Confirm the local goal | Team Lead | milestones.md v2 M4.10, T-M3.5-8 record | note | restated | T-M4.1-12, T-M3.5-8 | S | — | |
| T-M4.10-2 | Component spec: package split and adapter | Architect | SPEC-TECH-001 v3 2.1, 9, 10; M3.5 outputs and findings; `log/decisions.md` | `01-spec/components/package-split.md` | file list, adapter contents, test list and Pete's F-0125 and F-0126 answers placed | T-M4.10-1, T-M2-2 | S | — | F-0125, F-0126 |
| T-M4.10-3 | Prototype: the M3.5 `split.patch` applies to the team branch and repeats M3.5's bit-identity | Engineer | `build/prototypes/split/split.patch`, a workspace export of the team branch | note in `build/prototypes/split/` | patch applies cleanly; B0 cases bit-identical in the export | T-M4.10-2 | S | L | |
| T-M4.10-4 | Proceed decision | Team Lead | T-M4.10-3 | record | proceed | T-M4.10-3 | S | — | |
| T-M4.10-5 | Build: `toybwr/__init__.py`, `model.py`, `cli.py`, `__main__.py`, `toybwr/data/`; adapter `ssga/bwr_toy.py`; `ssga/data/` kept as copies | Engineer | component spec | team branch commits | GA-side lock passes against B0 **bit-identically** (`np.array_equal`); the three existing test files pass unchanged; no `ssga` import under `toybwr/` | T-M4.10-4 | L | L | F-0125, F-0126 |
| T-M4.10-6 | Model-side tests: `toybwr/tests/__init__.py`, `conftest.py`, `test_physics.py` and `test_cycle.py` (today's behaviour; v1's planned `tests/test_bwr_toy_physics.py` and `_cycle.py`), `test_data_files.py` (labels part), `test_regression.py`, `test_isolation.py`, `test_cli.py` | Test Engineer | SPEC-TECH-001 v3 7.3, 9.8, 10.1; M3.5 tests | `repo:toybwr/tests/` | written from the spec alongside T-M4.10-5; `python -m pytest toybwr/tests` passes with `ssga` blocked; each file imports only `toybwr` | T-M4.10-2 | L | L | F-0125 |
| T-M4.10-7 | GA-side tests: `tests/test_bwr_toy_adapter.py`, `tests/test_bwr_toy_data_copies.py`, `tests/test_toybwr_suite.py` | Test Engineer | SPEC-TECH-001 v3 9.2 to 9.7, 10.2 | `repo:tests/` | every 9.4 row, the completeness list, the `model()` rule, CLI equivalence and the F-0126 warning rule tested; all pass | T-M4.10-2 | M | L | F-0125, F-0126 |
| T-M4.10-8 | Bit-identity review against B0 | Test Engineer | team branch, B0 | test results entry | every B0 case bit-identical through both names and both data folders; both CLIs byte-identical to the B0 text (10.3, 9.9) | T-M4.10-5 | S | L | |
| T-M4.10-9 | Callers on the team branch | Test Engineer | workspace export of the team branch; `build/prototypes/cpga/` (re-exported if the CPGA branch moved) | test results entry | as T-M3.5-5: three existing test files, RBB pool workers (default and `spawn`), RRG two seeds two workers, the CPGA branch's calls, the pickle round trips | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | L | |
| T-M4.10-10 | Full suite on the split | Test Engineer | team branch | test results entry | `python -m pytest tests` passes in ≤ 5 minutes on one core, model suite included; `python -m pytest toybwr/tests` passes alone | T-M4.10-6, T-M4.10-7, T-M4.10-8 | S | T (WT-s) | F-0125 |
| T-M4.10-11 | QA code review | QA Reviewer | commits, tests, component spec | review | code moved without change; adapter matches 9.3 and its "must not" list; tests match the spec | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | L | |
| T-M4.10-12 | Docs fragment: the `toybwr` package and the GA's way in | Technical Writer | component spec, SPEC-TECH-001 v3 9.5, 12 | `docs/fragments/M4.10-package.md` | covers `import toybwr`, `python -m toybwr`, `python -m pytest toybwr/tests`, the data folders, the "From GA code" part (rebinding rule included) and the README rows of 12 | T-M4.10-2 | S | — | F-0125, F-0126 |
| T-M4.10-V | Finder confirmations | finders | M4.10 findings | status | generic | T-M4.10-11 | S | — | |
| T-M4.10-14 | Accept M4.10 | Team Lead | all | done | M4.10 acceptance criteria hold | T-M4.10-8, T-M4.10-9, T-M4.10-10, T-M4.10-11, T-M4.10-V | S | — | |

### M4.2: diffusion verification complete (needs M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.2-1 | Confirm the local goal | Team Lead | milestones.md M4.2 | note | restated | T-M4.10-14 | S | — |
| T-M4.2-2 | Component spec: verification suite and sparse reference solver | Architect | SPEC-TECH-001 v3 6, 10.1 | `01-spec/components/diffusion-verification.md` | fast/slow split and the m limits set | T-M4.2-1 | S | — |
| T-M4.2-3 | Prototype: the independent sparse solver agrees with the code at m = 4, and m = 8 dense fits in memory | Test Engineer | CALC-006 v1 | `build/prototypes/sparse-ref/` and a note | agreement ≤ 1e-9 in k at m = 4; m = 8 run time and memory recorded | T-M4.2-2 | M | H |
| T-M4.2-4 | Proceed decision | Team Lead | T-M4.2-3 | record | proceed or re-scope | T-M4.2-3 | S | — |
| T-M4.2-5 | Complete CALC-006: V-01 to V-15, importing only `toybwr` | Test Engineer | CALC-001, CALC-006 v1, team branch | `build/calcs/CALC-006-diffusion-verification.ipynb` (v2) | 2.2 holds; every V-item meets its 6.4 rule; V-05 judged (needs T-M2.6-7); the 6.7 coarse-mesh error numbers stated | T-M4.2-4, T-M2.6-7 | L | H |
| T-M4.2-6 | V-13(b) on the seam `toybwr.ToyBWR._solve`, with the version's method | Test Engineer | CALC-006 v2, seam from M4.4 | CALC-006 (v3) | V-13(b) passes, hot and cold, with and without warm starts | T-M4.2-5, T-M4.4-5 | S | H |
| T-M4.2-7 | Fast subset (m ≤ 4) and the fast seam V-13 on a subset of the adversarial set, in pytest | Test Engineer | CALC-006, SPEC-TECH-001 v3 10.1 | `repo:toybwr/tests/test_physics.py` (extended) | fast subset passes with `ssga` blocked; the suite stays within its budget | T-M4.2-5, T-M4.2-6 | M | L |
| T-M4.2-8 | QA rerun of CALC-006 | QA Reviewer | CALC-006 v3 | rerun record | verdicts and numbers reproduce | T-M4.2-6 | M | H |
| T-M4.2-9 | Docs fragment: coarse-mesh error in plain numbers (B-8.1) | Technical Writer | CALC-006 6.7 numbers | `docs/fragments/M4.2-coarse-mesh-error.md` | numbers match CALC-006 | T-M4.2-5 | S | — |
| T-M4.2-V | Finder confirmations | finders | M4.2 findings | status | generic | T-M4.2-8 | S | — |
| T-M4.2-11 | Accept M4.2 | Team Lead | all | done | criteria hold | T-M4.2-7, T-M4.2-8, T-M4.2-V | S | — |

### M4.3: clear errors within the time budget

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.3-1 | Confirm the local goal | Team Lead | milestones.md M4.3 | note | restated | T-M4.10-14 | S | — | |
| T-M4.3-2 | Component spec: checks module `toybwr/checks.py` | Architect | SPEC-TECH-001 v3 4, 3.1 (`core_data_path`), 9.3 | `01-spec/components/input-checks.md` | every rule of section 4 placed; the 1D rule is per Pete | T-M4.3-1, T-M2-2 | S | — | F-0022 |
| T-M4.3-3 | Prototype: the checks alone cost ≤ 2% (risk R5) | Engineer | prototype checks, SPEC-TECH-001 v3 11.1, 11.2 | `build/calcs/CALC-004-timing-overhead.ipynb` (v1, checks-alone section) | 2.2 holds; checks alone ≤ 2% at P = 75 and 100 on each core | T-M4.3-2 | M | T (WT-b) | |
| T-M4.3-4 | Proceed decision | Team Lead | CALC-004 v1 | record | proceed, or the Architect moves checks out of the hot path | T-M4.3-3 | S | — | |
| T-M4.3-5 | Build: `toybwr/checks.py` with `ToyBWRInputError`, entry-point checks, CLI checks (4.4), `core_data_path` (B-4.2), "no input checks" docstrings (4.5); adapter re-export of `ToyBWRInputError` | Engineer | component spec | team branch commits | lock passes against B0; no public signature changes; isolation test passes | T-M4.3-4 | L | L | F-0022 |
| T-M4.3-6 | Error tests: every rule with its message; shipped files pass every load rule; `label` test; 4.7 caller inputs accepted; adapter row for `ToyBWRInputError` | Test Engineer | SPEC-TECH-001 v3 4, 9.4, component spec | `repo:toybwr/tests/test_errors.py`, `toybwr/tests/test_data_files.py` (load-rule part), `tests/test_bwr_toy_adapter.py` (row) | written from the spec before T-M4.3-5 ends; all pass on the build | T-M4.3-2 | L | L | F-0022 |
| T-M4.3-7 | CALC-004: hardened vs main, same solve method, at the 11.2 entry points (`evaluate_patterns` grid; one-cycle `evaluate_population` through the adapter) | Engineer | CALC-004 v1, team branch, v0 export | CALC-004 (v2) | 2.2 holds; hardened ≤ 1.10 × main at P = 75 and 100 on each core, and for the P = 75 `evaluate_population` run; a ratio above 1.10 is rerun once before it counts as a fail | T-M4.3-5 | M | T (WT-c) | |
| T-M4.3-8 | QA code review | QA Reviewer | T-M4.3-5 commits, tests | review | messages follow 4.1; no check is on the hot path | T-M4.3-5, T-M4.3-6 | M | L | |
| T-M4.3-9 | Docs fragment: errors and how to handle them (B-3.6, B-3.7, B-9.x) | Technical Writer | component spec | `docs/fragments/M4.3-errors.md` | every message family has an example | T-M4.3-2 | S | — | F-0022 |
| T-M4.3-V | Finder confirmations | finders | M4.3 findings | status | generic | T-M4.3-8 | S | — | |
| T-M4.3-11 | Accept M4.3 | Team Lead | all | done | criteria hold, including the lock and CALC-004 | T-M4.3-7, T-M4.3-8, T-M4.3-V | S | — | |

### M4.4: version stamp, solver seam and diagnostics in `toybwr`; release 1.0.0 (no alias)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.4-1 | Confirm the local goal | Team Lead | milestones.md M4.4 | note | restated | T-M4.10-14 | S | — | |
| T-M4.4-2 | Component spec: stamp, seam, diagnostics | Architect | SPEC-TECH-001 v3 2.4, 5, 9.2 (hash part of the guard) | `01-spec/components/version-stamp-seam-diagnostics.md` | names and places per 5.2; seam contract; diagnostic keys per Pete | T-M4.4-1, T-M2-2 | M | — | F-0023 |
| T-M4.4-3 | Prototype: a seam with its own copy of the arithmetic and per-row cap flags is bit-identical | Engineer | the M3.3 seam prototype, ported to `toybwr.model` | note in `build/prototypes/solver/` | lock passes bit-identically with cap reporting on | T-M4.4-2 | S | L | F-0023 |
| T-M4.4-4 | Proceed decision | Team Lead | T-M4.4-3 | record | proceed | T-M4.4-3 | S | — | |
| T-M4.4-5 | Build: `toybwr/version.py` (`MODEL_VERSION`, `RELEASED_DATA_SHA256`, `data_sha256`), `__version__`; `ToyBWR.version`, `data_sha256`, `data_is_released`, `data_path`; `model_version` (+modified); `--version` and the stderr line in `toybwr.cli`; `_solve` "cheb-v0" at every call site; diagnostic keys; adapter re-exports | Engineer | component spec | team branch commits | lock passes against B0; no existing key changes; isolation test passes | T-M4.4-4 | L | L | F-0023 |
| T-M4.4-6 | Tests: `toybwr/tests/test_version.py`; adapter rows for the version objects; data-copy guard gains the hash check; seam fast V-13; diagnostics | Test Engineer | SPEC-TECH-001 v3 5, 9.2, 9.4, 10 | `repo:toybwr/tests/`, `repo:tests/` | written from the spec alongside T-M4.4-5; all pass | T-M4.4-2 | M | L | F-0023 |
| T-M4.4-7 | QA code review | QA Reviewer | commits, tests | review | matches the component spec | T-M4.4-5, T-M4.4-6 | M | L | |
| T-M4.4-8 | CALC-004 rerun including the diagnostics | Engineer | CALC-004 v2 | CALC-004 (v3) | still ≤ 1.10 × main at the 11.2 judged points; diagnostics cost stated | T-M4.4-5, T-M4.3-7 | S | T (WT-d) | F-0023 |
| T-M4.4-9 | Tag 1.0.0 on the team branch | Release Manager | T-M4.4-7, T-M4.4-8 | tag `1.0.0` | lock passes (both readers); suite passes | T-M4.4-7, T-M4.4-8, T-M4.3-11 | S | L | |
| T-M4.4-10 | Docs fragment: version identifier and diagnostics | Technical Writer | component spec | `docs/fragments/M4.4-version.md` | B-3.4, B-3.5, B-5.3 to B-5.8 and B-6.5 covered, through both names | T-M4.4-2 | S | — | F-0023 |
| T-M4.4-V | Finder confirmations | finders | M4.4 findings | status | generic | T-M4.4-7 | S | — | |
| T-M4.4-12 | Accept M4.4 | Team Lead | all | done | criteria hold | T-M4.4-9, T-M4.4-V | S | — | |

Note: the 1.0.0 tag waits for M4.3 (T-M4.3-11), because 1.0.0 includes the split and the checks (SPEC-TECH-001 5.6 step 1).

### M4.5: hot worth as model version 2.0.0 (needs M4.4 and M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.5-1 | Confirm the local goal | Team Lead | milestones.md M4.5 | note | restated | T-M4.4-12, T-M2.6-7 | S | — |
| T-M4.5-2 | Component spec: the 2.0.0 change set | Architect | SPEC-TECH-001 v3 5.6 step 2, 7.6, 7.7, 9.2 | `01-spec/components/hot-worth-2.0.0.md` | exactly the listed changes, in both data folders; nothing else | T-M4.5-1 | S | — |
| T-M4.5-3 | Prototype: the existing tests pass on 0.22 | Test Engineer | workspace export of the team branch with 0.22 | note | TB and TR pass unchanged, or a finding is raised | T-M4.5-2 | S | L |
| T-M4.5-4 | Proceed decision | Team Lead | T-M4.5-3 | record | proceed | T-M4.5-3 | S | — |
| T-M4.5-5 | Build: 0.16 → 0.22 in the three files of `toybwr/data/` and their copies in `ssga/data/` (same commit), `RELEASED_DATA_SHA256`, `MODEL_VERSION` 2.0.0 | Engineer | component spec | version branch | only those changes in the diff; data-copy guard passes | T-M4.5-4 | S | L |
| T-M4.5-6 | B1 baseline with the unchanged generator; both lock readers now target B1; baseline-metadata test | Test Engineer | generator, T-M4.5-5 | `repo:toybwr/tests/data/bwr_toy_regression_baseline_v2.npz` and `.json` | metadata cites decision #3; B0 kept | T-M4.5-5 | S | L |
| T-M4.5-7 | CALC-009 before/after report (7.7), last 1.x vs 2.0.0 in two worktrees | Engineer | SPEC-TECH-001 v3 7.7 | `build/calcs/CALC-009-before-after-hot-worth.ipynb` | 2.2 holds; sections 1 to 7 of 7.7 present | T-M4.5-5 | L | H |
| T-M4.5-8 | Independent check of CALC-009 | Test Engineer | CALC-009 | check record | the reference-loading table and a sample of differences recomputed independently and matching | T-M4.5-7 | M | H |
| T-M4.5-9 | QA rerun of CALC-009 | QA Reviewer | CALC-009 | rerun record | reproduces | T-M4.5-7 | M | H |
| T-M4.5-10 | One-page summary and check-in with Pete | Customer Liaison | CALC-009, `checkins.md` | summary; Pete's answer in `log/decisions.md` | Pete has seen it before merge | T-M4.5-8, T-M4.5-9 | S | — |
| T-M4.5-11 | Tell the GA developers and the CPGA thread before merge (B-8.9) | Customer Liaison | version identifier, summary | notice | sent before T-M4.5-12 | T-M4.5-10 | S | — |
| T-M4.5-12 | Merge into the team branch and tag 2.0.0 | Release Manager | all above | tag `2.0.0` | lock passes against B1 (both readers); suite passes | T-M4.5-11, T-M4.5-6 | S | L |
| T-M4.5-13 | Docs fragment: hot worth rationale (AC-14 item 1); manual numbers for 2.0.0 | Technical Writer | CALC-005, CALC-009, SPEC-TECH-001 v3 12 | `docs/fragments/M4.5-hot-worth.md` | numbers match CALC-005 and CALC-009 | T-M4.5-7 | M | — |
| T-M4.5-V | Finder confirmations | finders | M4.5 findings | status | generic | T-M4.5-9 | S | — |
| T-M4.5-15 | Accept M4.5 | Team Lead | all | done | criteria hold | T-M4.5-12, T-M4.5-V | S | — |

### M4.6: the selected solve method (only if T-M3.3-16 selects one)

Decision: F-0021. If Pete chose option B, per-row stopping rides with a class S version here. If he chose B and no class S method is selected, M4.11 holds the change instead.

- **Class N path:** lands as 1.x, a MINOR version, with no Pete check-in. It plugs in behind `toybwr.ToyBWR._solve`, so it starts after T-M4.4-12 (F-0113).
- **Class S path:** lands as 3.0.0 after M4.5.

The method lives in `toybwr/model.py`, or in `toybwr/_solvers.py` beyond about 100 lines (2.4).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.6-1 | Confirm the local goal and the path (N or S) | Team Lead | T-M3.3-16 | note | path stated | T-M4.4-12 (N) or T-M4.5-15 (S) | S | — |
| T-M4.6-2 | Component spec: the method behind `_solve` | Architect | CALC-007, SPEC-TECH-001 v3 2.4, 7.5 | `01-spec/components/solver-change.md` | method, parameters and module set | T-M4.6-1 | M | — |
| T-M4.6-3 | Prototype: the port into `toybwr` reproduces the CALC-007 prototype's outputs | Engineer | the prototype method | note | bit-identical to the prototype's saved outputs on the regression cases | T-M4.6-2 | S | L |
| T-M4.6-4 | Proceed decision | Team Lead | T-M4.6-3 | record | proceed | T-M4.6-3 | S | — |
| T-M4.6-5 | Build the method behind `_solve` (plus per-row stopping if F-0021 B and class S) | Engineer | component spec | version branch | existing tests pass; v0 method kept by name; isolation test passes | T-M4.6-4 | L | L |
| T-M4.6-6 | Class check, V-13 on the adversarial set, V-14 rerun | Test Engineer | `class_check.py`, CALC-006 | CALC-006 (new version) | class confirmed; V-13 passes; V-14 no worse than the replaced version | T-M4.6-5 | M | H |
| T-M4.6-7 | Re-time the final speed-up under 11.1 (class N: CALC-007 new version; class S: CALC-010 section 6) | Engineer | timing worker, instrumenting `toybwr.ToyBWR._solve` | notebook section | headline and grid speed-ups restated, rule 8 applied | T-M4.6-5 | M | T (WT-e) |
| T-M4.6-8 | Class N: 7.3 comparison and, if needed, a 7.3(b) rebaseline with the Team Lead's approval; class S: B2 baseline | Test Engineer | generator | `repo:toybwr/tests/data/` (`_v3` for class S) | per 7.3 or 7.6 | T-M4.6-6 | S | L |
| T-M4.6-9 | Class S only: CALC-010 before/after report | Engineer | SPEC-TECH-001 v3 7.7 | `build/calcs/CALC-010-before-after-solver.ipynb` | 2.2 holds; 7.7 sections 1 to 7 present | T-M4.6-7 | L | H |
| T-M4.6-10 | Class S only: independent check of CALC-010 | Test Engineer | CALC-010 | check record | matches | T-M4.6-9 | M | H |
| T-M4.6-11 | Class S: QA rerun of CALC-010, including timing; class N: QA rerun of the CALC-007 re-time | QA Reviewer | CALC-010 or CALC-007 | rerun record | reproduces | T-M4.6-9 or T-M4.6-7 | M | T (WT-f) |
| T-M4.6-12 | Class S only: one-page summary and check-in with Pete | Customer Liaison | CALC-010 | summary; answer recorded | before merge | T-M4.6-10, T-M4.6-11 | S | — |
| T-M4.6-13 | Class S only: tell the GA developers and the CPGA thread | Customer Liaison | summary | notice | before merge | T-M4.6-12 | S | — |
| T-M4.6-14 | Merge and tag (1.x or 3.0.0) | Release Manager | all above | tag | lock passes against the version's baseline (both readers) | T-M4.6-8, T-M4.6-11, T-M4.6-13 (S) | S | L |
| T-M4.6-15 | Docs fragment: solver rationale (AC-14 item 2) and the method's name (B-7.4) | Technical Writer | CALC-007, CALC-010 | `docs/fragments/M4.6-solver.md` | numbers match the notebooks | T-M4.6-7 | M | — |
| T-M4.6-V | Finder confirmations | finders | M4.6 findings | status | generic | T-M4.6-11 | S | — |
| T-M4.6-17 | Accept M4.6 | Team Lead | all | done | criteria hold | T-M4.6-14, T-M4.6-V | S | — |

### M4.11: per-loading convergence as its own MAJOR version (conditional; F-0021) (new)

**Decision: F-0021.** This block runs only if Pete picks F-0021 option B **and** T-M3.3-16 selects no class S method (F-0113 item 1; SPEC-TECH-001 5.6, 7.6). It lands after M4.5 as 3.0.0, with baseline `_v3`. It is judged by the class S limits of 7.5. If the condition does not hold, every task here is marked not needed at T-M3.3-16.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.11-1 | Confirm the local goal and that M4.11 applies | Team Lead | T-M3.3-16 record, `log/decisions.md` | note | condition confirmed | T-M4.5-15, T-M3.3-16, T-M2-1 | S | — |
| T-M4.11-2 | Component spec: per-row stopping inside `toybwr.ToyBWR._solve` for the version's method | Architect | SPEC-TECH-001 v3 2.4, 5.6, 6.9, 7.5, 7.6 | `01-spec/components/per-loading-convergence.md` | stopping rule, version 3.0.0 and the judging limits set | T-M4.11-1 | S | — |
| T-M4.11-3 | Prototype: port the M3.3 per-row-stopping variant (T-M3.3-7) and run the class S check on the regression cases and the adversarial set | Engineer | `build/prototypes/solver/`, `class_check.py` | note in `build/prototypes/solver/` | within class S; no cap hits; V-14 at round-off level | T-M4.11-2 | M | H |
| T-M4.11-4 | Proceed decision | Team Lead | T-M4.11-3 | record | proceed, or back to Pete with the evidence | T-M4.11-3 | S | — |
| T-M4.11-5 | Build per-row stopping; `MODEL_VERSION` 3.0.0 | Engineer | component spec | version branch | existing tests pass; isolation test passes | T-M4.11-4 | M | L |
| T-M4.11-6 | Class S check, V-13 on the adversarial set, V-14 rerun | Test Engineer | `class_check.py`, CALC-006 | CALC-006 (new version) | class S confirmed; V-13 passes; V-14 shows differences at round-off level only (6.9) | T-M4.11-5 | M | H |
| T-M4.11-7 | B2 baseline | Test Engineer | generator | `repo:toybwr/tests/data/bwr_toy_regression_baseline_v3.npz` and `.json` | metadata cites the F-0021 decision; B0 and B1 kept | T-M4.11-6 | S | L |
| T-M4.11-8 | Before/after report (7.7), 2.0.0 vs 3.0.0 in two worktrees | Engineer | SPEC-TECH-001 v3 7.7 | by default `build/calcs/CALC-010-before-after-solver.ipynb` (F-0133) | 2.2 holds; 7.7 sections 1 to 5 and 7 present; section 6 filled from T-M4.11-9 | T-M4.11-5 | L | H |
| T-M4.11-9 | Time 3.0.0 against 2.0.0 under 11.1 (7.7 section 6) | Engineer | timing worker | report section 6 | headline and grid ratios stated, rule 8 applied | T-M4.11-8 | M | T (WT-m) |
| T-M4.11-10 | Independent check of the report | Test Engineer | report | check record | matches | T-M4.11-9 | M | H |
| T-M4.11-11 | QA rerun of the report, including timing | QA Reviewer | report | rerun record | reproduces | T-M4.11-9 | M | T (WT-n) |
| T-M4.11-12 | One-page summary and check-in with Pete | Customer Liaison | report, `checkins.md` | summary; answer recorded | before merge | T-M4.11-10, T-M4.11-11 | S | — |
| T-M4.11-13 | Tell the GA developers and the CPGA thread (B-8.9) | Customer Liaison | summary | notice | before merge | T-M4.11-12 | S | — |
| T-M4.11-14 | Merge and tag 3.0.0 | Release Manager | all above | tag `3.0.0` | lock passes against B2 (both readers); suite passes | T-M4.11-7, T-M4.11-13 | S | L |
| T-M4.11-15 | Docs fragment: per-loading convergence and batch independence (B-1.9, B-8.5) | Technical Writer | component spec, report | `docs/fragments/M4.11-per-loading-convergence.md` | numbers match the report | T-M4.11-8 | S | — |
| T-M4.11-V | Finder confirmations | finders | M4.11 findings | status | generic | T-M4.11-11 | S | — |
| T-M4.11-17 | Accept M4.11 | Team Lead | all | done | criteria hold | T-M4.11-14, T-M4.11-V | S | — |

### M4.7: inputs traced to sources; research rationale in the manual

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.7-1 | Confirm the local goal | Team Lead | milestones.md M4.7 | note | restated | T-M3-3 | S | — |
| T-M4.7-2 | Component spec: provenance table, appendices and data `about` fields | Architect | SPEC-TECH-001 v3 8, 12; `research/literature-review.md` section 9 | `01-spec/components/provenance-and-rationale-docs.md` | structure set | T-M4.7-1 | S | — |
| T-M4.7-3 | Prototype: every B-7.1 input has a source or the plain words "assumed, no published source found" | Technical Writer, with the Researcher | `research/literature-review.md`, `research/literature-addendum-01.md`, `research/benchmarks.md` | draft provenance table | no blank row | T-M4.7-2 | S | — |
| T-M4.7-4 | Proceed decision | Team Lead | draft | record | proceed | T-M4.7-3 | S | — |
| T-M4.7-5 | Write the provenance table (B-7.1 to B-7.3), AC-12 appendix (F-0002), AC-13 CPR note (F-0001, F-0005, CALC-005), AC-14 rationale (hot worth; solver choice once M3.3 and M4.6 or M4.11 are final; CPR), CMFD wording (F-0003) | Technical Writer | sources above, `reviews/QA-CIT-002.md`, `reviews/QA-CIT-003.md`, CALC-005, CALC-007 | manual sections and appendices on the team branch | every number matches its notebook | T-M4.7-4; solver part T-M4.6-17, T-M4.11-17 or T-M3.3-16 | L | — |
| T-M4.7-6 | Data `about` fields | Engineer (from the Writer's text) | T-M4.7-5 | data files in `toybwr/data/` and their copies in `ssga/data/` (same commit) | data hashes unchanged (`about` is excluded); data-copy guard and lock pass | T-M4.7-5, T-M4.10-14 | S | L |
| T-M4.7-7 | Technical accuracy review | Researcher | T-M4.7-5 | review | no claim beyond its source | T-M4.7-5 | M | — |
| T-M4.7-8 | Citation check of every citation in the docs | QA Reviewer | T-M4.7-5 | QA citation record | every citation checked | T-M4.7-7 | M | — |
| T-M4.7-V | Finder confirmations: F-0001, F-0002, F-0003, F-0005 (Researcher) and new findings | Researcher; finders | findings | status | closed by their finders | T-M4.7-8 | S | — |
| T-M4.7-10 | Accept M4.7 | Team Lead | all | done | criteria hold | T-M4.7-6, T-M4.7-V | S | — |

### M4.8: user guide, manual update and glossary appendix

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.8-1 | Confirm the local goal | Team Lead | milestones.md M4.8 | note | restated | T-M3-3 | S | — | |
| T-M4.8-2 | Component spec: user guide, manual and README structure | Architect | SPEC-BEH-001 v3 14, 17; SPEC-TECH-001 v3 3, 9.5, 12, 13 | `01-spec/components/user-guide-and-manual.md` | outline set, including the "From GA code" part and the README rows | T-M4.8-1, T-M2-2 | S | — | F-0126 |
| T-M4.8-3 | Prototype: the UC-001 section's code examples run as written | Technical Writer (draft); Test Engineer (runs them) | draft section | note | every snippet runs on the team branch, through `toybwr` and through `ssga.bwr_toy` where shown | T-M4.8-2, T-M4.4-12 | S | L | F-0021, F-0022, F-0023 |
| T-M4.8-4 | Proceed decision | Team Lead | T-M4.8-3 | record | proceed | T-M4.8-3 | S | — | |
| T-M4.8-5 | User guide (UC-001 to UC-006, units for every result key, "From GA code"), manual describing `toybwr` and GA-agnostic, README rows and Quick Start, use-case appendices, Tables 6 and 7 as `toybwr` names (F-0024), glossary appendix (SPEC-TECH-001 13, RES-LIT entries, this plan's terms), in Pete's voice | Technical Writer | fragments of M4.1 to M4.7, M4.10, M4.11 | docs on the team branch; `docs/glossary.md` | every result key has its unit; Tables 6 and 7 match 3.1 and 3.4; the manual does not name `ssga` | T-M4.8-4 | L | — | F-0126 |
| T-M4.8-6 | F-0024 docstring parts; `toybwr/model.py` docstring without the harness paragraph, which moves to the adapter (12) | Engineer | `findings/F-0024.md` | code docstrings | lock passes (PATCH) | T-M4.8-4, T-M4.10-14 | S | L | |
| T-M4.8-7 | Final numbers in the manual (B-11.2) | Technical Writer | final version (M4.6, M4.11 or M4.5) | manual | every quoted number is that of the final version | T-M4.6-17, T-M4.11-17 or T-M4.5-15 | S | — | |
| T-M4.8-8 | QA review: docs against code | QA Reviewer | docs, team branch | review | names, keys, defaults and numbers match | T-M4.8-5, T-M4.8-7 | M | L | |
| T-M4.8-V | Finder confirmations: F-0024 (Architect) and new findings | Architect; finders | findings | status | closed | T-M4.8-8 | S | — | |
| T-M4.8-10 | Accept M4.8 | Team Lead | all | done | criteria hold | T-M4.8-V | S | — | |

### M4.9: integration (last M4 work)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.9-1 | Confirm the local goal | Team Lead | milestones.md M4.9 | note | restated | T-M4.1-12 to T-M4.8-10, T-M4.10-14, T-M4.11-17 if it applies | S | — | |
| T-M4.9-2 | Component spec: integration test set | Architect | SPEC-TECH-001 v3 3.10 to 3.12, 9, 10.2; `log/external/cpga-interface-usage.md` | `01-spec/components/integration.md` | test set fixed | T-M4.9-1 | S | — | |
| T-M4.9-3 | Prototype: the CPGA usage of EXT-CPGA-001 as a shim test, and the CPGA branch's real calls from a fresh export | Test Engineer | `log/external/cpga-interface-usage.md`; `build/prototypes/cpga/` re-exported from `origin/claude/project-thread-iijlec` (commit recorded); workspace export of the final team branch | shim test draft; note | both run on the final version | T-M4.9-2 | S | L | |
| T-M4.9-4 | Integration tests through `ssga.bwr_toy`: reference GA, `benchmarks/` scripts, `tests/test_ssga.py`, CPGA shim (in the repository); CPGA branch calls (workspace export) | Engineer | component spec | `repo:tests/` integration tests; run note for the CPGA branch calls | all run unchanged on the final version; under F-0126 B, the warnings are listed | T-M4.9-3 | M | L | F-0126 |
| T-M4.9-5 | Full suite on the final version: both lock readers against the final baseline; `toybwr` tests with `ssga` not importable; import-isolation test | Test Engineer | team branch | test results | passes in ≤ 5 minutes on one core | T-M4.9-4 | S | T (WT-g) | |
| T-M4.9-6 | CALC-004 rerun on the final version | Engineer | CALC-004 | CALC-004 (final) | ≤ 1.10 × main at the 11.2 judged points | T-M4.9-4 | S | T (WT-h) | |
| T-M4.9-7 | QA review of integration | QA Reviewer | above | review | criteria met | T-M4.9-5, T-M4.9-6 | S | — | |
| T-M4.9-8 | Branch ready for the pull request | Release Manager | team branch | ready state | clean history; tags present | T-M4.9-7 | S | — | |
| T-M4.9-V | Finder confirmations | finders | M4.9 findings | status | generic | T-M4.9-7 | S | — | |
| T-M4.9-10 | Accept M4.9 and hold the M4→M5 gate | Team Lead | all | gate record | M4 criteria hold; general docs exist | T-M4.9-8, T-M4.9-V | S | — | |

## 7. Finder confirmations for open team findings

Finders and statuses are from the Team Lead's answer to F-0110 and from SPEC-TECH-001 v3 section 14.

| Finding | Status today | Finder | Confirmation task |
|---|---|---|---|
| F-0001, F-0005 | in progress (docs part in M4.7) | Researcher | T-M4.7-V |
| F-0002, F-0003 | queued for the Writer (M4.7) | Researcher | T-M4.7-V |
| F-0024 | queued for the Writer (M4.8) | Architect | T-M4.8-V |
| F-0020 | awaiting confirmation | Architect | T-M2.6-4 |
| F-0040 | in progress (Test Engineer) | Researcher | T-M2.6-3 |
| F-0082 | in progress (Test Engineer) | Architect | T-M3.4-3 |
| F-0060, F-0120 | fixed-pending-confirmation (spec v3) | Engineer | T-M2.7-2 |
| F-0112 | fixed-pending-confirmation (spec v3) | Planner | T-M2.7-3 (done: closed) |
| F-0110, F-0111, F-0113 | fixed-pending-confirmation (D-0007) | Planner | T-M2.3-6 (done: closed) |
| F-0127 | open (spec v3) | Architect | T-M3.3-18 |
| F-0128 | open (spec v3) | Architect | T-M2.7-5, after the Team Lead's call at T-M2.7-4 |
| F-0132 | open (this plan) | Planner | confirmed in the next plan version after the Architect's fix |
| F-0133, F-0134 | open (this plan) | Planner | confirmed in the next plan version after the Team Lead's answer |
| F-0021, F-0022, F-0023, F-0080 (customer) | escalated to Pete | Architect | T-M2-2 |
| F-0125, F-0126 (customer) | escalated to Pete | Team Lead | T-M2-4 |

Closed, so no task: F-0004, F-0006 to F-0012, F-0025, F-0041, F-0050 to F-0054, F-0061, F-0081.

## 8. M5 to M7 (outline)

| ID | Task | Role | Output | Done when | Depends on | Mark |
|---|---|---|---|---|---|---|
| T-M5-1 | Walk UC-001 to UC-006 from the docs alone | Beta Tester | beta report and findings | every use case walked | T-M4.9-10 | L |
| T-M5-2 | Test results | Test Engineer | test-results document | every test-plan item has a result | T-M4.9-10 | L |
| T-M5-3 | QA review of code, tests and notebooks; reruns of CALC-006, CALC-008, CALC-009 | QA Reviewer | review and rerun records | reproduces | T-M4.9-10 | H |
| T-M5-4 | QA reruns of CALC-007 and CALC-010 (their timing parts), and of the M4.11 report if it exists | QA Reviewer | rerun records | reproduces | T-M5-3 | T (one window each) |
| T-M5-5 | Fix the M5 findings | Engineer, Technical Writer, Test Engineer | fixes | each fixed | T-M5-1 to T-M5-4 | L |
| T-M5-6 | Finder confirmations for every M5 finding | finders | finding status | all closed | T-M5-5 | — |
| T-M5-7 | M5→M6 gate | Team Lead | gate record | all findings closed | T-M5-6 | — |
| T-M6-1 | Walk the appendices through with Pete (glossary, AC-12, AC-13, AC-14, use-case appendices) | Customer Liaison | confirmation record | Pete confirms | T-M5-7 | — |
| T-M6-2 | Release notes and manifest | Release Manager | release notes; manifest | complete | T-M5-7 | — |
| T-M6-3 | Lessons appendix | Team Lead | `docs/appendices/_lessons.md` | written | T-M5-7 | — |
| T-M7-1 | Pete's sign-off | Customer Liaison | sign-off record | signed | T-M6-1 to T-M6-3 | — |
| T-M7-2 | Open the pull request in the repository (one pull request under F-0125 A) | Release Manager | pull request | opened | T-M7-1 | — |
| T-M7-3 | Tell the GA developers and the CPGA thread about the final version | Customer Liaison | notice | sent | T-M7-2 | — |

## 9. Findings I raised in this version

- **F-0132** (Architect; spec-gap-technical; minor). SPEC-TECH-001 v3 5.6 step 1a still says a class N change "may land at any point after the regression lock exists". But 2.4 builds the seam at M4.4, and milestones.md v2 (after F-0113) says "after M4.4". I planned on "after M4.4" (T-M4.6-1). I ask the Architect to align the wording.
- **F-0133** (Team Lead; design-concern; minor). Two notebooks have no assigned home, and one task has no milestone:
  - the F-0127 timing calibration, which SPEC-TECH-001 6.10 leaves to the Team Lead;
  - M4.11's before/after report, which the final id list does not name.

  My defaults: the calibration is a new section of CALC-002 (v3), run as T-M3.3-17 inside M3.3. M4.11's report is CALC-010, which no other task uses when M4.11 applies.
- **F-0134** (Team Lead; design-concern; minor). In D-0006, CALC-005 (group B) holds timed cells, and CALC-008 v1 (group C) is heavy compute. Both were dispatched at the same time. If the timed cells ran while CALC-008 computed, they broke the timing rule, as in F-0111. I planned T-M2.6-8 to rerun them alone in WT-0, if the Team Lead says they shared the machine.
