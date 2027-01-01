---
title: Glowing keyword, letter by letter
use_when: A talking clip or title needs one key word to arrive with feeling, warm and cinematic, on the exact word that is said
say: Make the word "home" glow in, letter by letter
get: One warm key word that forms as it is said
source: https://github.com/ryansimmpson/reels-edit/tree/main/skills/glowing-keywords
author: "@ryansimmpson"
added: 2026-12-27
builds_with: gsap-timeline, remotion-captions
---

A small plain line types word by word. Under it, one heavy lowercase word forms letter by letter, each letter growing from a soft blurred dot into a sharp glowing shape. It finishes forming just as the word is finished being said.

## Recipe

1. Split the line in two: the lead-in words (small) and the one word that carries the meaning (big).
2. Show the lead words one at a time on their spoken times.
3. Start the big word when it is spoken. Bring each letter in from a small blurred dot.
4. Set the time between letters so the last letter lands as the word ends.
5. While it is up, let the pair slide a few pixels and grow slightly.
6. Send it out as a sideways smear when the next word starts. The next lead line can already be typing.
7. Change the big word every 1.5 to 2.5 s, not on every phrase.

## Values

| What | Value (1080 x 1920) | From |
|---|---|---|
| Lead line | 56 px, weight 500 | written |
| Key word | 160 to 230 px, weight 800, lowercase | written |
| Each letter | scale .28 to 1, blur 14px to 0, .2 s, power2.out | written, from its code |
| Between letters | .03 s quick word, .05 to .07 normal, .085 slow | written |
| Drift | 18 px right and 1.035 scale while it is up | written, from its code |
| Exit | 70 px right, blur 18px, .24 s, power2.in | written, from its code |
| Place | on the wall above the head, never on the face | written |

## Code

```js
letters.forEach((l, i) => tl.fromTo(l,
  { opacity:0, scale:.28, filter:"blur(14px)" },
  { opacity:1, scale:1, filter:"blur(0px)", duration:.2, ease:"power2.out" }, start + i * gap));
tl.to(word, { x:70, scaleX:1.1, opacity:0, filter:"blur(18px)", duration:.24, ease:"power2.in" }, out);
```

```css
.key{ color:#fff; text-shadow:0 0 .12em #fff8, 0 0 .5em #ffb27a99 }
```

## Watch out

- Measure the finished word before trusting a font size. Long words run under the like button.
- Keep a proper space between letters while they are blurred, or they read as one smudge.
- Weak words such as "things" do not deserve this. Pick the number, the name or the claim.
- For screen readers on a website, keep the whole word in `aria-label` and hide the split letters.
