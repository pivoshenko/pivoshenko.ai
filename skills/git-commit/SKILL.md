---
name: git-commit
description: Commit finished work with a conventional header, without asking first. Use for "commit", "save my work", "wrap up", "ship this locally". Plain "ship it" is `ship`'s, and "send for review" is `git-pr-create`'s.
tags: [git]
updated_at: 2026-12-27
---

# Git Commit

Commit without asking and without a dry run.

## Flow

1. In parallel: `git status`, `git diff HEAD`, `git log --oneline -5`, and `git config --get branch.$(git branch --show-current).issue`
2. Something already staged -> commit exactly that and name what is left. Nothing staged -> stage the finished work by path, never with `-A`. Leave edits that belong to another session, and never stage `.env`, credentials, or secrets
3. Split by concern. Each commit does one thing and builds on its own. Different types, unrelated areas, or formatting next to a behavior change -> separate commits. A feature and its own tests stay together. Unsure how to group -> ask
4. Write the header and check its length: `printf %s "<header>" | wc -m`. Over 72 -> fix it before committing
5. Commit, repeat until the finished work is in, then print each hash and header

## Header

```
<type>(<scope>): <summary>
```

**72 characters at most, all of it.** Too long means one of two things:

- The commit does several things -> split it
- The header lists every detail -> name the one result that matters. `fix(auth): sign out on a fresh install, keep the lock above dialogs and add a csp` is three commits, or `fix(auth): close the session gaps on a fresh install`

The rest:

- Scope is one lowercase noun, the main area touched. Leave it out when the change has no main area
- Summary is imperative and lowercase, with no trailing period, issue number, or emoji

## Type Pick

| Type       | For                                                       |
| ---------- | --------------------------------------------------------- |
| `feat`     | A new capability a user can see                           |
| `fix`      | Broken behavior made right, also by a dependency bump     |
| `perf`     | Same behavior, measurably faster or lighter               |
| `refactor` | Same behavior, different code                             |
| `test`     | Tests for code that already exists                        |
| `docs`     | Documentation only                                        |
| `build`    | Dependencies, lockfiles, packaging                        |
| `ci`       | Pipelines                                                 |
| `chore`    | Everything else: tooling config, formatting, `.gitignore` |

Two fit -> take the one higher in the table. `feat` raises the minor version, a breaking change the major, and every other type the patch.

## Footer

**No body, ever.** The reason belongs in the pull request, the issue, or the docs. The footer is optional, one blank line below the header:

- `BREAKING CHANGE: <what breaks and how to migrate>`, with `!` after the type. Migration unknown -> ask first
- `DEPRECATED: <what, and what to use instead>`
- `Closes #<n>` when step 1 returned an issue, or the session is working on one, on the last commit only. `Refs: #<n>` for a link that does not close

Never add `Co-Authored-By`, "Generated with", or any other tool attribution, unless the user asks.

A revert is `revert: <reverted header>`, then `This reverts commit <sha>.`

## Rules

- Never use `--no-verify` or `--no-gpg-sign` unless asked
- A hook failed -> fix the cause, stage, and commit again. Never `--amend`, because the failed commit does not exist and the amend would rewrite the one before it
