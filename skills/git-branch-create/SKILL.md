---
name: git-branch-create
description: Create and check out a git branch with a conventional name. Use only when a branch is asked for, as in "create a branch" or "put this on a branch". "Start work on X" alone is not a request for one, and a GitHub issue starts with `git-issue`.
tags: [git]
updated_at: 2026-12-27
---

# Git Branch Create

Create the branch without asking, except where a step says to.

1. In parallel: `git status --short`, `git branch --show-current`, and `git symbolic-ref --short refs/remotes/origin/HEAD` for the base. No base -> `git remote set-head origin -a` and read again
2. Uncommitted changes come along to the new branch. They look unrelated to it -> ask first
3. Name it `<type>/<description>`, for example `fix/api-timeout-on-retry`:
   - Types are the ones in `git-commit`'s **Type Pick**
   - Kebab-case, starting with an imperative verb, 60 characters at most in total. Too long -> choose fewer words, never cut one in half
   - No issue number, unless the user asks. A name that the user gives is used as it is
4. Create it from the fresh remote base:

   ```bash
   git fetch origin <base> && git checkout -b <name> --no-track origin/<base>
   ```

   `--no-track` matters, because a branch that tracks the base makes a plain `git push` fail. "From here" -> `git checkout -b <name>`. No remote -> the same, from the local base

5. Print the branch and its base

## Rules

- The name is taken, or Git refuses because the changes conflict with the base -> stop and say so. Never overwrite, reset, or stash
- Local commits on the base that were never pushed do not come along -> name them, and ask whether to branch from here instead
- Never push the branch. `git-pr-create` does that
