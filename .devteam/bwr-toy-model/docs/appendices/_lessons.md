---
id: APP-LESSONS-001
type: appendix
author_role: team-lead
milestone: M6
version: 1
status: draft
owner: team
task: T-M6-3
---

# Lessons from the toy BWR hardening project (1.0.0 to 2.0.0)

These are the team's lessons, for the next project of this kind. Each lesson names what happened and what we would do differently.

## 1. What worked

1. **One number-moving change at a time, each with its own baseline.** The steps 1.0.0, then `2.0.0-dev.1` (hot worth 0.22), then 2.0.0 used two commits each. Commit A changed the identifier and failed the lock on purpose. Commit B added the new baseline and was tagged. As a result, every number change had one cause and one before/after report (CALC-009, CALC-014), and Pete saw them all at a single check-in.
2. **Standing checks that rerun on every candidate.** CALC-006 (V-13), CALC-012 (batch dependence) and the regression lock found the problems that mattered early. Examples are the 764 slow maps at hot worth 0.22 (decision #17) and the batch effect beyond B-8.2 (decision #16), both found before any wording was fixed.
3. **Paired timings with a pre-check and fixed bars.** WT-b, WT-d and WT-h each opened only after a passed pre-check, and each had a bar set before the run (B_h = 1.10). This kept every timing verdict free of argument.
4. **Validity rules stated by path.** We made the tag commit the one the timings and integration runs used (`c477d3b`). We also listed exactly which paths later commits may touch (tests, `benchmarks/analyze.py`, docs). That let integration, docs and polish proceed while the customer's answer was pending, with no rerun of anything judged.
5. **Starting independent work before a gate.** M5's checks ran on the final code while the check-in answer was outstanding. When the answer came, the remaining path was about four hours, not a full milestone.
6. **A beta walk from the docs alone.** It found what reviews of the docs against the code did not. Examples are messages a user sees but the guide does not explain, internal ids in public text, and claims that read as promises.

## 2. What cost time

1. **Staging gaps.** Several returns failed because a role was not given an input the task cited: a spec version, a finding, or a note. Two fixes worked. The first is to inline the ruling's content into the task text. The second is to list every file the task names in `inputs`. Do both from the start.
2. **Role ids and wording slips in dispatches.** Examples are a wrong role id (`technical-writer` for `writer`), a miscounted set of maps ("seven" for eight) and a wrong decision number. Each cost a return cycle. The fix is to check every dispatch against the plan's role list and the decision log before sending it.
3. **Unnumbered review items.** QA's and the Beta Tester's "no id" items had no owner until the Team Lead opened a finding for them. Next time, every reviewer gets a block of spare ids, so each item is a finding from the start.
4. **Internal vocabulary leaking into the product.** Spec ids, decision numbers, "B0" and internal paths reached test messages and the manual. This took three polish cycles (F-0335, F-0344, F-0351, F-0355, F-0362). The fix is a rule from the first docs and test task: user-visible text names no internal record, and baselines are named by their file.
5. **Customer answers on the critical path.** The single check-in and decision #17 were the only customer steps left, and each waited several hours. Bundling them helped. Asking both in one card with a recommended option, and naming the cost of waiting in the first message, would have helped more.
6. **Finding status hygiene.** By the end, 27 findings were not closed, most of them already fixed and waiting only for a finder's confirmation from M3. The fix is a status sweep at each milestone acceptance, not only before the release.

## 3. Rules to carry forward

- A finding closes only when its finder confirms, and the sweep at each acceptance asks for those confirmations.
- Every task lists its inputs, and its rulings are in its text.
- Tag the commit the judged runs used; after the tag, only paths named in advance may change.
- Public docs and user-visible messages name no internal record.
- Ask the customer once, with all open questions together, and give the schedule cost of each hour of waiting.

## 4. Addendum (decision #18, after sign-off)

Pete found, from the figure, that the control cells were offset by one assembly: they started at the symmetry plane instead of being centred on a central blade. It was there from the original model and survived every check. The reason is that every test, figure script and calc that touched the cells carried its own copy of the same rule (`node // 2`), so each one agreed with the others. Three lessons follow:
- **Derive from one source.** Every figure and test now takes the cell map from the model.
- **Check geometry against an independent statement of the design,** not against the code. Here that statement was a reactor engineer's description: a blade at the core centre, and no blade without a full four-assembly cell.
- **Show the customer the geometry figure early.** Pete caught it in one look.

The rework went in as one internal step with its own baseline and report (`2.0.0-dev.2`, CALC-015), and it reused the hot-worth pattern unchanged. That is why it fit in one working day.

**Inventory every shipped artifact at the start.** The narrated presentation in `docs/bwr-toy/presentation/` was on main before this project. The plan never listed it. It survived to sign-off still showing the original model's shifted blades and its MFLCPR limit, and Pete had to ask for the rebuild (decision #23). The first milestone should list every shipped file, code, docs and media alike, with an owner.
