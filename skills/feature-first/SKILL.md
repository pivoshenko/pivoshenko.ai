---
name: feature-first
description: Build only the feature now, and leave tests, docs, and cleanup for a second pass. Use for "feature first", "just build it", "ignore tests and docs for now", and later "it's good, finish it". Never turn it on for an ordinary feature request.
tags: [workflow, meta]
updated_at: 2026-12-27
---

# Feature First

Two phases. **Build** gets the feature working in front of the user. **Finish** makes it ready to ship. Only the user moves it from one to the other.

## Build

The mode covers the whole session, every feature in it, until the user ends it. Turned on without a task -> confirm in one line and ask what to build. While it is on, it replaces the `docs-autoupdate` and `ui-verification` instructions, the pstack skills, and any repository rule that asks for tests or docs with a change.

1. Read only the code that the feature touches. Ask only when a wrong guess would mean building it again
2. Write the shortest version that really works, in the style of the code around it. Build the main path first
3. Run it once, the way the user would: open the page, call the endpoint, run the command. Fix what is broken
4. Show it: what works now, how to try it, and one line that starts with `Later:` and names what was skipped. Then wait for feedback and repeat

Do not:

- Write, change, or delete a test, and do not run the test suite. An existing test that the feature will break goes on the `Later:` line
- Touch the README, `docs/`, `AGENTS.md`, a changelog, or docstrings
- Refactor, rename, or generalize code that the feature does not need
- Start a review, a lint pass, or other agents

Still required, because it is costly to fix later:

- No secret in code, and no missing permission check on something that others can reach
- Nothing destructive to real data. A schema change can be undone, or runs on local data only
- No fake result. A stub or a hardcoded value is named on the `Later:` line

A commit in this phase happens only when the user asks. Never bypass a hook that fails. Say what it wants, and let the user choose between fixing it and waiting.

## Finish

Starts when the user says that the feature is good, or asks to ship it. Work from the full diff, not from memory:

1. Remove dead ends, debug output, and stubs. Handle the errors and edge cases that Build skipped
2. Add tests for the behavior that the user accepted, and fix the ones that it broke. Never change the accepted behavior to make a test pass without asking
3. Update the docs under `docs-autoupdate`, and check the screens under `ui-verification`
4. Run the repository's full check, and report what was added and what is still open

Then the mode is off. Asked to ship -> go on with `ship`.
