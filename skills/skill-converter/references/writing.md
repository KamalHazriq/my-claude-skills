# Writing a card, a demo, or a whole skill

## The card

`<shelf>/cards/<short-name>.md`, lowercase with hyphens, named after the technique and not where it came from. Keep the title to about 32 characters, or it is cut off on its book in the gallery.

```markdown
---
title: Icon crossfade with blur
use_when: An icon changes state in place: copy to check, play to pause, menu to close
say: Make the copy button change softly into a tick
get: Two icons that melt into each other instead of jumping
source: https://www.instagram.com/reel/XXXX/
author: "@creator"
added: 2026-01-31
builds_with: motion-design, gsap-core
---

One or two sentences: what it looks like and why it works.

## Recipe

1. Stack both icons in the same spot.
2. Fade the old one out while it shrinks and blurs. Bring the new one in the same way, reversed.

## Values

| What | Value | From |
|---|---|---|
| Duration | 200 ms | measured, 0:09-0:10 |
| Blur | 4px | filled in |
| Scale | 0.5 to 1 | seen on screen |

## Code

The smallest version that works, in plain CSS or the library the video uses.

## Watch out

What breaks it, when not to use it, and what to do for people who turn motion off.
```

Only `Recipe` is required. Leave out a section with nothing real to say.

- `use_when` is how a later session finds the card, so write the situation someone would be in, not a description of the effect. Under 200 characters.
- `say` is what the user would really type to get it, with a real thing in it ("my trip clips", `talk.mp4`). `get` is what they end up with. Both are shown big in the gallery, in plain words, under 90 characters, with nothing private in them.
- The gallery files a card under its shelf's job. Add `job: film` (or `video`, `web`, `3d`, `app`, `claude`, `pc`) only when that is wrong.
- `source` is a link or a file name. `author` is the creator, or `own notes` for something the user wrote.
- `builds_with` names installed skills, from `shelf.py list`, that know the library. Leave it out when none fit.
- **From** is `seen on screen`, `said`, `measured` or `filled in`. Use `written` for documents. Sources rarely give everything, and a labelled guess is useful while a hidden one is a trap.
- Fix what the source gets wrong. If its code animates `width` or drops keyboard focus, write the better version and note the change under Watch out.
- For a rule rather than an effect, Values and Code may be one formula. For a prompt or a way of working, put the prompt itself under Recipe, generalised so it works outside the original example.
- When several sources teach the same thing, list the best one as `source` and credit the others in the text.
- Aim for 25 to 60 lines. A session reads this in the middle of other work.

## The demo

`<shelf>/cards/<same-name>.html`. It shows in the gallery at about 360 x 240, and full size when opened.

- One file with nothing loaded from the internet. Draw shapes with CSS or inline SVG instead of using photos.
- Fill the window (`body{margin:0;height:100vh;display:grid;place-items:center;overflow:hidden}`) and give it its own background.
- Loop by itself every 2 to 4 seconds, with a pause at the end so the eye can catch the result. If it is a hover effect, play it on a timer and on hover.
- Show the technique and nothing else. No headings, no caption, no creator's name.
- For a rule, show before and after side by side.
- Give it its own look. Do not copy the creator's artwork or brand.
- Under `prefers-reduced-motion: reduce`, show the finished state.

## A skill of its own

Only for a whole process that needs its own trigger. Make `~/.claude/skills/<name>/SKILL.md`:

```markdown
---
name: store-launch
description: What it does, then "Use when..." with the words the user would really type.
metadata:
  source: https://www.youtube.com/watch?v=XXXX
  author: "@creator"
  converted: 2026-01-31
  title: Store launch
  say: Get my shop ready to open on Friday
  get: A shop page, a launch post and a checklist
  job: web
---
```

Then the steps, in order, with the reason behind any step that is easy to skip. `converted` is what puts it in the gallery. Give it a demo too, in `skill-converter/assets/demos/<name>.html`. Keep it under 200 lines and move long material into `references/`. If the `skill-creator` skill is installed, it has fuller advice.

## A skill made by someone else

When the user installs one, add it to `assets/others.json`, in the group it belongs to. The build names the ones that are missing.

```json
"threejs-lighting": {"title": "Lights and shadows", "say": "Light my scene like a lamp in the dark", "get": "Lamps, sunlight and soft shadows"}
```

- `"used": true` moves it from For later to In use. Add it the first time the user really uses the skill.
- `"added": "2027-01-31"` makes it show under New.
- A group has a `job`, a `by` and a `url`. One skill can have its own.
- Its demo is `assets/demos/<skill>.html`. Start the file with `<!-- uses: gsap -->` or `<!-- uses: three -->` to get that library and its helpers, and leave out the page around it (no doctype). A 4 second `.mp4` works too. A 3D demo also needs a `.webp` still, 480 x 320.
