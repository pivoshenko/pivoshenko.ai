---
name: Pstack Workflow
description: "Guardrail against leaving pstack unused: its skills load only from a slash command, so nothing reaches for them unprompted."
tags: [meta, workflow]
updated_at: 2026-12-24
---

# Pstack Workflow

**When a task matches a row below, read that pstack skill and follow it, without waiting for the user to type the command.**

## How to Load One

The `Skill` tool refuses most pstack skills because they set `disable-model-invocation`. Read the file instead:

`~/.claude/plugins/marketplaces/cursor-plugins/pstack/skills/<name>/SKILL.md`

Read `pstack/docs/harness/claude-code.md` next to it once per session first. It maps the Cursor tool and model names in pstack skills to Claude Code. When telling the user to run one, write `/pstack:<name>`.

## Triggers

| Task                                                                                        | Skill                                         |
| ------------------------------------------------------------------------------------------- | --------------------------------------------- |
| A non-trivial feature or fix                                                                | `poteto-mode`                                 |
| A list of independent tasks                                                                 | `swarm`, slice shape, launched without asking |
| A novel design or artifact where one attempt would lock in the wrong shape                  | `arena`                                       |
| Writing or editing prose a person reads: README, docs, PR body, commit message, issue, post | `unslop`                                      |
| Writing or reviewing docs, RFCs, READMEs, PR descriptions                                   | `technical-writing`                           |
| Non-trivial code that crosses a function or module boundary                                 | `architect`                                   |
| User asks for TDD, a failing test, or a regression test                                     | `tdd`                                         |
| Sizing a diff, or tempted to add an abstraction, layer, or option                           | `principle-laziness-protocol`                 |
| Multi-step work: a sweep, migration, or run of similar edits                                | `principle-sequence-verifiable-units`         |
| About to declare a task done                                                                | `principle-prove-it-works`                    |

## Delegation

`swarm` covers one fan-out. Around it:

- Tasks that depend on each other run as waves, one swarm per wave, each planned from what the last one unblocked
- Two tasks that write one file are one task. Merge them before fanning out
- A handful of one-line edits stays with you. A brief and a review cost more than the edit
- Each subagent's model and effort come from its role's line in `~/.claude/rules/pstack-models.md`
- Inside Herdr, `herdr-workflow` decides where workers run instead of the `Agent` tool
