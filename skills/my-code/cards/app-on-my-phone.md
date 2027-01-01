---
title: Open my app on my phone
use_when: An app runs on the user's own computer (localhost) and they want to use it on their phone, away from home too, without putting it on the internet
say: Let me open this app on my phone, away from home too
get: A private link that only your own devices can open
source: https://tailscale.com/kb/1312/serve
author: "own notes, from the net worth app"
added: 2026-12-28
---

Tailscale makes a private network between the user's own devices, so the phone can open the app and strangers cannot. It worked with the user's finance app.

## Recipe

1. Give the app a passcode first if it holds anything private.
2. Install [Tailscale](https://tailscale.com/download) on the computer and on the phone. Sign in with the **same account** on both, and turn it on.
3. Run `tailscale status`. Both devices must be in the list before you go on.
4. Choose a plain name for the computer in Tailscale's admin page, such as `laptop`. The name becomes public in the next step.
5. Turn on HTTPS certificates in the admin page, under DNS.
6. Start the finished build of the app, one server on one port. Then, with your port:

```bash
tailscale serve --bg 8787
```

7. Open the `https://….ts.net` address it prints on the phone, and add it to the home screen.

To stop sharing:

```bash
tailscale serve reset
```

## Watch out

- "tailscale is not recognized" just after installing means the terminal is old. Open a new one.
- The computer must be on and awake, with the app running.
- `serve` is private. `funnel` is public. Never use `funnel` for personal data.
- HTTPS puts the computer's name in a public list for good. That is why step 4 comes first.
- For a page with nothing private in it, GitHub Pages is simpler and works with the computer off.
