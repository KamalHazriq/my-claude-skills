---
title: Phone safe box for vertical video
use_when: Placing any word, caption, logo or card in a 9:16 reel, TikTok or Short, or checking one before it is posted
say: Check that no text is hidden by the TikTok buttons
get: Text and faces kept inside the part of the screen people see
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/reels-shared
author: "@ryansimmpson"
added: 2026-12-27
builds_with: video-edit, remotion-captions
---

A phone does not show the whole 1080 x 1920 file. The app crops the sides and draws its own header, buttons and caption on top. Text that looks fine in the editor ends up cut off or under the like button. Keep everything with meaning inside one box.

## Recipe

1. Render at 1080 x 1920. Let footage, backgrounds and glows fill the whole frame.
2. Keep every word, number, logo, face, card edge, arrow and call to action inside the safe box.
3. In the lower part, stay left of the app's buttons. A centred line down there can be 700 px wide at most.
4. Before the slow render, draw the box over 6 to 8 still frames and look at every one.

## Values

| What | Value (px in a 1080 x 1920 frame) | From |
|---|---|---|
| Safe box | x 100 to 980, y 270 to 1590 | written |
| Below y 1150 | stay left of x 890 | written |
| Sides the phone cuts off | 52 px each | written |
| App header covers | y 0 to 242 | written |
| Like, comment, share buttons | x 920 to 990, y 1195 to 1835 | written |
| Name and caption start | y 1610 | written |

The source measured these from an iPhone screenshot of Instagram. TikTok and Shorts are close but not the same.

## Code

```css
.safe     { position:absolute; left:100px; top:270px;  width:880px; height:1320px }
.safe-low { position:absolute; left:100px; top:1150px; width:790px; height:440px }
```

Draw the box on a frame to check it:

```bash
ffmpeg -ss 3 -i reel.mp4 -frames:v 1 -update 1 -vf "drawbox=100:270:880:1320:lime:4,drawbox=890:1150:90:440:red:4" check.png
```

## Watch out

- A headline at y 170 sits under the header. Start the top block at y 280.
- Three cards in a row, edge to edge, get clipped. Keep the row 880 px wide or less.
- A handle or watermark in a bottom corner is always covered. Put it at the top of the box or leave it out.
