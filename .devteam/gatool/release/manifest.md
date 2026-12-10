---
id: MANIFEST-001
type: manifest
author_role: release-manager
milestone: M7
version: 1
status: draft
owner: team
inputs: [D-0016 (M7 release package), BRIEF-001 v2, DECISIONS (1 to 26 and the D-0015 and D-0016 Liaison logs), TEST-RESULTS-M5 v2, TEST-RESULTS-M6 v4, TEST-PLAN-001 v8, REV-M5, DOCS-GEN-001 v9, DOCS-GEN-002 v11, DOCS-GEN-003 v5, GLOSSARY v8, SPEC-TECH-001 v13, SPEC-BEH-001 v8, PLAN milestones v12, TEAM, F-0152, F-0198, F-0252, F-0209 (R1 P-9 output, quoted by the Liaison), repo at 73bf5bc, 981212c, db54290, 37af2ca, 50d228f and d846cd2 (read only), PR 18 (GitHub REST API, read only)]
visible_to: [team-lead, liaison, qa-reviewer, release-manager]
---
# Release manifest: gatool first release (product code 73bf5bc, `__version__` "1.0.0.dev0")

I assembled this manifest from the named documents and from read-only git commands in `/home/user/GeneticAlgorithms`. I changed no repo file and computed no result. Every checksum is the SHA-256 of the file as stored at the sixth docs commit, taken with `git show d846cd2:<path> | sha256sum`. For each one I also checked that the workspace file has the same SHA-256 (it does, for all 18).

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

The report is version 5. The Writer's F-0209 sweep found that the report needs no version 6 (F-0209, Resolution). The `make_listings.py` checksum equals the "c8f22801…" that Results M6 v4 records at 5255b47.

## Checks I ran (read-only git, 2026-12-10)

| Check | Command | Exit code | Meaning |
|---|---|---|---|
| Code-diff check (required) | `git diff --quiet 73bf5bc d846cd2 -- gatool ssga toybwr requirements.txt` | **0** | The product code, `ssga`, toybwr and the requirements at the sixth docs commit equal the M4.5 commit. |
| Tests | `git diff --quiet db54290 d846cd2 -- tests benchmarks` | 0 | The tests and benchmarks at d846cd2 equal db54290. |
| Results | `git diff --quiet 981212c d846cd2 -- results/gatool` | 0 | The results at d846cd2 equal the results commit. |
| Spec | `git diff --quiet 50d228f d846cd2 -- docs/gatool/spec.md` | 0 | The spec at d846cd2 equals the third spec commit. |
| Driver | `git diff --quiet 73bf5bc d846cd2 -- benchmarks/gatool_matrix.py` | 0 | The matrix driver equals 73bf5bc. |
| Tests after P-1 | `git diff --stat 37af2ca db54290 -- tests benchmarks gatool ssga toybwr requirements.txt` | 0 | Only `tests/gatool/check_listings.py` (the P-9 script, not a pytest file) changed after the P-1 commit 37af2ca. |
| Ancestry | `git merge-base --is-ancestor <c> d846cd2` for 981212c, db54290, 50d228f | 0 each | Each delivered commit is in the release head's history. |
| Working tree | `git status --short` | prints nothing | The workspace equals d846cd2. |
| Secrets | `git grep -I -i -E "(api[_-]?key|secret|password|token|BEGIN (RSA|OPENSSH|PRIVATE)|ghp_|sk-…)" d846cd2 -- gatool ssga/{reference_ga,cpga,specpga}.py tests/gatool benchmarks/gatool_matrix.py docs/gatool .devteam/gatool/docs requirements.txt` | — | The only hits are the word "token" for the variant tokens (`cp`, `af`, `ss`, `spe`) in Appendix C's listing of `gatool/settings.py`. No secret or credential. |
| Shortcut markers | `git grep -n "shortcut:" 73bf5bc -- gatool`; `git grep -c "shortcut:" d846cd2 -- gatool ssga benchmarks tests` | — | 9 markers in `gatool/` and 2 in `tests/gatool/`; none in `ssga/` or `benchmarks/`. All 9 product markers are in the release notes' Known limitations. |
| PR 18 | `gh api repos/drpeteyarsky/GeneticAlgorithms/pulls/18` (`gh pr view` does not work in this session) | 0 | Open, draft, not merged; base `main`; head `claude/project-thread-7dl3lh` at d846cd2. |

## Release checklist

| Item | Status | Source |
|---|---|---|
| No open findings; nothing deferred without a logged decision | **Holds.** No finding is open. F-0152, F-0198 and F-0252 are deferred, each by a Team Lead triage that the findings record (D-0009/D-0010, D-0011, D-0016). Two new findings are open from this run: F-0255 and F-0256 (records only). | the log, D-0016 Liaison log; F-0152, F-0198, F-0252 triage |
| All tests pass | **Holds.** P-1 at 37af2ca: 656 passed, 6 skipped (the six expected skips), 5 deselected (the preset match, run as P-2); P-2: 5 passed; toybwr's own tests: 555 passed, 10 skipped. Only the P-9 script changed after 37af2ca. P-9 (listings): pass on the final documents. | Results M5 v2, M5.5 confirmation and P-2; Results M6 v4; F-0252 Resolution (R1 P-9) |
| QA verdicts are pass | **Partly confirmed.** REV-M5: "pass with fixes"; its four findings F-0210 to F-0213 were fixed (Results M5 v2, M5.5 corrections). REV-M6-docs v5: "pass". REV-M6-spec: no verdict is recorded in my inputs (F-0255). | REV-M5; the log, D-0015 Liaison log |
| Walkthroughs confirmed (lean team: the customer's M7 trial is logged) | **Not yet.** Pete confirmed the documents at the M6 walk-through (decisions 21 to 26). His own try of the user guide is due at M7 (decision 22) and is not logged yet. | the log, decisions 21 to 26; team roster (Beta Tester row) |
| Team matches `02-plan/team.md`; omitted roles covered (A13) | **Holds.** Lean team (decision 7). Researcher: the Architect names the existing basis (technical v13 Section 1, "Existing basis"). Planner: the Team Lead keeps one task per minor milestone in `02-plan/milestones.md`. Beta Tester: the Test Engineer walked UW-1 to UW-6 (Results M5 v2, P-11), and Pete tries the guide at M7. | team.md; technical v13; milestones v12; Results M5 v2 |
| Docs match the delivered version | **Holds.** The listings are of 73bf5bc, and the code at d846cd2 equals 73bf5bc (exit 0 above). P-9 on the final documents: "cross-references read: 131; line-count rows checked: 11; not checked: 0" and "failures: 0; not checked: 0", exit 0; `make_listings.py --check` exit 0 with "== 0 table row(s) do not match". The version string is stated as "1.0.0.dev0" in technical v13 and manual v11. | F-0209 and F-0252 Resolutions (Writer R1, quoted by the Liaison); the log, D-0016 Liaison log |
| Glossary appendix included | **Holds.** `docs/glossary.md` v8 is the appendix of the user guide (user guide v9, Appendix: Glossary); checksum above. | user guide v9 |
| Calculation notebooks included, QA-reproduced ones marked | **Included; marks not confirmed.** At d846cd2, `.devteam/gatool/build/calcs/` holds `extrapolation_220_build.md`, `extrapolation_exposure.md`, `fuel_selection_smoke.md`, `fuel_selection_window11.md`, `loading_gene.md`, `loading_gene_draw.md`, `loading_gene_gaussian.md`, `nd_gene_identity.md`, `preset_match.md`, `resume_identity.md`, `run_matrix.md` and `toybwr_identity.md` (`git ls-tree`). Reproduced by the Test Engineer: `run_matrix` v2 (P-5, 374 lines, 0 differences) and `loading_gene_gaussian` (P-7, A share equal). QA's reruns (P-12; REV-M4.5, REV-M5-reruns) are not among my inputs, so I cannot mark which notebooks QA reproduced (F-0256). | Results M5 v2, P-5, P-7 and "Not run by me"; test plan v8 |
| Literature review included, or the lean-team decision cited | **Holds (decision cited).** No literature review: the lean team has no Researcher (decision 7); technical v13 Section 1 cites the existing basis as [Bn] in place of a review. | the log, decision 7; team.md; technical v13 |
| Docstrings present (per QA) | **Not confirmed.** No QA review among my inputs records a docstring check of the product code; REV-M5 read one test docstring only (F-0256). | REV-M5, House standards |
| Shortcut ledger complete | **Holds, with one known gap.** All 9 product markers are listed with limit and trigger in the release notes. The `gatool/loop.py:119` marker has no trigger in the code; that is F-0198 (deferred), and technical v13 row 6d records the trigger. | release notes, Known limitations; F-0198 |
| No secrets or test credentials in the package | **Holds.** See the secrets check above. | my check |
| Customer sign-off at M7 confirmed by the Liaison | **Not yet.** M7 is "planned" in milestones v12; no sign-off is logged. | milestones v12, M7 row |

**Verdict.** The package is assembled and the code-diff check exits 0. It is not ready to deliver until (1) Pete's M7 trial and sign-off are logged by the Liaison, and (2) the Team Lead resolves F-0255 and F-0256 (the REV-M6-spec verdict, the QA notebook marks and the QA docstring check are recorded where I can cite them). Neither finding needs a change to code, tests, results or the confirmed documents.

## Known gaps carried by this release

F-0152, F-0198 and F-0252 (deferred). All three wait for the first product-code change after the release. The release notes give each one's effect on you.

## Findings raised by this run

- F-0255 (docs-gap, minor, to the Team Lead): no REV-M6-spec verdict in my inputs.
- F-0256 (docs-gap, minor, to the Team Lead): QA's notebook reruns and the docstring check are not in my inputs, so two checklist items cannot be confirmed.

## Where the workspace is kept

The workspace is `/home/user/GeneticAlgorithms/.devteam/gatool/`, inside the repository, on branch `claude/project-thread-7dl3lh` (PR 18).
