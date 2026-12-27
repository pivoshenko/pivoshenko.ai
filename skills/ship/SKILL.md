---
name: ship
description: Take finished work to production in one run, from review and checks to merge, push, release, deploy, and smoke test. Use for "ship it", "land this", "merge and deploy", "release and deploy", "get this live". "Commit" is `git-commit`'s, and a pull request is `git-pr-create`'s.
tags: [git, deploy]
updated_at: 2026-12-27
---

# Ship

Finished work, on `main` or on a branch -> live. No confirm between steps. A step fails and you cannot fix its cause -> stop there and go to **Report**.

## Flow

1. Scope. Parallel: `git status`, `git branch --show-current`, `git diff HEAD`, `git log origin/main..HEAD --oneline`
   - On `main` -> work straight on it. On another branch -> step 6 merges it. Why -> releases are cut from `main`
   - Edits another session is still making -> leave them out of every step below
   - Nothing to commit and nothing ahead of `origin/main` -> skip to step 7. Why -> pushed work can still be unreleased
2. Find the ship path before changing anything: a release script or `just` recipe, then `docs/deployment/`, then `CONTRIBUTING.md`. Note the units the diff touches, the release and deploy commands, and the live URL. Two sources disagree -> the script wins; name the stale one in the report
3. Review: run `/code-review medium --fix` through the `Skill` tool. Docs-only or content-only diff -> skip. Why before verify -> its fixes need verifying too
4. Verify: run the repository's verify skill (`.claude/skills/verify-*`) on what changed. None -> run the app or the command yourself. UI changed -> desktop and 375px screenshots, per the `ui-verification` instruction
5. Gate: `just check`, or the repository's own lint, type and test commands. Red -> fix the cause and rerun
6. Commit through `git-commit`, then get the work onto `main`:
   - On `main` -> `git pull --rebase`, then `git push origin main`
   - Branch with an open pull request -> push the branch, wait for `gh pr checks --watch`, then `gh pr merge` with the method the repository uses. Red checks, requested changes, or a missing required review -> stop. Never `--admin`
   - Branch without one -> `git fetch origin`, `git rebase origin/main`, `git switch main`, `git merge --ff-only origin/main`, `git merge --ff-only <branch>`, then `git push origin main`
   - Merged -> be on an up-to-date `main` before step 7
   - The rebase brought in commits -> rerun the gate before pushing
   - Push rejected -> pull, gate and push once more, then stop. Never force
7. CI: workflows ran on the push -> `gh run watch <id> --exit-status`. None ran, or they are turned off -> the local gate is the gate. Never enable or dispatch a workflow the user turned off
8. Release only the touched units, with the command from step 2. No release path -> stop here and say so
9. Deploy the versions just released. A migration or a unit order in the docs -> follow it
10. Smoke test the live target: it answers, it reports the new version, and the changed behavior is there. Why -> a green deploy job proves that the upload finished, not that the change works
    - UI changed -> open the live page and look at it, in Claude in Chrome when it needs the user's sign-in, headless otherwise. Only look: no form submits or data changes on production
    - Broken -> stop, and put the documented rollback command in the report. Do not roll back unasked unless the docs say to

## Report

Report once, at the end:

- Commits pushed, versions released, the live URL, and the smoke test result
- What review and verify found and fixed, with screenshot paths for UI
- Steps skipped or failed, each with its reason. Never call it live without step 10
- Work left over -> write what remains, the decisions made and the next step to `~/.claude/handoffs/<repository>.md`, at most 30 lines, and give the path. Why outside the tree -> it never gets committed
- Feature finished -> suggest `/clear` before the next one. Why -> every later prompt re-reads this whole session
