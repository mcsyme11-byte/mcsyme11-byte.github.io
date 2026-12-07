#!/usr/bin/env python3
# Glareshield · brand files · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Makes every logo file from one source, so all sizes stay the same drawing:
#   - the mission patch with its ring text turned into shapes ("outlined": use this one), and the same patch with
#     live Georgia text for reference;
#   - the two small versions without text: A "simplified" for 32-63 px, B "tiny" for under 32 px;
#   - the PNGs: the patch at 1024, 512, 256 and 128 px, A at 64, 48 and 32 px, B at 24, 20 and 16 px.
# The patch belongs to the family of the developer's other mission patches: navy disc, brass rim, dashed brass ring,
# the name round the top, the start year between two stars underneath, and a green inner ring (a current project).
# The centre is original line art drawn for this patch: an autopilot knob with a brass pointer, the scale it turns
# against and a lit window showing 250. It is not copied from any maker's panel and uses no maker's name or logo.
# The ring text is set in Gelasio (SIL Open Font License), which has Georgia's letter widths.
#
# Needs: python3 with fontTools, Gelasio regular (.ttf or .woff), and for the PNGs Playwright with Chromium.
#   python3 brand/make.py                    writes brand/patch/, brand/mark/ and brand/export/ beside this script
#   python3 make.py --flat <folder>          writes every file into one folder (the portfolio keeps them that way)
#   --font <file> names the Gelasio file (or set GELASIO); --no-png skips the PNGs
import asyncio, math, os, pathlib, sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

NAVY, NAVY_DEEP, BRASS, BRASS_DIM, BRASS_BRIGHT = "#141B26", "#0C1119", "#C0A062", "#7E6A45", "#E2C88E"
CREAM, MUTED, GREEN, GLASS = "#EDE6D3", "#98A0AB", "#8FB996", "#090D14"
NAME, YEAR = "GLARESHIELD", "2026"
TM = "© 2026 Malcolm Syme · mcsyme11@gmail.com · Glareshield and the Glareshield patch are trademarks of Malcolm Syme"
PNG = {"glareshield-patch-outlined.svg": ("glareshield-patch", (1024, 512, 256, 128)),
       "glareshield-mark-simplified.svg": ("glareshield-mark-simplified", (64, 48, 32)),
       "glareshield-mark-tiny.svg": ("glareshield-mark-tiny", (24, 20, 16))}


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


class Type:
    """Text as outlines, laid along the circle of radius r round (50, 50)."""

    def __init__(self, font):
        self.font, self.glyphs, self.cmap, self.upm = font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm

    def ring(self, s, size, spacing, r, top, fill):
        adv = [self.font["hmtx"][self.cmap[ord(c)]][0] * size / self.upm for c in s]
        total, d = sum(adv) + spacing * (len(s) - 1), []
        pos = -total / 2
        for ch, a in zip(s, adv):
            ang = (pos + a / 2) / r
            phi = (-math.pi / 2 + ang) if top else (math.pi / 2 - ang)
            rot = phi + math.pi / 2 if top else phi - math.pi / 2
            px, py, k = 50 + r * math.cos(phi), 50 + r * math.sin(phi), size / self.upm
            c, sn, ax = math.cos(rot), math.sin(rot), -self.font["hmtx"][self.cmap[ord(ch)]][0] / 2
            pen = SVGPathPen(self.glyphs)
            self.glyphs[self.cmap[ord(ch)]].draw(TransformPen(pen, (k * c, k * sn, k * sn, -k * c, px + k * c * ax, py + k * sn * ax)))
            d.append(pen.getCommands())
            pos += a + spacing
        return f'<path fill="{fill}" d="{"".join(d)}"/>', total


def star(cx, cy, r, rot):
    pts = []
    for i in range(10):
        a, rr = rot + i * math.pi / 5, r if i % 2 == 0 else r * 0.42
        pts.append(f"{n(cx + rr * math.cos(a))},{n(cy + rr * math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{MUTED}"/>'


SEGMENTS = {"0": "abcdef", "2": "abged", "5": "afgcd"}


def figures(text, x, y, w, h, gap, sw):
    """Seven-segment figures drawn as short strokes: `text` from (x, y), each figure w wide and h tall."""
    d = ""
    for i, ch in enumerate(text):
        x0, x1, ym, y1 = x + i * (w + gap), x + i * (w + gap) + w, y + h / 2, y + h
        seg = {"a": (x0, y, x1, y), "b": (x1, y, x1, ym), "c": (x1, ym, x1, y1), "d": (x0, y1, x1, y1), "e": (x0, ym, x0, y1), "f": (x0, y, x0, ym), "g": (x0, ym, x1, ym)}
        d += "".join(f"M{n(a)} {n(b)}L{n(c)} {n(e)}" for a, b, c, e in (seg[s] for s in SEGMENTS[ch]))
    return f'<path d="{d}" fill="none" stroke="{GREEN}" stroke-width="{n(sw)}"/>'


def knob(level):
    """The centre. level 0: every detail (the patch); 1: simplified (A); 2: tiny (B: the knob and its pointer)."""
    turn = math.radians(32)                               # the pointer, turned a little to the right
    if level == 2:
        return (f'<circle cx="50" cy="52" r="19" fill="none" stroke="{CREAM}" stroke-width="5"/>'
                f'<path d="M50 52L{n(50 + 15 * math.sin(turn))} {n(52 - 15 * math.cos(turn))}" fill="none" stroke="{BRASS_BRIGHT}" stroke-width="6"/>'
                f'<circle cx="50" cy="52" r="3.4" fill="{BRASS_BRIGHT}"/>')
    cx, cy, full = 50.0, 57.0, level == 0
    # a fine knurled grip (a dashed ring) round a plain cap, so it reads as a knob and not as a gear
    out = (f'<circle cx="{n(cx)}" cy="{n(cy)}" r="10.4" fill="none" stroke="{CREAM}" stroke-width="{1.5 if full else 2.0}" '
           f'stroke-dasharray="{"0.9 1.28" if full else "1.5 2.13"}" stroke-linecap="butt"/>')
    out += f'<circle cx="{n(cx)}" cy="{n(cy)}" r="8.6" fill="{NAVY_DEEP}" fill-opacity=".5" stroke="{CREAM}" stroke-width="{1.4 if full else 1.9}"/>'
    out += (f'<path d="M{n(cx)} {n(cy)}L{n(cx + 8 * math.sin(turn))} {n(cy - 8 * math.cos(turn))}" fill="none" stroke="{BRASS_BRIGHT}" stroke-width="{1.8 if full else 2.4}"/>'
            f'<circle cx="{n(cx)}" cy="{n(cy)}" r="1.5" fill="{BRASS_BRIGHT}"/>')
    ticks = ""
    for i in range(11):                                   # the scale above the knob: longer marks at the ends and the middle
        a = math.radians(-70 + 14 * i)
        r0, r1 = 13.9, (16.9 if i % 5 == 0 else 15.7)
        ticks += f"M{n(cx + r0 * math.sin(a))} {n(cy - r0 * math.cos(a))}L{n(cx + r1 * math.sin(a))} {n(cy - r1 * math.cos(a))}"
    out += f'<path d="{ticks}" fill="none" stroke="{BRASS}" stroke-width="{.9 if full else 1.3}"/>'
    if full:                                              # the lit window: 250 in seven-segment figures
        out += f'<rect x="41.2" y="30.6" width="17.6" height="7.4" rx="1" fill="{GLASS}" stroke="{BRASS_DIM}" stroke-width=".55"/>' + figures("250", 43.9, 32.3, 2.9, 4.0, 1.25, 0.62)
    else:
        out += f'<rect x="41.2" y="30.2" width="17.6" height="7.4" rx="1.4" fill="{GREEN}"/>'
    return out


def group(inner, k, cy, to):
    """Scales the art by k: its own middle (50, cy) lands on (50, to)."""
    return f'<g transform="translate(50 {n(to)}) scale({n(k)}) translate(-50 {n(-cy)})" stroke-linecap="round" stroke-linejoin="round">{inner}</g>'


def svg(what, label, body, grad=True):
    defs = ('<defs><radialGradient id="gs-g" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#26324A"/><stop offset="1" stop-color="#0E1520"/></radialGradient>'
            + ('<path id="gs-top" d="M14 50A36 36 0 0 1 86 50"/><path id="gs-low" d="M14 50A36 36 0 0 0 86 50"/>' if "gs-top" in body else "") + "</defs>") if grad else ""
    return (f"<!-- Glareshield {what} · {TM} -->\n"
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 100 100" role="img" aria-label="{label}">{defs}{body}</svg>\n')


def patch(t=None):
    """The whole patch, for 64 px and larger. With t the ring text is drawn as shapes; without, as live Georgia text."""
    body = (f'<circle cx="50" cy="50" r="48" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="2.2"/>'
            f'<circle cx="50" cy="50" r="44.5" fill="none" stroke="{BRASS_DIM}" stroke-width=".8" stroke-dasharray="1.6 1.6"/>'
            f'<circle cx="50" cy="50" r="28" fill="url(#gs-g)" stroke="{GREEN}" stroke-opacity=".7" stroke-width="1.2"/>')
    if t:
        top, _ = t.ring(NAME, 7.2, 1.7, 36, True, BRASS_BRIGHT)
        low, width = t.ring(YEAR, 6.5, 2.0, 36, False, MUTED)
        body += top + low
        for side in (-1, 1):                              # a star either side of the year, on the same circle
            phi = math.pi / 2 - side * (width / 2 + 8.5) / 36
            body += star(50 + 33.6 * math.cos(phi), 50 + 33.6 * math.sin(phi), 2.9, -math.pi / 2 + (phi - math.pi / 2))
    else:
        font = "font-family=\"Georgia, 'Times New Roman', serif\" text-anchor=\"middle\""
        body += (f'<text {font} font-size="7.2" letter-spacing="1.7" fill="{BRASS_BRIGHT}"><textPath href="#gs-top" startOffset="50%">{NAME}</textPath></text>'
                 f'<text {font} font-size="6.5" letter-spacing="2" fill="{MUTED}"><textPath href="#gs-low" startOffset="50%">★ {YEAR} ★</textPath></text>')
    return body + group(knob(0), 1.0, 49.3, 50.3)


def simplified():
    """A, for 32 to 63 px: the rim, the inner ring and the knob with its scale and lit window; no text, no dashed ring."""
    return (f'<circle cx="50" cy="50" r="47" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="4"/>'
            f'<circle cx="50" cy="50" r="36" fill="url(#gs-g)" stroke="{GREEN}" stroke-opacity=".75" stroke-width="2"/>' + group(knob(1), 1.3, 49.6, 50.3))


def tiny():
    """B, for under 32 px: a thick ring and the knob with its pointer, drawn bold."""
    return f'<circle cx="50" cy="50" r="45" fill="{NAVY}" stroke="{BRASS}" stroke-width="9"/>' + group(knob(2), 1.16, 52.0, 50)


async def render(jobs):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for source, target, size in jobs:
            page = await browser.new_page(viewport={"width": size, "height": size})
            art = source.read_text(encoding="utf-8").split("\n", 1)[1].replace('width="1024" height="1024"', f'width="{size}" height="{size}"', 1)
            await page.set_content(f'<html><body style="margin:0;background:transparent">{art}</body></html>')
            await page.screenshot(path=str(target), omit_background=True)
            await page.close()
        await browser.close()


if __name__ == "__main__":
    args, here = sys.argv[1:], pathlib.Path(__file__).resolve().parent
    opt = lambda name: args[args.index(name) + 1] if name in args else None
    font = opt("--font") or os.environ.get("GELASIO") or next((p for p in (os.path.expanduser("~/.local/share/fonts/Gelasio-400-normal.ttf"),
                                                                 "/usr/share/fonts/truetype/gelasio/Gelasio-Regular.ttf") if os.path.exists(p)), None)
    if not font:
        sys.exit("Gelasio not found: pass --font <file> or set GELASIO (docs/record/fonts.sh installs it)")
    flat = opt("--flat")
    place = (lambda kind: pathlib.Path(flat)) if flat else (lambda kind: here / kind)
    for kind in ("patch", "mark", "export"):
        place(kind).mkdir(parents=True, exist_ok=True)
    files = {"glareshield-patch-outlined.svg": ("patch", svg("mission patch, text as shapes (use this one)", "Glareshield mission patch", patch(Type(TTFont(font))))),
             "glareshield-patch.svg": ("patch", svg("mission patch, with live Georgia text (for reference; use the outlined one)", "Glareshield mission patch", patch())),
             "glareshield-mark-simplified.svg": ("mark", svg("simplified mark (A), for 32-63 px", "Glareshield", simplified())),
             "glareshield-mark-tiny.svg": ("mark", svg("tiny mark (B), for under 32 px", "Glareshield", tiny(), grad=False))}
    for name, (kind, text) in files.items():
        (place(kind) / name).write_text(text, encoding="utf-8")
    print("wrote", ", ".join(files))
    if "--no-png" not in args:
        jobs = [(place(files[src][0]) / src, place("export") / f"{stem}-{size}.png", size) for src, (stem, sizes) in PNG.items() for size in sizes]
        asyncio.run(render(jobs))
        print("wrote", len(jobs), "PNGs")
