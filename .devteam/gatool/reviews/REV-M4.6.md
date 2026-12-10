---
id: REV-M4.6
type: review
author_role: qa-reviewer
milestone: M4.6
version: 1
status: draft
owner: team
inputs: [DOCS-GEN-001 v2 (user guide), DOCS-GEN-002 v2 (programmer's manual), GLOSSARY v1, BRIEF-001 v2, UC-001, SPEC-REV3-DELTA v8, SPEC-BEH-001, SPEC-TECH-001 v8 (Section 4, M4.6 row; Sections 3.7, 5, 8), BN-M4.4 with its addendum, BN-M4.5a, F-0100, F-0105, F-0123, F-0139, F-0140, gatool/ and benchmarks/gatool_matrix.py and tests/gatool/ at 73bf5bc (read only), .quickdev/gatool/bundle/README.md, CLI help at 73bf5bc]
visible_to: [team-lead, qa-reviewer, technical-writer, engineer, liaison]
---
# QA review REV-M4.6 of the general documentation (user guide and programmer's manual, version 2)

Verdict: pass with fixes

## Summary (first person)

I checked the user guide (DOCS-GEN-001 v2) and the programmer's manual (DOCS-GEN-002 v2) against the code at the M4.5 commit 73bf5bc and against the M4.6 row of technical v8 Section 4. I read the code in an extract of 73bf5bc (`git archive`) outside the repository. There I ran only `python3 -m gatool --help`, the help of each command, `list`, and short `check` commands. I ran no tests and no seeds.

The documents are complete and accurate. Every command, option, parameter, error, warning and module is covered. Every named topic of the M4.6 row is present. The freeze record agrees with BN-M4.4 and its addendum. The F-0105 text quotes delta v8 Section 9.1 word for word. I found two minor documentation defects and no blocker or major:
- **F-0146:** the user guide quotes the generation-0 text of delta v7, not v8. Its third bullet says the `specpga` preset draws its fresh values uniformly in generation 0, which contradicts v8, the quote's own second bullet and the code.
- **F-0147:** four pointers in the programmer's manual are wrong: E17 is placed in `fuel.resolve_fuel`; test 12 is placed in `test_wiring.py`; the appendices say they come from "the frozen commit" though they come from 73bf5bc; and `repairs` is missing from the design record.

I confirm F-0100. The README §4 status rows 1e, 6e, 8, 9 and 10 and the user-guide sections named in its Resolution match the code at 73bf5bc. I closed F-0100, as its triage allows.

## Spec compliance

**Commands, options and help (B-2.x, F-0140).** I ran `--help` at the top level and for `list`, `check`, `run` and `compare`. UG Section 5.4 quotes `run --help` exactly. The option table covers the positional `config` and all ten options. UG Section 5.4 and item 14 of Section 15 record what the help leaves undescribed: `check`, `run` and `compare` at the top level, and `compare`'s folder argument. PM Section 3.3 records the same (F-0152). I raise no new finding on it.

**`list` (F-0139).** UG Section 5.1 quotes the 16 rows exactly as the code prints them. It also explains the four kinds of status and gives the `--variant cp` / `--preset cpga` example.

**Parameters.** I compared each table of UG Section 6 with `settings.DEFAULTS`, `_RANGES`, `_FIG_RANGES` and `TOKEN_FOM` at 73bf5bc. Every key of every section is there with the right default and range:
- `[run]`: 6 keys. `[ga]`: 7. `[heuristics]`: 3.
- `[fom]`: `f0`, `f_floor`, and the six figures with their keys.
- `[fuel]`: `fresh_types` and the `<type>` rows. `[ref]`: 1.
- `[cp]`: 11. `[ss]`: 5. `[spe]`: 6.

The token changes of `af` and `ss` match `TOKEN_FOM`.

**Errors and warnings.** `grep` finds E1 to E17 (no E12 (c)) and W1 to W7 in `gatool/`. The `"E0"` strings in `genomes.py` are exposure keys, not codes. UG Section 13 describes every code with its condition. I ran `check` on 14 cases, and the codes and texts agree with UG Sections 7, 13 and 14:
- W1 and W3: `--preset cpga --set cp.fresh_gene=loading`, `--variant cp --set cp.fresh_gene=enrichment_gd`, and `["A", "B"]`.
- The UG Section 7.5 W7 example and the UG Section 7.8 W6 example print exactly as quoted, including the frozen-design clause.
- E1, E6 (both kinds), E11, E13 (42 types listed), E14 and E17.
- The `--seeds` message of UG Section 13.3.
- UG Section 14.3 (W3 and W5 naming `cp+af+ss`) and UG Section 4 step 3 (W1 only).

`check --fresh-types E45G4,E46G4` prints the identifier and the `E45G4` line of UG Section 7.2 exactly. It also prints the bounds and A and B loadings of UG Sections 7.4 and 7.6.

**Outputs.** I checked UG Sections 8.1 to 8.4 against `runner._design`, `_seed`, `_text`, `_row`, `write_summary`, `compare.compare` and `loop.run_seed`. They agree on these points:
- the run-file fields;
- the hall of fame in R12's form since 73bf5bc (F-0125);
- `n_fresh_by_type`;
- the summary's lines and its two times;
- the `n/a` rule of the summary and of compare (F-0123: `yes`/`no`/`n/a`, `n_efpd_extrapolated` counting only true flags, `[x]` only on a true flag);
- the order of the six compare blocks;
- the generation columns;
- the stored-run reader.

**Resume.** UG Section 11 matches `settings.seed_state` and `runner.run`: the five states, the skip line, the clean-up, partial reruns, added seeds, the failed-seed message and the absence of a lock. The driver paragraph matches `benchmarks/gatool_matrix.py`: the blocks, the default options, the wave rule and the exit codes 0, 3 and 2.

**The M4.6 row, topic by topic:**

| Topic | Where | Result |
|---|---|---|
| Batch-map rule 3 with a worked example | UG 10.2 | Present. The rules match `reference_ga.fixed_batch_map` (lines 242–278) |
| Resume procedure | UG 11 | Present, matches the code |
| A selection (also `["A", "B"]`) is a different problem, with its own window and identifier | UG 7.3 | Present |
| Loading gene and even first draw (decision #17) | UG 7.6 | Present |
| Quoting Δ3.4 item 2 on generation 0 | UG 7.6 | Present, but quotes v7's wording (**F-0146**) |
| `[fuel.<type>]`, override, W7 (decision #15) | UG 7.5 | Present, example verified |
| Presets' old gene | UG 3.2, 7.7 | Present |
| W6 | UG 7.8 | Present, example verified |
| Extrapolated lengths and flag, also before 2.2.0 (F-0081) | UG 9.1, 9.2 | Present |
| Measured accuracy as delta v8 Δ9.1 states it (F-0105), effect on fitness (F-0056) | UG 9.3 | Quote equal to delta v8 Section 9.1 word for word (I compared the normalized text by script) |
| Compare's and summary's `n/a` (F-0123) | UG 8.3, 8.4 item 3 and 6 | Present, matches `compare.py` lines 246–252 and `runner.py` line 398 |
| How `specpga` is verified (decision #16) | UG 12 | Present. The figures (t −0.90 to +0.85; +0.10 to −1.43 SE; 9 of 10 extrapolated) match BN-M4.4 |
| Import-order rule (technical 3.6) | UG 5.6, PM 8 | Present, matches `gatool/__init__.py` and `runner.run` |
| F-0100's items | UG 8.2–8.4, 11, 15 item 12; PM 3.8 | Present (F-0100 closed) |

**Freeze record.** UG Section 12 and PM Section 13 agree with BN-M4.4 and its addendum:
- the frozen commit 88d908d, with its full hash;
- the M4.5 commit 73bf5bc, with its full hash, and what it changes;
- toybwr 2.2.0 at 576c314;
- the three identifiers;
- `VERIFIED_240_IDS`, which also matches `settings.py` lines 49–52;
- the test 16 figures and the suite counts (569 passed, 6 skipped);
- the 50- and 80-minute suite times of the addendum.

**Use cases.** UC-001 to UC-006 each have a section in UG Section 14, with the mistakes the use cases name.

**F-0123, F-0139, F-0140.** Each is documented as built: UG Sections 8.3 and 8.4, Section 5.1, and Section 5.4.

## Quality and security

The documents contain no secrets, no credentials and no personal data. Every command they show is read-only or writes to a folder the user names. They warn that two runs into one folder at once can remove each other's files (UG Section 11.4 and Section 15 item 7).

One statement depends on how M4.5b is run, so I could not confirm it here. UG Section 12 says every M4.5 matrix run file carries 73bf5bc. That holds only if the runs launch in the detached M4.5 worktree, as technical Section 8 item 3 requires, because `git_commit` records HEAD. The workspace HEAD is already past 73bf5bc.

## House standards (docstrings, voice, terms)

- **Voice (AC-7).** Both documents use Pete's voice. They open with "The purpose of the current work is". They say "the developers" for the team and "the tool" and "the user" elsewhere, with imperative steps. Neither uses "you" or "we". The five standalone "I"s in the manual are Appendix I. Most sentences are active. The passive forms that remain are short technical statements (for example "is refused (E1)"), and I raise no finding on them.
- **Terms.** Each document defines its terms where they first appear (for example problem, selection, pickable, the five seed states, the old cap and the frozen identifier). Both ship the glossary v1 as an appendix. The glossary defines every term of art I met in the two documents.
- **Docstrings.** This is not a code delivery. For the record, every function that the manual's tables cite has a docstring at 73bf5bc.

## Notebook audit (reproduced: not assigned)

No notebook is part of this delivery. Several numbers in the user guide come from earlier build notes and notebooks that are not among my inputs. I did not check them:
- the 106 of 2000 maps and location 58 in UG Section 10.2;
- the per-core reference costs of UG Section 3.3;
- the per-seed times of spec Table 20;
- the "about 9 minutes" test time.

## Test coverage

The documents describe the tests and do not add any. The manual's test table names every file in `tests/gatool/` at 73bf5bc (15 test files, `conftest.py` and `data/`). Its pointer for test 12 is wrong (F-0147, item 2). The README's row 6e cites test 12 correctly: `test_outputs.py::test_untried_options_run` covers all four untried options.

## Load and lean (the load I assumed; lean findings)

**Load.** I assumed one user who runs the command line or a Python script, and one long-run driver at a time per checkout. The documents state these limits themselves: no lock, a 2-hour cloud limit, and chunks of 95 minutes.

**Lean.** No lean finding applies to documentation. Every line range the manual's tables give matches the code at 73bf5bc (`ast` start and end lines for `gatool/`, the driver and the `ssga/` functions of PM Section 5); one end line is one line long (`genome_record`, 217–224). The shortcut register in PM Section 12 lists all 11 `shortcut:` markers that `grep` finds in `gatool/`, `tests/gatool/` and the driver, each at the line given. The source-listing appendices are stubs until M5, as planned.

## Findings raised

- **F-0146** (minor, defect, documentation, technical-writer): UG Section 7.6 quotes delta v7's generation-0 text. Its third bullet ("the `cpga` and `specpga` presets") contradicts delta v8, the quote's second bullet and the code. The fix is to quote v8.
- **F-0147** (minor, defect, documentation, technical-writer): four wrong pointers in the programmer's manual: E17 in `resolve_fuel`, test 12 in `test_wiring.py`, appendices "from the frozen commit", and `repairs` missing from Section 10.2.
- **F-0100**: confirmed and **closed** (dated line in the finding).

## Addendum 2026-12-09 (QA Reviewer, D-0008b H): confirmation of F-0145, F-0146 and F-0147

I reread the fixes and reran my own checks. I ran nothing but read-only `git` commands; I read the code at 73bf5bc with `git show`.

- **F-0145: closed.** BN-M4.4's addendum and BN-M4.5a each end their M4.5-commit text with the dated line that 73bf5bc has since been pushed. `git branch -r --contains 73bf5bc` still gives `origin/claude/project-thread-7dl3lh`. Commit d88b22f adds only that line (and a blank line) to each note.
- **F-0146: closed.** User guide v3 Section 7.6 quotes delta v8 Section 3.4 item 2 word for word and names version 8.
- **F-0147: closed.** Programmer's manual v3 has all four items right against 73bf5bc: E12 (a), (b), (e), W6 and W7 for `resolve_fuel`; test 12 on the `test_outputs.py` row; appendices from 73bf5bc; `repairs` in Section 10.2 (`genomes.py` line 243). `genome_record` is now 217–224.

**Scope of the v3 diffs.** The v2-to-v3 diff of the programmer's manual holds only F-0147's text, the version line, the inputs line and the status sentence. The v2-to-v3 diff of the user guide holds only F-0146's two lines, the same three header changes, and F-0141's one sentence after the driver paragraph in Section 11.4. Nothing else changed.

**New finding.** F-0141's sentence says that every driver run file carries W4 and "that wave's seed list". That is true at `--workers 4`, the value the guide shows. It is not true in general: with `--workers 5` or more, a configuration's call can have 5 or more seeds and no W4, and a wave that spans two configurations gives each run file only its own configuration's seeds. I raised **F-0164** (polish, defect, documentation, technical-writer). F-0141 itself stays with its finder, as its triage says.

The verdict of this review is unchanged: **pass with fixes**. The fixes of F-0146 and F-0147 are in; F-0164 is polish and does not hold M4.6.
