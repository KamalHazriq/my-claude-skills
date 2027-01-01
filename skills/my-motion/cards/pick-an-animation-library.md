---
title: Which animation library to use
use_when: Starting something animated and choosing the tool: website motion, video from code, charts, 3D, drag and drop, GIF
say: Which animation library should I use for this page?
get: One pick for your job, and why
source: https://docs.google.com/document/d/1gKCfs6tiDDJ6u9COaCk8Amgn52lzJ1C0d1HvDwgH6xM/edit
author: "Free guide, list by @maxinspo. Order of use from @madiyarbegenov"
added: 2026-12-27
builds_with: remotion-best-practices, gsap-core, threejs-fundamentals, motion-design
---

A short list from a guide to 14 repos, matched to what is already installed here. Start with one library and add another only when the project needs it.

## Recipe

1. Check the installed skills first. GSAP, Remotion and three.js are already covered here and need nothing new.
2. If those do not fit, pick from the table.
3. Read the repo's own readme before using it, so the code matches the current version and not an old one from memory.
4. Check the licence before client work.
5. Open the result in a browser and watch it run before calling it done.

## Values

| You want | Use | Good to know |
|---|---|---|
| A video from code | Remotion (installed) | Free for individuals and companies up to 3 people, paid above that |
| A website that feels alive | GSAP (installed) | In React, [Motion](https://github.com/motiondivision/motion) is the other strong choice, once called Framer Motion |
| Line drawing and text effects without React | [Anime.js](https://github.com/juliangarnier/anime) | GSAP does these too |
| 3D on a page | three.js (installed) | [Lume](https://github.com/lume/lume) writes 3D as HTML tags, quicker for one simple scene |
| A maths or data explainer | [Manim](https://github.com/ManimCommunity/manim) | Python. It makes video files, not web animation |
| Graphics timed to a voice, with an editor | [Motion Canvas](https://github.com/motion-canvas/motion-canvas) | Remotion Studio overlaps with it |
| Play an After Effects file on a site | [Lottie](https://github.com/airbnb/lottie-web) | You need the exported file first |
| Things people drag, resize and rotate | [Konva](https://github.com/konvajs/konva) | For whiteboards and design editors |
| Numbers that keep changing smoothly | [Ola](https://github.com/franciscop/ola) | Live counters, cursor followers |
| Ready-made screens for an AI app | [AffectUI](https://github.com/flohoeller/affectui) | 75 free React items, plus a paid set |
| A GIF made in the browser or Node | [gifenc](https://github.com/mattdesl/gifenc) | For readmes and posts |
| Ideas for small interface moments | [ui-moments](https://github.com/guanmo-ai/ui-moments) | A gallery to look through |

The "Good to know" facts come from the guide, checked by its author on 18 December 2026. All the repos were still online on 27 December 2026. Which ones overlap with installed skills was added when this card was made.

## Order when one page needs several

Five of the installed skills work well one after the other, as shown in [this post](https://www.instagram.com/p/DgAH1s2DREU/): `design-dna` decides the look, `motion-design` decides how things should move, the `gsap-*` skills build it, `threejs-*` adds depth only if the page needs it, and `cast` or `paint` from genjutsu does the last polish. Stop as soon as it looks right.

## Watch out

- Two animation libraries moving the same element will fight. Give each its own elements.
- Left out from the guide: TweenJS (last updated December 2023), and Two.js and Shifty, which GSAP already covers.
- Installing any of these adds code from someone else, so ask first.
