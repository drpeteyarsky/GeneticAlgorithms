---
id: PLAN-TASKS-001
type: task-plan
author_role: planner
milestone: M2.3
version: 1
status: in-review
owner: team
inputs: [BRIEF-001 v4, SPEC-BEH-001 v2, SPEC-TECH-001 v2, PLAN-MS-001, team roster (02-plan/team.md), D-0006]
visible_to: [team-lead, liaison, planner, architect, engineer, test-engineer, qa-reviewer, writer, researcher, beta-tester, release-manager]
---

# Task plan

## 0. About this plan (version 1)

This is the first version of the task plan. I turned each open minor milestone of `02-plan/milestones.md` (PLAN-MS-001) into tasks. The Team Lead sets the milestones; I did not change any of them.

- **Full detail:** the open work of M2 (M2.3 to M2.6 and the M2 gate), M3.1, M3.2, M3.3, M3.4 and the M3 gate.
- **Lighter detail:** M4.1 to M4.9, one block per milestone, following the five-step cycle of milestones.md section 1. I refine M4 after the M3 gate (task T-M3-2).
- **Outline:** M5, M6 and M7.

I planned on the recommended option of every open customer decision. Tasks that change if Pete picks another option carry the finding id in the **Decision** field (section 2.3 lists them).

I raised four findings while planning: F-0110 (information I do not have), F-0111 (a possible timing-rule clash in the current dispatch), F-0112 (small gaps in SPEC-TECH-001 that M3 meets), F-0113 (two M4.6 paths that no milestone covers yet). Section 9 says how each one affects this plan.

## 1. How to read a task

Each task has:

- **ID:** `T-<milestone>-<n>`.
- **Role:** only roles in `02-plan/team.md`. A finder confirmation names the finder's role where my inputs give it. Otherwise it says "finder of record" and points to F-0110.
- **Size:** S (under half a day), M (one to two days), L (three to five days). I broke down anything larger.
- **Machine mark** (timing rule, SPEC-TECH-001 11.1 and F-0061):
  - **T, timing run.** Needs the machine to itself: no other notebook, test run or computation runs while it runs.
  - **H, heavy compute.** Long or multi-threaded numerical work. It may share the machine with other H or L work, but never with a T task.
  - **L, neither (light compute).** Short test runs, small scripts and quick notebook cells. Pauses during a T task.
  - **—, neither (no compute).** Writing, review and decisions. May run at any time, including during a T task.
- **Group:** the parallel group the task runs in (section 3). Tasks in the same group may run at the same time.
- **Inputs:** documents by workspace path or by id. Repository files are marked `repo:` and are read-only before M4.1.
- **Decision:** the open customer finding the task depends on, if any.

**Terms I use** (proposed glossary entries, for the Writer to consider):

- **Timing run:** a measurement of wall-clock time that a decision rests on. It follows SPEC-TECH-001 11.1: one BLAS thread, medians, idle machine.
- **Heavy compute run:** a long or multi-threaded calculation that would disturb a timing run if it ran alongside one.
- **Parallel group:** a set of tasks that may share the machine at the same time without breaking the timing rule.
- **Timing window:** a parallel group that holds exactly one timing run and no other computation.
- **v0 export:** a read-only copy of the repository's main branch, at a recorded commit, placed in the workspace so that M3 can run today's code without writing to the repository.

## 2. Rules this plan keeps

### 2.1 From milestones.md and SPEC-TECH-001 v2

1. **Repository rule.** No M2 or M3 task writes to the repository. M3 code and data live in `build/prototypes/` and `build/calcs/` of the workspace. The first repository write is T-M4.1-5 (the team branch). M3 gets today's code from a v0 export made by `git archive` (or a fresh clone inside the workspace), not from a worktree, because a worktree writes into the repository's `.git` (F-0112, item 1).
2. **Timing rule.** Each T task is alone in its own timing window. No window holds two T tasks, and no window holds a T task together with an H or L task (section 3).
3. **Model version sequence** (SPEC-TECH-001 5.6): v0, then 1.0.0 (M4.4), then optionally 1.x for a class N solver change (M4.6), then 2.0.0 for the hot worth (M4.5), then 3.0.0 for a class S solver (M4.6). Each version that changes numbers has its own baseline, its own before/after notebook and a check-in with Pete before merge.
4. **Notebook ids are final:**
   - CALC-003: regression noise floor.
   - CALC-004: timing overhead (the 10% budget).
   - CALC-005: research addendum checks.
   - CALC-006: diffusion verification.
   - CALC-007: solver candidates.
   - CALC-008: class S derived limits.
   - CALC-009: before/after for the hot worth.
   - CALC-010: before/after for the solver.

   Each lives at `build/calcs/CALC-00n-<name>.ipynb` and follows template C13.
5. **Independent checking.**
   - The Test Engineer produces the expected values and acceptance checks for code the Engineer builds: CALC-001, CALC-005, CALC-006, CALC-008, the class checks used in CALC-007, and the checks of CALC-009 and CALC-010.
   - QA reruns every notebook that a decision or a customer-facing claim rests on: CALC-005 to CALC-010.
6. **Findings close only when their finder confirms the fix.** Section 7 lists a confirmation task for every open team finding I know of. F-0110 asks for the rest.

### 2.2 Notebook done-when, used throughout

A notebook task is done when all of the following hold:

- The notebook follows C13, with the frontmatter table in the first cell and the Conclusions cell filled in.
- `jupyter nbconvert --to notebook --execute --inplace <file>` runs it from a clean kernel without error.
- It names the repository commit (or v0 export) and the data hashes it ran on.

### 2.3 Open customer decisions and the tasks they change

| Finding | Planned on | Tasks that change if Pete picks another option |
|---|---|---|
| F-0021 batch dependence | C: document now; change later only if V-14 shows more than the B-8.2 limits | T-M3.2-5, T-M3.3-7, T-M3.3-9, all of M4.6, T-M4.8-3. If B: per-row stopping is prototyped in M3.3 and rides with a class S version in M4.6. If B and no class S method is chosen, see F-0113. |
| F-0022 single 1D loading | A: a batch of one | T-M4.3-2, T-M4.3-5, T-M4.3-6, T-M4.3-9, T-M4.8-3 |
| F-0023 silent iteration caps | B: diagnostic keys `n_solve_unconverged` and `search_converged` | T-M4.4-2, T-M4.4-3, T-M4.4-5, T-M4.4-6, T-M4.4-8 (CALC-004 rerun), T-M4.4-10, T-M4.8-3 |
| F-0080 adoption bar for a small speed-up | B: class N at 1.1x or more; class S at 1.3x or more | T-M3.3-12 only |
| Q1 alias `toybwr` | build it, optional | T-M4.4-2, T-M4.4-5, T-M4.4-6 (alias test), T-M4.4-10 |
| F-0081 brief wording on blade worth | — | T-M2-2 only (wording) |

## 3. Parallel groups and timing windows

Groups run in the order listed. A group starts when the dependencies of its tasks are met. A task marked — may run in any group. When a T window opens, everyone stops running code on the measuring machine until it closes.

| Group | Kind | Tasks (machine mark) |
|---|---|---|
| G0 (now, D-0006, set by the Team Lead) | as dispatched | A: T-M2.3-1 (—). B: T-M2.6-1 (H; T?), T-M2.6-2 (L). C: T-M3.4-1 (H). Also running: T-M2.4-1, CALC-002 (T). **See F-0111:** a T task alongside H work breaks the timing rule. |
| G1 | shared, no timing | T-M2.3-2, T-M2.3-3, T-M2.4-2, T-M2.4-3, T-M2.5-1, T-M2.6-3, T-M2.6-4, T-M2.6-6, T-M2-1 to T-M2-3 (—); T-M3.1-1 to T-M3.1-5, T-M3.1-7 (L); T-M3.4-1 continues (H); T-M3.3-8 drafting (—) |
| WT-1 (only if F-0111 says CALC-005 holds timings) | timing window | T-M2.6-5 (T). Otherwise T-M2.6-5 runs in G1 as H. |
| G2 | shared, no timing | T-M3.1-6 (H); T-M3.1-8 (—); T-M3.2-1, T-M3.2-2, T-M3.2-3 (H); T-M3.3-1 to T-M3.3-7 (L); T-M3.3-8 (L) |
| G3 | shared, no timing | T-M3.4-2 (H); T-M3.2-6 (H); T-M3.3-9 (H); T-M3.2-4, T-M3.2-5, T-M3.2-7 (—) |
| WT-2 | timing window | T-M3.3-10 (T). Alongside, only —: T-M3.4-3 |
| G4 | shared, no timing | T-M3.4-4 (H); T-M3.4-5 (—); T-M3.3-11 (L); T-M3.3-12 (—) |
| WT-3 | timing window | T-M3.3-13 (T) |
| G5 | no compute | T-M3.3-14 (—) |
| WT-4 | timing window | T-M3.3-15 (T) |
| G6 | no compute | T-M3.3-16, T-M3-1 to T-M3-3 (—) |

**M4 windows** (refined after the M3 gate):

- **Parallel streams:**
  - After M4.1, M4.2 (H), M4.3 (L) and M4.4 (L) may run in parallel. So may the documentation work of M4.7 and M4.8 (—).
  - M4.5 follows M4.4, then a class S M4.6 follows M4.5. M4.9 comes last.
- **Timing windows, one at a time and in this order:**
  - WT-a0: T-M4.1-3.
  - WT-a: T-M4.1-8.
  - WT-b: T-M4.3-3.
  - WT-c: T-M4.3-7.
  - WT-d: T-M4.4-8.
  - WT-e: T-M4.6-7.
  - WT-f: T-M4.6-11.
  - WT-g: T-M4.9-5.
  - WT-h: T-M4.9-6.
- **During any M4 window:** H work (CALC-006 runs, CALC-009, test runs) pauses.
- **M4.3 and M4.4 run alongside:** their timing tasks (WT-b, WT-c, WT-d) still go one at a time.

## 4. M2: open work up to the M2 gate

### M2.3: plan

**T-M2.3-1: Write the task plan**
- Role: Planner · Size: M · Machine: — · Group: G0
- Inputs: `00-brief/brief.md` v4, `01-spec/behaviour.md` v2, `01-spec/technical.md` v2, `02-plan/milestones.md`, `02-plan/team.md`
- Output: `02-plan/tasks.md` (this file); findings F-0110 to F-0113
- Depends on: none
- Done when: every open minor milestone has at least one task, and every task has inputs, output, done-when, depends-on and a machine mark. No group breaks the timing rule, apart from G0, which is raised as F-0111.

**T-M2.3-2: Align the check-in plan with the tasks**
- Role: Customer Liaison · Size: S · Machine: — · Group: G1
- Inputs: `02-plan/checkins.md` (exists; I did not read it), this file
- Output: `02-plan/checkins.md` (updated if needed)
- Depends on: T-M2.3-1
- Done when: `checkins.md` has one check-in for each of these tasks: T-M2-1 (M2 gate), T-M3-3 (M3 gate), T-M4.5-10 (2.0.0, before merge), T-M4.6-12 (3.0.0, before merge, if class S), and the M5, M6 and M7 gates. It also has a notice to the GA developers and the CPGA thread before each merge that changes numbers (T-M4.5-11, T-M4.6-13).

**T-M2.3-3: Review and accept the task plan**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: this file, F-0110 to F-0113
- Output: decision on PLAN-TASKS-001; triage of F-0110 to F-0113
- Depends on: T-M2.3-1
- Done when: the plan is approved or returned with notes, and F-0110 to F-0113 are triaged.

### M2.4: research and cost profile

**T-M2.4-1: Finish CALC-002, the cost profile of today's solver**
- Role: Engineer · Size: S (remaining) · Machine: T · Group: G0 (under way)
- Inputs: `build/calcs/CALC-002-solver-cost-profile.ipynb`, SPEC-TECH-001 11.1, 11.3
- Output: `build/calcs/CALC-002-solver-cost-profile.ipynb` with every C13 section and its Conclusions filled in
- Depends on: none
- Done when: the notebook done-when of 2.2 holds. Call-site counts and iteration counts are recorded as the M3.3 baseline profile. The run log shows the machine load during the timed cells (F-0111).

**T-M2.4-2: Confirm that QA's check of RES-LIT-002 v2 is on record**
- Role: QA Reviewer · Size: S · Machine: — · Group: G1
- Inputs: RES-LIT-002 v2, QA-CIT-003
- Output: a note in QA-CIT-003, or a new check if none exists
- Depends on: none
- Done when: a QA record shows that every cited claim of RES-LIT-002 v2 was checked. If the record already exists, the task closes at once.

**T-M2.4-3: Accept CALC-002 and close M2.4**
- Role: Team Lead · Size: S · Machine: — · Group: G1
- Inputs: CALC-002, T-M2.4-2 record
- Output: M2.4 marked done in `02-plan/milestones.md`
- Depends on: T-M2.4-1, T-M2.4-2
- Done when: M2.4 meets its acceptance criteria.

### M2.5: spec confirmations

**T-M2.5-1: Confirm F-0060 and F-0061 (finder)**
- Role: Engineer · Size: S · Machine: — · Group: G1
- Inputs: `findings/F-0060.md`, `findings/F-0061.md`, SPEC-TECH-001 v2 sections 11.1 to 11.3
- Output: status `closed` (or reopened with a reason) in both finding files
- Depends on: none
- Done when: both findings carry the finder's confirmation, and M2.5 can be closed by the Team Lead.

### M2.6: research numbers reproduce (full detail)

**T-M2.6-1: Build CALC-005, the research addendum checks**
- Role: Test Engineer · Size: L · Machine: H, or T if the solver-sketch part re-times RES-LIT-002's measurements (F-0111) · Group: G0 (under way, group B)
- Inputs: RES-LIT-002 v2, QA-CIT-002, `findings/F-0040.md`, SPEC-TECH-001 8.5, 8.7, 12
- Output: `build/calcs/CALC-005-research-addendum-checks.ipynb`
- Depends on: none
- Done when:
  - The notebook done-when of 2.2 holds.
  - Every number of RES-LIT-002 that a model input or a customer note uses is either reproduced or covered by a new finding. These are the hot worth 0.22 and its range 0.19 to 0.28, the interpolation to 45% void, the CPR note values (about 8.5 MWt, range 7.4 to 9.8, allowance about 1.8) and the solver-sketch numbers.
  - The Conclusions say for each number whether it reproduces.

**T-M2.6-2: Add the BM-07-2D values to CALC-001 (F-0020)**
- Role: Test Engineer · Size: M · Machine: L · Group: G0 (under way, group B)
- Inputs: `build/calcs/CALC-001-benchmark-expected-values.ipynb`, the Researcher's BM-07-2D values (F-0020), SPEC-TECH-001 6.4 (V-05)
- Output: `build/calcs/CALC-001-benchmark-expected-values.ipynb` (new version)
- Depends on: none
- Done when: CALC-001 holds the BM-07-2D FD-reference values at m = 1, 2, 4 and 8, and the analytic value, each reproduced to 1e-6 or better. It still passes its 62 earlier checks. The notebook done-when of 2.2 holds.

**T-M2.6-3: Confirm F-0040 (finder)**
- Role: Researcher · Size: S · Machine: — · Group: G1
- Inputs: CALC-005, `findings/F-0040.md`, RES-LIT-002 v2
- Output: status in `findings/F-0040.md`
- Depends on: T-M2.6-1
- Done when: the Researcher records that each RES-LIT-002 number is reproduced in CALC-005, or that its finding is open with a stated next step.

**T-M2.6-4: Confirm F-0020 (finder)**
- Role: Architect · Size: S · Machine: — · Group: G1
- Inputs: CALC-001 (new version), `findings/F-0020.md`, SPEC-TECH-001 6.4
- Output: status in `findings/F-0020.md`
- Depends on: T-M2.6-2
- Done when: the Architect records that V-05 can be judged against CALC-001's BM-07-2D values.

**T-M2.6-5: Rerun CALC-005**
- Role: QA Reviewer · Size: M · Machine: H (T and window WT-1 if F-0111 says so) · Group: G1 or WT-1
- Inputs: CALC-005
- Output: QA rerun record (review document, C0 type `review`) naming CALC-005 and its version
- Depends on: T-M2.6-1
- Done when: a clean-kernel rerun gives the same numbers to the precision the notebook states, and every Conclusion still follows from them. Any difference is raised as a finding.

**T-M2.6-6: Fix any CALC-005 finding, then have the finder confirm it (contingent)**
- Role: Test Engineer (fix); finder of record (confirm) · Size: S each · Machine: L · Group: G1
- Inputs: findings raised by T-M2.6-3 or T-M2.6-5
- Output: CALC-005 (new version); finder status in each finding
- Depends on: T-M2.6-3, T-M2.6-5
- Done when: every finding against CALC-005 is closed by its finder. If there are none, this task closes at once.

**T-M2.6-7: Accept M2.6**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: T-M2.6-3 to T-M2.6-6 records
- Output: M2.6 marked done in `02-plan/milestones.md`; the record that the hot worth 0.22 (B-7.5) and the CPR numbers (B-11.6) are now final
- Depends on: T-M2.6-3, T-M2.6-4, T-M2.6-5, T-M2.6-6
- Done when: M2.6 meets its acceptance criteria. Gates M4.2 (V-05 judgement) and M4.5.

### M2 gate

**T-M2-1: Present the M2 gate to Pete and record his answers**
- Role: Customer Liaison (presents); Team Lead (records decisions) · Size: M · Machine: — · Group: G1
- Inputs: SPEC-BEH-001 v2, RES-LIT-001 v3, RES-LIT-002 v2, `02-plan/milestones.md`, this file, `02-plan/checkins.md`, findings F-0021, F-0022, F-0023, F-0080, F-0081, brief Q1
- Output: answers recorded in `log/decisions.md`
- Depends on: T-M2.3-2, T-M2.3-3
- Done when: Pete's answer on each of F-0021, F-0022, F-0023, F-0080 and Q1 is recorded with a decision number, and his answer on F-0081 too if one is needed.

**T-M2-2: Write Pete's answers into the spec and confirm the customer findings (finder)**
- Role: Architect · Size: M · Machine: — · Group: G1
- Inputs: `log/decisions.md`, `01-spec/behaviour.md` v2, `01-spec/technical.md` v2, `00-brief/brief.md` v4
- Output: `01-spec/behaviour.md` v3 and `01-spec/technical.md` v3; status in F-0021, F-0022, F-0023, F-0080 and F-0081
- Depends on: T-M2-1
- Done when:
  - Every [pending] mark is replaced by the option Pete chose.
  - B-0.2's note on F-0081 matches brief v4. Brief v4's constraint line already names the literature-consistent hot value.
  - The Architect, as finder, records each of these customer findings as closed.
- Note: the behaviour layer changes only on these recorded decisions.

**T-M2-3: Re-plan the decision-marked tasks if Pete chose a non-recommended option**
- Role: Planner · Size: S · Machine: — · Group: G1
- Inputs: `log/decisions.md`, this file
- Output: `02-plan/tasks.md` v2 (only if needed)
- Depends on: T-M2-1
- Done when: every task in section 2.3 matches Pete's answer. If he chose every recommended option, this task closes at once.

## 5. M3: riskiest assumptions (full detail)

Shared workspace locations for M3:

- `build/prototypes/v0/`: the v0 export.
- `build/prototypes/regression/`: the B0 baseline and the lock prototype.
- `build/prototypes/adversarial/`: the stored adversarial set.
- `build/prototypes/solver/`: the solver seam and its candidates.

M4.1 copies these into the repository. The baseline file name is `bwr_toy_regression_baseline_v0.*` (SPEC-TECH-001 7.6). F-0112 item 2 asks the Architect to settle the naming against 7.3.

### M3.1: regression lock prototype (risk R3)

**T-M3.1-1: Export v0 into the workspace**
- Role: Engineer · Size: S · Machine: L · Group: G1
- Inputs: `repo:` main branch (read-only)
- Output: `build/prototypes/v0/` (a `git archive` export of main) and `build/prototypes/v0/COMMIT.txt` (commit hash, date)
- Depends on: T-M2.4-1, so that the Engineer is free and the machine is not timing
- Done when:
  - The export matches the recorded commit.
  - `python -m pytest tests/test_bwr_toy.py tests/test_reference_ga.py tests/test_ssga.py` passes inside the export.
  - `git status` in the repository shows no change.

**T-M3.1-2: Write the baseline generator prototype**
- Role: Test Engineer · Size: M · Machine: L · Group: G1
- Inputs: SPEC-TECH-001 3.4, 7.1 to 7.3, 7.6; `build/prototypes/v0/`
- Output: `build/prototypes/regression/make_bwr_regression_baseline.py`
- Depends on: T-M3.1-1
- Done when:
  - The script uses only public names that exist on main.
  - It produces every case of 7.1:
    - the three cores, each with its reference loading and seeded random loadings, in the batch order 7.1 gives;
    - the five 240-core control variants;
    - `evaluate_loading` with `fresh`;
    - `solve_core` on 5 seeded maps per core;
    - the BWR-cost and BWR-margin triples;
    - the CLI text of `--random 5 --seed 0` for each core.
  - It writes the 7.3 metadata: commit, date, Python, numpy, scipy, platform, data hashes, seeds and case list.

**T-M3.1-3: Generate B0 on v0**
- Role: Test Engineer · Size: S · Machine: L · Group: G1
- Inputs: T-M3.1-2 script, `build/prototypes/v0/`
- Output: `build/prototypes/regression/bwr_toy_regression_baseline_v0.npz` and `.json`
- Depends on: T-M3.1-2
- Done when: every case and key of 7.1 and 7.2 is present, and the metadata names the commit in `COMMIT.txt`.

**T-M3.1-4: Check that a second run of B0 is bit-identical**
- Role: Test Engineer · Size: S · Machine: L · Group: G1
- Inputs: T-M3.1-3 files
- Output: `build/prototypes/regression/b0-repeat-check.md` (first-person note with the comparison output)
- Depends on: T-M3.1-3
- Done when: a second run in a fresh process gives byte-equal arrays for every case and identical CLI text. If not, a finding goes to the Team Lead (risk R6).

**T-M3.1-5: Prototype the regression lock and show it tells a change from noise**
- Role: Test Engineer · Size: M · Machine: L · Group: G1
- Inputs: SPEC-TECH-001 7.3, 7.4, B-5.6, B-5.7; B0
- Output: `build/prototypes/regression/test_bwr_toy_regression.py` and `build/prototypes/regression/lock-sensitivity.md`
- Depends on: T-M3.1-3
- Done when:
  - With the 7.4 starting tolerances, the lock passes on v0.
  - It fails with the B-5.6 message when one data value in a workspace copy of a data file is changed.
  - It fails with the B-5.7 message (case, key, loading, largest difference, both numpy versions) on a patched v0 copy that changes the GA-path solve tolerance from 1e-6 to 1e-5.

**T-M3.1-6: Build CALC-003, the regression noise floor**
- Role: Test Engineer · Size: M · Machine: H (runs with 4 BLAS threads) · Group: G2
- Inputs: SPEC-TECH-001 7.4, B-8.2; B0; generator
- Output: `build/calcs/CALC-003-regression-noise-floor.ipynb`
- Depends on: T-M3.1-3
- Done when:
  - The notebook done-when of 2.2 holds.
  - The B0 cases are rerun with the batch order reversed, with 1 and 4 BLAS threads, and with a second numpy minor version in a workspace virtual environment where one installs.
  - Each key's lock tolerance is max(starting value, 10 × measured spread), and the Conclusions state it.
  - Every tolerance is at or below the B-8.2 ceiling, or a finding has gone to the Team Lead (risk R6).

**T-M3.1-7: Independent review of the generator**
- Role: Engineer · Size: S · Machine: L · Group: G1
- Inputs: T-M3.1-2 script, SPEC-TECH-001 7.1 to 7.3
- Output: `build/prototypes/regression/review-engineer.md`
- Depends on: T-M3.1-4
- Done when: the Engineer confirms three things:
  - the script calls only public names on main;
  - it covers every case of 7.1;
  - it needs no change to run on a branch that only adds names.

  Any gap is raised as a finding to the Test Engineer.

**T-M3.1-8: Accept M3.1**
- Role: Team Lead · Size: S · Machine: — · Group: G2
- Inputs: T-M3.1-3 to T-M3.1-7 outputs
- Output: M3.1 marked done
- Depends on: T-M3.1-4, T-M3.1-5, T-M3.1-6, T-M3.1-7
- Done when: the M3.1 acceptance criteria hold.

### M3.2: solver verification spike (risk R1, AC-3)

**T-M3.2-1: Write the adversarial-set generator**
- Role: Test Engineer · Size: L · Machine: H · Group: G2
- Inputs: SPEC-TECH-001 6.6, 8.8, 8.9; `build/prototypes/v0/`
- Output: `build/prototypes/adversarial/make_bwr_adversarial_set.py`
- Depends on: T-M3.1-1 (M3.2 may run alongside the rest of M3.1, since no timing run is active)
- Done when:
  - For each core, the script builds every set of 6.6 step 2: 300 seeded random-key loadings, the reference loading, decoupled designs, a strong checkerboard, all-fresh-periphery designs, and the 20 highest-DR loadings (5,000 random loadings, then 200 single-swap uphill steps).
  - It computes the true DR (6.6 step 1) for hot all-rods-out, hot rodded and cold stuck-rod solves. The DR search uses the solve type the Architect sets in answer to F-0112 item 3; I planned on hot all-rods-out at state 0.
  - Every random draw is seeded and the seeds are written out.

**T-M3.2-2: Generate and store the adversarial set**
- Role: Test Engineer · Size: S · Machine: H · Group: G2
- Inputs: T-M3.2-1 script
- Output: `build/prototypes/adversarial/bwr_toy_adversarial_set.npz` and `bwr_toy_adversarial_set_meta.json` (seeds, script hash, v0 commit)
- Depends on: T-M3.2-1
- Done when: the set holds candidate-id patterns per core, and a rerun from the seeds gives identical patterns.

**T-M3.2-3: Build CALC-006 v1, the diffusion verification spike**
- Role: Test Engineer · Size: L · Machine: H · Group: G2
- Inputs: SPEC-TECH-001 6.1 to 6.6, 6.9; CALC-001; the adversarial set; `build/prototypes/v0/`
- Output: `build/calcs/CALC-006-diffusion-verification.ipynb` (v1)
- Depends on: T-M3.2-2. V-05 also needs T-M2.6-2.
- Done when:
  - The notebook done-when of 2.2 holds.
  - It covers V-02, V-10, V-13 and V-14 with the pass rules of 6.4, and V-05 if CALC-001 has BM-07-2D.
    - V-13 here is part (a) only, on the adversarial set. Part (b), the seam, follows in M4.2 because v0 has no seam (F-0112 item 4).
    - V-14 runs 100 random loadings per core in cases (a) to (d).
  - The largest DR found against β is reported per core and solve type.
  - The V-14 spread is reported per result key against the B-8.2 limits.

**T-M3.2-4: Raise customer-owned findings for a physics error or a DR above β (contingent)**
- Role: Test Engineer · Size: S · Machine: — · Group: G3
- Inputs: CALC-006 v1
- Output: finding(s) with `owner: customer` and options (B-8.3, 6.6)
- Depends on: T-M3.2-3
- Done when: every V-13 failure, every DR above β and every physics error is in a customer-owned finding, and the Team Lead has paused the dependent work (M3.3 selection, M4). If there are none, CALC-006's Conclusions say so and this task closes.

**T-M3.2-5: Report the V-14 spread against F-0021**
- Role: Customer Liaison · Size: S · Machine: — · Group: G3
- Decision: F-0021
- Inputs: CALC-006 v1 V-14 results, `log/decisions.md`
- Output: a note to Pete per `checkins.md`, and a status note in `findings/F-0021.md`
- Depends on: T-M3.2-3, T-M2-1
- Done when:
  - Under option C, Pete is told the measured effect.
  - If any key exceeds the B-8.2 limits, F-0021 goes back to Pete with option B and the Planner re-plans M3.3 and M4.6.
  - Under option B, the note only reports the spread.

**T-M3.2-6: Rerun CALC-006 v1 and regenerate the adversarial set**
- Role: QA Reviewer · Size: M · Machine: H · Group: G3
- Inputs: CALC-006 v1, the T-M3.2-1 script and its seeds
- Output: QA rerun record for CALC-006 v1 and the adversarial set
- Depends on: T-M3.2-3
- Done when: a clean rerun reproduces every pass/fail verdict and the DR table, and regeneration gives an identical set.

**T-M3.2-7: Accept M3.2**
- Role: Team Lead · Size: S · Machine: — · Group: G3
- Inputs: T-M3.2-3 to T-M3.2-6 outputs
- Output: M3.2 marked done
- Depends on: T-M3.2-4, T-M3.2-5, T-M3.2-6
- Done when: the M3.2 acceptance criteria hold.

### M3.4: class S limits and rod-search amplification (risk R2, F-0082)

**T-M3.4-1: Build CALC-008 v1 on the regression loadings**
- Role: Test Engineer · Size: L · Machine: H · Group: G0 (under way, group C), continues in G1 and G2
- Inputs: SPEC-TECH-001 7.1, 7.5, 8; `findings/F-0082.md`; `repo:ssga/bwr_toy.py` and the data files (read-only, or through the v0 export)
- Output: `build/calcs/CALC-008-class-s-derived-limits.ipynb` (v1)
- Depends on: none
- Done when:
  - The notebook done-when of 2.2 holds.
  - Each derived limit in the 7.5 table is derived from the code's formulas and checked by direct perturbation at the primary limits (20 pcm and 0.5%).
  - The movement of `rod_x`, `keff_rod` and rodded powers caused by a sub-pcm solve change is measured and stated.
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
- Output: `01-spec/technical.md` (next version) with "provisional" replaced in 7.5; status in `findings/F-0082.md`
- Depends on: T-M3.4-2
- Done when:
  - The 7.5 limits match CALC-008 v2 and F-0082 is confirmed closed.
  - If the rod-search amplification exceeds the limits (R2), the Architect re-specifies class S handling of the rod search instead, and the Planner re-plans M3.3.

**T-M3.4-4: Rerun CALC-008 v2**
- Role: QA Reviewer · Size: M · Machine: H · Group: G4
- Inputs: CALC-008 v2
- Output: QA rerun record for CALC-008 v2
- Depends on: T-M3.4-2
- Done when: a clean rerun reproduces every limit and verdict.

**T-M3.4-5: Accept M3.4**
- Role: Team Lead · Size: S · Machine: — · Group: G4
- Inputs: T-M3.4-2 to T-M3.4-4 outputs
- Output: M3.4 marked done
- Depends on: T-M3.4-3, T-M3.4-4
- Done when: the M3.4 acceptance criteria hold. This gates the class S judgement in T-M3.3-11.

### M3.3: solver-speed prototype (risk R4, AC-9)

**T-M3.3-1: Build the prototype solver seam**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 2.4, 8.8, 8.9; `build/prototypes/v0/`; B0 and the lock prototype
- Output: `build/prototypes/solver/` (a copy of v0 with a private `ToyBWR._solve(which, kin, phi0, tol)` and a `_SOLVER` constant, all five call sites routed through it)
- Depends on: T-M3.1-5
- Done when:
  - With `"cheb-v0"`, the lock prototype passes against B0 with bit-identical outputs.
  - The three existing test files pass on the copy.
  - The `repo:` tree is unchanged.

**T-M3.3-2: Instrument the seam and build the timing worker**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: CALC-002 (worker design), SPEC-TECH-001 11.1, 11.3
- Output: `build/prototypes/solver/timing_worker.py`
- Depends on: T-M3.3-1, T-M2.4-1
- Done when:
  - Running one fresh process per configuration with one BLAS thread, it records, per call site, the solves, iterations, cap hits, wall times and setup cost.
  - It records the BLAS thread count actually used and the load average.
  - A smoke run with `"cheb-v0"` reproduces CALC-002's call-site counts exactly.

**T-M3.3-3: Implement candidate C1 (warm starts everywhere)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 11.4 (C1), 2.4
- Output: method `"c1"` in `build/prototypes/solver/`
- Depends on: T-M3.3-1
- Done when:
  - Warm starts are added only at the 11.4 sites, and only from the same loading.
  - Two runs give bit-identical outputs.
  - The existing tests pass on the copy.

**T-M3.3-4: Implement candidate C1a (adaptive per-loading bound)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 11.4 (C1a), 2.3, 2.4
- Output: method `"c1a"`
- Depends on: T-M3.3-3
- Done when:
  - Each row has its own β_p, capped at the model's β, with the model's β as the fallback.
  - No row's bound or stopping rule reads another row, confirmed by code review in the CALC-007 method section.
  - The output is deterministic and the existing tests pass.

**T-M3.3-5: Implement candidate C1b (float32 iteration with a float64 polish)**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 11.4 (C1b)
- Output: method `"c1b"`
- Depends on: T-M3.3-3
- Done when:
  - A float32 copy of A⁻¹ is built once at model build.
  - The float64 steps run until the float64 stopping test holds.
  - The output is deterministic and the existing tests pass.

**T-M3.3-6: Implement candidate C4 (batched Lanczos or LOBPCG)**
- Role: Engineer · Size: L · Machine: L · Group: G2
- Inputs: SPEC-TECH-001 11.4 (C4)
- Output: method `"c4"`
- Depends on: T-M3.3-3
- Done when:
  - The method uses the symmetrised operator with full re-orthogonalisation, a deterministic start, per-row stopping, and a flux rescaled to mean 1.
  - The existing tests pass.

**T-M3.3-7: Implement the combination candidates**
- Role: Engineer · Size: M · Machine: L · Group: G2
- Decision: F-0021 (if option B, also a per-row-stopping variant of each class S-capable candidate, SPEC-TECH-001 6.9)
- Inputs: T-M3.3-3 to T-M3.3-6
- Output: at least method `"c1a+c1b"`, plus any other combination the smoke runs of T-M3.3-3 to T-M3.3-6 suggest
- Depends on: T-M3.3-4, T-M3.3-5, T-M3.3-6
- Done when: each combination meets the same determinism, per-row and existing-test conditions as its parts.

**T-M3.3-8: Write the independent class checks**
- Role: Test Engineer · Size: M · Machine: — while drafting, then L · Group: G1 (drafting), G2
- Inputs: SPEC-TECH-001 7.5, B-8.2, 6.9; the B0 format; the adversarial set; CALC-008 (class S limits, when final)
- Output: `build/prototypes/solver/class_check.py`, with its own tests in `build/prototypes/solver/test_class_check.py`
- Depends on: T-M3.1-3 (format), T-M3.2-2 (set). The class S part uses the provisional limits until T-M3.4-3.
- Done when: given a candidate's saved outputs and v0's, the script reports:
  - class N, S or outside, per key, case and state;
  - cap hits and rod searches that did not converge;
  - whether counts and costs are identical;
  - the V-14 spread against v0.

  Its tests show it flags a planted 21 pcm difference and a planted 0.6% bundle-power difference.

**T-M3.3-9: Run accuracy, robustness and rank agreement for every candidate (CALC-007, accuracy sections)**
- Role: Engineer · Size: L · Machine: H · Group: G3
- Decision: F-0021 (adds the option B variants if chosen)
- Inputs: T-M3.3-3 to T-M3.3-8; the regression cases (7.1, all control variants); the adversarial set; SPEC-TECH-001 11.3 items 5 to 7, 7.7 seeds
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (accuracy, robustness and rank sections), with saved outputs per candidate in `build/prototypes/solver/outputs/`
- Depends on: T-M3.3-7, T-M3.3-8
- Done when:
  - Every candidate has a class verdict from `class_check.py` (class S marked provisional until T-M3.4-5).
  - Robustness counts are given per core.
  - The rerun V-14 spread is given.
  - Kendall tau and top-10% overlap are given for the 8-cycle P = 75 headline population and for the 300 random loadings per core.

**T-M3.3-10: Run the CALC-007 default timing grid**
- Role: Engineer · Size: L · Machine: T · Group: WT-2
- Inputs: the T-M3.3-2 worker; every candidate; SPEC-TECH-001 11.1, 11.3 (grid without the long-run cell)
- Output: `build/calcs/CALC-007-solver-candidates.ipynb` (timing sections, items 1 to 4)
- Depends on: T-M3.3-9, so that the machine is free and the candidates are final
- Done when:
  - v0 and every candidate are timed in one session, interleaved configuration by configuration.
  - Every configuration has a median, min, max and IQR, with the spread rule of 11.1 rule 3 applied.
  - Default-thread timings appear in their own table, for information only.

**T-M3.3-11: Judge class S against the final limits**
- Role: Engineer · Size: S · Machine: L · Group: G4
- Inputs: the saved outputs from T-M3.3-9; final 7.5 limits (T-M3.4-3)
- Output: CALC-007 accuracy section (updated)
- Depends on: T-M3.3-9, T-M3.4-5
- Done when: every class S verdict uses the confirmed limits and the "provisional" note is removed.

**T-M3.3-12: Select a method (provisional)**
- Role: Engineer · Size: S · Machine: — · Group: G4
- Decision: F-0080 (planned on B: class N at 1.1x or more, class S at 1.3x or more on the headline case, with the other proceed-rule conditions unchanged)
- Inputs: CALC-007, SPEC-TECH-001 11.3 proceed rule, 11.5, `log/decisions.md`
- Output: a selection draft in the CALC-007 Conclusions
- Depends on: T-M3.3-10, T-M3.3-11, T-M2-1
- Done when: the 11.5 steps are applied in order, and the draft names one candidate or "v0 stays".

**T-M3.3-13: Time the long-run cell for the selected candidate**
- Role: Engineer · Size: M · Machine: T · Group: WT-3
- Inputs: the selection draft; SPEC-TECH-001 11.3 (8 cycles, 560 and 764 cores, P = 64, 75 and 256)
- Output: CALC-007 long-run section
- Depends on: T-M3.3-12
- Done when: the long-run cell is timed for v0 and the selected candidate under 11.1, or the task is marked not needed because v0 stays.

**T-M3.3-14: Write the CALC-007 Conclusions**
- Role: Engineer · Size: S · Machine: — · Group: G5
- Inputs: all CALC-007 sections
- Output: CALC-007 final
- Depends on: T-M3.3-13
- Done when:
  - The notebook done-when of 2.2 holds.
  - The Conclusions give the selection and its class, with the evidence for every proceed-rule item, or state that v0 stays and give the timings (B-10.3).

**T-M3.3-15: Rerun CALC-007**
- Role: QA Reviewer · Size: L · Machine: T · Group: WT-4
- Inputs: CALC-007 final
- Output: QA rerun record for CALC-007
- Depends on: T-M3.3-14
- Done when, on the same machine:
  - iteration and solve counts repeat exactly;
  - every class verdict repeats;
  - every speed-up repeats within the IQR spread reported;
  - the selection under 11.5 does not change.

**T-M3.3-16: Decide whether to proceed to M4.6**
- Role: Team Lead · Size: S · Machine: — · Group: G6
- Inputs: CALC-007 final, the T-M3.3-15 record
- Output: decision record, and M3.3 marked done
- Depends on: T-M3.3-15
- Done when: the decision is one of:
  - proceed to M4.6 as class N (step 1a);
  - proceed to M4.6 as class S (step 3);
  - keep v0 and skip M4.6.

### M3 gate

**T-M3-1: Write the full-build proposal**
- Role: Team Lead · Size: M · Machine: — · Group: G6
- Inputs: M3.1 to M3.4 outputs
- Output: M3 gate proposal (the Team Lead's briefing document)
- Depends on: T-M3.1-8, T-M3.2-7, T-M3.4-5, T-M3.3-16
- Done when: the proposal states the solver result, the M4 path (with or without M4.6, and which class) and any customer-owned findings from M3.

**T-M3-2: Refine the M4 tasks**
- Role: Planner · Size: M · Machine: — · Group: G6
- Inputs: the M3 gate proposal, this file, component specs if any exist
- Output: `02-plan/tasks.md` v2, with a change summary at the top
- Depends on: T-M3-1
- Done when: every M4 task has full detail, the M4.6 path chosen at T-M3.3-16 is the only one left, and the timing windows are reconfirmed.

**T-M3-3: Present the M3 gate to Pete**
- Role: Customer Liaison · Size: S · Machine: — · Group: G6
- Inputs: the M3 gate proposal, CALC-007 Conclusions
- Output: gate record in `log/decisions.md`
- Depends on: T-M3-1
- Done when: Pete's answer is recorded. M4 starts only after it.

## 6. M4: build, verify and document (lighter detail; refined at T-M3-2)

Every M4 block runs the five-step cycle:

- **Step 1:** the Team Lead confirms the local goal.
- **Step 2:** the Architect writes the component spec in `01-spec/components/`.
- **Step 3:** someone prototypes the riskiest assumption, then the Team Lead decides whether to proceed.
- **Step 4:** build, tests, QA and a docs fragment.
- **Step 5:** each finder confirms its fixes.

The Test Engineer writes tests from the component spec alongside the build, never after it. Docs fragments go to `docs/fragments/` in the workspace (the path is my choice; F-0110). Every M4 milestone depends on T-M3-3 (the M3 gate). Every task that writes to the repository after M4.1 also depends on T-M4.1-12.

Generic step-5 task, in every block as T-M4.n-V: **Finder confirmations.**
- Role: finder of each finding raised in that milestone · Machine: — or L
- Output: each finding closed by its finder
- Done when: no finding raised in the milestone is open, other than ones the Team Lead has deferred.

### M4.1: regression lock and test suite in the repository

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.1-1 | Confirm the local goal | Team Lead | milestones.md M4.1 | note in the dispatch | goal and acceptance criteria restated | T-M3-3 | S | — |
| T-M4.1-2 | Component spec: lock and suite layout | Architect | SPEC-TECH-001 7, 10; F-0112 | `01-spec/components/regression-lock-and-suite.md` | file names (resolves F-0112 item 2), test-file split and a per-file runtime budget are set | T-M4.1-1 | S | — |
| T-M4.1-3 | Prototype: does the planned suite fit in 5 minutes on one core? | Test Engineer | the lock prototype, draft tests (workspace) | `build/prototypes/suite-timing.md` | estimated suite time on one core, with `pytest --durations` output | T-M4.1-2 | S | T (WT-a0) |
| T-M4.1-4 | Proceed decision | Team Lead | T-M4.1-3 | decision record | proceed, or re-scope tests to the notebooks | T-M4.1-3 | S | — |
| T-M4.1-5 | Create the team branch (first repository write) | Release Manager | `repo:` main, B0 commit | team branch | branch exists from the B0 commit | T-M4.1-4 | S | — |
| T-M4.1-6 | Test plan | Test Engineer | SPEC-BEH-001, SPEC-TECH-001 10, component specs | test plan (`build/test-plan.md` unless F-0110 gives another path) | every B-item that has a test is mapped to a test file | T-M4.1-2 | M | — |
| T-M4.1-7 | Move the M3 artefacts into the repository; write tests for the existing behaviour | Test Engineer | `build/prototypes/regression/`, `adversarial/`; SPEC-TECH-001 10 | `repo:tests/make_bwr_regression_baseline.py`, `tests/test_bwr_toy_regression.py`, `tests/data/` (B0, adversarial set), `tests/test_bwr_toy_physics.py`, `tests/test_bwr_toy_cycle.py` | files are committed on the team branch; B0 is byte-identical to the workspace copy; the lock uses the CALC-003 tolerances | T-M4.1-5 | L | L |
| T-M4.1-8 | Run the full suite on unchanged product code | Test Engineer | team branch | test results entry | all tests pass; total ≤ 5 minutes on one core (target 3) | T-M4.1-7 | S | T (WT-a) |
| T-M4.1-9 | QA review of the tests and the lock | QA Reviewer | T-M4.1-7 files, SPEC-TECH-001 7, 10 | review | tests match the spec; the generator is unchanged from M3.1 | T-M4.1-7 | M | L |
| T-M4.1-10 | Docs fragment: confirming the model is healthy (UC-004) | Technical Writer | B-5.1 to B-5.7 | `docs/fragments/M4.1-health-check.md` | running the suite and reading the lock messages are explained | T-M4.1-2 | S | — |
| T-M4.1-V | Finder confirmations | finders | M4.1 findings | finding status | see the generic task | T-M4.1-9 | S | — |
| T-M4.1-12 | Accept M4.1 | Team Lead | all of the above | milestone done | M4.1 acceptance criteria hold | T-M4.1-8, T-M4.1-9, T-M4.1-V | S | — |

### M4.2: diffusion verification complete (needs M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.2-1 | Confirm the local goal | Team Lead | milestones.md M4.2 | note | restated | T-M4.1-12 | S | — |
| T-M4.2-2 | Component spec: verification suite and sparse reference solver | Architect | SPEC-TECH-001 6 | `01-spec/components/diffusion-verification.md` | the fast/slow split and the m limits are set | T-M4.2-1 | S | — |
| T-M4.2-3 | Prototype: the independent sparse solver agrees with the code at m = 4, and m = 8 dense fits in memory | Test Engineer | CALC-006 v1 | `build/prototypes/sparse-ref/` and a note | agreement ≤ 1e-9 in k at m = 4; m = 8 run time and memory recorded | T-M4.2-2 | M | H |
| T-M4.2-4 | Proceed decision | Team Lead | T-M4.2-3 | record | proceed or re-scope | T-M4.2-3 | S | — |
| T-M4.2-5 | Complete CALC-006: V-01 to V-15 | Test Engineer | CALC-001, CALC-006 v1, team branch | `build/calcs/CALC-006-diffusion-verification.ipynb` (v2) | 2.2 holds; every V-item meets its 6.4 rule; V-05 is judged (needs T-M2.6-7); the coarse-mesh error numbers of 6.7 are stated | T-M4.2-4, T-M2.6-7 | L | H |
| T-M4.2-6 | V-13(b) on the seam, with the version's method | Test Engineer | CALC-006 v2, seam from M4.4 | CALC-006 (v3) | V-13(b) passes, hot and cold, with and without warm starts | T-M4.2-5, T-M4.4-5 | S | H |
| T-M4.2-7 | Fast subset (m ≤ 4) in pytest | Test Engineer | CALC-006 | `repo:tests/test_bwr_toy_physics.py` (extended) | fast subset passes; the suite stays within its budget | T-M4.2-5 | M | L |
| T-M4.2-8 | QA rerun of CALC-006 | QA Reviewer | CALC-006 v3 | rerun record | verdicts and numbers reproduce | T-M4.2-6 | M | H |
| T-M4.2-9 | Docs fragment: coarse-mesh error in plain numbers (B-8.1) | Technical Writer | CALC-006 6.7 numbers | `docs/fragments/M4.2-coarse-mesh-error.md` | numbers match CALC-006 | T-M4.2-5 | S | — |
| T-M4.2-V | Finder confirmations | finders | M4.2 findings | status | generic | T-M4.2-8 | S | — |
| T-M4.2-11 | Accept M4.2 | Team Lead | all | done | criteria hold | T-M4.2-8, T-M4.2-V | S | — |

### M4.3: clear errors within the time budget

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.3-1 | Confirm the local goal | Team Lead | milestones.md M4.3 | note | restated | T-M4.1-12 | S | — | |
| T-M4.3-2 | Component spec: checks module | Architect | SPEC-TECH-001 4, 3.1 (`core_data_path`) | `01-spec/components/input-checks.md` | every rule of section 4 is placed; the 1D rule is per Pete | T-M4.3-1, T-M2-2 | S | — | F-0022 |
| T-M4.3-3 | Prototype: the checks alone cost ≤ 2% (risk R5) | Engineer | prototype checks, CALC-004 design | `build/calcs/CALC-004-timing-overhead.ipynb` (v1, checks-alone section) | checks alone ≤ 2% at P = 75 and 100 on each core | T-M4.3-2 | M | T (WT-b) | |
| T-M4.3-4 | Proceed decision | Team Lead | CALC-004 v1 | record | proceed, or the Architect moves checks out of the hot path | T-M4.3-3 | S | — | |
| T-M4.3-5 | Build the checks: `ssga/bwr_toy_checks.py`, entry-point checks, CLI checks (4.4), `core_data_path` (B-4.2), "no input checks" docstrings (4.5) | Engineer | component spec | team branch commits | regression lock passes against B0; no public signature changes | T-M4.3-4 | L | L | F-0022 |
| T-M4.3-6 | Error tests: every rule with its message; shipped files pass every load rule; `label` test; 4.7 caller inputs accepted | Test Engineer | SPEC-TECH-001 4, component spec | `repo:tests/test_bwr_toy_errors.py` | tests written from the spec before T-M4.3-5 ends; all pass on the build | T-M4.3-2 | L | L | F-0022 |
| T-M4.3-7 | CALC-004: hardened vs main, same solve method | Engineer | CALC-004 v1, team branch, v0 | CALC-004 (v2) | hardened ≤ 1.10 × main at P = 75 and 100 on each core (medians, one thread) | T-M4.3-5 | M | T (WT-c) | |
| T-M4.3-8 | QA code review | QA Reviewer | T-M4.3-5 commits, tests | review | messages follow 4.1; no check is on the hot path | T-M4.3-5, T-M4.3-6 | M | L | |
| T-M4.3-9 | Docs fragment: errors and how to handle them (B-3.6, B-3.7, B-9.x) | Technical Writer | component spec | `docs/fragments/M4.3-errors.md` | every message family has an example | T-M4.3-2 | S | — | F-0022 |
| T-M4.3-V | Finder confirmations | finders | M4.3 findings | status | generic | T-M4.3-8 | S | — | |
| T-M4.3-11 | Accept M4.3 | Team Lead | all | done | criteria hold, including lock and CALC-004 | T-M4.3-7, T-M4.3-8, T-M4.3-V | S | — | |

### M4.4: version stamp, solver seam, diagnostics, alias; release 1.0.0

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.4-1 | Confirm the local goal | Team Lead | milestones.md M4.4 | note | restated | T-M4.1-12 | S | — | |
| T-M4.4-2 | Component spec: stamp, seam, diagnostics, alias | Architect | SPEC-TECH-001 2.4, 5, 9 | `01-spec/components/version-stamp-seam-diagnostics.md` | names and places per 5.2; seam contract; diagnostic keys per Pete | T-M4.4-1, T-M2-2 | M | — | F-0023, Q1 |
| T-M4.4-3 | Prototype: a seam with its own copy of the arithmetic and per-row cap flags is bit-identical | Engineer | the M3.3 seam prototype | note in `build/prototypes/solver/` | lock passes bit-identically with cap reporting on | T-M4.4-2 | S | L | F-0023 |
| T-M4.4-4 | Proceed decision | Team Lead | T-M4.4-3 | record | proceed | T-M4.4-3 | S | — | |
| T-M4.4-5 | Build: `MODEL_VERSION` and `__version__`, `RELEASED_DATA_SHA256`, `ToyBWR.version` and the data attributes, `model_version` (+modified), CLI `--version` and stderr line; `_solve` "cheb-v0" at every call site; diagnostic keys; `toybwr/` alias (optional) | Engineer | component spec | team branch commits | lock passes against B0; no existing key changes | T-M4.4-4 | L | L | F-0023, Q1 |
| T-M4.4-6 | Tests: `test_bwr_toy_version.py`, `test_toybwr_alias.py` (if built), seam V-13 fast subset, diagnostics | Test Engineer | SPEC-TECH-001 5, 9, 10 | `repo:tests/` | written from the spec alongside T-M4.4-5; all pass | T-M4.4-2 | M | L | F-0023, Q1 |
| T-M4.4-7 | QA code review | QA Reviewer | commits, tests | review | matches the component spec | T-M4.4-5, T-M4.4-6 | M | L | |
| T-M4.4-8 | CALC-004 rerun including the diagnostics | Engineer | CALC-004 v2 | CALC-004 (v3) | still ≤ 1.10 × main at P = 75 and 100 on each core; diagnostics cost stated | T-M4.4-5, T-M4.3-7 | S | T (WT-d) | F-0023 |
| T-M4.4-9 | Tag 1.0.0 on the team branch | Release Manager | T-M4.4-7, T-M4.4-8 | tag `1.0.0` | lock passes; suite passes | T-M4.4-7, T-M4.4-8, T-M4.3-11 | S | L | |
| T-M4.4-10 | Docs fragment: version identifier and diagnostics | Technical Writer | component spec | `docs/fragments/M4.4-version.md` | B-3.4, B-3.5, B-5.3 to B-5.8 and B-6.5 covered | T-M4.4-2 | S | — | F-0023, Q1 |
| T-M4.4-V | Finder confirmations | finders | M4.4 findings | status | generic | T-M4.4-7 | S | — | |
| T-M4.4-12 | Accept M4.4 | Team Lead | all | done | criteria hold | T-M4.4-9, T-M4.4-V | S | — | |

Note: the 1.0.0 tag waits for M4.3 (T-M4.3-11), because 1.0.0 includes the checks (SPEC-TECH-001 5.6 step 1).

### M4.5: hot worth as model version 2.0.0 (needs M4.4 and M2.6)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.5-1 | Confirm the local goal | Team Lead | milestones.md M4.5 | note | restated | T-M4.4-12, T-M2.6-7 | S | — |
| T-M4.5-2 | Component spec: the 2.0.0 change set | Architect | SPEC-TECH-001 5.6 step 2, 7.6, 7.7 | `01-spec/components/hot-worth-2.0.0.md` | exactly the listed changes; nothing else | T-M4.5-1 | S | — |
| T-M4.5-3 | Prototype: the existing tests pass on 0.22 | Test Engineer | scratch branch with 0.22 | note | TB and TR pass unchanged, or a finding is raised | T-M4.5-2 | S | L |
| T-M4.5-4 | Proceed decision | Team Lead | T-M4.5-3 | record | proceed | T-M4.5-3 | S | — |
| T-M4.5-5 | Build: 0.16 → 0.22 in all three files, `RELEASED_DATA_SHA256`, `MODEL_VERSION` 2.0.0 | Engineer | component spec | version branch | only those changes in the diff | T-M4.5-4 | S | L |
| T-M4.5-6 | B1 baseline (`_v2`) with the unchanged generator; lock now targets B1; baseline-metadata test | Test Engineer | generator, T-M4.5-5 | `repo:tests/data/bwr_toy_regression_baseline_v2.*` | metadata cites decision #3; B0 kept | T-M4.5-5 | S | L |
| T-M4.5-7 | CALC-009 before/after report (7.7), last 1.x vs 2.0.0 in two worktrees | Engineer | SPEC-TECH-001 7.7 | `build/calcs/CALC-009-before-after-hot-worth.ipynb` | 2.2 holds; sections 1 to 7 of 7.7 present | T-M4.5-5 | L | H |
| T-M4.5-8 | Independent check of CALC-009 | Test Engineer | CALC-009 | check record | reference-loading table and a sample of differences recomputed independently and matching | T-M4.5-7 | M | H |
| T-M4.5-9 | QA rerun of CALC-009 | QA Reviewer | CALC-009 | rerun record | reproduces | T-M4.5-7 | M | H |
| T-M4.5-10 | One-page summary and check-in with Pete | Customer Liaison | CALC-009, `checkins.md` | summary; Pete's answer in `log/decisions.md` | Pete has seen it before merge | T-M4.5-8, T-M4.5-9 | S | — |
| T-M4.5-11 | Tell the GA developers and the CPGA thread before merge (B-8.9) | Customer Liaison | version identifier, summary | notice | sent before T-M4.5-12 | T-M4.5-10 | S | — |
| T-M4.5-12 | Merge into the team branch and tag 2.0.0 | Release Manager | all above | tag `2.0.0` | lock passes against B1; suite passes | T-M4.5-11, T-M4.5-6 | S | L |
| T-M4.5-13 | Docs fragment: hot worth rationale (AC-14 item 1); manual numbers for 2.0.0 | Technical Writer | CALC-005, CALC-009, SPEC-TECH-001 12 | `docs/fragments/M4.5-hot-worth.md` | numbers match CALC-005 and CALC-009 | T-M4.5-7 | M | — |
| T-M4.5-V | Finder confirmations | finders | M4.5 findings | status | generic | T-M4.5-9 | S | — |
| T-M4.5-15 | Accept M4.5 | Team Lead | all | done | criteria hold | T-M4.5-12, T-M4.5-V | S | — |

### M4.6: the selected solve method (only if T-M3.3-16 selects one)

Decision: F-0021. If Pete chose option B, per-row stopping rides with a class S version here. If he chose B and no class S method is selected, no milestone holds the change (F-0113).

Class N path: lands as 1.x, MINOR version, no Pete check-in. It needs the seam from M4.4, so it can start after T-M4.4-12, not straight after M4.1 (F-0113, item 2). Class S path: lands as 3.0.0 after M4.5.

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.6-1 | Confirm the local goal and the path (N or S) | Team Lead | T-M3.3-16 | note | path stated | T-M4.4-12 (N) or T-M4.5-15 (S) | S | — |
| T-M4.6-2 | Component spec: the method behind `_solve` | Architect | CALC-007, SPEC-TECH-001 2.4, 7.5 | `01-spec/components/solver-change.md` | the method, its parameters and its module are set | T-M4.6-1 | M | — |
| T-M4.6-3 | Prototype: the product port reproduces the CALC-007 prototype's outputs | Engineer | prototype method | note | bit-identical to the prototype's saved outputs on the regression cases | T-M4.6-2 | S | L |
| T-M4.6-4 | Proceed decision | Team Lead | T-M4.6-3 | record | proceed | T-M4.6-3 | S | — |
| T-M4.6-5 | Build the method behind `_solve` (plus per-row stopping if F-0021 B) | Engineer | component spec | version branch | existing tests pass; v0 method kept by name | T-M4.6-4 | L | L |
| T-M4.6-6 | Class check, V-13 on the adversarial set, V-14 rerun | Test Engineer | `class_check.py`, CALC-006 | CALC-006 (new version) | class confirmed; V-13 passes; V-14 no worse than the replaced version | T-M4.6-5 | M | H |
| T-M4.6-7 | Re-time the final speed-up under 11.1 (class N: CALC-007 new version; class S: CALC-010 section 6) | Engineer | timing worker | notebook section | headline and grid speed-ups restated | T-M4.6-5 | M | T (WT-e) |
| T-M4.6-8 | Class N: section 7.3 comparison and, if needed, a 7.3(b) rebaseline with the Team Lead's approval; class S: B2 baseline (`_v3`) | Test Engineer | generator | `repo:tests/data/` | per 7.3 or 7.6 | T-M4.6-6 | S | L |
| T-M4.6-9 | Class S only: CALC-010 before/after report | Engineer | SPEC-TECH-001 7.7 | `build/calcs/CALC-010-before-after-solver.ipynb` | 2.2 holds; 7.7 sections 1 to 7 present | T-M4.6-7 | L | H |
| T-M4.6-10 | Class S only: independent check of CALC-010 | Test Engineer | CALC-010 | check record | matches | T-M4.6-9 | M | H |
| T-M4.6-11 | Class S: QA rerun of CALC-010 (includes timing); class N: QA rerun of the CALC-007 re-time | QA Reviewer | CALC-010 or CALC-007 | rerun record | reproduces | T-M4.6-9 or T-M4.6-7 | M | T (WT-f) |
| T-M4.6-12 | Class S only: one-page summary and check-in with Pete | Customer Liaison | CALC-010 | summary; answer recorded | before merge | T-M4.6-10, T-M4.6-11 | S | — |
| T-M4.6-13 | Class S only: tell the GA developers and the CPGA thread | Customer Liaison | summary | notice | before merge | T-M4.6-12 | S | — |
| T-M4.6-14 | Merge and tag (1.x or 3.0.0) | Release Manager | all above | tag | lock passes against the version's baseline | T-M4.6-8, T-M4.6-11, T-M4.6-13 (S) | S | L |
| T-M4.6-15 | Docs fragment: solver rationale (AC-14 item 2) and the method's name (B-7.4) | Technical Writer | CALC-007, CALC-010 | `docs/fragments/M4.6-solver.md` | numbers match the notebooks | T-M4.6-7 | M | — |
| T-M4.6-V | Finder confirmations | finders | M4.6 findings | status | generic | T-M4.6-11 | S | — |
| T-M4.6-17 | Accept M4.6 | Team Lead | all | done | criteria hold | T-M4.6-14, T-M4.6-V | S | — |

### M4.7: inputs traced to sources; research rationale in the manual

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.7-1 | Confirm the local goal | Team Lead | milestones.md M4.7 | note | restated | T-M3-3 | S | — |
| T-M4.7-2 | Component spec: provenance table, appendices and data `about` fields | Architect | SPEC-TECH-001 8, 12; RES-LIT-001 section 9 | `01-spec/components/provenance-and-rationale-docs.md` | structure set | T-M4.7-1 | S | — |
| T-M4.7-3 | Prototype: every B-7.1 input has a source or the plain words "assumed, no published source found" | Technical Writer, with the Researcher | RES-LIT-001, RES-LIT-002 | draft provenance table | no blank row | T-M4.7-2 | S | — |
| T-M4.7-4 | Proceed decision | Team Lead | draft | record | proceed | T-M4.7-3 | S | — |
| T-M4.7-5 | Write the provenance table (B-7.1, B-7.2, B-7.3), AC-12 appendix (F-0002), AC-13 CPR note (F-0005, CALC-005), AC-14 rationale (hot worth; solver choice once M3.3 and M4.6 are final; CPR), CMFD wording (F-0003) | Technical Writer | sources above, CALC-005, CALC-007 | manual sections and appendices on the team branch | every number matches its notebook | T-M4.7-4; solver part T-M4.6-17 or T-M3.3-16 | L | — |
| T-M4.7-6 | Data `about` fields | Engineer (from the Writer's text) | T-M4.7-5 | data files on the team branch | the data hashes do not change (`about` is excluded) and the lock passes | T-M4.7-5 | S | L |
| T-M4.7-7 | Technical accuracy review | Researcher | T-M4.7-5 | review | no claim beyond its source | T-M4.7-5 | M | — |
| T-M4.7-8 | Citation check of every citation in the docs | QA Reviewer | T-M4.7-5 | QA citation record | every citation checked | T-M4.7-7 | M | — |
| T-M4.7-V | Finder confirmations: F-0002, F-0003, F-0005 and new findings | finder of record (F-0110) | findings | status | closed by the finders | T-M4.7-8 | S | — |
| T-M4.7-10 | Accept M4.7 | Team Lead | all | done | criteria hold | T-M4.7-V | S | — |

### M4.8: user guide, manual update and glossary appendix

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark | Decision |
|---|---|---|---|---|---|---|---|---|---|
| T-M4.8-1 | Confirm the local goal | Team Lead | milestones.md M4.8 | note | restated | T-M3-3 | S | — | |
| T-M4.8-2 | Component spec: user guide and manual structure | Architect | SPEC-BEH-001 14, SPEC-TECH-001 3, 12, 13 | `01-spec/components/user-guide-and-manual.md` | outline set | T-M4.8-1 | S | — | |
| T-M4.8-3 | Prototype: the UC-001 section's code examples run as written | Technical Writer (draft); Test Engineer (runs them) | draft section | note | every snippet runs on the team branch | T-M4.8-2, T-M4.4-12 | S | L | F-0021, F-0022, F-0023 |
| T-M4.8-4 | Proceed decision | Team Lead | T-M4.8-3 | record | proceed | T-M4.8-3 | S | — | |
| T-M4.8-5 | User guide (UC-001 to UC-006, units for every result key), use-case appendices, Tables 6 and 7 (F-0024), glossary appendix (SPEC-TECH-001 13 + RES-LIT entries + this plan's terms), in Pete's voice | Technical Writer | fragments of M4.1 to M4.7 | docs on the team branch; `docs/glossary.md` | every result key has its unit; Tables 6 and 7 match 3.1 and 3.4 | T-M4.8-4 | L | — | |
| T-M4.8-6 | F-0024 docstring parts | Engineer | `findings/F-0024.md` | code docstrings | lock passes (PATCH) | T-M4.8-4 | S | L | |
| T-M4.8-7 | Final numbers in the manual (B-11.2) | Technical Writer | final version (M4.6 or M4.5) | manual | every quoted number is that of the final version | T-M4.6-17 or T-M4.5-15 | S | — | |
| T-M4.8-8 | QA review: docs against code | QA Reviewer | docs, team branch | review | names, keys, defaults and numbers match | T-M4.8-5, T-M4.8-7 | M | L | |
| T-M4.8-V | Finder confirmations: F-0024 (Architect) and new findings | Architect; finders | findings | status | closed | T-M4.8-8 | S | — | |
| T-M4.8-10 | Accept M4.8 | Team Lead | all | done | criteria hold | T-M4.8-V | S | — | |

### M4.9: integration (last M4 work)

| ID | Task | Role | Inputs | Output | Done when | Depends on | Size | Mark |
|---|---|---|---|---|---|---|---|---|
| T-M4.9-1 | Confirm the local goal | Team Lead | milestones.md M4.9 | note | restated | T-M4.1-12 to T-M4.8-10 | S | — |
| T-M4.9-2 | Component spec: integration test set | Architect | SPEC-TECH-001 3.10 to 3.12, EXT-CPGA-001 | `01-spec/components/integration.md` | test set fixed | T-M4.9-1 | S | — |
| T-M4.9-3 | Prototype: the CPGA usage is exercised from EXT-CPGA-001 without the CPGA branch | Test Engineer | EXT-CPGA-001 | shim test draft | runs on the final version | T-M4.9-2 | S | L |
| T-M4.9-4 | Integration tests: reference GA, `benchmarks/` scripts, `tests/test_ssga.py`, CPGA usage | Engineer | component spec | `repo:tests/` integration tests | all run unchanged on the final version | T-M4.9-3 | M | L |
| T-M4.9-5 | Full suite on the final version, with the lock against the final baseline | Test Engineer | team branch | test results | passes in ≤ 5 minutes on one core | T-M4.9-4 | S | T (WT-g) |
| T-M4.9-6 | CALC-004 rerun on the final version | Engineer | CALC-004 | CALC-004 (final) | ≤ 1.10 × main at P = 75 and 100 on each core | T-M4.9-4 | S | T (WT-h) |
| T-M4.9-7 | QA review of integration | QA Reviewer | above | review | criteria met | T-M4.9-5, T-M4.9-6 | S | — |
| T-M4.9-8 | Branch ready for the pull request | Release Manager | team branch | ready state | clean history; tags present | T-M4.9-7 | S | — |
| T-M4.9-V | Finder confirmations | finders | M4.9 findings | status | generic | T-M4.9-7 | S | — |
| T-M4.9-10 | Accept M4.9 and hold the M4→M5 gate | Team Lead | all | gate record | M4 criteria hold; general docs exist | T-M4.9-8, T-M4.9-V | S | — |

## 7. Finder confirmations for open team findings I know of

| Finding | Finder (from my inputs) | Confirmation task |
|---|---|---|
| F-0020 | Architect | T-M2.6-4 |
| F-0040 | Researcher | T-M2.6-3 |
| F-0060, F-0061 | Engineer | T-M2.5-1 |
| F-0082 | Architect | T-M3.4-3 |
| F-0024 | Architect | T-M4.8-V |
| F-0002, F-0003, F-0005 | not in my inputs (F-0110) | T-M4.7-V |
| F-0021, F-0022, F-0023, F-0080, F-0081 (customer) | Architect | T-M2-2 |
| F-0110 to F-0113 (mine) | Planner | confirmed in the next plan version after the Team Lead's triage |

F-0110 asks the Team Lead to confirm whether any other finding is still open. My inputs do not give the status of F-0006 to F-0012, F-0041, F-0050 to F-0054 or F-0025.

## 8. M5 to M7 (outline)

| ID | Task | Role | Output | Done when | Depends on | Mark |
|---|---|---|---|---|---|---|
| T-M5-1 | Walk UC-001 to UC-006 from the docs alone | Beta Tester | beta report and findings | every use case walked | T-M4.9-10 | L |
| T-M5-2 | Test results | Test Engineer | test-results document | every test-plan item has a result | T-M4.9-10 | L |
| T-M5-3 | QA review of code, tests and notebooks; reruns of CALC-006, CALC-008, CALC-009 | QA Reviewer | review and rerun records | reproduces | T-M4.9-10 | H |
| T-M5-4 | QA reruns of CALC-007 and CALC-010 (their timing parts) | QA Reviewer | rerun records | reproduces | T-M5-3 | T (one window each) |
| T-M5-5 | Fix the M5 findings | Engineer, Technical Writer, Test Engineer | fixes | each fixed | T-M5-1 to T-M5-4 | L |
| T-M5-6 | Finder confirmations for every M5 finding | finders | finding status | all closed | T-M5-5 | — |
| T-M5-7 | M5→M6 gate | Team Lead | gate record | all findings closed | T-M5-6 | — |
| T-M6-1 | Walk the appendices through with Pete (glossary, AC-12, AC-13, AC-14, use-case appendices) | Customer Liaison | confirmation record | Pete confirms | T-M5-7 | — |
| T-M6-2 | Release notes and manifest | Release Manager | release notes; manifest | complete | T-M5-7 | — |
| T-M6-3 | Lessons appendix | Team Lead | `docs/appendices/_lessons.md` | written | T-M5-7 | — |
| T-M7-1 | Pete's sign-off | Customer Liaison | sign-off record | signed | T-M6-1 to T-M6-3 | — |
| T-M7-2 | Open the pull request in the repository | Release Manager | pull request | opened | T-M7-1 | — |
| T-M7-3 | Tell the GA developers and the CPGA thread about the final version | Customer Liaison | notice | sent | T-M7-2 | — |

## 9. Findings I raised while planning

- **F-0110** (Team Lead; minor). I lack these inputs:
  - the finders of F-0002, F-0003 and F-0005;
  - the status of several older findings;
  - the workspace paths for the test plan, docs fragments and the RES-LIT documents;
  - whether M4.9 can reach the CPGA branch.

  I planned with the placeholders named above.
- **F-0111** (Team Lead; minor). In D-0006, CALC-002 (a timing run) is finishing while groups B and C run compute (CALC-008 v1, and CALC-005, whose solver-sketch part may itself be timing). That breaks SPEC-TECH-001 11.1 rule 3. I planned T-M2.6-5 so that it can move to its own window.
- **F-0112** (Architect; minor). Four gaps in SPEC-TECH-001 that M3 meets:
  1. "Separate worktree" versus the rule that M3 writes nothing to the repository.
  2. The baseline file name in 7.3 versus 7.6.
  3. Which solve type the 6.6 DR search ranks by.
  4. V-13(b) needs a seam that v0 does not have.

  I planned on the defaults stated in the tasks.
- **F-0113** (Team Lead; minor). Two M4.6 cases that milestones.md does not place:
  1. F-0021 option B with no class S method. SPEC-TECH-001 5.6 then makes it its own MAJOR step after 2.0.0, with no milestone to hold it.
  2. A class N change needs the M4.4 seam, so "any time after M4.1" in practice means after M4.4.
