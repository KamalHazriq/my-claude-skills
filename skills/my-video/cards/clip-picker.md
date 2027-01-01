---
title: Clip picker page
use_when: Many clips or photos and only the user knows which to keep, as in a vlog, trip or event, or they say "let me choose" or don't like the clips that were used
say: Make a page so I can choose my clips
get: A page with every clip, where you tap what to keep or cut
source: own chats on this computer, July to December 2026
author: own notes
added: 2026-12-28
---

Describing clips in chat is slow for both sides. A page with every clip lets the user tap what to cut, choose the best part, and paste one short list back.

## Recipe

1. Run the tool that sits next to this card. It needs FFmpeg and only reads the folder:

```bash
python ~/.claude/skills/my-video/tools/clip_picker.py "FOLDER" --out picker.html --title "Trip, day 1"
```

2. Send `picker.html`. It works offline and on a phone, and remembers the choices.
3. The user taps, then copies the list: `Cut: 3 (IMG_01), 7 (IMG_05)` and `Use only part: 12 (IMG_09) from 4 s to 9.5 s`.
4. Find each file in `picker-list.txt` by its number. The times are seconds in the original clip.
5. Follow the list exactly. If a cut leaves a hole in the story, say so and offer another clip.

## Values

| What | Value | From |
|---|---|---|
| Preview | 384 px, 12 pictures a second, with sound, first 90 seconds | measured, own project |
| Largest page | 18 MB, then it splits into more pages | measured, own project |
| Tap targets | at least 44 px | filled in |

## Watch out

- One page per day or scene, not 300 clips at once.
- Clips longer than 90 seconds show only the start. Use `--seconds 300` for those.
- HEIC photos are skipped. Turn them into JPG first.
- For the user's own trips, their vlog skill says who and what to leave out. Do that before making the page.
