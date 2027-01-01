---
title: Motion that feels designed
use_when: Animating several things at once in a page or video, or an animation looks generic, floaty or like a template
say: These animations look like a template. Fix them
get: Short, varied movement with a clear order
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/motion-toolkit
author: "@ryansimmpson, building on motion-kit by Hugh Phan"
added: 2026-12-27
builds_with: motion-design, gsap-core, gsap-timeline, video-motion-craft
---

AI-made animation gives itself away through its defaults: everything fades up on the same curve, over half a second, in an even stagger. Designed motion picks the curve by what the thing is doing, takes its length from how far it travels, and lets one thing lead while the rest react unevenly.

## Recipe

1. Decide what each move is before choosing a curve: arriving, leaving, changing state, or travelling. Most supporting text should just appear.
2. Take the duration from distance and weight. A small chip moves fast and a big panel takes its time.
3. Pick one leader. The others answer it at uneven gaps, never an even stagger.
4. Give x, y, scale and rotation different curves, so paths bend a little.
5. Make exits about two thirds as long as entrances, speeding up as they go.
6. Overshoot only where it is physical: something thrown, dropped or pressed. One visible bounce per scene.
7. Once a title lands, keep it completely still. No breathing or floating loops.
8. Use blur only on things that are really moving fast.

## Values

| Move | Curve | From |
|---|---|---|
| Arrive from outside | cubic-bezier(.1, .75, .15, 1) | written |
| Big object or camera | cubic-bezier(.75, 0, .18, 1) | written |
| State change | cubic-bezier(.85, 0, .15, 1) | written |
| Text out of a mask | cubic-bezier(.22, 1, .36, 1) | written |
| Leave | cubic-bezier(.55, 0, .9, .35) | written |

| What | Value | From |
|---|---|---|
| Light chip, 40 px | about .2 s | written |
| Heavy panel, 1560 px | about 1.2 s | written |
| Reaction gaps after the leader | 0, 4, 9, 15, 22, 30 frames at 60 fps | written |
| Overshoot | 3 to 5% is felt, 8 to 12% is seen, 20% is a cartoon | written |
| Pause before a payoff | .3 to .75 s | written |

## Code

```js
const gaps = [0, 67, 150, 250, 367, 500];                         // ms, uneven on purpose
const ms = (px, weight = 1) => Math.min(1200, 160 + 26 * Math.sqrt(px) * weight);   // filled in to fit the two examples
items.forEach((el, i) => el.animate(
  [{ transform:`translateY(${dist[i]}px)` }, { transform:"none" }],
  { duration: ms(dist[i]), delay: gaps[i], easing:"cubic-bezier(.1,.75,.15,1)", fill:"both" }));
```

## Watch out

- These lengths suit videos and big reveals. For buttons and menus people use all day, stay under about 200 ms (filled in).
- Never overshoot opacity or blur, only movement and scale.
- With motion turned off, show everything in place, or use a short fade.
