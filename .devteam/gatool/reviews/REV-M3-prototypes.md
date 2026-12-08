---
id: REV-M3-prototypes
type: review
author_role: qa-reviewer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [PLAN-MS-001, CALC-M3.1-ND-GENE, CALC-M3.2-FUEL-SELECTION, CALC-M3.3-resume-identity, BN-M3.1, BN-M3.2, BN-M3.3, worktrees m3.1 4ecda21 / m3.2 c2f3d14 / m3.3 99e8e1e / toybwr-2.1.0 2a4b439, results/cpga, results/specpga]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer]
---
# QA review REV-M3-prototypes of the M3 prototypes (M3.1, M3.2, M3.3)
Verdict: **pass with fixes**

## Summary (first person)
I reran each of the three M3 calculation notebooks from its own text and compared my results with the stated ones. Every headline result reproduces:

| Notebook | Decision supported | Headline result | Reproduced? |
|---|---|---|---|
| `nd_gene_identity.md` (CALC-M3.1-ND-GENE) | M3.1: proceed | `cpga` and `specpga`, seeds 0 and 1, identical to the stored 240-core runs in every compared field (75/75, 79/79; 40/40 re-evaluated keys); 22 of 22 three-descriptor short runs pass; 341 passed, 4 skipped | **yes, full rerun** |
| `fuel_selection_smoke.md` (CALC-M3.2-FUEL-SELECTION) | M3.2: proceed with conditions (F-0018, F-0019, F-0020, F-0003) | 12 of 12 combinations on Gd-only S1 (and S2); EFPD cap shares (generation 0: S1 92.0 % ref, 99.3 % CP; reported full: S1 9 of 12, S2 8 of 12); five presets bit-identical on 2.0.0 and 2.1.0 apart from identifier-derived fields; tests 341/4 on 2.0.0 and 20 failed, 18 errors on 2.1.0 | **yes, rerun of a subset**: everything except the S2 full-length runs, which I confirmed by reading the committed outputs |
| `resume_identity.md` (CALC-M3.3-resume-identity) | M3.3: proceed | SIGKILL mid-run plus a rerun gives files identical to an unbroken run apart from the named timing fields; E9 exits 2 on a changed parameter; the negative control catches 1e-12 | **yes, full rerun** |

I raised three minor `calc-notebook` findings: F-0031, F-0032 and F-0033. None changes a number or a decision. Each is a statement in a notebook that a reader would misread, or a reproduction step that will stop working. I found no defect in the prototype code within this review's scope.

The C13 template text was not among my inputs. I checked each notebook against the nine sections all three share, and against the audit items in my role: every section present, inputs with sources and units, assumptions stated, code explained.

## Spec compliance
I checked against the M3 rows of PLAN-MS-001 (milestone table and single-task table). I did not have the spec.

- **M3.1** ("`cp` and `specpga` presets bit-identical to the stored 240-core runs for seeds 0 and 1 with the n-dimensional gene; a 3-descriptor library runs"): met.
  - In a clone of `proto/m3.1` at `4ecda21`, `proto/rerun_all.sh` gave `RESULT: identical in every compared field` for both presets. It also gave the same comparison for the unmodified gatool (`d82af71`) against the stored runs.
  - The stored files in the clone are byte-identical to `/home/user/GeneticAlgorithms/results/{cpga,specpga}/run_seed{0,1}.json`.
  - My new run files differ from the committed `proto_out` only in `git_commit` and `time_s`. That holds for all 4 preset files and all 22 short-run files. (`resid_max` and `resid_mean` are NaN in the short runs on both sides; NaN != NaN, so they are not a difference.)
  - Fittest F_ref, EFPD and A/B counts match the Section 7 table: 799.1637/511.38/11,10; 799.7506/517.13/10,12; 800.1082/824.71/22,0; 799.9470/787.00/22,0.
  - The Cell 1 diff is byte-identical to `git diff d82af71 29c6462 -- ssga gatool`. The code cells 2 to 6 are byte-identical to the committed `proto/` scripts.
- **M3.2** ("12 combinations on a Gd-only subset; per-type counts, cap-hit shares and the one-seed cross-version identity per preset"): met.
  - The toybwr checkout is at `2a4b439ff3c9555a0ef32616fb3c300f0b7ad314`, and `git status` is clean before and after my runs.
  - Interface checks: 0 failed, output identical to the notebook's apart from the clone path.
  - Short S1 and S2 tables: identical apart from wall times.
  - Generation-0 cap shares: identical, `cap_share.txt` byte for byte.
  - Full S1: identical apart from wall times, including 9 of 12 at the cap and every per-type count.
  - Cross-version: `cross_version.txt` identical apart from the wall-time lines, `RESULT: every preset bit-identical across versions apart from the expected fields`.
  - Reported cap shares: identical.
  - Across 46 rerun run files (all short, full S1 and the 10 cross-version files), the only leaves that differ from commit `b90d6fa` are `git_commit` and `time_s`.
  - Tests: the same counts, and the same list of failing and erroring tests, on both versions.
  - Every code cell is byte-identical to its committed script. The Cell 2 diff equals `git diff 4ecda21 c2f3d14 -- ssga gatool`.
- **M3.3** ("interrupted-and-resumed run equals the unbroken run, file by file, except wall-time fields named in the notebook; E9 still refuses another configuration"): met.
  - I extracted the three files from the notebook text, as Section 9 says, and ran them. Exit codes: 0, 137, 0, 2, 0 for the compare and 1 for the negative control, as stated.
  - E9 line identical, with hash `4dbd8d9e50099301 vs 3a854dbf076133b8`.
  - `config_hash`, `model_version`, `git_commit`, the seed-0 F_ref 732.4947347086021 and the summary mean F_ref 647.8769981043691 are identical.
  - The rerun ran seeds 3, 2, 4, 5 (the notebook says 2, 3, 4, 5). Order is set by the scheduler; the notebook allows this.
  - Section 7.5 (F-0013) reproduces, with the old code taken from `git archive d82af71` (see F-0033).
  - `tests/gatool`: 74 passed, 3 skipped.
  - The chunked-launch check (build note driver, Section 7.4 settings) reached `ALL DONE` after 4 launches; the notebook reported 7, and the count depends on machine speed. An extra launch skipped both configurations. Folder `a` differs from U only in `config.run.out` and the timing fields, as stated. No temporary files were left.

Each notebook's header names the milestone it supports. Each Conclusions section states a proceed decision with its conditions. Each build note lists its notebook under "Supporting calculation notebooks". So every notebook is linked to its decision.

## Quality and security
- No secrets. The prototypes never write to the toybwr 2.1.0 checkout: it is read-only, every call uses `PYTHONDONTWRITEBYTECODE=1`, and its status was clean after the M3.2 tests too.
- Every worktree (`m3.1`, `m3.2`, `m3.3`, `toybwr-2.1.0`) was at its recorded commit with a clean status when I finished. I ran everything in clones or extracted copies under my run folder, never in the worktrees.
- Side effects outside the run folder: the notebooks' own scripts write `/tmp/m31_head` (M3.1 driver) and `/tmp/m32_t200` (M3.2 tests). These are fixed shared paths, which is acceptable for one person running a script. I left them in place.
- Note, not a finding: the short-run run files contain JSON `NaN` in `resid_max` and `resid_mean`. Python reads this back, but strict JSON readers do not. I did not trace whether this predates M3, and it does not affect any M3 result. M4.3 (outputs) may want to look at it.

## House standards (docstrings, voice, terms)
- **Voice:** all three notebooks and build notes are in the first person, with plain, short sentences.
- **Terms:** each notebook defines its terms of art in Section 2, for example descriptor, snap, never-silent step, menu, depletion window, EFPD cap, atomic write and finished seed.
- **Docstrings:** every prototype script I ran has a module docstring with purpose, inputs, run command and exit code, and its functions have one-line docstrings.
- **Readability:** Cell 5 of `nd_gene_identity.md` has check labels and a comment that contradict the output (F-0031). `fuel_selection_smoke.md` Section 7 overstates the F_ref range of the capped designs (F-0032).

## Notebook audit (reproduced: yes)
Sections present in all three notebooks: 1 Header (id, purpose, supports, author, version, change note), 2 Purpose (with terms), 3 Inputs and sources (value, units, source, why), 4 Assumptions and limitations, 5 Method, 6 Code, 7 Results, 8 Conclusions, 9 How to reproduce. None is missing.

- Inputs have sources; units are given, or "—" for counts and names.
- Assumptions state the limits that matter:
  - two seeds (M3.1) or one seed (M3.2) per preset;
  - F-0003 option 1 is used before the customer has decided;
  - the kill lands between writes (M3.3);
  - local file system only.
- The code is explained before each cell.

What I reran:
- **M3.1:** full rerun. `proto/rerun_all.sh` took about 13 minutes on 2 workers; then the repo tests.
- **M3.2:** representative subset, because a full rerun takes about 60 minutes plus about 5 minutes of tests.
  - Rerun: driver steps 0 to 3, step 4 for S1 only, steps 5 and 6, and `proto/m32_tests.sh`.
  - Not rerun: the 12 full-length S2 runs (about 11.5 minutes). Their committed outputs fed step 6. I confirmed their table by reading `sel_full_S2.txt`.
  - My driver was `proto/m32_rerun_all.sh` with only those two lines changed: `_runs/D-0001-qa-m3/scratch/qa_m32_subset.sh`.
- **M3.3:** full rerun, including Section 7.5, the unit tests and the chunked launch.

Rerun outputs are under `_runs/D-0001-qa-m3/scratch/`: `out_m31/`, `out_m32/`, `m33/`, `m33chunk/` and `m33f13/`.

## Test coverage
The prototypes add no pytest tests apart from `tests/gatool/test_resume.py` (3 tests, M3.3). The build notes record this as deliberate: M4.2 writes the tests and the notebooks hold the evidence.

- `test_resume.py` covers skip-and-redo with a leftover temporary file and a lone `.txt`, a finished folder, and E9 for both the hash and the model identifier. That is the M3.3 claim.
- M3.1 and M3.2 rely on script checks: 22 short runs with per-file checks, 23 interface checks, and 24 selection runs with checks. BN-M3.1 "What M4.2 must port" items 4 and 5 list the tests to write.

I raise no coverage finding at M3, because these are prototypes. M4.2 must turn those checks into tests.

## Load and lean (the load I assumed; lean findings)
I assumed the load is one person running a script or a long batch, with at most 2 to 4 worker processes on one machine and a local file system (PLAN-MS-001 long-run budget).

- M3.3's `shortcut:` markers (no folder lock; summary wall time after a resume) name their limit and upgrade trigger. Neither limit is crossed at this load.
- The M3.1 and M3.2 shortcut markers listed in the build notes all name their trigger.

No lean findings. The prototype code is to be ported in M4, not merged, so I did not review it line by line for lean issues.

## Findings raised
- **F-0031** (calc-notebook, minor, engineer): `nd_gene_identity.md` Cell 5. The check numbering and a code comment ("goes to the cheaper (C)") contradict the output (snap D) and Section 7.
- **F-0032** (calc-notebook, minor, engineer): `fuel_selection_smoke.md` Section 7 says all capped designs have F_ref 801.18 to 801.22. S1 `cp+spe` is at the cap with F_ref 357.07, and S2 `af` with 801.1767.
- **F-0033** (calc-notebook, minor, engineer): `resume_identity.md` Section 7.5 runs the "old" code from the repository working tree, not from commit `d82af71`. The F-0013 demonstration will stop reproducing once the repo moves on.
