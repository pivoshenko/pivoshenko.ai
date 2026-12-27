---
name: blog-write
description: Write or edit a blog post for pivoshenko.dev, from raw notes to MDX. Use for "write a blog post", "draft a post about X", "tighten this draft", "turn this into a post". Not for READMEs, docs, or PR bodies.
tags: [writing, blog]
updated_at: 2026-12-27
---

# Blog Write

Posts live at `home/site/content/posts/*.mdx` in the `pivoshenko.core` monorepository.

The post must contain things only the author could write: numbers, failures, decisions, opinions. Anything the first search result could say -> delete.

## Modes

- **Write** - idea or notes -> finished MDX. Run every step
- **Edit** - existing draft -> improved. Map its headings into step 3, confirm, then steps 4-6. Present changes per section and never restructure silently

## Flow

### 1. Interrogate

Never draft from a one-line idea. Ask the author for:

- What happened - the incident, the build, the decision
- Specifics - numbers, commands, configs, error messages, dates
- The failure - what broke, what was abandoned, what it cost
- The opinion - what they believe that others don't, and why

Sources, in order: the user, notes they point to, the repository. Never invent. No material for a section -> ask, don't pad.

### 2. Thesis

One sentence the post defends, which a reader could repeat back. None -> there is no post yet. Say so and help find one.

### 3. Outline

- Give each section a claim, not a topic
- Order them so that no section uses an idea a later one introduces
- A section that does not support the thesis -> cut

**Confirm the outline with the user before drafting.**

### 4. Draft

Read the two newest posts first and match their voice. They win over any rule here. What they share:

- Short paragraphs, mostly 1-4 sentences, with a one-line paragraph for the beat
- Talks to the reader as "you". "We" for the team, "I" for a personal opinion or experience
- Opens on a concrete scene or a sharp claim, with no preamble
- Product and company names in their official spelling. `post`, never `article`
- No hype (`game-changing`, `revolutionary`, `cutting-edge`) and no vague value words (`seamless`, `empower`, `unlock`)

Write one section at a time. Each needs at least one thing only the author could supply. None -> back to step 1 for that section.

### 5. Edit Passes

Run them separately, in this order:

1. **Structure** - the order still holds, and every section still supports the thesis
2. **Anti-slop** - [references/anti-slop.md](references/anti-slop.md)
3. **Sentences** - pstack's `unslop` skill. Headings stay in Title Case
4. **Facts** - every number, command, and claim traces to a source from step 1. Untraceable -> cut or ask

### 6. Ship

- File: `<kebab-slug>.mdx`. The filename is the slug
- Frontmatter: `title`, `date` (`YYYY-MM-DD`), `description` (1-2 plain sentences), `tags` (lowercase kebab-case)
- Run `just check` from the repository root, then open the post on the dev server. Why -> no check renders the MDX, so a syntax error first shows up in the deploy build
- Releasing the site is `ship`'s job, and only when the user asks

## Rules

- Steps 1-3 are never skipped
- The author's opinion stays the author's. Never soften a strong position into "it depends"
