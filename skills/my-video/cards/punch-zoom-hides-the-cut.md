---
title: Punch zoom hides the jump cut
use_when: A talking clip has jump cuts that look like mistakes, or one camera should feel like two, or a line needs extra weight
say: Hide the jump cuts in my talking clip
get: Small zooms on each cut, so it feels like two cameras
source: https://www.instagram.com/p/DgXo3X7DfxM/
author: "@madiyarbegenov, with zooms measured from @aidendjohnston"
added: 2026-12-27
builds_with: video-editing-skill, remotion-markup
---

When a pause is cut out, the head jumps. Change the size of the picture on the same frame and the jump reads as a second camera. There are two strengths: a small one that hides cuts, and a big one that says "listen to this".

## Recipe

1. Cut first, zoom after. The zoom has to land exactly on a cut.
2. To hide cuts: take turns between 100% and 105%, on every other cut.
3. To stress a line: jump to 112 to 120% in a single frame, hold it for that one sentence, then cut back.
4. Zoom towards the eyes, not the middle of the frame, so the face stays where people are looking.
5. Leave one size alone for up to 5 seconds. If the camera angle really changes at a cut, no zoom is needed.
6. Add captions and labels after the zoom, or they will grow and shrink with it.

## Values

| What | Value | From |
|---|---|---|
| Hiding cuts | 100% and 105%, every other cut | written |
| Snap | .15 s | written |
| Hold | about 5 s | written |
| Stressing a line | 120% for 2.0 s, and 112% for 2.8 s | measured |
| Speed of the big one | one frame, no easing | measured |
| Zoom centre | 50% across, 31% down (120%) and 21% down (112%) | measured |
| How often for the big one | twice in 68 s | measured |
| Wide YouTube video | about 14%, see the card on key words beside the face | written |

## Code

```bash
# one piece at 112%, centred on the eyes, vertical video. Tested.
ffmpeg -i piece.mp4 -vf "crop=iw/1.12:ih/1.12:(iw-ow)*0.5:(ih-oh)*0.31,scale=1080:1920" -c:a copy zoomed.mp4
```

```css
.shot{ transform-origin:50% 31%; transition:scale .15s ease-out }   /* no transition for the big one */
.shot.in{ scale:1.05 }
```

## Watch out

- `video-editing-skill` already does this with `"punch_in": 1.05`. Its own setting is 110%, or 115% in the tight style.
- Above 120% a 1080p clip goes soft. Film in 4K if you want more.
- A zoom on every cut at 112% or more feels nervous. Keep the big one rare.
