---
id: TEST-RES-DOC-CHECKS
type: test-results
author_role: test-engineer
milestone: M4.10
version: 1
status: in-review
owner: team
inputs: [D-0019, F-0276, DOCS-FRAG-M4.10-package (v1), DOCS-FRAG-M4.1-health-check (v2), REL-BRANCH-001, "toybwr-hardening commits 7038417 (M4.10 commit 3) and 785b7af"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Results doc-checks: the documentation steps of F-0276 item 1, run on the team branch

## 1. What I ran, and where

F-0276 item 1 lists eight checks of the documentation fragments against the running product. The Team Lead's triage (D-0019) gives me checks 1 to 6 now, check 7 at the end of M4.4 and check 8 at M4.12. This file records checks 1 to 6. Checks 7 and 8 are open (section 4).

**Terms.**
- *Export:* a copy of one commit made with `git archive <commit> | tar -x`, so no uncommitted file and no other worktree change can affect the run.
- *Repository root:* the top folder of the export, the one that holds `toybwr/`, `ssga/` and `tests/`.
- *Standard error (the error stream):* the second output stream of a command. The fragments call it "the error stream".

**Where.**
- Branch `toybwr-hardening`, worktree `/home/user/ga-team`.
- Commit `785b7af2ee14` (HEAD when I ran). It is commit 3 of M4.10 (`7038417`, the Engineer's docstring-only commit for F-0278 items 1 and 2) plus my two test commits (`db04f95`, F-0278 items 3 and 4; `785b7af`, the F-0275 V-check rows). Neither of my commits touches product code.
- I ran every command from the repository root of an export of `785b7af`. For check 4 I also ran an export of `7038417`, so the Writer has the count without my new tests.
- Python 3.13.18, numpy 2.5.3, scipy 1.18.1, pytest 9.1.1; Linux, 4 logical processors, shared machine. No thread variables were set on the command line (the model's `conftest.py` pins one BLAS thread itself).
- I changed no git state. Check 6 edits a data file in a second, throw-away export only.

## 2. Results (C11)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| DC-1 (M4.10-package 1.2: `import toybwr`, `from toybwr import ToyBWR`, `ToyBWR()`, `ToyBWR("toybwr/data/bwr_toy_data_560.json")`) | Pass | 3.1 | none |
| DC-2 (M4.10-package 1.4: `--random 5 --seed 0`, `--keys FILE.csv`; `--reference`, `--version`, `core_data_path` not yet) | Pass for the M4.10 items; the M4.3/M4.4 items are absent, as the PENDING marks say | 3.2 | none |
| DC-3 (M4.10-package 1.4: `error:` line and exit code 2 for a missing data file) | Pass | 3.3 | none |
| DC-4 (M4.10-package 1.5, M4.1-health-check: `python -m pytest toybwr/tests` count and time) | Pass (no failure or error) | 3.4 | none |
| DC-5 (M4.10-package 2.1 and 2.4: identity and the rebinding example) | Pass | 3.5 | none |
| DC-6 (M4.1-health-check, "The two copies of a data file differ": the guard's message) | Pass; exact text recorded | 3.6 | none |

## 3. Exact outputs

### 3.1 DC-1: import and build

Run from the repository root of the `785b7af` export:

```
$ python -c "import toybwr; from toybwr import ToyBWR; m=ToyBWR(); m2=ToyBWR('toybwr/data/bwr_toy_data_560.json'); print('ok')"
ok
exit code 0
```

The same steps in one Python session, with what each model is:

| Step | Result |
|---|---|
| `import toybwr` | no output; no `ssga` module is loaded afterwards (`sys.modules` holds none) |
| `from toybwr import ToyBWR` | no output |
| `m = toybwr.ToyBWR()` | a `toybwr.model.ToyBWR` with `n_pos` 60 and `n_cand` 78 (the 240-assembly core) |
| `ToyBWR("toybwr/data/bwr_toy_data_560.json")` | `n_pos` 140, `n_cand` 182 (the 560-assembly core) |
| `hasattr(toybwr, "core_data_path")` | `False`. It arrives at M4.3 (the fragment marks it PENDING) |

What the Writer can clear: the text of 1.2 holds as written, except the `core_data_path` sentence, which stays PENDING (M4.3).

### 3.2 DC-2: the command line

`python -m toybwr --random 5 --seed 0` (exit code 0):

```
pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
      0   523.6      96.4       22    26.20   1.602   3.135  0.0149  0.602
      1   384.0     236.0       19    23.10   1.144   2.238  0.0234  0.144
      2   462.9     157.1       20    24.00   1.187   2.323  0.0140  0.187
      3   473.1     146.9       24    28.80   1.136   2.222  0.0360  0.136
      4   529.7      90.3       23    27.50   1.223   2.392  0.0146  0.223
```

Standard error is empty. The version line (`model: <identifier>`) arrives at M4.4. The table is byte-identical at `7038417` and `785b7af` (same MD5 of standard output, `eead406c…`).

`python -m toybwr --keys keys.csv` (exit code 0). I wrote `keys.csv` with `numpy.savetxt("keys.csv", numpy.random.default_rng(1).random((2, 78)), delimiter=",")`: two rows of 78 comma-separated values in [0, 1].

```
pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
      0   537.5      82.5       24    28.80   0.984   1.926  0.0305  0.000
      1   557.9      62.1       23    27.30   1.424   2.786  0.0149  0.424
```

Standard error is empty.

The M4.4 options do not exist yet. Each gives argparse's own error on standard error, nothing on standard output, and exit code 2:

```
$ python -m toybwr --reference
usage: python -m toybwr [-h] [--data DATA] [--keys KEYS] [--random RANDOM]
                        [--seed SEED]
python -m toybwr: error: unrecognized arguments: --reference
```

`--version` gives the same, ending `unrecognized arguments: --version`.

What the Writer can clear: the `--random` and `--keys` rows of the 1.4 table, and "prints a table on standard output". These stay PENDING (M4.4): the `--reference` and `--version` rows, the worked example (it uses `--reference`), "one line with the version identifier on the error stream", and the README Quick Start command `python -m toybwr --reference`. The message for an unknown size of `core_data_path` stays PENDING (M4.3).

### 3.3 DC-3: missing data file

```
$ python -m toybwr --data nosuch.json
error: FileNotFoundError: [Errno 2] No such file or directory: 'nosuch.json'
exit code 2
```

The line is on standard error; standard output is empty. `python -m ssga.bwr_toy --data nosuch.json` prints the same line and exits with code 2.

For a missing key file:

```
$ python -m toybwr --keys nosuch.csv
error: FileNotFoundError: nosuch.csv not found.
exit code 2
```

What the Writer can clear: 1.4's "prints one line that starts with `error:`, names the file and says what is wrong. It then exits with code 2". The exception name in the line is `FileNotFoundError`. The path is printed as given on the command line, not made absolute.

### 3.4 DC-4: the model's own tests

`python -m pytest toybwr/tests`, last line:

| Commit | Last line | Wall time (`time`) |
|---|---|---|
| `7038417` (M4.10 commit 3) | `88 passed, 10 skipped in 6.77s` | 7.1 s |
| `785b7af` (with the F-0275 V-check rows) | `119 passed, 11 skipped in 13.23s` | 13.7 s |

No failure and no error. The report header states `toybwr tests: one BLAS thread (...)`. Each skip names the milestone that ends it (M4.3 or M4.4), or names the GA problem triples, which the GA-side lock checks.

`python -m pytest tests` (the whole suite, which runs `toybwr/tests` once in its own process) at `785b7af`: `142 passed, 8 skipped in 32.59s` (wall 33.1 s).

These are internal counts on one shared 4-core machine, for the record. The manual quotes the 2.0.0 values (check 8, M4.12), so the PENDING (value, M4.12) marks stay.

### 3.5 DC-5: same objects, and the rebinding example

One fresh Python session, from the repository root (`my_wrapper` counts its calls and then calls the original `toybwr.model.power_iteration`; one evaluation of one random loading on the 240 core):

```
ssga.bwr_toy.ToyBWR is toybwr.ToyBWR: True
after ssga.bwr_toy.power_iteration = my_wrapper: wrapper calls during one evaluation = 0
after toybwr.model.power_iteration = my_wrapper: wrapper calls during one evaluation = 112
same numbers both ways: True
```

The adapter test `tests/test_bwr_toy_adapter.py::test_rebinding_through_adapter_does_not_reach_model` passes (`1 passed, 66 deselected`).

What the Writer can clear: 2.1 ("`ssga.bwr_toy.ToyBWR is toybwr.ToyBWR    # True`") and 2.4 as written. Rebinding through `ssga.bwr_toy` does not reach the model, and patching `toybwr.model.power_iteration` does.

### 3.6 DC-6: the message of the data-copy guard

In a throw-away export of `785b7af`, I changed one value in `ssga/data/bwr_toy_data_560.json` (`"k_target": 1.0` to `1.001`) and ran `python -m pytest tests/test_bwr_toy_data_copies.py`. One test failed: `tests/test_bwr_toy_data_copies.py::test_copy_is_byte_identical[bwr_toy_data_560.json]`. Its message, exactly:

```
ssga/data/bwr_toy_data_560.json differs from toybwr/data/bwr_toy_data_560.json (the canonical file): copy toybwr/data/bwr_toy_data_560.json over ssga/data/bwr_toy_data_560.json; data values change only with an approved version (SPEC-TECH-001 5.5)
```

pytest prints it after `AssertionError: `, followed by its own byte comparison (`At index 1130 diff: b'0' != b','`). The paths in this message are relative (`ssga/data/...`, `toybwr/data/...`), whatever the folder you run from. The file name changes with the file that differs.

With the same edit, the GA-side lock `tests/test_bwr_toy_regression.py` stops every case with an error (`1 failed, 18 errors`), each with:

```
<path>/ssga/data/bwr_toy_data_560.json differs from the released data file used for the baseline; regenerate the baseline only with an approved MAJOR version change
```

`<path>` is the absolute path of the repository root. This is the message the fragment already quotes. So the fragment's statement holds: "The lock fails with the message above, naming the changed copy. A separate test also fails and names both files."

On the unedited export, the guard file gives `5 passed, 1 skipped`. The skip is `test_released_hashes`, "RELEASED_DATA_SHA256 and data_sha256 arrive with toybwr/version.py at M4.4 (SPEC-TECH-001 9.3 item 3)".

What the Writer can clear: the PENDING (check, M4.10) mark in "The two copies of a data file differ", with the message above.

## 4. Checks still open

| Check | When | What I will record |
|---|---|---|
| 7 | end of M4.4 | the names `ToyBWR.data_is_released`, `.version` and `model_version`; and, from M4.3 and M4.4, the `core_data_path` call form and unknown-size message, `--reference`, `--version`, the `model:` line on standard error, and the README Quick Start command |
| 8 | M4.12 | for 2.0.0: test count and run time of `python -m pytest tests`, the file name of the final regression baseline, and its numpy version |

## 5. How to repeat

1. `git -C /home/user/ga-team archive 785b7af | tar -x -C <empty folder>`, then `cd` into that folder.
2. Run each command of section 3 as written. For DC-6, make a second export, edit the one value, and run the two test files.
3. Compare the outputs with this file. The tables and messages must match byte for byte. Times will differ.
