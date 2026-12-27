---
name: git-pr-create
description: Push the current branch and open a GitHub pull request, without asking first. Use for "create a PR", "PR this", "send for review", "publish this branch". "Ship it" means production, which is `ship`'s, and "commit this" is `git-commit`'s.
tags: [git, github]
updated_at: 2026-12-27
---

# Git PR Create

Open a pull request without asking.

## Flow

1. Base: the one the user names, else `git symbolic-ref --short refs/remotes/origin/HEAD`. Missing -> `git remote set-head origin -a` and read again. Then `git fetch origin <base>`, and compare only against `origin/<base>`, because the local one is often stale
2. In parallel:
   - `git status --short`, `git log origin/<base>..HEAD`, and `git diff origin/<base>...HEAD`
   - `gh pr view --json url,state`, for a pull request that already exists
   - `git config --get branch.<branch>.issue`, for the linked issue. The commit footers may name more
   - The pull request template in `.github/`, `docs/`, or the root
   - `gh label list --limit 200 --json name -q '.[].name'`
3. Stop when there is nothing to open:
   - On the base branch -> offer `git-branch-create`
   - No commits ahead -> offer `git-commit`
   - Already open -> push the new commits and print its URL

   Uncommitted changes -> name them. They do not go up

4. Write the title and body from **all** commits on the branch
5. `git push -u origin <branch>`. Rejected -> stop. Never force-push, the user does that
6. Open it with an explicit base, since `gh` otherwise picks the default branch, and with the body on stdin, then print the URL:

   ```bash
   gh pr create --base <base> --title "<title>" --label "<label>" --body-file - <<'EOF'
   <body>
   EOF
   ```

## Title

The same format and limit as a `git-commit` header, 72 characters at most. Several types on the branch -> the one highest in its **Type Pick** table.

## Body

Fill the repository's template: keep its headings, order, and comments. No template -> a `## Summary` and the issue line.

- **Summary** - 1-3 bullets, one or two sentences each. Why the change exists and what it affects, since the diff already shows what changed
- **Issue** - `Resolves: #<n>`, with any others as `Refs: #<n>`. None -> remove the line
- **Checklist** - tick only what was done
- **Breaking change** - what breaks and how to migrate
- A section with nothing to say -> leave its placeholder

**10 lines of prose at most, not counting headings and checklists.** Count them before opening, and cut what is over. The first things to go: a restated title, a file list, a walk through the diff, and "this PR does".

## Rules

- Add the existing label that matches the title's type. None matches -> open it without one. Never create a label
- Ready for review unless the user asks for a draft. No reviewers or assignees unless asked
- Never use `--no-verify`, and add no tool attribution
- The push or `gh` fails -> find the cause. Never retry blindly
