# How the demos of the 71 other skills were made

They are in `skills/skill-converter/assets/demos/`, one per skill. You only need this folder to change the shared parts.

| Kind | Skills | Made with |
|---|---|---|
| Live 3D (`.html` and a `.webp` still) | `threejs-*` | Three.js 0.188.0. All share `assets/three.js`, built from `three.entry.js`. It gives each demo `stage()`, which sets up the camera, light and loop |
| Live 2D (`.html`) | GSAP, video, design, Cloudflare, the vlog styles, `disk-cleanup`, `sound-designer`, `frontend-god-mode` | GSAP 3.15.1. All share `assets/gsap.js`, built from `gsap.entry.js`. It gives each demo `loop()` |
| Clips (`.mp4`, 480 x 320, 4 seconds) | `remotion-*` | Rendered by Remotion 4.0.553 from `remotion/index.jsx` |

Build the shared parts again, in an empty folder outside this repo:

```bash
npm i three@0.188.0 gsap@3.15.1 esbuild@0.28.2
npx esbuild three.entry.js --bundle --minify --format=iife --legal-comments=inline --outfile=three.js
npx esbuild gsap.entry.js --bundle --minify --format=iife --legal-comments=inline --outfile=gsap.js
```

Keep the licence comments that esbuild leaves in those files.

Render the clips again: install `remotion@4.0.553`, `@remotion/bundler`, `@remotion/renderer`, `react` and `react-dom`, put `index.jsx` in `src/`, then run `EXE=<path to Chrome headless shell> node go.mjs`, or `node go.mjs remotion-maps` for one.
