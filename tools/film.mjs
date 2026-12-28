// Films demos in real time with headless Chrome, so you can look at what the user will see.
// Needs Node 22 or newer and Chrome. Set CHROME to the program's path if it is not in the usual Windows place.
//
//   Several demos side by side, 360x240 each, four to a row: 12 pictures, one every 400 ms
//     node tools/film.mjs OUT 12 400 card1.html card2.html
//
//   A whole page such as the gallery: width, height, a script to run first (or 1), number of pictures (700 ms apart)
//     node tools/film.mjs OUT page skills/my-skill-gallery.html 1440 1200 1 12
//
//   Then make one strip to look at (keep OUT outside the repo):
//     ffmpeg -y -loglevel error -i OUT/f%02d.png -vf "tile=2x6" -frames:v 1 OUT/all.png
import { spawn } from "node:child_process";
import { readFileSync, writeFileSync, mkdirSync, rmSync, mkdtempSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { pathToFileURL } from "node:url";
const [out, mode, ...rest] = process.argv.slice(2);
mkdirSync(out, { recursive: true });
const prof = mkdtempSync(join(tmpdir(), "film-"));
let W = 1440, H = 480, url, js;
if (mode === "page") { url = pathToFileURL(resolve(rest[0])).href; W = +rest[1]; H = +rest[2]; js = rest[3]; }
else {
  const f = rest.slice(1).map(p => `<iframe sandbox="allow-scripts" width="360" height="240" style="border:0" srcdoc="${readFileSync(p, "utf8").replace(/&/g, "&amp;").replace(/"/g, "&quot;")}"></iframe>`);
  const page = join(out, "harness.html"); H = 240 * Math.ceil(f.length / 4);
  writeFileSync(page, `<!DOCTYPE html><meta charset=utf-8><body style="margin:0;display:grid;grid-template-columns:repeat(4,360px)">${f.join("")}`);
  url = pathToFileURL(resolve(page)).href;
}
const chrome = spawn(process.env.CHROME || "C:/Program Files/Google/Chrome/Application/chrome.exe", ["--headless=new", "--remote-debugging-port=9333", `--user-data-dir=${prof}`, "--no-first-run", `--window-size=${W},${H}`, ...(process.platform === "linux" ? ["--no-sandbox"] : []), "about:blank"], { stdio: "ignore" });
const w = ms => new Promise(r => setTimeout(r, ms));
let tab; for (let i = 0; i < 40 && !tab; i++) { await w(250); try { tab = (await (await fetch("http://127.0.0.1:9333/json")).json()).find(t => t.type === "page"); } catch {} }
const ws = new WebSocket(tab.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
let id = 0; const wait = {}, errs = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id) wait[m.id]?.(m.result); else if (m.method === "Runtime.exceptionThrown") errs.push(m.params.exceptionDetails.exception?.description?.slice(0, 200)); };
const cdp = (method, params = {}) => new Promise(r => { wait[++id] = r; ws.send(JSON.stringify({ id, method, params })); });
await cdp("Runtime.enable"); await cdp("Page.enable");
await cdp("Emulation.setDeviceMetricsOverride", { width: W, height: H, deviceScaleFactor: 1, mobile: false });
await cdp("Page.navigate", { url }); await w(mode === "page" ? 2500 : 600);
if (js) { console.log("js:", JSON.stringify((await cdp("Runtime.evaluate", { expression: js, returnByValue: true, awaitPromise: true })).result?.value)); await w(1500); }
const n = mode === "page" ? +(rest[4] || 1) : +mode, every = mode === "page" ? 700 : +rest[0], t0 = Date.now();
for (let i = 0; i < n; i++) { await w(Math.max(0, t0 + i * every - Date.now())); writeFileSync(join(out, `f${String(i).padStart(2, "0")}.png`), Buffer.from((await cdp("Page.captureScreenshot", { format: "png" })).data, "base64")); }
console.log(n, "frames,", errs.length ? "ERRORS: " + errs.join(" | ") : "no script errors");
await cdp("Browser.close").catch(() => {}); await w(600); chrome.kill();
try { rmSync(prof, { recursive: true, force: true }); } catch {}
process.exit(0);
