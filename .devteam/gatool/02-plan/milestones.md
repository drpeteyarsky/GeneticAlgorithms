---
id: PLAN-MS-001
type: plan
author_role: team-lead
milestone: M2
version: 5
status: approved
owner: team
inputs: [BRIEF-001, UC-001, DECISIONS (#1 to no. 14), docs/gatool/spec.md rev 2, .quickdev/gatool/bundle, SPEC-REV3-DELTA v3, SPEC-BEH-001 v3, SPEC-TECH-001 v3, BN-M3.1, BN-M3.2, BN-M3.3, BN-M3.2b, BN-M4.1, BN-M4.1b, REV-M2-spec v2, REV-M3-prototypes v2, REV-M4.1, F-0001 to F-0054, D-0003, toybwr 2.1.0 on main (b1a28ca) and merged into the branch (781c2a6), the accepted toybwr 2.2.0 proposal (MC-02, relayed by the Liaison; no code yet)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Milestones
Track: fast-track (decision #7), kept after the D-0004 re-plan (reasons below)
Team: lean (decision #7) — roster in 02-plan/team.md (no Researcher, no Planner, no Beta Tester; Technical Writer kept)

Version 5 (D-0004). This is a re-plan. Pete's check-in 1 answers (decisions #8 to #14) add scope, and part of it depends on toybwr 2.2.0, which another team is building.

**What Pete decided.**
- F-0009, F-0014, F-0015: as I recommended (decisions #8, #9, #10).
- F-0003 (with F-0019, F-0026): my option 1 declined (#11). The CP fresh gene becomes an **assembly loading gene**: the U-235 and Gd2O3 loading of the assembly in kg per metre of active height, scaled over every fuel type of the data file (not the selection), snapped to the chosen type with the closest loadings. Loadings come from the toybwr data file, with a per-type override in the GA configuration. A one-type problem keeps its genes and skips the fresh mutation. Two types with identical loadings get a warning that names the type that can never be picked. The `cpga` and `specpga` presets keep the old (enrichment, Gd-rod) gene as an option, so the stored verification holds (#13). Descriptors are kept and recorded, not dropped.
- F-0025: toybwr extrapolates cycle energy linearly past the depletion window; the tool uses it and flags extrapolated cycle lengths (#12, #14).
- Both toybwr parts are toybwr 2.2.0 (maintenance cycle MC-02 of the toybwr team). Accepted proposal: `u235_kg_per_m` and `gd2o3_kg_per_m` stored in every `fuel_types` record; `ToyBWR.fuel_loadings(types=None)`; A and B get a `gd2o3_wt_pct`; library ranges U-235 1.70 to 2.32 kg/m and Gd2O3 0 to 0.61 kg/m; default problem bit-identical but a new data hash, so new model identifiers. Key names may still change. No 2.2.0 code exists yet.

**My decisions.**
- **What goes ahead now** (needs nothing from toybwr 2.2.0): the M4.1 fixes (new **M4.1c**: F-0046 major, F-0047 with its duplicate F-0049, F-0052); QA's outstanding confirmations; the Architect writes every answer into the documents, version 4, including the loading-gene design (check-in 1 part 2 now covers it); two new prototypes, **M3.4** (do the presets ever reach past the window, F-0053) and **M3.5** (the loading gene, on 2.1.0 with the override table); **M4.2a** (selection, descriptors as recorded data, the reference genome over the selection, the window from the model, E13 to E16); **M4.3a** (outputs, resume, compare, summary times, feasibility count).
- **What waits for toybwr 2.2.0 on main:** **M4.1d** (merge main again; check the interface and the default-problem identity), **M4.2b** (the loading gene and the presets' old gene), **M4.3b** (extrapolation flags), and so the M4.4 freeze, check-in 2 and the long runs.
- **M4.2 is split** into M4.2a and M4.2b, and **M4.3** into M4.3a and M4.3b, so that the team is not idle while toybwr builds 2.2.0. The order in the repo working tree stays one Engineer at a time: M4.1c, M4.2a, M4.3a, then M4.1d, M4.2b, M4.3b.
- **The freeze moves to toybwr 2.2.0.** Decision #7 freezes whatever toybwr is on main, and the loading gene needs 2.2.0. So `VERIFIED_240_IDS` gets 2.2.0's 240 identifier at the freeze, not 2.1.0's; the identifiers M4.1b recorded are superseded; the F-0001 identity check compares 2.0.0 with 2.2.0, with the presets on the old gene. F-0054: the old gene must stay exactly (`enrichment_wt_pct`, `n_gd_rods`) when A and B gain a `gd2o3_wt_pct`.
- **Cap flags become extrapolation flags.** Each design carries a flag that its cycle length was extrapolated past the window (toybwr's per-loading flag if 2.2.0 provides one, as we asked; otherwise the tool's own test on the last-state k-eff, which needs no constant). `efpd_at_cap` stays only if 2.2.0 keeps a cap. Summary and compare count extrapolated designs. The freeze's cap check becomes an extrapolation check against toybwr.
- **Two customer questions** go to check-in 1 part 2: F-0050 (which gene a `cp` configuration uses outside the two presets, and so what the AC-6 matrix runs) and F-0051 (AC-4's wording no longer matches decisions #13 and #14; the Liaison drafts the amendment).
- **F-0048 decided:** W1 does not fire when a W3 change is the only failed condition (the Architect records it).
- **M4.1 acceptance:** after QA confirms F-0046 and F-0047 (and F-0052) on the M4.1c commit, and reruns `test_workers_same_result` with 4 workers, which its review could not.
- **Fast track: kept.** Version 4 said I would return to the standard track if toybwr's interface changed. It is changing, but only by addition (new keys, a new method; the constructor, the attributes and the existing keys stay), and the change is Pete's own request. The standard track would add the M2 and M3 customer gates. Pete already confirms the whole delta, loading genes included, at check-in 1 part 2, which serves as the M2 gate, and he hears the M3.4 and M3.5 outcomes with check-in 2. I return to the standard track and tell the Liaison if any of these happens: toybwr 2.2.0's interface differs from the accepted proposal beyond key names; M3.4 finds preset evaluations past the window (F-0053); M3.5 says re-plan.

Notebook format: Jupyter is not installed, so calculation notebooks are Markdown files with fenced code blocks and the C13 sections (house standard B0.2 item 4).

## Milestone table

| ID | Parent | Instrumental goal | Local acceptance criteria | Status |
|---|---|---|---|---|
| M2 | — | The technical design covers everything the prototype left open, including Pete's check-in 1 answers. | Delta, behaviour and technical version 4 accepted by me: every check-in 1 answer written in (F-0003, F-0009, F-0014, F-0015, F-0019, F-0025, F-0026), loading-gene design (F-0054), extrapolation flags, F-0048 decided, F-0050 boxed for Pete; QA review of v4 has no open major; delta and amended AC-4 (F-0051) confirmed by Pete at check-in 1 part 2. | v3 accepted (D-0003); v4 ordered (D-0004 A1) |
| M3 | — | The project's riskiest assumptions are tested before the full build. | M3.1 to M3.5 each give a proceed or re-plan decision, after QA reran their notebooks. | M3.1 to M3.3 proceed; M3.4 and M3.5 new; closes when F-0044, F-0045 are confirmed and M3.4, M3.5 are decided |
| M3.1 | M3 | The n-dimensional fresh gene keeps the defaults exact. | `cp` and `specpga` presets bit-identical to the stored 240-core runs for seeds 0 and 1; a 3-descriptor library runs. | done: proceed (D-0002) |
| M3.2 | M3 | The fuel selection works on the real 2.1.0 interface. | See version 4. | done at 2a4b439: proceed, with M3.2b (D-0002) |
| M3.2b | M3 | The cap shares and the preset identity hold on the toybwr commit M4 builds against. | See version 4. | done: proceed (D-0003); F-0044, F-0045 fixed, QA confirmation pending |
| M3.3 | M3 | Long runs survive the cloud session's 2-hour limit. | See version 4. | done: proceed (D-0002) |
| M3.4 | M3 | toybwr 2.2.0's extrapolation cannot change the presets (F-0053). | On the repo's toybwr 2.1.0 (detached worktree at the M4.1c commit or fef57b0), every evaluation of every stored seed of the five presets on the 240 default problem is counted: cycle length past the window (last-state hot ARO k-eff at or above `m.k_target`) and at the cap; the same counts for one short default-problem run of `ref` and `cp` on the 560 and 764 cores; `build/calcs/extrapolation_exposure.md` (C13); QA reran one preset's count. Proceed if every preset count is zero. | planned (D-0004 C) |
| M3.5 | M3 | The loading gene works and the presets' old gene stays exact. | In a prototype worktree on toybwr 2.1.0, with provisional loadings from the accepted 2.2.0 basis given through the per-type override: (a) the loading gene (library-wide scale, snap by loading with Pete's tie rule, one-type rule, identical-loading warning) runs the 12 combinations short on the default problem and under selections S1 and S2; (b) `cp` and `cp+spe` at defaults, 5 seeds on the 240 default problem, loading gene against old gene: F_ref, EFPD, cost and how often the never-silent step changes type, reported for F-0050; (c) the old gene pinned to (`enrichment_wt_pct`, `n_gd_rods`) gives `cpga` and `specpga` seed 0 bit-identical to the stored runs on a copy of the 240 data file where A and B carry a `gd2o3_wt_pct` (F-0054); `build/calcs/loading_gene.md` (C13); QA reran (c) and one case of (a). | planned (D-0004 D) |
| M4 | — | The tool meets AC-1 to AC-9 (AC-4 as amended, F-0051). | M4.1 to M4.6 accepted; general docs exist. | planned |
| M4.1 | M4 | The ported code is hardened and the shortcut register is settled. | Criteria of version 4, plus F-0046, F-0047 (F-0049), F-0052 closed by QA on the M4.1c commit and `test_workers_same_result` rerun with 4 workers. | built (09a58ef); QA: pass with fixes (REV-M4.1); fixes in M4.1c |
| M4.1b | M4 | The branch carries the released toybwr 2.1.0, and the W1 rule holds. | See version 4. | done (781c2a6, fef57b0; 366 passed, 4 skipped; cpga seed 0 identical in 22 fields; F-0020 closed). Its identifiers are superseded at M4.1d. |
| M4.1c | M4 | E9, the summary and compare are safe in any folder; the dirty flag covers toybwr. | `glob.escape` in `settings` (E9), `runner.write_summary` and `compare._load_folder`; tests with `[` in the folder name for E9 (folder unchanged), the summary and compare; `git_commit` over `gatool ssga toybwr` with a test that changes a file under `toybwr/`; docstrings of `runner._seed`, `runner._json` (F-0052); BN-M4.1 updated; full suite (including `test_workers_same_result`) and `toybwr/tests` pass; `cpga` seed 0 identical to the stored run in every compared number. | planned (D-0004 A2) |
| M4.1d | M4 | The branch carries toybwr 2.2.0, and its interface is the one we designed for. | origin/main with toybwr 2.2.0 merged; the Engineer records `MODEL_VERSION`, the toybwr commit, the three default-problem identifiers and the key and method names of the loadings and the extrapolation flag, and compares them with technical v4 (any difference: stop and report); full suite passes (W1 on the presets, by the F-0020 rule); `cpga` seed 0 identical to the stored run in every compared number; `fuel_loadings()` gives a value for every type of every released file. | waits for toybwr 2.2.0 on main |
| M4.2a | M4 | The user picks the fresh types per problem; fuel data is read and recorded, never hard-coded. | Technical v4 sections for the selection, `fuel.py` (types, descriptors as recorded data, loadings resolved with the override but not yet used by a gene), the reference genome over the selection with Pete's one-type rule, `spe.frozen_design` default, E13 to E16 and the other errors v4 assigns here; Section 9 tests 8 and 9 as v4 splits them; the window follows the selection (11 steps on a library selection); F-0008, F-0019, F-0042, F-0048 confirmed; `ref`, `ss`, `af`, `cpga` and `specpga` presets stay bit-identical to the stored runs on seeds 0 and 1. | planned (D-0004 E) |
| M4.2b | M4 | The CP fresh gene is the assembly loading gene; the presets keep the old gene. | As technical v4 specifies (from decision #13, F-0050 as Pete answers, F-0054): loading gene with library-wide scale and Pete's tie rule; old gene pinned to (`enrichment_wt_pct`, `n_gd_rods`) for `cpga` and `specpga`; one-type rule; identical-loading warning; override and cross-check; tests on synthetic libraries and on the repo's toybwr 2.2.0; `cpga` and `specpga` bit-identical to the stored runs on seeds 0 and 1 on 2.2.0; F-0003, F-0026, F-0054 confirmed. | after M4.1d and the M3.5 decision (D-0005) |
| M4.3a | M4 | Validation, outputs, resume and compare are complete, apart from the extrapolation flags. | Version 4's M4.3 criteria without the cap flags: one test per error and warning built so far (AC-2); resume identity test, including the partial state of F-0023; per-type counts in run files, summaries and compare; stored A/B reader; mixed identifiers refused; figure written; feasibility count (Δ10); summary times (F-0015 option 2) and resume across a code change with the commit in every run file (F-0014 option 3). | after M4.2a (D-0005) |
| M4.3b | M4 | Extrapolated cycle lengths are flagged and counted. | As technical v4 specifies (F-0025, decision #14): per-design extrapolation flag (and the extrapolated amount if toybwr gives it), the window (and cap, if any) in every run file, counts in summary and compare; the flag agrees with toybwr's own per-loading flag where 2.2.0 has one; tests on 2.2.0 and a synthetic file. | after M4.1d and M4.2b (D-0005) |
| M4.4 | M4 | The integrated tool reproduces the presets, and the numbers are frozen. | Every preset passes S§9.1 under F-0001 option 2, with toybwr 2.2.0 (or later) as the frozen version; the freeze record names the gatool commit, the toybwr version and git commit, the three 2.2.0 identifiers and the extrapolation check (technical v4 Section 8); the identity check covers the seeds M3.4 decides (one per preset if M3.4 found no evaluation past the window); `VERIFIED_240_IDS` gets 2.2.0's 240 identifier in the freeze commit; F-0047 closed; I declare the freeze. Check-in 2 follows. | after M4.3b |
| M4.5 | M4 | The 10-seed results exist for the report. | AC-6 as Pete answers F-0050: 12 x 10 seeds on 240, 560 and 764 (plus the old-gene cells if he picks option 2), the S§10.3 item 4 demonstrations; one model identifier per table; every run file carries the frozen commit; compare tables with extrapolation counts; QA reran one cell per core. | planned |
| M4.6 | M4 | The general docs exist. | Version 4's criteria, plus: the loading gene, the override table, the old gene of the presets, the identical-loading warning, extrapolated cycle lengths and their flags. | planned |
| M5 | — | The product is verified and no finding is open. | Test plan executed; QA reran the preset-match and run-matrix notebooks; all findings closed by their finders; source-listing appendices generated by script from the final code. | planned |
| M6 | — | Appendices and the report are walked through and confirmed. | Verification and performance report compiles Tables 16 to 20 and all new results; glossary appendix; lessons learned in `docs/appendices/_lessons.md`. | planned |
| M7 | — | The customer signs off the delivery. | PR 18 open with code, tests, results and docs; release notes; customer sign-off logged. | planned |

## Single task per minor milestone (lean team, no Planner)

Rows of tasks already done are in version 4.

| ID | Role | Inputs | Output | Done when |
|---|---|---|---|---|
| M2 v4 | Architect | delta, behaviour, technical v3; decision log #8 to #14; the accepted toybwr 2.2.0 proposal (in D-0004); F-0003, F-0009, F-0014, F-0015, F-0019, F-0025, F-0026, F-0048, F-0050, F-0051, F-0053, F-0054 | the three documents v4; Resolutions | Every answer written in; loading-gene and extrapolation-flag design specified with the 2.2.0 names marked provisional; F-0050 boxed; F-0048, F-0054 fixed; Section 4 and 9 split as this plan. |
| M2-QA v4 | QA Reviewer | the three v4 documents, the decision log, the brief, REV-M2-spec | REV-M2-spec v3 | Each decision is written in as Pete gave it; no new behaviour without a source; no open major. |
| M4.1c | Engineer | F-0046, F-0047, F-0049, F-0052; REV-M4.1; BN-M4.1, BN-M4.1b; repo working tree | one commit on the branch; BN-M4.1 v2 (or BN-M4.1c) | Criteria in the table above. |
| QA confirmations | QA Reviewer | F-0043, F-0044, F-0045 (D-0003 group B); then F-0046, F-0047, F-0052 on the M4.1c commit | finding updates; dated paragraphs in REV-M2-spec, REV-M3-prototypes, REV-M4.1 | Each closed or reopened. |
| M3.4 | Engineer | F-0053; technical Sections 1 (fact 3), 6, 8; the repo's toybwr 2.1.0 (worktree); results/ of the five presets | `build/calcs/extrapolation_exposure.md`; `build/notes/M3.4.md` | Criteria in the table above. |
| M3.5 | Engineer | technical v4 (loading gene); decision #13; F-0050, F-0054; M3.1, M3.2b prototypes | branch `proto/m3.5`; `build/calcs/loading_gene.md`; `build/notes/M3.5.md` | Criteria in the table above. |
| M4.2a | Engineer | technical v4; behaviour v4; delta v4; prototypes M3.1, M3.2, M3.2b; repo after M4.1c | commits; `build/notes/M4.2a.md` | Criteria in the table above. |
| M4.3a, M4.1d, M4.2b, M4.3b | Engineer | from D-0005 | code, tests, build notes | Criteria in the table above. |
| Test plan | Test Engineer | brief (AC-4 as amended), use cases, confirmed delta v4, behaviour v4, technical v4 Section 9, plan v5 | `tests/test-plan.md` | Every AC, behaviour row and use case has a test or check with its milestone. |
| M4.4, M4.5, M4.6, M5, M6, M7 | as version 4 | as version 4, on toybwr 2.2.0 | as version 4 | as version 4 |

## Parallel work
- D-0004 group A, now, in parallel: Architect (M2 v4, documents only), Engineer (M4.1c, the repo working tree, alone there), QA Reviewer (confirm F-0043, reading only).
- Group B, after M4.1c returns, with no other agent computing: QA reruns the timing cell for F-0044 and F-0045, then confirms F-0046, F-0047 and F-0052 on the M4.1c commit, with the full suite and `test_workers_same_result` (4 workers).
- Group C, after group B: Engineer M3.4 in a detached worktree under `/home/user/gatool-proto/` (2 workers).
- Group D, after group A's Architect and group B: Engineer M3.5 in `/home/user/gatool-proto/m3.5` (2 workers), beside M3.4.
- Group E, after group A's Architect and group B (M4.1 accepted): Engineer M4.2a in the repo working tree. QA M2-QA v4 beside it.
- Check-in 1 part 2: after group A's Architect returns. Group F (test plan): after Pete confirms.
- D-0005 (from me): when M3.4, M3.5 and M4.2a return, and when toybwr 2.2.0 is on main.
- M4 code goes into the repo working tree on `claude/project-thread-7dl3lh`, one Engineer at a time: M4.1c, M4.2a, M4.3a, M4.1d, M4.2b, M4.3b. The Engineer commits only the paths named (and, in M4.1d, the merge commit); the Liaison pushes. PR 18 at M7.
- M4.6 starts after M4.3b and runs beside M4.4 and M4.5. M5 test-writing runs beside M4.5. Any fix after the freeze that changes numbers forces a rerun of the affected cells.

## Long-run budget

| Block | Seeds | Per seed | Wall time on 4 cores |
|---|---|---|---|
| 240 core, 12 combinations x 10 | 120 | 1 to 2 min | 0.5 to 1 h |
| 240 core, item 4 demonstrations (5 configurations x 10) | 50 | 1 to 2 min | 0.25 to 0.5 h |
| 560 and 764 cores, 12 x 10 each | 240 | 5 to 13 min | about 8 to 9 h |
| Only if Pete picks F-0050 option 2: `cp` and `cp+spe` with the old gene on the three cores | 60 | 1 to 13 min | about 2 h |

No block uses a fuel selection (S§10.3, AC-6). Linear extrapolation adds no depletion step, so it does not change these times; M3.4 and M4.4 confirm it.

## Check-in plan (fast track)
1. **Check-in 1, in two parts.**
   - Part 1: answered (decisions #8 to #14).
   - Part 2 (after the Architect's version 4): Pete confirms the delta as a whole, now including the loading gene and the extrapolation flags as his answers wrote them; answers F-0050 (the default gene and the AC-6 matrix); confirms the amended AC-4 (F-0051). For information: M4.1 reviewed (one major fixed in M4.1c), toybwr 2.1.0 merged into our branch, the work that waits for toybwr 2.2.0, the freeze moving to 2.2.0, and that the fast track stays.
2. **At M4.4 exit, before the long runs:** the numerics freeze on toybwr 2.2.0, the F-0001 identity result, the M3.4 and M3.5 outcomes. About 10 hours of computing starts here (about 12 with F-0050 option 2).
3. **M7:** sign-off.
Escalations go to the customer whenever they arise.

## Risks (ranked, D-0004)
1. **toybwr 2.2.0 is late, or its interface differs from the accepted proposal.** Effect: M4.1d, M4.2b, M4.3b, the freeze and the long runs wait; M4.2b reworks names. Mitigation: everything else goes first (M4.1c, M4.2a, M4.3a, M3.4, M3.5); the v4 spec marks the 2.2.0 names provisional and M4.1d checks them; the per-type override lets M3.5 run on 2.1.0. Trigger: return to the standard track if the interface differs beyond key names.
2. **Extrapolation changes preset evaluations** (F-0053), so the F-0001 identity check fails on 2.2.0. Mitigation: M3.4 counts it on 2.1.0 now. If any preset evaluation is past the window, I take it to Pete with options before M4.2b.
3. **Pete answers F-0050 or F-0051 differently, or late.** Effect: M4.2b's defaults and the M4.5 matrix change. M4.2b has not started, and the gene choice is one setting.
4. **The loading gene searches worse than the old gene** on the default problem, or the library-wide scale is too coarse for close types. Mitigation: M3.5 (b) measures it before M4.2b; the result goes to Pete with F-0050.
5. **toybwr changes on main again after 2.2.0.** The freeze records the toybwr commit; the dirty flag covers `toybwr/` (F-0047).
6. Long runs under the 2-hour background limit (resume tested in M3.3; chunks under 2 hours).
7. Reruns after late fixes (numerics freeze at M4.4 exit).
8. Documentation volume (listings generated by script at the end of M5).

## Dependency on toybwr
- toybwr 2.1.0 is on main (b1a28ca) and in our branch (781c2a6, M4.1b). M4.1c, M4.2a, M4.3a, M3.4 and M3.5 build and test on it.
- toybwr 2.2.0 (MC-02, another team) adds the loadings and the extrapolation. Our requests: a per-loading flag (or step count) for an extrapolated cycle length, and a statement whether the default problem stays bit-identical with extrapolation on (no answer yet). The Liaison tells me when its interface is fixed and when it is on main.
- The freeze is on toybwr 2.2.0 or later (decision #7). The 2.1.0 identifiers of M4.1b are superseded at M4.1d. No result made on 2.1.0 enters the report. toybwr is never changed by this team.
- F-0001 closed by decision #7 (option 2). Its identity check now runs 2.0.0 against 2.2.0, on the presets' old gene.
