# /// script
# requires-python = ">=3.10"
# dependencies = ["yt-dlp[default,curl-cffi]"]
# ///
"""Work through a big pile of saved links without losing the place.

  uv run pile.py add FILE_OR_LINK...      put links on the pile: pasted links, a text file, or the export from Instagram
                                          or TikTok (.json, .html or .zip). Doubles and links that are done are left out
  uv run pile.py peek [--n 40]            read the caption of the next ones, without downloading the video
  uv run pile.py list [waiting]           show the pile: number, who, length, caption
  uv run pile.py skip 3 7 12 --why "..."  not useful, or not about this
  uv run pile.py next [--n 10]            the links for the next round, ready for grab.py
  uv run pile.py done 4 9 --became card-name

The pile is kept in ~/.claude/skill-pile.json. It shows what the user saves, so it stays on their computer and never goes
in the public repo. From an export, only the saved part is read: not messages, likes or history.
"""
import argparse, io, json, re, sys, time, zipfile
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"https?://(?:[\w-]+\.)*(?:instagram\.com|tiktok\.com|tiktokv\.com|youtube\.com|youtu\.be)/[^\s\"'<>\\)\]]+")
KEYS = [r"instagram\.com/(?:[^/]+/)?(?:p|reels?|tv)/([\w-]+)", r"tiktok(?:v)?\.com/.*?/(?:video|photo)/(\d+)", r"(?:v[mt]\.tiktok\.com|tiktok\.com/t)/(\w+)",
        r"(?:youtu\.be/|youtube\.com/(?:shorts/|watch\?(?:.*&)?v=))([\w-]{11})"]
SAVED = re.compile(r"saved|favou?rite", re.I)
PRIVATE = re.compile(r"like|history|message|chat|comment|search|follow", re.I)   # TikTok calls its likes ItemFavoriteList


def key(url):
    return next((m[1] for k in KEYS if (m := re.search(k, url))), None)


def plain(url, k):
    """TikTok's export writes tiktokv.com/share links, which the reader does not know."""
    return f"https://www.tiktok.com/@_/video/{k}" if "tiktokv.com" in url else url.rstrip(".,;")


def walk(x, group="", inside=False):
    """Links in an export, in order, with the name of the collection they are in."""
    if isinstance(x, dict):
        names = [v.get("value") if isinstance(v, dict) else v for k, v in x.items() if k.lower() == "name"]
        if names and not LINK.search(json.dumps(x).replace("\\/", "/")):
            yield None, str(names[0])
        for k, v in x.items():
            if PRIVATE.search(k):
                continue
            yield from walk(v, group, inside or bool(SAVED.search(k)))
    elif isinstance(x, list):
        for v in x:
            for url, g in walk(v, group, inside):
                if url is None:
                    group = g
                else:
                    yield url, g or group
    elif isinstance(x, str) and inside:
        for url in LINK.findall(x):
            yield url, group


def read(name, data):
    """One file: an export is read only where the saved links are, anything else is read whole."""
    text = data.decode("utf-8-sig", "replace")
    if name.lower().endswith(".json"):
        return [(u, g) for u, g in walk(json.loads(text), inside=bool(SAVED.search(Path(name).name))) if u]
    return [(u, "") for u in LINK.findall(text.replace("&amp;", "&"))]


def links(source):
    p = Path(source).expanduser()
    if "://" in source:
        return read("pasted", source.encode())
    if not p.exists():
        sys.exit(f"FAILED: there is no file {p}")
    if p.suffix.lower() != ".zip":
        return read(p.name, p.read_bytes())
    found = []
    with zipfile.ZipFile(io.BytesIO(p.read_bytes())) as z:
        for n in z.namelist():
            base = Path(n).name
            # TikTok puts everything in one user_data file; walk() opens only its favourites.
            if base.lower().endswith((".json", ".html", ".txt")) and (SAVED.search(base) and not PRIVATE.search(base) or re.search(r"user_data.*\.json$", base, re.I)):
                found += read(base, z.read(n))
    return found


def done_before():
    files = [*ROOT.glob("*/cards/*.md"), *ROOT.glob("*/SKILL.md"), ROOT.parent / "HISTORY.md",
             Path.home() / "Documents/CODING/my-claude-skills/HISTORY.md"]
    text = "\n".join(f.read_text(encoding="utf-8", errors="replace") for f in files if f.exists())
    return {k for u in LINK.findall(text) if (k := key(u))}


def line(i):
    s = i["state"] + (f": {i['note']}" if i.get("note") else "")
    return f"{i['n']:>4}  {s:<9} {('@' + i['by']) if i.get('by') else '-':<22} {i.get('long', ''):>6}  {i.get('about') or i['url']}" + (f"  [{i['group']}]" if i.get("group") else "")


def peek(items, n, browser, pause):
    import yt_dlp
    from yt_dlp.networking.impersonate import ImpersonateTarget
    quiet = type("Q", (), {k: lambda self, m: None for k in ("debug", "info", "warning", "error")})()
    opts = {"quiet": True, "no_warnings": True, "logger": quiet, "ignore_no_formats_error": True, "noplaylist": True,
            "impersonate": ImpersonateTarget("chrome"), "socket_timeout": 20}
    if browser:
        opts["cookiesfrombrowser"] = (browser,)
    bad, have = 0, {i["key"]: i for i in items}
    for i in [i for i in items if i["state"] == "waiting" and not i.get("seen")][:n]:
        try:
            with yt_dlp.YoutubeDL(opts) as y:
                d = y.extract_info(i["url"], download=False, process=False) or {}
            if d.get("_type") == "url":     # a short link
                with yt_dlp.YoutubeDL(opts) as y:
                    d = y.extract_info(d["url"], download=False, process=False) or {}
            real = key(d.get("webpage_url") or "") or i["key"]
            i.update(seen=True, by=d.get("channel") or d.get("uploader_id") or d.get("uploader") or "",
                     about=re.sub(r"\s+", " ", d.get("description") or d.get("title") or "(no caption)")[:220],
                     long=f"{int(d['duration']) // 60}:{int(d['duration']) % 60:02d}" if d.get("duration") else "")
            if real != i["key"] and (real in have or real in done_before()):
                i.update(state="skipped", note="double")
            have[real] = i
            bad = 0
        except Exception as e:
            why = re.sub(r"\x1b\[[0-9;]*m", "", str(e))[:160]
            bad += 1
            gone = re.search(r"unavailable|removed|not available|404", why, re.I)
            i.update(tries=i.get("tries", 0) + 1, about=f"(could not open: {why})")
            if gone or i["tries"] > 2:
                i.update(seen=True)
        yield i
        if bad >= 4:
            print("STOPPED: four in a row did not open. The site may want a rest: wait an hour, or use --cookies-from-browser firefox.")
            return
        time.sleep(pause)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=["add", "peek", "list", "skip", "next", "done"])
    ap.add_argument("what", nargs="*")
    ap.add_argument("--n", type=int)
    ap.add_argument("--why", default="")
    ap.add_argument("--became", default="")
    ap.add_argument("--pause", type=float, default=3)
    ap.add_argument("--cookies-from-browser")
    ap.add_argument("--pile", default=str(Path.home() / ".claude" / "skill-pile.json"))
    a = ap.parse_args()
    f = Path(a.pile)
    items = json.loads(f.read_text(encoding="utf-8")) if f.exists() else []

    def save():
        f.parent.mkdir(parents=True, exist_ok=True)
        tmp = f.with_suffix(".tmp")
        tmp.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
        tmp.replace(f)

    if a.do == "add":
        have, before, new, double, old, odd = {i["key"]: i for i in items}, done_before(), 0, 0, 0, 0
        for url, group in [x for s in a.what for x in links(s)]:
            k = key(url)
            if not k:
                odd += 1
            elif k in have:
                double += 1
                have[k]["group"] = have[k].get("group") or group
            elif k in before:
                old += 1
            else:
                have[k] = {"n": len(items) + 1, "key": k, "url": plain(url, k), "group": group, "state": "waiting"}
                items.append(have[k])
                new += 1
        save()
        print(f"{new} new on the pile. Left out: {double} doubles, {old} done before, {odd} that are not a video or post.")
    elif a.do == "peek":
        for i in peek(items, a.n or 40, a.cookies_from_browser, a.pause):
            save()
            print(line(i), flush=True)
    elif a.do == "list":
        print("\n".join(line(i) for i in items if not a.what or i["state"] in a.what) or "(empty)")
    elif a.do == "next":
        for i in [i for i in items if i["state"] == "waiting"][:a.n or 10]:
            print(f"{i['n']:>4}  {i['url']}")
    else:
        for i in items:
            if str(i["n"]) in a.what:
                i.update(state="done" if a.do == "done" else "skipped", note=a.became or a.why)
        save()
    left = {s: sum(i["state"] == s for i in items) for s in ("waiting", "done", "skipped")}
    print("PILE: " + ", ".join(f"{v} {k}" for k, v in left.items()) + f", {sum(i['state'] == 'waiting' and not i.get('seen') for i in items)} not peeked at yet")


main()
