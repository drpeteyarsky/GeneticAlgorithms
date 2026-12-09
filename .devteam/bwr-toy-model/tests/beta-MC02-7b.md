---
id: BETA-MC02-7b
type: test-results
author_role: beta-tester
milestone: MC-02
version: 1
status: draft
owner: team
inputs: [UC-001, UC-002, UC-003, UC-004, UC-005, UC-006, README.md, docs/bwr-toy/user-guide/bwr-toy-user-guide.md, docs/bwr-toy/manual/bwr-toy-manual.md, docs/bwr-toy/release-notes-2.2.0.md, docs/glossary.md, BETA-MC02, F-0841, F-0842, F-0843, F-0844, F-0845, F-0867, F-0869]
visible_to: [team-lead, beta-tester, test-engineer, qa-reviewer, engineer, liaison]
---
# Beta report MC02-7b (task T-MC02-7b, release 2.2.0 docs fix round)

I used a fresh sandbox made from the released files at commit D2 (`_runs/D-0055-beta-tester/sandbox/`: `repo/`, a Python 3.13 venv), guided only by the README, the user guide, the manual, the release notes and the glossary. I ran UC-001, UC-005 and UC-006 in full from their appendices, gave UC-002 to UC-004 a quick pass, and reran the scenario of each finding I was asked to confirm. My scripts are in `sandbox/work/`. I ran them from the repository root with the root on `PYTHONPATH`, as section 1 says for a script stored outside the repository (without it, I got `No module named toybwr`, as documented). I did my one lock test on a copy, `work/repo2`, and changed no released file.

| Use case | Result (succeeded / stuck at step n / failed) | Findings |
|---|---|---|
| UC-001 Score a batch of loadings (full) | Succeeded. Every step of Appendix A gave the stated output: `78 60`; `(75,) (75, 8, 60)`; `True True`; `8 of 75 loadings are feasible`; `bwr-toy-2.2.0+data.ad4809074f80`; `True` for type/exposure against candidate ids; `[0.] [0]` without `fresh`; `(1,)`; `True True` on rescoring. Step 7 needs the GA code, which a model-only copy lacks (marked optional). The shape, duplicate-candidate and MWd/t mistakes gave the documented messages. The new common-mistakes row on `L_efpd` is correct: negative and far-extrapolated lengths both behave as it says. Sections 2.1 to 2.6 examples, including the new 2.6 step 3, ran as written with exact output. | F-0841, F-0842, F-0844, F-0845, F-0869 confirmed |
| UC-002 Reference loading from the command line (quick) | Succeeded. Table and identifier as in the guide; 560 and 764 references give 1081.7 and 1146.3 EFPD; `--random 5 --seed 0` on 764 gives 890.5 EFPD for loading 4. `--reference --random`, `--reference --fresh-types all` and the wrong folder gave the documented messages and exit codes. | none |
| UC-003 Switch to the 560- or 764-assembly core (quick) | Succeeded. `182 140`, `247 191`, `(3, 8, 140)`, the release-note identifiers, the shape message for keys sized 78, and 42 types from `fuel_loadings()`. | none |
| UC-004 Confirm the model is healthy (quick) | Succeeded. `python -m pytest toybwr/tests` gave 555 passed and 10 skipped in 43 s, with the 10 documented skip reasons; `python -m pytest tests` gave `ERROR: file or directory not found: tests`, as Appendix D predicts for a model-only copy. On a copy, an `about`-only edit kept the released identifier (as section 6.1 says); a cost edit gave the lock message and a `.local` identifier. The guide's quote of that message leaves out the baseline name `_2.2.0`. | F-0867 confirmed; F-0885 |
| UC-005 Inspect one design (full) | Succeeded. I followed section 10 and Appendix E on the default problem (random keys and reference), the 560 reference, a 764 library choice (12 states, `(16, 16)` map) and a far-extrapolated `["A", "B"]` random loading. The new step 4 output matched the guide exactly (`542.951274577777 False`, `0.0`; `1081.684187385527 True`, `4.057053855564497`), and it told me each time whether to trust the cycle length. Diagnostics clean throughout. | F-0844 confirmed |
| UC-006 Find where an input comes from (full) | Succeeded. Section 11 step 2 now finds rows for λ (14a), the loading basis (14b, 14c) and the A/B Gd2O3 content (10b), each with value, source or "assumed" statement, reasoning, verdict and grade; the values match all three data files. The guide lists only the wording "assumed, no published source found", not the new "assumed; no source on record", which the manual explains. | F-0843 confirmed; F-0884 |

**Confirmations**

| Finding | Result | Status |
|---|---|---|
| F-0841 (guide 2.2, "a few EFPD") | The new text and all six numbers reproduce (717.42/711.51, 1081.68/839.32, 1146.28/870.01 EFPD; 0.33, 4.06, 4.72 steps). | closed |
| F-0842 (negative `L_efpd`, flag `False`) | Table 7 now covers it; -310.6, -740.9, -1171.3 EFPD with flag `False` reproduce. The `L_extrap_efpd` definition now uses the data file's keys. | closed |
| F-0843 (λ and other inputs without a row) | Rows 10b, 14a, 14b, 14c present and correct against the data files. | closed (side gap F-0884) |
| F-0844 (walkthroughs miss the extrapolation flags) | Section 10, Appendix E and Appendix A updated; outputs exact. | closed |
| F-0845 (unreproducible random-key figures) | Keys named; every figure reproduces. | closed |
| F-0867 (misleading `"all"` hint and "MAJOR" wording) | Both stop-gaps and the release-note bullet are present and give the right action; the product messages are unchanged, as intended. | closed (side gap F-0885) |
| F-0869 (glossary pointer, 2.6 mapping example) | Glossary pointer in all three glossaries; example runs as written, and on a choice and a batch. | closed |

## Friction notes (first person)

- **The fixes read well together.** Section 2.2, Table 7, section 10 and Appendices A and E now tell the same story about extrapolated cycle lengths, and every number I checked came out exactly. Going straight to Appendix E, as a user would, I now meet the caveat at step 4.
- **Three wordings for "no source".** The manual now uses "assumed, no published source found" and "assumed; no source on record", and explains the difference; the guide names only the first (F-0884).
- **The lock-message quote.** The guide's quote lacks the `_2.2.0` that the product prints (F-0885). The new sentence on "MAJOR" is clear.
- **Still present, not re-raised (from my MC02 report).** The command-line table gives no mark on extrapolated cycle lengths (a documented limitation). The README's Quick Start lists `python -m pytest tests`, `ssga` and `benchmarks` commands that a model-only copy does not have. `fuel_loadings(["e45g4"])` gives no "did you mean" hint.
- **A script outside the repository** needs the root on `PYTHONPATH`. The guide says so in sections 1 and 2 and Appendix A, and the message pointed me straight there.
