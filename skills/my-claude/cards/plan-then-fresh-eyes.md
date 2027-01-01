---
title: Plan first, then fresh eyes
use_when: Before building an app, a big feature, a long video or anything that takes more than an hour, or when a plan looks finished
say: Plan this app, then have a fresh Claude check the plan
get: A plan with its gaps found by a Claude that has not seen the chat
source: https://github.com/google/elephant-goldfish-model
author: "Google's Elephant-Goldfish Model, found through @agenticbypunit. Planning prompt from @duncanrogoff"
added: 2026-12-27
---

The Claude that wrote a plan cannot see what is missing, because it still remembers the whole chat. A second Claude that knows nothing except the plan finds the holes in minutes. Google calls them the elephant, who remembers everything, and the goldfish, who remembers nothing.

## Recipe

1. Start with a talk, not with code: "Brainstorm this app idea with me, then write the spec before any code."
2. Write the plan in one file: what it is, who it is for, what it must do, what it will not do, and how we will know that it works.
3. Give only that file to a helper with an empty memory. Do not explain anything. If it needs an explanation, the plan needs a sentence.
4. Ask the helper three things: say back what this builds, list every question you would have to ask, and list what could go wrong.
5. Fix the plan, then use a new helper, not the same one. Stop when the questions are small, usually after two rounds.
6. Show the user the plan and the choices that are really theirs. Build after the yes.
7. When it is built, let another fresh helper compare the result with the plan.

## Values

| What | Value | From |
|---|---|---|
| Real example | author and Claude both said "ready", fresh reviewers found 11 problems | written |
| Rounds | two, three for something large | filled in |
| Length of the plan | one to two pages | filled in |

## Code

```text
You have not seen this project before. Read only plan.md.
1. In three sentences, what will be built, and for whom?
2. List every question you would need answered before you could build it.
3. List what is missing, unclear or contradictory, worst first. Quote the line.
Do not fix anything and do not be polite.
```

## Watch out

- Use a real fresh helper (a subagent or a new session). "Pretend you have not seen this" does not work.
- A good plan does not replace testing. In Google's own example, a later code review still found two more mistakes.
- For a small change this is too much. Just do it and check it.
- The full version is a free plugin with many steps, made for software teams. This card is the part most people need.
