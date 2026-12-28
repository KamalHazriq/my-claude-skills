# What else is on the user's PC

Skills and tools that were there before this work, checked on 28 December 2026. Use them, and name them in a card with `builds_with`.

**Copies are in [more-skills/](more-skills)**, because the user wanted everything in one place. Only two sources have no licence that allows a copy: Remotion's 14 skills and `disk-cleanup`. `tools/get-all-skills.sh` gets those from their makers. On this PC all of them stay installed whichever AI account is used.

## What the user has really used

From 30 earlier chats on the PC, July to December 2026. Chats that ran only in the cloud could not be opened, so this list is not complete.

| For | Used | What came out of it |
|---|---|---|
| Trip vlogs | FFmpeg and Python, `video-director`, `watch`, `video-motion-craft`, then the two vlog skills | Finished vlogs, posted. Cards `clip-picker`, `posting-pack`, `jump-freeze-on-the-beat` |
| Event recap video and slides | Remotion, `video-director`, the PowerPoint skill, frontend-slides | Card `event-recap` |
| Portfolio and other websites | Taste skill, Emil Kowalski's skills, liquid glass, Impeccable | Card `which-design-skill` |
| Web apps | `durable-objects`, `wrangler`, Tailscale | Card `app-on-my-phone` |
| Tidying the PC | `disk-cleanup`, computer use | Card `clean-and-sort-a-disk` |
| Every kind of work | Their own prompts, again and again | Cards `rate-it-make-it-10`, `interview-me-first`, `end-a-session` |

## Tools

| Tool | What it does | Where from |
|---|---|---|
| FFmpeg 9.1 | Cuts, converts, mixes and burns captions. Tested commands are in the card `which-video-tool` | [ffmpeg.org](https://ffmpeg.org), Windows build by gyan.dev |
| `vclip` and `clip-app` 0.2.0 | Captions, trims and reshapes talking videos, all on the PC. On Windows, plain `clip` is a different program | The user's PC, `~/dev/repos/clip`. The same code is in a private GitHub repo of the user, on a branch that was not merged yet on 28 December 2026 |
| Earshot 1.0.0 | Listens to a sound and judges it | [Leonxlnx/earshot](https://github.com/Leonxlnx/earshot) |
| yt-dlp 2026.12.12 | Downloads videos to read | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) |
| `usage-bar` plugin | Shows Claude usage | `usage-bar@cocombee` in the Claude plugin list |

## Video skills

Which one to use first is in the card `which-video-tool`.

| Skill | What it does | Where from |
|---|---|---|
| `video-editing-skill` | Edits a talking video: cuts silences and retakes, punch-ins, clean sound, caption file | [social-media-skills/video-editing-skill](https://github.com/social-media-skills/video-editing-skill), MIT |
| `make-video`, `video-edit`, `video-edit-longform`, `motion-design-edit`, `reel-script` | One set: vertical shorts, wide YouTube videos, videos with no camera, and their scripts. Expects its own project folder and a transcription key | [imtamiliniyan/claude-video-skills](https://github.com/imtamiliniyan/claude-video-skills), MIT |
| `video-director` | Films written as code, frame by frame | [win4r/video-director](https://github.com/win4r/video-director) |
| `video-shotcraft` | Product films from real web pages, with a sound search | [Vincentwei1021/video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) |
| `video-motion-craft` | Remotion motion graphics, and FFmpeg editing | [vibegameengine/video-motion-craft](https://github.com/vibegameengine/video-motion-craft), MIT |
| `product-launch-video` | Short launch videos in Remotion | [EveryInc/product-launch-video](https://github.com/EveryInc/product-launch-video), MIT |
| `watch` | Watches a video and answers questions | [bradautomates/claude-video](https://github.com/bradautomates/claude-video), MIT |
| `vietnam-vlog-style`, `penang-vlog-style` | The user's own two vlog styles | Made for the user. The public copy has the method and code. The friends' photos and original trip files are on the PC and in the user's private repo `my-vlog-skills` |

## Remotion, video from code

`remotion-best-practices`, `-captions`, `-create`, `-docs`, `-elements`, `-interactivity`, `-license`, `-maps`, `-markup`, `-multimedia`, `-render`, `-saas`, `-studio`, `-upgrade`, from [remotion-dev/skills](https://github.com/remotion-dev/skills). Remotion is free for individuals and small companies only, so check the licence for client work. `remotion-motion-graphics` is a separate one, from [haidrrrry/claude-remotion-skill](https://github.com/haidrrrry/claude-remotion-skill), MIT.

## Animation and 3D

| Skills | Where from |
|---|---|
| `gsap-core`, `-frameworks`, `-performance`, `-plugins`, `-react`, `-scrolltrigger`, `-timeline`, `-utils` | [greensock/gsap-skills](https://github.com/greensock/gsap-skills), MIT |
| `threejs-` 18 skills: animation, asset-pipeline, audio, exporters, fundamentals, geometry, interaction, labels, lighting, loaders, materials, performance, physics, postprocessing, react-three-fiber, shaders, textures, webxr | [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills) |
| `motion-design` | [lottiefiles/motion-design-skill](https://github.com/lottiefiles/motion-design-skill), MIT |

## Design

| Skills | What they do | Where from |
|---|---|---|
| `paint`, `cast`, `bunshin`, `_jutsu` | Genjutsu: a visual style from nothing, effects on a screen, a whole website | [AThevon/genjutsu](https://github.com/AThevon/genjutsu) |
| `design-dna` | Reads the style of a design and uses it again | [zanwei/design-dna](https://github.com/zanwei/design-dna) |

These were installed inside single projects only, so other chats do not see them. Install one in a project when it is needed, after the user says yes.

| Skill | Where from |
|---|---|
| Taste skill, with minimal, brutalist and other styles | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill), MIT |
| Emil Kowalski's skills, for small motion and buttons | [emilkowalski/skills](https://github.com/emilkowalski/skills), MIT |
| Liquid glass | [deepika-builds/liquid-glass](https://github.com/deepika-builds/liquid-glass), MIT |
| Impeccable | [pbakaus/impeccable](https://github.com/pbakaus/impeccable), Apache 2.0 |
| Frontend slides | [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides), MIT |

## Coding and hosting

| Skills | Where from |
|---|---|
| `cloudflare`, `cloudflare-email-service`, `cloudflare-one`, `cloudflare-one-migrations`, `agents-sdk`, `durable-objects`, `sandbox-sdk`, `turnstile-spin`, `web-perf`, `workers-best-practices`, `wrangler` | [cloudflare/skills](https://github.com/cloudflare/skills) |

## Computer

| Skill | What it does | Where from |
|---|---|---|
| `disk-cleanup` | Finds what fills the disk, and cleans only what the user approves | [riza/ai-disk-cleanup](https://github.com/riza/ai-disk-cleanup) |

The account also brings Anthropic's own skills (Word, Excel, PowerPoint, PDF, skill-creator and others). Another account or another AI may not have those.
