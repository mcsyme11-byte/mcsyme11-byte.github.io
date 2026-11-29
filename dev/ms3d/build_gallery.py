#!/usr/bin/env python3
# MS 3D Printing · the gallery builder · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""Builds the gallery the developer's portfolio reads: one list of the designs and one picture of each.

For every folder in designs/ (folders starting with "_" are left out) it reads design.json, checks it, renders the
print file with render_design.py and writes:

    <out>/gallery/index.json        the list (format below), newest design first
    <out>/gallery/<folder>.webp     1600 x 1200 px
    <out>/gallery/<folder>-640.webp 640 x 480 px
    <out>/index.html                sends a visitor to the portfolio's 3D prints page

The workflow .github/workflows/gallery.yml runs it after every push and publishes <out> with GitHub Pages, so a
design appears on the portfolio a minute or two after it is pushed. Nothing is published when a check fails: the
gallery stays as it was, and the run lists every problem.

    python3 dev/gallery/build_gallery.py --out _site     build everything
    python3 dev/gallery/build_gallery.py --check         check every design without drawing (run before pushing)

design.json, one per design:

    {
      "name": "Cable clip",                 3 to 40 characters
      "summary": "A clip that holds two cables to the edge of a desk.",      20 to 140 characters
      "status": "designed",                 "designed", or "printed" once it has really been printed
      "date": "2026-11-29",                 the day this version was finished
      "version": "v1",
      "model": "print/cable-clip.3mf",      the file to draw: .3mf or .stl, inside the design's folder
      "show": true,                         optional; false keeps the design off the portfolio
      "turn": 0,                            optional; 90, 180 or 270 shows another side
      "filament": "PLA",                    optional
      "layer_mm": 0.2,                      optional
      "print_time": "1 h 20 min"            optional
    }
"""
import datetime, json, pathlib, re, sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import render_design as rd

REPO = "mcsyme11-byte/3D-Printing-Files"
PORTFOLIO_PAGE = "https://mcsyme11-byte.github.io/prints/"
PLATE_MM = 256.0                          # the Bambu Lab A1's build volume, each way
SLUG = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VERSION = re.compile(r"^v\d+(\.\d+){0,2}$")
REQUIRED = ("name", "summary", "status", "date", "version", "model")
OPTIONAL = ("show", "turn", "filament", "layer_mm", "print_time")
REDIRECT = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>MS 3D Printing</title>
<meta http-equiv="refresh" content="0; url={url}"><link rel="canonical" href="{url}"></head>
<body><p>The designs are shown on <a href="{url}">the 3D prints page</a>.</p>
<p>© 2026 Malcolm Syme · mcsyme11@gmail.com</p></body></html>
"""


def text(d, key, lo, hi, problems, where):
    v = d.get(key)
    if not isinstance(v, str) or not (lo <= len(v.strip()) <= hi):
        problems.append("%s: \"%s\" must be %d to %d characters" % (where, key, lo, hi))
        return None
    v = v.strip()
    if re.search(r"[<>\r\n\t]|https?:|www\.|@", v):
        problems.append("%s: \"%s\" holds a link, an address or a character the page cannot show" % (where, key))
        return None
    return v


def read(folder, problems, draw_to=None):
    """One design's entry for the list, or None when it has problems (added to `problems`) or is hidden."""
    slug, where, before = folder.name, "designs/%s" % folder.name, len(problems)
    if not SLUG.match(slug) or len(slug) > 40:
        problems.append("%s: the folder name must be lowercase letters, digits and dashes, 40 characters at most" % where)
    f = folder / "design.json"
    if not f.is_file():
        problems.append("%s: design.json is missing" % where)
        return None
    try:
        d = json.loads(f.read_text(encoding="utf-8"))
        assert isinstance(d, dict)
    except Exception as e:
        problems.append("%s/design.json cannot be read: %s" % (where, e))
        return None
    for k in d:
        if k not in REQUIRED + OPTIONAL:
            problems.append("%s/design.json: \"%s\" is not a known field" % (where, k))
    for k in REQUIRED:
        if k not in d:
            problems.append("%s/design.json: \"%s\" is missing" % (where, k))
    name = text(d, "name", 3, 40, problems, where) if "name" in d else None
    summary = text(d, "summary", 20, 140, problems, where) if "summary" in d else None
    if "status" in d and d["status"] not in ("designed", "printed"):
        problems.append("%s: \"status\" must be \"designed\" or \"printed\"" % where)
    if "version" in d and not (isinstance(d["version"], str) and VERSION.match(d["version"])):
        problems.append("%s: \"version\" must look like v1 or v1.2" % where)
    if "date" in d:
        try:
            day = datetime.date.fromisoformat(d["date"])
            if day > datetime.date.today() + datetime.timedelta(days=1) or day.year < 2020:
                problems.append("%s: \"date\" %s is not a day this design could have been finished" % (where, d["date"]))
        except (TypeError, ValueError):
            problems.append("%s: \"date\" must look like 2026-11-29" % where)
    if d.get("show", True) not in (True, False):
        problems.append("%s: \"show\" must be true or false" % where)
    if d.get("turn", 0) not in (0, 90, 180, 270):
        problems.append("%s: \"turn\" must be 0, 90, 180 or 270" % where)
    extra = {}
    if "filament" in d:
        extra["filament"] = text(d, "filament", 2, 20, problems, where)
    if "print_time" in d:
        extra["print_time"] = text(d, "print_time", 2, 20, problems, where)
    if "layer_mm" in d:
        if isinstance(d["layer_mm"], (int, float)) and not isinstance(d["layer_mm"], bool) and 0.04 <= d["layer_mm"] <= 0.6:
            extra["layer_mm"] = round(float(d["layer_mm"]), 2)
        else:
            problems.append("%s: \"layer_mm\" must be a number from 0.04 to 0.6" % where)
    tris = None
    if isinstance(d.get("model"), str):
        m = (folder / d["model"]).resolve()
        if folder.resolve() not in m.parents or not m.is_file():
            problems.append("%s: the model \"%s\" is not a file in this design's folder" % (where, d["model"]))
        elif m.suffix.lower() not in (".stl", ".3mf"):
            problems.append("%s: the model must be a .stl or .3mf file" % where)
        else:
            try:
                tris = rd.load(m)
                size = rd.size_mm(tris)
                if max(size) > PLATE_MM:
                    problems.append("%s: the model is %s mm, larger than the %d mm build volume" % (where, " x ".join(map(str, size)), PLATE_MM))
                if min(size) <= 0:
                    problems.append("%s: the model is flat (%s mm)" % (where, " x ".join(map(str, size))))
            except Exception as e:
                problems.append("%s: the model could not be read: %s" % (where, e))
    elif "model" in d:
        problems.append("%s: \"model\" must be a path such as print/cable-clip.3mf" % where)
    if len(problems) > before or d.get("show", True) is False:
        return None
    if draw_to:
        rd.render(tris, draw_to / (slug + ".webp"), small=draw_to / (slug + "-640.webp"), turn=d.get("turn", 0))
    entry = {"slug": slug, "name": name, "summary": summary, "status": d["status"], "date": d["date"],
             "version": d["version"], "size_mm": rd.size_mm(tris)}
    entry.update({k: v for k, v in extra.items() if v is not None})
    return entry


def main():
    args = sys.argv[1:]
    check = "--check" in args
    root = pathlib.Path(args[args.index("--repo") + 1]) if "--repo" in args else pathlib.Path.cwd()
    out = pathlib.Path(args[args.index("--out") + 1]) if "--out" in args else root / "_site"
    designs = root / "designs"
    if not designs.is_dir():
        sys.exit("No designs/ folder in %s (run from the repository's top folder, or pass --repo)" % root)
    gallery = out / "gallery"
    if not check:
        gallery.mkdir(parents=True, exist_ok=True)
        for old in gallery.glob("*.webp"):
            old.unlink()
    problems, entries, hidden = [], [], 0
    folders = sorted(p for p in designs.iterdir() if p.is_dir() and not p.name.startswith(("_", ".")))
    for folder in folders:
        n = len(problems)
        e = read(folder, problems, None if check else gallery)
        if e:
            entries.append(e)
            print("  %-28s %s  %s mm" % (folder.name, e["status"], " x ".join(map(str, e["size_mm"]))))
        elif len(problems) == n:
            hidden += 1
            print("  %-28s not shown (\"show\": false)" % folder.name)
    names = [e["name"].lower() for e in entries]
    for dup in sorted({x for x in names if names.count(x) > 1}):
        problems.append("two designs are both named \"%s\"" % dup)
    if problems:
        print("\nGallery: %d problem%s. Nothing was published.\n  " % (len(problems), "" if len(problems) == 1 else "s") + "\n  ".join(problems))
        return 1
    entries.sort(key=lambda e: (e["date"], e["name"]), reverse=True)
    if check:
        print("Gallery check: %d design%s ready, %d not shown, no problems." % (len(entries), "" if len(entries) == 1 else "s", hidden))
        return 0
    listing = {"v": 1, "updated": datetime.date.today().isoformat(), "repo": REPO, "plate_mm": PLATE_MM, "designs": entries}
    (gallery / "index.json").write_text(json.dumps(listing, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (out / "index.html").write_text(REDIRECT.format(url=PORTFOLIO_PAGE), encoding="utf-8")
    print("Gallery: %d design%s written to %s (%d not shown)." % (len(entries), "" if len(entries) == 1 else "s", gallery, hidden))
    return 0


if __name__ == "__main__":
    sys.exit(main())
