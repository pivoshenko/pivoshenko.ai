---
name: Code Style
description: "Guardrail on code style."
tags: [meta, style]
updated_at: 2026-12-24
---

# Code Style

## Comments

**Write no comment by default. Add one only when it is critical, and keep it to one line.** A comment is critical when a reader without it would break the code: a hidden constraint, a non-obvious consequence, or a workaround with its reason. Everything else is noise, so delete it rather than rewording it. That covers a comment that restates the next line, explains a name, or labels code that is already obviously one group.

When the reason does not fit on one line, shorten it, make the code say it with a better name or a smaller function, or move it to the docs or the commit message. Never stack several one-line comments to get around the limit. Directives a tool reads, such as `# noqa` or `// @ts-expect-error`, and license headers are exempt.

Docstrings and doc comments follow the same bar but may run longer than one line. Write one only where the contract, the failure modes, or the units are not evident from the signature.

When editing existing code, do not add commentary narrating the change or its history - the diff and the commit message carry that.

**Comments never end with a period.** Any language (Python, Rust, TypeScript, Go, shell, etc.), inline or full-line, single-sentence or not, including comment text rewritten while editing.

**Docstrings and doc comments do.** Python `"""docstrings"""`, Rust `///` and `//!`, JSDoc and Go doc comments are documentation rather than comments, so they keep normal sentence punctuation.

**A comment labelling a block of related code takes the form `== Group ==`**, double equals, one space inside each pair, Title Case label:

```typescript
// == Parsing ==

function tokenize() {}
function lex() {}

// == Emit ==

function render() {}
```

No other separator style: no banner rules, no `----------`, no `####`, no boxed ASCII.
