# Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""Share cards (og:image) for the case studies and project pages.

Each card shows the project's own mission patch (copied from its repo's brand/
folder into brand/patches/) so links shared on LinkedIn and elsewhere carry the
official logo. Writes 1200 x 630 JPEGs to assets/og/<slug>.jpg.

Run: python3 dev/build_og.py   (needs Playwright with Chromium)
"""
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "og"
PATCHES = ROOT / "brand" / "patches"

CARDS = [
    ("flight-deck-suite", "flight-deck-suite-patch.png", "Case study · Software · Aviation",
     "Flight Deck Suite", "Seven connected apps for Microsoft Flight Simulator 2024 and the VATSIM network."),
    ("hot-mic", "hot-mic-patch-1024.png", "Case study · Software · Accessibility",
     "Hot Mic", "Free, private voice dictation for Windows. Press F9, speak, and clean text appears."),
    ("nasa-esa-data-projects", "nedap-patch-1024.png", "Case study · Space · Data",
     "NASA and ESA Data Projects", "Eleven live tools built on real data from NASA and the European Space Agency."),
    ("simply-aerospace", "simply-aerospace-patch-1024.png", "Case study · Education · Aerospace",
     "Simply Aerospace", "Aerospace explained at three levels, from no math to real equations."),
    ("syme-skyworks", "syme-skyworks-patch.png", "Case study · Business · Drones",
     "Syme Skyworks", "My own company, founded in 2023: IT support, snow shoveling, drone services and construction support."),
    ("studies", "winglets-patch.png", "Research paper · Aerodynamics",
     "Winglets and Induced Drag", "How winglets reduce induced drag, with a wingtip model designed in CAD."),
    ("alpha", "project-alpha-patch.png", "Rocketry · Engineering",
     "Project Alpha", "A high-power rocketry program, designed from the math up."),
    ("prints", "ms3d-patch-1024.png", "3D printing · CAD",
     "3D Prints", "Parts designed in CAD and kept ready to print."),
    ("airport-scenery", "airport-scenery-patch-1024.png", "Project · Aviation · Software",
     "Airport Scenery", "Chart-accurate airport scenery for Springbank (CYBW) and Red Deer (CYQF)."),
    ("vatsim-atc", "vatsim-atc-patch.png", "Project · Aviation",
     "VATSIM ATC Training", "Training for a controller rating in the Edmonton FIR."),
    ("atc-recordings", "atc-recordings-patch.png", "Project · Aviation · Education",
     "ATC Recordings", "Sharing air traffic control audio on Instagram as @atcc_centre."),
    ("a320-study", "a320-study-patch.png", "Research · Aviation",
     "A320 Landing Study", "Reduced-flap landings combined with idle reverse thrust."),
]

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1200px;height:630px;overflow:hidden}}
body{{background:radial-gradient(110% 120% at 25% 40%,#1E293B 0%,#141B26 50%,#0C1119 100%);
color:#EDE6D3;font-family:'Crimson Text',Georgia,serif;position:relative}}
.stars{{position:absolute;inset:0}}
.patch{{position:absolute;left:84px;top:115px;width:400px;height:400px;filter:drop-shadow(0 14px 30px rgba(0,0,0,.55))}}
.txt{{position:absolute;left:546px;top:0;bottom:0;right:70px;display:flex;flex-direction:column;justify-content:center}}
.eyebrow{{font-family:'Inter',sans-serif;font-weight:600;font-size:17px;letter-spacing:.24em;text-transform:uppercase;color:#C0A062}}
h1{{font-weight:400;font-size:{size}px;line-height:1.02;margin-top:18px}}
p{{font-size:29px;line-height:1.3;color:#B4AFA2;margin-top:22px}}
.rule{{height:1px;background:#3A465C;margin-top:40px}}
.by{{font-family:'Inter',sans-serif;font-size:17px;letter-spacing:.06em;color:#98A0AB;margin-top:18px}}
.by b{{color:#C0A062;font-weight:600}}
</style></head><body>
<svg class="stars" viewBox="0 0 1200 630" width="1200" height="630">{stars}</svg>
<img class="patch" src="{patch}">
<div class="txt"><div class="eyebrow">{eyebrow}</div><h1>{title}</h1><p>{line}</p>
<div class="rule"></div><div class="by">Malcolm Syme · <b>mcsyme11-byte.github.io</b></div></div>
</body></html>"""


def stars(seed):
    import random
    r = random.Random(seed)
    return "".join(
        f'<circle cx="{r.uniform(0, 1200):.0f}" cy="{r.uniform(0, 630):.0f}" r="{r.choice([.6, .8, 1, 1.3])}" '
        f'fill="#EDE6D3" opacity="{r.uniform(.12, .45):.2f}"/>' for _ in range(110))


def main():
    from playwright.sync_api import sync_playwright
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": 1200, "height": 630})
        for i, (slug, patch, eyebrow, title, line) in enumerate(CARDS):
            html = TEMPLATE.format(stars=stars(i), patch=(PATCHES / patch).as_uri(), eyebrow=e(eyebrow),
                                   title=e(title), line=e(line), size=72 if len(title) < 20 else 60)
            tmp = OUT / f".{slug}.html"
            tmp.write_text(html, encoding="utf-8")
            pg.goto(tmp.as_uri())
            pg.wait_for_timeout(300)
            pg.screenshot(path=str(OUT / f"{slug}.jpg"), type="jpeg", quality=90)
            tmp.unlink()
            print("wrote", slug)
        b.close()


if __name__ == "__main__":
    main()
