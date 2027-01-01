---
title: A reel library Claude can search
use_when: The user makes reels often and loses time looking for clips, music or a first line, or wants Claude to pick them
say: Save this hook and this song to my reel library
get: Your clips, songs and first lines in one list Claude can search
source: https://www.instagram.com/p/DegOQG6Tydw/
author: "@aidendjohnston"
added: 2026-12-27
builds_with: reel-script, video-edit
---

Claude can only choose from what it can find. So he keeps three things in plain files: hooks that worked, music sorted by feeling, and clips with names that say what is in them. Everything new lands in one inbox folder, and Claude names it and puts it away.

## Recipe

1. **Hooks.** Keep `hooks.md`. Save each hook twice: the real sentence, and the pattern with blanks, like "Here's exactly how I [result]. I [method]."
2. For a new video, let Claude pick the three hooks that fit best, and compare them with the user's own best videos.
3. **Music.** Keep `music-library.md`, grouped by feeling. One line per track: name, feeling, what it is good for, where it came from.
4. **Clips.** Drop everything into `inbox/`. Claude looks at each file, renames it `date_type_what.mov`, and files it with the rule in the table.
5. Missing a picture? Claude can screenshot a public page. Put the credit on screen when the licence asks for it.
6. Edit with hard cuts, now and then a zoom, and something new on screen every 3 seconds.
7. End by asking for one thing only.

## Values

| What | Value | From |
|---|---|---|
| His hook list | 255 hooks | said |
| Feelings for music | hype, uplifting, emotional, tense, cool | seen on screen |
| File name | `2026-07-29_broll_deadlift.mov` | seen on screen |
| Talking to the camera | goes to `talking-head/` | seen on screen |
| Can be used again in another reel | goes to `b-roll/<topic>/` | seen on screen |
| Only useful for this reel | goes to `reel-source/<reel>/` | seen on screen |
| Something changes | every 3 s (his own Reel: 2.0 s on average) | said, measured |

## Watch out

- He downloads trending songs and film clips. Having the file is not permission to use it. For a business, use the app's own music library or licensed tracks.
- Copy, do not move, until the user has seen the new names once. Never rename the only copy.
- Write down where every track and picture came from on the day it is saved. It is very hard to find out later.
