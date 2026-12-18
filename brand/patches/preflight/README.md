<p align="center"><img src="export/preflight-patch-256.png" width="128" height="128" alt="The Preflight patch"></p>

# Preflight logo

The Preflight mission patch: a brass rim with stitching, "PREFLIGHT" around the top, "★ 2026 ★" underneath and a
green inner ring (a current project). In the centre is a preflight checklist on a clipboard, with two items ticked
and the last one still to do. It is the same family as the developer's other patches (NEDAP, NGS, Hot Mic,
Glareshield). Approved by the developer on Dec 18, 2026.

The centre is original line art drawn for this patch, not an icon set. The ring text is converted to outlines from
Gelasio (SIL Open Font License, with Georgia's letter widths), so no font is needed to show it.

## Which version, by size

| Shown at | Version | File |
|---|---|---|
| 64 px and up | The full patch | `patch/preflight-patch.svg` (PNGs: `export/preflight-patch-64.png` to `-1024.png`) |
| 32 to 63 px | Simplified: no text, bigger checklist | `mark/preflight-mark-simplified.svg` (`export/preflight-mark-simplified-32.png`, `-48.png`) |
| Under 32 px | Tiny: thick brass ring, solid cream clipboard | `mark/preflight-mark-tiny.svg` (`export/preflight-mark-tiny-16.png`, `-20.png`, `-24.png`) |

- **Windows icon:** `export/preflight.ico` holds every size from 16 to 256 px, each drawn from the version the size
  rule picks (16 to 24 px tiny, 32 to 48 px simplified, 64 px and up the patch). Use it for the app, the installer,
  the Start menu and the taskbar.
- **Tray:** always the tiny mark.
- **Settings and About windows:** the patch at 64 px or larger.

## Changing the logo

The logo is only ever changed in `make.py`. Run it to rebuild every file:

```
pip install fonttools pillow cairosvg
python3 brand/make.py <path to Gelasio .ttf>      (or set GELASIO to the .ttf)
```

Never edit the SVGs or PNGs by hand, and never redraw the patch elsewhere.

## Rules

- Keep clear space of at least a tenth of the width around it.
- Don't recolour, stretch, rotate, crop or add effects or shadows.
- Don't show the full patch below 64 px.
- Only ™ may be used until a registration is granted, never ®.

<p align="center"><sub>Preflight · © 2026 Malcolm Syme · <a href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a><br>
Preflight and the Preflight patch are trademarks of Malcolm Syme.</sub></p>
