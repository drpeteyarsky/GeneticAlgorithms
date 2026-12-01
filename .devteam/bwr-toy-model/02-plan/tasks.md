---
id: PLAN-TASKS-001
type: task-plan
author_role: planner
milestone: M2.8
version: 3
status: in-review
owner: team
inputs: [BRIEF-001 v5, SPEC-BEH-001 v4, SPEC-TECH-001 v4, PLAN-MS-001 v3, team roster (02-plan/team.md), PLAN-TASKS-001 v2, F-0132, F-0133, F-0134, "decision #12", "decision #13", D-0008]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Task plan

## Change summary (version 3, dispatch D-0008)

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

I turned each open minor milestone of `02-plan/milestones.md` (PLAN-MS-001 v3) into tasks. The Team Lead sets the milestones; I did not change any of them. Where the spec and the milestones disagree, I followed the spec and raised a finding (F-0147, F-0149).

- **Full detail:** M2 (M2.3 to M2.8) and M3 (M3.1 to M3.6 and the M3 gate).
- **Lighter detail:** M4.1 to M4.12, one block per milestone, following the five-step cycle of milestones.md section 1. I refine M4 after the M3 gate (T-M3-2).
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

**Terms I use** (proposed glossary entries, for the Writer to consider):

- **Timing run:** a measurement of wall-clock time that a decision rests on. It follows SPEC-TECH-001 11.1: one BLAS thread, paired timings, an idle machine, enough pairs and a stability check.
- **Heavy compute run:** a long or multi-threaded calculation that would disturb a timing run if it ran alongside one.
- **Parallel group:** a set of tasks that may share the machine at the same time without breaking the timing rule.
- **Timing window:** a slot that holds exactly one timing run and no other computation.
- **Timing session:** consecutive timing windows on one machine with no other computation between them. SPEC-TECH-001 11.1 rule 5 and 11.7 require some comparisons to be made "in the same session".
- **Workspace export:** a read-only copy of one commit of the repository, made with `git archive` into the workspace. It lets M3 run code without writing to the repository.
- **Flagged configuration:** a timed configuration whose IQR / median of the pair ratios stays above the stability limit after one rerun (SPEC-TECH-001 11.1 rule 3). The Team Lead decides what to do with it.
- **Unresolved configuration:** one whose median is on one side of a bar while its IQR band reaches the other side (11.2, 11.3 (a) and (b), 11.7). It is rerun once, then goes to the Team Lead.
- **Internal step:** a model version on the team branch with one approved change, tagged but never merged to main (SPEC-TECH-001 1.3).

## 2. Rules this plan keeps

### 2.1 From milestones.md v3 and SPEC-TECH-001 v4

1. **Repository rule.**
   - No M2 or M3 task writes to the repository. M3 code and data live in `build/prototypes/` and `build/calcs/` of the workspace. The first repository write is T-M4.1-5 (the team branch).
   - M3 gets code only from workspace exports made with `git archive` (SPEC-TECH-001 7.3). This means:
     - `build/prototypes/v0/` for M3.1 and M3.2;
     - `build/prototypes/split/` for M3.5;
     - `build/prototypes/solver/` for M3.3 and M3.6, with v0, each candidate and each per-loading-convergence variant as separate exports.

     No `git worktree` and no clone are made before M4.1. From M4.1 on, worktrees are allowed.
   - The CPGA branch is read only from the remote-tracking ref `origin/claude/project-thread-iijlec`, with `git archive` or `git show`, into `build/prototypes/cpga/`.
   - **Nothing merges to main before the single pull request at M7** (decision #12 (2)). Internal steps are tags on the team branch.
2. **Timing rule.**
   - Each T task runs alone in its own timing window. No window holds two T tasks, or a T task together with an H or L task.
   - Only — tasks may run during a window.
   - Judged timings are paired (SPEC-TECH-001 11.1 rule 2).
3. **Model version sequence** (SPEC-TECH-001 v4 5.5, 5.6):
   - v0, then 1.0.0, internal. 1.0.0 is built in this order: the package split (M4.10, bit-identical), then the checks (M4.3), then the stamp (including saved GA results), the seam and the diagnostics (M4.4).
   - Optionally, a class N solver change (M4.6) after M4.4. It is 1.1.0 if it lands before the hot worth; otherwise it takes the next `2.0.0-dev.N`.
   - `2.0.0-dev.1`: the hot worth (M4.5).
   - Next `2.0.0-dev.N`: a class S solver (M4.6), if M3.3 selects one.
   - Next `2.0.0-dev.N`: per-loading convergence (M4.11), if M3.6 adopts it.
   - `2.0.0`, the final version (M4.12): the only version GA users see.

   N is given in landing order, so conditional steps leave no gaps. Each number-moving step has its own baseline and before/after notebook (CALC-009, CALC-010, CALC-013). Pete receives them all at one check-in (T-M4.12-12), together with CALC-014.
4. **Notebook ids** (milestones.md v3 section 1). Each lives at `build/calcs/CALC-0nn-<name>.ipynb` and follows template C13:
   - CALC-003: regression noise floor.
   - CALC-004: timing overhead.
   - CALC-005: research addendum checks.
   - CALC-006: diffusion verification.
   - CALC-007: solver candidates. It also holds the M3.6 cost section (F-0148).
   - CALC-008: class S derived limits.
   - CALC-009: before/after hot worth.
   - CALC-010: before/after solver.
   - CALC-011: timing calibration on v0 (`CALC-011-timing-calibration.ipynb`).
   - CALC-012: batch dependence, a standing check (`CALC-012-batch-dependence.ipynb`).
   - CALC-013: before/after per-loading convergence (`CALC-013-before-after-per-loading-convergence.ipynb`).
   - CALC-014: final-version report (`CALC-014-final-version-report.ipynb`).

   CALC-002 stays the v0 record and is not reopened.
5. **Independent checking.**
   - The Test Engineer produces the expected values and acceptance checks for code the Engineer builds. This covers CALC-001, CALC-005, CALC-006, CALC-008 and CALC-012, the class checks used in CALC-007 and M3.6, the checks of CALC-009, CALC-010, CALC-013 and CALC-014, and the split checks of M3.5 and M4.10.
   - QA reruns every notebook that a decision or a customer-facing claim rests on: CALC-005 to CALC-014. CALC-011 is rerun in its own window (T-M3.3-21), because the paired-rule values rest on it.
6. **Findings close only when their finder confirms the fix.** Section 7 lists a confirmation task for every open team finding.

### 2.2 Notebook done-when, used throughout

A notebook task is done when all of the following hold:

- The notebook follows C13, with the frontmatter table in the first cell and the Conclusions cell filled in.
- `jupyter nbconvert --to notebook --execute --inplace <file>` runs it from a clean kernel without error.
- It names the repository commit (or workspace export), the model identifier where one exists, and the data hashes it ran on.
- If it holds judged timings, they follow 11.1:
  - paired series (rule 2), each with its median ratio, Q1, Q3, IQR / median and n;
  - each version's own n, median, Q1, Q3, IQR / median, min, max and range / median;
  - load averages before and after;
  - any flagged or unresolved configuration, listed (rules 3 and 8).

### 2.3 Customer decisions (all made at the M2 gate, decision #13) and the tasks they shape

| Finding | Decided option | Where the plan carries it |
|---|---|---|
| F-0021 batch dependence | Committee recommendation:<br>- measure now with seeded batches and rank flips (CALC-012), kept as a standing check;<br>- prototype per-loading convergence (M3.6) and fold it into the final version if it meets the class S limits, reaches round-off, costs at most 5% and causes no delay;<br>- otherwise option C (document the CALC-012 effect) | T-M3.2-8, T-M3.2-9, T-M3.3-20, all of M3.6, T-M4.6-18, all of M4.11, T-M4.12-7, T-M4.8-5 |
| F-0022 single 1D loading | A: a batch of one | T-M4.3-2, T-M4.3-5, T-M4.3-6, T-M4.3-9 |
| F-0023 silent iteration caps | B: diagnostic keys `n_solve_unconverged` and `search_converged`, plus a quick-start sentence | T-M4.4-2, T-M4.4-3, T-M4.4-5, T-M4.4-6, T-M4.4-8, T-M4.4-10, T-M4.8-5 |
| F-0080 adoption bar | B on paired medians: class N 1.1x or more; class S 1.3x or more; Q1 above 1.0; float32 is class S unless shown otherwise | T-M3.3-8, T-M3.3-9, T-M3.3-12, T-M3.3-14 |
| F-0125 package place and name | A: top-level `toybwr/` in this repository, one pull request | M3.5, M4.10, T-M7-2 |
| F-0126 future of `ssga.bwr_toy` | A: permanent thin adapter, no warnings | T-M3.5-3, T-M4.10-7 (the "no warning" check), T-M4.8-5 |
| Decision #12 | One final version for GA users; one pull request; `toybwr` optimizer-neutral | M4.4 (saved-result stamp), M4.5, M4.6, M4.11 (internal steps), M4.12, T-M3.5-9, T-M4.10-15, T-M7-2 |
| Decision #13 (other) | Version stamp in every saved GA result | T-M4.4-13, T-M4.4-14 |

**Still open with Pete:** F-0135, whether a faster method must also show no clear slowdown at P = 1. No task depends on its answer.
- M3.3 times P = 1 on every core as part of the default judged grid (11.3). It reports the P = 1 speed-ups next to the headline.
- T-M3.3-12 states the selection under both options. If the two selections differ, the M3 gate proposal (T-M3-1) says so, and Pete's answer at the gate settles it.
- The Team Lead records the answer when it comes (T-M2.8-7).

### 2.4 Risks and where tasks test them (milestones.md v3 section 4)

| Risk | Tested by | Response task |
|---|---|---|
| R1 physics error or DR above β | T-M3.2-3 | T-M3.2-4 (dispatched) |
| R2 rod-search amplification | T-M3.4-1, T-M3.4-2 | T-M3.4-3 |
| R3 silent drift | T-M3.1-5, T-M4.1-7, every lock run | lock failure before any tag |
| R4 no candidate fast enough | T-M3.3-10, T-M3.3-12 | T-M3.3-16 (keep v0; M4.6 skipped) |
| R5 checks over budget | T-M4.3-3 | T-M4.3-4 |
| R6 lock tolerance above ceiling | T-M3.1-4, T-M3.1-6 | finding to the Team Lead |
| R7 CPGA broken | T-M3.5-5, T-M4.10-9, T-M4.9-3, T-M4.9-4 | fix before the pull request; one notice (T-M4.12-13) |
| R8 split breaks a caller | T-M3.5-4 to T-M3.5-6 | T-M3.5-8 |
| R9 no judged headline | T-M3.3-17, T-M3.3-21 | T-M3.3-18, T-M3.3-19 |
| R10 timing noise too large for 1.1x or 5% | T-M3.3-17 (A/A paired run), T-M3.3-21 | T-M3.3-18 (paired-rule values; band or 2 × RSE proposal); T-M3.6-5 states the smallest cost it can resolve; T-M3.6-6 |
| R11 batch dependence grows or flips ranks | T-M3.2-8, T-M3.3-20, T-M3.6-4, T-M4.6-18, T-M4.11-18 | a candidate failing R2 is not admissible (T-M3.3-12); M3.6 is the fix |
| R12 a late step delays the final version | T-M3-1 (M4 path), T-M4.11-19 | per-loading convergence dropped to option C (T-M4.11-19); a class S solver that would slip goes to Pete through the Team Lead (T-M4.6-19) |

## 3. Parallel groups and timing windows

Groups run in the order listed. A group starts when the dependencies of its tasks are met. A task marked — may run in any group. When a T window opens, everyone stops running code on the measuring machine until it closes. M3 timing windows WT-2, WT-P, WT-3 and WT-4 form one timing session where the machine allows; WT-2 and WT-P must (SPEC-TECH-001 11.7).

| Group | Kind | Tasks (machine mark) |
|---|---|---|
| G0 (done or returned) | as dispatched | T-M2.7-1, T-M2.3-4, T-M2.7-3, T-M2.6-1, T-M2.6-2, T-M2.8-1, T-M2.3-7 (this run) |
| D-0008 (dispatched) | windows and groups as D-0008 sets them | H/L: T-M3.1-1 to T-M3.1-7, T-M3.2-1 to T-M3.2-3, T-M3.4-1, T-M3.3-1, T-M3.3-2. —: T-M3.2-4, T-M2.6-9, T-M2.7-2. Windows: **WT-1a** T-M2.6-10 (T); **WT-1** T-M2.6-5 (T); **WT-C** T-M3.3-17 (T) |
| G1 | shared, no timing | — tasks: T-M2.3-2, T-M2.3-8, T-M2.4-2, T-M2.4-3, T-M2.6-3, T-M2.6-6, T-M2.6-7, T-M2.7-6, T-M2.8-2 to T-M2.8-8, T-M2-4, T-M3.1-8, T-M3.3-8 (drafting), T-M3.6-1. L: T-M3.2-8, T-M2.8-5 (CALC-001 relabel). H: T-M3.4-2 |
| WT-Q | timing window | T-M3.3-21 (T): QA rerun of CALC-011. Alongside it, only — tasks whose dependencies are met |
| G2 | shared, no timing | H: T-M3.2-6, T-M3.4-4. L: T-M3.2-9, T-M3.3-3 to T-M3.3-8, T-M3.5-1 to T-M3.5-3, T-M3.6-2. —: T-M3.3-18, T-M3.4-3, T-M3.4-5, T-M3.5-6 (reading) |
| G3 | shared, no timing | H: T-M3.3-9, T-M3.6-3. L: T-M3.3-20, T-M3.6-4, T-M3.6-9, T-M3.3-11, T-M3.5-4, T-M3.5-5, T-M3.5-6 (test reruns). —: T-M3.2-7, T-M3.5-7, T-M3.5-8, T-M3.5-9 |
| WT-2 | timing window (session start) | T-M3.3-10 (T). Alongside it, only — tasks |
| WT-P | timing window (same session, straight after WT-2) | T-M3.6-5 (T). Alongside it, only — tasks |
| G4 | shared, no timing | L: T-M3.6-7. —: T-M3.3-19, T-M3.6-6, T-M3.3-12 |
| WT-3 | timing window | T-M3.3-13 (T, about 44 minutes) |
| G5 | no compute | T-M3.3-14 (—) |
| WT-4 | timing window | T-M3.3-15 (T, includes the M3.6 section) |
| G6 | no compute | T-M3.3-16, T-M3.6-8, T-M3.6-V, T-M3.6-10, T-M3-1 to T-M3-3 (—) |

M3.5 runs in G2 and G3 only, never inside a window (milestones.md: "light compute, not alongside a timing run").

**M4 windows** (refined after the M3 gate):

- **Streams:**
  - M4.1, then M4.10, run alone and in that order.
  - After T-M4.10-14, these may run in parallel: M4.2 (H), M4.3 (L), M4.4 (L), and the documentation work of M4.7 and M4.8 (—).
  - A class N M4.6 may follow M4.4 at any time.
  - The number-moving steps come one at a time, in this order: M4.5, then a class S M4.6 if selected, then M4.11 if adopted. M4.12 follows the last of them.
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
  - WT-z: T-M4.12-9.
  - WT-z2: T-M4.12-11.
  - WT-g: T-M4.9-5.
  - WT-h: T-M4.9-6.

  WT-e and WT-f exist only if M4.6 runs; a class N M4.6 may put them before WT-d's successors. WT-m and WT-n exist only if M4.11 runs. WT-z exists only if a solver step landed. WT-z2 is a window only if CALC-014 holds a timing section.
- **During any M4 window:** H work (CALC-006 runs, before/after notebooks, CALC-012 reruns, test runs) pauses.

## 4. M2: open work

### M2.3: plan

**T-M2.3-1: Write the task plan (version 1)**
- Status: **done** (D-0006).

**T-M2.3-2: Align the check-in plan with the tasks and decision #12**
- Role: Customer Liaison · Size: S · Machine: — · Group: G1
- Inputs: `02-plan/checkins.md` (I did not read it), this file, `02-plan/milestones.md` v3
- Output: `02-plan/checkins.md` (revised)
- Depends on: T-M2.3-8
- Done when: `checkins.md` has:
  - the M3 gate (T-M3-3);
  - **one** check-in before the pull request (T-M4.12-12), with every step summary (T-M4.5-10, T-M4.6-12 if class S, T-M4.11-12 if adopted) and the CALC-014 summary;
  - the M5, M6 and M7 gates;
  - **one** notice to the GA developers and the CPGA thread, before the pull request (T-M4.12-13), carrying the 5.8 requests;
  - no check-in or notice for an internal step;
  - the route by which Pete's answer to F-0135 reaches the Team Lead.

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
- Status: **dispatched** (D-0008).

**T-M2.6-6: Fix any new CALC-005 finding, then have its finder confirm it (contingent)**
- Role: Test Engineer (fix). The finder confirms: the Researcher for findings from T-M2.6-3, the QA Reviewer for findings from T-M2.6-5. · Size: S each · Machine: L · Group: G1
- Inputs: findings raised by T-M2.6-3 or T-M2.6-5
- Output: CALC-005 (new version); the finder's status in each finding
- Depends on: T-M2.6-3, T-M2.6-5
- Done when: every new finding against CALC-005 is closed by its finder. If there are none, this task closes at once. A fix that touches the timed cells reruns them in a timing window of their own.

**T-M2.6-7: Accept M2.6**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: the T-M2.6-3, T-M2.6-5, T-M2.6-6 and T-M2.6-10 records
- Output: M2.6 marked done; a record that the hot worth 0.22 (B-7.5) and the CPR numbers (B-11.6) are final
- Depends on: T-M2.6-3, T-M2.6-5, T-M2.6-6, T-M2.6-10
- Done when: M2.6 meets its acceptance criteria. It gates M4.2 (the V-05 judgement) and M4.5.

**T-M2.6-8: Rerun CALC-005's timed cells alone (contingent, F-0134)**
- Status: **closed, not needed** (F-0134: no overlap). Window WT-0 is removed.

**T-M2.6-9: Fix F-0100 to F-0102 (new)**
- Role: Researcher · Size: S · Machine: — · Group: D-0008
- Inputs: `findings/F-0100.md` to `F-0102.md` (I did not read them), `research/literature-addendum-01.md`
- Output: the fixes those findings ask for; Resolution entries in F-0100 to F-0102
- Depends on: T-M2.6-1
- Done when: each finding is `fixed-pending-confirmation` with its fix stated.
- Status: **dispatched** (D-0008, per milestones.md v3 M2.6).

**T-M2.6-10: Confirming rerun of CALC-005 for F-0100 to F-0102 (finder; new)**
- Role: Test Engineer · Size: S · Machine: T · Group: **WT-1a** (as D-0008 sets it)
- Inputs: CALC-005, the T-M2.6-9 fixes
- Output: CALC-005 (new version); status in F-0100 to F-0102
- Depends on: T-M2.6-9
- Done when: the notebook done-when of 2.2 holds, the timed cells ran alone with load averages recorded, and each finding is closed or reopened with a reason.
- Status: **dispatched** (D-0008).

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

**T-M2.8-5: Fix and confirm F-0136 (CALC-001 calls the BM-07-2D check "V-07")**
- Role: Test Engineer (fix); Architect (finder, confirms) · Size: S · Machine: L · Group: G1
- Inputs: `findings/F-0136.md`, CALC-001 v2, SPEC-TECH-001 v4 6.4
- Output: CALC-001 (new version, label only); status in F-0136. The F-0020 triage note is the Team Lead's text, so the Architect asks the Team Lead to correct it
- Depends on: T-M2.8-1
- Done when:
  - CALC-001 names the check V-05;
  - it still passes 137 of 137 checks;
  - the notebook done-when of 2.2 holds;
  - the Architect closes F-0136.

**T-M2.8-6: Close the decided customer findings (finder)**
- Role: Architect · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md` (#13), spec v4 section 14 and SPEC-BEH-001 v4 section 16
- Output: status in F-0021, F-0022, F-0023 and F-0080
- Depends on: T-M2.8-1
- Done when: each finding records Pete's option and the spec items that carry it, and is closed. If the Architect already closed them in D-0008, this task closes at once.

**T-M2.8-7: Record Pete's answer to F-0135 (no task waits for it)**
- Role: Team Lead (records); Architect (writes it into the next spec version) · Size: S · Machine: — · Group: any
- Inputs: Pete's answer, through the Liaison
- Output: `log/decisions.md`; `findings/F-0135.md`; the next spec version (11.3 (b) and B-10.1 if option B)
- Depends on: Pete's answer
- Done when: the answer is recorded and the spec says whether P = 1 has a no-clear-slowdown bar. Until then, M3.3 reports both options (T-M3.3-12). If the answer arrives after T-M3.3-16, the Team Lead applies it to the selection already reported under both options.

**T-M2.8-8: Review spec v4; rule on the step order; accept M2.8**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: `01-spec/behaviour.md` v4, `01-spec/technical.md` v4, F-0147, the T-M2.8-4 to T-M2.8-6 records
- Output: M2.8 marked done; the order of the number-moving steps recorded (spec v4's, or reverted)
- Depends on: T-M2.8-1, T-M2.8-4, T-M2.8-6
- Done when:
  - the M2.8 acceptance criteria hold;
  - F-0132 is confirmed (done);
  - F-0020 is closed in its file;
  - the step order is settled, so milestones.md and the spec agree.

  M3.5, M3.6 and the M3.3 candidate session (WT-2) wait for this task.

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

Workspace locations for M3:

- `build/prototypes/v0/`: the v0 export (M3.1, M3.2).
- `build/prototypes/regression/`: the B0 baseline, its generator and the lock prototype.
- `build/prototypes/adversarial/`: the adversarial-set generator and the stored set.
- `build/prototypes/batch/`: the CALC-012 batch set `bwr_toy_batch_set.json` (SPEC-TECH-001 6.9 item 2).
- `build/prototypes/solver/`: one export per version under test (`v0/`, each candidate, and each per-loading-convergence variant `pl-<method>/`), and the timing worker.
- `build/prototypes/split/`: the package-split prototype (M3.5).
- `build/prototypes/cpga/`: the export of the CPGA branch.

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

The tasks T-M3.1-1 to T-M3.1-7 are **dispatched** (D-0008). Their inputs, outputs and done-when stand as in version 2 of this plan and as D-0008 sets them. Their groups and windows are as D-0008 sets them.

| ID | Task | Role | Mark | Status |
|---|---|---|---|---|
| T-M3.1-1 | Export v0 into the workspace (`build/prototypes/v0/`, `COMMIT.txt`) | Engineer | L | dispatched |
| T-M3.1-2 | Write the baseline generator prototype | Test Engineer | L | dispatched |
| T-M3.1-3 | Generate B0 on v0 | Test Engineer | L | dispatched |
| T-M3.1-4 | Check that a second run of B0 is bit-identical | Test Engineer | L | dispatched |
| T-M3.1-5 | Prototype the regression lock and show it tells a change from noise | Test Engineer | L | dispatched |
| T-M3.1-6 | Build CALC-003, the regression noise floor | Test Engineer | H | dispatched |
| T-M3.1-7 | Independent review of the generator | Engineer | L | dispatched |

**T-M3.1-8: Accept M3.1**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: the T-M3.1-3 to T-M3.1-7 outputs
- Output: M3.1 marked done
- Depends on: T-M3.1-4, T-M3.1-5, T-M3.1-6, T-M3.1-7
- Done when: the M3.1 acceptance criteria hold.

### M3.2: solver verification spike (risk R1, AC-3) and the F-0021 measurement

T-M3.2-1 to T-M3.2-4 are **dispatched** (D-0008), with their deliverables as D-0008 sets them:

| ID | Task | Role | Mark | Status |
|---|---|---|---|---|
| T-M3.2-1 | Write the adversarial-set generator (three DR searches) | Test Engineer | H | dispatched |
| T-M3.2-2 | Generate and store the adversarial set | Test Engineer | H | dispatched |
| T-M3.2-3 | Build CALC-006 v1 | Test Engineer | H | dispatched |
| T-M3.2-4 | Raise customer-owned findings for a physics error or a DR above β (contingent) | Test Engineer | — | dispatched |

Note on T-M3.2-3. Spec v4 moves V-14 (b), batch against alone, from CALC-006 to CALC-012 (6.4, 6.9 item 7). If CALC-006 v1 measures V-14 (b) under v3's recipe, its table stays for information. CALC-006 v2 (T-M4.2-5) cites CALC-012 for V-14 (b).

**T-M3.2-5: Report the V-14 spread against F-0021**
- Status: **superseded**. F-0021 is decided (#13); CALC-012 measures the effect (T-M3.2-8), and its rule R1 raises any customer-owned finding.

**T-M3.2-6: Rerun CALC-006 v1 and regenerate the adversarial set**
- Role: QA Reviewer · Size: M · Machine: H · Group: G2
- Inputs: CALC-006 v1, the T-M3.2-1 script and its seeds
- Output: a QA rerun record for CALC-006 v1 and the adversarial set
- Depends on: T-M3.2-3
- Done when: a clean rerun reproduces every pass/fail verdict and the DR table, and regeneration gives an identical set.

**T-M3.2-7: Accept M3.2**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Inputs: the T-M3.2-3, T-M3.2-4, T-M3.2-6, T-M3.2-8 and T-M3.2-9 outputs
- Output: M3.2 marked done
- Depends on: T-M3.2-4, T-M3.2-6, T-M3.2-8, T-M3.2-9
- Done when: the M3.2 acceptance criteria hold, including CALC-012 v1.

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

**T-M3.2-9: QA rerun of CALC-012 v1 (new)**
- Role: QA Reviewer · Size: S · Machine: L · Group: G2
- Inputs: CALC-012 v1, the batch set
- Output: a QA rerun record for CALC-012 v1
- Depends on: T-M3.2-8
- Done when: a clean rerun repeats every table exactly (the evaluation is deterministic, 6.9 R2) and the R1 verdict stands.

### M3.4: class S limits and rod-search amplification (risk R2, F-0082)

**T-M3.4-1: Build CALC-008 v1 on the regression loadings**
- Role: Test Engineer · Size: L · Machine: H · Group: D-0008
- Status: **dispatched** (D-0008; first start, since D-0006 group C never started). Deliverable as in version 2 and as D-0008 sets it.

**T-M3.4-2: Extend to CALC-008 v2 with the stored adversarial set**
- Role: Test Engineer · Size: M · Machine: H · Group: G1
- Inputs: CALC-008 v1; the adversarial set
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (v2)
- Depends on: T-M3.4-1, T-M3.2-2
- Done when: every check of v1 is repeated on the adversarial set for all three cores, and the Conclusions are updated.

**T-M3.4-3: Confirm the class S limits and close F-0082 (finder)**
- Role: Architect · Size: S · Machine: — · Group: G2
- Inputs: CALC-008 v2, SPEC-TECH-001 v4 7.5
- Output: the next version of `01-spec/technical.md`, with "provisional" removed from 7.5; status in `findings/F-0082.md`
- Depends on: T-M3.4-2
- Done when:
  - The 7.5 limits match CALC-008 v2, and F-0082 is closed.
  - If the rod-search amplification exceeds the limits (R2), the Architect re-specifies class S handling of the rod search instead, and I re-plan M3.3 and M3.6.

**T-M3.4-4: Rerun CALC-008 v2**
- Role: QA Reviewer · Size: M · Machine: H · Group: G2
- Inputs: CALC-008 v2
- Output: a QA rerun record for CALC-008 v2
- Depends on: T-M3.4-2
- Done when: a clean rerun reproduces every limit and verdict.

**T-M3.4-5: Accept M3.4**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: the T-M3.4-2 to T-M3.4-4 outputs
- Output: M3.4 marked done
- Depends on: T-M3.4-3, T-M3.4-4
- Done when: the M3.4 acceptance criteria hold. This gates the class S judgements in T-M3.3-11 and T-M3.6-9.

### M3.3: solver-speed prototype (risk R4, AC-9)

**T-M3.3-1: Build the prototype solver seam and the per-version exports**
- Role: Engineer · Size: M · Machine: L · Group: D-0008
- Status: **dispatched** (D-0008). Deliverable as in version 2: `build/prototypes/solver/v0/`, `seam.patch`, `cheb-v0/`.

**T-M3.3-2: Instrument the seam and build the timing worker (paired mode)**
- Role: Engineer · Size: M · Machine: L · Group: D-0008
- Status: **dispatched** (D-0008, with the paired mode of SPEC-TECH-001 v4 11.1 rule 2, per milestones.md v3 M3.3). Output: `build/prototypes/solver/timing_worker.py`.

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
- Status: **dispatched** (D-0008).

**T-M3.3-21: QA rerun of CALC-011 (new)**
- Role: QA Reviewer · Size: M · Machine: T · Group: **WT-Q**
- Inputs: CALC-011
- Output: a QA rerun record for CALC-011
- Depends on: T-M3.3-17
- Done when, on the same machine:
  - call and iteration counts repeat exactly;
  - the A/A median ratio and δ agree with CALC-011's within its stated 2 × RSE, or the difference is raised as a finding;
  - the flag list repeats, or the difference is explained.

**T-M3.3-18: Confirm F-0127 and the paired-rule values (finder); decide on any calibration report**
- Role: Architect (confirms; writes the next spec version); Team Lead (decides, if T-M3.3-17 reported or the Architect proposes the 2 × RSE change of 11.1 rule 2a) · Size: S · Machine: — · Group: G2
- Inputs: CALC-011, the T-M3.3-21 record, `findings/F-0127.md`, SPEC-TECH-001 v4 11.1 rule 2a
- Output:
  - status in `findings/F-0127.md`;
  - the next version of `01-spec/technical.md`, with each value of 11.1 rule 2a confirmed or replaced;
  - the Team Lead's decision record, if one is needed.
- Depends on: T-M3.3-17, T-M3.3-21
- Done when: F-0127 is closed, and every paired-rule value is no longer provisional. The M3.3 timing session (WT-2) does not start before this task ends.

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

**T-M3.3-8: Write the independent class checks**
- Role: Test Engineer · Size: M · Machine: — while drafting, then L · Group: G1 (drafting), G2
- Inputs: SPEC-TECH-001 v4 7.5, 6.9; SPEC-BEH-001 v4 B-8.2, B-10.4; the B0 format; the adversarial set; CALC-008 (class S limits, when final)
- Output: `build/prototypes/solver/class_check.py`, with its own tests in `build/prototypes/solver/test_class_check.py`
- Depends on: T-M3.1-3, T-M3.2-2. The class S part uses the provisional limits until T-M3.4-3.
- Done when: given a candidate's saved outputs and those of the version it replaces, the script reports:
  - class N, S or outside, per key, case and state;
  - for a float32 candidate, class S unless the class N check passes in full at one and four BLAS threads and in reversed batch order (7.5, decision #13);
  - cap hits and rod searches that did not converge;
  - whether counts and costs are identical;
  - Kendall tau and top-10% overlap, with a flag when tau is below 0.99 or the overlap below 90% for a class S candidate (7.5).

  Its tests show that it flags a planted 21 pcm difference, a planted 0.6% bundle-power difference, and a float32 candidate with no four-thread run.

**T-M3.3-9: Run accuracy, robustness and rank agreement for every candidate (CALC-007, accuracy sections)**
- Role: Engineer · Size: L · Machine: H · Group: G3
- Inputs: T-M3.3-3 to T-M3.3-8; the regression cases (7.1, all control variants); the adversarial set; SPEC-TECH-001 v4 11.3 items 5 to 7, 7.7 seeds
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (accuracy, robustness and rank sections); saved outputs per candidate in `build/prototypes/solver/outputs/`
- Depends on: T-M3.3-7, T-M3.3-8
- Done when:
  - Every candidate has a class verdict from `class_check.py`. Class S verdicts are marked provisional until T-M3.4-5.
  - Float32 candidates were also run at four BLAS threads and in reversed batch order.
  - Robustness counts are given per core.
  - Kendall tau and top-10% overlap are given for the 8-cycle P = 75 headline population, and for the 300 random loadings per core of 7.7.
  - Any rank-agreement flag has been raised to the Team Lead as a finding.

**T-M3.3-20: Rerun CALC-012 on every candidate (new; standing check, rule R2)**
- Role: Test Engineer · Size: M · Machine: L · Group: G3
- Inputs: CALC-012 v1, the batch set, the candidate exports (T-M3.3-3 to T-M3.3-7)
- Output: CALC-012 (new version, one section per candidate, each naming its export)
- Depends on: T-M3.3-7, T-M3.2-8
- Done when: each candidate has the 6.9 item 3 tables and an R2 verdict (not worse than v0, per key and in rank flips beyond tolerance).

**T-M3.3-10: Run the CALC-007 default timing grid (paired)**
- Role: Engineer · Size: L · Machine: T · Group: **WT-2** (starts the M3.3 session)
- Inputs: the T-M3.3-2 worker; the exports of v0 and of every candidate; SPEC-TECH-001 11.1 (as confirmed at T-M3.3-18), 11.3 (the default grid, without the long-run cell)
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (timing sections, items 1 to 4)
- Depends on: T-M3.3-9, T-M3.3-18, T-M2.8-8, T-M3.6-3, T-M3.6-4 (so the machine is free and every export is final)
- Done when:
  - each candidate has its own paired series against its own fresh v0 worker in each of the 24 judged configurations, with the candidates in the same order everywhere (11.1 rule 2);
  - each configuration reports the median ratio, Q1, Q3, IQR / median and n, and each version's own statistics;
  - any configuration above the stability limit has had its one rerun in the same session, and every flagged or unresolved configuration is listed for T-M3.3-19;
  - P = 1 on each core is reported in the summary next to the headline (11.3 item 2; F-0135);
  - default-thread timings of the one-cycle grid appear in their own table, for information only;
  - rule 8 is applied.

**T-M3.3-19: Decide on flagged and unresolved configurations (contingent)**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: the CALC-007 timing sections
- Output: a decision record per configuration: judge on the rerun's medians, rerun later in its own window, or leave the dependent call open
- Depends on: T-M3.3-10
- Done when: every flagged or unresolved configuration has a decision. If there are none, this task closes at once. A "rerun later" gets its own timing window before T-M3.3-12.

**T-M3.3-11: Judge class S against the final limits**
- Role: Engineer · Size: S · Machine: L · Group: G3
- Inputs: the saved outputs from T-M3.3-9; the final 7.5 limits (T-M3.4-3)
- Output: the CALC-007 accuracy section (updated)
- Depends on: T-M3.3-9, T-M3.4-5
- Done when: every class S verdict uses the confirmed limits, and the "provisional" note is removed.

**T-M3.3-12: Select a method (provisional)**
- Role: Engineer · Size: S · Machine: — · Group: G4
- Inputs: CALC-007; CALC-012 (T-M3.3-20); SPEC-TECH-001 v4 11.3 proceed rule (a) to (d), 11.5
- Output: a selection draft in the CALC-007 Conclusions
- Depends on: T-M3.3-10, T-M3.3-11, T-M3.3-19, T-M3.3-20
- Done when:
  - The 11.5 steps are applied in order with the F-0080 B bars: class N median ≥ 1.1, class S median ≥ 1.3, and Q1 > 1.0 in both.
  - Rule (b) is applied on the 560 and 764 cores, rule (c) with CALC-012 R2, and rule (d).
  - No selection rests on an undecided flagged or unresolved configuration.
  - The draft names one candidate or "v0 stays". It also says whether the selection would change if P = 1 on each core had a no-clear-slowdown bar under rule (b)'s thresholds (F-0135 option B), and which candidate it would then be.

**T-M3.3-13: Time the long-run cell for the selected candidate**
- Role: Engineer · Size: M · Machine: T · Group: **WT-3**
- Inputs: the selection draft; SPEC-TECH-001 v4 11.3 (8 cycles; 560 and 764 cores; P = 64, 75 and 256)
- Output: the CALC-007 long-run section
- Depends on: T-M3.3-12
- Done when: the long-run cell is timed, paired, for v0 and the selected candidate in about 44 minutes. If v0 stays, the task is marked not needed. If the two F-0135 options select different candidates, both are timed.

**T-M3.3-14: Write the CALC-007 Conclusions**
- Role: Engineer · Size: S · Machine: — · Group: G5
- Inputs: all CALC-007 sections, including the M3.6 section (T-M3.6-5)
- Output: CALC-007 final
- Depends on: T-M3.3-13, T-M3.6-5
- Done when:
  - The notebook done-when of 2.2 holds.
  - The Conclusions give the selection and its class, with the evidence for every proceed-rule item, or the statement that v0 stays, with the timings (B-10.3).
  - They state the class S outlook openly (11.3).
  - They give the P = 1 result under both F-0135 options.

**T-M3.3-15: Rerun CALC-007**
- Role: QA Reviewer · Size: L · Machine: T · Group: **WT-4**
- Inputs: CALC-007 final (including the M3.6 cost section)
- Output: a QA rerun record for CALC-007
- Depends on: T-M3.3-14
- Done when, on the same machine:
  - iteration and solve counts repeat exactly;
  - every class verdict repeats;
  - every judged median ratio repeats within about 2 × RSE as 11.6 estimates it, and the M3.6 cost verdict repeats;
  - the selection under 11.5 does not change.

**T-M3.3-16: Decide whether to proceed to M4.6**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- Inputs: CALC-007 final, the T-M3.3-15 record
- Output: a decision record; M3.3 marked done
- Depends on: T-M3.3-15
- Done when: the decision is one of these:
  - proceed to M4.6 as class N (step 1a, after M4.4);
  - proceed to M4.6 as class S (step 3, after M4.5);
  - keep v0 and skip M4.6.

  If the F-0135 options select differently and Pete has not answered, the record names both outcomes, and the M3 gate settles it.

### M3.6: per-loading convergence prototype (F-0021, decision #13) (new)

Per-loading convergence ("PL") is the per-row stopping of SPEC-TECH-001 v4 2.5, behind the prototype seam of M3.3. It is judged by the class S limits of 7.5, CALC-012 rule R3 (round-off level) and the cost rule of 11.7 (median paired cost ratio ≤ 1.05). The Team Lead adopts it only if it also does not delay the final version.

**T-M3.6-1: Confirm the local goal**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: milestones.md v3 M3.6, SPEC-TECH-001 v4 2.5, 11.7
- Output: note in the dispatch
- Depends on: T-M2.8-8
- Done when: the goal and acceptance criteria are restated.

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

**T-M3.6-3: Run the class S check on every PL variant**
- Role: Test Engineer · Size: M · Machine: H · Group: G3
- Inputs: `class_check.py`; the PL exports; the regression cases and the adversarial set
- Output: saved outputs in `build/prototypes/solver/outputs/pl-*/`; class verdicts (provisional) in the CALC-007 M3.6 section
- Depends on: T-M3.6-2, T-M3.3-8
- Done when: each PL variant is judged against its own method without PL, with cap hits and lost rod-search convergence counted. Class S verdicts are provisional until T-M3.6-9.

**T-M3.6-4: Rerun CALC-012 on every PL variant (rule R3)**
- Role: Test Engineer · Size: S · Machine: L · Group: G3
- Inputs: CALC-012, the batch set, the PL exports
- Output: CALC-012 (new version, one section per PL variant)
- Depends on: T-M3.6-2, T-M3.2-8
- Done when: each variant has the 6.9 item 3 tables and an R3 verdict (round-off level).

**T-M3.6-9: Judge the PL variants against the final class S limits**
- Role: Test Engineer · Size: S · Machine: L · Group: G3
- Inputs: the T-M3.6-3 outputs; the final 7.5 limits
- Output: the CALC-007 M3.6 section (updated)
- Depends on: T-M3.6-3, T-M3.4-5
- Done when: every PL class verdict uses the confirmed limits.

**T-M3.6-5: Time the cost of PL (paired, in the M3.3 session)**
- Role: Engineer · Size: S · Machine: T · Group: **WT-P** (straight after WT-2, same session)
- Inputs: the T-M3.3-2 worker; the PL exports and their reference exports; SPEC-TECH-001 v4 11.1, 11.7
- Output: the CALC-007 section "M3.6: per-loading convergence cost (11.7)" (F-0148)
- Depends on: T-M3.3-10, T-M3.6-2
- Done when:
  - the judged series of 11.7 item 1 is timed: PL on v0's method against v0 at the headline, paired;
  - so is the series of item 2: each candidate with PL against the same candidate without PL;
  - so are the information series of item 3: 560 and 764 at P = 75, and P = 1 on each core;
  - each series reports the median cost ratio c, Q1 and Q3, with the verdict within / clearly over / unresolved, and any saving reported as such;
  - if CALC-011's resolution cannot resolve 5% at the headline (R10), the section states the smallest cost it can resolve.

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
- Inputs: the M3.6 sections of CALC-007 and CALC-012, the T-M3.6-6 and T-M3.6-7 records, the T-M3.3-15 record, the T-M3.3-16 decision (which series is judged: 11.7 item 2)
- Output: a decision record: adopt, with the method it lands on and its place after M4.5 or after a class S M4.6; or option C
- Depends on: T-M3.6-6, T-M3.6-7, T-M3.3-15, T-M3.3-16
- Done when: the decision applies all four conditions of 2.5 (class S limits, R3, cost ≤ 1.05, no delay to M4.12), each with its evidence.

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

All M3.5 tasks are light compute or none, and none runs inside a timing window. F-0125 A and F-0126 A are decided.

**T-M3.5-1: Export main and the CPGA branch into the workspace**
- Role: Engineer · Size: S · Machine: L · Group: G2
- Inputs: `repo:` main at the B0 commit; `origin/claude/project-thread-iijlec` (read only)
- Output: `build/prototypes/split/` and `build/prototypes/cpga/`, each with `COMMIT.txt`
- Depends on: T-M3.1-3, T-M2.8-8
- Done when:
  - both exports match their recorded commits;
  - only `git archive` and `git show` were used;
  - `git status` in the repository shows no change.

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
- Depends on: T-M3.5-1, T-M2.8-8. Written from the spec alongside T-M3.5-2.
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
- Inputs: `build/prototypes/split/`, `build/prototypes/cpga/`, `log/external/cpga-interface-usage.md` (EXT-CPGA-001), SPEC-TECH-001 v4 9.6, 9.9
- Output: `build/prototypes/split/callers-check.md`
- Depends on: T-M3.5-2, T-M3.5-3
- Done when, with short settings:
  - the three existing test files pass unchanged;
  - `benchmarks/run_bwr_benchmark.py run` works with pool workers under the default start method and under `spawn`;
  - `benchmarks/run_reference_ga.py` works with two seeds on two workers;
  - the CPGA branch's calls run unchanged, and the note lists them;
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

**T-M3.5-7: Finder confirmations for M3.5 findings**
- Role: the finder of each M3.5 finding · Size: S · Machine: — · Group: G3
- Depends on: T-M3.5-4, T-M3.5-5, T-M3.5-6, T-M3.5-9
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
- Inputs: the M3.1 to M3.6 outputs
- Output: the M3 gate proposal
- Depends on: T-M3.1-8, T-M3.2-7, T-M3.4-5, T-M3.3-16, T-M3.5-8, T-M3.6-10
- Done when: the proposal states:
  - the solver result, and the selection under both F-0135 options if they differ;
  - the per-loading convergence decision and the split result;
  - the M4 path: which internal steps, in which order, with dev.N in landing order;
  - the expected date of M4.12 (R12);
  - any customer-owned findings from M3.

**T-M3-2: Refine the M4 tasks**
- Role: Planner · Size: M · Machine: — · Group: G6
- Inputs: the M3 gate proposal, this file, any component specs that exist
- Output: `02-plan/tasks.md` v4, with a change summary at the top
- Depends on: T-M3-1
- Done when:
  - every M4 task has full detail;
  - only the chosen path is left (M4.6 class N, class S or skipped; M4.11 or option C);
  - the timing windows are reconfirmed.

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
- Docs fragments go to `docs/fragments/` in the workspace.
- Every M4 milestone depends on T-M3-3 (the M3 gate).
- Every task that writes to the repository depends on T-M4.1-5.
- Every M4 milestone after M4.1, except M4.10, depends on T-M4.10-14. All code changes from then on land in `toybwr/`.
- **No M4 task merges to main.** Tags are on the team branch. Only T-M7-2 opens the one pull request.

Generic step-5 task, in every block as T-M4.n-V: **Finder confirmations.**
- Role: the finder of each finding raised in that milestone · Machine: — or L
- Output: each finding closed by its finder
- Done when: no finding raised in the milestone is open, other than ones the Team Lead has deferred.

### M4.1: regression lock in the repository (lock only)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.1-1 | Confirm the local goal | Team Lead | milestones.md v3 M4.1 | note | restated | T-M3-3 | S | — |
| T-M4.1-2 | Component spec: lock and suite layout | Architect | SPEC-TECH-001 v4 7.3, 7.6, 6.9, 10 | `01-spec/components/regression-lock-and-suite.md` | M4.1 file list fixed (section 5 table, batch set included); test-file split of 10.1 and 10.2 and a per-file runtime budget set | T-M4.1-1 | S | — |
| T-M4.1-3 | Prototype: does the planned suite fit in 5 minutes on one core? | Test Engineer | the lock prototype, draft tests, the M3.5 split tests | `build/prototypes/suite-timing.md` | estimated suite time on one core, including the model suite in its own subprocess (10.4) | T-M4.1-2 | S | T (WT-a0) |
| T-M4.1-4 | Proceed decision | Team Lead | T-M4.1-3 | decision record | proceed, or tests re-scoped to the notebooks | T-M4.1-3 | S | — |
| T-M4.1-5 | Create the team branch (first repository write) | Release Manager | `repo:` main, B0 commit | team branch | branch exists from the B0 commit | T-M4.1-4 | S | — |
| T-M4.1-6 | Test plan | Test Engineer | SPEC-BEH-001 v4, SPEC-TECH-001 v4 10, component specs | `build/test-plan.md` | every B-item that has a test is mapped to a test file on the model side or the GA side | T-M4.1-2 | M | — |
| T-M4.1-7 | Move the M3 artefacts into the repository (lock only) | Test Engineer | `build/prototypes/regression/`, `adversarial/`, `batch/`; section 5 table | `repo:` the files of the section 5 table, including `toybwr/tests/data/bwr_toy_batch_set.json` | committed on the team branch; B0, the adversarial set and the batch set byte-identical to the workspace copies; the lock uses the CALC-003 tolerances; nothing under `toybwr/` except `toybwr/tests/data/`; no product code changed; B0's real size reported (7.6) | T-M4.1-5 | M | L |
| T-M4.1-8 | Run the full suite on unchanged product code | Test Engineer | team branch | test results entry | all tests pass; total ≤ 5 minutes on one core (target 3) | T-M4.1-7 | S | T (WT-a) |
| T-M4.1-9 | QA review of the lock | QA Reviewer | T-M4.1-7 files, SPEC-TECH-001 v4 7 | review | lock matches 7.3 and 7.4; generator unchanged from M3.1 apart from the `--out` default | T-M4.1-7 | M | L |
| T-M4.1-10 | Docs fragment: confirming the model is healthy (UC-004, lock part) | Technical Writer | B-5.1 to B-5.7 | `docs/fragments/M4.1-health-check.md` | running the suite and reading the lock messages explained | T-M4.1-2 | S | — |
| T-M4.1-V | Finder confirmations | finders | M4.1 findings | finding status | generic | T-M4.1-9 | S | — |
| T-M4.1-12 | Accept M4.1 | Team Lead | all of the above | milestone done | M4.1 acceptance criteria hold | T-M4.1-8, T-M4.1-9, T-M4.1-V | S | — |

### M4.10: the model in its own package (right after M4.1)

The split gets no version of its own. It is the first product change inside 1.0.0 and must be bit-identical against B0.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.10-1 | Confirm the local goal | Team Lead | milestones.md v3 M4.10, T-M3.5-8 record | note | restated | T-M4.1-12, T-M3.5-8 | S | — |
| T-M4.10-2 | Component spec: package split and adapter | Architect | SPEC-TECH-001 v4 2.1, 9, 10; M3.5 outputs and findings | `01-spec/components/package-split.md` | file list, adapter contents, test list; F-0125 A and F-0126 A; the 9.11 neutral-text rule | T-M4.10-1 | S | — |
| T-M4.10-3 | Prototype: `split.patch` applies to the team branch and repeats M3.5's bit-identity | Engineer | `split.patch`, a workspace export of the team branch | note in `build/prototypes/split/` | patch applies cleanly; B0 cases bit-identical | T-M4.10-2 | S | L |
| T-M4.10-4 | Proceed decision | Team Lead | T-M4.10-3 | record | proceed | T-M4.10-3 | S | — |
| T-M4.10-5 | Build: `toybwr/` (`__init__.py`, `model.py` with the neutral docstring, `cli.py`, `__main__.py`, `data/`); adapter `ssga/bwr_toy.py`; `ssga/data/` copies | Engineer | component spec | team branch commits | GA-side lock passes against B0 bit-identically; three existing test files pass unchanged; no `ssga` import under `toybwr/` | T-M4.10-4 | L | L |
| T-M4.10-6 | Model-side tests: `toybwr/tests/__init__.py`, `conftest.py`, `test_physics.py`, `test_cycle.py`, `test_data_files.py` (labels part), `test_regression.py`, `test_isolation.py`, `test_cli.py` | Test Engineer | SPEC-TECH-001 v4 7.3, 9.8, 10.1; M3.5 tests | `repo:toybwr/tests/` | written from the spec alongside T-M4.10-5; `python -m pytest toybwr/tests` passes with `ssga` blocked; each file imports only `toybwr` | T-M4.10-2 | L | L |
| T-M4.10-7 | GA-side tests: `tests/test_bwr_toy_adapter.py` (with the "no warning" check and the `_f_cost`/`_f_margin` key equality of 10.2), `tests/test_bwr_toy_data_copies.py`, `tests/test_toybwr_suite.py` | Test Engineer | SPEC-TECH-001 v4 9.2 to 9.7, 9.11, 10.2 | `repo:tests/` | every 9.4 row, the completeness list, the `model()` rule, CLI equivalence, no warning and objective equality tested; all pass | T-M4.10-2 | M | L |
| T-M4.10-8 | Bit-identity review against B0 | Test Engineer | team branch, B0 | test results entry | every B0 case bit-identical through both names and both data folders; both CLIs byte-identical to the B0 text | T-M4.10-5 | S | L |
| T-M4.10-9 | Callers on the team branch | Test Engineer | workspace export of the team branch; `build/prototypes/cpga/` (re-exported if the CPGA branch moved) | test results entry | as T-M3.5-5 | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | L |
| T-M4.10-10 | Full suite on the split | Test Engineer | team branch | test results entry | `python -m pytest tests` passes in ≤ 5 minutes on one core, model suite included; `python -m pytest toybwr/tests` passes alone | T-M4.10-6, T-M4.10-7, T-M4.10-8, T-M4.10-16 | S | T (WT-s) |
| T-M4.10-11 | QA code review | QA Reviewer | commits, tests, component spec | review | code moved without change; adapter matches 9.3; tests match the spec | T-M4.10-5, T-M4.10-6, T-M4.10-7 | M | L |
| T-M4.10-12 | Docs fragment: the `toybwr` package and the GA's way in | Technical Writer | component spec, SPEC-TECH-001 v4 9.5, 9.11, 12 | `docs/fragments/M4.10-package.md` | covers `import toybwr`, `python -m toybwr`, `python -m pytest toybwr/tests`, the data folders, "From GA code" (rebinding rule included), the README rows; neutral wording (9.11) | T-M4.10-2 | S | — |
| T-M4.10-V | Finder confirmations | finders | M4.10 findings | status | generic | T-M4.10-11, T-M4.10-15 | S | — |
| T-M4.10-14 | Accept M4.10 | Team Lead | all | done | M4.10 acceptance criteria hold, the optimizer-neutral review included | T-M4.10-8, T-M4.10-9, T-M4.10-10, T-M4.10-11, T-M4.10-15, T-M4.10-V | S | — |
| T-M4.10-15 | Optimizer-neutral review of the built `toybwr` interface (new; 9.11) | QA Reviewer | team branch `toybwr/`, SPEC-TECH-001 v4 9.11, B-12.10 | review | every 9.11 row holds on the branch; no GA term or GA state in new names, docstrings or messages; frozen names unchanged | T-M4.10-5 | S | — |
| T-M4.10-16 | `toybwr/tests/test_batch_dependence.py`, the fast CALC-012 subset (new; 6.9 item 6) | Test Engineer | SPEC-TECH-001 v4 6.9 item 6; the batch set | `repo:toybwr/tests/test_batch_dependence.py` | 240 core, stored seeds and first batch, as built and reversed, against each seed alone; asserts the B-8.2 ceiling (option C bound until per-loading convergence lands); under one second | T-M4.10-5 | S | L |

### M4.2: diffusion verification complete (needs M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.2-1 | Confirm the local goal | Team Lead | milestones.md M4.2 | note | restated | T-M4.10-14 | S | — |
| T-M4.2-2 | Component spec: verification suite and sparse reference solver | Architect | SPEC-TECH-001 v4 6, 10.1 | `01-spec/components/diffusion-verification.md` | fast/slow split and the m limits set | T-M4.2-1 | S | — |
| T-M4.2-3 | Prototype: the independent sparse solver agrees with the code at m = 4, and m = 8 dense fits in memory | Test Engineer | CALC-006 v1 | `build/prototypes/sparse-ref/` and a note | agreement ≤ 1e-9 in k at m = 4; m = 8 run time and memory recorded | T-M4.2-2 | M | H |
| T-M4.2-4 | Proceed decision | Team Lead | T-M4.2-3 | record | proceed or re-scope | T-M4.2-3 | S | — |
| T-M4.2-5 | Complete CALC-006: V-01 to V-15, importing only `toybwr`; V-14 (b) cited from CALC-012 | Test Engineer | CALC-001 v2, CALC-006 v1, CALC-012, team branch | CALC-006 (v2) | 2.2 holds; every V-item meets its 6.4 rule; V-05 judged against CALC-001 v2; the 6.7 coarse-mesh numbers stated | T-M4.2-4, T-M2.6-7 | L | H |
| T-M4.2-6 | V-13 (b) on the seam `toybwr.ToyBWR._solve` | Test Engineer | CALC-006 v2, the M4.4 seam | CALC-006 (v3) | V-13 (b) passes, hot and cold, with and without warm starts | T-M4.2-5, T-M4.4-5 | S | H |
| T-M4.2-7 | Fast subset (m ≤ 4) and the fast seam V-13 in pytest | Test Engineer | CALC-006, SPEC-TECH-001 v4 10.1 | `repo:toybwr/tests/test_physics.py` (extended) | fast subset passes with `ssga` blocked; the suite stays within its budget | T-M4.2-5, T-M4.2-6 | M | L |
| T-M4.2-8 | QA rerun of CALC-006 | QA Reviewer | CALC-006 v3 | rerun record | verdicts and numbers reproduce | T-M4.2-6 | M | H |
| T-M4.2-9 | Docs fragment: coarse-mesh error in plain numbers (B-8.1) | Technical Writer | CALC-006 6.7 numbers | `docs/fragments/M4.2-coarse-mesh-error.md` | numbers match CALC-006 | T-M4.2-5 | S | — |
| T-M4.2-V | Finder confirmations | finders | M4.2 findings | status | generic | T-M4.2-8 | S | — |
| T-M4.2-11 | Accept M4.2 | Team Lead | all | done | criteria hold | T-M4.2-7, T-M4.2-8, T-M4.2-V | S | — |

### M4.3: clear errors within the time budget (F-0022 A)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.3-1 | Confirm the local goal | Team Lead | milestones.md M4.3 | note | restated | T-M4.10-14 | S | — |
| T-M4.3-2 | Component spec: checks module `toybwr/checks.py` | Architect | SPEC-TECH-001 v4 4, 3.1, 9.3 | `01-spec/components/input-checks.md` | every rule of section 4 placed; a 1D loading is a batch of one (F-0022 A) | T-M4.3-1 | S | — |
| T-M4.3-3 | Prototype: the checks alone cost ≤ 2% (R5) | Engineer | prototype checks, SPEC-TECH-001 v4 11.1, 11.2 | CALC-004 (v1, checks-alone section) | 2.2 holds; checks alone ≤ 2% at P = 75 and 100 on each core, paired | T-M4.3-2 | M | T (WT-b) |
| T-M4.3-4 | Proceed decision | Team Lead | CALC-004 v1 | record | proceed, or the Architect moves checks out of the hot path | T-M4.3-3 | S | — |
| T-M4.3-5 | Build: `toybwr/checks.py` with `ToyBWRInputError`, entry-point checks, CLI checks (4.4), `core_data_path`, "no input checks" docstrings (4.5); adapter re-export | Engineer | component spec | team branch commits | lock passes against B0; no public signature changes; isolation test passes | T-M4.3-4 | L | L |
| T-M4.3-6 | Error tests: every rule with its message; shipped files pass every load rule; `label` test; 4.7 caller inputs accepted; adapter row for `ToyBWRInputError` | Test Engineer | SPEC-TECH-001 v4 4, 9.4, component spec | `repo:toybwr/tests/test_errors.py`, `test_data_files.py` (load-rule part), `tests/test_bwr_toy_adapter.py` (row) | written from the spec before T-M4.3-5 ends; all pass | T-M4.3-2 | L | L |
| T-M4.3-7 | CALC-004: hardened vs main, same solve method, at the 11.2 entry points, paired | Engineer | CALC-004 v1, team branch, v0 export | CALC-004 (v2) | 2.2 holds; median paired cost ratio ≤ 1.10 at the 11.2 judged points; unresolved ones rerun once, then to the Team Lead | T-M4.3-5 | M | T (WT-c) |
| T-M4.3-8 | QA code review | QA Reviewer | T-M4.3-5 commits, tests | review | messages follow 4.1; no check on the hot path | T-M4.3-5, T-M4.3-6 | M | L |
| T-M4.3-9 | Docs fragment: errors and how to handle them | Technical Writer | component spec | `docs/fragments/M4.3-errors.md` | every message family has an example | T-M4.3-2 | S | — |
| T-M4.3-V | Finder confirmations | finders | M4.3 findings | status | generic | T-M4.3-8 | S | — |
| T-M4.3-11 | Accept M4.3 | Team Lead | all | done | criteria hold, including the lock and CALC-004 | T-M4.3-7, T-M4.3-8, T-M4.3-V | S | — |

### M4.4: version stamp (with saved GA results), solver seam and diagnostics; internal 1.0.0 (F-0023 B)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.4-1 | Confirm the local goal | Team Lead | milestones.md v3 M4.4 | note | restated | T-M4.10-14 | S | — |
| T-M4.4-2 | Component spec: stamp, seam, diagnostics, saved-result stamp | Architect | SPEC-TECH-001 v4 2.4, 5 (5.1 grammar, 5.7, 5.8), 9.2 | `01-spec/components/version-stamp-seam-diagnostics.md` | names and places per 5.2; seam contract; F-0023 B keys; the 5.7 changes per script; the two 5.7 checks (no `model_version` key in `ssga.run`'s summary; no pinned RRG text or JSON keys in `test_reference_ga.py`) done | T-M4.4-1 | M | — |
| T-M4.4-3 | Prototype: a seam with its own copy of the arithmetic and per-row cap flags is bit-identical | Engineer | the M3.3 seam prototype, ported to `toybwr.model` | note in `build/prototypes/solver/` | lock passes bit-identically with cap reporting on | T-M4.4-2 | S | L |
| T-M4.4-4 | Proceed decision | Team Lead | T-M4.4-3 | record | proceed | T-M4.4-3 | S | — |
| T-M4.4-5 | Build: `toybwr/version.py`, `__version__`; `ToyBWR.version`, `data_sha256`, `data_is_released`, `data_path`; `model_version` with the `.modified` suffix (5.1, 5.4); `--version` and the stderr line; `_solve` "cheb-v0" at every call site; diagnostic keys; adapter re-exports | Engineer | component spec | team branch commits | lock passes against B0; no existing key changes; isolation test passes | T-M4.4-4 | L | L |
| T-M4.4-6 | Tests: `toybwr/tests/test_version.py` (with the 5.1 grammar and the 7.6 baseline-selection rule); adapter rows for the version objects and `Problem.model_version`; data-copy guard hash check; seam fast V-13; diagnostics | Test Engineer | SPEC-TECH-001 v4 5, 7.6, 9.2, 9.4, 10 | `repo:toybwr/tests/`, `repo:tests/` | written from the spec alongside T-M4.4-5; all pass | T-M4.4-2 | M | L |
| T-M4.4-7 | QA code review | QA Reviewer | commits, tests | review | matches the component spec | T-M4.4-5, T-M4.4-6, T-M4.4-13, T-M4.4-14 | M | L |
| T-M4.4-8 | CALC-004 rerun including the diagnostics and the stamp | Engineer | CALC-004 v2 | CALC-004 (v3) | still ≤ 1.10 at the 11.2 judged points (paired); diagnostics cost stated | T-M4.4-5, T-M4.3-7 | S | T (WT-d) |
| T-M4.4-9 | Tag 1.0.0 on the team branch (internal; not merged) | Release Manager | T-M4.4-7, T-M4.4-8 | tag `1.0.0` | lock passes (both readers); suite passes | T-M4.4-7, T-M4.4-8, T-M4.3-11 | S | L |
| T-M4.4-10 | Docs fragment: version identifier, diagnostics, recording the version | Technical Writer | component spec | `docs/fragments/M4.4-version.md` | B-3.4, B-3.5, B-5.3 to B-5.9 and B-6.5 covered, through both names; the quick-start sentence of B-11.8 | T-M4.4-2 | S | — |
| T-M4.4-V | Finder confirmations | finders | M4.4 findings | status | generic | T-M4.4-7 | S | — |
| T-M4.4-12 | Accept M4.4 | Team Lead | all | done | criteria hold | T-M4.4-9, T-M4.4-V | S | — |
| T-M4.4-13 | Build: the identifier in saved GA results (new; 5.7): `make_problems` sets `p.model_version`; `run_benchmark.py` row and top-level stamps; `analyze.py` `model_versions.json`, the per-problem line, the mixed-identifier refusal and `--allow-mixed-models`; `run_reference_ga.py` JSON keys and the text line | Engineer | component spec | team branch commits | every change additive; files saved before the change load and analyse as before; `ssga/reference_ga.py` and `ssga/problems.py` unchanged | T-M4.4-5 | M | L |
| T-M4.4-14 | Tests: `tests/test_saved_results_stamp.py` (new; 5.7, 10.2) | Test Engineer | SPEC-TECH-001 v4 5.7 | `repo:tests/test_saved_results_stamp.py` | the four checks of 5.7 "Tests" written from the spec alongside T-M4.4-13; all pass | T-M4.4-2 | S | L |

Note: the 1.0.0 tag waits for M4.3 (T-M4.3-11), because 1.0.0 includes the split and the checks (5.6 step 1).

### M4.5: hot worth as internal step `2.0.0-dev.1` (needs M4.4 and M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.5-1 | Confirm the local goal | Team Lead | milestones.md v3 M4.5 | note | restated | T-M4.4-12, T-M2.6-7 | S | — |
| T-M4.5-2 | Component spec: the hot-worth step | Architect | SPEC-TECH-001 v4 5.6 step 2, 7.6, 7.7, 9.2 | `01-spec/components/hot-worth-step.md` | exactly the listed changes, in both data folders; identifier `2.0.0-dev.1`; nothing else | T-M4.5-1 | S | — |
| T-M4.5-3 | Prototype: the existing tests pass on 0.22 | Test Engineer | workspace export of the team branch with 0.22 | note | TB and TR pass unchanged, or a finding is raised | T-M4.5-2 | S | L |
| T-M4.5-4 | Proceed decision | Team Lead | T-M4.5-3 | record | proceed | T-M4.5-3 | S | — |
| T-M4.5-5 | Build: 0.16 → 0.22 in the three files of `toybwr/data/` and their copies in `ssga/data/` (same commit), `RELEASED_DATA_SHA256`, `MODEL_VERSION` `2.0.0-dev.1` | Engineer | component spec | step branch | only those changes in the diff; data-copy guard passes | T-M4.5-4 | S | L |
| T-M4.5-6 | Step baseline with the unchanged generator; both readers target it; baseline-metadata test | Test Engineer | generator, T-M4.5-5 | `repo:toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.1.npz` and `.json` | metadata cites decision #3; B0 kept | T-M4.5-5 | S | L |
| T-M4.5-7 | CALC-009 before/after report (7.7 items 1 to 7), last 1.x vs `2.0.0-dev.1` in two worktrees | Engineer | SPEC-TECH-001 v4 7.7 | `build/calcs/CALC-009-before-after-hot-worth.ipynb` | 2.2 holds; items 1 to 7 present | T-M4.5-5 | L | H |
| T-M4.5-8 | Independent check of CALC-009 | Test Engineer | CALC-009 | check record | reference-loading table and a sample of differences recomputed independently and matching | T-M4.5-7 | M | H |
| T-M4.5-9 | QA rerun of CALC-009 | QA Reviewer | CALC-009 | rerun record | reproduces | T-M4.5-7 | M | H |
| T-M4.5-10 | One-page summary of CALC-009 for the single check-in (T-M4.12-12) | Customer Liaison | CALC-009, `checkins.md` | summary in the M4.12 check-in pack | sections 1 to 7 summarised; no separate check-in (decision #12) | T-M4.5-8, T-M4.5-9 | S | — |
| T-M4.5-11 | Tell the GA developers before merge | — | — | — | **superseded** (decision #12): one notice, T-M4.12-13 | — | — | — |
| T-M4.5-12 | Tag `2.0.0-dev.1` on the team branch (internal; not merged) | Release Manager | all above | tag | lock passes against `_2.0.0-dev.1` (both readers); suite passes; the Test Engineer's existing-test confirmation (5.6) on record | T-M4.5-6, T-M4.5-8, T-M4.5-9 | S | L |
| T-M4.5-13 | Docs fragment: hot worth rationale (AC-14 item 1) | Technical Writer | CALC-005, CALC-009, SPEC-TECH-001 v4 12 | `docs/fragments/M4.5-hot-worth.md` | numbers match CALC-005 and CALC-009; manual numbers wait for the final version (T-M4.8-7) | T-M4.5-7 | M | — |
| T-M4.5-V | Finder confirmations | finders | M4.5 findings | status | generic | T-M4.5-9 | S | — |
| T-M4.5-15 | Accept M4.5 | Team Lead | all | done | criteria hold | T-M4.5-12, T-M4.5-V | S | — |

### M4.6: the selected solve method (only if T-M3.3-16 selects one)

- **Class N path:** it plugs in behind `toybwr.ToyBWR._solve`, so it starts after T-M4.4-12 (F-0132). It is 1.1.0 if tagged before T-M4.5-12; otherwise it takes the next `2.0.0-dev.N` with its own baseline (7.6). There is no before/after report, because no number moves beyond B-8.2.
- **Class S path:** it is the next internal step after M4.5, before M4.11 (SPEC-TECH-001 v4 5.6; F-0147). It has its own `2.0.0-dev.N`, baseline and CALC-010.

The method lives in `toybwr/model.py`, or in `toybwr/_solvers.py` beyond about 100 lines (2.4).

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.6-1 | Confirm the local goal and the path (N or S) | Team Lead | T-M3.3-16, M3 gate record | note | path and identifier stated | class N: T-M4.4-12; class S: T-M4.5-15 | S | — |
| T-M4.6-2 | Component spec: the method behind `_solve` | Architect | CALC-007, SPEC-TECH-001 v4 2.4, 7.5 | `01-spec/components/solver-change.md` | method, parameters, module and identifier set | T-M4.6-1 | M | — |
| T-M4.6-3 | Prototype: the port into `toybwr` reproduces the CALC-007 prototype's outputs | Engineer | the prototype method | note | bit-identical to the prototype's saved outputs on the regression cases | T-M4.6-2 | S | L |
| T-M4.6-4 | Proceed decision | Team Lead | T-M4.6-3 | record | proceed | T-M4.6-3 | S | — |
| T-M4.6-5 | Build the method behind `_solve`; `MODEL_VERSION` per the path | Engineer | component spec | step branch | existing tests pass; v0 method kept by name; isolation test passes | T-M4.6-4 | L | L |
| T-M4.6-6 | Class check, V-13 on the adversarial set | Test Engineer | `class_check.py`, CALC-006 | CALC-006 (new version) | class confirmed (float32 rule of 7.5 applied); V-13 passes | T-M4.6-5 | M | H |
| T-M4.6-7 | Re-time the final speed-up under 11.1, paired (class N: CALC-007 new version; class S: CALC-010 item 6) | Engineer | timing worker, instrumenting `toybwr.ToyBWR._solve` | notebook section | headline and grid median ratios with Q1 and Q3; P = 1 reported; rule 8 applied | T-M4.6-5 | M | T (WT-e) |
| T-M4.6-8 | Class N: 7.3 comparison and, if needed, a 7.3 (b) rebaseline with the Team Lead's approval; class S: step baseline `_2.0.0-dev.N` | Test Engineer | generator | `repo:toybwr/tests/data/` | per 7.3 or 7.6; earlier baselines kept | T-M4.6-6 | S | L |
| T-M4.6-9 | Class S only: CALC-010 before/after report (7.7 items 1 to 7) | Engineer | SPEC-TECH-001 v4 7.7 | `build/calcs/CALC-010-before-after-solver.ipynb` | 2.2 holds; items present | T-M4.6-7 | L | H |
| T-M4.6-10 | Class S only: independent check of CALC-010 | Test Engineer | CALC-010 | check record | matches | T-M4.6-9 | M | H |
| T-M4.6-11 | Class S: QA rerun of CALC-010, including timing; class N: QA rerun of the CALC-007 re-time | QA Reviewer | CALC-010 or CALC-007 | rerun record | reproduces | T-M4.6-9 or T-M4.6-7 | M | T (WT-f) |
| T-M4.6-12 | Class S only: one-page summary of CALC-010 for the single check-in | Customer Liaison | CALC-010 | summary in the M4.12 check-in pack | no separate check-in (decision #12) | T-M4.6-10, T-M4.6-11 | S | — |
| T-M4.6-13 | Tell the GA developers | — | — | — | **superseded** (decision #12): one notice, T-M4.12-13 | — | — | — |
| T-M4.6-14 | Tag the step on the team branch (1.1.0 or `2.0.0-dev.N`; internal) | Release Manager | all above | tag | lock passes against the step's baseline (both readers); suite passes | T-M4.6-8, T-M4.6-11, T-M4.6-18; class S also T-M4.6-12 | S | L |
| T-M4.6-15 | Docs fragment: solver rationale (AC-14 item 2) and the method's name (B-7.4) | Technical Writer | CALC-007, CALC-010 | `docs/fragments/M4.6-solver.md` | numbers match the notebooks | T-M4.6-7 | M | — |
| T-M4.6-V | Finder confirmations | finders | M4.6 findings | status | generic | T-M4.6-11 | S | — |
| T-M4.6-17 | Accept M4.6 | Team Lead | all | done | criteria hold | T-M4.6-14, T-M4.6-V | S | — |
| T-M4.6-18 | CALC-012 rerun on the product (new; rule R2, not worse than the replaced version) | Test Engineer | CALC-012, the batch set, the step branch | CALC-012 (new version, naming the identifier) | R2 holds; a failure is a finding to the Team Lead before the tag | T-M4.6-5 | S | L |
| T-M4.6-19 | Class S only: schedule check against M4.12 (new; R12) | Team Lead | M3 gate plan, progress | record | if the step would slip past M4, the Team Lead takes it to Pete through the Liaison before dropping it | T-M4.6-4 | S | — |

### M4.11: per-loading convergence as an internal step (conditional on M3.6)

This block runs only if T-M3.6-8 adopts per-loading convergence. It lands after M4.5, and after M4.6 if a class S method is selected (SPEC-TECH-001 v4 5.6; F-0147). It takes the next `2.0.0-dev.N` and is judged by the class S limits of 7.5. If M3.6 records option C, every task here is marked not needed at T-M3.6-8.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.11-1 | Confirm the local goal and that M4.11 applies | Team Lead | T-M3.6-8 record, M3 gate record | note | condition confirmed; method it lands on and identifier stated | T-M3.6-8, T-M4.5-15; and T-M4.6-17 if class S was selected | S | — |
| T-M4.11-2 | Component spec: per-row stopping inside `toybwr.ToyBWR._solve` for the method in place | Architect | SPEC-TECH-001 v4 2.4, 2.5, 5.6, 6.9, 7.5, 7.6, 11.7 | `01-spec/components/per-loading-convergence.md` | stopping rule, identifier, judging limits and the `test_batch_dependence.py` bound change (R3) set | T-M4.11-1 | S | — |
| T-M4.11-3 | Prototype: port the M3.6 PL variant for the method in place and run the class S check | Engineer | `build/prototypes/solver/pl-*`, `class_check.py` | note in `build/prototypes/solver/` | within class S; no cap hits | T-M4.11-2 | M | H |
| T-M4.11-4 | Proceed decision | Team Lead | T-M4.11-3 | record | proceed, or option C (T-M4.11-19) | T-M4.11-3 | S | — |
| T-M4.11-5 | Build per-row stopping; `MODEL_VERSION` next `2.0.0-dev.N`; `test_batch_dependence.py` bound tightened to the lock tolerance | Engineer (code); Test Engineer (test bound) | component spec | step branch | existing tests pass; isolation test passes | T-M4.11-4 | M | L |
| T-M4.11-6 | Class S check, V-13 on the adversarial set | Test Engineer | `class_check.py`, CALC-006 | CALC-006 (new version) | class S confirmed against the previous step; V-13 passes | T-M4.11-5 | M | H |
| T-M4.11-7 | Step baseline | Test Engineer | generator | `repo:toybwr/tests/data/bwr_toy_regression_baseline_2.0.0-dev.N.npz` and `.json` | metadata cites decision #13; earlier baselines kept | T-M4.11-6 | S | L |
| T-M4.11-8 | CALC-013 before/after report (7.7 items 1 to 5, 7 and 8), previous step vs this step in two worktrees | Engineer | SPEC-TECH-001 v4 7.7 | `build/calcs/CALC-013-before-after-per-loading-convergence.ipynb` | 2.2 holds; item 8 has the CALC-012 tables before and after; the cost filled from T-M4.11-9 | T-M4.11-5, T-M4.11-18 | L | H |
| T-M4.11-9 | Re-time the cost, paired, at the headline (11.7) | Engineer | timing worker | CALC-013 item 8 | median cost ratio with Q1 and Q3; verdict within / over / unresolved | T-M4.11-8 | M | T (WT-m) |
| T-M4.11-10 | Independent check of CALC-013 | Test Engineer | CALC-013 | check record | matches | T-M4.11-9 | M | H |
| T-M4.11-11 | QA rerun of CALC-013, including timing | QA Reviewer | CALC-013 | rerun record | reproduces | T-M4.11-9 | M | T (WT-n) |
| T-M4.11-12 | One-page summary of CALC-013 for the single check-in | Customer Liaison | CALC-013 | summary in the M4.12 check-in pack | no separate check-in (decision #12) | T-M4.11-10, T-M4.11-11, T-M4.11-19 | S | — |
| T-M4.11-13 | Tell the GA developers | — | — | — | **superseded** (decision #12): one notice, T-M4.12-13 | — | — | — |
| T-M4.11-14 | Tag the step `2.0.0-dev.N` on the team branch (internal) | Release Manager | all above | tag | lock passes against the step baseline (both readers); suite passes | T-M4.11-7, T-M4.11-11, T-M4.11-12 | S | L |
| T-M4.11-15 | Docs fragment: per-loading convergence and batch independence (B-1.9, B-8.5) | Technical Writer | component spec, CALC-013 | `docs/fragments/M4.11-per-loading-convergence.md` | numbers match the report | T-M4.11-8 | S | — |
| T-M4.11-V | Finder confirmations | finders | M4.11 findings | status | generic | T-M4.11-11 | S | — |
| T-M4.11-17 | Accept M4.11 (or record that it was dropped) | Team Lead | all | done | criteria hold, or option C recorded | T-M4.11-14 and T-M4.11-V, or T-M4.11-19 (drop) | S | — |
| T-M4.11-18 | CALC-012 rerun on the product (new; rule R3, round-off level) | Test Engineer | CALC-012, the batch set, the step branch | CALC-012 (new version, naming the identifier) | R3 holds, or a finding goes to the Team Lead | T-M4.11-5 | S | L |
| T-M4.11-19 | Keep or drop the step (new; decision #13, R12) | Team Lead | T-M4.11-6, T-M4.11-9, T-M4.11-18 results; M4.12 schedule | record | kept if class S holds, R3 holds, cost ≤ 1.05 and M4.12 is not delayed; otherwise dropped to option C, the step branch not tagged, and the Writer told (T-M4.8-5) | T-M4.11-6, T-M4.11-9, T-M4.11-18 | S | — |

### M4.12: the final model version 2.0.0 (new; decision #12)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.12-1 | Confirm the local goal; name the last internal step | Team Lead | milestones.md v3 M4.12, step records | note | last step named | T-M4.5-15; T-M4.6-17 if M4.6 ran; T-M4.11-17 if M4.11 ran | S | — |
| T-M4.12-2 | Component spec: the final version | Architect | SPEC-TECH-001 v4 5.5, 5.6 step 5, 7.6, 7.7 (CALC-014) | `01-spec/components/final-version.md` | `MODEL_VERSION` `2.0.0`; baseline `_2.0.0`; lock switch; CALC-014 contents | T-M4.12-1 | S | — |
| T-M4.12-3 | Prototype: a baseline generated from a workspace export of the last step with `MODEL_VERSION` 2.0.0 equals the last step's baseline in every number | Test Engineer | generator, last-step export | note | every array bit-identical; only metadata differs | T-M4.12-2 | S | L |
| T-M4.12-4 | Proceed decision | Team Lead | T-M4.12-3 | record | proceed | T-M4.12-3 | S | — |
| T-M4.12-5 | Build: `MODEL_VERSION` `2.0.0` (nothing else) | Engineer | component spec | team branch commit | only that change in the diff; data hashes unchanged from the last step | T-M4.12-4 | S | L |
| T-M4.12-6 | Final baseline `_2.0.0`; both readers target it; bit-identity to the last step's baseline checked before the switch | Test Engineer | generator | `repo:toybwr/tests/data/bwr_toy_regression_baseline_2.0.0.npz` and `.json` | every number equals the last step's baseline; all earlier baselines kept; existing tests pass on 2.0.0 (5.6) | T-M4.12-5 | S | L |
| T-M4.12-7 | CALC-012 rerun on the final version (standing check; F-0149) | Test Engineer | CALC-012, the batch set | CALC-012 (new version, `2.0.0`) | tables of 6.9 item 3 for the final version; the number the manual states under option C | T-M4.12-5 | S | L |
| T-M4.12-8 | CALC-014 cumulative report | Engineer | SPEC-TECH-001 v4 7.7; CALC-009, CALC-010, CALC-013; the v0 export | `build/calcs/CALC-014-final-version-report.ipynb` | 2.2 holds; items 1 to 7 for v0 vs `2.0.0`; the per-step contribution table; the CALC-012 result (T-M4.12-7); "What one rerun changes"; step reports attached | T-M4.12-6, T-M4.12-7 | L | H |
| T-M4.12-9 | CALC-014 speed-up of the final version against v0, paired (only if a solver step landed) | Engineer | timing worker | CALC-014 speed-up section | headline and grid median ratios with Q1 and Q3; P = 1 reported. Not needed if no solver step landed | T-M4.12-8 | M | T (WT-z) |
| T-M4.12-10 | Independent check of CALC-014 | Test Engineer | CALC-014 | check record | the reference-loading table and the step contributions recomputed independently and matching | T-M4.12-9 | M | H |
| T-M4.12-11 | QA rerun of CALC-014 | QA Reviewer | CALC-014 | rerun record | reproduces | T-M4.12-9 | M | T (WT-z2) if CALC-014 has a timing section; H otherwise |
| T-M4.12-12 | The single check-in with Pete: every step summary and the CALC-014 summary together | Customer Liaison | T-M4.5-10, T-M4.6-12, T-M4.11-12, CALC-014, `checkins.md` | check-in record; Pete's answer in `log/decisions.md` | Pete has seen every step report and the cumulative report before the pull request | T-M4.12-10, T-M4.12-11 | S | — |
| T-M4.12-13 | Tell the GA developers and the CPGA thread, once, before the pull request (B-8.9, 5.8) | Customer Liaison | final identifier, CALC-014 "What one rerun changes" | notice | sent once; carries the three 5.8 requests; says no internal step reached main | T-M4.12-14 | S | — |
| T-M4.12-14 | Tag `2.0.0` on the team branch | Release Manager | all above | tag `2.0.0` | lock passes against `_2.0.0` (both readers); suite passes | T-M4.12-6, T-M4.12-12 | S | L |
| T-M4.12-15 | Docs fragment: the final version for GA users (versions, batch dependence, recording the version) | Technical Writer | CALC-014, CALC-012 (final), SPEC-TECH-001 v4 12 | `docs/fragments/M4.12-final-version.md` | numbers match CALC-014 and CALC-012; internal steps not described (12) | T-M4.12-8 | S | — |
| T-M4.12-V | Finder confirmations | finders | M4.12 findings | status | generic | T-M4.12-11 | S | — |
| T-M4.12-17 | Accept M4.12 | Team Lead | all | done | M4.12 acceptance criteria hold | T-M4.12-13, T-M4.12-14, T-M4.12-V | S | — |

### M4.7: inputs traced to sources; research rationale in the manual

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.7-1 | Confirm the local goal | Team Lead | milestones.md M4.7 | note | restated | T-M3-3 | S | — |
| T-M4.7-2 | Component spec: provenance table, appendices and data `about` fields | Architect | SPEC-TECH-001 v4 8, 12; `research/literature-review.md` section 9 | `01-spec/components/provenance-and-rationale-docs.md` | structure set | T-M4.7-1 | S | — |
| T-M4.7-3 | Prototype: every B-7.1 input has a source or the plain words "assumed, no published source found" | Technical Writer, with the Researcher | `research/literature-review.md`, `research/literature-addendum-01.md`, `research/benchmarks.md` | draft provenance table | no blank row | T-M4.7-2 | S | — |
| T-M4.7-4 | Proceed decision | Team Lead | draft | record | proceed | T-M4.7-3 | S | — |
| T-M4.7-5 | Write the provenance table (B-7.1 to B-7.3), AC-12 appendix (F-0002), AC-13 CPR note (F-0001, F-0005, CALC-005), AC-14 rationale (hot worth; solver choice; CPR), CMFD wording (F-0003) | Technical Writer | sources above, `reviews/QA-CIT-002.md`, `reviews/QA-CIT-003.md`, CALC-005, CALC-007 | manual sections and appendices on the team branch | every number matches its notebook | T-M4.7-4; solver part: T-M4.6-17, or T-M3.3-16 if v0 stays | L | — |
| T-M4.7-6 | Data `about` fields | Engineer (from the Writer's text) | T-M4.7-5 | data files in `toybwr/data/` and their copies in `ssga/data/` (same commit) | data hashes unchanged (`about` is excluded); data-copy guard and lock pass | T-M4.7-5, T-M4.10-14 | S | L |
| T-M4.7-7 | Technical accuracy review | Researcher | T-M4.7-5 | review | no claim beyond its source | T-M4.7-5 | M | — |
| T-M4.7-8 | Citation check of every citation in the docs | QA Reviewer | T-M4.7-5 | QA citation record | every citation checked | T-M4.7-7 | M | — |
| T-M4.7-V | Finder confirmations: F-0001, F-0002, F-0003, F-0005 (Researcher) and new findings | Researcher; finders | findings | status | closed by their finders | T-M4.7-8 | S | — |
| T-M4.7-10 | Accept M4.7 | Team Lead | all | done | criteria hold | T-M4.7-6, T-M4.7-V | S | — |

### M4.8: user guide, manual update and glossary appendix

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.8-1 | Confirm the local goal | Team Lead | milestones.md M4.8 | note | restated | T-M3-3 | S | — |
| T-M4.8-2 | Component spec: user guide, manual and README structure | Architect | SPEC-BEH-001 v4 14, 17; SPEC-TECH-001 v4 3, 9.5, 9.11, 12, 13 | `01-spec/components/user-guide-and-manual.md` | outline set, including "From GA code", "Using the results in an optimizer" and the README rows | T-M4.8-1 | S | — |
| T-M4.8-3 | Prototype: the UC-001 section's code examples run as written | Technical Writer (draft); Test Engineer (runs them) | draft section | note | every snippet runs on the team branch, through `toybwr` and through `ssga.bwr_toy` where shown | T-M4.8-2, T-M4.4-12 | S | L |
| T-M4.8-4 | Proceed decision | Team Lead | T-M4.8-3 | record | proceed | T-M4.8-3 | S | — |
| T-M4.8-5 | User guide (UC-001 to UC-006, units for every result key, "From GA code", "Using the results in an optimizer", the quick-start diagnostic sentence, recording the version); manual describing `toybwr` for any optimizer; README rows and Quick Start; use-case appendices; Tables 6 and 7 as `toybwr` names (F-0024); batch-dependence statement (option C number from T-M4.12-7, or round-off if M4.11 landed); glossary appendix (SPEC-TECH-001 13, RES-LIT entries, this plan's terms); Pete's voice | Technical Writer | fragments of M4.1 to M4.7, M4.10 to M4.12 | docs on the team branch; `docs/glossary.md` | every result key has its unit; Tables 6 and 7 match 3.1 and 3.4; the manual does not name `ssga`; no GA words in new text (9.11); internal steps not described | T-M4.8-4 | L | — |
| T-M4.8-6 | F-0024 docstring parts; `toybwr/model.py` neutral docstring (9.11) | Engineer | `findings/F-0024.md` | code docstrings | lock passes (PATCH) | T-M4.8-4, T-M4.10-14 | S | L |
| T-M4.8-7 | Final numbers in the manual (B-8.8, B-11.2) | Technical Writer | the final version (2.0.0) | manual | every quoted number is that of 2.0.0 | T-M4.12-17 | S | — |
| T-M4.8-8 | QA review: docs against code | QA Reviewer | docs, team branch | review | names, keys, defaults and numbers match | T-M4.8-5, T-M4.8-7 | M | L |
| T-M4.8-V | Finder confirmations: F-0024 (Architect) and new findings | Architect; finders | findings | status | closed | T-M4.8-8 | S | — |
| T-M4.8-10 | Accept M4.8 | Team Lead | all | done | criteria hold | T-M4.8-V | S | — |

### M4.9: integration (last M4 work)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.9-1 | Confirm the local goal | Team Lead | milestones.md v3 M4.9 | note | restated | T-M4.1-12 to T-M4.8-10, T-M4.10-14, T-M4.12-17, and T-M4.6-17 and T-M4.11-17 if they ran | S | — |
| T-M4.9-2 | Component spec: integration test set | Architect | SPEC-TECH-001 v4 3.10 to 3.12, 5.7, 9, 10.2; `log/external/cpga-interface-usage.md` | `01-spec/components/integration.md` | test set fixed | T-M4.9-1 | S | — |
| T-M4.9-3 | Prototype: the CPGA usage of EXT-CPGA-001 as a shim test, and the CPGA branch's real calls from a fresh export | Test Engineer | EXT-CPGA-001; `build/prototypes/cpga/` re-exported (commit recorded); workspace export of the branch at `2.0.0` | shim test draft; note | both run on 2.0.0 | T-M4.9-2 | S | L |
| T-M4.9-4 | Integration tests through `ssga.bwr_toy`: reference GA, `benchmarks/` scripts, `tests/test_ssga.py`, CPGA shim (in the repository); CPGA branch calls (workspace export) | Engineer | component spec | `repo:tests/` integration tests; run note | all run unchanged on 2.0.0; saved results carry the 2.0.0 identifier | T-M4.9-3 | M | L |
| T-M4.9-5 | Full suite on 2.0.0: both lock readers against `_2.0.0`; `toybwr` tests with `ssga` not importable; import-isolation test | Test Engineer | team branch | test results | passes in ≤ 5 minutes on one core | T-M4.9-4 | S | T (WT-g) |
| T-M4.9-6 | CALC-004 rerun on 2.0.0 | Engineer | CALC-004 | CALC-004 (final) | ≤ 1.10 at the 11.2 judged points (paired) | T-M4.9-4 | S | T (WT-h) |
| T-M4.9-7 | QA review of integration | QA Reviewer | above | review | criteria met | T-M4.9-5, T-M4.9-6 | S | — |
| T-M4.9-8 | Branch ready for the single pull request | Release Manager | team branch | ready state | clean history; tags 1.0.0, every step tag and 2.0.0 present; all baselines in `toybwr/tests/data/` | T-M4.9-7 | S | — |
| T-M4.9-V | Finder confirmations | finders | M4.9 findings | status | generic | T-M4.9-7 | S | — |
| T-M4.9-10 | Accept M4.9 and hold the M4→M5 gate | Team Lead | all | gate record | M4 criteria hold; general docs exist | T-M4.9-8, T-M4.9-V | S | — |

## 7. Finder confirmations for open team findings

| Finding | Status today (from my inputs) | Finder | Confirmation task |
|---|---|---|---|
| F-0001, F-0005 | in progress (docs part in M4.7) | Researcher | T-M4.7-V |
| F-0002, F-0003 | queued for the Writer (M4.7) | Researcher | T-M4.7-V |
| F-0024 | queued for the Writer (M4.8) | Architect | T-M4.8-V |
| F-0040 | in progress | Researcher | T-M2.6-3 |
| F-0100 to F-0102 | fixes dispatched (D-0008) | Test Engineer | T-M2.6-10 (dispatched) |
| F-0082 | in progress (CALC-008) | Architect | T-M3.4-3 |
| F-0060, F-0120 | fixed-pending-confirmation | Engineer | T-M2.7-2 (dispatched) |
| F-0127 | open; CALC-011 dispatched | Architect | T-M3.3-18 |
| F-0154 | fixed in spec v4 | Engineer | T-M2.8-4 |
| F-0136 | open (spec v4) | Architect | T-M2.8-5 |
| F-0132, F-0133, F-0134 | **closed** in this version | Planner | T-M2.8-2, T-M2.8-3 (done) |
| F-0147, F-0148, F-0149 | open (this plan) | Planner | confirmed in the next plan version after the Team Lead's answer |
| F-0021, F-0022, F-0023, F-0080 (customer) | decided (#13) | Architect | T-M2.8-6 |
| F-0125, F-0126 (customer) | decided (#13) | Team Lead | T-M2-4 |
| F-0135 (customer) | open with Pete | Architect | T-M2.8-7 (no task waits for it) |

Closed, so no task: F-0004, F-0006 to F-0012, F-0020, F-0025, F-0041, F-0050 to F-0054, F-0061, F-0081, F-0110 to F-0113, F-0128.

## 8. M5 to M7 (outline)

| ID | Task | Role | Output | Done when | Depends on | Mark |
|---|---|---|---|---|---|---|
| T-M5-1 | Walk UC-001 to UC-006 from the docs alone | Beta Tester | beta report and findings | every use case walked | T-M4.9-10 | L |
| T-M5-2 | Test results | Test Engineer | test-results document | every test-plan item has a result | T-M4.9-10 | L |
| T-M5-3 | QA review of code, tests and notebooks; reruns of CALC-006, CALC-008, CALC-009, CALC-012 (final), and CALC-013 if it exists | QA Reviewer | review and rerun records | reproduces | T-M4.9-10 | H |
| T-M5-4 | QA reruns of the timing parts of CALC-007, CALC-010 if it exists, and CALC-014 if it has a timing section | QA Reviewer | rerun records | reproduces | T-M5-3 | T (one window each) |
| T-M5-5 | Fix the M5 findings | Engineer, Technical Writer, Test Engineer | fixes | each fixed; a fix that moves a number goes to the Team Lead before any change (AC-1) | T-M5-1 to T-M5-4 | L |
| T-M5-6 | Finder confirmations for every M5 finding | finders | finding status | all closed | T-M5-5 | — |
| T-M5-7 | M5→M6 gate | Team Lead | gate record | all findings closed | T-M5-6 | — |
| T-M6-1 | Walk the appendices through with Pete (glossary, AC-12, AC-13, AC-14, use-case appendices) | Customer Liaison | confirmation record | Pete confirms | T-M5-7 | — |
| T-M6-2 | Release notes and manifest | Release Manager | release notes; manifest | complete; release notes describe 2.0.0 only | T-M5-7 | — |
| T-M6-3 | Lessons appendix | Team Lead | `docs/appendices/_lessons.md` | written | T-M5-7 | — |
| T-M7-1 | Pete's sign-off | Customer Liaison | sign-off record | signed | T-M6-1 to T-M6-3 | — |
| T-M7-2 | Open the single pull request (decision #12 (2), F-0125 A) | Release Manager | pull request | opened; it is the first change to main | T-M7-1 | — |
| T-M7-3 | Tell the GA developers about the final version | — | — | **superseded**: the one notice is T-M4.12-13, before the pull request | — | — |

## 9. Findings I raised in this version

- **F-0147** (Team Lead; requirement-mismatch; minor). The step order differs between milestones.md v3 and SPEC-TECH-001 v4:
  - milestones.md v3 (section 1, M4.6, M4.11, section 3) puts per-loading convergence before a class S solver;
  - SPEC-TECH-001 v4 (2.3, 5.6) puts it after, with reasons, and says the Team Lead may revert.

  I planned on the spec's order and ask the Team Lead to align milestones.md or revert the spec at T-M2.8-8.
- **F-0148** (Team Lead; calc-notebook; minor). The M3.6 paired cost series (SPEC-TECH-001 11.7) has no notebook id. I planned it as a section of CALC-007, because 11.3 budgets it in the CALC-007 session.
- **F-0149** (Team Lead; design-concern; minor). milestones.md v3 does not carry two CALC-012 items of spec v4:
  - the batch-set file that M4.1 copies (6.9 item 2);
  - the CALC-012 rerun at M4.12 (6.9 item 5), which the D-0008 rerun list also leaves out.

  I planned both: T-M4.1-7 and T-M4.12-7.
