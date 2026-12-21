#!/usr/bin/env python3
# MSFS 2024 Settings Recovery Guide · brand files · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# Makes every logo file in brand/ from the drawing below, so the logo is only ever changed here:
#   - brand/patch/settings-guide-patch.svg            the mission patch, ring text as shapes (64 px and larger)
#   - brand/mark/settings-guide-mark-simplified.svg   no text, bigger and bolder drawing (32 to 63 px)
#   - brand/mark/settings-guide-mark-tiny.svg         thick ring, two solid sliders (under 32 px: tabs, lists)
#   - brand/export/*.png   the PNGs: the patch at 64, 128, 256, 512 and 1024 px, the simplified mark at 32 and 48 px,
#                          the tiny mark at 16, 20 and 24 px
#
# The patch follows the developer's patch family (NEDAP, NGS, Hot Mic, Glareshield, Preflight): brass rim, dashed
# stitching, the name around the top, the start year between two stars underneath, and a green inner ring for a
# current project. The ring text is converted to outlines from Gelasio (SIL Open Font License; Georgia's letter
# widths), so no font is needed to show it. The centre is original line art drawn for this patch: three settings
# sliders under a restore arrow, for settings that can always be put back.
# Chosen by the developer on Dec 20, 2026 from three mock-ups (option B), drawn by the portfolio chat.
#
# Needs: python3 with fontTools, Pillow and cairosvg (pip install fonttools pillow cairosvg), and Gelasio.
# Run:   python3 brand/make.py [path to Gelasio .ttf]      (or set GELASIO to the .ttf)
import io
import math
import os
import pathlib
import sys

import cairosvg
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from PIL import Image
from PIL.PngImagePlugin import PngInfo

HERE = pathlib.Path(__file__).resolve().parent
CANDIDATES = [sys.argv[1] if len(sys.argv) > 1 else '', os.environ.get('GELASIO', ''),
              os.path.expanduser('~/.local/share/fonts/Gelasio-400-normal.ttf'),
              '/usr/share/fonts/truetype/gelasio/Gelasio-Regular.ttf',
              '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf']
FONT = next((p for p in CANDIDATES if p and os.path.exists(p)), None)
if not FONT:
    sys.exit('Gelasio not found: pass the path to its .ttf, or set GELASIO')

NAME = 'MSFS 2024 Settings Recovery Guide'
RING_TEXT = 'SETTINGS RECOVERY GUIDE'
YEAR = '2026'

# The family's colours, unchanged.
NAVY_DEEP, NAVY, BRASS, BRASS_DIM, BRASS_BRIGHT = '#0C1119', '#141B26', '#C0A062', '#7E6A45', '#E2C88E'
GREEN, CREAM, MUTED = '#8FB996', '#EDE6D3', '#98A0AB'
GRADIENT = ('<radialGradient id="sg-g" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#26324A"/>'
            '<stop offset="1" stop-color="#0E1520"/></radialGradient>')
CREDIT_TEXT = NAME + ' {what} · © 2026 Malcolm Syme · mcsyme11@gmail.com'
CREDIT = '<!-- ' + CREDIT_TEXT + ' -->\n'

# The drawing, on a 24-unit grid: a restore arrow (an arc that ends in an arrowhead, travelling back to the left)
# over three sliders. Each slider is (height of its track, position of its knob).
ARROW_ARC = 'M18.6 8.4A7.2 6.2 0 0 0 6.2 6.6'
ARROW_HEAD = 'M3.9 9.3L4.6 4.9L8.6 7.2Z'
SLIDERS = ((11.6, 9.2), (15.4, 15.0), (19.2, 11.4))
TRACK = (5.0, 19.0)
CENTRE = (11.51, 12.61)   # the middle of the drawing's bounds

# The simplified mark keeps the arrow and two sliders, drawn heavier; the tiny mark keeps two solid sliders.
SIMPLE_ARC = 'M18.8 9.0A7.4 6.0 0 0 0 6.6 7.0'
SIMPLE_HEAD = 'M3.6 10.2L4.6 4.6L9.4 7.6Z'
SIMPLE_SLIDERS = ((13.6, 9.4), (19.0, 14.8))
SIMPLE_CENTRE = (11.56, 13.03)
TINY_SLIDERS = ((8.4, 8.6), (15.6, 15.4))


def place(centre, scale):
    return round(50 - centre[0] * scale, 2), round(50 - centre[1] * scale, 2)


def sliders_drawing(scale, width):
    x, y = place(CENTRE, scale)
    rows = ''.join(f'<path d="M{TRACK[0]} {h}H{TRACK[1]}" stroke="{MUTED}" stroke-width="{width * 0.8:.2f}"/>'
                   f'<path d="M{TRACK[0]} {h}H{k}"/><circle cx="{k}" cy="{h}" r="1.75" fill="{NAVY}"/>' for h, k in SLIDERS)
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{CREAM}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{ARROW_ARC}" stroke="{GREEN}"/>'
            f'<path d="{ARROW_HEAD}" fill="{GREEN}" stroke="{GREEN}" stroke-width="{width * 0.6:.2f}"/>{rows}</g>')


def sliders_simplified(scale, width):
    """32 to 63 px: the arrow and two sliders, heavier, with solid knobs."""
    x, y = place(SIMPLE_CENTRE, scale)
    rows = ''.join(f'<path d="M{TRACK[0]} {h}H{TRACK[1]}"/><circle cx="{k}" cy="{h}" r="2.5" fill="{CREAM}" stroke="{NAVY_DEEP}" stroke-width="0.9"/>'
                   for h, k in SIMPLE_SLIDERS)
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{CREAM}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{SIMPLE_ARC}" stroke="{GREEN}"/>'
            f'<path d="{SIMPLE_HEAD}" fill="{GREEN}" stroke="{GREEN}" stroke-width="{width * 0.5:.2f}"/>{rows}</g>')


def sliders_solid(scale):
    """Under 32 px: two solid cream tracks with green knobs, since thin lines and the arrow blur at 16 px."""
    x, y = place((12, 12), scale)
    rows = ''.join(f'<path d="M5.4 {h}H18.6" stroke="{CREAM}" stroke-width="2.7"/>'
                   f'<circle cx="{k}" cy="{h}" r="3.1" fill="{GREEN}" stroke="{NAVY_DEEP}" stroke-width="1"/>' for h, k in TINY_SLIDERS)
    return f'<g transform="translate({x} {y}) scale({scale})" stroke-linecap="round">{rows}</g>'


def star(cx, cy, r, rot):
    pts = []
    for i in range(10):
        a = rot + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f'{cx + rr * math.cos(a):.3f},{cy + rr * math.sin(a):.3f}')
    return f'<polygon points="{" ".join(pts)}" fill="{MUTED}"/>'


class Ring:
    """Lays text along a circle as outlines (the same code as the NEDAP, NGS and Preflight patches)."""

    def __init__(self, font):
        self.font, self.glyphs, self.cmap = font, font.getGlyphSet(), font.getBestCmap()
        self.upm = font['head'].unitsPerEm

    def advance(self, ch, size):
        return self.font['hmtx'][self.cmap[ord(ch)]][0] * size / self.upm

    def text(self, s, size, spacing, r, cx, cy, top, fill):
        adv = [self.advance(c, size) for c in s]
        total = sum(adv) + spacing * (len(s) - 1)
        out, pos = [], -total / 2
        for ch, a in zip(s, adv):
            ang = (pos + a / 2) / r
            phi = (-math.pi / 2 + ang) if top else (math.pi / 2 - ang)
            rot = phi + math.pi / 2 if top else phi - math.pi / 2
            px, py = cx + r * math.cos(phi), cy + r * math.sin(phi)
            if ch.strip():
                pen = SVGPathPen(self.glyphs)
                k = size / self.upm
                c, sn = math.cos(rot), math.sin(rot)
                ax = -self.font['hmtx'][self.cmap[ord(ch)]][0] / 2
                self.glyphs[self.cmap[ord(ch)]].draw(TransformPen(pen, (k * c, k * sn, k * sn, -k * c, px + k * c * ax, py + k * sn * ax)))
                if pen.getCommands():
                    out.append(f'<path d="{pen.getCommands()}" fill="{fill}"/>')
            pos += a + spacing
        return out, total


def svg(body, label):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" role="img" aria-label="{label}"><defs>{GRADIENT}</defs>{body}</svg>\n'


def patch(ring):
    parts = [f'<circle cx="50" cy="50" r="48" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="2.2"/>',
             f'<circle cx="50" cy="50" r="44.5" fill="none" stroke="{BRASS_DIM}" stroke-width=".8" stroke-dasharray="1.6 1.6"/>',
             f'<circle cx="50" cy="50" r="28" fill="url(#sg-g)" stroke="{GREEN}" stroke-opacity=".7" stroke-width="1.2"/>']
    top, _ = ring.text(RING_TEXT, 5.9, 1.25, 36, 50, 50, True, BRASS_BRIGHT)
    year, width = ring.text(YEAR, 6.5, 2.0, 36, 50, 50, False, MUTED)
    parts += top + year
    for side in (-1, 1):
        phi = math.pi / 2 - side * (width / 2 + 8.5) / 36
        parts.append(star(50 + 33.6 * math.cos(phi), 50 + 33.6 * math.sin(phi), 2.9, phi - math.pi))
    parts.append(sliders_drawing(1.9, 1.25))
    return svg(''.join(parts), NAME + ' patch')


def mark_simplified():
    return svg(f'<circle cx="50" cy="50" r="47" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="5"/>'
               f'<circle cx="50" cy="50" r="35" fill="url(#sg-g)" stroke="{GREEN}" stroke-opacity=".75" stroke-width="2.6"/>'
               + sliders_simplified(2.55, 2.1), NAME)


def mark_tiny():
    return svg(f'<circle cx="50" cy="50" r="45" fill="url(#sg-g)" stroke="{BRASS}" stroke-width="10"/>' + sliders_solid(3.3), NAME)


def png(svg_text, size):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_text.encode(), output_width=size, output_height=size))).convert('RGBA')


def save(image, path, what):
    info = PngInfo()
    info.add_text('Copyright', '© 2026 Malcolm Syme · mcsyme11@gmail.com')
    info.add_text('Title', CREDIT_TEXT.format(what=what).split(' · ')[0])
    image.save(path, pnginfo=info)


def main():
    ring = Ring(TTFont(FONT))
    files = {'patch/settings-guide-patch.svg': ('patch', patch(ring)),
             'mark/settings-guide-mark-simplified.svg': ('simplified mark', mark_simplified()),
             'mark/settings-guide-mark-tiny.svg': ('tiny mark', mark_tiny())}
    for rel, (what, text) in files.items():
        path = HERE / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(CREDIT.format(what=what) + text, encoding='utf-8')
    p, s, t = (files[k][1] for k in files)
    out = HERE / 'export'
    out.mkdir(exist_ok=True)
    for size in (64, 128, 256, 512, 1024):
        save(png(p, size), out / f'settings-guide-patch-{size}.png', 'patch')
    for size in (32, 48):
        save(png(s, size), out / f'settings-guide-mark-simplified-{size}.png', 'simplified mark')
    for size in (16, 20, 24):
        save(png(t, size), out / f'settings-guide-mark-tiny-{size}.png', 'tiny mark')
    print('Wrote the patch, both marks and the PNGs in', HERE)


if __name__ == '__main__':
    main()
