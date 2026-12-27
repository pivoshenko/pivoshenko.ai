---
name: agents-trim
description: Shrink a repository's agent instructions - delete what the code already shows, turn rules into lints or tests, and keep the judgment calls. Use for "trim my AGENTS.md", "audit agent docs", "my CLAUDE.md is too long", "too much context in this repo". Updating docs after a change is not this skill's.
tags: [meta, docs]
updated_at: 2026-12-27
---

# Agents Trim

Inventory -> sort every rule -> approve -> apply -> prove. Agents read this text in every session, so each line has to change what they do.

## Inventory

List the files that agents load, with their size, largest first. Run from the repository root:

```bash
git ls-files -z | grep -zE '(^|/)(AGENTS|CLAUDE|GEMINI)(\.local)?\.md$|(^|/)\.(claude|cursor|agents)/(rules|skills|commands|agents)/.*\.mdc?$|(^|/)\.github/(copilot-instructions\.md|instructions/)|(^|/)\.cursorrules$' | xargs -0 wc -c | sort -rn
```

Add the files that these import or tell agents to read. Mark what loads in every session, in one folder only, and on demand: a line in the first group costs the most. Docs written for people are out of scope. Generated and vendored files change at their source.

## Sort

Take one rule at a time, and check it against the code. Never sort from the wording alone.

| Verdict   | When                                                                                                                | Then                                                                             |
| --------- | ------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| `delete`  | An agent sees it in the code, types, config, or `--help` that the task opens anyway, or a check already enforces it | Name the file or the check that shows it                                         |
| `fix`     | It disagrees with the code                                                                                          | Find out which one is right. A stale rule does more harm than a missing one      |
| `enforce` | A type, lint, or test can decide it                                                                                 | Write the check, with an error that names the fix, then delete the text          |
| `move`    | It is true and needed, but only for one folder or one kind of task                                                  | A nested `AGENTS.md`, or a doc with a one-line pointer that says when to read it |
| `keep`    | It is a judgment call, a reason, a trap, or a business rule                                                         | Shorten it to what an agent must do and why                                      |

**A rule that exists only in the text is never `delete`.** Search the code and tests for it first. Nothing there -> `keep`, or `enforce` it. Business rules, security limits, release steps, and "never do X" lines are the usual ones, and losing one fails silently.

Unsure -> `keep`, and ask.

## Approve

Show the total size now and after, then one table: rule, file and line, verdict, evidence. Put every `fix` first, and every rule that has no evidence in the code. Ask before changing anything, with `enforce` apart from the rest, because it adds code.

## Apply and Prove

1. Checks first. Break the rule on purpose and see each new check fail, then restore the code and see it pass. Only then delete its text. Use the linter and test runner that the repository has, with no new dependency
2. Then the deletions, moves, and rewrites. Fix every link that pointed at moved or deleted text
3. Compare the old text with the new, rule by rule. Each one is still there, enforced by a named check, or on the approved delete list
4. Run the repository's full check, and report the size before and after, the new checks, and what is still open

Mistakes that agents keep repeating, rather than text that is too long -> `/pstack:correct`. Proof by a blinded test, with and without the text -> `/pstack:no-prose`.
