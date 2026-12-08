---
id: REL-M7-PLAN-001
type: plan
author_role: team-lead
milestone: M4
version: 1.6
status: approved
owner: team
inputs: [D-0018, F-0264, "Liaison: push only to claude/project-thread-grcbyg", "decision #12 (2)", release/team-branch.md]
visible_to: [team-lead, liaison, release-manager, test-engineer, qa-reviewer, engineer, architect, planner]
---

# M7 release plan: how the single pull request is built (Team Lead, D-0018)

The Release Manager details this plan at T-M6-2 (release notes and manifest) and carries it out at T-M7-2.

## 1. Fixed constraints

1. **One pull request, the first change to main** (decision #12 (2)). The base is `main`.
2. **The only branch we can push is `claude/project-thread-grcbyg`,** so the pull request is opened from that branch.
3. **That branch already carries this team's workspace commits** (`.devteam/bwr-toy-model/`) on top of main. The product work is on the local branch `toybwr-hardening` in the worktree `/home/user/ga-team`.
4. **Nothing is pushed before M7,** apart from the workspace commits that the Liaison already makes to `claude/project-thread-grcbyg`.

## 2. Branch rule (F-0264, restated)

- `toybwr-hardening` never holds this team's workspace: nothing under `.devteam/bwr-toy-model/`.
- `.devteam/sexual-selection-ga/` is already on main from an earlier project. It stays untouched on every branch. Neither branch modifies or deletes it.
- QA's M7 manifest check reads the rule this way.

## 3. Steps at T-M7-2 (after Pete's sign-off, T-M7-1)

1. **Check `toybwr-hardening`.** (v1.3, D-0031; v1.4) (v1.5, D-0037) Its head is `7a5a22f` (v1.6, D-0038: docs commits `d614576` and `7a5a22f` after `74b4848`). The tag `2.0.0` is on `dbafa59` (T2, decision #18). The tag `2.0.0-dev.2` is on `bd7a810`. Every commit after `dbafa59` touches only `docs/` and `README.md`, as REL-BRANCH v5.2 records. The merge message lists the tags 1.0.0, 2.0.0-dev.1, 2.0.0-dev.2 and 2.0.0. The `2.0.0` tag is on `c477d3b`, and the commits after it touch only `toybwr/tests/`, `tests/`, `benchmarks/analyze.py` and `docs/` (plus `README.md` rows and `docs/glossary.md`), as T-M4.9-8 records. The full suite passes on the head (D-0031 B4), and `git diff 2de313f9..toybwr-hardening -- .devteam` is empty.
2. **Bring the product onto the PR branch.** In the main checkout, on `claude/project-thread-grcbyg`, run `git merge --no-ff toybwr-hardening`. The message cites decision #12 (2) and lists the internal tags (1.0.0, `2.0.0-dev.1`, 2.0.0).
   - Use a merge, not a cherry-pick, so that each internal step's commit and tag stay reachable from the pull request.
   - The two branches share base `2de313f9`. The PR branch's own commits touch only `.devteam/bwr-toy-model/`, so no conflict is expected. If one appears, stop and raise a finding.
3. **Trim the workspace record before pushing** (see section 4).
4. **Verify on the merged tree.**
   - The full suite passes.
   - The `toybwr` and `ssga` lock tests pass.
   - `git diff main...HEAD --stat` outside `.devteam/` equals `git diff 2de313f9..toybwr-hardening --stat`.
   - `git diff main...HEAD -- .devteam/sexual-selection-ga` is empty (F-0285).
5. **Push and open the pull request.** Push `claude/project-thread-grcbyg`, then open the pull request into `main`. **Set the base to `main` explicitly** (F-0316 item 2): the repository's default branch is `claude/project-thread-bbx8sy`, but earlier PRs, including PR 10 (CPGA), target `main` at `2de313f9` and after. The description:
   - states the version (2.0.0) and the internal steps;
   - links the release notes, the manual, and the batch-effect wording (F-0144, decision #16);
   - says that `.devteam/bwr-toy-model/` is the team record;
   - ends with the attribution lines that the session's instructions require.
   Tags are pushed only if the Release Manager can push them. Otherwise the release notes list the tag commits by hash.

## 4. The `.devteam/bwr-toy-model/` record in the pull request

**Default: keep it.** Earlier projects kept their `.devteam/` workspace on main (`.devteam/sexual-selection-ga/`). Keeping it also keeps the audit trail that the manual cites: specs, decisions, findings, notebooks and QA reruns.

**Trim before the push.** About 99 MB are tracked today, and 678 of the files are prototype solver export copies (`build/prototypes/solver/` version and slot trees). The Release Manager removes these from the PR branch in one commit (`git rm -r --cached`, with the paths added to the workspace `.gitignore`):
- the prototype export copies;
- other generated bulk with no record value. Each path removed is listed in the manifest, with its tree hash where a notebook cites one.

These files are not on main, so removing them shows no deletion in the pull request.

**Pete's say.** The M7 package (T-M7-1) states:
- that the pull request carries the team record under `.devteam/bwr-toy-model/`, as for the earlier project;
- the record's file count and size after the trim.

If Pete wants it left out, the Release Manager removes it from the PR branch in one commit before the push. That changes no product file. No card is needed before M7.
