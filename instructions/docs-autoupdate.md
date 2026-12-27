---
name: Docs Autoupdate
description: "Guardrail against docs drifting behind the code."
tags: [meta, docs]
updated_at: 2026-12-27
---

# Docs Autoupdate

**When a change makes the project's docs wrong, fix them in the same task.**

- Triggers: a tool, command, dependency, config, path, convention, workflow, or module boundary was added, changed, or removed. Typos, formatting, and small tweaks never count
- Correct only the stale lines. Do not re-audit the file or restate what is still accurate
- Make factual fixes without asking. Ask first on a judgment call, such as recording a new convention or moving a topic into `docs/`
- Never create a missing root doc unless asked, and never hand-edit `CHANGELOG.md`, `SECURITY.md`, or `~/.claude/CLAUDE.md`

## Where It Goes

Each fact lives in one file, and the others link to it:

- `README.md` - for users: what it is, install, usage, layout
- `AGENTS.md` - for agents: conventions, architecture, gotchas, and a one-line summary of every `docs/` file
- `CONTRIBUTING.md` - for contributors: the only home of setup, commands, and commit and branch rules. In a monorepository, unit docs link to the root one
- `docs/<kind>/<topic>.md` - the long form, where kind is `deployment`, `architecture`, `conventions`, or `design`. One folder deep, `snake_case` names, opening with a title and a paragraph on what the file owns
