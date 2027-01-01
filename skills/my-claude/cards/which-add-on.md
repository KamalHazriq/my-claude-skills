---
title: Which add-on for which job
use_when: The user asks which Claude skill, plugin or MCP server to install, or sends a "best skills" list, or a job needs a tool Claude lacks
say: Which add-on do I need to read my Notion?
get: The right skill, plugin or connector for the job, with its link
source: https://www.instagram.com/p/DhWgXotjarI/
author: "Lists by @tahasaqib_pathionai, @duncanrogoff, @theromanknox, @agenticbypunit and @madiyarbegenov"
added: 2026-12-27
---

Five "best add-ons" posts, 58 names, put into one table by job. Most jobs are already covered on this computer. All the links below were online on 27 December 2026.

## Recipe

1. Start with the job, not the list. Pick the one thing that annoys the user most this week.
2. Look in the last column first. If it is already covered, use that.
3. Install one add-on, use it on real work for a few days, then decide about the next.
4. Before installing, do the check in the card "Find a skill, then check it", and ask the user.
5. Restart Claude after installing, then ask for the job in plain words.

## Values

| Job | Add-on | On this computer |
|---|---|---|
| Real Word, Excel, PowerPoint and PDF files | [anthropics/skills](https://github.com/anthropics/skills) | Already here |
| Animation | [GSAP](https://github.com/greensock/gsap-skills), [three.js](https://github.com/CloudAI-X/threejs-skills), [motion design](https://github.com/lottiefiles/motion-design-skill), [design-dna](https://github.com/zanwei/design-dna), [genjutsu](https://github.com/AThevon/genjutsu) | All five already here |
| What people said about a topic this month | [last30days](https://github.com/mvanhorn/last30days-skill) | New. Reddit works at once, other sites need sign-ins |
| Find and fix AI-looking design | [impeccable](https://github.com/pbakaus/impeccable), or [unslop](https://github.com/heydamir/unslop), or [taste-skill](https://github.com/Leonxlnx/taste-skill) | Partly: `paint` and the card "Fix a screen that looks AI-made". Pick one, not all three |
| Colours, fonts and style for a new app | [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Partly: `design-dna`, `paint` |
| Explain something as a diagram | [archify](https://github.com/tt-a1i/archify) | New |
| Video from a sentence | [hyperframes](https://github.com/heygen-com/hyperframes) | Remotion does this. Hyperframes is free for companies of any size |
| Read X, LinkedIn, RedNote | [Agent Reach](https://github.com/Panniantong/Agent-Reach) | New, but it uses the user's own logins |
| Plan a big build first | [superpowers](https://github.com/obra/superpowers), [Google's EGM](https://github.com/google/elephant-goldfish-model), [spec-kit](https://github.com/github/spec-kit) | Try the card "Plan first, then fresh eyes" first |
| Newest docs of a code library | [context7](https://github.com/upstash/context7) | New, for coding |
| Click through a web page and test it | [playwright-mcp](https://github.com/microsoft/playwright-mcp), [chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | The Claude app has its own browser |
| See where the usage went | [ccusage](https://github.com/ccusage/ccusage) | `usage-bar` is here. `npx ccusage@latest` gives detail with nothing to install |
| Which add-ons fit one project | [claude-code-setup](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | New, by Anthropic. It only reads and advises |
| Remember earlier sessions | [claude-mem](https://github.com/thedotmack/claude-mem) | Claude keeps its own notes. This one runs all the time, updates itself and sends usage statistics unless turned off |

## Watch out

- **"Saves 50%" is an advert until someone else measures it.** [JetBrains tested two](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/): [ponytail](https://github.com/DietrichGebert/ponytail) promised 54% less code and gave 15%, with a bill about 10% lower. [caveman](https://github.com/JuliusBrussee/caveman) promised 65% and gave 8.5%.
- GitHub stars show that something is popular, not that it is good or safe.
- Every installed skill takes a little of Claude's attention. Three that do the same job are worse than one.
- "Comment and I'll send you the list" posts hide names that are free to find. Search for the job instead.
