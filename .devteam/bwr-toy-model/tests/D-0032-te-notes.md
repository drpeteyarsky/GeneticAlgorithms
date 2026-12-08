---
id: NOTE-D-0032-TE
type: test-results
author_role: test-engineer
milestone: M5
version: 1
status: in-review
owner: team
inputs: [D-0032 (Test Engineer task; F-0362 item c, F-0361), findings/F-0362.md, findings/F-0361.md, tests/TEST-RESULTS-2.0.0.md, "head cdbb624 of toybwr-hardening (git archive exports)"]
visible_to: [team-lead, writer, test-engineer, qa-reviewer, beta-tester, liaison]
---

# Note to the Writer (D-0032): the real `_v0` failure output, and the test counts at `cdbb624`

**Summary.**
- If a user changes the `_v0` baseline's commit, the documented message `baseline _v0 names commit …` does **not** appear in version 2.0.0. What the user sees instead is two failing tests named `test_b0_*`, each with a bare hash comparison (section 1).
- At `cdbb624`:
  - `python -m pytest tests` gives **228 passed, 1 skipped (229 collected)**.
  - `python -m pytest toybwr/tests` gives **397 passed, 8 skipped (405 collected)**, both in the full repository and in a model-only copy (section 2).
- I changed no test and wrote nothing to the repository. I raised no finding, so F-0367 is unused.

**How I ran it.**
- **Code:** fresh `git archive` exports of `cdbb6246e04c…` (`cdbb624`): two of the whole tree, and two of `toybwr/` and `requirements.txt` only (the model-only copies).
- **Environment:** Python 3.13.18, numpy 2.5.3, pytest 9.1.1. No `BWR_*` variable and no thread variable set.
- **Commands:** exactly as the guide gives them, with no extra flags.
- **The `_v0` change:** in one full copy and one model-only copy, I replaced the commit `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` in `toybwr/tests/data/bwr_toy_regression_baseline_v0.json` with `1111111111111111111111111111111111111111`. Nothing else changed.
- **Logs:** `tests/logs-D-0032/`.

## 1. What a user sees when the `_v0` commit is changed

### 1a. `python -m pytest toybwr/tests` (model-only, and the same in the full repository)

Result: `2 failed, 395 passed, 8 skipped`, exit 1. The failure section, exactly as pytest prints it (`f1-mo-v0changed.log`; the full-repository run, `f2-…`, prints the same):

```
=================================== FAILURES ===================================
_________ test_b0_kept_unchanged[bwr_toy_regression_baseline_v0.json] __________

name = 'bwr_toy_regression_baseline_v0.json'

    @pytest.mark.parametrize("name", sorted(B0_BYTES_SHA256))
    def test_b0_kept_unchanged(name):
        """7.6 ("All baseline files stay"), HOTWORTH 2: B0 is kept, byte for byte as at the 1.0.0 tag."""
        with open(os.path.join(DATA, name), "rb") as f:
>           assert hashlib.sha256(f.read()).hexdigest() == B0_BYTES_SHA256[name]
E           AssertionError: assert '82491575dc23...c3c1313922fdc' == '1526c53446ae...c771e5e115a9e'
E             
E             - 1526c53446ae3ff01557b9e6a380d3610e53154b4a7884b73acc771e5e115a9e
E             + 82491575dc23f9dc18024a91886d3195fa0654cfe13890b14f6c3c1313922fdc

toybwr/tests/test_step_baseline_metadata.py:111: AssertionError
_____________________ test_b0_metadata_has_no_step_fields ______________________

    def test_b0_metadata_has_no_step_fields():
        """7.3: B0's metadata records the B0 commit and has neither ``identifier`` nor ``decision``."""
        with open(os.path.join(DATA, "bwr_toy_regression_baseline_v0.json"), encoding="utf-8") as f:
            m = json.load(f)
>       assert m["commit"] == B0_COMMIT
E       AssertionError: assert '111111111111...1111111111111' == '2de313f9fd1e...46afc47066b52'
E         
E         - 2de313f9fd1ecc6d00c83d6e9f746afc47066b52
E         + 1111111111111111111111111111111111111111

toybwr/tests/test_step_baseline_metadata.py:118: AssertionError
=========================== short test summary info ============================
FAILED toybwr/tests/test_step_baseline_metadata.py::test_b0_kept_unchanged[bwr_toy_regression_baseline_v0.json]
FAILED toybwr/tests/test_step_baseline_metadata.py::test_b0_metadata_has_no_step_fields
================== 2 failed, 395 passed, 8 skipped in 42.42s ===================
```

What the Writer should know:
- **Two tests fail.** Both are in `toybwr/tests/test_step_baseline_metadata.py`.
  - `test_b0_kept_unchanged[bwr_toy_regression_baseline_v0.json]` checks the file's SHA-256. It fails on **any** change to the `_v0` files, not only to the commit, and it prints two 64-character hashes: the "-" line is the expected one, the "+" line is this file's.
  - `test_b0_metadata_has_no_step_fields` checks the commit field. It prints the expected commit (`-`) and the one in the file (`+`).
- **The printed text includes "B0".** The docstrings say "B0", and pytest prints them in the failure section. This is item b of F-0362: the docstrings stay for 2.0.0, and the glossary will define B0.
- **Both hashes at the top are shortened** with "…". The full values are on the `-` and `+` lines.
- **The time** is the run's own and varies.

### 1b. `python -m pytest tests` (full repository)

Result: `1 failed, 227 passed, 1 skipped`, exit 1 (`f3-full-tests-v0changed.log`).
- The only failing test is `tests/test_toybwr_suite.py::test_toybwr_suite_passes_in_own_process`. It runs the model's suite in its own process and fails with `AssertionError: python -m pytest toybwr/tests exited 1:`.
- Below that line, each line prefixed `E `, it repeats the last 40 lines of that run: the same two `test_b0_*` failures and their summary as in 1a.
- The short summary line reads `FAILED tests/test_toybwr_suite.py::test_toybwr_suite_passes_in_own_process - ...`.
- The GA-side lock (`tests/test_bwr_toy_regression.py`, 19 passed) and the adapter tests do not fail, because at 2.0.0 they read `_2.0.0`, not `_v0`.

### 1c. Does the documented `baseline _v0 names commit …` message exist?

**Yes in the code, but a 2.0.0 run never prints it.**
- The text is in `_metadata_mismatch` in `toybwr/tests/test_regression.py:94` and `tests/test_bwr_toy_regression.py:98`, with identical wording in the two copies. It is returned only when the baseline the lock chooses is `_v0`.
- The lock chooses `_v0` only for a model version 1.x, or for no version at all. At `MODEL_VERSION` 2.0.0 it chooses `_2.0.0` (callers: `test_regression.py:256`, `test_bwr_toy_regression.py:235`). So on 2.0.0 the message cannot appear in a normal run.
- The only other callers are the unit tests that check the message text: `toybwr/tests/test_version.py:522` and `tests/test_bwr_toy_adapter.py:726`. They print nothing when they pass.
- The guide's current line (user guide, "Messages that stop the model-only run", line 788 at `cdbb624`) therefore describes a message a 2.0.0 user does not see. I suggest replacing it with the output in 1a: the two `test_b0_*` failures, and the advice to restore the files in `toybwr/tests/data/`.

## 2. The commands the guide quotes, and their counts at `cdbb624`

Each run is on an unchanged export.

| Command (as the guide gives it) | Where run | Collected | Result | Log |
|---|---|---|---|---|
| `python -m pytest tests` | full repository (with the GA code) | 229 | **228 passed, 1 skipped** | `c1-collect-tests.log`, `r1-full-tests.log` |
| `python -m pytest toybwr/tests` | full repository | 405 | **397 passed, 8 skipped** | `c2-collect-toybwr.log`, `r2-full-toybwr.log` |
| `python -m pytest toybwr/tests` (model-only run: `toybwr/` and `requirements.txt` only, no GA code) | model-only copy | 405 | **397 passed, 8 skipped** | `c3-collect-mo.log`, `r3-mo.log` |

- **The skip in `tests`** is `tests/test_bwr_toy_adapter.py:694`, "at 2.x the tag is the version's own baseline".
- **The 8 skips in `toybwr/tests`** are the same with and without the GA code: 2 problem cases, 1 step-baseline test, and 5 in `test_version.py`.
- **Collected counts:** `--collect-only -q`. The pass and skip counts come from the plain commands.
- **For F-0361:** 228 passed, 1 skipped comes from `python -m pytest tests`, and it collects 229 tests. The guide's 199 was the count at `c477d3b`, before the two integration-test files (26 + 4 tests) were committed in `f729ca8`. The model's own count, 405 (397 passed, 8 skipped), is unchanged.
- **`tests` includes the model suite as one test.** `tests/test_toybwr_suite.py` counts as 1 test in `tests` even though it runs all 405 model tests in its own process. That is why the two counts do not add up.
