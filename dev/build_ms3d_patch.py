#!/usr/bin/env python3
"""Draws the MS 3D Printing mission patch (the 3D-Printing-Files repository).

It belongs to the same family as the developer's other mission patches: the brass rim and stitching, the project's
name on the ring, the start year between two stars at the bottom, and an inner ring whose colour shows the status
(green for a current project). The centre is original line art drawn for this patch: a part on the build plate, its
layers showing, with the printer's nozzle above it. The lettering is converted to outlines from Gelasio (SIL Open
Font License; Georgia's letter widths), so the files look the same on every device and in print. Nothing here is
taken from an icon set.

Usage:  python3 brand/build_ms3d_patch.py <path to a Gelasio regular font file (.ttf or .woff)> [output folder]
Writes  ms3d-patch.svg, ms3d-mark.svg and ms3d-mark-small.svg (to brand/patch/ beside this script by default).
The PNGs are rendered from these three files; never edit the files by hand.

© 2026 Malcolm Syme · mcsyme11@gmail.com
"""
import math, pathlib, sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

NAVY_DEEP, BRASS, BRASS_DIM, BRASS_BRIGHT = "#0C1119", "#C0A062", "#7E6A45", "#E2C88E"
CREAM, MUTED, GREEN = "#EDE6D3", "#98A0AB", "#8FB996"
NAME, YEAR, LABEL, RING = "MS 3D PRINTING", "2026", "MS 3D Printing", GREEN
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


def part(cx, cy, k, sw, layers=3, layer_sw=.75, nozzle=True):
    """Original line art: a printed block seen from a corner, its layers showing on the two front faces, and the
    printer's nozzle above it. Drawn around (0, 0), then scaled by k and moved to (cx, cy)."""
    a, b, h = 12.0, 6.0, 14.0                     # half the width, half the depth of the top face, the height
    top = -6.25 if nozzle else -(2 * b + h) / 2   # the block alone sits centred
    A, B, C = (0, top), (a, top + b), (a, top + b + h)
    D, E, F, G = (0, top + 2 * b + h), (-a, top + b + h), (-a, top + b), (0, top + 2 * b)
    pt = lambda p: f"{n(p[0])} {n(p[1])}"
    block = f"M{pt(A)}L{pt(B)}L{pt(C)}L{pt(D)}L{pt(E)}L{pt(F)}ZM{pt(F)}L{pt(G)}L{pt(B)}M{pt(G)}L{pt(D)}"
    lines = ""
    for i in range(1, layers + 1):
        dy = h * i / (layers + 1)
        lines += f"M{n(-a)} {n(top + b + dy)}L0 {n(top + 2 * b + dy)}L{n(a)} {n(top + b + dy)}"
    out = [f'<g transform="translate({n(cx)} {n(cy)}) scale({n(k)})" fill="none" stroke-linecap="round" stroke-linejoin="round">']
    if lines:
        out.append(f'<path d="{lines}" stroke="{CREAM}" stroke-opacity=".55" stroke-width="{n(layer_sw / k)}"/>')
    out.append(f'<path d="{block}" stroke="{CREAM}" stroke-width="{n(sw / k)}"/>')
    if nozzle:
        tip = top - 1.5                            # a small gap above the block's top corner
        cone, blk = tip - 4.0, tip - 4.0 - 5.6
        out.append(f'<path d="M-1 {n(tip)}H1L2.8 {n(cone)}H-2.8ZM-4.6 {n(cone)}H4.6V{n(blk)}H-4.6ZM0 {n(blk)}V{n(blk - 3.2)}" '
                   f'stroke="{BRASS_BRIGHT}" stroke-width="{n(sw / k)}"/>')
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
             f'<circle cx="50" cy="50" r="28" fill="url(#ms3dg)" stroke="{RING}" stroke-opacity=".75" stroke-width="1.2"/>']
    top, _ = t.ring(NAME, 7.2, 1.6, 36, True, BRASS_BRIGHT)
    low, width = t.ring(YEAR, 6.5, 2.0, 36, False, MUTED)
    parts += top + low
    for side in (-1, 1):                          # a star either side of the year, on the same circle
        phi = math.pi / 2 - side * (width / 2 + 8.5) / 36
        parts.append(star(50 + 33.6 * math.cos(phi), 50 + 33.6 * math.sin(phi), 2.9, -math.pi / 2 + (phi - math.pi / 2)))
    parts.append(part(50, 50.4, 1.0, 1.5))
    return svg("".join(parts), "ms3dg")


def mark():
    """About 32 to 63 px: the rim, the inner ring, the block and the nozzle; no ring lettering."""
    body = (f'<circle cx="50" cy="50" r="47" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="5"/>'
            f'<circle cx="50" cy="50" r="35" fill="url(#ms3dm)" stroke="{RING}" stroke-opacity=".8" stroke-width="2.6"/>'
            + part(50, 50.5, 1.28, 2.1, layers=2, layer_sw=1.2))
    return svg(body, "ms3dm")


def small():
    """16 to 31 px: a heavy rim and the block alone."""
    body = (f'<circle cx="50" cy="50" r="44" fill="url(#ms3ds)" stroke="{BRASS}" stroke-width="10"/>'
            + part(50, 50, 2.05, 6.4, layers=0, nozzle=False))
    return svg(body, "ms3ds")


if __name__ == "__main__":
    t = Type(TTFont(sys.argv[1]))
    out = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(__file__).resolve().parent / "patch"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ms3d-patch.svg").write_text(patch(t), encoding="utf-8")
    (out / "ms3d-mark.svg").write_text(mark(), encoding="utf-8")
    (out / "ms3d-mark-small.svg").write_text(small(), encoding="utf-8")
    print("wrote ms3d-patch.svg, ms3d-mark.svg, ms3d-mark-small.svg to", out)
