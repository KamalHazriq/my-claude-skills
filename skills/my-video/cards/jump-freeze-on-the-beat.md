---
title: Jump, freeze, title on the beat
use_when: A vlog or trip video needs a punchy opening, there is a clip of someone jumping, dancing or throwing something, or the title should land with the music
say: Open my vlog with the jump, frozen on the beat
get: A jump that freezes on the beat, turns vintage and shows the title
source: https://vt.tiktok.com/ZSt8PRPdf/
author: "own Singapore opening, from a TikTok the user sent"
added: 2026-12-28
builds_with: video-editing-skill, sound-designer
---

Someone dances, counts down and jumps. On the beat drop the picture freezes at the top of the jump, turns vintage and steps closer on each beat. Then the title rises behind them. The user called this version perfect.

## Recipe

1. Find the song's speed and the exact second of the drop. One beat is `60 / BPM` seconds.
2. Before the drop, use 8 beats of the dance with the music low and the real voice on top ("one, two, three").
3. Change the crop a little on each beat, closer every time.
4. Put the highest point of the jump exactly on the drop. Freeze it there, with a camera click and a low thump.
5. Add the vintage look to the frozen picture only, and step closer on the beats after it.
6. Eight beats after the freeze, bring in the title behind the person (see the card `words-behind-head`). Hold it for 8 beats, then cut to the trip.

## Values

| What | Value | From |
|---|---|---|
| Speed | 126 BPM, so one beat is 0.476 s | measured, own project |
| Dance | 8 beats: five closer each time, 1.3x to 1.9x, then three at 2x | own project |
| Freeze | on beat 8, steps on beats 10, 12, 14, 15 and 16 | own project |
| Title | beats 16 to 24, a soft whoosh starts 0.3 s before | own project |
| Camera click | two ticks, 0.07 s apart | own project |

## Code

The picture part, for a jump that peaks 1.5 seconds into `jump.mp4`. Change 1.5 and 1.534 to your moment. It holds for 2 seconds and steps every 14 frames, about one beat:

```bash
ffmpeg -i jump.mp4 -filter_complex "[0:v]fps=30,split[x][y];[x]trim=0:1.5,setpts=PTS-STARTPTS[a];[y]trim=1.5:1.534,setpts=PTS-STARTPTS,loop=loop=-1:size=1,trim=duration=2,setpts=N/30/TB,curves=preset=vintage,scale=2160:3840,zoompan=z='1+0.12*floor(on/14)':x='iw*0.5-iw/zoom/2':y='ih*0.45-ih/zoom*0.45':d=1:s=1080x1920:fps=30[b];[a][b]concat=n=2:v=1[v]" -map "[v]" -crf 18 -pix_fmt yuv420p freeze.mp4
```

## Watch out

- One frame off the beat is easy to feel. Work out frames with `round(beat * 60 / BPM * 30)` instead of adding up rounded times.
- For several jumps in different places, freeze each one for a beat and cut to the next. Keep the person the same size and in the same spot.
- Keep the vintage look in the opening. The rest of the video stays natural.
