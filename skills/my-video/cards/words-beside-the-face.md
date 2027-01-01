---
title: Key words on both sides of the face
use_when: Editing a wide YouTube video, course or hook intro where the speaker is centred and only the key phrase should show
say: Show only the key words on both sides of my face
get: Big key words left and right of you, with no subtitles
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/youtube-split-captions
author: "@ryansimmpson"
added: 2026-12-27
builds_with: video-edit-longform, remotion-captions
---

No running subtitles. Only the phrase that matters appears, split into two groups left and right of the face at eye level, each word on the frame it is said. It reads like a course from a studio instead of a clip with captions.

## Recipe

1. Centre the speaker on the face, eyes on the upper third.
2. Pick one phrase every few seconds. Split it in two at a natural break.
3. Set a small italic lead line and one heavy key word in each group. Left group ends before the face, right group starts after it.
4. Land each word when it is said, out of a short blur. The whole group leaves together.
5. When a number is said, count it up from 0 in the same place.
6. For a hook intro, slide the speaker to one side instead and put the words in the empty column. One word per block sits in a white bar tilted 2 degrees.
7. On every jump cut, punch in or out by about 14%, taking turns. Nothing else moves on the cut.

## Values

| What | Value (1920 x 1080) | From |
|---|---|---|
| Lead line | 46 px italic, weight 500 | written |
| Key word | up to 104 px, weight 800 | written |
| Gap to the face | about 60 px each side | written |
| Word arrives | .12 s, 8 px blur, 10 px rise | written |
| Group leaves | .2 s fade | written |
| Number counts up | .55 s | written |
| Framing | 1.18x wide, 1.34x tight, no drift | written |
| How often | intro: something new every 2 to 4 s. Body: one group every 10 to 15 s | written |
| Colour | white, one orange item on screen at a time | written |

## Code

```css
.group.left { right: calc(50% + var(--face)/2 + 60px); text-align:left }
.group.right{ left:  calc(50% + var(--face)/2 + 60px); text-align:left }
.bar{ background:#fff; color:#111; rotate:-2deg; border-radius:.2em; padding:0 .18em }
```

## Watch out

- Never on the face or chest, and none while a screen recording fills the frame.
- A long key word shrinks until it looks like the lead line. Pick a shorter word.
- A white bar with two words looks half empty until the second is said. Use one.
- Upload an .srt with the video, since most of the speech is not on screen.
