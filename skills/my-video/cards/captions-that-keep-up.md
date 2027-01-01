---
title: Three-word captions, on time
use_when: Adding captions to a reel or short that must match the voice exactly, stay readable without sound, and spell names right
say: Add captions to talk.mp4, three words at a time
get: Captions that match the voice and never hang on the screen
source: https://www.instagram.com/p/DegOQG6Tydw/
author: "@aidendjohnston and @madiyarbegenov"
added: 2026-12-27
builds_with: video-editing-skill, remotion-captions
---

Good captions are mostly timing. Three words at a time, each group gone just before the next one arrives, and nothing left hanging over a silence. This is the plain, strong look: white capitals with a black edge.

## Recipe

1. Get the time of every word. `transcribe.py` in `video-editing-skill` writes them to `transcript.json`.
2. Group up to three words. Start a new group after a comma, a full stop or a pause.
3. End each group .02 s before the next one starts, so two never overlap.
4. In a silence, let the last group go after 2 seconds at most.
5. Keep a list of names it mishears and fix them before burning in. He had "so net" for Sonnet and "super base" for Supabase.
6. Place them on the chest, never on the face. Two lines at most.
7. For a stronger version, make one key word per group bold or coloured.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Words per group | 3 at most | seen on screen |
| Gap before the next group | .02 s | seen on screen |
| Longest hold in a silence | 2.0 s | seen on screen |
| Fade | in 60 ms, out 40 ms | seen on screen |
| Position | about 75% down | measured |
| Lines | 2 at most | written |
| Size and edge | 72, black edge 6 | filled in |

## Code

```python
# captions.py transcript.json captions.ass   then: ffmpeg -i cut.mp4 -vf ass=captions.ass -c:a copy out.mp4
import json, sys
MAX_WORDS, GAP, MAX_HOLD = 3, .02, 2.0
FIX = {"so net": "Sonnet", "super base": "Supabase"}          # names it always mishears
cues = []
for w in json.load(open(sys.argv[1], encoding="utf-8"))["words"]:
    c = cues[-1] if cues else None
    if c and len(c["w"]) < MAX_WORDS and w["start"] - c["e"] < .5 and c["w"][-1][-1] not in ".,?!":
        c["w"].append(w["w"]); c["e"] = w["end"]
    else: cues.append({"s": w["start"], "e": w["end"], "w": [w["w"]]})
t = lambda x: f"{int(x//3600)}:{int(x//60%60):02}:{x%60:05.2f}"
with open(sys.argv[2], "w", encoding="utf-8") as f:
    f.write("[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,"
            "OutlineColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginV\nStyle: C,Montserrat,72,&HFFFFFF,&H000000,-1,1,6,0,2,450\n"
            "[Events]\nFormat: Start,End,Style,Text\n")
    for i, c in enumerate(cues):
        end = c["e"] + MAX_HOLD
        if i + 1 < len(cues): end = min(end, cues[i + 1]["s"] - GAP)
        text = " ".join(c["w"])
        for bad, good in FIX.items(): text = text.replace(bad, good)
        f.write(f"Dialogue: {t(c['s'])},{t(end)},C,{{\\fad(60,40)}}{text.strip('.,').upper()}\n")
```

Tested on a part of his own Reel: it gave the same words at the same moment as his captions.

## Watch out

- Make captions from the finished cut, not the raw clip. Cutting afterwards moves every word.
- A wrong name that is split over two groups is not caught by the list. Read the captions once before posting.
- If Montserrat is not installed, another font is used without warning.
