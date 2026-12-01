#!/usr/bin/env python3
"""Draws the MS Papers / Research mission patch.

It belongs to the same family as the developer's other mission patches: the brass rim and stitching, the project's
name on the ring, the start year between two stars at the bottom, and an inner ring whose colour shows the status
(green for a current project). The centre is original line art drawn for this patch: a research paper with its
corner folded, a title line, an airfoil drawn as its figure and lines of text, with a magnifying glass over the page.
The lettering is converted to outlines from Gelasio (SIL Open Font License; Georgia's letter widths), so the files
look the same on every device and in print. Nothing here is taken from an icon set.

The project has no repository yet, so this script and its files live on the portfolio site for now
(dev/build_papers_patch.py, brand/patches/). When the project's repository is made, the script and the files move
to that repository's brand/ folder, which becomes the master copy, and the portfolio copies them from there.

Usage:  python3 dev/build_papers_patch.py <path to a Gelasio regular font file (.ttf or .woff)> [output folder]
Writes  ms-papers-patch.svg, ms-papers-mark.svg and ms-papers-mark-small.svg (to brand/patches/ by default).
The PNGs are rendered from these three files; never edit the files by hand.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import math, pathlib, sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

NAVY_DEEP, BRASS, BRASS_DIM, BRASS_BRIGHT = "#0C1119", "#C0A062", "#7E6A45", "#E2C88E"
CREAM, MUTED, GREEN, LENS = "#EDE6D3", "#98A0AB", "#8FB996", "#1A2540"
NAME, YEAR, LABEL, RING = "MS PAPERS · RESEARCH", "2026", "MS Papers / Research", GREEN
CREDIT = "mission patch · © 2026 Malcolm Syme · mcsyme11@gmail.com"


class Type:
    """Text as outlines, laid along a circle the way SVG textPath lays it."""

    def __init__(self, font):
        self.font, self.glyphs, self.cmap, self.upm = font, font.getGlyphSet(), font.getBestCmap(), font["head"].unitsPerEm

    def adv(self, ch, size):
        return self.font["hmtx"][self.cmap[ord(ch)]][0] * size / self.upm

    def ring(self, s, size, spacing, r, top, fill):
        widths = [self.adv(c, size) for c in s]
        total, out = sum(widths) + spacing * (len(s) - 1), []
        pos = -total / 2
        for ch, a in zip(s, widths):
            ang = (pos + a / 2) / r
            phi = (-math.pi / 2 + ang) if top else (math.pi / 2 - ang)
            rot = phi + math.pi / 2 if top else phi - math.pi / 2
            px, py = 50 + r * math.cos(phi), 50 + r * math.sin(phi)
            if ch.strip():
                pen, k = SVGPathPen(self.glyphs), size / self.upm
                c, sn, ax = math.cos(rot), math.sin(rot), -self.font["hmtx"][self.cmap[ord(ch)]][0] / 2
                self.glyphs[self.cmap[ord(ch)]].draw(TransformPen(pen, (k * c, k * sn, k * sn, -k * c, px + k * c * ax, py + k * sn * ax)))
                if pen.getCommands():
                    out.append(f'<path d="{pen.getCommands()}" fill="{fill}"/>')
            pos += a + spacing
        return out, total


def star(cx, cy, r, rot):
    pts = []
    for i in range(10):
        a, rr = rot + i * math.pi / 5, r if i % 2 == 0 else r * 0.42
        pts.append(f"{cx + rr * math.cos(a):.2f},{cy + rr * math.sin(a):.2f}")
    return f'<polygon points="{" ".join(pts)}" fill="{MUTED}"/>'


def n(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def paper(cx, cy, k, sw, detail=True, lens=True):
    """Original line art: a page with its top right corner folded, a title line, an airfoil as its figure and lines
    of text, and a magnifying glass over the lower right of the page. Drawn around (0, 0), then scaled by k and moved
    to (cx, cy)."""
    page = "M-11 -14H3L8 -9V12H-11ZM3 -14V-9H8"
    out = [f'<g transform="translate({n(cx)} {n(cy)}) scale({n(k)})" fill="none" stroke-linecap="round" stroke-linejoin="round">',
           f'<path d="{page}" stroke="{CREAM}" stroke-width="{n(sw / k)}"/>']
    if detail:
        text = "M-7.5 -10H-0.5M-7.5 -6.5H4.5M-7.5 4.5H-2M-7.5 8H-3.2"
        if not lens:
            text += "M-2 4.5H4.5M-3.2 8H2.5"
        out.append(f'<path d="{text}" stroke="{CREAM}" stroke-opacity=".55" stroke-width="{n(.9 / k * max(k, 1))}"/>')
        foil = "M-7.5 -1.4C-7.5 -2.9 -5.6 -3.6 -2.6 -3.5C0.6 -3.4 3.6 -2.3 5 -0.9C2 -0.6 -2.5 -0.1 -5 -0.1C-6.8 -0.1 -7.5 -0.5 -7.5 -1.4Z"
        out.append(f'<path d="{foil}" stroke="{BRASS_BRIGHT}" stroke-width="{n(sw * .7 / k)}"/>')
    else:
        out.append(f'<path d="M-6.5 -6.5H2.5M-6.5 -0.5H3.5M-6.5 5.5H1" stroke="{CREAM}" stroke-width="{n(sw * .8 / k)}"/>')
    if lens:
        cxl, cyl, r = 4.6, 7.6, 5.0
        d = r / math.sqrt(2)
        out.append(f'<circle cx="{n(cxl)}" cy="{n(cyl)}" r="{n(r)}" fill="{LENS}" stroke="{BRASS_BRIGHT}" stroke-width="{n(sw / k)}"/>')
        out.append(f'<path d="M{n(cxl - r * .55)} {n(cyl - r * .1)}A{n(r * .58)} {n(r * .58)} 0 0 1 {n(cxl - r * .1)} {n(cyl - r * .55)}" '
                   f'stroke="{CREAM}" stroke-opacity=".6" stroke-width="{n(sw * .6 / k)}"/>')
        out.append(f'<path d="M{n(cxl + d)} {n(cyl + d)}L{n(cxl + d + 4.6)} {n(cyl + d + 4.6)}" stroke="{BRASS_BRIGHT}" '
                   f'stroke-width="{n(sw * 1.9 / k)}"/>')
    out.append("</g>")
    return "".join(out)


def svg(body, gid):
    grad = (f'<radialGradient id="{gid}" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#26324A"/>'
            '<stop offset="1" stop-color="#0E1520"/></radialGradient>')
    return (f'<!-- {LABEL} {CREDIT} -->\n<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" '
            f'aria-label="{LABEL} mission patch"><defs>{grad}</defs>{body}</svg>\n')


def patch(t):
    """64 px and larger: the whole patch."""
    parts = [f'<circle cx="50" cy="50" r="48" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="2.2"/>',
             f'<circle cx="50" cy="50" r="44.5" fill="none" stroke="{BRASS_DIM}" stroke-width=".8" stroke-dasharray="1.6 1.6"/>',
             f'<circle cx="50" cy="50" r="28" fill="url(#mspg)" stroke="{RING}" stroke-opacity=".75" stroke-width="1.2"/>']
    top, _ = t.ring(NAME, 6.6, 1.4, 36, True, BRASS_BRIGHT)
    low, width = t.ring(YEAR, 6.5, 2.0, 36, False, MUTED)
    parts += top + low
    for side in (-1, 1):                          # a star either side of the year, on the same circle
        phi = math.pi / 2 - side * (width / 2 + 8.5) / 36
        parts.append(star(50 + 33.6 * math.cos(phi), 50 + 33.6 * math.sin(phi), 2.9, -math.pi / 2 + (phi - math.pi / 2)))
    parts.append(paper(48.6, 48.4, 1.15, 1.5))
    return svg("".join(parts), "mspg")


def mark():
    """About 32 to 63 px: the rim, the inner ring, the page and the magnifying glass; no ring lettering."""
    body = (f'<circle cx="50" cy="50" r="47" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="5"/>'
            f'<circle cx="50" cy="50" r="35" fill="url(#mspm)" stroke="{RING}" stroke-opacity=".8" stroke-width="2.6"/>'
            + paper(48.2, 48.2, 1.5, 2.3))
    return svg(body, "mspm")


def small():
    """16 to 31 px: a heavy rim and the page alone."""
    body = (f'<circle cx="50" cy="50" r="44" fill="url(#msps)" stroke="{BRASS}" stroke-width="10"/>'
            + paper(51.5, 51, 1.9, 5.6, detail=False, lens=False))
    return svg(body, "msps")


if __name__ == "__main__":
    t = Type(TTFont(sys.argv[1]))
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parent.parent / "brand" / "patches"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ms-papers-patch.svg").write_text(patch(t), encoding="utf-8")
    (out / "ms-papers-mark.svg").write_text(mark(), encoding="utf-8")
    (out / "ms-papers-mark-small.svg").write_text(small(), encoding="utf-8")
    print("wrote ms-papers-patch.svg, ms-papers-mark.svg, ms-papers-mark-small.svg to", out)
