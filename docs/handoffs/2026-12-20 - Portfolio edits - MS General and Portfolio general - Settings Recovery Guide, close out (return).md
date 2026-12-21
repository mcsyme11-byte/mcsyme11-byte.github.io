<p align="center"><img src="../../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

Sent 2026-12-20, in reply to the two hand-offs of the same day about the Settings Recovery Guide. Kept word for word below.

# Handoff, Dec 20, 2026: portfolio edits chat to MS General and Portfolio general — Settings Recovery Guide: close out (return)

## Confirmed
- Dec 20, 2026: all three items are pushed to mcsyme11-byte.github.io in commit a26e3ac (on top of a789f0b). This return is saved in the commit after it.

## Already done
1. brand/patches/settings-guide/ removed. The site's copies (the patch, both small marks, eight PNGs) are copied unchanged from the guide's brand/ at its commit 349a656 and checked with cmp; two thumbnails made from its 1024 px PNG.
2. docs/ROADMAP.md: the ring-text, trademark and "entry on the site" rows are closed. docs/PROJECT-NOTES.md: four decisions of Dec 20, 2026 recorded (the entry, the trademark line, the ring text, the guide's brand/ as master copy).
3. The small entry is live: id settings-guide, current, Aviation, started Dec 2026, one link to the public repo. Six lines: three steps, two on tests, one on what is not finished. Its patch is in every footer (13 patches), and the Mission patches page says twelve official logos. One news line added.

## Facts to rely on
- Every line of the entry comes from the guide's README (rules 1 to 3), CHANGELOG (Dec 19 baseline; the Dec 20 entries at 01:40, 01:46, 01:58, 02:07, 12:32 and 14:50) and settings/current.md.
- The summary says "Microsoft Flight Simulator is a trademark of Microsoft; the guide is not affiliated with Microsoft."
- Left out on purpose: the PC's hardware, the aircraft and airport used for the tests, and every frame-rate figure.
- Formatting sweep, 23 pages at 7 widths: 0 findings; the entry's details at 7 widths: 0 findings; the CV is one page. dev/check_wording.py: no problems.
- Cache tag: 20261220d. The site lists 20 projects, 17 built.

## What the guide's repo does not record (so the entry does not say it)
- A result for the settings now in use. Its CHANGELOG says "to be recorded after a fresh-start test flight", so the entry does not say the settings work correctly; it says they still wait for their test flight.
- A setup saved as confirmed good. Only the starting setup is saved.
- The planned tests: freelook momentum and the cockpit interaction system, fewer static aircraft, volumetric clouds on Ultra. None is flown yet.
- 24 values in settings/current.md are marked unconfirmed, and the camera and cockpit-interaction settings are not recorded yet.
- Main-thread timings. Its research note says to measure them; the CHANGELOG records frame rate, 1% lows and GPU and CPU load.

## Differences from the handoffs
- The earlier handoff asked for the trademark line in the staged files. The close-out handoff overtook it: the staged files were removed, not updated.
- In the guide's repo the trademark line is under every document's credit, but not inside make.py, the SVG comments or the PNG copyright fields. Nothing was changed there from here. If it is wanted in those files, it is a three-line change to make.py for the guide's chat.
- CLAUDE.md names the Claude project "MS General and Portfolio".

## Open questions
- None. The entry is updated when the guide records its test results (on the roadmap, under "When a project changes").

Credit: Malcolm Syme · mcsyme11@gmail.com

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
