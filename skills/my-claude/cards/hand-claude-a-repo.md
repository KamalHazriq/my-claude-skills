---
title: Prompt for handing over a repo
use_when: The user pastes a GitHub link and wants something built with it, or asks how to use a repo they found
say: Help me use this GitHub project. Write the prompt for me
get: A short prompt with the link, the goal and how to know it is done
source: https://docs.google.com/document/d/1gKCfs6tiDDJ6u9COaCk8Amgn52lzJ1C0d1HvDwgH6xM/edit
author: "Free guide, list by @maxinspo"
added: 2026-12-27
---

A bare link leaves Claude guessing. This prompt gives it the repo, the result you want and a clear test for "done", in three short parts.

## Recipe

Copy this and fill in the two gaps:

```
Read this repo and use it in my project: [PASTE GITHUB LINK]

Build me: [WHAT YOU WANT, for example "a pricing page where the cards slide in as I scroll"]

Read its readme and licence first, and tell me what you would install.
Then build it, open it in the browser, and check that it runs smoothly
before you tell me it's done.
```

The original says "install what you need". This version asks Claude to name the packages first, because a repo's code runs with full access to the computer.

When Claude gets a link like this without the prompt, work in the same order:

1. Read the readme and the licence. Say in one line what the repo does and whether it fits.
2. Check if an installed skill already covers it.
3. Name what would be installed, then wait for a yes.
4. Build the smallest version that shows the idea.
5. Open it, look at it, and fix what is wrong before reporting.

## Watch out

- Describe the result, not the library. "Cards slide in as I scroll" works better than "use scroll animations".
- One repo at a time. Two that do the same job lead to tangled code.
- "No licence" means nobody gave permission to use it. Leave it out of client work.
