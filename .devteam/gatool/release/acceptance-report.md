---
id: ACCEPTANCE-001
type: acceptance-report
author_role: liaison
milestone: M7
version: 1
status: signed-off
owner: team
inputs: [BRIEF-001 v2 (AC-1 to AC-9), log/decisions.md (decisions 1 to 26 and the Liaison logs), release/release-notes.md v2, release/manifest.md v2, release/PR-18.md v2, tests/results-M5.md v2, tests/results-M6.md v4, reviews/REV-M5.md, REV-M6-spec.md, REV-M6-docs.md v5, REV-M7-docstrings.md, D-0017]
visible_to: [team-lead, liaison, release-manager]
---
# Acceptance Report: gatool, First Release

The purpose of this report is to check the delivered `gatool` against the acceptance criteria of the brief and against every decision Pete made, before Pete signs off.  The release is PR 18 (branch `claude/project-thread-7dl3lh`).  Its product code is commit 73bf5bc, the commit every long run used.  The results are at 981212c, the tests at db54290, spec revision 3 at 50d228f and the documents at d846cd2.  `git diff --quiet 73bf5bc d846cd2 -- gatool ssga toybwr requirements.txt` exits 0 (manifest v2).

## 1. Acceptance Criteria

| AC | Verdict | Evidence |
|---|---|---|
| AC-1 behaviors of the spec | Met | Results M5, P-1: 656 passed, 6 skipped |
| AC-2 errors and warnings | Met | Results M5, AC table |
| AC-3 the five presets match | Met | Results M5, P-2; report v5, Section 4 (`reference`, `cpga`, `afga`, `ssga` exact; `specpga` Welch t −0.90 to +0.85) |
| AC-4 no hard-coded fuel types; loading gene | Met | Results M5, AC table; decisions 13 and 17 |
| AC-5 per-problem fresh types | Met | Results M5, UW-4; decision 6 |
| AC-6 12 combinations × 3 cores × 10 seeds, demonstrations, tables | The runs and tables are met (410 run files).  Spec Section 9.2 on the 560 and 764 cores is not met, and it is recorded as it is with the numbers and reasons | Results M5, P-5; decision 20; report v5, Sections 1 and 7 |
| AC-7 user guide, programmer's manual with listing appendices, report, in Pete's voice | Met | P-9 passes on the final documents (131 references, 0 failures); REV-M6-docs v5 "pass"; voice check clean; Pete confirmed the documents (decisions 21 to 24) |
| AC-8 existing tests and variant results unchanged | Met | Results M5, AC table |
| AC-9 every quick-dev shortcut replaced or kept with a reason | Met | Results M5, "AC-9 at M5.5"; release notes v2 list the 9 remaining markers |

## 2. Pete's Decisions

Every decision in the log is reflected in the delivered product or record:
- Decisions 1 to 7 (scope, seeds, shared frozen shuffle, cloud runs, per-problem fuel types, team shape) are in spec revision 3 and the user guide.
- Decisions 8 to 17 (check-ins 1 and 2: tie-breaking, resume across code versions, summary times, loading genes, extrapolation flags, the statistical SPECPGA check, the default CP gene) are built into 73bf5bc and covered by the P-1 tests.
- Decisions 18 and 19 (full build, long runs) are carried out: 410 seeds, results commit 981212c.
- Decision 20 (record Section 9.2 as it is) is applied in the report, the release notes and Results M5.
- Decisions 21 to 25 (documents, appendix grouping and spec placements confirmed) and decision 26 ("CPGA revision 3" wording, commit 50d228f) are applied.

Pete also approved the routine record edits that the automatic check refused (2026-12-10 21:58Z).

## 3. Known Gaps

Five findings are deferred.  None of them changes what the tool computes, and all of them wait for the first product-code change after the release:
- F-0152: `--help` describes only `list`.
- F-0198: one shortcut marker has no upgrade trigger.
- F-0252: `__version__` is "1.0.0.dev0".  Making it "1.0.0" now would be a product-code commit.
- F-0257: two nested helper functions have no docstring.
- F-0258: 28 docstrings leave out a parameter, a return value or a raised error.

## 4. Open Conditions

Two conditions remain.  First, Pete tries the user guide himself (decision 22; the lean team has no Beta Tester).  Second, Pete signs off.  Any problem from the trial becomes a finding and goes to the Team Lead before the sign-off.  The workspace is kept in the repository under `.devteam/gatool/` on the release branch.

Signed off by Pete, 2026-12-10 22:20Z (decision 27): "Sign off as is".
