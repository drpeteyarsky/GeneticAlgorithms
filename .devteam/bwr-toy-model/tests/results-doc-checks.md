---
id: TEST-RES-DOC-CHECKS
type: test-results
author_role: test-engineer
milestone: M4.10
version: 3
status: in-review
owner: team
inputs: [D-0019, D-0020, D-0021, F-0291, F-0294, "DOCS-FRAG-M4.10-package (v3)", "DOCS-FRAG-M4.3-errors (v2)", F-0276, F-0282, DOCS-FRAG-M4.10-package (v1), DOCS-FRAG-M4.1-health-check (v2), DOCS-FRAG-M4.3-errors (v1), DOCS-FRAG-M4.4-version (v1), K5-build-details, REL-BRANCH-001, "toybwr-hardening commits 7038417 (M4.10 commit 3), 785b7af, 500046e (end of M4.4) and b1f1c6f (1.0.0 candidate)"]
visible_to: [team-lead, liaison, architect, planner, engineer, test-engineer, qa-reviewer, writer, release-manager]
---

# Results doc-checks: the documentation steps of F-0276 item 1, run on the team branch

**Version 2 (D-0020).** I added check 7 of F-0276 (DC-7), F-0282 items 1, 2 and 3 (DC-8 to DC-10), the check that no B0 command-line text is an error text (DC-11), and a rerun of the rebinding example of DC-5 at the end of M4.4 (DC-5b). These ran on an export of `500046e` (the Engineer's M4.3 and M4.4 commits `c71a8e9`, `d1c39b0`, `bb20f51`, plus my test-only commits up to `500046e`). Sections 1 to 3.6 are unchanged from version 1. The new results are in sections 2a and 3a.

**Version 3 (D-0021).** I withdraw DC-5's clearance of M4.10-package section 2.4 (F-0291): it was right at `785b7af` and wrong from M4.3 on (DC-5b). DC-5's clearance of 2.1 (the identity) stands. I reran the rewritten example of M4.10-package v3 section 2.4 as written (DC-5c) and ran the two statements of M4.3-errors v2 section 1.5 that F-0294 names (DC-12). These ran on an export of `b1f1c6f`, the 1.0.0 candidate. The new results are in sections 2b and 3b. Sections 1 to 3a are unchanged, except the DC-5 row of section 2.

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
| DC-5 (M4.10-package 2.1 and 2.4: identity and the rebinding example) | Pass at `785b7af`. **v3: the clearance of 2.4 is withdrawn** (stale from M4.3 on, DC-5b); the clearance of 2.1 stands. 2.4 is rechecked in DC-5c | 3.5, 3a.1, 3b.1 | F-0291 |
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

**(v3: the 2.4 part of this clearance is withdrawn, F-0291; see DC-5b and DC-5c.)** What the Writer can clear: 2.1 ("`ssga.bwr_toy.ToyBWR is toybwr.ToyBWR    # True`") and 2.4 as written. Rebinding through `ssga.bwr_toy` does not reach the model, and patching `toybwr.model.power_iteration` does.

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

## 2a. Results at the end of M4.4 (version 2)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| DC-5b (M4.10-package 2.4 rebinding example, rerun at `500046e`) | **Fail**: the example names a name the model no longer calls | 3a.1 | not raised: no free id (see 3a.1; in my D-0020 hand-back) |
| DC-7 (F-0276 check 7: `data_is_released`, `.version`, `model_version`, `core_data_path`, `--reference`, `--version`, the `model:` line) | Pass | 3a.2, 3a.3 | none |
| DC-8 (F-0282 item 1: every PENDING (check, M4.4) of M4.4-version) | Pass, with two notes for the Writer | 3a.2 to 3a.5 | none |
| DC-9 (F-0282 item 2: every PENDING (check, M4.3) of M4.3-errors, and the two `--reference` lines) | Pass for every rule; four examples in the fragment need the text changed to the built form | 3a.6 | none (the fragment predates v7.5) |
| DC-10 (F-0282 item 3: message texts not in the Writer's inputs) | Recorded | 3a.6 | none |
| DC-11 (no B0 command-line text is an error text) | Pass | 3a.7 | none |
| DC-7 README (F-0276 check 7: the README Quick Start commands at 1.0.0) | Pass for lines 2 to 5; line 2 shows the open V-13 (b) failure | 3a.8 | F-0287 |

## 3a. Exact outputs at the end of M4.4

Every command ran from the repository root of a `git archive 500046e` export. Python 3.13.18, numpy 2.5.3. The scripts are in my run folder (`_runs/D-0020-te/`): `dc_version.py` (3a.2 to 3a.5) and `dc_errors.py` (3a.6).

### 3a.1 DC-5b: the rebinding example of M4.10-package 2.4 is stale after M4.3

One fresh session; `my_wrapper` counts its calls and calls the name it replaced; one evaluation of one random loading on the 240 core (a new model built after the patch):

```
ssga.bwr_toy.ToyBWR is toybwr.ToyBWR: True
after ssga.bwr_toy.power_iteration = my_wrapper: wrapper calls during one evaluation = 0; same numbers: True
after toybwr.model.power_iteration = my_wrapper: wrapper calls during one evaluation = 0; same numbers: True
after toybwr.model._power_iteration = my_wrapper: wrapper calls during one evaluation = 1; same numbers: True
after toybwr.model._SOLVERS["cheb-v0"] = my_wrapper: wrapper calls during one evaluation = 112; same numbers: True
```

(The one call of `_power_iteration` is the importance solve in `__init__`.)

At `785b7af` (version 1) `toybwr.model.power_iteration = my_wrapper` reached the model (112 calls). At `c71a8e9` (M4.3) the model calls the unchecked `_power_iteration`, and at M4.4 it calls the seam, which looks up `_SOLVERS[self._solver]`. So M4.10-package 2.4 step 2 (`toybwr.model.power_iteration = my_wrapper`), its claim "patching `toybwr.model.power_iteration` does" reach the model, and the glossary example are now wrong. SPEC-TECH-001 v7.5 9.5 already names the right name per stage. **The Writer should withdraw what DC-5 cleared for 2.4** and rewrite the example for the seam (for example, a wrapper on `ToyBWR._solve`, or a note that the solve is internal and not a patch point). DC-5's first line (2.1, the identity) still holds. I had no free finding id; I name this in my D-0020 hand-back for the Team Lead to file.

### 3a.2 DC-7 and DC-8: names in Python (M4.4-version 1.2)

```
1.2 | toybwr.MODEL_VERSION = '1.0.0' | __version__ is MODEL_VERSION: True
1.2 | m.version = bwr-toy-1.0.0+data.45cbb63666ac
1.2 | result['model_version'] = 'bwr-toy-1.0.0+data.45cbb63666ac' str
1.2 | m.data_is_released = True | m.data_sha256 = 45cbb63666ac2dfa8dfaa213f3720783686c09723f1056d770aa7106314cc8b1 64
1.2 | m.data_path = toybwr/data/bwr_toy_data.json | absolute: True
1.2 | RELEASED_DATA_SHA256 = {"bwr_toy_data.json": "45cbb63666ac2dfa8dfaa213f3720783686c09723f1056d770aa7106314cc8b1", "bwr_toy_data_560.json": "fc2c1902f102b3c06c391e7c22d27df68888094b851a74d5061b5bf921f139b4", "bwr_toy_data_764.json": "4aca1f6e37756e1b3192c86b124504c732fdbb8af2e9223db6c219c99ab2dfc7"}
1.2 | data_sha256(loaded 240 dict) == m.data_sha256: True
1.2 | ToyBWR(core_data_path(560)).version = bwr-toy-1.0.0+data.fc2c1902f102 | released True
1.2 | ToyBWR(core_data_path(764)).version = bwr-toy-1.0.0+data.4aca1f6e3775 | released True
```

(`m.data_path` is printed relative to the root for this record; it is absolute.) `result["model_version"]` is one `str` for a call of three loadings. `ToyBWR.data_is_released` is an attribute (not a method), as F-0276 check 7 expected.

The 1.0.0 identifiers, for the record: 240 `bwr-toy-1.0.0+data.45cbb63666ac`, 560 `bwr-toy-1.0.0+data.fc2c1902f102`, 764 `bwr-toy-1.0.0+data.4aca1f6e3775`. The fragment describes 2.0.0; its `PENDING (value, M4.5)` marks stay.

### 3a.3 DC-7 and DC-8: the command line (M4.4-version 1.3; M4.10-package 1.4)

```
python -m toybwr --version | exit 0 | stdout ['bwr-toy-1.0.0+data.45cbb63666ac'] | stderr []
python -m toybwr --version --data toybwr/data/bwr_toy_data_560.json | exit 0 | stdout ['bwr-toy-1.0.0+data.fc2c1902f102'] | stderr []
python -m toybwr --version --random 5 --seed 0 | exit 0 | stdout ['bwr-toy-1.0.0+data.45cbb63666ac'] | stderr []
python -m toybwr --version --data <tmp>/missing.json | exit 2 | stdout [] | stderr ["error: FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/missing.json'"]
python -m toybwr --random 5 --seed 0 | exit 0 | stdout: header + 5 rows (6 lines) | stderr ['model: bwr-toy-1.0.0+data.45cbb63666ac']
python -m toybwr --reference | exit 0 | stdout (2 lines):
  pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
        0   700.7       0.0       24    28.80   1.260   2.465 -0.0093  2.193
  stderr ['model: bwr-toy-1.0.0+data.45cbb63666ac']
```

Standard output of every table run is byte-identical to B0 (3a.7). The `model:` line is the only line on standard error. `--reference` gives one row, labelled `0`.

### 3a.4 DC-8: when the identifier changes (M4.4-version 1.4)

```
1.4 | ctl changed: result model_version = bwr-toy-1.0.0+data.45cbb63666ac.modified | m.version = bwr-toy-1.0.0+data.45cbb63666ac
1.4 | lim['SDM_min'] changed: result model_version = bwr-toy-1.0.0+data.45cbb63666ac.modified
1.4 | copy under another name/folder: version = bwr-toy-1.0.0+data.45cbb63666ac | released True
1.4 | changed copy: version = bwr-toy-1.0.0+data.1811e82b9bef.local | released False
1.4 | about text only changed: version = bwr-toy-1.0.0+data.45cbb63666ac | released True
```

(`ctl` change: `max_iter` + 1; `lim` change: `SDM_min` x 1.01; changed copy: `cycle.k_target` + 0.001.)

### 3a.5 DC-8: diagnostic keys (Part 2, Part 3) and GA code (Part 4)

```
2 | 240: n_solve_unconverged int64 (2,) [0, 0] | search_converged bool (2, 8) all True True | rpf_states (2, 8, 60)
2 | 560: n_solve_unconverged int64 (2,) [0, 0] | search_converged bool (2, 8) all True True | rpf_states (2, 8, 140)
2 | 764: n_solve_unconverged int64 (2,) [0, 0] | search_converged bool (2, 8) all True True | rpf_states (2, 8, 191)
2 | rod control off: search_converged all True True (1, 8)
4.1 | identities: {'MODEL_VERSION': True, '__version__': True, 'RELEASED_DATA_SHA256': True, 'data_sha256': True, 'ToyBWR': True, 'ToyBWRInputError': True}
4.1 | toybwr.ToyBWR(): version bwr-toy-1.0.0+data.45cbb63666ac | released True | data_path toybwr/data/bwr_toy_data.json
4.1 | ssga.bwr_toy.ToyBWR(): version bwr-toy-1.0.0+data.45cbb63666ac | released True | data_path toybwr/data/bwr_toy_data.json
4.1 | ssga.bwr_toy.model(): version bwr-toy-1.0.0+data.45cbb63666ac | released True | data_path ssga/data/bwr_toy_data.json
python -m ssga.bwr_toy --version | exit 0 | stdout ['bwr-toy-1.0.0+data.45cbb63666ac'] | stderr []
python -m ssga.bwr_toy --random 2 --seed 0 | exit 0 | stdout: header + 2 rows | stderr ['model: bwr-toy-1.0.0+data.45cbb63666ac']
4.1 | BWR-cost.model_version = bwr-toy-1.0.0+data.45cbb63666ac | in vars: True
4.1 | BWR-margin.model_version = bwr-toy-1.0.0+data.45cbb63666ac | in vars: True
4.1 | T1 has model_version: False
```

The 1.0.0 reference loadings give S + 1 = 8 states on each core. **Part 4.2 and 4.3** (the keys and lines the GA scripts add, the mixed-version message, exit code 2 and `--allow-mixed-models`) are checked word for word by `tests/test_saved_results_stamp.py` (8 passed at `500046e`), which runs each script. The built texts, from that test and build note K5 5:

```
error: results for <problem> come from more than one model version: <id1> (<n1> runs), <id2> (<n2> runs); analyse them separately, or pass --allow-mixed-models to combine them
Warning: results combine more than one model version (--allow-mixed-models): T1: <id1> (<n1> runs), <id2> (<n2> runs)
Model version: <id> (<n> runs)
```

The error line matches 4.3 exactly. Notes for the Writer: (a) the warning line is the first line of `results.md`, followed by one blank line and `# Benchmark results`; several mixed problems share that one line, separated by `; `, so "one line for each mixed problem" in 4.3 should read "one line that names each mixed problem and its identifiers"; (b) `Model version:` goes between `## <problem>` and the table, as 4.2 says.

### 3a.6 DC-9 and DC-10: every input-check message (M4.3-errors 1.3 to 1.5, Part 2, Part 3)

One run per rule (`dc_errors.py`; the edited file is always named `bwr_toy_data.json`; `<tmp>` is a temporary folder):

```
E-L01 | missing file | FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/nosuch.json'
E-L02 | invalid JSON | ToyBWRInputError: bwr_toy_data.json: not valid JSON at line 2 column 6 (Expecting ':' delimiter)
E-L03 | missing section cycle | ToyBWRInputError: bwr_toy_data.json: missing section 'cycle'
E-L04 | missing key cycle.k_target | ToyBWRInputError: bwr_toy_data.json: missing key 'cycle.k_target'
E-L05 | cycle.n_steps = 0 | ToyBWRInputError: bwr_toy_data.json: cycle.n_steps must be an integer >= 1; got 0
E-L05 | cycle.n_steps = 2.5 | ToyBWRInputError: bwr_toy_data.json: cycle.n_steps must be an integer >= 1; got 2.5
E-L05 | cycle.k_target = true | ToyBWRInputError: bwr_toy_data.json: cycle.k_target must be a finite number > 0; got True
E-L05 | cycle.k_target = NaN | ToyBWRInputError: bwr_toy_data.json: cycle.k_target must be a finite number > 0; got nan
E-L06 | asymmetric outline | ToyBWRInputError: bwr_toy_data.json: geometry.quarter_row_lengths must give an outline symmetric about the diagonal (octant symmetry)
E-L06 | node_width_cm = 0 | ToyBWRInputError: bwr_toy_data.json: geometry.node_width_cm must be > 0; got 0
E-L07 | diffusion.hot.albedo = 1.2 | ToyBWRInputError: bwr_toy_data.json: diffusion.hot.albedo must be in [0, 1]; got 1.2
E-L08 | fuel_types.B.b = -0.01 | ToyBWRInputError: bwr_toy_data.json: fuel_types.B.b must be a finite number >= 0; got -0.01
E-L08 | fuel_types.A.k0 = NaN | ToyBWRInputError: fuel-type field 'k0' must be finite numbers
E-L08 | fuel_types.A.k0 = 0 | ToyBWRInputError: fuel types need k0 > 0, k_peak > 0 and E_bo >= 0
E-L08 | fuel_types.A.k_peak = -1 | ToyBWRInputError: fuel types need k0 > 0, k_peak > 0 and E_bo >= 0
E-L09 | cycle.dE_step_GWd_t = 0 | ToyBWRInputError: bwr_toy_data.json: cycle.dE_step_GWd_t must be > 0; got 0
E-L10 | limits.SDM_min = 0 | ToyBWRInputError: bwr_toy_data.json: limits.SDM_min must be > 0; got 0
E-L10 | limits.SDM_min = NaN | ToyBWRInputError: limit 'SDM_min' must be a finite number, got nan
E-L10 | limits.bundle_power_limit_MWt = NaN | ToyBWRInputError: limit 'bundle_power_limit_MWt' must be a finite number, got nan
E-L11 | control.ceiling_width = 0 (ceiling mode) | ToyBWRInputError: bwr_toy_data.json: control.ceiling_width must be > 0 in ceiling mode; got 0
E-L11 | control.mode = 'bogus' | ToyBWRInputError: control mode must be 'sequence' or 'ceiling'
E-L11 | control.rank_by = 'bogus' | ToyBWRInputError: control rank_by must be 'haling', 'kinf' or 'power'
E-L11 | control.max_iter = 0 | ToyBWRInputError: control needs an integer max_iter >= 1 and booleans enabled and pc
E-L11 | control.enabled = 'yes' | ToyBWRInputError: control needs an integer max_iter >= 1 and booleans enabled and pc
E-L11 | control.pc = 'yes' | ToyBWRInputError: control needs an integer max_iter >= 1 and booleans enabled and pc
E-L11 | control.k_crit = -1 | ToyBWRInputError: control field 'k_crit' must be a finite number >= 0
E-L11 | control.search_tol_dk = -1 | ToyBWRInputError: control field 'search_tol_dk' must be a finite number >= 0
E-L11 | control.x_guess = nan | ToyBWRInputError: control field 'x_guess' must be a finite number >= 0
E-L12 | inventory[17].type = 'C' | ToyBWRInputError: bwr_toy_data.json: inventory[17].type 'C' is not a defined fuel type (defined: A, B)
E-L12 | inventory[3].exposure = 71 (or -1) | ToyBWRInputError: candidate exposures must lie in 0-70 GWd/t
E-L13 | fewer candidates than positions | ToyBWRInputError: inventory has 59 candidates, fewer than the 60 core positions
E-L14 | reference_pattern with a duplicate (or too short) | ToyBWRInputError: reference_pattern must list n_pos distinct candidate ids, one per position
E-L15 | k-inf not positive over a cycle | ToyBWRInputError: k-inf curves go non-positive within the exposure range of a cycle
E-E01 | decode (5, 247) | ToyBWRInputError: ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78); got (5, 247)
E-E01 | decode NaN | ToyBWRInputError: ToyBWR.decode(keys) [bwr_toy_data.json]: keys must be finite; got nan at loading 0, candidate 3
E-E01 | decode empty (0, 78) | ToyBWRInputError: ToyBWR.decode(keys) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 78)
E-E01 | decode 1D length 77 | ToyBWRInputError: ToyBWR.decode(keys) [bwr_toy_data.json]: keys must have shape (P, 78) or (78,); got (77,)
E-E02 | decode keys -0.01 and 1.01 | no error
E-E03 | encode candidate 12 twice | ToyBWRInputError: ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate 12 appears twice
E-E03 | encode id 78 | ToyBWRInputError: ToyBWR.encode(pattern) [bwr_toy_data.json]: candidate ids must be 0..77; got 78 at position 4
E-E04 | loading 3 candidate 12 at 7 and 22 | ToyBWRInputError: ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: loading 3 loads candidate 12 at positions 7 and 22
E-E04 | float pattern | ToyBWRInputError: ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: pat must be integer candidate ids; got dtype float64
E-E04 | empty batch | ToyBWRInputError: ToyBWR.evaluate_patterns(pat) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 60)
E-E05 | type -1 at loading 0, position 5 | ToyBWRInputError: ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: fuel-type index must be 0..1 (A, B); got -1 at loading 0, position 5
E-E05 | empty batch | ToyBWRInputError: ToyBWR.evaluate_loading(t) [bwr_toy_data.json]: at least one loading is needed; got shape (0, 60)
E-E06 | exposure 15000 at loading 2, position 0, type A | ToyBWRInputError: ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposure 15000 GWd/t at loading 2, position 0 gives non-positive k-inf for type A; exposures are in GWd/t (was MWd/t passed?)
E-E06 | negative exposure | ToyBWRInputError: ToyBWR.evaluate_loading(E0) [bwr_toy_data.json]: exposures must be >= 0 GWd/t; got -1 at loading 1, position 3
E-E07 | fresh (60,) with t (4, 60) | ToyBWRInputError: ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)
E-E07 | cost shape (3,) with P = 4 | ToyBWRInputError: ToyBWR.evaluate_loading(cost) [bwr_toy_data.json]: cost must have shape (4,); got (3,)
reference_keys() | no reference_pattern | ToyBWRInputError: the data file has no reference_pattern
E-E08 | map 2 NaN at a fuel position of map 0 | ToyBWRInputError: solve_core(kinf_map): map 2 has NaN at fuel position (0, 5) of map 0
E-E09 | kinf of 140 against a 60-node Ainv | ToyBWRInputError: power_iteration(kinf): last dimension must be 60 to match Ainv; got 140
E-E09 | tol = 0 | ToyBWRInputError: power_iteration(tol): tol must be a finite number > 0; got 0
E-E10 | symmetry 'half' | ToyBWRInputError: build_operator(params): symmetry must be 'quarter' or 'none'; got 'half'
3.1 | core_data_path(560) | returns toybwr/data/bwr_toy_data_560.json (absolute)
3.1 | core_data_path(300) | ToyBWRInputError: core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 300
3.1 | core_data_path(560.0) | ToyBWRInputError: core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got 560.0
3.1 | core_data_path(True) | ToyBWRInputError: core_data_path(n_assemblies): n_assemblies must be 240, 560 or 764; got True
Part 2 | decode 1D (78,) -> shape (1, 60)
Part 2 | evaluate_patterns 1D -> per-loading key shapes: {'keff': (1, 8), 'L_efpd': (1,), 'cost': (1,), 'n_fresh': (1,), 'rpf_states': (1, 8, 60)}
adapter | ssga.bwr_toy.ToyBWRInputError is toybwr.ToyBWRInputError: True | subclass of ValueError: True | __module__: toybwr.checks
CLI | python -m toybwr --keys <tmp>/k_shape.csv | exit 2 | stderr: 'error: ToyBWRInputError: each key row needs 78 values; got shape (2, 77)'
CLI | python -m toybwr --keys <tmp>/k_nan.csv | exit 2 | stderr: 'error: ToyBWRInputError: keys must be finite numbers in [0, 1]'
CLI | python -m toybwr --keys <tmp>/k_range.csv | exit 2 | stderr: 'error: ToyBWRInputError: keys must be finite numbers in [0, 1]'
CLI | python -m toybwr --random -1 | exit 2 | stderr: 'error: ToyBWRInputError: --random must not be negative'
CLI | python -m toybwr --data <tmp>/nosuch.json | exit 2 | stderr: "error: FileNotFoundError: [Errno 2] No such file or directory: '<tmp>/nosuch.json'"
CLI | python -m toybwr --keys <tmp>/nosuch.csv | exit 2 | stderr: 'error: FileNotFoundError: <tmp>/nosuch.csv not found.'
CLI | python -m toybwr --data <tmp>/noref.json --reference | exit 2 | stderr: 'error: ToyBWRInputError: noref.json has no reference_pattern'
CLI | python -m toybwr --reference --random 3 | exit 2 | stderr: usage: python -m toybwr [-h] [--data DATA] [--keys KEYS | --random RANDOM | --reference] [--seed SEED] [--version]
                                                     python -m toybwr: error: argument --random: not allowed with argument --reference
```

Every command-line error writes nothing to standard output. `from toybwr import ToyBWRInputError` works.

**What the Writer must change in M4.3-errors** (the fragment predates SPEC-TECH-001 v7.5, which chose the form with brackets for E-E03 to E-E07, F-0281 item 2):

1. 1.4 table, rows `encode`, `evaluate_patterns`, `evaluate_loading(t)`, `evaluate_loading(E0)`: add ` [bwr_toy_data.json]` after the context, as in the outputs above. The `fresh` row's example has no brackets either; the built text is `ToyBWR.evaluate_loading(fresh) [bwr_toy_data.json]: fresh must have shape (4, 60); got (60,)`.
2. The empty-batch row: the built line ends `at least one loading is needed; got shape (0, <n_pos>)` (or `(0, <n_cand>)` for `decode`).
3. 1.3, the "earlier wording" list: every quoted text matches the run. The control texts the fragment marks PENDING are the six E-L11 lines above (no file name in front). The three post-layout texts are the E-L13, E-L14 and E-L15 lines above.
4. 1.5: the key-file texts are `each key row needs <n_cand> values; got shape (<rows>, <cols>)` and `keys must be finite numbers in [0, 1]` (the same text for NaN and for a value outside [0, 1]). The `--random` and both `--reference` lines match the fragment. The illustrative values (E-L02 line and column, the E-E04 candidate 41, the E-E08 position (3, 4)) are examples of the form; the form matches.

Every other example in 1.3 and 1.4 matches the run word for word, apart from the illustrative values. The `ToyBWRInputError` identity of Part 4 and the call form of Part 3 hold.

### 3a.7 DC-11: no B0 command-line text is an error text

The B0 baseline (`toybwr/tests/data/bwr_toy_regression_baseline_v0.json`, key `cli`) stores three command-line runs, `python -m ssga.bwr_toy --random 5 --seed 0 --data <file>` for the 240, 560 and 764 data files. In each, the return code is 0, standard error is empty, and standard output is the table (a header that starts `pattern  L_EFPD` and 5 rows); none has an `error` line.

At `500046e` I ran the same three commands through both `python -m ssga.bwr_toy` and `python -m toybwr` (data from `ssga/data/` and `toybwr/data/`):

```
c240 ssga.bwr_toy rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.45cbb63666ac
c240 toybwr       rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.45cbb63666ac
c560 ssga.bwr_toy rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.fc2c1902f102
c560 toybwr       rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.fc2c1902f102
c764 ssga.bwr_toy rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.4aca1f6e3775
c764 toybwr       rc 0 | stdout == B0: True | error lines: [] | stderr: model: bwr-toy-1.0.0+data.4aca1f6e3775
```

So the lock's CLI comparison compares tables, not error texts, and the only change at 1.0.0 is the new `model:` line on standard error.

### 3a.8 DC-7: the README Quick Start at the end of M4.4

From the repository root of the `500046e` export (`pip install` not rerun; the packages are installed):

| README line | Result |
|---|---|
| `python -m pytest tests` | `1 failed, 186 passed` in 56 s. The one failure is `tests/test_toybwr_suite.py::test_toybwr_suite_passes_in_own_process`, which runs `toybwr/tests` (`1 failed, 367 passed, 2 skipped`); the failing test there is the V-13 (b) known exception (F-0287). No test skips for M4.3 or M4.4; the two skips are the GA-glue problem triples of `toybwr/tests/test_regression.py` |
| `python -c "from ssga import PROBLEMS, run; ..."` (T1) | exit 0, 0.2 s; prints the result dictionary (`best_c` 0.00236...) |
| `python -c "from ssga import run; from ssga.bwr_toy import BWR_PROBLEMS; ..."` (BWR-cost) | exit 0, 34 s; prints the result dictionary (`best_c` 0.0, `s_acc` 28.8) |
| `python benchmarks/run_reference_ga.py --seed 0` (with `--out` to a scratch folder) | exit 0, 67 s; `run_seed0.json` has top-level `model_version` = `bwr-toy-1.0.0+data.45cbb63666ac`; `run_seed0.txt` and standard output both end with `model: bwr-toy-1.0.0+data.45cbb63666ac` |

I did not run `python benchmarks/run_cpga.py --seeds 0 1 2 3 4` (five seeds; no M4.4 text in it).

## 2b. Results at the 1.0.0 candidate (version 3)

| Test | Pass/Fail | Evidence | Finding |
|---|---|---|---|
| DC-5c (M4.10-package v3 2.4, the rewritten rebinding example, run as written) | Pass: the steps work, the counts of the table hold for a random loading, and the numbers are unchanged. The stated count, 112, does not hold for every loading: the reference loading gives 120 | 3b.1 | F-0291 confirmed (closed); F-0292 (the count) |
| DC-12a (M4.3-errors v2 1.5, "A bad data file" on the command line; F-0294 item 1) | Pass | 3b.2 | F-0294 |
| DC-12b (M4.3-errors v2 1.5, "`--random 0` gives 5 loadings, as before"; F-0294 item 2) | Pass: 5 rows, exit 0, byte-identical to B0 | 3b.3 | F-0294 |

## 3b. Exact outputs at the 1.0.0 candidate

Every command ran from the repository root of a `git archive b1f1c6f` export, with that root on `PYTHONPATH`. Python 3.13.18, numpy 2.5.3. The script of 3b.1 is `dc5c.py` in my run folder (`_runs/D-0021-te/`).

### 3b.1 DC-5c: M4.10-package v3 2.4, run as written

The script uses the fragment's code word for word: `original = toybwr.model._SOLVERS["cheb-v0"]`, the counting `my_wrapper` with `global calls`, the assignment of step 1 and the restore of step 4. For step 2 it builds a new model and evaluates one loading alone (`evaluate_patterns(pat[None])`), through `toybwr.ToyBWR` and through `ssga.bwr_toy.ToyBWR`. "Same numbers" compares every result key byte for byte with a run without any wrapper. I ran two loadings of the 240 core: the reference loading, and one random loading (`decode(default_rng(0).random((1, 78)))`).

```
reference: _SOLVERS['cheb-v0'] = my_wrapper, built through toybwr.ToyBWR: calls = 120; same numbers: True
reference: _SOLVERS['cheb-v0'] = my_wrapper, built through ssga.bwr_toy.ToyBWR: calls = 120; same numbers: True
  restored: True
reference: ssga.bwr_toy.power_iteration = my_wrapper: calls = 0; same numbers: True
reference: toybwr.model.power_iteration = my_wrapper: calls = 0; same numbers: True
random (default_rng(0)): _SOLVERS['cheb-v0'] = my_wrapper, built through toybwr.ToyBWR: calls = 112; same numbers: True
random (default_rng(0)): _SOLVERS['cheb-v0'] = my_wrapper, built through ssga.bwr_toy.ToyBWR: calls = 112; same numbers: True
  restored: True
random (default_rng(0)): ssga.bwr_toy.power_iteration = my_wrapper: calls = 0; same numbers: True
random (default_rng(0)): toybwr.model.power_iteration = my_wrapper: calls = 0; same numbers: True
build only: calls = 0
solve_core: calls = 0
```

What holds as written:
- Rebinding `ssga.bwr_toy.power_iteration` and rebinding `toybwr.model.power_iteration` each reach the model 0 times.
- The table entry reaches it through both names, and the numbers are unchanged.
- The restore works.
- Neither the build nor `solve_core` goes through the entry ("It does not cover `solve_core`, or the one solve the model makes when you build it").
- The 112 of step 3 and of the table is right for a random loading, and matches DC-5 and DC-5b (one random loading).

What does not hold: the number of solves depends on the loading, through the rod-search iterations. The reference loading, which a reader is likely to try first, gives 120. The text gives 112 as the count "for one evaluation of one loading", with no "for example". I raise this as F-0292 (polish, for the Writer). It does not affect F-0291, whose point (the name the model looks up) is now right. What the Writer can clear: the PENDING (check, F-0291) mark, once the count is worded as an example (F-0292).

### 3b.2 DC-12a: a bad data file on the command line

`bad_nsteps.json` is a copy of `toybwr/data/bwr_toy_data.json` with `cycle.n_steps` set to 0, in the repository root.

```
== python -m toybwr --data bad_nsteps.json
exit 2
stdout bytes 0
error: ToyBWRInputError: bad_nsteps.json: cycle.n_steps must be an integer >= 1; got 0
== python -m ssga.bwr_toy --data bad_nsteps.json
exit 2
stdout bytes 0
error: ToyBWRInputError: bad_nsteps.json: cycle.n_steps must be an integer >= 1; got 0
```

`python -m toybwr --version --data bad_nsteps.json` gives the same error line, also with exit 2, as 1.5's last sentence says. This is exactly the line F-0294 expects: `error: ToyBWRInputError: ` followed by the 1.3 load-time message. The file is named by its base name.

### 3b.3 DC-12b: `--random 0`

```
== python -m toybwr --random 0 --seed 0
exit 0
pattern  L_EFPD  shortfall  n_fresh  cost_M$  PBPR    RPFmax   SDM     cv
      0   523.6      96.4       22    26.20   1.602   3.135  0.0149  0.602
      1   384.0     236.0       19    23.10   1.144   2.238  0.0234  0.144
      2   462.9     157.1       20    24.00   1.187   2.323  0.0140  0.187
      3   473.1     146.9       24    28.80   1.136   2.222  0.0360  0.136
      4   529.7      90.3       23    27.50   1.223   2.392  0.0146  0.223
-- stderr:
model: bwr-toy-1.0.0+data.45cbb63666ac
```

That is 5 loadings, exit 0. `python -m ssga.bwr_toy --random 0 --seed 0` prints the same table and the same standard-error line. Standard output of `--random 0 --seed 0` has MD5 `eead406c5bb252e63704aa2ec1d99ff3`. That equals the output of `--random 5 --seed 0` at the candidate, and the output of `python -m ssga.bwr_toy --random 0 --seed 0` on an export of B0 (`2de313f9`), exit 0. So "as before" holds byte for byte. What the Writer can clear: both PENDING (check, F-0294) marks of 1.5, as written.

## 4. Checks still open

| Check | When | What I will record |
|---|---|---|
| 8 | M4.12 | for 2.0.0: test count and run time of `python -m pytest tests`, the file name of the final regression baseline, and its numpy version |

## 5. How to repeat

1. `git -C /home/user/ga-team archive 785b7af | tar -x -C <empty folder>` (for 3a: `500046e`; for 3b: `b1f1c6f`), then `cd` into that folder.
2. Run each command of section 3 as written. For DC-6, make a second export, edit the one value, and run the two test files.
3. Compare the outputs with this file. The tables and messages must match byte for byte. Times will differ.
