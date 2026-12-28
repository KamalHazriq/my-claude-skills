---
name: vietnam-vlog-style
description: Recreate the user's finished Vietnam trip vlog style (vertical 9:16, cinematic but not yellow colour, big yellow titles with a dark edge, "choose your character" cards for each friend, cuts on the beat, yellow speech subtitles, quick photo collages, dark black and white ending with the place name) for another trip video, thumbnail or post caption. Use when the user says "Vietnam style", "same style as Vietnam", "like my Vietnam vlog", or runs /vietnam-vlog-style. Not the Penang style, which is landscape and calmer (penang-vlog-style).
---
# Vietnam vlog style

> This is the public copy. The friends' photos, names and original trip files are left out. On the user's own PC, the full version in `~/.claude/skills` has them, so use that one there.

A friends' trip told in time order, like a game with friends as characters: playful, a bit deadpan, real voices, big songs. Finished video: 10 min 6 s, 158 shots, 2160x3840, 30 fps.

Exact sizes, colours and levels are in `references/look.md`. Read it before starting. Working code is in `code/` (see "Making it").

## Always keep
- Never modify, move, rename or delete the originals. All work goes in an `edit` folder beside them.
- No paid services. Ask before installing or downloading. Use only sounds that are self-made or openly licensed, unless the user supplies the file; note each licence.
- Never guess names, places, facts or unclear words: mark `[?]` and ask. Never work out who someone is from their face: send numbered photos and let the user name them. Check place facts against a source.
- No jokes about bodies. Flag anyone shirtless or in a private moment and ask. Blur or crop QR codes, booking codes, addresses and phone numbers.
- Tell the user early which songs are not licensed (see "Music").
- Never reuse the people, names or jokes of one trip in another film, and never publish photos of friends without their yes.

## Story order
1. **Cold open, about 12 s:** one funny real line, then the user walks off into something (mist, a crowd, a door).
2. **Main title** over the empty space they left: two huge yellow words, then place and dates in white.
3. **"Choose your character", about 40 s:** the grid once, then one card per friend, 5 s each, all under one song. The user is one of the cards.
4. **Loading bar and flight, about 9 s.**
5. **Days in real time order.** Each day opens with "day one" and the date. Each new place gets its name once. Mix talking clips (up to 12 s if funny) with 2 to 5 s shots.
6. **One running joke or game per day**, given room: everyone's turn is shown, with name and 1/6, 2/6. Keep the whole action and the reaction after it.
7. **A quick collage** for a repeated thing (shopping, food): photos pop in on the beat, title such as "SUCCESSFUL BARGAINING".
8. **Goodbye:** driver, airport, everything bought.
9. **Ending collage, about 24 s:** ten photos of the whole friend group, then dark black and white, PLACE in white capitals, yellow dates. Fade out. No credits page.

## Highlight version (short)
For TikTok, 60 to 95 s, about 47 shots.
- No "choose your character" part. Go straight from the title to the plane (`zz=` letters, loading bar).
- An action with a result needs more than 1 s: wind-up, action, reaction, about 2.5 s. Find the exact moment first (10 pictures per second) and put it on a beat.
- Music: a short intro song (4 bars, one picture per bar), then one song with a clear drop: build 8 s, chorus 16 s, 2 s of silence on the joke (`quiet=`), verse 16 s, second chorus 10 s, quiet part 16 s, last chorus 13 s. Every length is a whole number of beats (`lock=1`).
- Titles that would sit on a face: wait with `at=` until the camera has moved.
- No sound on the photos of the end collage (`fx=[]`).
- TikTok can mute famous songs. Make a second sound mix with a free song: slow or speed it to the same beat, change only the `music` keys in t.json, run mix.py in its own folder, and put it on the same picture.

## Rules the user gave (these beat any general advice)
**Words**
- Few captions. Only real speech, jokes, and facts you can't see (place, day, price, time). Never describe the picture.
- Casual lowercase, dry, few words, nothing cringe, nothing like an ad. Only collage titles use capitals.
- Subtitles use the exact words in the language spoken (Malay stays Malay, English stays English, never translated). Take times from the sound itself; early subtitles were noticed.
- Titles are yellow with a dark edge, never on top of or hidden behind a face.

**Picture**
- Wide photos and clips stay whole and still, on a blurred dark copy of themselves. No slow zoom, no sliding, no fake depth, no white polaroid frames.
- Few effects: 9 whip or zoom cuts in 10 minutes, everything else is a plain cut on the beat.
- Few collages, never two in a row, no three-way split screens.
- Mostly the user on screen; no friend alone for long. But no collage of mostly the user's own solo photos.
- Cutouts of friends must be complete (no missing arms or clothes), with 6 to 7 photos each, some full body.
- No blocky or low-quality clips. No repeated clips.
- Use real things: their own screenshots, the real meme clip, live videos instead of still photos.

**Sound**
- One good song over a whole part of the day, not many short ones. The last song runs from the last night to the end, and its best-known part lands on the ending collage.
- Few sound effects. None on the final title.

**Working with them**
- They follow on their phone: send files in the chat, big text, drafts as one file under 30 MB, never in parts.
- Order: storyboard or clip list, then a phone draft, then changes, then 4K only after a clear yes.
- A long vlog is fine; don't cut only for length. Before cutting, show before and after side by side with each cut numbered.

## Making it
Needs Python (numpy, Pillow; opencv-python and onnxruntime for cutouts), ffmpeg, Node 22 or newer, Chrome, and internet for the fonts.

1. Copy `code/` to `<trip>/edit/work/kit` and `code/example_timeline.py` to `<trip>/edit/work/timeline.py`. Work from `<trip>/edit/work`.
2. Fill in `timeline.py`. Every option is explained at the top of the example.
3. `python kit/build.py` cuts and colours the clips and moves cuts onto the beat.
4. `python kit/mix.py` makes the sound (run it on its own, it uses a lot of memory).
5. `node kit/render.mjs chk 3 12.5 40` saves single moments. **Look at them** and fix before rendering everything.
6. `node kit/render.mjs all`, then `bash kit/export.sh pieces draft.mp4` gives a 720p draft and a phone copy.
7. After the user's yes: `python kit/build.py full`, `S=3 node kit/render.mjs all`, `bash kit/export.sh pieces4k final-4K.mp4` gives the 4K file and a 1080p copy. The Vietnam 4K took about an hour and needs free disk space (about 4 GB for the film, much more for the frames).

Cutouts for the cards and thumbnails: `python kit/thumb.py` (notes at the top of the file). The model `birefnet-general.onnx` is about 1 GB: look for it on the PC before asking to download it.

## Check before sending
- Every frame count matches, no decode errors, no silence over 2 s that isn't planned, about -15 LUFS, peak below -1.5 dB.
- Look at a frame from every title, card, collage and wide clip. Nothing covers a face, no letters cut off, Vietnamese or Malay letters shown properly.
- Read every subtitle against the sound.
- Say plainly what was not checked. You can't judge a song by ear, so ask the user to listen.

## Music
Famous songs are not licensed: YouTube can claim or block them, and TikTok can mute them. Tell the user this first and offer free music: NCS (ncs.io; credit the track, on TikTok and Instagram tag @nocopyrightsounds and #ncs) or Kevin MacLeod (incompetech.com, CC BY 4.0, credit needed even on unpaid posts). Don't download famous songs for them.

## Thumbnails and post captions
- **Thumbnail:** one strong photo, giant PLACE behind the people (Anton font, yellow, white or red), blurred darker background, people a bit brighter. Group photos preferred. No collages, no plain title on a photo. YouTube 1920x1080, TikTok and Instagram cover 1080x1920. Offer about nine to choose from.
- **YouTube:** title like `4 days in PLACE | area & area`, one dry line, lowercase chapters from 0:00, music credits, "shot on our phones", "edited with claude".
- **TikTok and Instagram:** two short lowercase lines, one flag emoji, no hashtags: `a few days in PLACE with the boys` / `area & area, month year`. Music credit in the caption or first comment.
- The user presses Post themself.
