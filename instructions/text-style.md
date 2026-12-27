---
name: Text Style
description: "Guardrail against typographic and formatting drift in anything written."
tags: [meta, style]
updated_at: 2026-12-27
---

# Text Style

**Applies to everything written: source files, docs, commit messages, PR bodies, issues, and posts.**

- Stay in ASCII: `-` for em and en dashes, straight quotes, `...` for an ellipsis, `->` for arrows, ordinary spaces. Never emit an em dash, for any reason
- List items start with a capital letter and never end with `.` or `;`, even when an item is a full paragraph. Periods between sentences inside an item stay
- Headings are Title Case at every level, with exactly one blank line above and below
- Prose paragraphs keep normal sentence punctuation
