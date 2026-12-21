<p align="center"><img src="../../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

Sent 2026-12-20. Done 2026-12-20 by the guide's chat: the files were adopted there (its commit 22b2b56), and the staged folder here was then removed. Kept word for word below.

# Handoff, Dec 20, 2026: Portfolio edits chat to MSFS 2024 Settings Recovery Guide — mission patch ready

## Confirmed
- Decided Dec 20, 2026 by the developer: the guide keeps its mission patch. This overrides the cancellation recorded in the guide's repository the same day (commit 7f9b704: "no mission patch" in CHANGELOG.md, CLAUDE.md and README.md).
- Dec 20, 2026: the developer chose option B of three mock-ups: three settings sliders under a restore arrow.

## What is needed (in MSFS2024-Settings-Recovery-Guide)
1. Copy the files into brand/, unchanged, from the public portfolio repository mcsyme11-byte/mcsyme11-byte.github.io, commit 4c22545, folder brand/patches/settings-guide/: make.py, patch/, mark/ and export/. Check each copy against the clone with cmp.
2. Put the patch on the first line of every document in place of the placeholder: brand/export/settings-guide-patch-128.png shown at 72 px. The wording check's string "settings-guide-patch-" already matches. Then remove brand/settings-guide-patch-placeholder.svg.
3. Take back the "no mission patch" wording in CLAUDE.md and README.md, and add a dated CHANGELOG entry.
4. Write brand/README.md with the size rules below. brand/ is the master copy from then on: the logo is changed only in make.py, and a change is sent to the portfolio edits chat as a short handoff.
5. Send a return handoff to the portfolio edits chat when the files are in. The staged folder is then removed from the portfolio.

## Facts to rely on
- Size rules: 64 px and up, the full patch (patch/settings-guide-patch.svg; PNGs at 64, 128, 256, 512 and 1024 px). 32 to 63 px, the simplified mark, with no text, the arrow and two sliders (PNGs at 32 and 48 px). Under 32 px, the tiny mark, a thick ring and two solid sliders (PNGs at 16, 20 and 24 px).
- The patch: brass rim, dashed stitching, "SETTINGS RECOVERY GUIDE" around the top, the year 2026 between two stars, a green inner ring for a current project. The centre is original line art. The ring text is outlines made from Gelasio (SIL Open Font License), so no font is needed to show it.
- make.py needs python3 with fontTools, Pillow and cairosvg, and Gelasio: python3 brand/make.py <path to the .ttf>.
- Every SVG and make.py carry the credit comment; every PNG carries the copyright in its metadata.
- The guide is not listed on the portfolio site. Whether it gets an entry is the developer's decision.

## Open questions (for the developer)
- Ring text: the short form was used, which the request allowed. The long form adds "MSFS 2024".
- The trademark line. "MSFS" is Microsoft's name, so do not add "MSFS 2024 Settings Recovery Guide and the MSFS 2024 Settings Recovery Guide patch are trademarks of Malcolm Syme" until the developer has decided its wording. Suggested: "The Settings Recovery Guide patch is a trademark of Malcolm Syme." This is not legal advice.

## Done when
- The files are in brand/, the placeholder is replaced and removed, the repository's checks pass, and the return handoff is sent.

Credit: Malcolm Syme · mcsyme11@gmail.com

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
