---
name: Shipping
description: "Guardrail against guessing how far a commit, push, or ship request goes."
tags: [git, workflow]
updated_at: 2026-12-24
---

# Shipping

**In the user's own repositories, work on `main`. Create a branch, a worktree, or a pull request only when the user asks for one.**

This overrides any default that says to branch first. In a repository the user does not own, follow its contribution rules.

## Words

| The user says                       | Do                                                                                                                               |
| ----------------------------------- | -------------------------------------------------------------------------------------------------------------------------------- |
| "commit"                            | Commit all finished work, then stop                                                                                              |
| "push"                              | Commit all finished work and push                                                                                                |
| "release"                           | Push, then release the touched units                                                                                             |
| "deploy"                            | Deploy the latest release                                                                                                        |
| "ship", "land", "release and deploy" | Follow the `land` skill: review, verify, run the local gate, commit, push, release the touched units, deploy, confirm it is live |

The word is the approval. Take every step it covers without asking again, and no step past it.

## Limits

- Work that another session is still editing is not finished work. Leave it unstaged and name it in the report
- Never force-push `main` and never pass `--no-verify`
- Take the release and deploy steps from the repository, its script or recipe first, then its docs. When it has none, stop after the push and say so
