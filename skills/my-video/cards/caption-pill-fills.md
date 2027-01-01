---
title: Caption pill fills as you speak
use_when: Captions for a faceless explainer, app demo or screen recording on a light background, clean and friendly instead of loud
say: Add the caption pill to my app demo
get: A white pill where each word turns black as it is said
source: https://www.instagram.com/reel/Der2L0-T376/
author: "@auraguy.ai"
added: 2026-12-27
builds_with: remotion-captions, remotion-markup
---

One white pill with a thin black line around it. The whole phrase is there from the start in grey, and each word turns black when it is said. The word that matters turns orange instead, so people can read ahead and still follow the voice.

## Recipe

1. Put two to five words in one pill, with each word's start time.
2. Show the pill with the first word already dark and the rest grey.
3. Change each word's colour on the moment it is said. Colour only: no size, no jump.
4. Pick one key word per pill, two if they belong together, like "1.4 million". Those turn orange and stay orange.
5. Fade the whole pill out, and bring the next one in at the same place. Its width follows the words.
6. Keep it at one height for the whole video, below the picture and above the app's buttons.

## Values

| What | Value (1080 wide) | From |
|---|---|---|
| Text | about 56 px, weight 700, Inter or similar | measured |
| Pill | white, about 107 px high, corners about 24 px | measured |
| Line around it | 4 px, near black | measured |
| Space left and right | about 36 px | measured |
| Colours | waiting #8a857c, said #111111, key word #dd7a52 | measured |
| In and out | about .1 s, from 97% size | measured |
| One pill stays | about 1 to 1.4 s | measured |
| Height on screen | about 77% down | measured |
| Shadow | soft, straight down | seen on screen |

## Code

```css
.pill{ background:#fff; border:4px solid #111; border-radius:24px; padding:.35em .65em;
       font:700 56px Inter,sans-serif; letter-spacing:-.01em; box-shadow:0 14px 30px #0002; white-space:nowrap }
.pill b{ font-weight:inherit; color:#8a857c }
.pill b.said{ color:#111 } .pill b.key.said{ color:#dd7a52 }
```

```jsx
// Remotion: words = [{ text, from, key }] with from in frames
{words.map(w => <b key={w.from} className={(w.key ? "key " : "") + (frame >= w.from ? "said" : "")}>{w.text} </b>)}
```

## Watch out

- Made for light, calm backgrounds. Over busy footage the pill covers too much.
- Do not animate the colour change. In a fast sentence it falls behind the voice.
- If everything is orange, nothing is. Some pills should have no key word at all.
