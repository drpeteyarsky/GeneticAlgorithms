---
id: TEST-NOTES-D-0022
type: test-results
author_role: test-engineer
milestone: M4
version: 1
status: in-review
owner: team
inputs: [TEST-PLAN-D-0022, REL-BRANCH-001 v2, SPEC-TECH-001 v7.6 (5.6, 7.3, 7.6), SPEC-COMP-M4.5-HOTWORTH v1, SPEC-COMP-M4.12-FINAL v1, DOCS-FRAG-M4.8-UC-001 v1]
visible_to: [team-lead, architect, engineer, test-engineer, qa-reviewer, release-manager, liaison, writer]
---

# Prototype notes, D-0022: T-M4.5-3, T-M4.12-3 (P1) and T-M4.8-3

All three runs used workspace exports (`git archive` of a team-branch commit, unpacked outside the repository). Environment: Linux x86_64, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, one BLAS thread for the generator. Nothing in the repository was changed by these runs.

## 1. T-M4.5-3: TB and TR on the hot worth 0.22 (test plan T1)

**Question.** Do the frozen GA-side tests `tests/test_bwr_toy.py` (TB) and `tests/test_reference_ga.py` (TR) pass unchanged when the hot worth is 0.22 (SPEC-TECH-001 5.6, "Risks to check at each step")?

**What I did.**
1. I exported the team branch at `b1f1c6f` (the 1.0.0 tag).
2. In the six data files (`toybwr/data/` and `ssga/data/`, three each) I changed only `"rod_worth_hot_dk_inf": 0.16` to `0.22`. That is SPEC-COMP-M4.5-HOTWORTH section 2, changes 1 and 2. `limits.rod_worth_dk_inf` stays 0.16. The pairs stayed byte-identical (`cmp`).
3. I confirmed that TB and TR in the export are byte-identical to the branch (SHA-256 `934faeee…` and `b22e9194…`), and that `ssga` and `toybwr` were imported from the export and the model read 0.22.
4. I ran `python -m pytest tests/test_bwr_toy.py tests/test_reference_ga.py`.

**Result.** **33 passed** (the same 33 that pass at 1.0.0). The numbers did move: `python -m ssga.bwr_toy --random 5 --seed 0` gives loading 0 L = 530.1 EFPD, PBPR 1.619, SDM 0.0125 at 0.22, against 523.6, 1.602, 0.0149 at 0.16.

Later I compared the export's data files with the Engineer's commit A (`7ec93ef`): they are identical, so the prototype ran the step's real data.

**Decision.** TB and TR pass unchanged. **T-M4.5-4 (proceed) is recorded.**

**Side observation (not part of the TB/TR rule).** In the same export, tests outside TB and TR pin numbers that depend on the hot worth. They fail at `2.0.0-dev.1` too, so I raised them in F-0299 item 2 (see `tests/results-D-0022.md`).

## 2. T-M4.12-3 (P1): a 2.0.0 baseline equals the step baseline (test plan T10)

**Question.** If the only change from `2.0.0-dev.1` is `MODEL_VERSION` = `"2.0.0"`, does the unchanged generator produce a baseline equal to the step baseline in every array, with only the metadata different (SPEC-TECH-001 7.6; SPEC-COMP-M4.12-FINAL 3 and 8)?

**What I did.**
1. I exported commit B, `74505f6` (the `2.0.0-dev.1` step with its baseline).
2. I changed one line: `MODEL_VERSION = "2.0.0"` in `toybwr/version.py`.
3. I ran `python -I tests/make_bwr_regression_baseline.py --repo . --out <workspace folder> --commit 74505f6… --decision "#16 (prototype P1, T-M4.12-3; not committed)"`.
4. I compared the new `_2.0.0` pair with the committed `_2.0.0-dev.1` pair.

**Result.**
- Same 218 array names. **Every array is equal**: same dtype, same shape, same bytes (`tobytes()` equal; 9 arrays hold NaN, and they are equal byte for byte as well). So `np.array_equal(..., equal_nan=True)` holds for all 218.
- The CLI text, the case list, the seeds and the data hashes are identical.
- The metadata fields that differ are: `identifier` (`bwr-toy-2.0.0-dev.1+data.4b40e548443b` → `bwr-toy-2.0.0+data.4b40e548443b`), `model_version`, `commit`, `decision` and `date_utc`.

**Decision.** The arrays are equal and only the metadata differs. **T-M4.12-4 (proceed) is recorded.**

**Note for the M4.12 check.** SPEC-COMP-M4.12-FINAL section 3 says that only three metadata fields differ (identifier, commit, decision) and tells the Engineer to stop if any other field differs. The generator also writes `model_version` and `date_utc`, which always differ. A check written to the letter of section 3 would stop the step. I put this in F-0299 item 3. The prototype file was not committed.

## 3. T-M4.8-3: the UC-001 snippets (test plan T11)

**Question.** Does every code example of the UC-001 draft (`docs/fragments/M4.8-UC-001.md` v1) run as written on the team branch, through `toybwr`, and through `ssga.bwr_toy` where the draft shows it?

**What I did.** I exported commit B (`74505f6`) and extracted the 11 `python` blocks of the draft, in order. I ran them in one fresh session from the export root (`python -B - < blocks`, so the current folder is on the path, as in an interactive session started there). Block 7 imports `ssga.bwr_toy`. I also triggered the three error rows of "Common mistakes" that quote a message.

**Result.** Every block ran without an error, and every "You should see" held:

| Block | Shown | Got |
|---|---|---|
| 1 | `78 60` | `78 60` |
| 3 | `(75,) (75, 8, 60)` | same |
| 4 | `True True` | same |
| 5 | (a count) | `3 of 75 loadings are feasible` |
| 6 | `bwr-toy-2.0.0+data.<12 hex characters>` | `bwr-toy-2.0.0-dev.1+data.4b40e548443b` (the branch is at the step; the form is right for the final version) |
| 7 (`ssga.bwr_toy`) | `True True True` and `True` | same |
| 8 | `True` | same |
| 9 | `[0.] [0]` | same |
| 10 | `(1,)` | same |
| 11 | `True True` | same |

The error rows: the 764 key-shape message matches the table word for word. The duplicate-candidate and MWd/t messages match in form; the candidate number and fuel type depend on the loading, as the table's examples do.

**Decision.** All snippets run. **T-M4.8-4 (proceed) is recorded.** Block 6 will print the `2.0.0` form only on the final version; the draft already says that the text shows the form.
