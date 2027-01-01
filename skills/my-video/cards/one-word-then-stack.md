---
title: One word at a time, then a tight stack
use_when: Captions for a talking reel should feel clean and premium, with only text, no icons, boxes or colour
say: Add clean one word captions to my talking clip
get: One word at a time, then a small stack for the line that matters
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/stacked-word-captions
author: "@ryansimmpson"
added: 2026-12-27
builds_with: remotion-captions, video-edit
---

Every spoken word appears alone above the head, swapped hard on the voice. Once in a shot the words stop swapping and pile up instead: big lines slide in one by one and squeeze until they touch. The switch from fast swaps to one slow pile is what makes the line land.

## Recipe

1. Get a start time for every word. Show one word at a time, plain bold white, no fade and no movement.
2. Pick the claim, the list or the turn in the shot. That part becomes a stack. One stack per shot at most, in about half the shots.
3. Slide each stack line up on its own word, and keep closing the line spacing until the lines overlap.
4. Give each later line a soft shadow on the line before it, so they stay readable while touching.
5. Keep the whole frame zooming slowly the entire time, words included. Give each shot a different zoom.
6. One word in the video, the one that carries the point, gets a bigger size.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Font | Inter Bold, tracking about -0.004em | written |
| Single word, stack line, hero word | 100, 120, 155 px | written |
| Position | just above the head, never on the face or chest | written |
| Stack line enters | from 280 px below, 2 s, fades in over 7 frames | written |
| Curve | cubic-bezier(.08, .85, .25, 1) | written |
| Final line spacing | .60em centred, .52em for two lines behind the head | written |
| Zoom | about 1% a second, or a push from 1.00 to 1.15 | written |
| Letter colour | white, falling to rgb(153,155,158) at the baseline | written |
| Sound | voice only, -14 LUFS | written |

## Code

```css
.line{ line-height:.6; transition:transform 2s cubic-bezier(.08,.85,.25,1), opacity .23s;
       background:linear-gradient(#fff 35%,#999b9e 82%); background-clip:text; color:transparent;
       filter:drop-shadow(0 -6px 10px #0008) }
.line.wait{ transform:translateY(280px); opacity:0 }
```

## Watch out

- Lines at .60em run into each other when the words are small. .67em fixes it.
- Word times often start early or stretch over a pause. Move a word later, never earlier.
- It stops being this style once you add a second font, a highlight colour or an emoji.
