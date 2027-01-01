---
title: Hero word shrinks into its line
use_when: A faceless promo or explainer where the narration is the headline, and one word per sentence should hit hard
say: Make the big word shrink into its sentence
get: One huge word that lands in its place in the line
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/product-launch-promo
author: "@ryansimmpson"
added: 2026-12-27
builds_with: gsap-timeline, gsap-plugins, remotion-markup
---

The spoken sentence builds word by word as a headline. When the important word is said, it appears huge in the accent colour while the rest dims. It holds for half a second, then shrinks into its own slot in the sentence and keeps its colour. One sentence gives you both a shout and a readable line.

## Recipe

1. Lay out the full sentence first, with every word in its final place and hidden.
2. Reveal each word as it is spoken: a small rise out of a blur, grey first, then full ink.
3. On the hero word, measure its slot. Start the word at the centre of the headline, about 2.5 times larger, and dim the other words.
4. Hold it about half a second, then move and scale it into the slot. Bring the other words back to full ink.
5. Put one product card under the headline that does what the sentence says: a list that ticks, a number that rolls, a button that gets pressed.
6. When the topic turns, switch the background between light and dark. That marks a new part without a hard cut.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Headline | Inter 700, 80 px, tracking -0.028em, 1 to 3 lines | written |
| Word arrives | up 16 px, out of 8 px blur | written |
| Hero word | about 200 px, weight 800, tracking -0.045em | written |
| Hold | about .5 s | written |
| How often | every 2 to 4 s, one per sentence at most | written |
| Accent | #F26B1D, and only once on screen | written |
| Light, dark background | #F8F4F2, and #2C2C2E falling to #161618 | written |
| Pace | 3.0 to 3.4 words a second, 45 to 60 s | written |
| Move into the slot | .45 s, cubic-bezier(.75, 0, .18, 1) | filled in |

## Code

```js
const s = slot.getBoundingClientRect(), h = headline.getBoundingClientRect(), k = 2.5;
const from = `translate(${h.x + h.width/2 - s.x - s.width/2}px, ${h.y + h.height/2 - s.y - s.height/2}px) scale(${k})`;
slot.animate([{ transform: from }, { transform: "none" }], { duration:450, easing:"cubic-bezier(.75,0,.18,1)", fill:"both" });
```

## Watch out

- Animate `transform` only. Changing the font size makes the line reflow and the other words jump.
- If a card below also uses the accent colour, the hero word stops standing out.
- On a website, keep this for one headline per page. In a video, one per sentence.
- With motion turned off, show the finished sentence with the word coloured.
