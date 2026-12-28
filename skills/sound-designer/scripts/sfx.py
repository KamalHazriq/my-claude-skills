# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Find, make, measure and place sound effects on a finished video. Needs ffmpeg.

  sfx.py check                                     what is available on this computer
  sfx.py search "soft pop" --out sfx/01 [--n 3] [--max 2]     free sounds, with their licences
  sfx.py make pop|click|tick|ding|thump|whoosh|riser --out sfx/01/made.wav [--len S] [--pitch 1.0]
  sfx.py measure FILE...                           length, hits, peak, clipping, tail (numbers, not listening)
  sfx.py mix VIDEO cues.json --out final.mp4       places the sounds, keeps the original sound under them

cues.json: [{"t": 4.0, "what": "title pops in", "file": "sfx/01/x.wav",
             "align": "hit" | "peak" | "end", "hit": 1, "len": 0.6, "db": -6}, ...]
  t      second in the video the sound belongs to
  align  hit: the sound starts there (pops, clicks). peak: its loudest point is there (whooshes). end: it stops there (risers)
  hit    which sound to use when a file holds several (see measure). len: cut it to this many seconds
  from   where it came from, for sounds that search did not download, e.g. "made with Earshot"
  db     loudness against the voice. -6 by default, never above -3 while someone is talking
"""
import argparse, json, re, shutil, subprocess, sys, urllib.error, urllib.parse, urllib.request
from pathlib import Path
import numpy as np

SR = 48000
API = "https://api.openverse.org/v1/audio/"
UA = {"User-Agent": "sfx-finder/1.0"}
FREE = {"cc0": "CC0", "pdm": "Public domain", "by": "CC BY"}


def die(msg):
    sys.exit("FAILED: " + msg)


def run(cmd, data=None):
    p = subprocess.run(cmd, input=data, capture_output=True)
    if p.returncode:
        die(" ".join(map(str, cmd[:2])) + ": " + p.stderr.decode("utf-8", "replace").strip()[-400:])
    return p


def load(path, ch=1):
    raw = run(["ffmpeg", "-v", "error", "-i", str(path), "-vn", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-"]).stdout
    a = np.frombuffer(raw, np.float32).copy()
    return a.reshape(-1, ch) if ch > 1 else a


def save(path, a):
    ch = 1 if a.ndim == 1 else a.shape[1]
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", str(ch), "-ar", str(SR), "-i", "-", "-c:a", "pcm_s24le", str(path)],
        a.astype(np.float32).tobytes())


def db(x):
    return 20 * np.log10(max(float(x), 1e-7))


def env(a, ms=10):
    n = int(SR * ms / 1000)
    a = np.pad(a, (0, -len(a) % n))
    return np.sqrt((a.reshape(-1, n) ** 2).mean(1))


def hits(a):
    """The separate sounds inside one file, as (start, length) in seconds."""
    e = env(a, 5)
    if not len(e) or e.max() < 1e-5:
        return []
    top, out, on, quiet = e.max(), [], None, 0
    for i, v in enumerate(e):
        if on is None:
            if v > top * 0.1:                      # -20 dB: a sound begins
                on, quiet = max(0, i - 1), 0
        else:
            quiet = quiet + 1 if v < top * 0.0126 else 0   # under -38 dB for 40 ms: it is over
            if quiet >= 8:
                out.append((on * .005, (i - 7 - on) * .005)); on = None
    if on is not None:
        out.append((on * .005, (len(e) - on) * .005))
    return out


def measure(path):
    a = load(path)
    h = hits(a)
    if not h:
        return {"file": str(path), "problem": "silent"}
    s, n = h[0]
    x = a[int(s * SR):int((s + n) * SR)]
    e = env(x, 5)
    spec = np.abs(np.fft.rfft(x * np.hanning(len(x)))) if len(x) > 64 else np.ones(33)
    f = np.fft.rfftfreq(len(x), 1 / SR) if len(x) > 64 else np.ones(33)
    bad = []
    if (np.abs(a) >= .999).sum() > 8: bad.append("clipped")
    if n > 2: bad.append("longer than 2 s")
    if len(h) > 1: bad.append(f"{len(h)} sounds in one file, choose one with hit")
    return {"file": str(path), "seconds": round(len(a) / SR, 2), "hits": [[round(p, 3), round(q, 3)] for p, q in h[:8]],
            "loudest_at": round(int(e.argmax()) * .005, 3), "peak_db": round(db(np.abs(a).max()), 1),
            "brightness_hz": int((spec ** 2 * f).sum() / max((spec ** 2).sum(), 1e-9)), "notes": bad}


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:40] or "sound"


def get(url, limit=8_000_000):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        b = r.read(limit + 1)
    if len(b) > limit:
        raise ValueError("file too large")
    return b


def search(q, out, n, longest):
    # Freesound only: the other sources in Openverse return music and people SAYING the words.
    url = API + "?" + urllib.parse.urlencode({"q": q, "source": "freesound", "license": ",".join(FREE), "page_size": 20})
    try:
        found = json.loads(get(url))["results"]
    except urllib.error.HTTPError as e:
        if e.code == 429: die("Openverse is limiting requests right now. Wait, use sounds you have, or run: sfx.py make")
        die(f"Openverse answered {e.code}")
    except OSError as e:
        die(f"Openverse could not be reached ({e})")
    ok = [r for r in found if r.get("license") in FREE and 40 <= (r.get("duration") or 0) <= longest * 1000
          and str(r.get("url", "")).startswith("https://cdn.freesound.org/")]
    words = set(slug(q).split("-"))
    ok.sort(key=lambda r: -len(words & set(slug(r["title"]).split("-"))))
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    book = out / "sources.json"
    known = json.loads(book.read_text("utf-8")) if book.exists() else {}
    got = 0
    for r in ok:
        if got == n: break
        sid = r["foreign_landing_url"].rstrip("/").split("/")[-1]
        f = out / f"{slug(r['title'])}-{slug(sid)}.wav"
        try:
            run(["ffmpeg", "-v", "error", "-y", "-i", "-", "-vn", "-ac", "1", "-ar", str(SR), str(f)], get(r["url"]))
        except (OSError, ValueError) as e:
            print(f"skipped {r['title']}: {e}"); continue
        lic = FREE[r["license"]] + (" " + r["license_version"] if r["license"] == "by" else "")
        known[f.name] = {"title": r["title"], "by": r["creator"], "license": lic, "license_url": r["license_url"],
                         "link": r["foreign_landing_url"], "from": "Openverse / Freesound"}
        book.write_text(json.dumps(known, indent=1, ensure_ascii=False), "utf-8")
        got += 1
        m = measure(f)
        print(json.dumps({"title": r["title"], "license": lic, **m}, ensure_ascii=False))
    print(f"\n{got} of {n} wanted, from {len(found)} results ({len(ok)} short enough and free to use)")
    if got < n: print("Try a plainer word: the object or action itself, such as 'cork pop', 'mouse click', 'swish'.")


def band(x, freqs, q):
    """Band-pass whose centre moves, one value of freqs per sample."""
    g = 2 * np.sin(np.pi * np.clip(freqs, 30, SR / 7) / SR)
    lo = bd = 0.0
    y = np.empty_like(x)
    for i in range(len(x)):
        lo += g[i] * bd; hi = x[i] - lo - q * bd; bd += g[i] * hi; y[i] = bd
    return y


def make(kind, length, pitch, seed=1):
    r = np.random.default_rng(seed)
    L = length or {"pop": .12, "click": .06, "tick": .04, "ding": 1.1, "thump": .35, "whoosh": .55, "riser": 1.2}[kind]
    n = int(L * SR); t = np.arange(n) / SR; p = t / L
    sweep = lambda a, b, k: np.sin(2 * np.pi * np.cumsum(b + (a - b) * np.exp(-t * k)) * pitch / SR)
    if kind == "pop": a = sweep(950, 320, 55) * np.exp(-t * 38) + .15 * r.normal(size=n) * np.exp(-t * 400)
    elif kind == "click":
        a = band(r.normal(size=n), np.full(n, 2600. * pitch), .35) * np.exp(-t * 260)
        k = int(.028 * SR); a[k:] += .45 * a[:n - k]
    elif kind == "tick": a = band(r.normal(size=n), np.full(n, 4200. * pitch), .2) * np.exp(-t * 300)
    elif kind == "ding": a = sum(g * np.sin(2 * np.pi * f * pitch * t) * np.exp(-t * d) for f, g, d in ((1046, 1, 4.5), (2093, .4, 7), (3140, .2, 11), (5650, .08, 20)))
    elif kind == "thump": a = sweep(130, 46, 22) * np.exp(-t * 11) + .1 * r.normal(size=n) * np.exp(-t * 220)
    elif kind == "whoosh":
        c = (350 + 2300 * np.sin(np.pi * p ** .8) ** 2) * pitch
        a = band(band(r.normal(size=n), c, .9), c, .9) * np.sin(np.pi * p ** .75) ** 2.4
    else:
        c = (260 + 4200 * p ** 2.2) * pitch
        a = band(band(r.normal(size=n), c, .7), c, .7) * p ** 2.2
    k = int(.004 * SR); a[-k:] *= np.linspace(1, 0, k); a[:48] *= np.linspace(0, 1, 48)
    return a / np.abs(a).max() * .7


def mix(video, cuefile, out):
    video, out, base = Path(video), Path(out), Path(cuefile).resolve().parent
    if out.resolve() == video.resolve(): die("write to a new file, so the original stays as it is")
    probe = json.loads(run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,avg_frame_rate:format=duration", "-of", "json", str(video)]).stdout)
    v = next((s for s in probe["streams"] if s["codec_type"] == "video"), None)
    if not v: die("no picture in " + str(video))
    a, b = map(int, v["avg_frame_rate"].split("/")); fps = a / b if b else 30
    dur = float(probe["format"]["duration"]); N = int(dur * SR)
    if any(s["codec_type"] == "audio" for s in probe["streams"]):
        bed = load(video, 2)[:N]; bed = np.pad(bed, ((0, N - len(bed)), (0, 0)))
    else:
        bed = np.zeros((N, 2), np.float32)
    level = env(bed.mean(1), 50)
    loud = level[level > 10 ** (-45 / 20)]
    ref = db(np.median(loud)) if len(loud) else -20.0
    cues = sorted(json.loads(Path(cuefile).read_text("utf-8-sig")), key=lambda c: c["t"])
    stem, rows, warn, credits, last = np.zeros(N, np.float32), [], [], [], None
    for c in cues:
        t, what = float(c["t"]), c.get("what", "")
        if not c.get("file"):
            rows.append((t, what, "left silent", c.get("why", ""), "")); continue
        f = Path(c["file"]); f = f if f.is_absolute() else base / f
        if not f.exists(): die(f"{t:.2f}s: no such file {f}")
        x = load(f); h = hits(x)
        if not h: die(f"{t:.2f}s: {f.name} is silent")
        s, n = h[min(int(c.get("hit", 1)), len(h)) - 1]
        if c.get("align", "hit") != "hit":         # a whoosh or riser swells in: keep its quiet beginning
            e = env(x, 5); i = int(s / .005)
            while i > 0 and e[i - 1] > e.max() * .006: i -= 1
            n += s - i * .005; s = i * .005
        n = min(n + .03, float(c.get("len", n + .03)))
        x = x[int(s * SR):int((s + n) * SR)].copy()
        k = min(len(x) // 3, int(.03 * SR)); x[-k:] *= np.linspace(1, 0, k)
        align = c.get("align", "hit")
        lead = {"hit": 0, "peak": int(env(x, 5).argmax()) * .005, "end": len(x) / SR}.get(align)
        if lead is None: die(f"{t:.2f}s: align must be hit, peak or end")
        want = float(c.get("db", -6))
        i = int((t - lead) * SR)
        if i < 0: x, i = x[-i:], 0
        x = x[:max(0, N - i)]
        if len(x) < 48: warn.append(f"{t:.2f}s {what}: outside the video, not placed"); continue
        here = level[i // 2400:(i + len(x)) // 2400 + 1]
        talk = here.size and db(here.max()) > ref - 12
        if talk and want > -3: warn.append(f"{t:.2f}s {what}: turned down to -3, the voice is playing there"); want = -3
        x *= 10 ** ((ref + want - db(env(x, 25).max())) / 20)
        stem[i:i + len(x)] += x
        if last and t - last[0] < .5: warn.append(f"{last[0]:.2f}s and {t:.2f}s are under half a second apart: keep the stronger one")
        if last and last[1] == (f, c.get("hit", 1)): warn.append(f"{t:.2f}s: same sound as the one before, use another take")
        last = (t, (f, c.get("hit", 1)))
        src = f.parent / "sources.json"
        info = json.loads(src.read_text("utf-8")).get(f.name, {}) if src.exists() else {}
        made = "made" in c.get("from", "")
        rows.append((t, what, info.get("title", f.stem), info.get("from") or c.get("from", "own file"),
                     f"{info['license']}, by {info['by']}, {info['link']}" if info.get("link")
                     else info.get("license") or ("free to use, no credit needed" if made else "ask the user")))
        if info.get("license", "").startswith("CC BY"):
            credit = f'"{info["title"]}" by {info["by"]}, {info["license"]}, {info["link"]} (edited)'
            if credit not in credits: credits.append(credit)
        early = i / SR + lead - t
        if abs(early) > 1 / fps: warn.append(f"{t:.2f}s {what}: lands {early * 1000:+.0f} ms off, there is no room before it")
    total = bed + stem[:, None]
    out.parent.mkdir(parents=True, exist_ok=True)
    wav = out.with_name(out.stem + "_effects_only.wav"); save(wav, stem)
    tmp = out.with_name(out.stem + "_mix_tmp.wav"); save(tmp, total)
    run(["ffmpeg", "-v", "error", "-y", "-i", str(video), "-i", str(tmp), "-map", "0:v:0", "-map", "1:a", "-c:v", "copy",
         "-af", "alimiter=limit=0.87:level=false:attack=2:release=60", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(out)])
    tmp.unlink()
    md = ["| Time | Moment | Sound | From | Licence and credit |", "|---|---|---|---|---|"]
    md += [f"| {int(t // 60)}:{t % 60:05.2f} | " + " | ".join(str(x).replace("|", "/") for x in r) + " |" for t, *r in rows]
    if credits: md += ["", "Credits to paste in the description:", "", *["- " + c for c in credits]]
    rep = out.with_name(out.stem + "_sounds.md"); rep.write_text("\n".join(md) + "\n", "utf-8")

    def lufs(f):
        e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True).stderr.decode("utf-8", "replace")
        g = lambda k: (re.findall(k + r":\s+(-?[\d.]+|-inf)", e) or ["?"])[-1]
        return f"{g('I')} LUFS, peak {g('Peak')} dB"
    print("\n".join(md))
    print(f"\nbefore: {lufs(video) if len(loud) else 'no sound'}\nafter:  {lufs(out)}\nvoice/music level used as reference: {ref:.1f} dB")
    print("\n".join(["\nLOOK AT:"] + ["- " + w for w in warn]) if warn else "\nno timing or level problems found")
    print(f"\nvideo:  {out}\neffects only: {wav}\ntable:  {rep}")


def check():
    say = lambda n, ok, more: print(f"{'yes' if ok else 'NO ':3}  {n}: {more}")
    say("ffmpeg", shutil.which("ffmpeg") and shutil.which("ffprobe"), "needed for everything")
    say("Earshot", shutil.which("earshot"), "lets Claude listen to a sound. https://github.com/Leonxlnx/earshot")
    root = Path(__file__).resolve().parents[2]
    say("Real SFX", (root / "real-sfx" / "SKILL.md").exists(), "finds the moments and places sounds. https://github.com/Clipwing/skills")
    try:
        get(API + "?q=click&page_size=1"); say("Openverse", True, "free sound search")
    except Exception as e:
        say("Openverse", False, f"free sound search ({e})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="do", required=True)
    s.add_parser("check")
    q = s.add_parser("search"); q.add_argument("words"); q.add_argument("--out", required=True); q.add_argument("--n", type=int, default=3); q.add_argument("--max", type=float, default=2)
    m = s.add_parser("make"); m.add_argument("kind", choices=["pop", "click", "tick", "ding", "thump", "whoosh", "riser"]); m.add_argument("--out", required=True)
    m.add_argument("--len", type=float); m.add_argument("--pitch", type=float, default=1); m.add_argument("--seed", type=int, default=1)
    e = s.add_parser("measure"); e.add_argument("files", nargs="+")
    x = s.add_parser("mix"); x.add_argument("video"); x.add_argument("cues"); x.add_argument("--out", required=True)
    a = p.parse_args()
    if a.do == "check": check()
    elif a.do == "search": search(a.words, a.out, a.n, a.max)
    elif a.do == "make":
        save(a.out, make(a.kind, a.len, a.pitch, a.seed)); print(json.dumps(measure(a.out)))
        book = Path(a.out).parent / "sources.json"
        known = json.loads(book.read_text("utf-8")) if book.exists() else {}
        known[Path(a.out).name] = {"title": a.kind, "from": "made with code", "license": "free to use, no credit needed"}
        book.write_text(json.dumps(known, indent=1, ensure_ascii=False), "utf-8")
    elif a.do == "measure": [print(json.dumps(measure(f), ensure_ascii=False)) for f in a.files]
    else: mix(a.video, a.cues, a.out)
