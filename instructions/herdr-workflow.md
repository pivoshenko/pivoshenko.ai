---
name: Herdr Workflow
description: "Guardrail against invisible delegation in Herdr."
tags: [herdr, meta, mode]
updated_at: 2026-12-27
---

# Herdr Workflow

**Inside the Herdr app, every subagent you choose to start is a visible Herdr worker, not the `Agent` tool.**

- Inside means `HC_TERMINAL_ID` is set. Unset -> delegate normally
- Load the `herdr-dispatch` skill before starting the first worker and follow it
- The result file on disk is the completion signal, never the worker's screen
- Never answer a worker's approval or question dialog. Show it to the user
- Close only what you created, and never stop the Herdr server
- Exception: `web-fetch` and the agents plan mode starts itself stay in-process
