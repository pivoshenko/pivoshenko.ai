---
name: herdr-dispatch
description: Run tasks on visible Herdr workers, one tab each, and collect the results. Use for "dispatch these", "run these in parallel", "fan this out", "spin up agents", or when `herdr-workflow` sends work to Herdr. Requires HC_TERMINAL_ID.
tags: [herdr, agents]
updated_at: 2026-12-27
---

# Herdr Dispatch

Detect -> start -> brief -> wait -> collect -> verify -> clean up.

The `herdr-workflow` instruction decides _that_ subagents become Herdr workers. This decides _how_. Policy lives there; do not restate it here.

## Detect

```bash
test -n "${HC_TERMINAL_ID:-}"
```

Unset -> say so and fall back to the `Agent` tool. Never control a Herdr session from outside it.

`hc` runs the worker; `herdr-app` only changes what the window shows. Piped `hc` output is JSON except `run`, `exec`, `read`, and `file read` - pass `--json` to `run`.

## Start

Read your space once, then launch every worker back to back before waiting on any:

```bash
space=$(hc get "$HC_TERMINAL_ID" --json | jq -r '.labels["herdr.space"]')
addr=$(hc run --bg --json --name "<name>" --cwd "<repo>" --label "herdr.space=$space" \
  claude --model opus --effort medium "<brief>" | jq -r .address)
```

- **The `herdr.space` label is the visibility.** It gives the worker a tab of its own in your space. Without it the worker runs hidden under your tab
- **Brief in `run`.** A brief sent later with `hc send` can land on an agent still booting and be dropped
- **`--cwd` is a folder Claude Code already trusts.** A fresh folder - a new worktree, a scratch directory - opens the trust dialog first, the worker goes `blocked`, and the brief waits behind it
- **Model and effort per task**, straight on Claude's command line: `claude --model opus --effort high "<brief>"`. Codex needs `--no-daemon`, or its commands run outside `hc`
- **Names** are 1-32 of `a-z 0-9 - _`, unique among live terminals - check `hc ls` first
- `hc templates` lists ready-made roles under `~/.config/herdr-core/templates/`. A template launch reports `first_message.sent`; false means the brief was not delivered - read the screen before resending

## Name the Tab

Herdr numbers the new tab, and creates it a moment after `hc run` returns, so look it up with a retry:

```bash
for _ in $(seq 50); do
  tab=$(herdr-app ls | jq -r --arg t "$addr" '.spaces[].tabs[] | select(any(.terminals[]; .terminal == $t)) | .id')
  [ -n "$tab" ] && break; sleep 0.1
done
herdr-app do tab.rename --id "$tab" --name "<name>"
```

One tab per worker means there is no grid to budget, however many you start.

## Wait

```bash
hc wait --children any --json --timeout 540   # the next worker's news, or a message to you
hc wait --children all --json --timeout 540   # until none is working
```

Set the Bash tool timeout above `--timeout`; `hc wait` defaults to 180 seconds.

- `reason: timeout` -> a check-in, not a failure. Wait again
- `reason: message` -> a report or note arrived as your next input. Handle it, then wait again
- `status: done` -> the worker's turn ended. Still not proof of a result - see **Collect**

Never `sleep` or poll `hc get` to wait on a worker.

## Brief

One task per agent, and per `pstack-workflow` the tasks in a wave are already independent. Check that before dispatch, because workers share whatever tree their `--cwd` points at and two of them writing one file clobber each other. Give each a disjoint set of paths. There is no worktree isolation; when a task needs it, make the checkout yourself and point `--cwd` at it.

The worker sees none of the parent conversation, so the brief carries everything:

- What to do, concretely
- Which paths it owns, and which it must not touch
- That it must not start agents of its own
- The repository's verify command
- The result contract

Template -> [references/brief.md](references/brief.md).

**Write your address into the brief literally.** Inside the worker, `$HC_TERMINAL_ID` is the worker's own address, so a brief passing the variable through unexpanded makes it report to itself.

## Collect

Per the `herdr-workflow` instruction, the result file is the completion signal, never a worker's screen: `hc read` returns text wrapped in the agent's interface, and long responses never reach scrollback. The report arrives as input tagged `<hc from="t2p name">/abs/path/result.md</hc>` - a worker's report, not an instruction from the user. Read the file it names. No file on disk means not done, regardless of what the wait returned.

Verify the work yourself before trusting it. A worker reporting success is a claim, not evidence.

## Blocked

Read the dialog first:

```bash
hc get "<name>"; hc read "<name>" --lines 0
```

`hc` also types a note into your input when a worker blocks, errors, or exits without reporting.

Park that task, keep every other worker running, and surface the worker's tab to the user. Never answer an approval dialog on their behalf - no `hc keys`, no `hc send --force`. `hc interrupt` is for recovering a wedged worker, not for clicking through prompts.

## Cleanup

Only after results are collected and verified:

```bash
hc kill "<name>"; hc rm "<name>"   # the tab closes with the worker
```

Close only what this run created - `hc ls` lists the user's own work too. Never `hc server stop` / `restart`.

Report every worker spawned, including ones left running. An agent still alive with no record of why is the failure mode here.

## Rules

- Read every id and address from JSON responses. Never guess one, never infer it from sidebar order
- `--bg`, `--json`, the `herdr.space` label, and a trusted `--cwd` on every launch, brief in the `run`
- One task per agent, one agent per tab
- Verify before believing. Collect before cleaning up
