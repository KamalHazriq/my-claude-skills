---
title: Head breaks out of the window
use_when: A reel needs graphics and a talking person at once, split-screen style, without looking like a plain split
say: Put graphics on top and me below, with my head over the edge
get: A split screen where your head rises out of the window
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/black-stage-pop-out
author: "@ryansimmpson"
added: 2026-12-27
builds_with: video-edit, remotion-markup
---

Graphics play on a stage at the top. The speaker talks in a rounded window at the bottom, and their head rises over the window's top edge onto the stage. That small overlap joins the two halves into one picture. For a strong line, the window opens to the full frame and closes again.

## Recipe

1. Put the footage in a rounded window that runs off the bottom of the frame.
2. Lay a cut-out of the speaker over the same footage, in the same position, clipped only by the frame and not the window. The head now sticks out of the top.
3. Use the space above for one graphic per sentence. Land each part on the word it pictures.
4. For a claim, a turn or a feeling, open the window to full frame in half a second and hold 3 to 6 s. About three times in 50 s.
5. Hide each jump cut inside a small eased push, or inside the window opening.
6. Put one or two caption words just above the head, never on the face.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Window | x 71 to 1009, top at y 1328, runs off the bottom | written |
| Graphics area | x 100 to 980, y 440 to 1230 | written |
| Open or close | .5 s, one eased move | written |
| Full-frame hold | 3 to 6 s, creeping in 5% | written |
| New picture | every 2 to 4 s | written |
| Captions | 58 px, one or two words, hard swap | written |
| Stage | near-black with a faint texture, never flat black | written |

Same trick, two other looks from this author: warm white paper (#F2F1ED) with the band from y 1092, and a clean white board with a light grid on the top half.

## Code

```css
.window{ overflow:hidden; border-radius:48px 48px 0 0 }        /* footage inside */
.person{ position:absolute; bottom:0; clip-path:inset(0 0 0 0) } /* transparent video, same box as the footage */
```

For making the cut-out on Windows, see the card `words-behind-head`.

## Watch out

- The overlap is the whole effect, so the cut-out has to be clean. A chair back or a wall edge caught in it looks broken.
- A graphic that rises from below passes behind the caption. Bring it in from above or the side.
- Film with some distance to the wall and space above the head.
