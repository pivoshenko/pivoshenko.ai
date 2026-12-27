---
name: Code Style
description: "Guardrail on code style."
tags: [meta, style]
updated_at: 2026-12-27
---

# Code Style

## Comments

**Write no comment by default. Add one only when a reader without it would break the code, and keep it to one line.**

- That means a hidden constraint, a non-obvious consequence, or a workaround with its reason. Delete anything else instead of rewording it
- Reason does not fit on one line -> shorten it, use a better name, or move it to the docs or commit message. Never stack one-line comments
- Never narrate a change or its history
- Comments never end with a period. Docstrings and doc comments do
- Write a docstring only where the contract, failure modes, or units are not evident from the signature, and keep it to one or two lines
- Every module opens with a docstring, the one exception to the default. It starts with `Module that contains ...`, or `Package that contains ...` in the entry file of a package
- Label a section of a long file with one line, `== Parsing ==`, Title Case, as a normal comment. Never a banner: no `==========` or `----------` line above, below, or around the label
- Exempt: directives a tool reads, and license headers
