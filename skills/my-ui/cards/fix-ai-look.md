---
title: Fix a screen that looks AI-made
use_when: A page, app or landing page looks generic, purple, glowing or like every other AI site, or before showing any new screen
say: This page looks AI made. Fix it
get: Less glow, fewer boxes and one clear idea
source: https://github.com/heydamir/unslop
author: "Damir Sokolovsky (@heydamir), CC BY 4.0, with checks from Impeccable. Found through @agenticbypunit"
added: 2026-12-27
builds_with: paint, design-dna
---

Generic screens fail in the same ways: everything glows, everything is bold, every label has an emoji. The fix is not more effects. Make the page quiet, then give it one bright thing that only this product could have.

## Recipe

1. Take a screenshot and list every sign from the table, with where it is.
2. Write one plain sentence: what is this product, and who is it for? Then name the world it belongs to, like a workshop, a kitchen or a night train. Colours and pictures come from that world.
3. Fix one thing at a time across the whole screen, in this order: spacing, colour, icons, words, type, layout, details, pictures, motion.
4. Choose the one bright element: a real product picture, a drawn object or one good chart. Everything around it stays calm.
5. Look at it on a phone width too. Then ask: could this page belong to another company? If yes, step 4 is not done.

## Values

| Sign | Do this instead | From |
|---|---|---|
| Purple to blue gradient, coloured glow, blurry blobs | One neutral surface, one accent used once or twice | written |
| Gradient text | One solid colour. Use size to make it important | written |
| Headings at weight 800 | 400 to 500, and bigger | written |
| EMOJI AND WIDE CAPITALS on labels | Normal sentence, one line-icon set or none | written |
| Random gaps like 13px | Only 4, 8, 12, 16, 24, 32, 48, 64, 96 | written |
| Every box the same size, icon + title + text | Different sizes, one leads | written |
| "Supercharge your workflow" | What it does, for whom | written |
| "Trusted by 10,000+" with no proof | Remove it, or show the real number | written |
| Three buttons in the hero | One main, one quiet | written |
| Pill badge above the headline | Delete it | written |
| Things bouncing and floating | One short fade and rise, 6 to 12 px | written |

## Code

```css
/* a warm paper start. Swap the accent for the real brand colour. */
:root{ --page:#f7f4ee; --card:#fdfbf7; --text:#1f1b16; --soft:#5e554a; --accent:#c8501e; --line:color-mix(in srgb,var(--text) 8%,transparent) }
h1{ font-weight:500; font-size:clamp(36px,6vw,64px); line-height:1.05; letter-spacing:-.02em; text-wrap:balance }
.card{ background:var(--card); border:1px solid var(--line); border-radius:14px; padding:24px }
```

## Watch out

- Keep the features, the facts and the order of the sections. This changes the look, not the product.
- A real brand colour stays, even if it is purple.
- Warm paper with a serif headline is becoming a cliche too. Take the look from the product, not from this example.
- Text needs a contrast of at least 4.5 to 1. Quiet does not mean hard to read.
