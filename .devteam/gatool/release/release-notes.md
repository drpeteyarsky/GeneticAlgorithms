---
id: RELEASE-NOTES-001
type: release-notes
author_role: release-manager
milestone: M7
version: 3
status: draft
owner: team
inputs: [D-0017 (M7: F-0257 and F-0258 as known gaps), F-0257, F-0258, REV-M7-docstrings, D-0016 (M7 release package), BRIEF-001 v2, DECISIONS (1 to 26 and the D-0015 and D-0016 Liaison logs), TEST-RESULTS-M5 v2, TEST-RESULTS-M6 v4, TEST-PLAN-001 v8, REV-M5, DOCS-GEN-001 v9 (user guide), DOCS-GEN-002 v11 (programmer's manual), DOCS-GEN-003 v5 (report), GLOSSARY v8, SPEC-TECH-001 v13, SPEC-BEH-001 v8, PLAN milestones v12, TEAM, F-0152, F-0198, F-0252, F-0209 (the Writer's R1 P-9 output, quoted by the Liaison), repo at 73bf5bc, 981212c, db54290, 37af2ca, 50d228f and d846cd2 (read only)]
visible_to: [team-lead, liaison, architect, engineer, test-engineer, qa-reviewer, technical-writer, release-manager]
---
# Release notes: gatool 1.0.0, first release (product code 73bf5bc with `__version__` "1.0.0")

## Release 1.0.0 (2026-12-10)

Pete asked for the first release to be tagged 1.0.0 after his sign-off (decision 28).  Therefore, the developers set `__version__` to "1.0.0" in `gatool/__init__.py` and in its test, and closed F-0252.  This is the only change to the product code since 73bf5bc.  The 410 run files of the M4.5 runs, the results at 981212c and the listings in Appendices A to K were made at 73bf5bc, so they carry "1.0.0.dev0"; they hold the same code apart from that string.  The full test suite passes at the 1.0.0 commit.  The other four known gaps (F-0152, F-0198, F-0257 and F-0258) remain.

Version 2 (2026-12-10, D-0017) uses the third person for the user (the Liaison's AC-7 read) and adds two deferred findings, F-0257 and F-0258 (docstrings in the product code), to the known gaps.  Nothing else changes.

These notes describe the first release of `gatool`.  Each statement names the document or commit it comes from, in brackets. "Results M5" is `tests/results-M5.md` version 2; "Results M6" is `tests/results-M6.md` version 4; "the log" is the decision log `log/decisions.md`.

## What This Does for the User

`gatool` is one tool that configures and runs genetic algorithm (GA) optimizations of the core loading pattern on the toy boiling water reactor (BWR) model [brief v2, Purpose].  A *core loading pattern* is the placement of fresh and burned fuel assemblies in the core; a *genetic algorithm* searches for good patterns by breeding and mutating a population of candidate patterns over generations.

With `gatool`, a user can:
- pick any valid combination of the five GA concepts the project built: the reference GA, the correlated phenotype GA (CPGA), the asymmetric fitness GA (AFGA), the sexual-selection GA (SSGA) and slicing with punctuated equilibrium (SPE) [brief v2, Success criteria; user guide v9, Section 1];
- run it on the 240-, 560- or 764-bundle core, with any parameter set (every parameter has a default) and any subset of the toy model's fresh fuel types [brief v2, Success criteria and AC-5];
- run it with one command, from the command line or from Python [brief v2, Success criteria; user guide v9, Sections 4 and 5];
- compare runs in one table and one figure [user guide v9, Section 5.5].

### What the release delivers against the acceptance criteria

The acceptance criteria (AC) are the customer's tests of the brief.  The verdicts below are Results M5's AC-by-AC table, with the later records named where they replace a verdict.

| AC | What it asks (brief v2) | Verdict | Source |
|---|---|---|---|
| AC-1 | Every behaviour of spec revision 2 Sections 3 to 8 | Met | Results M5, AC table (P-1 tests pass) |
| AC-2 | Every error E1 to E12 and warning W1 to W5 behaves as specified, before a run starts | Met | Results M5, AC table |
| AC-3 | The five presets match the stored 240-core results statistically | Met for all five presets | Results M5, AC table and P-2 (T16: 5 passed) |
| AC-4 | Fuel types are never hard-coded; the CP fresh gene is the assembly's U-235 and Gd2O3 loading | Met | Results M5, AC table |
| AC-5 | A per-problem list of available fresh fuel types | Met | Results M5, AC table |
| AC-6 | 10 seeds of all 12 valid combinations on the 240, 560 and 764 cores, plus the four parameter-set demonstrations, with tables | The runs and tables are met. Spec Section 9.2 on 560 and 764: not met; recorded as Pete decided (decision 20; F-0155 to F-0158, closed). See below. | Results M5, AC table and P-5 |
| AC-7 | A user guide, a programmer's manual with one source-listing appendix per module, and a verification and performance report, in Pete's voice | Met for its M5 part at M5.5. The listings check (P-9) passes at the fourth docs commit 5255b47 and again on the final documents (R1 run at 50d228f). The documents review REV-M6-docs version 5 is "pass", and the voice check's one miss was fixed. Pete confirmed the report, user guide, programmer's manual with Appendices A to K, and glossary (decisions 21 to 24). | Results M5, "AC-7 at M5 (M5.5)"; Results M6, Summary (version 4); the log, D-0015 Liaison log and decisions 21 to 24; F-0209 and F-0252 Resolutions (R1 P-9) |
| AC-8 | The repo's existing tests still pass; the variant modules' results are unchanged | Met | Results M5, AC table |
| AC-9 | Every shortcut of the quick-dev register is replaced or kept with a reason | Met (grep part) at M5.5 | Results M5, "AC-9 at M5.5" |

**What the Section 9.2 record means for the user (decision 20).**  Spec Section 9.2 is the check the spec sets for the 560- and 764-bundle cores, which have no stored earlier results to match.  The long runs do not meet it on either core for any combination [Results M5, P-5, S§9.2 table]:
- Part 1, every reported design obeys the decoder rules in every cycle: passes in all 24 cells (12 combinations on 2 cores).
- Part 2, the settling test: not met in all 24 cells (F-0155 for 560, F-0156 for 764).
- Part 3, the best F_ref is above the reference pattern's: not met in all 12 cells on 560 (F-0157), and not met on 764 for `af` and `cp+af` (F-0158).

Pete chose to record this result as it is, with the numbers and reasons, and to make no more runs (decision 20).  The runs themselves are complete and frozen [Results M5, C-1.0].  The verification and performance report gives the figures [user guide v9, Section 15 item 2].  Therefore, the 560 and 764 results can be used as measurements of how each combination behaves, but not as a verified match to a reference.

## What's included

| Part | Where | Commit | Source |
|---|---|---|---|
| Product code | `gatool/` (10 modules) and the additive changes to `ssga/reference_ga.py`, `ssga/cpga.py` and `ssga/specpga.py`; the matrix driver `benchmarks/gatool_matrix.py` | 73bf5bc (the M4.5 commit) | Results M5, header; the log, decision 19 |
| Results | `results/gatool/`: 410 seeds, with compare tables | 981212c (the results commit) | Results M5, header |
| Tests | `tests/gatool/` | db54290 (the last tests commit; it changes only the listings check script after 37af2ca) | Results M6, D-0015 Record; `git diff --stat 37af2ca db54290` |
| Spec | `docs/gatool/spec.md`, revision 3 | 50d228f (the third spec commit) | the log, D-0016 Liaison log |
| Documents | user guide v9, programmer's manual v11 with Appendices A to K, report v5, glossary v8, lessons v3 (all under `.devteam/gatool/docs/`) | d846cd2 (the sixth docs commit) | `release/manifest.md` |

The manifest (`release/manifest.md`) lists every file group with its commit and a SHA-256 checksum for each document.  The product code at the sixth docs commit equals 73bf5bc: `git diff --quiet 73bf5bc d846cd2 -- gatool ssga toybwr requirements.txt` exits 0 [manifest, Checks].

**The toy model.** `gatool` uses the repository's own `toybwr` package, version 2.2.0, at commit 576c314, and never changes it [Results M5, header; brief v2, Constraints]. toybwr 2.2.0 adds the assembly loadings and the extrapolation of cycle energy that `gatool` uses (decisions 13 and 14).  The model identifiers of the three cores are `bwr-toy-2.2.0+data.ad4809074f80` (240), `bwr-toy-2.2.0+data.dcbc85aa4eff` (560) and `bwr-toy-2.2.0+data.8493e4f321f0` (764) [Results M5, header].  Results from different identifiers are never mixed [brief v2, Constraints].

**The version string.**  In this release, `gatool.__version__` reads `"1.0.0.dev0"`, and every stored run file records `gatool_version` "1.0.0.dev0" [F-0252; programmer's manual v11, Section 3].  This is the release, not a pre-release build; see Known limitations.

### Install and start

Follow the user guide, version 9:
- Section 2.1 gives the requirements (Python 3.13, numpy, scipy, matplotlib, pytest).
- Section 2.2 gives the installation steps and the check that the tool works.
- Section 4 (Quick Start) gives the first run.
- Section 14 walks through the six use cases.

## Known limitations

### Known gaps in this release

Five deferred findings are known gaps.  All five wait for the first product-code change after this release, and are fixed together in it [F-0152, F-0198, F-0252, F-0257 and F-0258 triage; technical specification v13, Section 3.8].  A *docstring* is the description written at the start of a module, class or function in the code; Python's `help()` shows it.

| Finding | The gap | What it means for the user |
|---|---|---|
| F-0152 (polish) | `python3 -m gatool --help` describes only `list`. The `check`, `run` and `compare` commands have no help line of their own, and `compare`'s folder argument (`[LABEL=]DIR[,DIR...]`) has no description. | From `--help` alone, a user cannot tell what `check` does as against `run`, or that folders joined with commas are pooled into one configuration. User guide v9 Sections 5.2 to 5.5 give this instead; Section 15 item 14 states the gap. The option help of `check` and `run` is complete. |
| F-0198 (polish) | The `shortcut:` comment at `gatool/loop.py:119` names its limit but not its upgrade trigger. | Nothing changes in how the tool runs. The rule it documents (with `spe.debut_parent = "both"` and an odd number of newcomers, the fitness elite builds one more) is in user guide v9 Section 15 item 10. The missing trigger, "change only if the spec defines the split", is recorded in technical specification v13, register row 6d. |
| F-0252 (minor) | `gatool.__version__` reads `"1.0.0.dev0"`, not `"1.0.0"`. The comment beside it at `gatool/__init__.py:27` still says "1.0.0 at release (M7)". | Every run file of this release records "1.0.0.dev0". Use the commit (`git_commit` in each run file, 73bf5bc) to identify this release, not the version string. Runs made after the version change will record "1.0.0". |
| F-0257 (minor) | Two small helper functions inside other functions have no docstring: `chk` inside `validate` (`gatool/settings.py:455`) and `mix` inside `blend_open` (`ssga/specpga.py:73`). The other 195 of the 197 modules, classes and functions have one [REV-M7-docstrings]. | Nothing changes in how the tool runs, and a user never calls these helpers directly.  A programmer who reads or changes `settings.validate` should note that `chk` adds an E7 error to the list of errors as it checks each setting; no docstring says so. |
| F-0258 (minor) | 28 docstrings leave out a parameter, a return value or an error that the function raises; for example `cpga.decode` does not say that it raises `RuntimeError` when the equilibrium repair does not converge [REV-M7-docstrings; F-0258 lists all 28]. None of them is wrong about what the code does. | Nothing changes in how the tool runs. A user who calls these functions from Python, or reads `help()` on them, may need to read the code to learn a parameter's meaning, the exit code of a command function, or which error to catch. |

### Shortcuts kept in the product code

A *shortcut* is a deliberate simplification with a known limit, marked in the code with a `shortcut:` comment.  The product code at 73bf5bc has nine markers [Results M5, M5.5 confirmation, C-3 row: "the 9 product-code markers are those of 73bf5bc"].  Each limit and upgrade trigger below is the marker's own text at 73bf5bc (`git grep -n "shortcut:" 73bf5bc -- gatool`); `ssga/` and `benchmarks/gatool_matrix.py` have none.

| Marker | Limit | Upgrade trigger |
|---|---|---|
| `gatool/settings.py:39` | Presets are checked against stored runs on the 240 core only, because stored results exist only there; the 560 and 764 cores get the internal checks. | Add entries if stored runs appear. |
| `gatool/settings.py:77` | Every default equals the existing module's constant, except `cp.fresh_gene` (decision 17). | Change a default only together with a rerun of the presets against the stored results. |
| `gatool/settings.py:493` | SPE exists only on the CP genome (error E1). | Lift E1 when the reference genome gets gene groups. |
| `gatool/settings.py:641` | Error E9 reads `run_seed*.json` only. | Extend it if another result file is ever added. |
| `gatool/fom.py:67` | The reference cost is rounded to 1e-9 M$ so that the presets stay bit-identical. | Drop it only if the presets are re-baselined. |
| `gatool/fom.py:92` | The appeal floor 1e-6 on f_eoc guards against division by zero, as the SSGA does. | Change it only with a rerun of the `ssga` preset. |
| `gatool/loop.py:119` | With `debut_parent = both`, the first half (rounded up) of the newcomers comes from the fitness elite. | None in the marker (F-0198). Technical specification v13, row 6d: change only if the spec defines the split. |
| `gatool/runner.py:131` | The reported figures come from the design evaluated alone (up to 1e-5 in F from the batch value). | Revisit only if the stored results are re-baselined. |
| `gatool/runner.py:290` | No lock against two runs writing into one folder at once. | Add a lock file if concurrent launches into one folder are needed. |

Two more markers are in the tests, not the product: `tests/gatool/test_validation.py:123` and `tests/gatool/test_presets.py:131` [Results M5, M5.5 confirmation, C-3 row].

### Other limitations

User guide v9, Section 15, lists 14 limitations of the tool.  It should be read before a study is planned.  In short: SPE runs only on the CP genome; stored results exist only on the 240-bundle core; `compare` refuses mixed model identifiers; an extrapolated cycle length tends to be too long and the fitness rewards it with no limit; a fresh-type selection is a different problem from the default one; and a resume has no folder lock.

## Notable decisions

These customer decisions shaped the release [the log].

- **Decision 3:** 10 seeds for every combination on every core; the number of seeds is configurable.
- **Decision 4:** with SPE, the frozen shuffle is shared when the fresh slice goes first.
- **Decision 6:** for any problem, the user chooses which fresh fuel types are available.
- **Decision 7:** the brief, a lean team (no Researcher, Planner or Beta Tester) and the fast track were approved.
- **Decision 9:** a run may resume after the code changed; each run file records its code version.
- **Decisions 13 and 15:** the CP fresh-fuel gene is the assembly's U-235 and Gd2O3 loading in kg per metre, from toybwr 2.2.0 data, which a GA configuration can override with a warning; the `cpga` and `specpga` presets keep the old gene.
- **Decision 14:** toybwr 2.2.0 extrapolates the cycle energy past its depletion window, and `gatool` flags each extrapolated cycle length.
- **Decision 16:** SPECPGA is verified by the statistical match on toybwr 2.2.0 only.
- **Decision 17:** in generation 0, each individual draws its fresh types evenly from the allowed pool.
- **Decision 19:** the long runs ran on the frozen product code 73bf5bc.
- **Decision 20:** the 560 and 764 Section 9.2 result is recorded as it is, with no more runs.
- **Decisions 21 to 26:** Pete confirmed the report, the user guide, the programmer's manual with Appendices A to K, the glossary and spec revision 3; decision 26 makes the spec say "CPGA revision 3" and "CPGA revisions 1 and 2".

## Glossary

The project glossary, `.devteam/gatool/docs/glossary.md` version 8, ships with this release as the appendix of the user guide [user guide v9, Appendix: Glossary].
