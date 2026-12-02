---
id: NOTE-F-0332-LOCK-MESSAGES
type: build-note
author_role: test-engineer
milestone: M5
version: 1
status: in-review
owner: team
inputs: [F-0332, tests/logs-T-M5-2/03-lock-model-side.log, tests/logs-T-M5-2/05-baselines-chosen.log, tests/results-M4.10.md, tests/TEST-RESULTS-2.0.0.md]
visible_to: [team-lead, writer, beta-tester, engineer, test-engineer, qa-reviewer, liaison]
---

# Note to the Writer (F-0332): the two model-side lock messages

Both messages come from the model-side lock reader, `toybwr/tests/test_regression.py`. `python -m pytest toybwr/tests` runs this reader. The whole-suite lock (`tests/test_bwr_toy_regression.py`) is a different reader and gives the messages that the guide already lists.

## 1. "not bit-identical to B0 (numpy … for B0, … now; B0 used one BLAS thread, OPENBLAS_NUM_THREADS=1 now)"

This comes from `test_case_bit_identical[<case>]`. I read it as: the reader recomputed one locked case, and the named output (here `c240_base/keff`) is not exactly the same, bit for bit, as the stored baseline. This check has no tolerance, so the message gives no difference `<d>`. The parenthesis compares the numpy version and BLAS thread setting of the baseline with those of this run, so the reader can see whether the environment could explain the change. In this message "B0" means the stored baseline that the reader compares with. At 2.0.0 that is `toybwr/tests/data/bwr_toy_regression_baseline_2.0.0` (`tests/logs-T-M5-2/05-baselines-chosen.log`), not the old v0 baseline.

## 2. "differs from the _2.0.0 baseline text"

This comes from `test_cli_text_bit_identical[<core>]`. The reader runs the `toybwr` command line for one core (240, 560 or 764) and compares the printed text with the text stored in the `_2.0.0` baseline. Any change in the printed text fails this test, again with no tolerance.

## Why the run still passes

On an unchanged installation the model-side lock passes. I measured 18 passed and 2 skipped at 2.0.0 (`tests/logs-T-M5-2/03-lock-model-side.log`). It passes because the model's `conftest.py` pins one BLAS thread, and with the same numpy (2.5.3) the model repeats its numbers bit for bit. The report header shows the pin: "toybwr tests: one BLAS thread". The two skips name "SPEC-TECH-001 7.3". They are the GA problem triples, which the whole-suite lock checks, so they are expected and are not failures.

In the Beta Tester's run, these lines were knock-on effects of the edited data file. Changing `cycle.target_EFPD` changes the computed outputs and the printed text, so every case test and every command-line test fails. The line that names the cause is the data-file message ("… differs from the released data file used for the baseline _2.0.0; …"). Restore the file and the run passes again. So the user should read that data-file line first, and treat the bit-identity lines as follow-on failures.

For a user whose numpy version or BLAS setup differs from the baseline's, these lines can appear even though nothing is wrong. The parenthesis then shows two different numpy versions or thread settings. A bit-identity failure alone does not show that the numbers are outside the reproducibility limits. The comparison against tolerances (for example 1 × 10⁻⁷ on k-eff) is done by the whole-suite lock, not by this reader. I have not tested a different numpy version (the sandbox has only 2.5.3). The guide's route for this case ("Your numbers differ from the released numbers") is for the Writer and Team Lead to decide.

## Glossary entries I propose

- **Bit-identical:** the same data type, shape and raw bytes. No tolerance is allowed.
- **B0 (in lock messages):** the stored baseline that the model-side lock compares with. At 2.0.0 it is the `_2.0.0` baseline.
- **BLAS thread:** a worker thread of the linear-algebra library that numpy and scipy use. With more than one thread, the order of additions can change, and so can the last bits of a result. The model's tests pin one thread.
