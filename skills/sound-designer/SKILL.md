---
name: sound-designer
description: Adds sound effects to a finished video edit. Finds every moment that needs a sound, gets free licensed sounds, checks them, places them on the exact frame under the voice, and returns the new video with a table of sounds and credits. Use when the user asks to add sound effects or SFX, sound-design a reel or video, add pops, whooshes, clicks or risers, or says an edit feels flat, empty or unfinished. Works on any finished MP4, whichever skill made it.
metadata:
  title: Sound designer
  say: Add sound effects to my finished reel
  get: A whoosh, click or pop on the right frame, under the voice
  job: video
  source: Skill drop, "Give your edit a sound designer that never sleeps" (pasted text)
  author: Mark
  converted: 2026-12-27
---

# Sound designer

Most reels feel flat because they have no sound effects. Your job is to find the moments that need one, choose a fitting sound for each, and leave the rest silent. The voice always comes first.

`SKILL_DIR` is the folder holding this file. Always write a new video. Never replace the user's original.

## Before you start

```bash
uv run "$SKILL_DIR/scripts/sfx.py" check
```

| Tool | What it adds | If it is missing |
|---|---|---|
| [Earshot](https://github.com/Leonxlnx/earshot) | Listens to a sound and says what it is like. Also makes new ones | Judge by title and measurements, and tell the user nobody has listened to it |
| [Real SFX](https://github.com/Clipwing/skills) | Finds moments and places sounds, using the user's own sound library | Find moments from frames, place with `sfx.py mix` |
| Openverse | Searches free sounds, no account needed | Use sounds the user has, or `sfx.py make` |

Work with what is there. If one is missing, mention it once at the end. Installing one needs the user's yes. Real SFX comes with 78 interface sounds and needs a folder of the user's own recordings for everything else, so it is only worth adding if they have one. If it is installed, read its own SKILL.md and use it for steps 1 and 4.

## 1. Find the moments

You need the exact time things happen, so look at frames and do not guess. If the `skill-converter` skill is installed, this gives a transcript and timed frame sheets:

```bash
uv run "<skills folder>/skill-converter/scripts/grab.py" "video.mp4"
uv run "<skills folder>/skill-converter/scripts/grab.py" --burst 0:04-0:05 "<the folder it printed>"
```

Otherwise use the `watch` skill. If the video was made from code (Remotion, GSAP), read the times from the code, which is more exact.

List each moment with a time and a few words:

- 0:04.10 title pops in
- 0:09.00 cut to the screen recording
- 0:15.30 cursor clicks the button

Include things that appear or leave, text and graphic pops, big transitions, clicks, and a key word that needs weight. Skip anything the voice or music already covers. `references/what-sound-where.md` says which events deserve a sound, which do not, and where the sound sits.

## 2. Search

Three candidates per moment, in a folder for each:

```bash
uv run "$SKILL_DIR/scripts/sfx.py" search "cork pop" --out sfx/01-title
```

It only returns sounds that are free for commercial use and may be edited (CC0, public domain, CC BY), 2 seconds or shorter, and saves the licence beside each file. Search for the object that makes the sound ("cork pop", "mouse click", "paper slide", "swish"), not the feeling ("cool transition").

## 3. Choose

With Earshot, rank all candidates for a moment in one call. Each call spends about 25 seconds loading, so do not check files one by one:

```bash
earshot rank "a cork pop" sfx/01-title/*.wav
```

Read the result in this order:

1. **"sounds most like"** at the end of each line. This is the most reliable part. Drop a file if it names something else, such as "vocal chop" for a person saying the word.
2. **The verdict.** Keep "strong" and "plausible".

Name the real object in the query. In a test, "a cork pop" and "a fast whoosh" both ranked the right sounds first, while the vague "a short soft pop" put two whooshes on top.

Take the best one that passes all three:

- It matches the picture. A pop sounds like a pop.
- It is clean: no hiss, no clipping, no long silent tail. `sfx.py measure` shows this.
- It does not sound cheap or like a stock effect.

If none pass, search once more with a plainer word. Then make one: `earshot make "a wooden drawer closing" -o sfx/01-title/made.wav` (`earshot sounds` lists what it knows), or `sfx.py make pop --out sfx/01-title/made.wav` without Earshot. Rank a made sound together with the others before using it. In the same test, both made pops scored below the real cork recordings, so a real recording comes first.

Keep the whole video in one family of sounds. A different material for every sound is the fastest way to sound cheap.

## 4. Place and mix

Write `cues.json` next to the `sfx` folder, then mix:

```json
[
  {"t": 4.10, "what": "title pops in", "file": "sfx/01-title/cork-pop-1234.wav"},
  {"t": 9.00, "what": "cut to screen", "file": "sfx/02-cut/swish-88.wav", "align": "peak", "db": -8},
  {"t": 12.4, "what": "small label", "why": "voice is busy here"}
]
```

```bash
uv run "$SKILL_DIR/scripts/sfx.py" mix video.mp4 cues.json --out video_sound.mp4
```

It measures the voice and keeps effects under it, lines each sound up (`hit` for pops and clicks, `peak` for whooshes, `end` for risers), and copies the picture without re-encoding. A cue with no `file` is recorded as left silent. For a sound Earshot made or one of the user's own, add `"from": "made with Earshot"` or `"from": "own file"`, so the table is right.

- Vary the sounds. Do not use the same pop for every pop.
- Two moments less than half a second apart: keep the stronger one.
- If a moment does not need a sound after all, leave it empty. Less is better than cluttered.

## 5. Check

Read what `mix` prints under LOOK AT and fix it. Then:

- With Earshot, listen to the effects track, because in the full video it mistakes spoken syllables for pops:

  ```bash
  earshot timeline video_sound_effects_only.wav --video video_sound.mp4 --cues cues.json
  ```

  Every placed cue should say "OK" or "near". "NO HIT" is right for a moment left silent. A whoosh reads as early, because it starts before its loudest point.
- Compare the before and after loudness that `mix` printed. More than about 1 LUFS of change means the effects are too loud or too many.
- Look at the frame at each cue time once more. The picture must be doing what the sound says.

## 6. Report

Send the video, then keep it short:

1. How many sounds were placed, and the table from `<name>_sounds.md`: time, moment, sound, where from, licence.
2. The credit lines from the same file, ready to paste in the description. CC BY sounds need this. CC0 does not.
3. Moments left silent, and why.
4. How it was checked: Earshot listened, or it was only measured. Earshot is a good helper and not a pair of ears, so ask the user to play it once with headphones either way.
