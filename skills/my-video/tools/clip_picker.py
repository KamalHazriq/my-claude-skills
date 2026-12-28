"""Make a page where someone taps the clips to cut, then copies the list back into the chat.

  python clip_picker.py "FOLDER" [--out picker.html] [--title "My trip"] [--mb 18]

Needs ffmpeg. Reads the folder, changes nothing in it. Big folders become several pages (picker-1.html, picker-2.html).
Also writes picker-list.txt: number, file name, length, full path."""
import argparse, base64, html, json, subprocess as sp, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

VID = {".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi", ".mts"}; PIC = {".jpg", ".jpeg", ".png", ".webp"}
a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument("folder"); a.add_argument("--out", default="picker.html"); a.add_argument("--title", default="Pick the clips")
a.add_argument("--mb", type=float, default=18, help="largest page, in MB"); a.add_argument("--seconds", type=int, default=90, help="longest preview")
A = a.parse_args(); src = Path(A.folder)
files = sorted((p for p in src.rglob("*") if p.suffix.lower() in VID | PIC), key=lambda p: str(p).lower())
if not files: sys.exit(f"No clips or photos in {src}")
tmp = Path(tempfile.mkdtemp(prefix="picker-"))
b64 = lambda p: base64.b64encode(p.read_bytes()).decode()

def one(job):
    n, p = job; t, v = tmp / f"{n}.jpg", tmp / f"{n}.mp4"; run = lambda *c: sp.run(["ffmpeg", "-v", "error", "-y", "-nostdin", *map(str, c)], capture_output=True)
    if p.suffix.lower() in PIC:
        run("-i", p, "-vf", "scale=480:480:force_original_aspect_ratio=decrease", "-q:v", 6, t)
        return dict(n=n, f=p.name, p=str(p), l=0, j=b64(t)) if t.exists() else None
    q = sp.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)], capture_output=True, text=True).stdout.strip()
    try: L = float(q)
    except ValueError: return None
    run("-ss", L * .4, "-i", p, "-frames:v", 1, "-vf", "scale=240:240:force_original_aspect_ratio=increase", "-q:v", 7, t)
    run("-t", A.seconds, "-i", p, "-map", "0:v:0", "-map", "0:a:0?", "-vf", "fps=12,scale=384:384:force_original_aspect_ratio=decrease:force_divisible_by=2,format=yuv420p",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", 31, "-g", 12, "-c:a", "aac", "-ac", 1, "-b:a", "40k", "-movflags", "+faststart", v)
    return dict(n=n, f=p.name, p=str(p), l=round(L, 2), j=b64(t), v=b64(v)) if t.exists() and v.exists() else None

with ThreadPoolExecutor(4) as X: got = list(X.map(one, enumerate(files, 1)))
bad = [p.name for p, g in zip(files, got) if not g]; got = [g for g in got if g]
if not got: sys.exit("ffmpeg could not read any of these files")
pages, size = [[]], 0
for g in got:
    w = len(g["j"]) + len(g.get("v", ""))
    if pages[-1] and size + w > A.mb * 1e6: pages.append([]); size = 0
    pages[-1].append(g); size += w
page = Path(__file__).with_name("clip_picker.html").read_text(encoding="utf-8"); out = Path(A.out)
for i, L in enumerate(pages, 1):
    name = A.title + (f", part {i} of {len(pages)}" if len(pages) > 1 else ""); o = out if len(pages) == 1 else out.with_name(f"{out.stem}-{i}{out.suffix}")
    data = json.dumps([{k: v for k, v in g.items() if k != "p"} for g in L]).replace("</", "<\\/")
    o.write_text(page.replace("%TITLE%", html.escape(name)).replace("%KEY%", json.dumps(f"{name}|{len(L)}|{L[0]['f']}").replace("</", "<\\/")).replace("%DATA%", data), encoding="utf-8")
    print(f"{o}  {len(L)} items, {o.stat().st_size / 1e6:.1f} MB")
out.with_name(out.stem + "-list.txt").write_text("\n".join(f"{g['n']}\t{g['f']}\t{g['l']}\t{g['p']}" for g in got), encoding="utf-8")
if bad: print("Could not read:", ", ".join(bad))
