---
title: Giant words behind the head
use_when: A talking clip needs a bold headline, a hook with depth, or text that sits behind the person instead of on top
say: Put huge words behind my head in the first 3 seconds
get: A bold title that sits behind you and gives depth
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/giant-text-behind-head
author: "@ryansimmpson"
added: 2026-12-27
builds_with: video-edit, remotion-markup
---

One to three huge words fill the frame edge to edge, and the speaker's head covers the lower middle of them. The overlap makes flat text look like it is standing in the room.

## Recipe

1. Stack three layers: the footage, the words, then a cut-out of the speaker on top.
2. Set one line twice, or two lines, about 14 px apart. Add a small line above it with the lead-in words.
3. Bring rows in from opposite sides, landing on the frame the word is said.
4. Push in slowly on the footage and the cut-out together. If only one moves, a ghost edge shows round the head.
5. Change scene about every 2 s. Take turns between the speaker and a full-screen graphic.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Words per row | 1 to 3 | written |
| Row height | about 290 to 330 px, from x 113 to 968 | written |
| First row starts | y 311 to 605 | written |
| Entrance | 130 px from each side, 0.85 s, slowing down | written |
| Slow push | 1.00 to 1.05 per shot | written |
| Small line above | about 70 px capitals | written |
| Colour | white, with one cyan or red accent | written |

A softer version from the same author uses one italic serif word in a chrome gradient, 320 px, four to eight letters, with a 40 px plain lead-in.

## Code

The original cuts people out with Apple Vision, which only runs on a Mac. On Windows, something like this makes the same layer (filled in, try it on 2 seconds first):

```bash
mkdir in out && ffmpeg -i clip.mp4 -vf fps=30 in/%05d.png
uvx --from "rembg[cli,cpu]" rembg p -m birefnet-portrait in out
ffmpeg -framerate 30 -i out/%05d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 20 person.webm
```

In Remotion, put `person.webm` above the text with `<OffthreadVideo transparent />`. The first run downloads a model, so ask before starting it.

## Watch out

- Use a tall, narrow typeface. Stretching a normal font makes the crossbars fat and it looks wrong.
- With three letters, the middle one hides behind the head.
- Leave wall above the head when filming. A hat or a close-up leaves no room.
- Look at one frame on each side of every jump cut. A cut-out that is one frame late flashes there.
