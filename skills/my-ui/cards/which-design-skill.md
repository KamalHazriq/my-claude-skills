---
title: Which design skill to use
use_when: Before designing or polishing a page, app, portfolio or slides, or when the user names a style like liquid glass, minimal or Apple, or sends a design skill
say: Which design skill should I use for my portfolio?
get: One design skill to stay with, so the styles do not fight
source: https://github.com/Shawnchee/frontend-god-mode
author: "own notes, and Shawn Chee (MIT)"
added: 2026-12-28
builds_with: frontend-god-mode, paint, bunshin, cast, design-dna
---

Several design skills do nearly the same job, and two at once pull a page in two directions. Pick one from the table and stay with it.

## Recipe

1. Finish this sentence: "A [visitor] needs to [task]. Show [one real thing] first, so they can [next step]."
2. Pick one row. If the project has a `DESIGN.md` or a brand, that wins over any skill.
3. Build it, then look at it 1440 and 375 pixels wide. Hide the logo: could a competitor use this page? If yes, the real thing is not leading yet.
4. Write the choices into `DESIGN.md`, so the next chat doesn't start over.

| Job | Use | Where it is |
|---|---|---|
| New page, dashboard, polish, or a check of a finished screen | `frontend-god-mode` | On this PC, everywhere |
| A page with its own strong style, or a whole site | `paint`, `bunshin` | On this PC, everywhere |
| One effect on a page that exists | `cast` | On this PC, everywhere |
| "Make it look like this" | `design-dna` | On this PC, everywhere |
| Polish in light and dark mode, with commands | Impeccable | `npx impeccable install` in the project |
| Buttons, hover and small motion that feel right | Emil Kowalski's skills | `npx skills add emilkowalski/skills -a claude-code` |
| Minimal, brutalist or other set styles | Taste skill | `npx skills add Leonxlnx/taste-skill -a claude-code` |
| Apple-like glass | Liquid glass | `npx skills add deepika-builds/liquid-glass -a claude-code` |
| Animated slides on the web | Frontend slides | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) |

The last five were used in the user's earlier projects and live only inside those. Ask before installing one again.

## Watch out

- A skill added in the middle of a chat may not show up. Read its `SKILL.md` directly, or start a new chat.
- Without `-a claude-code`, skills can land in `.agents/skills`, where Claude Code does not look.
- Glass is slow when many panels blur a moving background. The user's portfolio lagged with 37 of them. Blur only the big panels, keep the background still, and use plain see-through colour for small chips.
- Mouse effects must update once per frame with `requestAnimationFrame`, not on every mouse event.
