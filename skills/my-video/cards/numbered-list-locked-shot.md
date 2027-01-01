---
title: Numbered list over one locked shot
use_when: Making a "5 tools", "7 tips" or any list reel with someone talking, and it should hold people to the last item
say: Make a "5 tools" reel from this one shot
get: Numbers on screen from the start, and names that fill in one by one
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/numbered-list-overlay
author: "@ryansimmpson, light version from @aidendjohnston"
added: 2026-12-27
builds_with: video-edit, remotion-markup
---

All the numbers are on screen from the first frame, but the names are missing. Viewers can see how much is left, so they wait for the blanks to fill. Everything else holds still, which makes each new card feel big.

## Recipe

1. Use one crop for the whole reel. No zooms, no transitions, no captions.
2. From frame one, show a title and every number above the head, with the names empty.
3. When an item is named, do three things on the same frame: cut to that take, light up its name in amber, and remove the old card.
4. Raise the new card over the chest, then leave it completely still until the next item.
5. Make every card look different from the one before: big words, two logos, a photo, a number. The variety carries a locked shot.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Length | 5 to 10 items in 15 to 45 s, about 2 s each | written |
| Title | 46 px, weight 600, baseline at y 308 | written |
| List | 31 to 33 px, 45 to 49 px steps, two columns from five items up | written |
| Live item colour | #eea963, everything else white | written |
| Card | 700 x 394, below the chin, ends above y 1590 | written |
| Card move | up 64 px in .41 s, fade in .29 s, both ease-out cubic | written |
| Old card | gone in one frame, no fade | written |
| Swap to first word | .12 s | written |
| Sound | -14 LUFS voice, soft bed at -28 LUFS, no effects on swaps | written |

## Code

```css
.card{ animation: up .41s cubic-bezier(.33,1,.68,1), in .29s cubic-bezier(.33,1,.68,1) }
@keyframes up{ from{ transform:translateY(64px) } }
@keyframes in{ from{ opacity:0 } }
.item.live{ color:#eea963 }
```

## Light version

For a list where every point needs explaining, skip the full list. Show only a label like "2: Rough cut" above the head when the point starts, and take it away after 1.2 to 2 s. White bold text on a near-black box with small round corners, about 26% down, tilted 3 degrees, left and right in turn. Measured in [this Reel](https://www.instagram.com/p/DegOQG6Tydw/). Seven points fit in 68 s this way, and captions can stay on.

## Watch out

- It needs a dark or plain wall behind the list. On a bright wall the words disappear.
- Keep names to two to four words. Over about 24 characters they run into the second column.
- Start the first card three frames into its move, so the reel does not open on an empty chest.
- Text under about 24 px on a card cannot be read on a phone.
