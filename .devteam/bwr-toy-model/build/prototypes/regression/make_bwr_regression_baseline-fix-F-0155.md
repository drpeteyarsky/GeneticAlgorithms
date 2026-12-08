---
id: BN-M3.1-GEN-F0155
type: build-note
author_role: test-engineer
milestone: M3
version: 1
status: in-review
owner: team
inputs: [findings/F-0155.md, SPEC-TECH-001 v5 (5.1, 7.3, 7.6), PLAN-TASKS-001 v4 (T-M3.1-11), build/prototypes/regression/make_bwr_regression_baseline.py, B0, build/prototypes/v0/]
visible_to: [team-lead, test-engineer, engineer, architect, qa-reviewer]
---

# Fix note: baseline generator, F-0155 (T-M3.1-11)

**Result: I fixed all three items as F-0155 recommends, and B0 regenerates unchanged.** Every array is byte-equal to the stored B0, the command-line text is identical, and the metadata differs only in the date. The lock prototype still passes (19 of 19). The generator still uses only names that exist on main.

## What I changed in `make_bwr_regression_baseline.py`

| F-0155 item | Before | After |
|---|---|---|
| 1. Default file tag | `v<MAJOR>` once `MODEL_VERSION` exists | `v0` when the module has no `MODEL_VERSION`; otherwise `MODEL_VERSION` itself (`1.1.0`, `2.0.0-dev.1`, `2.0.0`). A new `check_tag` refuses a plain 1.x version (no `-` or `+` part) unless `--tag` is given. For 1.0.0 the message says that 1.0.0 uses `_v0` and no new file is written. |
| 2. Metadata | `MODEL_VERSION` only | For every tag other than `v0`, the metadata also records `identifier` (`ToyBWR(DATA_PATH).version` when that attribute exists, else null) and `decision` (from the new `--decision TEXT` option). `--decision` is required for every tag other than `v0`. |
| 3. Commit in a git worktree | `git rev-parse HEAD` only if `<repo>/.git` is a directory | `git rev-parse HEAD` when `git -C <repo> rev-parse --show-toplevel` equals `<repo>` (compared as real paths). Otherwise `COMMIT.txt`, as before. |

I left one thing out on purpose. B0's metadata gets no `identifier` or `decision` fields, because 7.3 lists B0's metadata without them and v0 has neither. With this choice a regenerated B0 keeps B0's metadata layout exactly. A reader that needs the fields reads them with a default of null.

I also changed the module docstring (a new section "Baselines per model version") and the `--tag` help. The `spec` string in the metadata still says "SPEC-TECH-001 v3 sections 7.1 to 7.3". I did not change it, because changing it would change B0's metadata.

## Checks (F-0155 "How to check the fix")

All checks are automated in `build/prototypes/regression/test_make_bwr_regression_baseline.py` (17 tests, about 3 s). They are also the regression tests for this finding.

| Check | Result |
|---|---|
| `default_tag` gives the right-hand column of the F-0155 table | pass: `None` gives `v0`; `1.1.0`, `2.0.0-dev.1`, `2.0.0-dev.2` and `2.0.0` each give themselves, so dev.1 and dev.2 get different files |
| 1.0.0 without `--tag`: no new file | pass: refused with the `_v0` message |
| plain 1.x without `--tag` refused; accepted with `--tag` and `--decision` | pass (`1.1.0`, `1.2.3`) |
| tag other than `v0` without `--decision` refused | pass (`2.0.0-dev.1`, `2.0.0`); `v0` needs neither |
| `identifier` read from `ToyBWR(DATA_PATH).version` | pass (stand-in module; null when the attribute is missing) |
| scratch git repository with one worktree: the worktree's HEAD is recorded | pass: the worktree (`.git` is a file) gives its own HEAD, and the main checkout gives its HEAD. A plain folder inside the repository gives `(None, "unknown")`, so it does not take the repository's commit |
| `build/prototypes/v0/` still records the commit from `COMMIT.txt` | pass: `2de313f9fd1ecc6d00c83d6e9f746afc47066b52`, source `COMMIT.txt`. The export lies inside the workspace repository at `/home/user/ga`, so this is the guard that F-0155 asks to keep |
| B0 regenerates byte-equal | pass: 200 of 200 arrays byte-equal (dtype, shape, raw bytes); CLI text identical; metadata keys that differ: only `date_utc` |

**End-to-end run on a simulated later version.** I copied the v0 `ssga` package into my scratch folder, added `MODEL_VERSION` and a `version` attribute, and ran the generator with `--no-cli`:

| `MODEL_VERSION` | Arguments | Outcome |
|---|---|---|
| `1.1.0` | none | exit 2: "a 1.x baseline is made only under SPEC-TECH-001 7.3 (b): pass --tag and --decision" |
| `1.0.0` | none | exit 2: "1.0.0 uses the _v0 baseline (SPEC-TECH-001 7.6); no new file is written …" |
| `2.0.0-dev.1` | none | exit 2: "pass --decision …" |
| `2.0.0-dev.1` | `--decision "log/decisions.md: test entry"` | wrote `bwr_toy_regression_baseline_2.0.0-dev.1.npz` (200 arrays) and `.json` with `model_version` `2.0.0-dev.1`, `identifier` `bwr-toy-2.0.0-dev.1+data.test`, `decision` as given, and the commit from `COMMIT.txt` |

**Lock prototype (T-M3.1-5).** `BWR_REGRESSION_REPO=../v0 BWR_REGRESSION_BASELINE=<this folder>/bwr_toy_regression_baseline_v0 python3 -m pytest test_bwr_toy_regression.py`: 19 passed. That test imports the fixed generator to build its cases.

**Names on main (7.3).** The fix adds no required name. `MODEL_VERSION` and `ToyBWR(...).version` are read with `getattr(..., None)`. The `version` read happens only when the tag is not `v0`, so it never happens on main.

## How to repeat

From `build/prototypes/regression/`, with `PYTHONDONTWRITEBYTECODE=1` so that nothing is written into the export:

```bash
python3 -m pytest -q -p no:cacheprovider test_make_bwr_regression_baseline.py
BWR_REGRESSION_REPO=../v0 BWR_REGRESSION_BASELINE=$PWD/bwr_toy_regression_baseline_v0 \
  python3 -m pytest -q -p no:cacheprovider test_bwr_toy_regression.py
```

Machine: Linux x86_64, Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1, git on the path, 1 BLAS thread.

## For the confirming Engineer (T-M3.1-12)

The three checks of F-0155 are tests 1 to 3 and the slow test 4 above. The worktree test builds its scratch repository in pytest's temporary folder and writes nothing to the workspace repository.
