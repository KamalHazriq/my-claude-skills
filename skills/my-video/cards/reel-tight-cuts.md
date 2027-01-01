---
title: Cut pauses, ums and retakes
use_when: A raw talking clip for a reel is slow or full of restarts and must become short and tight before anything else is added
say: Cut the pauses and ums from talk.mp4
get: The same talk, much shorter, with only the good words left
source: https://www.instagram.com/p/DegOQG6Tydw/
author: "@aidendjohnston and @madiyarbegenov"
added: 2026-12-27
builds_with: video-editing-skill
---

Get the time of every single word, then keep only the words. Both creators do this first, before captions, zooms or music. One of them turned 3:04 of raw talking into 0:48.

## Recipe

1. Run `video-editing-skill` with `"style": "tight"`. It removes ums and retakes, listens for the real end of each word, and shows a plan to approve.
2. When a line is said several times, keep the last take. Compare it with the one before, and keep the better one if the last is worse.
3. For a reel, go one step tighter than that skill does: run the code below on its result, with a fresh transcript.
4. Listen once with eyes closed. If you hear a breath cut in half, raise `TAIL`.
5. Then add punch zooms on the cuts, then captions, then sound.

## Values

| What | Value | From |
|---|---|---|
| Pause that gets cut | anything over .10 s | said |
| Example | a 3.264 s silence became .121 s | seen on screen |
| Left between two pieces | .15 s | written |
| `video-editing-skill`, tight | cuts over .30 s, leaves .22 to .25 s | written |
| Smallest saving worth a cut | .10 s | filled in |

## Code

```python
# cut.py talk.mp4 transcript.json out.mp4   (transcript.json from video-editing-skill's transcribe.py)
import json, subprocess, sys
src, words, out = sys.argv[1:4]
FPS, LEAD, TAIL, MIN = 30, .05, .10, .10   # leaves 0.15 s between pieces, skips cuts that save under 0.10 s
keep = []
for w in json.load(open(words, encoding="utf-8"))["words"]:
    s, e = max(0, w["start"] - LEAD), w["end"] + TAIL
    if keep and s - keep[-1][1] < MIN: keep[-1][1] = e
    else: keep.append([s, e])
f = ""
for i, (s, e) in enumerate(keep):
    a, b = round(s * FPS), round(e * FPS)  # whole frames, so the sound never drifts
    f += (f"[0:v]fps={FPS},trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}];"
          f"[0:a]atrim={a/FPS}:{b/FPS},asetpts=PTS-STARTPTS,afade=d=0.008[a{i}];")
f += "".join(f"[v{i}][a{i}]" for i in range(len(keep))) + f"concat=n={len(keep)}:v=1:a=1[v][a]"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-filter_complex", f, "-map", "[v]", "-map", "[a]",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
```

Tested on a clip with two long pauses: 18.7 s became 15.4 s, no word was lost, and sound and picture stayed the same length.

## Watch out

- Without a smallest saving, it makes cuts that win one or two frames. The picture jumps and nothing gets shorter.
- This tempo is for reels. In a vlog or a lesson it feels breathless, so stay with the `youtube` style there.
- Never let it cut a pause that is there on purpose, before a punchline or a reveal.
- Works on the original clip. Write to a new file and keep the raw one.
