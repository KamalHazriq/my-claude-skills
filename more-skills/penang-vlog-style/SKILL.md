---
name: penang-vlog-style
description: Recreate the user's finished Penang trip vlog style (landscape 16:9, neutral colour, one bold white + yellow text style, cuts on the beat, yellow speech subtitles, 16 photo collage ending) for another trip video. Use when the user says "Penang style", "same style as Penang", "like my Penang vlog", or runs /penang-vlog-style. Not the Vietnam style, which is vertical, playful and uses different titles.
---
# Penang vlog style

> This is the public copy. The friends' photos, names and original trip files are left out. On the user's own PC, the full version in `~/.claude/skills` has them, so use that one there.

A friends' trip told in time order: real talk, food, places, one big emotional event, then a photo collage. Calm and clean, never flashy. Finished video: 4 min 52 s, 63 shots, 4K, 29.97 fps, landscape.

## Always keep
- Never modify, move, rename or delete the original clips. All work goes in an `edit` folder beside them.
- No paid services. Ask before installing or downloading.
- Never guess names, places or words. Mark unsure subtitles `[?]`: they stay hidden until the user confirms them.
- No jokes about bodies. If someone wants to be hidden, cover or skip them in every frame, drafts and thumbnails included.
- Show the cut list first, then a phone sized draft (one file under 30 MB). Render 4K only after a clear yes. The Penang 4K took about 1.5 hours.

## Story order
1. **Hook, about 3 s:** the best spoken line of the trip. Each word appears exactly when it is said.
2. **Black and white title page, about 3 s:** big white name, small yellow line.
3. **Big title, about 3 s:** PLACE / short line, over a normal travel shot.
4. **Day by day in real time order.** Each new place gets its name and real time, once. Mix talk (5 to 15 s, one take if it is funny) with short shots (2 to 5 s).
5. **Main event:** a full title page again, the second song starts here, longer and slower shots.
6. **Quieter ending:** late food, the drive, goodbye.
7. **Collage, about 9 s:** 16 photos pop in on the beat in a 4 x 4 grid, freeze to dark black and white, then PLACE and the dates. Fade out.

No highlight compilation at the start or before the ending. Few photos in the middle.

## Text: one style only
Poppins (included, free licence). White is (1, .995, .975), yellow is (1, .835, .13). Soft dark shadow, no boxes. Sizes for a 720 high picture, scaled for 4K:

| What | Size | Look |
|---|---|---|
| Place name (EDGE) | 50 | white capitals, top left, ExtraBold |
| Time under it | 23 | yellow, Bold |
| Big title (PAGE, HIT) | 104 | white capitals, centred |
| Line under big title | 36 | yellow |
| Subtitles | 34 | yellow with dark edge, bottom centre |

- Place names show for 3 s; letters rise quickly one by one.
- Subtitles are only for real speech, in the exact words and language spoken (Malay stays Malay). Full strength on the first frame of the voice. Take times from the sound itself, not from Whisper word times.
- Few captions. Never cringe, never describe what is already visible. Keep titles small.

## Colour
- Neutral. Things that are white in real life must look white. The user dislikes a yellowy look, and also grey faces or pale hands and legs: check skin after every white correction.
- Order: log curve (only for flat DJI D-Log M clips), small per clip correction, then one light look: clean dark parts, a little more life in skin and food, gentle contrast.
- Very light detail, vignette and grain. No glow, no colour tint.

## Cutting and effects
- Cuts land on a beat when one is within 0.45 s of the wanted length; otherwise speech wins.
- Whip cut only when arriving at a new place. Beat zoom only for games and dancing. Slow zoom only for a long talk or the main people.
- Everything else is a plain cut.

## Music and sound
- Two songs: a happy one for the trip, an emotional one from the main event to the very end. Never make a noticeable cut inside a song.
- Music drops 19 dB when people talk and 5 dB for natural sound, with smooth fades. Clean wind and engine noise.
- Home made whoosh, low hit and camera click only. Whole mix at -14 LUFS.
- Songs are not stored here. Famous songs can get copyright claims: upload as private and check first.

## How to make a new one
1. Copy everything in `template/` into `<trip folder>/edit/`. Never edit the skill's own copy.
2. Look at all the clips and write down real times, places and speech. Ask the user about unknown names.
3. Put songs in `edit/music/`. Run `python beats.py <song name without .mp3> [bpm]` for each. If the user knows the speed, give it: an automatic guess can be half or double.
4. Fill `trip.json`, `cutlist.txt` and `subs.txt`.
5. `python build.py draft`, look at frames of every shot, fix, repeat. Then `python build.py final` after the user's yes.

`trip.json`:
- `music`: first scene number -> [song, start second]
- `log_clips`: `"all"` for flat DJI log, `[]` for iPhone or normal colour
- `silent_clips`: timelapses, or clips whose sound is not wanted; `noisy_clips`: car or wind
- `colour`: clip -> [red, green, blue, exposure, saturation], normal is `[0,0,0,0,1]`; `lift`: below 1 brightens dark parts
- `crop`: clip -> [x, y, w, h] in a 1280 x 720 picture; `collage`: exactly 16 photos
- `textpos.json` moves a title: key `clip_in_scene`, for example `"0159_0_0": {"cx": 0.79, "y": 0.16}`. The hook sits at the bottom centre unless moved; keep it off faces.

Needs Python with numpy, opencv-python and pillow, plus ffmpeg; `final` needs an NVIDIA card.

## Limits
- iPhone HDR clips (`color_transfer` arib-std-b67 or smpte2084) must be converted to normal colour first. HEIC photos must be converted to JPG first. Put the copies in `edit`, and point `media` at them.
- Upright clips stay whole with black sides. For a mostly upright trip, ask whether to use the Vietnam approach instead.

## Folders
- `template/`: the scripts, ready for a new trip. Make a `music` folder beside them for the songs.
