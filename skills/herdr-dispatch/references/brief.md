# Worker Brief

Fill every `<...>`. `<parent>` is the dispatcher's `$HC_TERMINAL_ID`, expanded before sending.

```text
<What to do, concretely: the change, the files, the expected outcome.>

Scope:
- You own: <paths>
- Do not touch: <paths, or "anything outside your paths">
- Do not start agents or terminals of your own

Verify with: <the repository's check command>

Write your complete result as Markdown to <absolute result path>. Then run hc send <parent> "<absolute result path>" and nothing else.

Report a blocker the same way, with the blocker written in the file.
```
