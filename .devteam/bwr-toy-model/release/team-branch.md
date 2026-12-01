---
id: REL-BRANCH-001
type: manifest
author_role: release-manager
milestone: M4.1
version: 1
status: approved
owner: team
inputs: [TASKS-001 v6.2 T-M4.1-5, D-0017]
visible_to: [team-lead, liaison, release-manager, test-engineer, qa-reviewer, engineer, writer, architect]
---

# Team branch record (T-M4.1-5)

I created the team branch. This is the first write to the repository.

## Branch

| Item | Value |
|---|---|
| Repository | `/home/user/ga` |
| Branch name | `toybwr-hardening` (local only) |
| Worktree path | `/home/user/ga-team` |
| Base commit | `2de313f9fd1ecc6d00c83d6e9f746afc47066b52` (the B0 commit: main before hardening) |
| Upstream | none set |
| Pushed | no |

I ran exactly this command:

```
git -C /home/user/ga worktree add /home/user/ga-team -b toybwr-hardening 2de313f9
```

## `git -C /home/user/ga-team log -1`

```
commit 2de313f9fd1ecc6d00c83d6e9f746afc47066b52
Merge: 00dad94 8f65766
Author: drpeteyarsky <pete.yarsky@gmail.com>
Date:   Tue Dec 1 01:14:45 2026 -0500

    Merge pull request #10 from drpeteyarsky/claude/project-thread-iijlec

    CPGA: specification, prototype and comparison with the reference GA
```

## Checks I made

- `git worktree list` shows two worktrees:
  - `/home/user/ga` at `82a2569` on `claude/project-thread-grcbyg` (the main checkout);
  - `/home/user/ga-team` at `2de313f` on `toybwr-hardening`.
- The new worktree is clean: `git status --short` prints nothing.
- The main checkout is unchanged. Its branch is still `claude/project-thread-grcbyg` and its HEAD is still `82a25691bdc9`. Its working-tree changes (other team members' uncommitted workspace edits under `.devteam/bwr-toy-model/`) are the same before and after my command. I did not commit, reset or switch anything there.
- The team branch holds no `.devteam/bwr-toy-model/` files. It does hold `.devteam/sexual-selection-ga/` (11 files), which was already on main at the B0 commit. I raised F-0264 about this.
- I pushed nothing. The branch has no remote configured.

## Rules for later tasks

- All repository writes for M4 to M7 go to `/home/user/ga-team` on `toybwr-hardening`.
- Nothing merges to main before the single pull request at M7 (decision #12 (2)). Internal steps are tags on the team branch.
- The branch is pushed only at M7, for that pull request.
