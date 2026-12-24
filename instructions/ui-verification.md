---
name: UI Verification
description: "Guardrail against calling a UI change done before looking at it in the running app."
tags: [frontend, workflow]
updated_at: 2026-12-24
---

# UI Verification

**A UI change is not done until you have run the app and checked your own screenshots at desktop width and at 375px.**

1. Run the repository's verify skill, `.claude/skills/verify-*`. When it has none, start the app and open it in a headless browser, or in Claude in Chrome when the page needs the user's sign-in or no headless browser is available. Chrome cannot shrink to 375px, so take that screenshot headless, or say that it is missing
2. Screenshot every page the change touches at 1440px and at 375px, and look at each one
3. Fix what is wrong and take the screenshots again
4. Give the user the screenshot paths with the result

When the app cannot run, say that the change is unverified and why. Passing tests do not replace the screenshots.

## Checklist

The repository's design doc wins where it disagrees:

- Content fills its container, with no empty space left on the right
- A lone button does not stretch across a wide container
- Fields in one form share the same height, width, and style
- Nothing overflows or scrolls sideways at 375px
