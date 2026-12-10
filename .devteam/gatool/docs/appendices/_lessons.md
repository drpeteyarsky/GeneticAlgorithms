---
id: LESSONS-001
type: appendix
author_role: team-lead
milestone: M6
version: 3
status: in-review
owner: team
inputs: [PLAN-MS-001 v12, D-0005, D-0007, D-0010, D-0011, D-0012, D-0013, decision log 1 to 20, REV-M5, REV-M5-reruns, REV-M6-docs, TEST-RESULTS-M6 v1, D-0014 (F-0230), CALC-run_matrix v5 (Section 7.3)]
visible_to: [team-lead, liaison, technical-writer, qa-reviewer, release-manager]
---
# Lessons learned (gatool, M1 to M6)

I wrote this at D-0013, after the M6.3 reviews and before the last fixes. Each lesson says what happened, what it cost or saved, and what I would do on the next project. Finding and decision numbers point to the record.

Version 3 (D-0015): the Writer made this edit for the Team Lead.  Item 6 says "took on average 1.5 to 2.2 times" in place of "took 1.5 to 2.2 times" (F-0246).  No other text changes.

Version 2 (D-0014): the Writer made this edit for the Team Lead.  Item 6 gives the ratio of CALC-run_matrix v5, Section 7.3, in place of "1.5 to 2.3 times" (F-0230).  No other text changes.

## What worked

1. **Prototypes before the build caught the two biggest problems.**
   - M3.4 showed that toybwr 2.2.0's extrapolated cycle lengths change `specpga`'s numbers. The fast track ended there (D-0005), on a trigger I had written into plan version 5. The question went to Pete before any build depended on it (decision 16).
   - M3.5 showed that the new loading gene started 86 % of generation 0 on fuel type A and found worse `cp` designs. M3.5b tested the even first draw over 10 seeds (paired t +0.40) before M4.2b built it (decision 17).
   - Next time: write the re-plan triggers into the plan before the prototypes run, as plan version 5 did.

2. **A root-cause pass beat fixing findings one by one.** Four findings landed on the toybwr 2.2.0 interface (F-0066, F-0067, F-0074, F-0075). One pass over every touchpoint fixed them together, and M4.1d then found the interface exactly as designed.

3. **Long runs on a fixed commit, outside the repo tree.** Sessions end after 2 hours, and workspace commits share the branch. Chunked runs with resume (M3.3), in a detached worktree at the M4.5 commit, gave 410 run files that all carry 73bf5bc. No run had to be repeated.

4. **Customer outcomes forecast early.** F-0117 forecast at M3 that the spec's Section 9.2 bar was probably too high on the 560 and 764 cores. When it failed at M4.5, the question for Pete was ready, and he answered it in one check-in (decision 20).

5. **Every notebook rerun matched.** QA's reruns at M3, M4 and M5 reproduced every notebook they touched. Markdown notebooks with the full script text were enough where Jupyter was not installed.

## What I would do differently

6. **Measure one seed per core before budgeting long runs.** Seeds on 560 and 764 took on average 1.5 to 2.2 times the spec's estimates, row by row against each estimate's midpoint (CALC-run_matrix v5, Section 7.3; F-0153). The budget held, but only because it had slack.

7. **Check bookkeeping files against the code at every build milestone.** The shortcut register was first checked against the code markers at M5. Four findings followed (F-0173, F-0174, F-0182, F-0198). A one-line check at each M4 milestone would have caught them when they were cheap.

8. **Agree how a documentation criterion is checked before writing to it.** AC-7 asks for one listing appendix per module. The `ssga` modules were given as excerpts, and P-9 failed on it at M5 (F-0188, major). The test plan's P-9 rule should have existed before the Writer generated the appendices. Whether grouped appendices meet AC-7 is still Pete's call at the walk-through.

9. **Checkers must say what they did not check.** The listings script skipped a whole table without saying so (F-0215). The Test Engineer found it only by tracing every reference by hand. Every check script should end with a count of what it read and a list of what it skipped.

10. **Prose must be checked against the printed numbers.** One notebook's prose said a figure passed a line its own output showed it missed (F-0205). One table gave ranges rounded from already rounded values (F-0222). Both were caught by the report's writer and the spot-check, not by the notebook's author. Next time the author's own check includes reading each sentence against the cell output, and every number in a report table is computed from raw values.

11. **Documents that describe a commit must say which commit, part by part.** The programmer's manual described the tests at 73bf5bc, and three test-only commits followed (F-0214, F-0218). The glossary and the report cited each other's versions (F-0220). Next time, every commit that changes tests triggers a one-pass docs sweep, and cross-document citations name the document without its version unless the version matters.

12. **Every table names its parameter set and model identifier in its own caption.** Two reviewers found the same gap in six tables (F-0219, F-0223). A rule written into the Writer's task, not only into the test plan, would have prevented it.

13. **Qualify version words in the customer's own documents.** After spec revision 3, "revision 3" in the spec reads as the spec's revision where it meant the CPGA's (F-0209). Applying a delta to a customer's spec needs a mapping note and a placement list for the customer (F-0186, F-0187, F-0199). Both worked, and both should be planned from the start.

## The lean team

14. **The lean team (decision 7) carried the project.** With no Researcher, Planner or Beta Tester:
    - the Architect named the existing basis, and I kept one task per minor milestone in the plan;
    - the Test Engineer walked the six use cases at M5;
    - Pete tries the user guide himself at M7.

    Documentation was the main schedule risk at the end. Two Writer agents in parallel (docs and report) helped. Next time I would start the report beside M4.5, as soon as the first results exist.
