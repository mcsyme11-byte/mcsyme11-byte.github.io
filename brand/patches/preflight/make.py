#!/usr/bin/env python3
# Preflight · brand files · © 2026 Malcolm Syme · mcsyme11@gmail.com
# Preflight and the Preflight patch are trademarks of Malcolm Syme.
#
# Makes every logo file in brand/ from the drawing below, so the logo is only ever changed here:
#   - brand/patch/preflight-patch.svg        the mission patch, ring text as shapes (64 px and larger)
#   - brand/mark/preflight-mark-simplified.svg   no text, bigger checklist (32 to 63 px)
#   - brand/mark/preflight-mark-tiny.svg         thick ring, solid checklist (under 32 px: tray, tab, lists)
#   - brand/export/*.png  the PNGs at 16, 32, 48, 64, 128, 256 and 512 px (and 1024 for the patch)
#   - brand/export/preflight.ico  one Windows icon, 16 to 256 px, each size drawn from the version the size rule picks
#
# The patch follows the developer's patch family (NEDAP, NGS, Hot Mic, Glareshield): brass rim, dashed stitching, the
# name around the top, the start year between two stars underneath, and a green inner ring for a current project.
# The ring text is converted to outlines from Gelasio (SIL Open Font License; Georgia's letter widths), so no font is
# needed to show it. The centre is original line art drawn for this patch: a preflight checklist on a clipboard, two
# items ticked and the last one still to do.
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

HERE = pathlib.Path(__file__).resolve().parent
CANDIDATES = [sys.argv[1] if len(sys.argv) > 1 else '', os.environ.get('GELASIO', ''),
              os.path.expanduser('~/.local/share/fonts/Gelasio-400-normal.ttf'),
              '/usr/share/fonts/truetype/gelasio/Gelasio-Regular.ttf',
              '/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf']
FONT = next((p for p in CANDIDATES if p and os.path.exists(p)), None)
if not FONT:
    sys.exit('Gelasio not found: pass the path to its .ttf, or set GELASIO')

# The family's colours, unchanged.
NAVY_DEEP, BRASS, BRASS_DIM, BRASS_BRIGHT = '#0C1119', '#C0A062', '#7E6A45', '#E2C88E'
GREEN, CREAM, MUTED = '#8FB996', '#EDE6D3', '#98A0AB'
GRADIENT = ('<radialGradient id="pf-g" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#26324A"/>'
            '<stop offset="1" stop-color="#0E1520"/></radialGradient>')
CREDIT = '<!-- Preflight {what} · © 2026 Malcolm Syme · mcsyme11@gmail.com · Preflight and the Preflight patch are trademarks of Malcolm Syme -->\n'

# The checklist, on a 24-unit grid: the board, the clip, two ticked items, one still to do.
BOARD = 'M6.6 4.4H17.4A1.6 1.6 0 0 1 19 6V20A1.6 1.6 0 0 1 17.4 21.6H6.6A1.6 1.6 0 0 1 5 20V6A1.6 1.6 0 0 1 6.6 4.4Z'
CLIP = 'M9.6 2.6H14.4A0.9 0.9 0 0 1 15.3 3.5V5.6A0.9 0.9 0 0 1 14.4 6.5H9.6A0.9 0.9 0 0 1 8.7 5.6V3.5A0.9 0.9 0 0 1 9.6 2.6Z'
TICKS = 'M7.3 9.8L8.7 11.2L11.1 8.6M7.3 14.2L8.7 15.6L11.1 13'
LINES = 'M12.8 10H16.8M12.8 14.4H16.8M12.8 18.6H15.6'
OPEN_BOX = 'M7.6 17.4H10.2V20H7.6Z'
CENTRE = (12.0, 12.1)   # the middle of the drawing's bounds


def place(scale):
    return round(50 - CENTRE[0] * scale, 2), round(50 - CENTRE[1] * scale, 2)


def checklist(scale, width):
    x, y = place(scale)
    return (f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{CREAM}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{BOARD}"/><path d="{CLIP}" fill="#141B26"/><path d="{TICKS}" stroke="{GREEN}"/>'
            f'<path d="{LINES}" stroke-width="{width * 0.8:.2f}"/><path d="{OPEN_BOX}" stroke-width="{width * 0.8:.2f}"/></g>')


def checklist_solid(scale):
    """Under 32 px: the board as a solid cream shape with the ticks cut in navy, since thin lines blur at 16 px."""
    x, y = place(scale)
    return (f'<g transform="translate({x} {y}) scale({scale})" stroke-linecap="round" stroke-linejoin="round">'
            f'<path d="{BOARD}" fill="{CREAM}"/><path d="{CLIP}" fill="{BRASS}"/>'
            f'<path d="M7.6 10.2L9.2 11.8L12.2 8.6M7.6 15.4L9.2 17L12.2 13.8" fill="none" stroke="{NAVY_DEEP}" stroke-width="2.1"/>'
            f'<path d="M13.9 10.4H16.6M13.9 15.6H16.6" fill="none" stroke="{NAVY_DEEP}" stroke-width="1.8"/></g>')


def star(cx, cy, r, rot):
    pts = []
    for i in range(10):
        a = rot + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.42
        pts.append(f'{cx + rr * math.cos(a):.3f},{cy + rr * math.sin(a):.3f}')
    return f'<polygon points="{" ".join(pts)}" fill="{MUTED}"/>'


class Ring:
    """Lays text along a circle as outlines (the same code as the NEDAP and NGS patches)."""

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
             f'<circle cx="50" cy="50" r="28" fill="url(#pf-g)" stroke="{GREEN}" stroke-opacity=".7" stroke-width="1.2"/>']
    top, _ = ring.text('PREFLIGHT', 7.4, 1.6, 36, 50, 50, True, BRASS_BRIGHT)
    year, width = ring.text('2026', 6.5, 2.0, 36, 50, 50, False, MUTED)
    parts += top + year
    for side in (-1, 1):
        phi = math.pi / 2 - side * (width / 2 + 8.5) / 36
        parts.append(star(50 + 33.6 * math.cos(phi), 50 + 33.6 * math.sin(phi), 2.9, phi - math.pi))
    parts.append(checklist(1.17, 1.4))
    return svg(''.join(parts), 'Preflight patch')


def mark_simplified():
    return svg(f'<circle cx="50" cy="50" r="47" fill="{NAVY_DEEP}" stroke="{BRASS}" stroke-width="5"/>'
               f'<circle cx="50" cy="50" r="35" fill="url(#pf-g)" stroke="{GREEN}" stroke-opacity=".75" stroke-width="2.6"/>'
               + checklist(2.05, 1.6), 'Preflight')


def mark_tiny():
    return svg(f'<circle cx="50" cy="50" r="45" fill="url(#pf-g)" stroke="{BRASS}" stroke-width="10"/>' + checklist_solid(2.9), 'Preflight')


def png(svg_text, size):
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg_text.encode(), output_width=size, output_height=size))).convert('RGBA')


def main():
    ring = Ring(TTFont(FONT))
    files = {'patch/preflight-patch.svg': ('patch', patch(ring)),
             'mark/preflight-mark-simplified.svg': ('simplified mark', mark_simplified()),
             'mark/preflight-mark-tiny.svg': ('tiny mark', mark_tiny())}
    for rel, (what, text) in files.items():
        path = HERE / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(CREDIT.format(what=what) + text)
    p, s, t = (files[k][1] for k in files)

    def pick(size):   # the size rule: patch from 64 px, simplified from 32 px, tiny below
        return p if size >= 64 else s if size >= 32 else t

    out = HERE / 'export'
    out.mkdir(exist_ok=True)
    for size in (64, 128, 256, 512, 1024):
        png(p, size).save(out / f'preflight-patch-{size}.png')
    for size in (32, 48):
        png(s, size).save(out / f'preflight-mark-simplified-{size}.png')
    for size in (16, 20, 24):
        png(t, size).save(out / f'preflight-mark-tiny-{size}.png')
    sizes = [16, 20, 24, 32, 40, 48, 64, 128, 256]
    images = [png(pick(n), n) for n in sizes]
    images[-1].save(out / 'preflight.ico', format='ICO', sizes=[(n, n) for n in sizes], append_images=images[:-1])
    print('Wrote the patch, both marks, the PNGs and preflight.ico in', HERE)


if __name__ == '__main__':
    main()
