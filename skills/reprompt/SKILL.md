---
name: reprompt
description: Restate what the user is really after, then turn their rough request into one precise prompt, print it, and run it. Use for "reprompt", "rewrite my prompt", "improve this prompt", "restate my goals in your own words". Never use it on a request that the user simply wants done.
tags: [workflow, meta]
updated_at: 2026-12-27
---

# Reprompt

Rough request -> restated goal -> printed prompt -> run it. Do not start the task before the prompt is printed.

1. Read what the request is about before writing: the files, screens, errors, and earlier messages it points to. No request given -> use the user's last one
2. Restate in your own words, in two to four sentences: the goal, the problem behind it, and what a good result looks like to the user. Mark each guess as a guess. Asked only to restate -> stop here
3. The request could mean two or three different problems -> name each one, with the sign that would tell it apart. Go on with the most likely one and say why. The choice changes everything that follows and nothing settles it -> ask one question instead
4. Find what the prompt lacks:
   - **Words** - the terms an expert would use for the vague parts, from this field or one that solved the same problem. Pick only those that change what gets built. Unsure what a term means -> look it up, or leave it out
   - **Depth** - what a top professional would do here that the user did not ask for. Deeper, not bigger: no new features
   - **Proof** - what will show that the result is right, other than the agent saying so
5. Write the prompt in one code block, so that an agent with no memory of this conversation could run it:
   - Goal and why it matters, then the current state with exact paths, links, and errors
   - What to do, what to leave alone, and every limit the user gave, in their meaning
   - How to check the result, and what to report back
   - The user's decisions stay theirs. An open one goes in as a question, never as an invented requirement
6. Below it, in this order and nothing more:
   - **New words** - the three to five terms that changed the prompt most, each with its plain meaning and the user's phrase it replaced
   - **Not mentioned** - up to three things the user should decide or know
   - **Run with** - model, effort level, and fast mode on or off, with the reason in one line. Use only models available in this session
7. Run it here right away, without asking for approval: the printed prompt becomes the task. An open question in it that blocks the work -> ask only that. The user wants the prompt for somewhere else -> stop after printing

Keep the prompt as short as the task allows. A one-line task gets a few lines, not every heading.

A full lesson in the vocabulary, with a source for each term -> `/pstack:reframe`. Only more depth -> `/pstack:sharpen`.
