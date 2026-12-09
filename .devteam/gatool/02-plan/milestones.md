---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M2
version: 3
status: approved
owner: team
inputs: [BRIEF-001, UC-001, DECISIONS, docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, F-0001, F-0002, SPEC-REV3-DELTA, SPEC-BEH-001, SPEC-TECH-001, BN-M3.1, BN-M3.2, BN-M3.3, REV-M2-spec, REV-M3-prototypes, F-0003 to F-0039, toybwr 2.1.0 at 119ea0c]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Milestones
Track: fast-track (decision #7)
Team: lean (decision #7) — roster in 02-plan/team.md (no Researcher, no Planner, no Beta Tester; Technical Writer kept)

Version 3 (D-0002). Every D-0001 assignment returned. My decisions:
- **M3.1 proceed.** The n-dimensional gene keeps `cpga` and `specpga` bit-identical (QA reran it). Conditions: F-0008 and F-0024 answered by the Architect; F-0009 by Pete.
- **M3.3 proceed.** Resume gives identical files (QA reran it). Conditions: the seed states fixed (F-0023); F-0014 and F-0015 answered by Pete.
- **M3.2 proceed with a re-measurement (new M3.2b).** The selection works on the real interface, and the presets are bit-identical on 2.0.0 and 2.1.0. But toybwr moved to 119ea0c after the measurement: a selection that holds a library type now depletes 11 steps (cap 1271.74 EFPD instead of 880.43). The cap shares behind F-0018 are therefore out of date. M3.2b repeats them on 119ea0c before M4.2 starts. This is the re-plan F-0018 calls for, not a work-around.
- **Track.** I stay on the fast track. The toybwr change is material to the numbers of a selection but not to the interface: the constructor, the attributes and the data files are unchanged, and the design already reads the window from `m.n_steps` (F-0002, technical Section 6). I checked the M3.2 code for a fixed step count and found none. The change was the one risk 1 anticipated. I tell Pete at check-in 1 and he may overrule.
- **M2 not yet accepted.** Three major findings are open on the documents (F-0023, F-0024, F-0038). The Architect revises them in D-0002, then QA confirms.
- **M4.1 starts now.** It does not depend on any customer answer. M4.2 and M4.3 wait for check-in 1.

Notebook format: Jupyter is not installed, so calculation notebooks are Markdown files with fenced code blocks and the C13 sections (house standard B0.2 item 4).

## Milestone table

| ID | Parent | Instrumental goal | Local acceptance criteria | Status |
|---|---|---|---|---|
| M2 | — | The technical design covers everything the prototype left open. | Spec revision 3 delta, `01-spec/behaviour.md` and `01-spec/technical.md` accepted by me; F-0002 answered; QA review has no open major finding (F-0023, F-0024, F-0038 fixed and confirmed); every step below has input, output and done-when; risks ranked; delta confirmed by Pete at check-in 1. | in-progress (D-0002 revision) |
| M3 | — | The project's riskiest assumptions are tested before the full build. | M3.1 to M3.3 each give a proceed or re-plan decision, after QA reran their notebooks. | in-progress (M3.2b) |
| M3.1 | M3 | The n-dimensional fresh gene keeps the defaults exact. | `cp` and `specpga` presets bit-identical to the stored 240-core runs for seeds 0 and 1; a 3-descriptor library runs. | done: proceed (D-0002) |
| M3.2 | M3 | The fuel selection works on the real 2.1.0 interface. | On a read-only checkout at a recorded commit: `ToyBWR(path, fresh_types=...)` with a Gd-only subset runs every valid combination; regions and the CP reference state from the default model; null descriptors dropped; cap share measured per selection (F-0002); one-seed 2.0.0 vs 2.1.0 identity per preset. | done at 2a4b439: proceed, with M3.2b (D-0002) |
| M3.2b | M3 | The cap shares and the preset identity hold on the toybwr commit M4 will build against. | On a read-only checkout of 119ea0c: `m.n_steps` is 11 for S1 and S2 and 7 for the default problem and for `["A", "B"]`; the generation-0 and reported-design cap shares of S1 and S2 measured again; the five presets, seed 0, bit-identical to 2.0.0 apart from the identifier-derived fields; no gatool or ssga code assumes 7 steps or 8 states (one short run of each of the 12 combinations under S1 passes); QA reran the notebook. | planned (D-0002) |
| M3.3 | M3 | Long runs survive the cloud session's 2-hour limit. | A run stopped mid-way and restarted into the same folder skips finished seeds and gives run files identical to an unbroken run; E9 still refuses another configuration. | done: proceed (D-0002) |
| M4 | — | The tool meets AC-1 to AC-9. | M4.1 to M4.6 accepted; general docs exist. | planned |
| M4.1 | M4 | The ported code is hardened and the shortcut register is settled. | Every row of technical Section 5 marked "replace" for M4.1 is done and tested; every "keep" row has its reason in the build note and a `shortcut:` comment; warnings printed once on the CLI and the Python path (F-0027); worker errors captured with exit code 1; atomic writes; E9 refuses a foreign or unreadable `run_seed*.json` (other hash or other model identifier), with the hash taken after `spe.frozen_design` is final (F-0004, F-0013, F-0023); PBPR limit in one place (`fom.PBPR_LIMIT`), with the reason that PBPR is already relative to the data file's bundle power limit (F-0028); run files and summaries are strict JSON (F-0039); repo tests and `tests/gatool` pass (AC-8); `cpga` seed 0 still bit-identical to the stored run. | in-progress (D-0002) |
| M4.2 | M4 | Fuel types are never hard-coded and the user picks them per problem. | AC-4 and AC-5 tests pass on the synthetic libraries and on the 2.1.0 library (technical Section 9 items 8, 9), under Pete's answers to F-0003, F-0009, F-0019, F-0026; the window follows the selection (11 steps on a library selection at 119ea0c); `cp` and `specpga` stay bit-identical to the stored runs on seeds 0 and 1; E12 to E16 each refused with its message. | planned (after check-in 1, M2 accepted, M3.2b) |
| M4.3 | M4 | Validation, outputs, resume and compare are complete. | One test per error and warning (AC-2); resume identity test, including the partial state of F-0023; per-type counts in run files, summaries and compare; stored A/B reader; mixed identifiers refused; figure written; cap flags and counts if Pete accepts topic (h) (F-0025); feasibility count (Δ10); summary time and resume across a code change as Pete decides (F-0015, F-0014). | planned (after check-in 1 and M4.2) |
| M4.4 | M4 | The integrated tool reproduces the presets, and the numbers are frozen. | Every preset passes S§9.1 under F-0001 option 2; the freeze record names the gatool commit, the toybwr version and git commit, the three model identifiers and the cap check (default problem and one library selection, F-0038); W1 and `verified` follow the rule of F-0020; I declare the freeze. Check-in 2 follows. | planned |
| M4.5 | M4 | The 10-seed results exist for the report. | AC-6: 12 x 10 seeds on 240, 560 and 764, plus the S§10.3 item 4 demonstrations (410 seeds, no fuel selection); one model identifier per table; every run file carries the frozen commit; compare tables written; QA reran one cell per core. | planned |
| M4.6 | M4 | The general docs exist. | User guide and programmer's manual drafts cover every CLI command, option, parameter, error, warning and module, in Pete's voice with "the developers"; the guide shows batch-map rule 3, the resume procedure, and that a selection (also `["A", "B"]`) is a different problem with its own window and identifier. | planned |
| M5 | — | The product is verified and no finding is open. | Test plan executed; QA reran the preset-match and run-matrix notebooks; all findings closed by their finders; source-listing appendices generated by script from the final code. | planned |
| M6 | — | Appendices and the report are walked through and confirmed. | Verification and performance report compiles Tables 16 to 20 and all new results; glossary appendix; lessons learned in `docs/appendices/_lessons.md`. | planned |
| M7 | — | The customer signs off the delivery. | PR 18 open with code, tests, results and docs; release notes; customer sign-off logged. | planned |

## Single task per minor milestone (lean team, no Planner)

| ID | Role | Inputs | Output | Done when |
|---|---|---|---|---|
| M2 revision | Architect | the three M2 documents, REV-M2-spec, F-0002, F-0003, F-0004, F-0008, F-0009, F-0013, F-0014, F-0015, F-0018 to F-0020, F-0023 to F-0030, F-0038, toybwr 119ea0c (read only) | revised `01-spec/` documents (version 2 each) + Resolution sections | F-0023, F-0024, F-0038 fixed; F-0008, F-0019, F-0020, F-0027, F-0029, F-0030 answered; the fuel-descriptor rules in one place (root-cause review); customer items still marked for Pete. |
| M2-QA confirm | QA Reviewer | revised M2 documents, the brief, its findings | `reviews/REV-M2-spec.md` v2 | Each QA finding confirmed or reopened; AC and OQ citations checked against the brief. |
| M3.2b | Engineer | M3.2 worktree and notebook, F-0018, F-0031 to F-0033, toybwr 119ea0c | worktree branch `proto/m3.2b`; `build/calcs/fuel_selection_window11.md`; `build/notes/M3.2b.md`; fixed notebooks | Criteria in the table above; F-0031 to F-0033 fixed. |
| M3-QA confirm | QA Reviewer | the M3.2b notebook and the three fixed notebooks | `reviews/REV-M3-prototypes.md` v2 | M3.2b headline results reproduced; F-0031 to F-0033 confirmed. |
| M4.1 | Engineer | technical Sections 3, 5, 7.1, 7.2; bundle README §4; M3.3 build note and worktree; F-0004, F-0013, F-0023, F-0027, F-0028, F-0039 | code in the repo (branch `claude/project-thread-7dl3lh`, local commits) + `build/notes/M4.1.md` | Criteria in the table above. |
| M4.2 | Engineer | technical Sections 3.2, 3.4, 3.9, 3.10; M3.1, M3.2, M3.2b prototypes and notebooks; toybwr 2.1.0 (main, or the read-only checkout at the recorded commit); Pete's answers | code + tests + `build/notes/M4.2.md` | Criteria in the table above. |
| M4.3 | Engineer | spec S§7, S§8, Δ7 to Δ10; M3.3 prototype and notebook; technical Sections 3.6, 3.7, 6, 7; Pete's answers | code + tests + `build/notes/M4.3.md` | Criteria in the table above. |
| M4.4 | Test Engineer | built code, test plan, stored 240-core results, F-0001 answer, F-0020 rule | `build/calcs/preset_match.md`, `build/calcs/toybwr_identity.md`, integration test results, `build/notes/M4.4-freeze.md` | Every preset passes; I declare the freeze. |
| M4.5 | Engineer (runs), QA spot-check | frozen code, frozen toybwr, M3.3 chunked launch procedure | `results/gatool/...` run folders + `build/calcs/run_matrix.md` + compare tables | All 410 seeds present with one model identifier per table and the frozen commit in every file; QA reran one cell per core. |
| M4.6 | Technical Writer | technical spec, behaviour layer, confirmed rev 3 spec, CLI help, use cases | `docs/general/user-guide.md`, `docs/general/programmers-manual.md` drafts | Every command, option, parameter, error, warning and module covered. |
| M5 | Test Engineer, QA Reviewer | all of the above | test results, review, generated listings | No open findings. |
| M6 | Technical Writer | results, notebooks, docs drafts | verification and performance report, glossary appendix | Appendices walked through and confirmed. |
| M7 | Release Manager | release package | PR 18, release notes | Customer sign-off. |

## Parallel work
- D-0002 group A, all in parallel: Architect (M2 revision), Engineer (M3.2b and the notebook fixes, in `/home/user/gatool-proto/`), Engineer (M4.1, in the repo working tree). They share no files.
- D-0002 group B: QA confirms M2 and M3.2b when their outputs exist.
- Check-in 1 follows group A (the delta Pete sees must carry the fixes and the M3.2b numbers).
- M4 code goes into the repo working tree, on `claude/project-thread-7dl3lh`, one Engineer at a time, committed locally (not pushed; PR 18 at M7). M4.2 follows M4.1; M4.3 follows M4.2, because both change `gatool/settings.py`.
- M4.6 starts after M4.3 and runs beside M4.4 and M4.5. M5 test-writing runs beside M4.5. Any fix after the freeze that changes numbers forces a rerun of the affected cells.

## Long-run budget

| Block | Seeds | Per seed | Wall time on 4 cores |
|---|---|---|---|
| 240 core, 12 combinations x 10 | 120 | 1 to 2 min | 0.5 to 1 h |
| 240 core, item 4 demonstrations (5 configurations x 10) | 50 | 1 to 2 min | 0.25 to 0.5 h |
| 560 and 764 cores, 12 x 10 each | 240 | 5 to 13 min | about 8 to 9 h |

No block uses a fuel selection (S§10.3, AC-6), so the 11-step window does not change this budget. Tests with a library selection run up to 1.5 times slower.

## Check-in plan (fast track)
1. **Check-in 1, after D-0002 group A returns.** Pete confirms the revised spec revision 3 delta and answers F-0003 (with F-0019 and F-0026), F-0009, F-0014, F-0015 and F-0025. He also hears the M3 outcomes, the toybwr change (11-step window under a library selection) and my decision to stay on the fast track.
2. **At M4.4 exit, before the long runs**: the numerics freeze, the toybwr version and commit frozen for every run, and the F-0001 identity check result. About 10 hours of computing starts here.
3. **M7**: sign-off (standard).
Escalations go to the customer whenever they arise.

## Risks (ranked, D-0002)
1. toybwr 2.1.0 still not on main (branch head 119ea0c, release notes written). A further change, or a merge at a later commit, may move a selection's numbers again; the identifier does not change between pre-release commits (F-0038). Mitigation: the tool reads the window from the model; record the toybwr commit; no branch-commit result enters the report; the Liaison tells me when the branch moves.
2. Pete answers F-0003, F-0009, F-0014, F-0015 or F-0025 differently from my recommendations. Effect: rules and tests of M4.2 or M4.3 change. The rules sit in single functions, and M4.2 and M4.3 have not started.
3. A selection's GA drives designs to the cap even with 11 steps (F-0018). Effect on the report: none (no selection runs in M4.5); on users: the cap flags and the guide must say so. M3.2b measures it.
4. Long runs under the 2-hour background limit (resume tested in M3.3; chunks under 2 hours).
5. Reruns after late fixes (numerics freeze at M4.4 exit).
6. Documentation volume (listings generated by script at the end of M5).

## Dependency on toybwr 2.1.0
- Built against the 2.1.0 interface, tested on a read-only checkout of `claude/project-thread-gibxdl` until it merges. From D-0002 the checkout is at 119ea0c (`/home/user/gatool-proto/toybwr-2.1.0-119ea0c`); the 2a4b439 checkout stays for the M3.2 record. toybwr is never changed.
- At 119ea0c a selection that holds a library type depletes 11 steps (decision #26 of the toybwr thread); the default problem and `["A", "B"]` keep 7.
- At M4.4 exit I record the toybwr version and commit for the runs. No run mixes versions.
- If the interface itself changes (constructor, attributes, data-file keys), I return to the standard track and re-plan M4.2.
- F-0001 closed by decision #7 (option 2).
