---
name: git-clean
description: Delete merged or gone branches, finished worktrees, and old stashes in a local repository, after asking. Use for "clean up git", "prune branches", "delete old branches", "remove worktrees". Not the `git clean` command, and never deletes untracked files.
tags: [git]
updated_at: 2026-12-27
---

# Git Clean

Local only. Preview, confirm once, delete, report.

## Flow

1. `git fetch --all --prune`, then in parallel: `git branch --show-current`, `git worktree list --porcelain`, `git stash list --date=relative`
2. Base: the one the user names, else `git symbolic-ref --short refs/remotes/origin/HEAD`. Missing -> `git remote set-head origin -a` and read again. Compare against `origin/<base>`, because the local one is often stale. No remote -> local `main` or `master`, and no branch can be **Gone**
3. Sort branches:
   - **Merged** - `bash <skill-dir>/scripts/merged.sh origin/<base>`. Never use bare `git branch --merged`, which also lists new branches with no commits yet
   - **Gone** - the upstream was deleted, which is what a squash-merged pull request leaves behind:

     ```bash
     git for-each-ref --format='%(refname:short) %(upstream:track)' refs/heads | awk '$2 == "[gone]" {print $1}'
     ```

     `gh pr list --head <branch> --state merged --json number,headRefOid` returns the branch's current tip -> its work is merged. Otherwise mark it **unmerged**
4. Sort worktrees, leaving out the main one, the current one, and locked ones:
   - **Stale record** - marked `prunable`, its folder no longer exists
   - **Finished** - its branch is in step 3, or it is detached on a commit that `origin/<base>` contains, and `git -C <path> status --porcelain` is empty
   - **Holds an env file** - never removed, even when finished, because removing a worktree deletes its ignored files. Any output here means keep it and its branch:

     ```bash
     git -C <path> ls-files --others --ignored --exclude-standard | grep -v node_modules/ | grep -E '(^|/)\.env[^/]*$'
     ```

   - Anything else stays. Name it when it has uncommitted changes
5. Leave out the current branch, the base, `main`, `master`, `develop`, `staging`, `release/*`, and every pattern the user wants to keep
6. Preview, grouped as merged, gone, unmerged, worktrees, stashes, one line each. Nothing found -> say so and stop. Ask for confirmation:
   - Unmerged branches and stashes are deleted only when the user names them
   - `git -C <path> status --porcelain --ignored` shows another ignored file that cannot be rebuilt, such as a local database -> say so on the worktree's line
7. Delete in this order, since a branch checked out in a worktree cannot be deleted:
   - `git worktree remove <path>`, then `git worktree prune`
   - `git branch -d <name>` for merged, `git branch -D <name>` for confirmed gone or unmerged
   - `git stash drop stash@{n}`, highest number first, because the numbers shift
8. Report the counts, each deleted branch with its old commit hash, and each skipped item with the reason

## Rules

- Never delete a `.env` file, directly or by removing the worktree that holds it, not even when the user confirms the list. Report the path, so that the user can move it
- Git refuses a delete -> report it as skipped. Never use `git worktree remove --force`, and never answer a refused `-d` with `-D`
- A request like "yes, delete them" up front covers merged branches and finished worktrees, never unmerged work or stashes
- Another session or agent may be working in a worktree. Unsure -> keep it
- Never delete a remote branch, and never run `git clean`, `git reflog expire`, or `git gc --prune=now`
