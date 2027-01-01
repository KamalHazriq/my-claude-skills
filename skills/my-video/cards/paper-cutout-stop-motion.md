---
title: Paper cut-outs in stop motion
use_when: A faceless explainer, travel intro or story should feel handmade: paper collage, stickers, torn edges, scrapbook
say: Turn my trip photos into paper cut-outs
get: Photo stickers that move like stop motion
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/paper-cutout-explainer
author: "@ryansimmpson"
added: 2026-12-27
builds_with: motion-design-edit, remotion-markup, video-director
---

Photos become stickers with a cream scissor border. They sway, but their position only updates every third frame, which is what makes the eye read it as handmade. The camera stays perfectly smooth, so it looks deliberate and not laggy.

## Recipe

1. Cut each object out on its own. Give it a slightly wobbly cream border and a soft contact shadow.
2. Give every piece its own small sway. Calculate it from the time rounded down to every third frame.
3. Bring pieces in from below with a small turn, and let them pass the target slightly before settling.
4. Keep camera moves on every frame, with motion blur. Only the pieces are held.
5. Change scenes by wiping a torn sheet of paper across the frame.
6. For each line, cut out one real thing from what is being said.

## Values

| What | Value | From |
|---|---|---|
| Held frames | update every 3 frames at 30 fps, so 10 a second | written |
| Sway | about .5 degrees, one cycle every 2 s, each piece offset | written, from its code |
| Landing | from 520 px below, turned 14 degrees, .62 s, small overshoot | written, from its code |
| Border | cream #f1ece2, slightly uneven | written |
| Colours | near-black, cream, sky blue, mustard, one orange #ff6a1f | written |
| Type | a script line over one big mono word | written |
| Length | about 24 s, 40 to 55 words | written |

## Code

```js
const FPS = 30, hold = (t, n = 3) => Math.floor(t * FPS / n) * n / FPS;
const sway = (t, i) => .5 * Math.sin(2 * Math.PI * .5 * hold(t) + i * 1.7);        // degrees
const back = p => 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2;                      // overshoot
piece.style.transform = `translateY(${520 * (1 - back(p))}px) rotate(${14 * (1 - back(p)) + sway(t, i)}deg)`;
```

A quick border for any transparent PNG: stack a few `drop-shadow(3px 0 0 #f1ece2)` filters, one in each direction.

## Watch out

- Holding the camera too makes the whole video look like it is stuttering.
- Drive everything from the video's time and never from `Math.random()` or a timer, or the render will not match the preview.
- Leave short pauses in the voice where a big move has to finish.
- Use your own photos, or free ones you are allowed to edit.
