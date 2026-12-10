---
id: MANIFEST-001
type: manifest
author_role: release-manager
milestone: M7
version: 2
status: draft
owner: team
inputs: [D-0017 (M7: F-0255 and F-0256), F-0255, F-0256, F-0257, F-0258, REV-M7-docstrings, REV-M3-prototypes, REV-M4.2b, REV-M4.4, REV-M4.5, REV-M4.5a, REV-M5-reruns, REV-M6-spec v1, REV-M6-docs v5, SPEC-REV3-DELTA v12 (Section 0 items 17 and 18, Section 12), repo at 0d2c745, 1673cee and 543ff7e (read only), D-0016 (M7 release package), BRIEF-001 v2, DECISIONS (1 to 26 and the D-0015 and D-0016 Liaison logs), TEST-RESULTS-M5 v2, TEST-RESULTS-M6 v4, TEST-PLAN-001 v8, REV-M5, DOCS-GEN-001 v9, DOCS-GEN-002 v11, DOCS-GEN-003 v5, GLOSSARY v8, SPEC-TECH-001 v13, SPEC-BEH-001 v8, PLAN milestones v12, TEAM, F-0152, F-0198, F-0252, F-0209 (R1 P-9 output, quoted by the Liaison), repo at 73bf5bc, 981212c, db54290, 37af2ca, 50d228f and d846cd2 (read only), PR 18 (GitHub REST API, read only)]
visible_to: [team-lead, liaison, qa-reviewer, release-manager]
---
# Release manifest: gatool first release (product code 73bf5bc, `__version__` "1.0.0.dev0")

Version 2 (2026-12-10, D-0017) closes F-0255 and F-0256.  It fills three checklist rows from the QA records the Team Lead gave me: "QA verdicts are pass" (F-0255, by the Team Lead's ruling in its triage line), "Calculation notebooks included, QA-reproduced ones marked" (F-0256 item 1) and "Docstrings present (per QA)" (F-0256 item 2, from REV-M7-docstrings).  It lists the two deferred findings that REV-M7-docstrings raised, F-0257 and F-0258, and records the code-diff check and PR 18's state again.  The only open conditions are now Pete's M7 trial and his sign-off.  I changed no repo file, and no file group or checksum changed since version 1.

I assembled this manifest from the named documents and from read-only git commands in `/home/user/GeneticAlgorithms`.  I changed no repo file and computed no result.  Every checksum is the SHA-256 of the file as stored at the sixth docs commit, taken with `git show d846cd2:<path> | sha256sum`.  For each one I also checked that the workspace file has the same SHA-256 (it does, for all 18).

## Release identity

| Item | Value | Source |
|---|---|---|
| Package type | Codebase: one pull request (PR 18), repository-ready | brief v2, Constraints |
| Branch | `claude/project-thread-7dl3lh` | `git branch --show-current`; PR 18 head |
| Release head (sixth docs commit) | `d846cd286625da33ba99c2ed18ce2f3ed1050c0f` | `git rev-parse d846cd2`; the Liaison's note in D-0016 |
| Product code commit (M4.5 commit) | `73bf5bc96c2fc9827e382d15fbe3c0326798d35d` | Results M5 v2, header |
| `gatool.__version__` | `"1.0.0.dev0"` (line 27 of `gatool/__init__.py` at 73bf5bc) | F-0252; `git show 73bf5bc:gatool/__init__.py` |
| toybwr | 2.2.0 at `576c314f2d1a644bb950e01d6f88c56221a1fa87`; `git diff --stat 576c314 d846cd2 -- toybwr` prints nothing | Results M5 v2, header; my check |
| Model identifiers | 240 `bwr-toy-2.2.0+data.ad4809074f80`; 560 `bwr-toy-2.2.0+data.dcbc85aa4eff`; 764 `bwr-toy-2.2.0+data.8493e4f321f0` | Results M5 v2, header |
| Environment of the test runs | Python 3.13.18; numpy 2.5.3, scipy 1.18.1, matplotlib 3.11.2, pytest 9.1.1 | Results M5 v2, header and M5.5 confirmation |

## Delivered file groups

Code, tests and results are recorded by commit and by git tree object (the tree id names the exact content of the folder; `git rev-parse <commit>:<path>`).

| Group | Paths | Commit | Tree at that commit | Equal at d846cd2? |
|---|---|---|---|---|
| Product code | `gatool/` (`__init__.py`, `__main__.py`, `cli.py`, `compare.py`, `fom.py`, `fuel.py`, `genomes.py`, `loop.py`, `runner.py`, `settings.py`) | 73bf5bc | `gatool` 0f26ecd1932210698b194218d8fbfb875b63b865 | yes, same tree id |
| Product code | `ssga/reference_ga.py` (blob 15540006bb28586dd3948181dd716508df466231), `ssga/cpga.py` (blob f82deded936dea0c4bf05c67fd397e4b25043b04), `ssga/specpga.py` (blob 0bc5968240d55825198c78182cb83a5571203d1f) | 73bf5bc | `ssga` 3cd6caa8b3517e40e9728a63248f71e80bf34de9 | yes, same tree id |
| Matrix driver | `benchmarks/gatool_matrix.py` (blob 2595aae9c02a37af57ef59a5d39fa8f2d9fcd365) | 73bf5bc | — | yes (`git diff --quiet 73bf5bc d846cd2 -- benchmarks/gatool_matrix.py` exits 0) |
| Requirements | `requirements.txt` (blob 1e3c9b7fe6948c8a257a5dc47c265137d7d1b2d0) | 73bf5bc | — | yes (in the code-diff check below) |
| Tests | `tests/gatool/` | db54290 | `tests/gatool` b4a12c75b89f5af6c0975998c96771e1ec39c908 | yes, same tree id |
| Results | `results/gatool/` (410 seeds and compare tables; Results M5 v2, header) | 981212c | `results/gatool` 0e89f5b6312cff7441b18369182fd4af944c3ff1 | yes, same tree id |
| Spec | `docs/gatool/spec.md`, revision 3 | 50d228f (third spec commit) | — | yes (`git diff --quiet 50d228f d846cd2 -- docs/gatool/spec.md` exits 0) |

## Documents, with SHA-256 at the sixth docs commit d846cd2

| Document | Path | Id and version | SHA-256 at d846cd2 |
|---|---|---|---|
| Spec, revision 3 | `docs/gatool/spec.md` | revision 3 (status line); third spec commit 50d228f | 7b22f005331920c74aaf4a6a57baf790defc5129b30cd49b3504a38d48b21044 |
| User guide | `.devteam/gatool/docs/general/user-guide.md` | DOCS-GEN-001 v9 | 3c8bf4c0d34e73c7d9bf3b6db73b07dd0e98e31e928182831604cae2885bdce0 |
| Programmer's manual | `.devteam/gatool/docs/general/programmers-manual.md` | DOCS-GEN-002 v11 | b89a9a7b39e41ba5c066ff679dd7608fc8c27d5b5438bd4f66edbcf3dad8e1da |
| Appendix A | `.devteam/gatool/docs/appendices/PM-A.md` | DOCS-GEN-002-APP-A v1 | df47c571d97ee896e2399871fc58850a5e6feb1da88cc6f779d8f6a65f586a7e |
| Appendix B | `.devteam/gatool/docs/appendices/PM-B.md` | DOCS-GEN-002-APP-B v1 | 13459c42e7f27468cab92b2b1c9eb81b78df88e2caed1d013ca5c0ba2a3df09c |
| Appendix C | `.devteam/gatool/docs/appendices/PM-C.md` | DOCS-GEN-002-APP-C v1 | 9a805db84213377b1b6c12fa13e670af4426b469176454ba8d1344b4c05f4806 |
| Appendix D | `.devteam/gatool/docs/appendices/PM-D.md` | DOCS-GEN-002-APP-D v1 | bc71c6d69104beac159a94d97359a092d5f2e9436d4e84958c408c8f67eed435 |
| Appendix E | `.devteam/gatool/docs/appendices/PM-E.md` | DOCS-GEN-002-APP-E v1 | 6f9ea000f122a8ae45795d5c9de382e049471ac627564739b89f01b51bf88e2a |
| Appendix F | `.devteam/gatool/docs/appendices/PM-F.md` | DOCS-GEN-002-APP-F v1 | 9b88148b13ebaca8666fd4b80fa31176012ba489485588b4f4d93902276904cb |
| Appendix G | `.devteam/gatool/docs/appendices/PM-G.md` | DOCS-GEN-002-APP-G v1 | 80aca38f94baf48e7e5d41a59e191cd588a6df14070f9a2b5f6eef0d3f31552b |
| Appendix H | `.devteam/gatool/docs/appendices/PM-H.md` | DOCS-GEN-002-APP-H v1 | 102a5c89f358b84c51ecfb036a0ee4d7f05354c4865c578616a6e56ca1dc83d8 |
| Appendix I | `.devteam/gatool/docs/appendices/PM-I.md` | DOCS-GEN-002-APP-I v1 | 7f6b2af69b7b7384d309de4567d641f0cb67b74b37589583097a853e84a3312c |
| Appendix J | `.devteam/gatool/docs/appendices/PM-J.md` | DOCS-GEN-002-APP-J v2 | 84e2a530f95e47facf81e7386ee931a878d34ab8124304597f9915563c1e9a48 |
| Appendix K | `.devteam/gatool/docs/appendices/PM-K.md` | DOCS-GEN-002-APP-K v1 | d94c4b11c8538ae9bff216cf419285f6490b59181015c74b809508994e45da79 |
| Listing generator (supports Appendices A to K) | `.devteam/gatool/docs/appendices/make_listings.py` | — | c8f228012bfa56c76b26af583a18584f888bc5c310116efe403bef5f6ecaf45b |
| Verification and performance report | `.devteam/gatool/docs/general/report.md` | DOCS-GEN-003 v5 | dd629be92a059a621116010c1e4d40e5f614a7990ecbf697a7c773da92e22d42 |
| Glossary | `.devteam/gatool/docs/glossary.md` | GLOSSARY v8 | c8f987f3e7007e64b255faeaa6d10f28b955eefcacaf28a9fbd9f8cae1cc8cfa |
| Lessons learned | `.devteam/gatool/docs/appendices/_lessons.md` | LESSONS-001 v3 | 83b80a70e3d5a37d2b5cae7e9b231e290280c6e3aee59a5ebd406aa559129768 |

The report is version 5.  The Writer's F-0209 sweep found that the report needs no version 6 (F-0209, Resolution).  The `make_listings.py` checksum equals the "c8f22801…" that Results M6 v4 records at 5255b47.

## Checks I ran (read-only git, 2026-12-10)

All rows are from version 1 (D-0016), except the two rows marked "version 2", which I ran again for D-0017.

| Check | Command | Exit code | Meaning |
|---|---|---|---|
| Code-diff check (required; version 2, run again) | `git diff --quiet 73bf5bc d846cd2 -- gatool ssga toybwr requirements.txt` | **0** (D-0016: 0; D-0017: 0) | The product code, `ssga`, toybwr and the requirements at the sixth docs commit equal the M4.5 commit. |
| Tests | `git diff --quiet db54290 d846cd2 -- tests benchmarks` | 0 | The tests and benchmarks at d846cd2 equal db54290. |
| Results | `git diff --quiet 981212c d846cd2 -- results/gatool` | 0 | The results at d846cd2 equal the results commit. |
| Spec | `git diff --quiet 50d228f d846cd2 -- docs/gatool/spec.md` | 0 | The spec at d846cd2 equals the third spec commit. |
| Driver | `git diff --quiet 73bf5bc d846cd2 -- benchmarks/gatool_matrix.py` | 0 | The matrix driver equals 73bf5bc. |
| Tests after P-1 | `git diff --stat 37af2ca db54290 -- tests benchmarks gatool ssga toybwr requirements.txt` | 0 | Only `tests/gatool/check_listings.py` (the P-9 script, not a pytest file) changed after the P-1 commit 37af2ca. |
| Ancestry | `git merge-base --is-ancestor <c> d846cd2` for 981212c, db54290, 50d228f | 0 each | Each delivered commit is in the release head's history. |
| Working tree | `git status --short` | prints nothing | The workspace equals d846cd2. |
| Secrets | `git grep -I -i -E "(api[_-]?key|secret|password|token|BEGIN (RSA|OPENSSH|PRIVATE)|ghp_|sk-…)" d846cd2 -- gatool ssga/{reference_ga,cpga,specpga}.py tests/gatool benchmarks/gatool_matrix.py docs/gatool .devteam/gatool/docs requirements.txt` | — | The only hits are the word "token" for the variant tokens (`cp`, `af`, `ss`, `spe`) in Appendix C's listing of `gatool/settings.py`. No secret or credential. |
| Shortcut markers | `git grep -n "shortcut:" 73bf5bc -- gatool`; `git grep -c "shortcut:" d846cd2 -- gatool ssga benchmarks tests` | — | 9 markers in `gatool/` and 2 in `tests/gatool/`; none in `ssga/` or `benchmarks/`. All 9 product markers are in the release notes' Known limitations. |
| PR 18 (version 2, run again) | `gh api repos/drpeteyarsky/GeneticAlgorithms/pulls/18` (`gh pr view` does not work in this session) | 0 | Open, draft, not merged; base `main`; head `claude/project-thread-7dl3lh` at `543ff7ef51b63aa38305b7bc0115d92af80e80c6`; mergeable state "clean"; title unchanged. The head moved from d846cd2 (D-0016) to 543ff7e. `git diff --name-only d846cd2 543ff7e` lists files under `.devteam/gatool/findings`, `log`, `log/dispatch`, `release` and `reviews` only: workspace records, no code, test, result, spec or document. |

## Release checklist

| Item | Status | Source |
|---|---|---|
| No open findings; nothing deferred without a logged decision | **Holds.** No finding is open. F-0255 and F-0256 (mine, from D-0016) are closed with dated lines (D-0017). Five findings are deferred, each by a Team Lead triage that the finding records: F-0152, F-0198 and F-0252 (D-0009/D-0010, D-0011, D-0016), and F-0257 and F-0258 (D-0017; REV-M7-docstrings). All five wait for the first product-code change after the release. | the log, D-0016 Liaison log; F-0152, F-0198, F-0252, F-0257 and F-0258 triage lines; F-0255 and F-0256 Resolutions |
| All tests pass | **Holds.** P-1 at 37af2ca: 656 passed, 6 skipped (the six expected skips), 5 deselected (the preset match, run as P-2); P-2: 5 passed; toybwr's own tests: 555 passed, 10 skipped. Only the P-9 script changed after 37af2ca. P-9 (listings): pass on the final documents. | Results M5 v2, M5.5 confirmation and P-2; Results M6 v4; F-0252 Resolution (R1 P-9) |
| QA verdicts are pass | **Holds.** (1) REV-M5: "pass with fixes"; its fixes are made: F-0210 to F-0213 were fixed in Results M5 v2 (M5.5 corrections), and QA closed all four in REV-M6-docs (Item 4). (2) REV-M6-docs v5: "pass" (overall verdict for the M6 docs). (3) REV-M6-spec v1: "pass", on spec revision 3 against delta version 10; that text is the first spec commit 0d2c745 (its commit message: "spec rev 3 delta v10 applied; checked in REV-M6-spec"). (4) The two later spec commits carry editorial edits only, each with no change of meaning, and were checked by diff, not by a new QA pass (the Team Lead's ruling, D-0016, recorded in F-0255's triage line): 1673cee is delta item 17 (F-0199; Section 12 edit 9), kept by Pete in decision 25, and QA's read of its diff shows exactly the edit's two replacements (REV-M6-docs, Item 5); 50d228f is delta item 18 (F-0209; Section 12 edit 10), Pete's decision 26, and the Liaison's diff check shows exactly decision 26's two replacements (the log, D-0016 Liaison log). The QA reviews behind the notebook marks and the docstring row are in those rows. | REV-M5; REV-M6-docs v5 (Item 4; Group K closeout); REV-M6-spec v1 (Verdict; Item 1); SPEC-REV3-DELTA v12, Section 0 items 17 and 18 and Section 12 edits 9 and 10; the log, decisions 25 and 26, D-0015 and D-0016 Liaison logs; F-0255, triage line (2026-12-10) |
| Walkthroughs confirmed (lean team: the customer's M7 trial is logged) | **Not yet.** Pete confirmed the documents at the M6 walk-through (decisions 21 to 26). His own try of the user guide is due at M7 (decision 22) and is not logged yet. | the log, decisions 21 to 26; team roster (Beta Tester row) |
| Team matches `02-plan/team.md`; omitted roles covered (A13) | **Holds.** Lean team (decision 7). Researcher: the Architect names the existing basis (technical v13 Section 1, "Existing basis"). Planner: the Team Lead keeps one task per minor milestone in `02-plan/milestones.md`. Beta Tester: the Test Engineer walked UW-1 to UW-6 (Results M5 v2, P-11), and Pete tries the guide at M7. | team.md; technical v13; milestones v12; Results M5 v2 |
| Docs match the delivered version | **Holds.** The listings are of 73bf5bc, and the code at d846cd2 equals 73bf5bc (exit 0 above). P-9 on the final documents: "cross-references read: 131; line-count rows checked: 11; not checked: 0" and "failures: 0; not checked: 0", exit 0; `make_listings.py --check` exit 0 with "== 0 table row(s) do not match". The version string is stated as "1.0.0.dev0" in technical v13 and manual v11. | F-0209 and F-0252 Resolutions (Writer R1, quoted by the Liaison); the log, D-0016 Liaison log |
| Glossary appendix included | **Holds.** `docs/glossary.md` v8 is the appendix of the user guide (user guide v9, Appendix: Glossary); checksum above. | user guide v9 |
| Calculation notebooks included, QA-reproduced ones marked | **Holds.** Included: at d846cd2, `.devteam/gatool/build/calcs/` holds `extrapolation_220_build.md`, `extrapolation_exposure.md`, `fuel_selection_smoke.md`, `fuel_selection_window11.md`, `loading_gene.md`, `loading_gene_draw.md`, `loading_gene_gaussian.md`, `nd_gene_identity.md`, `preset_match.md`, `resume_identity.md`, `run_matrix.md` and `toybwr_identity.md` (`git ls-tree`). Reproduced by the Test Engineer: `run_matrix` v2 (P-5, 374 lines, 0 differences) and `loading_gene_gaussian` (P-7, A share equal). **QA marks.** A QA review records a rerun with a match for each of the 12 notebooks; for `fuel_selection_smoke` the rerun was of a subset. Each mark names its review, the version or part rerun and the result, in "QA-reproduced notebooks" below. No notebook is without a QA rerun. | Results M5 v2, P-5, P-7 and "Not run by me"; test plan v8; REV-M3-prototypes, REV-M4.2b, REV-M4.4, REV-M4.5, REV-M5-reruns, REV-M6-spec v1, REV-M6-docs v5 (Notebook audit sections) |
| Literature review included, or the lean-team decision cited | **Holds (decision cited).** No literature review: the lean team has no Researcher (decision 7); technical v13 Section 1 cites the existing basis as [Bn] in place of a review. | the log, decision 7; team.md; technical v13 |
| Docstrings present (per QA) | **Holds, with two deferred findings.** QA's verdict: "pass with fixes" (REV-M7-docstrings, at 73bf5bc, read only). Scope: the 10 `gatool/` modules, `ssga/reference_ga.py`, `ssga/cpga.py`, `ssga/specpga.py` and `benchmarks/gatool_matrix.py`; tests out of scope. Presence: 195 of 197 items (14 modules and 183 classes and functions, nested ones included) have a docstring; the two nested helpers `validate.chk` (`gatool/settings.py:455`) and `blend_open.mix` (`ssga/specpga.py:73`) have none (F-0257). Completeness: all 14 module docstrings are complete; of the 144 public classes and functions, 117 are complete and 27 incomplete; of 22 private ones read, 21 are complete and 1 incomplete (F-0258). No docstring read is wrong about the code; the gaps are omissions. Both findings are deferred to the first product-code change after the release (Team Lead triage, D-0017). | REV-M7-docstrings (Verdict; Summary); F-0257 and F-0258 triage lines |
| Shortcut ledger complete | **Holds, with one known gap.** All 9 product markers are listed with limit and trigger in the release notes. The `gatool/loop.py:119` marker has no trigger in the code; that is F-0198 (deferred), and technical v13 row 6d records the trigger. | release notes, Known limitations; F-0198 |
| No secrets or test credentials in the package | **Holds.** See the secrets check above. | my check |
| Customer sign-off at M7 confirmed by the Liaison | **Not yet.** M7 is "planned" in milestones v12; no sign-off is logged. | milestones v12, M7 row |

**Verdict.**  The package is assembled, and the code-diff check exits 0 (run again for version 2).  Every checklist item holds except two, and they are the only open conditions: (1) Pete's M7 trial of the user guide, logged by the Liaison, and (2) Pete's sign-off at M7, confirmed by the Liaison.  I deliver only after both.

## QA-reproduced notebooks

These are the 12 notebooks in `.devteam/gatool/build/calcs/` at d846cd2, with the version each file states there (`version:` in its frontmatter, read with `git show d846cd2:<path>`).  I mark only what a QA review records as rerun. "Match" is the review's own result.  Where the delivered version is later than the version QA reran, the last column says how the review covered the change.

| Notebook (version at d846cd2) | QA rerun: review, version or part rerun | Result | Later changes |
|---|---|---|---|
| `nd_gene_identity.md` (v2) | REV-M3-prototypes, Version 1: full rerun (M3.1). Version 2: Cell 5 rerun (F-0031). | Match: identical in every compared field; Cell 5's output byte-identical to the notebook | — |
| `fuel_selection_smoke.md` (v2) | REV-M3-prototypes, Version 1: rerun of a subset (driver steps 0 to 3, step 4 for S1, steps 5 and 6, the tests); the 12 full-length S2 runs not rerun, their table confirmed by reading | Match on every result rerun ("rerun of a subset") | v2 (F-0032) changes Section 7 text only; QA checked it against the committed outputs by reading, not by rerun |
| `resume_identity.md` (v2) | REV-M3-prototypes, Version 1: full rerun (M3.3). Version 2: Section 7.5 rerun (F-0033) | Match: exit codes and hashes as stated | — |
| `fuel_selection_window11.md` (v3) | REV-M3-prototypes, Version 2: full rerun from its own text (M3.2b). D-0004 confirmation: corrected Cell 2 rerun six times (F-0044) | Match on every headline, after two text fixes: the Cell 2 cost ratio did not reproduce as first worded (F-0044, fixed and closed), and the single-run range "1.1 to 1.4" did not (F-0061, restated and closed) | v3 (F-0061) restates the scatter; QA checked it by reading (D-0006 section), and the review's verdict is pass |
| `extrapolation_exposure.md` (v1) | REV-M3-prototypes, D-0006 reruns: M3.4 `specpga` seed 0 ("One preset seed alone") | Match: every field but `wall_s` | — |
| `extrapolation_220_build.md` (v2) | REV-M3-prototypes, D-0006 reruns of v2: Cell R2 (row-level check, `cpga` seed 0), Section 9 step 6 (`specpga` seed 8), Cell R4b (S§9.1's rule) | Match in all three | — |
| `loading_gene.md` (v1) | REV-M3-prototypes, D-0006 reruns: Cell 6 (M3.5 (c), `cpga` seed 0 on the Gd2O3 copy) and Cell 3 (M3.5 (a), one case) | Match: "identical in every compared field"; both cases pass all 7 checks | — |
| `loading_gene_draw.md` (v1) | REV-M3-prototypes, D-0006 reruns: even-draw `cp` seed 0 (Section 9). Also REV-M4.2b: the same run on the product at eb8ba5c against the prototype's run file | Match: every design figure; history and hall of fame equal | — |
| `loading_gene_gaussian.md` (v1) | REV-M4.2b: Cells 2 and 3 on seed 0, as assigned | Match: seed 0 row and Cell 3's 0.1480 and 0.1635 | Also reproduced by the Test Engineer at P-7 (kept as recorded) |
| `toybwr_identity.md` (v1) | REV-M4.4: Cell R1 (step 1), Cell R3a in full, one row of R4, one preset of R5/R6, `specpga` seed 8. REV-M5-reruns (P-12): Cells R0 (hashes and counts), R2, R3b and R4, from a clean start | Match in both reviews | — |
| `preset_match.md` (v1) | REV-M4.4: every figure of Cell R1. REV-M5-reruns (P-12): Cells R1 and R2 from 45 new runs | Match: `diff` empty | — |
| `run_matrix.md` (v5) | REV-M4.5: one cell per core leaf by leaf, C-1.0 checks, parts 3 to 5 for all 24 cells, part 2 for two cells. REV-M5-reruns (P-12): v2, Sections 7.2 and 7.5 and the block 240 compare table. REV-M6-spec v1: v3 from a clean start, Sections 7.2, 7.5 and 7.7 cells (a) and (b), and the 240 and 240-demo compare tables. REV-M6-docs (D-0013 section, review version 2): v4, Section 7.7 cell (c) and Section 7.3 cell `times_s.py`. REV-M6-docs (D-0014 section, review version 3): v5, Section 7.3 cell `ratio_s.py` | Match in every review: 0 differences (REV-M4.5, 511 printed cells); byte-identical (REV-M5-reruns, REV-M6-spec, REV-M6-docs) | REV-M6-docs (D-0014 section) records that v5 changes no figure of the cells it did not rerun. Also reproduced by the Test Engineer at P-5 against v2 (kept as recorded) |

Parts that the reviews name as not rerun stay unmarked: for example REV-M4.4's step 2 (a) and Cell R3b, REV-M5-reruns' Cell R0 `cmp_rerun220.py`, FZ-1, FZ-3a and test 16, and REV-M4.5's part 1 for every cell.

## Known gaps carried by this release

F-0152, F-0198 and F-0252 (deferred), and F-0257 and F-0258 (deferred, D-0017).  All five wait for the first product-code change after the release.  The release notes (version 2) give each one's effect on the user.
- F-0257 (defect, minor, engineer): two nested helpers have no docstring, `validate.chk` (`gatool/settings.py:455`) and `blend_open.mix` (`ssga/specpga.py:73`).
- F-0258 (defect, minor, engineer): 28 docstrings are incomplete against house standard 3 (27 public, 1 private); each leaves out a parameter, a return value or an error.

## Findings raised by this run

- F-0255 (docs-gap, minor; version 1): no REV-M6-spec verdict in my D-0016 inputs.  **Closed** (2026-12-10, D-0017): the QA-verdict row records the verdicts as the Team Lead ruled.
- F-0256 (docs-gap, minor; version 1): QA's notebook reruns and the docstring check were not in my D-0016 inputs.  **Closed** (2026-12-10, D-0017): the notebook marks and the docstring row are filled from the QA reviews.
- Version 2 raises no new finding.  F-0259 is not used.

## Where the workspace is kept

The workspace is `/home/user/GeneticAlgorithms/.devteam/gatool/`, inside the repository, on branch `claude/project-thread-7dl3lh` (PR 18).
