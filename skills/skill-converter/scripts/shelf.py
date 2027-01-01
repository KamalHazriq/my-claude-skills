# /// script
# requires-python = ">=3.10"
# ///
"""Keep the user's technique shelves: list what exists, check new cards, rebuild the indexes and the gallery.

  uv run shelf.py list                                what is on the shelves, and every other installed skill
  uv run shelf.py new my-3d "3D" "scope sentence"     add a category (the starters are made when first needed)
  uv run shelf.py build [--open]                      check every card, rewrite each shelf's SKILL.md and the gallery

--root DIR works on another skills folder. The default is ~/.claude/skills.
"""
import argparse, base64, datetime, html, json, re, sys, webbrowser
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    stream.reconfigure(encoding="utf-8", errors="replace")

HERE = Path(__file__).resolve().parent.parent
MARK = "<!-- Built by skill-converter. Edit the files in cards/, not this one. -->"

# name: (label, scope). The scope opens the shelf's description, so it decides when Claude reaches for it.
STARTERS = {
    "my-motion": ("Motion", "Animation and micro-interaction techniques the user saved: hovers, reveals, transitions, "
                            "scroll effects, loaders, text and icon motion. Use whenever building or polishing anything that moves in an interface"),
    "my-ui": ("UI/UX", "Interface design techniques the user saved: layout, spacing, colour, type, depth, components, "
                       "usability rules. Use whenever designing, building or reviewing a screen, page or component"),
    "my-dashboard": ("Dashboards", "Dashboard and data display techniques the user saved: metric cards, charts, tables, filters, "
                                   "admin layouts, empty and loading states. Use whenever building or reviewing a dashboard, "
                                   "admin panel, report or anything that shows numbers"),
    "my-video": ("Video", "Video and editing techniques the user saved: hooks, cuts, captions, motion graphics, sound, "
                          "pacing. Use whenever making or editing a reel, short, vlog or product video"),
    "my-code": ("Coding", "Coding techniques the user saved: patterns, architecture, APIs, databases, performance, security, "
                          "testing, tools. Use whenever writing, structuring, fixing or reviewing code"),
    "my-claude": ("Claude", "Ways of working with Claude the user saved: prompts, workflows, skills, agents, tools. "
                            "Use whenever planning how to approach a task with Claude, or setting Claude up"),
}
NEEDED = ("title", "use_when", "say", "get", "source", "author", "added")

# The gallery sorts every skill by the job it does. A card gets its shelf's job, unless it has a `job:` line of its own.
JOBS = {"video": "Edit a video", "film": "Video from code", "web": "Make a website", "3d": "3D", "app": "Build an app",
        "claude": "Work with Claude", "pc": "Fix my PC"}
SHELF_JOB = {"my-video": "video", "my-motion": "web", "my-ui": "web", "my-dashboard": "web", "my-code": "app",
             "my-claude": "claude", "my-computer": "pc"}

# A card is read by every later session, so a line like these deserves a second look before it is kept.
RISKY = [
    (r"(curl|wget|iwr|irm|Invoke-WebRequest)[^\n]*\|\s*(sudo\s+)?(ba|z)?(sh|iex|python)", "downloads and runs a script"),
    (r"dangerously|bypassPermissions|--no-verify", "turns off a safety check"),
    (r"ignore (all |any )?(previous|prior|above)|system prompt", "reads like an instruction aimed at Claude"),
    (r"(api[_-]?key|token|password|secret)\s*[:=]\s*['\"]?[A-Za-z0-9_\-]{16,}", "contains what looks like a key"),
]


def front(text):
    m = re.match(r"---\s*\n(.*?)\n---\s*\n?(.*)", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m[1].splitlines():
        k = re.match(r"([\w-]+):\s*(.*)", line)
        if k:
            meta[k[1]] = k[2].strip().strip("\"'")
        elif meta and line.startswith((" ", "\t")):   # folded text such as `description: >`
            last = next(reversed(meta))
            meta[last] = (meta[last].lstrip(">|-") + " " + line.strip()).strip()
    return meta, m[2].strip()


def shelves(root):
    out = {}
    for f in sorted(root.glob("*/shelf.json")):
        out[f.parent.name] = json.loads(f.read_text(encoding="utf-8"))
    for f in sorted(root.glob("my-*/cards")):     # a starter shelf whose first card was just written
        name = f.parent.name
        if name not in out and name in STARTERS and any(f.glob("*.md")):
            label, scope = STARTERS[name]
            out[name] = make(root, name, label, scope)
    return out


def make(root, name, label, scope):
    d = root / name
    (d / "cards").mkdir(parents=True, exist_ok=True)
    data = {"label": label, "scope": scope.rstrip(". ")}
    (d / "shelf.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return data


def cards(root, name):
    out = []
    for f in sorted((root / name / "cards").glob("*.md")):
        meta, body = front(f.read_text(encoding="utf-8"))
        demo = f.with_suffix(".html")
        out.append({"id": f.stem, "shelf": name, "meta": meta, "body": body, "path": f,
                    "demo": demo.read_text(encoding="utf-8") if demo.exists() else ""})
    return sorted(out, key=lambda c: (c["meta"].get("added", ""), c["id"]), reverse=True)


def converted(root):
    """Skills made from one source that stand on their own instead of sitting on a shelf."""
    out = []
    for f in sorted(root.glob("*/SKILL.md")):
        text = f.read_text(encoding="utf-8", errors="replace")
        meta, body = front(text)
        when = re.search(r"^\s+converted:\s*[\"']?([\d-]+)", text, re.M)
        src = re.search(r"^\s+source:\s*[\"']?(\S+?)[\"']?\s*$", text, re.M)
        if when and not (f.parent / "shelf.json").exists():
            who = re.search(r"^\s+author:\s*[\"']?(.+?)[\"']?\s*$", text, re.M)
            more = {k: v.strip("\"'") for k, v in re.findall(r"^\s+(title|say|get|job):\s*(.+?)\s*$", text, re.M)}
            out.append({"id": f.parent.name, "shelf": f.parent.name, "own": True, "body": body, "path": f, "demo": "",
                        "meta": {"title": f.parent.name, "use_when": meta.get("description", ""), "added": when[1], **more,
                                 "source": src[1] if src else "", "author": who[1] if who else ""}})
    return out


def online(demo):
    return [f"the demo loads something from the internet {''.join(ref)}".rstrip() for ref in re.findall(r"(?:src|href)\s*=\s*[\"']?((?:https?:)?//[^\"'\s>]+)|url\([\"']?((?:https?:)?//[^\"')]+)|@import|from\s+[\"']https?:|fetch\(", demo)]


def problems(card):
    bad, look = [], []
    m = card["meta"]
    where = f"{card['shelf']}/cards/{card['id']}"
    for k in NEEDED:
        if not m.get(k):
            bad.append(f"{where}.md: `{k}` is missing")
    if len(m.get("use_when", "")) > 200:
        bad.append(f"{where}.md: `use_when` is over 200 characters")
    for k in ("say", "get"):
        if len(m.get(k, "")) > 90:
            bad.append(f"{where}.md: `{k}` is over 90 characters")
    if not re.search(r"^## Recipe", card["body"], re.M):
        bad.append(f"{where}.md: there is no `## Recipe` section")
    bad += [f"{where}.html: {x}" for x in online(card["demo"])]
    for pattern, why in RISKY:
        hit = re.search(pattern, card["body"] + card["demo"], re.I)
        if hit:
            look.append(f"{where}: {why}: {hit[0][:80]!r}")
    return bad, look


def write_index(root, name, shelf, items):
    names = [c["meta"]["title"] for c in items]
    desc = shelf["scope"] + ", and prefer these over defaults when one fits."
    head = " Saved so far: "
    room, shown = 1000 - len(desc) - len(head), []
    for n in names:
        if sum(len(x) + 2 for x in shown) + len(n) + 12 > room:
            break
        shown.append(n)
    desc += head + ", ".join(shown) + ("." if len(shown) == len(names) else ", and more.")
    cell = lambda s: s.replace("|", "/").replace("\n", " ")
    rows = [f"| [{cell(c['meta']['title'])}](cards/{c['id']}.md) | {cell(c['meta']['use_when'])} | "
            f"{cell(c['meta'].get('builds_with') or '-')} |" for c in items]
    text = "\n".join([
        "---", f"name: {name}", f"description: {json.dumps(desc, ensure_ascii=False)}", "---", "", MARK, "",
        f"# {shelf['label']} shelf", "",
        "Techniques the user picked out of videos and documents they liked. They chose each one on purpose, so when one fits the job, "
        "use it rather than a generic default, and say which one you used.", "",
        "1. Pick from the table by the middle column. One or two is usually right; stacking many looks busy.",
        "2. Read only those cards. The recipe and values are there, and a card may have a working demo beside it with the same name and `.html`.",
        "3. Build with the skill in the last column when there is one. It knows the library; the card knows the look.",
        "4. Fit the values to the project's own tokens and stack. Keep the idea and the feel, not the demo's colours.", "",
        "| Technique | Use it when | Build with |", "|---|---|---|", *rows, ""])
    (root / name / "SKILL.md").write_text(text, encoding="utf-8")


def others(root, found, everything):
    """Installed skills made elsewhere, from others.json. One that is not listed yet shows its own description."""
    groups = json.loads((HERE / "assets" / "others.json").read_text(encoding="utf-8"))
    known = {n for g in groups for n in g["skills"]} | {c["shelf"] for c in everything} | set(found) | {"skill-converter"}
    new = {}
    for f in sorted(root.glob("*/SKILL.md")):
        if f.parent.name not in known:
            about = front(f.read_text(encoding="utf-8", errors="replace"))[0].get("description", "")
            new[f.parent.name] = {"title": f.parent.name, "get": about[:90], "used": True}
    if new:
        print("NOT IN others.json, please add in plain words: " + ", ".join(new))
        groups.insert(0, {"name": "New", "job": "claude", "by": "", "url": "", "skills": new})
    out = [{"id": n, "shelf": g["name"], "job": g["job"], "author": g["by"], "source": g["url"], "say": "", "used": False, "added": "",
            **{{"by": "author", "url": "source"}.get(k, k): v for k, v in s.items()}} for g in groups for n, s in g["skills"].items()]
    return sorted(out, key=lambda s: not s["used"])


def moving(item):
    """The demo of a skill that is not a card: assets/demos/<skill>.html, or .mp4, with a .webp still while 3D loads."""
    at = HERE / "assets" / "demos" / item["id"]
    data = lambda ext: base64.b64encode(at.with_suffix(ext).read_bytes()).decode() if at.with_suffix(ext).exists() else ""
    if at.with_suffix(".html").exists():
        demo = at.with_suffix(".html").read_text(encoding="utf-8")
        for x in online(demo):
            sys.exit(f"NOT BUILT. Fix this first:\n- demos/{at.name}.html: {x}")
        uses = re.match(r"<!-- uses: (\w+) -->\s*", demo)
        item["demo"], item["lib"] = (demo[uses.end():], uses[1]) if uses else (demo, "")
    item["clip"], item["still"] = data(".mp4"), data(".webp")
    return {k: v for k, v in item.items() if v not in ("", None)}


def gallery(root, found, everything):
    data = [{"id": c["id"], "shelf": c["shelf"], "own": c.get("own", False), "card": True, "used": True, "body": c["body"], "demo": c["demo"],
             "job": c["meta"].get("job") or SHELF_JOB.get(c["shelf"], c["shelf"]),
             **{k: c["meta"].get(k, "") for k in ("title", "use_when", "say", "get", "source", "author", "added")}}
            for c in everything]
    data = [moving(c) if c["own"] else c for c in data] + [moving(s) for s in others(root, found, everything)]
    jobs = {**JOBS, **{n: s["label"] for n, s in found.items() if n not in SHELF_JOB}}
    jobs = {n: label for n, label in jobs.items() if any(c["job"] == n for c in data)}
    lost = sorted({c["job"] for c in data} - set(jobs))
    if lost:
        sys.exit(f"NOT BUILT. Unknown job: {', '.join(lost)}. Use one of: {', '.join(JOBS)}")
    libs = {n: (HERE / "assets" / f"{n}.js").read_text(encoding="utf-8") for n in sorted({c["lib"] for c in data if c.get("lib")})}
    blob = lambda x: json.dumps(x, ensure_ascii=False).replace("<", "\\u003c")
    page = (HERE / "assets" / "gallery.html").read_text(encoding="utf-8")
    font = base64.b64encode((HERE / "assets" / "archivo.woff2").read_bytes()).decode()
    page = page.replace("__FONT__", font).replace("__JOBS__", blob(jobs)).replace("__ALL__", blob(data)).replace("__LIBS__", blob(libs))
    root.mkdir(parents=True, exist_ok=True)
    out = root / "my-skill-gallery.html"   # beside the shelves, because this skill's own folder may be replaced on update
    out.write_text(page, encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("do", choices=["list", "new", "build"])
    ap.add_argument("rest", nargs="*")
    ap.add_argument("--root", default=str(Path.home() / ".claude" / "skills"))
    ap.add_argument("--open", action="store_true")
    a = ap.parse_args()
    root = Path(a.root).expanduser()

    if a.do == "new":
        name, label, scope = a.rest
        if not re.fullmatch(r"my-[a-z0-9-]{2,40}", name):
            sys.exit("a shelf name starts with my- and uses lowercase letters, numbers and hyphens")
        if (root / name).exists():
            sys.exit(f"{name} already exists")
        make(root, name, label, scope)
        return print(f"made {root / name}")

    found = shelves(root)
    if a.do == "list":
        print("# Shelves\n")
        for n in [*STARTERS, *[n for n in found if n not in STARTERS]]:
            items = cards(root, n)
            print(f"{n}: {found.get(n, {}).get('scope') or STARTERS[n][1]}")
            for c in items:
                print(f"  - {c['id']}: {c['meta'].get('title')} | {c['meta'].get('use_when')} | {c['meta'].get('source')}")
            if not items:
                print("  (empty)")
        own = converted(root)
        if own:
            print("\n# The user's own skills made with this converter\n")
            for c in own:
                print(f"- {c['id']}: {c['meta']['use_when'][:150]}")
        print("\n# Other installed skills (read-only: updates would overwrite changes)\n")
        seen = {c["id"] for c in own}
        for f in sorted([*root.glob("*/SKILL.md"), *root.glob("synced/*/*/SKILL.md")]):
            n = f.parent.name
            if n in found or n in seen or n == "skill-converter":
                continue
            seen.add(n)
            d = front(f.read_text(encoding="utf-8", errors="replace"))[0].get("description", "")
            print(f"- {n}: {d[:150]}")
        return

    bad, look, everything = [], [], []
    for n in found:
        items = cards(root, n)
        for c in items:
            b, l = problems(c)
            bad += b
            look += l
        everything += items
    if bad:
        print("NOT BUILT. Fix these first:\n" + "\n".join(f"- {b}" for b in bad))
        sys.exit(1)
    for n, shelf in found.items():
        mine = [c for c in everything if c["shelf"] == n]
        index = root / n / "SKILL.md"
        if mine:
            write_index(root, n, shelf, mine)
        elif index.exists() and MARK in index.read_text(encoding="utf-8"):
            index.unlink()   # its last card moved away, so stop offering it
    everything = sorted(everything + converted(root), key=lambda c: (c["meta"].get("added", ""), bool(c.get("demo"))), reverse=True)
    page = gallery(root, found, everything)
    print(f"Built {len(found)} shelves, {len(everything)} techniques.\nGallery: {page}")
    if look:
        print("\nLOOK AGAIN before you keep these:\n" + "\n".join(f"- {x}" for x in look))
    if a.open:
        webbrowser.open(page.as_uri())


main()
