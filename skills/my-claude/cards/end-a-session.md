---
title: End a session, start the next
use_when: The user says "handover prompt" or "give me all context", the usage limit is close, work moves to another chat, computer or AI, or a day of coding ends
say: Make a handover, my limit is almost full
get: Notes saved in the project, and a two line prompt for the next chat
source: own chats on this computer, July to December 2026
author: own notes
added: 2026-12-28
---

A new chat remembers nothing. Put what it needs in the project itself, so the prompt can be two lines and nothing gets lost in copying.

## Recipe

Closing list, the user's own:

```
At the end of every coding session:
- Update project documentation.
- Record architectural decisions.
- List technical debt discovered.
- Capture follow-up ideas.
- Suggest tomorrow's first task.
```

1. Write it into `HANDOVER.md` in the project, in this order: what this is, where everything lives (repo, branch, folder, live link), what works now, what to do next, decisions already made, rules the user gave, what was not tested, traps.
2. Commit and push, so the next computer sees the same files.
3. Read it as a stranger. Follow every path and command once, and fix what fails.
4. Give the user a short prompt:

```
Open [REPO OR FOLDER]. Read HANDOVER.md from start to end, then carry on as if you had
done the work yourself. Tell me in three lines where it stands and what you will do next.
```

## Watch out

- Passwords and keys never go in the file or the prompt. Say where they are kept.
- Copy the user's rules word for word. A summary softens them.
- Say what is on one computer only, such as videos or files that Git ignores.
- Write "not tested" where it is true. The next session will trust the file.
