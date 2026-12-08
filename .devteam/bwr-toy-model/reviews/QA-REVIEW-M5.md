---
id: QA-REVIEW-M5
type: review
author_role: qa-reviewer
milestone: M5
version: 1
status: in-review
owner: team
inputs: [D-0026 (T-M5-3), REL-BRANCH-001 v3 (release/team-branch.md), SPEC-TECH-001 v7.11, findings/F-0325, findings/F-0327, build/calcs/, tests/, team branch toybwr-hardening at c477d3b]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, liaison, release-manager]
---

# QA review QA-REVIEW-M5 of code, tests and notebooks on `c477d3b` (T-M5-3)
Verdict: pass with fixes

**Fixes:** F-0331 (one minor item and two polish items, all in notebooks). No code, test or number problem.

Every rerun I was assigned reproduced. CALC-006, CALC-008, CALC-009 and CALC-012 repeat their recorded numbers exactly. Only paths, run times, commit lines and one kernel version string differ. CALC-014 was not rerun, because nothing it reads has changed since its recorded run (section 4). The eight 764 V-13 maps match `V13_MAP_RECORD` and SPEC-TECH-001 v7.11 6.6.1 at every recorded digit.

## 1. What I reviewed and how

- **Code under review.** Commit `c477d3b769c110826707e58f1c3e891a25f1bb75` on `toybwr-hardening` (worktree `/home/user/ga-team`). I made a clean `git archive c477d3b` export into my scratch folder and ran every test there with no `BWR_*` variables set. CALC-006 and CALC-012 make their own `git archive` exports of `c477d3b`.
- **Notebooks.** I copied the five notebooks out of `build/calcs/` and ran the copies from a clean kernel. The workspace notebooks are unchanged: their SHA-256 values are the same before and after my runs.
- **Repository state.** I ran no git command that changes anything. After my runs the worktree is still clean (`git status --short` prints nothing) and HEAD is still `c477d3b`. No `2.0.0` tag exists yet. The tags are `1.0.0` and `2.0.0-dev.1`.
- **Machine.** Python 3.13.18, numpy 2.5.3, scipy 1.18.1, Linux x86_64, 4 logical processors. The machine was shared: another role's `toybwr` process was running when I started, and my runs overlapped each other for part of the time. No timing run was open. Load changes the run times only.
- **Evidence kept.** The executed copies, a cell-by-cell output diff for each, and the four pytest logs are in `reviews/QA-REVIEW-M5-reruns/`. That folder is outside `_runs/`.

**How I compared the reruns.** For each notebook I compared the text output of every code cell with the recorded notebook. An embedded PNG is compared by its hash. The diff files list every line that differs.

## 2. Reruns

| Notebook | Version | Ran on | Command (from a copy of `build/calcs/`) | Result |
|---|---|---|---|---|
| CALC-006 | 4.5 | export of `c477d3b` (`toybwr` 2.0.0) | `CALC006_REPO=/home/user/ga-team CALC006_COMMIT=c477d3b jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=-1 …` | **Reproduces.** 165 of 165 measured checks pass. 17 of 25 code cells are identical. The other 8 differ only in the temporary export's name and in run times (632 s against 467 s). The export was removed at the end (F-0314 item 2 works). |
| CALC-008 | 2.1 | v0 export `build/prototypes/v0/` (`2de313f9`), stored adversarial set (by design, see below) | `CALC008_EXPORT=…/build/prototypes/v0 CALC008_ADVSET=…/build/prototypes/adversarial/bwr_toy_adversarial_set.npz PYTHONDONTWRITEBYTECODE=1 jupyter nbconvert … --ExecutePreprocessor.timeout=-1 …` (3 workers) | **Reproduces.** 25 of 27 code cells are identical, including the embedded C4 figure. The other two differ only in the kernel version string and in per-evaluation scheduling times. All input hashes match the recorded ones. |
| CALC-009 | 1.2 | tags `1.0.0` (`b1f1c6f`) and `2.0.0-dev.1` (`94cc5e7`) | `jupyter nbconvert --to notebook --execute --inplace …` | **Reproduces exactly.** 10 of 10 code cells are identical, character for character. That includes Step 8's solve and iteration counts per call site, and all nine sanity checks. The exports were removed. |
| CALC-012 | 4 (final, Part C) | Part C: export of `c477d3b`. Parts A and B: the v0 and lean exports under `build/prototypes/` | `PYTHONDONTWRITEBYTECODE=1 CALC012_WORKERS=3 CALC012_REPO=/home/user/ga-team CALC012_FINAL=c477d3b BWR_WORKSPACE=<workspace root> jupyter nbconvert … --ExecutePreprocessor.timeout=-1 …` | **Reproduces.** 19 of 23 code cells are identical. The other 4 differ only in the final export's commit line and tree hash, its temporary path, and run times. Every number in Part C equals the recorded run on commit B (`4871a68`). **But** the run leaves its 87 MB export in `/tmp`: F-0331 item 1. |
| CALC-014 | 1.1 | — | not rerun | **Cited, not rerun:** see section 4. |

**Why CALC-008 runs on v0.** CALC-008 measures the class S limits of SPEC-TECH-001 7.5 on v0's method, using the v0 export and the stored adversarial set. It does not import `toybwr`, so "on `c477d3b`" does not apply to it. I reran it as it is built. Its numbers still hold for 2.0.0 because no solver step landed: 2.0.0 runs `cheb-v0`, and that is confirmed in CALC-006 and CALC-012 Part C.

**Why CALC-012 Part C on `c477d3b` stands for commit B.** `git diff --stat 4871a68 c477d3b` changes only `docs/bwr-toy/manual/make_figures.py`, `docs/bwr-toy/manual/make_variants.py` and `toybwr/tests/test_final_baseline_metadata.py`. None of them is model code or data. That is why the final export's tree hash differs (`d315dcfb…` against `4aad7157…`) while every number matches.

## 3. The eight 764 V-13 maps (values only; decision #17 is open)

I checked the values, not the wording. Decision #17 is still open, and option (0) is provisional.

CALC-006 v4.5 reran on `c477d3b`. Its per-map record cell asserts that the maps above 1e-4 are exactly `[330, 331, 332, 333, 334, 335, 339, 340]` on the 764 core. Its checks "`test_physics.V13_MAP_RECORD` equals `MAP_RECORD`" and "`V13_FAST_SET` equals `FAST_SET`" both pass. I also compared each number with the literal `V13_MAP_RECORD[2]` in `toybwr/tests/test_physics.py` at `c477d3b`, and with the table in SPEC-TECH-001 v7.11 6.6.1:

| Set | Flat (b) rerun | `V13_MAP_RECORD` flat | Warm max rerun | `V13_MAP_RECORD` warm | Flat DR / warm DR rerun | Warm solves (>1e-4) rerun | Spec 6.6.1 |
|---|---|---|---|---|---|---|---|
| 330 | 1.4665e-4 | 1.4665e-4 | 2.2234e-4 | 2.2234e-4 | 0.99954 / 0.99969 | 6 (2) | same |
| 331 | 4.8611e-5 | 4.8611e-5 | 1.2376e-4 | 1.2376e-4 | 0.99875 / 0.99946 | 7 (1) | same |
| 332 | 1.5745e-4 | 1.5745e-4 | 1.5823e-4 | 1.5823e-4 | 0.99957 / 0.99957 | 7 (2) | same |
| 333 | 1.9026e-4 | 1.9026e-4 | 1.9158e-4 | 1.9158e-4 | 0.99964 / 0.99964 | 6 (3) | same |
| 334 | 1.4542e-4 | 1.4542e-4 | 1.4627e-4 | 1.4627e-4 | 0.99953 / 0.99953 | 6 (2) | same |
| 335 | 1.0353e-4 | 1.0353e-4 | 1.0477e-4 | 1.0477e-4 | 0.99936 / 0.99936 | 4 (1) | same |
| 339 | 7.4047e-5 | 7.4047e-5 | 1.2336e-4 | 1.2336e-4 | 0.99913 / 0.99946 | 5 (1) | same |
| 340 | 1.1289e-4 | 1.1289e-4 | 1.1717e-4 | 1.1717e-4 | 0.99940 / 0.99943 | 6 (3) | same |

- The warm solves above 1e-4 total 15: 2 on set 330 and 13 on the others. This matches 6.6.1.
- V-13 (a) is one unit lower in the fifth figure on sets 331, 332, 335 and 339, as 6.6.1 says.
- The largest |Δk| on the eight maps is 8.09e-9 (6.6.1: 8.1e-9). No solve reached its cap.
- The 1.x record (`1.008e-4` flat, `1.0296e-4` warm on set 330) and `_half_unit_up` (bounds compared at 1.0085e-4 and 1.02965e-4) match 6.6.1 rule 6.

Rule 7 of 6.6.1 says "CALC-006 at 2.0.0 should give every value below again". It does. I have no finding here.

## 4. CALC-014: why I did not rerun it

The dispatch says CALC-014 reproduced exactly in T-M4.12-11. I cite that record as the dispatch gives it. I was not given the record itself, so I did not read it. I checked everything CALC-014 reads, from its own code cells:

| What it reads | Changed since its recorded run? | How I checked |
|---|---|---|
| Revisions `2de313f9`, `7975a4e` (A), `4871a68` (B), tag `2.0.0-dev.1` | No. These are fixed commit ids. | `git rev-parse`. |
| Tag `2.0.0` | Still absent, so Step 1 still picks commit B, as it did in the recorded run. | `git tag -l` lists `1.0.0` and `2.0.0-dev.1` only. |
| HEAD of the worktree (moved from B to `c477d3b`) | Not read. Step 1 uses explicit revisions, not HEAD. | Its Step 1 code. |
| `CALC-009-before-after-hot-worth.ipynb` (Step 8) | No. | SHA-256 `072b14ab…ac75132` now, which equals the value CALC-014 recorded in Step 8. |
| `CALC-012-batch-dependence.ipynb` (Step 9 reads its recorded v0 table) | No. | Last modified 05:00:35 UTC. CALC-014 was last written at 05:30:29 UTC after a run of about 20 minutes, so it read this file. My CALC-012 rerun used a copy. |
| `docs/bwr-toy/manual/make_variants.py` and `variants_{240,560,764}.json` (workspace copies, Step 12) | No. | Last modified 2026-12-01 23:34 UTC, before CALC-014 v1.1. |

So a rerun now would read the same inputs. I did not rerun it.

Two notes for later. They are not findings:

- **When the `2.0.0` tag lands on T** (SPEC-TECH-001 v7.11 5.6 step 4), Step 1 will pick the tag and not B. CALC-014's own "How to reproduce" asks for a rerun then.
- **The workspace copy of `make_variants.py` is not the committed one.** It is B's version. `5bba80a` changed the committed file to import `toybwr`. I checked that the seven method lines CALC-014 asserts are present in the `c477d3b` version as well. So the notebook will still pass when the workspace copy is brought up to date.

## 5. Tests on `c477d3b` (clean export)

| Run | Result | Expected |
|---|---|---|
| `python -m pytest -q toybwr/tests` | 397 passed, 8 skipped (35 s) | 397 passed, 8 skipped (tests/results-D-0025.md) |
| `python -m pytest -q tests` | 198 passed, 1 skipped (108 s) | 198 passed, 1 skipped |
| Lock, model-side reader `toybwr/tests/test_regression.py` | 18 passed, 2 skipped | as REL-BRANCH-001 |
| Lock, GA-side reader `tests/test_bwr_toy_regression.py` (separate process) | 19 passed | as REL-BRANCH-001 |

- **All nine skips are gated on the version, by design** (`-rs`):
  - two problem triples (GA glue);
  - `test_step_baseline_metadata` (2.0.0-dev.1 only);
  - three 3.1-table cases, the `RELEASED_DATA_SHA256` case and the 1.0.0 literal (1.x only);
  - the adapter's "at 2.x the tag is the version's own baseline".
- **The `test_physics.py` budget holds.** Its two slowest tests take 7.2 s and 6.0 s on the 764 core, and the whole model suite takes 35 s, against the 45 s budget for `test_physics.py` alone (6.6.1 item 7). I did not time that file by itself.
- **`toybwr/tests/test_final_baseline_metadata.py` (new in `c477d3b`) tests FINAL 2 to 4 directly.** It checks the version, the identifier, commit A, decision #16 with #12 (1) and not #3, the data hashes, the allowed differing fields, and the running model's identifier. Its version gate puts pre-releases before their release, so `2.0.0-dev.1` skips and `2.0.0` runs. Its docstrings cover purpose, checks and assumptions. `#3\b` does not match `#30`. I find it sound.
- **The V-13 tests cover the spec's rule.** The (a) and (b) tests solve every map in `V13_FAST_SET`, which on 2.x includes all eight 764 maps, flat and warm. Each map is judged against its own bound for the start type, and every other solve is held to 1e-4. A missing list for a version fails with a message that names CALC-006, with no run-time fallback (6.6.1 item 3). `test_v13_map_record_rule` pins the rule's form. Coverage is adequate.

## 6. Code commits since the `2.0.0-dev.1` tag

I read `d9dfba5`, `7975a4e`, `4871a68`, `5bba80a` and `c477d3b`.

- **`7975a4e` and `4871a68`** change only `MODEL_VERSION` and add the `_2.0.0` baseline. This matches SPEC-TECH-001 5.6 step 4 (B is the lock switch).
- **`5bba80a` (`make_variants.py`, `make_figures.py`)** has docstrings that give purpose, returns, errors and assumptions. Its comments explain why. The commit says `write` reproduces the six shipped data files byte for byte. **I confirmed it:** in a scratch export of `c477d3b` I ran `make_variants.py write`, and all six SHA-256 values were unchanged. `tests/test_bwr_toy_data_copies.py` then passed 6 of 6.
- **`d9dfba5`** reads the fast V-13 set from a stored list, as 6.6.1 items 1 to 3 require. CALC-006 checks that the stored list matches its own pick.
- **Security and side effects.** I found no secrets. The only tests that write files use temporary folders. The data-writing script states clearly that it replaces the shipped files. Apart from F-0331 item 1, the notebooks remove their temporary exports.

## 7. Notebook audit (House standard 4)

I did not have the text of template C13. I checked each notebook for:

- a frontmatter table in the first cell;
- Purpose, Inputs and sources, Assumptions and limitations, Method, Results, Conclusions, and How to reproduce;
- inputs with sources (hashes or commits printed);
- explained code (a docstring or leading comment on each code cell).

| Notebook | Sections | Inputs sourced | Code explained | Notes |
|---|---|---|---|---|
| CALC-006 v4.5 | all | yes (commit, data and set hashes printed) | 24 of 25 cells open with a docstring or comment | F-0331 items 2 and 3 (stale labels; no number affected) |
| CALC-008 v2.1 | all | yes (export and data hashes asserted) | most cells have function docstrings; some short table cells are not explained | frontmatter `status: draft` and inputs `SPEC-TECH-001 v5.1`, although QA-RERUN-CALC-008-v2 confirmed it. Bookkeeping for the Team Lead; no finding raised |
| CALC-009 v1.2 | all | yes | all cells | — |
| CALC-012 v4 | all | yes (every export hashed) | 22 of 23 | F-0331 item 1 |
| CALC-014 v1.1 | all | yes | all cells | not rerun (section 4) |

Every rerun notebook ran from a clean kernel, with execution counts 1 to n in order.

## 8. Confirmations: F-0325 and F-0327

The task says to confirm F-0325 and each F-0327 item when its owner hands it to me. In my input copies, no owner has handed any of them over:

| Item | Owner | Resolution text in my input | My status |
|---|---|---|---|
| F-0325 (I-5 wall-time rule) | Architect | "(open)" | **Not confirmed.** Nothing handed over yet. |
| F-0327 Q-1 (run-note time) | Engineer | none | **Not confirmed.** Nothing handed over yet. |
| F-0327 Q-2 (`tests/results-WT-g.md` shim sentence) | Test Engineer | none | **Not confirmed.** Nothing handed over yet. |
| F-0327 Q-3 (docstring "about a minute") | Engineer | none | **Not confirmed.** Nothing handed over yet. |
| F-0327 Q-4 (I-7 `spawn` assertion) | Engineer | none | **Not confirmed.** Nothing handed over yet. |
| F-0327 Q-5 (SPEC-TECH-001 11.2 carry-over rule) | Architect | none | **Not confirmed.** SPEC-TECH-001 v7.11 11.2 still says only that the checks-alone row "is unchanged". It does not say whether WT-h re-times that row. F-0327 names v7.12 as the fix. |

When an owner writes a resolution, I will re-review the affected part and confirm or reopen it.

## 9. Findings

| Id | Type | Severity | Routed to | Summary |
|---|---|---|---|---|
| F-0331 | calc-notebook | minor | test-engineer | (1) CALC-012 v4 Part C never removes its `/tmp/calc012-final-*` export (87 MB per run; three such folders now exist), and "How to reproduce" says it writes "only itself". (2) and (3), polish: CALC-006 v4.5 compares the eight maps with v7.8's rounded spec values in a column labelled "v7.8 6.6.1", and its Results line cites CALC-012 v3 (v0) for V-14 (b) where v4 Part C has the 2.0.0 numbers. |

**Proposed glossary entry** (for the Writer):

> **Clean export.** A copy of one commit's files made with `git archive <commit> | tar -x` into an empty folder. It is not affected by uncommitted edits in the worktree.
