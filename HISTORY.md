# History

What happened from 27 December 2026 to 1 January 2027, so nothing has to be asked or done twice. Add each new batch at the bottom, before "Every message from the user".

## Links and files already done

Check here before reading a link. If the user sends one again, say which card it became.

| Batch | Source | By | Became |
|---|---|---|---|
| 1 | [Google Doc: 14 GitHub Repos That Make Your AI Agent Great at Animation](https://docs.google.com/document/d/1gKCfs6tiDDJ6u9COaCk8Amgn52lzJ1C0d1HvDwgH6xM/edit) | list by @maxinspo | `pick-an-animation-library`, `hand-claude-a-repo` |
| 1 | [ryansimmpson/reels-edit](https://github.com/ryansimmpson/reels-edit) | @ryansimmpson | 11 video cards, `motion-that-feels-designed` |
| 1 | Pasted "Skill drop" text, "Give your edit a sound designer that never sleeps" | Mark | the skill `sound-designer` |
| 2 | [DhWgXotjarI](https://www.instagram.com/p/DhWgXotjarI/), 10 biggest skills of 2026 | @tahasaqib_pathionai | `which-add-on` |
| 2 | [DegOQG6Tydw](https://www.instagram.com/p/DegOQG6Tydw/), a whole reel system | @aidendjohnston | `reel-tight-cuts`, `captions-that-keep-up`, `reel-library`, values in `punch-zoom-hides-the-cut`, a lighter version in `numbered-list-locked-shot` |
| 2 | [DgkT91bE1ul](https://www.instagram.com/p/DgkT91bE1ul/), 25 best plugins, only 5 shown | @agenticbypunit | `which-add-on`. It also led to `fix-ai-look`, `one-chart-leads` and `plan-then-fresh-eyes` |
| 2 | [DhAt54pDjo1](https://www.instagram.com/p/DhAt54pDjo1/), 24 things to install | @duncanrogoff | `which-add-on`, the planning prompt in `plan-then-fresh-eyes` |
| 2 | [Der2L0-T376](https://www.instagram.com/reel/Der2L0-T376/), find-skills | @auraguy.ai | `find-and-check-a-skill`, `caption-pill-fills` (its caption style) |
| 2 | [DgAH1s2DREU](https://www.instagram.com/p/DgAH1s2DREU/), 5 animation skills | @madiyarbegenov | All five already installed. The order to use them in was added to `pick-an-animation-library` |
| 2 | [DgXo3X7DfxM](https://www.instagram.com/p/DgXo3X7DfxM/), 5 editing skills | @madiyarbegenov | `punch-zoom-hides-the-cut`, `reel-tight-cuts`, `captions-that-keep-up`, `edit-dna`, the music level in `sound-designer` |
| 2 | [DhDQJfIkV22](https://www.instagram.com/p/DhDQJfIkV22/), 30 plugins in 5 squads | @theromanknox | `which-add-on` |
| 3 | [Shawnchee/frontend-god-mode](https://github.com/Shawnchee/frontend-god-mode) | Shawn Chee | the skill `frontend-god-mode`, `which-design-skill`, the new gallery look |

## Setup

- The user already had about 70 skills. One new skill per reel would bury the good ones, so the converter files **cards** on a few **shelves** that belong to the user.
- The first plan had four shelves. The user mentioned dashboards and coding, so `my-dashboard` and `my-code` were added, and the converter can make new categories by itself.
- Installed on the PC and tested there on an Instagram Reel (about a minute, with the one-time setup) and a YouTube video (18 seconds).

## Batch 1: a Google Doc, a repo and a pasted prompt

Result: 14 cards (Video 11, Motion 2, Claude 1) and the skill `sound-designer`.

- **reels-edit** was read and not installed. It needs a Mac, because its person cut-outs use Apple software. None of its scripts were run.
- **The Google Doc** lists animation libraries. All 15 repos it names were online.
- **Mark's prompt** names three tools:
  - Openverse is a free sound library. It works with no account.
  - [Earshot](https://github.com/Leonxlnx/earshot) lets an AI judge a sound.
  - [Real SFX](https://github.com/Clipwing/skills) needs the user's own folder of recordings.
- `sound-designer` turns the prompt into a tool: find moments, search, listen, place, check, report. Its script `sfx.py` can `check`, `search`, `make`, `measure` and `mix`. It only takes sounds that are free for commercial use, and writes the credit lines.
- Tests on a 10-second clip: sounds landed within about 10 ms, the picture was unchanged, and it refused to overwrite the original.

## Earshot, installed when the user asked

- Version 1.0.0, from commit `613c867`, installed with `uv tool install --python 3.11 "earshot[listen,images] @ git+https://github.com/Leonxlnx/earshot@613c86743cc912c1dbbbf7a8c54ac472184b5b05"`. It uses 2.2 GB, with its models in `~/.cache/earshot`. No MCP server was added.
- Its code was read first. It does not upload files unless asked.
- Test with nine sounds: "a cork pop" and "a fast whoosh" ranked the right ones first. A voice saying "soft pop" came last. The vague "a short soft pop" put two whooshes first, so the skill now tells you to name the real object.

## Batch 2: eight Instagram links

Result: 11 new cards (Video 6, UI/UX 1, Dashboards 1, Claude 3), and 3 improved: `numbered-list-locked-shot`, `pick-an-animation-library`, and the sound guide in `sound-designer`.

- Five of the eight posts were "best add-ons" lists with 58 names between them. They became **one** table by job, `which-add-on`, with real links and what the PC already has.
- [Unslop](https://github.com/heydamir/unslop) (CC BY 4.0) was only named in a post. Reading the tool itself gave the first UI card and the first dashboard card. Neither shelf had anything before.
- [Google's Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) became the "fresh eyes" part of the planning card.
- **Measured from @aidendjohnston's Reel:** zooms of 120% for 2.0 s and 112% for 2.8 s, each a one-frame jump. Something changes every 2.0 s on average, 5.6 s at the longest.
- **From @madiyarbegenov:** 100% to 105% zoom on every other cut, 0.15 s kept between pieces, music 8 dB under the voice.
- **Not available:** the other 20 plugins of @agenticbypunit and the five skill files of @madiyarbegenov are only sent by DM. No public copy was found. If the user gets them, convert them.
- **Speed claims:** [JetBrains tested two add-ons](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/). Ponytail promised 54% less code and gave 15%. Caveman promised 65% and gave 8.5%.

Changes to the converter itself:

- `grab.py` now reads Instagram swipe posts, both photos and clips.
- The gallery shows every book on a computer without sideways scrolling, sorts the fullest shelf first, and puts cards with a moving demo first.

Tests:

- The cut code on a clip with added pauses: 18.7 s became 15.4 s, with no word lost and sound and picture the same length.
- The caption code gave the same words at the same moments as the creator's own captions.
- The code was then run again exactly as it is saved in the cards, with the same result.
- All demos were filmed in the real gallery, with no script errors. The gallery was viewed at 1440, 1024 and 390 pixels wide.
- After the change to `grab.py`, a normal Reel and a public TikTok were both read correctly.

## After batch 2

- The user was offered last30days and said no, because they are not a content creator yet. They asked the price: it is free and open source. Reddit and YouTube cost nothing. Fuller TikTok and Instagram results need a separate account, with 10,000 free lookups before paying.
- They asked whether there is a platform to submit links. Answer: no, links go in the chat, and the gallery is only for viewing.
- They were asked to send more UI, dashboard and coding posts, because those shelves are nearly empty.
- They asked for this handover, with everything on GitHub.
- The user created this repo as public. The files were first written for a private one, so personal paths and Mark's full text were taken out before the first push.

## FFmpeg, captions and the tools already installed

The user asked whether everything they gave was included, "like FFmpeg, captions", and to put it in the library.

- Everything they had sent was already in. What was missing were the tools that were on the PC before.
- New card `which-video-tool`: which tool for which video job, five FFmpeg commands that were each run on a test clip, and how to use the caption tool `vclip`.
- New file `INSTALLED.md`: every other skill and tool on the PC, with links.
- The gallery now makes the books a little narrower when there are many, so they stay on one row.
- Their message also said "the address that I use". The next message made it clear: they meant the skills that they use.

## The user's own chats, searched for what worked

The user asked to look at other chat sessions, and to save the skills they used and the ones worth using again.

- 30 chats on the PC were read, from July to December 2026: websites, apps, vlogs, an event video and PC clean-ups. Chats that ran only in the cloud are locked to the user's own devices and were not opened.
- Ten new cards came out of them: `rate-it-make-it-10`, `interview-me-first`, `end-a-session`, `which-design-skill`, `clip-picker`, `posting-pack`, `jump-freeze-on-the-beat`, `event-recap`, `app-on-my-phone`, `clean-and-sort-a-disk`. The last two started the shelves Coding and Computer.
- `clip-picker` has a small tool, `my-video/tools/clip_picker.py`, rebuilt from a page that worked in a vlog project. Tested with tall and wide clips, a photo, a broken file and odd file names. The buttons were pressed in Chrome.
- The command in `jump-freeze-on-the-beat` was run on a test clip.
- The sources of all video skills are now known. Each `SKILL.md` was compared with its repo and matched exactly.
- No names, keys, money or company details were copied from the chats.

## frontend-god-mode, and a new look for the gallery

- The user sent [Shawnchee/frontend-god-mode](https://github.com/Shawnchee/frontend-god-mode) by Shawn Chee, MIT, commit `abae226`. Every file was read. It is text only, and nothing in it runs by itself. It is saved whole, with its licence, and one added note about its setup walkthrough.
- Then they asked to upgrade the UI with it. "The UI" was read as the gallery page.
- New: a bookcase with shelf names on the boards, the picked technique playing beside it, search with title matches first, and arrow keys. The choices are in `skills/skill-converter/DESIGN.md`.
- Checked at 320, 390, 820, 1024, 1280, 1440 and 1920 pixels wide, in light and dark. No sideways scrolling, no title cut off, no script errors. Search, filter, no results, show all, copy box and recipe window work.

## All other skills added too

- The user asked why the 71 other skills were only listed, and wanted them included so that they are easy to use.
- Every licence was checked. 54 skills, and one helper folder, are copied to `more-skills/` with their licences (MIT or Apache 2.0). Remotion's 14 skills and `disk-cleanup` have no licence that allows a copy, so `tools/get-all-skills.sh` fetches them at the checked version.
- The two vlog styles were cleaned for the public repo: no photos, friends, original trip files or song lists. Two Penang files made only to cover one person in that film were taken out, with the lines that used them. The full versions stay on the PC. On 28 December 2026 they were also backed up to the user's new private repo `my-vlog-skills`, all 93 files.
- The gallery now lists all 71 in plain words. Search finds them, and a click copies the command.

## 1 January 2027: gallery with filters and a demo for every skill

The user asked what to upgrade, thought there were too many skills, and asked which ones they do not use.

- **What is used.** 38 chats on the PC, from 15 June 2026 to 1 January 2027, were searched for skills that ran or were opened. 11 of the 71 other skills were used: `vietnam-vlog-style`, `penang-vlog-style`, `video-director`, `video-motion-craft`, `video-editing-skill`, `make-video`, `watch`, `wrangler`, `durable-objects`, `threejs-fundamentals`, `disk-cleanup`. The other 60 were not. Chats that only ran in the cloud were not counted.
- **Three ideas were offered:** switch off unused skills, show each skill in use, and add filters. The user said no to the first, because they will use Three.js and Remotion later, and yes to the other two.
- **Made:** two filters (job, and In use / New / For later / All), "Say this" and "You get" on all 109, 18 live Three.js scenes, 15 clips rendered by Remotion, 40 demos with GSAP, and demos for three cards that had none.
- **Tested in headless Chrome:** 30 checks of filters, search, empty states, copy, arrow keys, windows, saved address, reduced motion and tap size passed. All 109 demos were opened inside the page, and each one shows a picture and moves. No sideways scrolling at 320, 390, 820, 1280 and 1440 px, light and dark. Not tried on a real phone.

## Every message from the user

Word for word, in order. Tracking codes at the end of links are left out.

1. > I want a skill converter. For example, I put Instagram Reels or YouTube video or that show like tips for like animation, skill stuff. I want Claude to take it and make it a skill. And I don't know, I have a lot of skills now. So how do you think I should set it? Because I have skills for animation, I have skills for UI UX, I have skills for Claude itself. I handle it. I want it to be attractive. Maybe I can paste the link maximum so that from you do the rest.

2. > Yeah, install it for me. But what if I have another category of fields? If I just place it here for now, and you judge whatever is important. I'm gonna place all the skills on Instagram and doc files over here. I want you to categorize it all because it has dashboard, UI, UX, coding stuff, and all.

3. > I give you all permission.

   Sent while the converter was being installed. See section 10 of `HANDOVER.md` for how it was understood.

4. The Google Doc link, the reels-edit link, and Mark's "Skill drop" text. Nothing else written.

5. > Install Earshot

6. The eight Instagram links of batch 2. Nothing else written.

7. > no need cause im not content creator yet, how much?
   >
   > Also, have you prepared a platform where I can submit the TikToks and stuff, or do I still put in the chat here?

8. > make a handover and context prompt so that I can pass to another AI, since this account limit is almost full. Don't miss any context and push it to GitHub. Make no mistake.
   >
   > I want everything to be on GitHub, so I just give a prompt and it will retrieve and understand what to do everything.

9. > Push it to GitHub

10. > I made the public GitHub repository KamalHazriq/my-claude-skills: https://github.com/KamalHazriq/my-claude-skills.git
    >
    > It has only a README. Please add it to this session with add_repo, and go on with what I asked. It’s new, so push to its default branch, with no pull request.

11. > did you include all the skills that I gave to you already, like FFmpeg, captions, and the address that I use? Please insert it in the skills library.

12. > I want you to look over other chat sessions. I want you to look over what skills I have used or Claude has used to achieve what I wanted. So the skills consist of what I use and what you deem is good to be used in the future.

13. > https://github.com/Shawnchee/frontend-god-mode this skill?

14. > upgrade the ui with the frontend god mode skill too

15. > is all my skills inserted?

16. (quoting the lines about the 69 linked skills and the two vlog styles) > why not include this? so that easy for me to use

17. > Back up vlog skills

18. (about the new private repo) > It has only a README. Please add it to this session with add_repo, and go on with what I asked. It's new, so push to its default branch, with no pull request.

19. > Where is the HTML preview here now with the latest skills? Is it deployed on GitHub?

20. > Put gallery online

21. > what to upgrade? filters, more to see application , i think too much skills also new skills i input here?

22. > what skills i dont use?

23. > do number 2 and 3, and for like number 1, the one like 3JS and Remotion, I probably will use it later. Can you just let me see it? Yes, can upgrade the gallery.

24. > After this, I plan to give you all the TikToks and Instagram Reels that I have saved Claude skills. Can you do that? But not now. I'll give it later. Just prepare for it.
