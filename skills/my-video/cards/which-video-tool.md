---
title: FFmpeg, captions and video tools
use_when: Any video job on this computer, before picking a tool: trim, reshape to 9:16, add captions, fix loudness, shrink a file, or choose between the installed video skills
say: Make this video tall and shrink it under 50 MB
get: The right tool for the job, with commands that are tested
source: Tools installed on this computer, checked 28 December 2026
author: own notes
added: 2026-12-28
builds_with: video-editing-skill, video-edit, video-edit-longform, remotion-captions, sound-designer
---

About fifteen video skills and tools are installed here and many overlap. This says which one to reach for first, and has the FFmpeg commands that do the small jobs with no skill at all.

## Recipe

1. Small job on one file: use an FFmpeg command below.
2. Captions on a finished talking clip: use `vclip`.
3. A whole edit: pick **one** skill from the table and stay with it. Mixing two wastes time, because each has its own folders and settings.
4. For the look, open a style card from this shelf and give its values to the tool.
5. Always write a new file. Never replace the original.

## Values

| Job | Use first | Good to know |
|---|---|---|
| Cut pauses, "um" and retakes | `video-editing-skill` | Shows a cut list to approve. Exact values are in the card "Cut pauses, ums and retakes" |
| Captions on a finished clip | `vclip`, or its window `clip-app` | Runs only on this computer. Fix typos with `--srt`, then `--from-srt`, or click the words in the app |
| How captions should look | Cards "Three-word captions, on time", "Caption pill fills as you speak", "One word at a time, then a tight stack" | Pick one style per video |
| Captions inside a Remotion project | `remotion-captions` | |
| Vertical short with graphics, music and effects | `video-edit` | `make-video` leads to this. It expects its own project folder and a transcription key |
| Wide YouTube video | `video-edit-longform` | Same set-up as `video-edit` |
| Video with no camera, from a voice recording | `reel-script`, then `motion-design-edit` | Paper look |
| Product or app promo | `video-shotcraft` or `product-launch-video` | Both use Remotion |
| Motion graphics from code | `video-director`, `video-motion-craft` or `remotion-motion-graphics` | |
| Sound effects | `sound-designer` | Uses Earshot to listen |
| Trip vlog in the user's own style | `vietnam-vlog-style` (vertical) or `penang-vlog-style` (wide) | Made from the user's finished vlogs |
| Ask what happens in a video | `watch` | To save a technique from it, use `skill-converter` |

## Code

All five FFmpeg commands were run on a test clip with FFmpeg 9.1.

```bash
# Keep 0:01.5 to 0:04, cut exactly
ffmpeg -ss 1.5 -to 4 -i in.mp4 -c:v libx264 -crf 18 -c:a aac trim.mp4

# Wide to vertical 1080x1920, whole picture kept, blurred copy behind it
ffmpeg -i in.mp4 -filter_complex "split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=40[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2" -c:v libx264 -crf 18 -c:a copy tall.mp4

# Burn an .srt file into a vertical video, above the app buttons
ffmpeg -i tall.mp4 -vf "subtitles=subs.srt:force_style='FontName=Arial,FontSize=14,Bold=1,Outline=2,MarginV=70'" -c:v libx264 -crf 18 -c:a copy subbed.mp4

# Even out loudness to -14 LUFS, picture untouched
ffmpeg -i in.mp4 -af loudnorm=I=-14:TP=-1:LRA=11 -c:v copy -ar 48000 loud.mp4

# Smaller file that plays on every phone
ffmpeg -i in.mp4 -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart share.mp4
```

`vclip`, for captions:

```bash
vclip clip.mp4                                   # captions, same shape
vclip clip.mp4 --cut 0:12-0:58 --format 9x16     # trim and make vertical too
vclip clip.mp4 --srt                             # write the text to fix typos
vclip clip.mp4 --from-srt                        # burn the fixed text
```

## Watch out

- On Windows, `clip` is the clipboard command. The caption tool is **`vclip`**.
- `subtitles=` breaks on Windows paths with a drive letter. Go to the video's folder first and use the plain file name.
- Put `-ss` before `-i` and encode again. With `-c copy` the cut jumps to the nearest key frame.
- Every encode loses a little quality. Do the steps in one command when you can, and shrink the file last.
- `vclip` was tested with ready-made subtitles, a cut and the 9:16 shape. Its speech-to-text was not run for this card.
