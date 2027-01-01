---
title: One object carries the cut
use_when: Scene changes in a reel, promo or motion graphic feel like slides, or a video needs to flow with no hard cuts
say: Join these scenes with no hard cuts
get: One object that turns into the next scene
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/glass-ui-graphics
author: "@ryansimmpson"
added: 2026-12-27
builds_with: gsap-timeline, remotion-markup, video-motion-craft
---

The camera pushes into one small thing in the old scene, and that thing becomes the main object of the next scene. A white check button grows into a clock. A logo tile opens into an app screen. The eye never loses its place, so the cut disappears.

## Recipe

1. End each scene with one small object that looks like the next scene's main object: same shape, same colour.
2. Push into it. Scale the old scene up around that object and slide the object to the spot where the next one will sit.
3. Blur the old scene as it speeds up. Let the new scene dissolve in over the last frames while the old one is still moving.
4. Grow the new object out of the blur and let it settle slowly.
5. Move the same way on both sides, always inward. Pulling back after a push reads as a bounce.
6. Take turns with a quieter change, such as a plain soft push or a sideways swipe, so it does not become a trick.

## Values

| What | Value | From |
|---|---|---|
| Old scene pushes out | .42 s, ease power2.in, about 3x scale, 28 px blur | written |
| Dissolve | 8 frames | written |
| New object arrives | from .62 scale and 24 px blur, .9 s, power3.out | written |
| Scene length | 2 to 5 s, one sentence each | written |
| Scenes in 18 s | 4 to 6 | written |
| Whoosh | loudest point on the change | written |

## Code

```js
const d = .42, dx = to.x - from.x, dy = to.y - from.y;
gsap.set("#a", { transformOrigin: `${from.x}px ${from.y}px` });
tl.to("#a", { scale:3, x:dx, y:dy, filter:"blur(28px)", duration:d + .27, ease:"power2.in" }, t - d)
  .fromTo("#b", { opacity:0 }, { opacity:1, duration:.27, ease:"none" }, t)
  .fromTo("#b .object", { scale:.62, filter:"blur(24px)" }, { scale:1, filter:"blur(0px)", duration:.9, ease:"power3.out" }, t);
```

## Watch out

- Never ease a blur with an overshoot. A negative blur is invalid, so the element stays blurry.
- Put scene changes on exact frame edges, or the video flickers at the change.
- Under 2 s a scene feels restless, even with a smooth change.
- For people who turn motion off on a website, use a plain fade.
