---
title: Edit DNA, your style in one file
use_when: The user shows a reel they love and wants theirs like it, or keeps repeating the same editing notes, or wants every video to match
say: Study this reel and save its style for my videos
get: One file with the cuts, text and sound rules of the style you love
source: https://www.instagram.com/p/DgXo3X7DfxM/
author: "@madiyarbegenov"
added: 2026-12-27
builds_with: watch, video-edit, video-editing-skill
---

Measure a reel instead of describing it. The numbers go in one file, `edit-dna.md`, and every note the user gives after that goes in the same file. A new edit then starts in their style and not from zero. The creator's own file has 183 notes.

## Recipe

1. Ask for one to three reels they love, and get the files with `watch` or the skill converter.
2. Measure each one: cuts, zooms, captions, sound effects, music, colour. Use the code for cuts, zooms and loudness, and look at still frames for the rest.
3. Write the result to `edit-dna.md` in the video project, one short line each, with the number and where it came from.
4. Read that file before every edit. If a new request goes against it, the new request wins.
5. When the user says "smaller", "too fast" or "not that sound", fix it and add the note, with the date.
6. When two notes disagree, keep the newer one and delete the other.

## Values

| Line in the file | Example, from one real Reel of 68 s | From |
|---|---|---|
| Pace | a change every 2.0 s on average, longest 5.6 s | measured |
| Zooms | two, at 120% and 112%, no easing | measured |
| Captions | 3 words, white capitals, black edge, 75% down | seen on screen |
| Labels | black box, white bold text, tilted 3 degrees, left and right in turn, on for 1.2 to 2.0 s | measured |
| Music | about 8 dB under the voice | written |
| Notes | one line per note, newest last | written |

## Code

```bash
# every cut, in seconds
ffmpeg -i reel.mp4 -vf "select='gt(scene,0.08)',metadata=print:file=-" -an -f null - 2>/dev/null | grep -o "pts_time:[0-9.]*"
# loudness
ffmpeg -hide_banner -i reel.mp4 -af ebur128 -f null - 2>&1 | tail -12
```

```python
# how big is a zoom: compare a frame before and after.  uv run --with opencv-python-headless --with numpy python zoom.py a.png b.png
import cv2, numpy as np, sys
a, b = (cv2.imread(p, 0) for p in sys.argv[1:3]); o = cv2.ORB_create(4000)
(ka, da), (kb, db) = o.detectAndCompute(a, None), o.detectAndCompute(b, None)
m = sorted(cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, db), key=lambda x: x.distance)[:500]
M, _ = cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in m]), np.float32([kb[x.trainIdx].pt for x in m]))
print("zoom", round(float(np.hypot(M[0, 0], M[1, 0])), 3))
```

## Watch out

- Copy the timing and the rules, never the footage, the words or the logo.
- The cut finder also counts pop-ups and flashes. Look at the frames before writing the number down.
- `penang-vlog-style` and `vietnam-vlog-style` already do this job for travel vlogs. Use those there.
