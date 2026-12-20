<p align="center"><img src="../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Roadmap

Every open to-do for the portfolio. An item is removed in the same change that finishes it, and that change gets a line in `CHANGELOG.md`. Decisions are recorded in `docs/PROJECT-NOTES.md`.

## Waiting for the developer

| Item | Since | What is needed |
|---|---|---|
| Mission patch for the MSFS 2024 Settings Recovery Guide | Dec 20, 2026 | Mock-ups were sent on Dec 20, 2026. After one is approved: the final files (master SVG, PNGs from 16 to 1024 px, the small versions and the drawing script) and a hand-off to that repository, whose `brand/` becomes the master copy. Hand-off: `docs/handoffs/2026-12-20 - MSFS 2024 Settings Recovery Guide - Portfolio - mission patch.md` |
| Whether the MSFS 2024 Settings Recovery Guide gets an entry on the site | Dec 20, 2026 | A decision. The repository is public; it is not listed on the site |
| The home page's opening line says "a drone company of my own" | Dec 7, 2026 | A decision: keep it, or change it to "a company of my own", since Syme Skyworks also offers IT support and snow shoveling |
| Three paper ideas for the Idea Lab: space weather and aviation, density altitude, GPS jamming | Dec 7, 2026 | A decision on adding them. The Idea Lab's counts on the site change with them |
| Repository documents are published as pages | Dec 20, 2026 | A decision. GitHub Pages turns every Markdown document here into a page (checked Dec 20, 2026: `CLAUDE.html` opens on the site), so these documents can be opened on the site by address although nothing links to them. They can be kept out of the published site with a Pages setting file |
| References and quotes from other people | Nov 18, 2026 | On hold until the developer has some to show |

## When a project changes

These follow the projects, so they have no date of their own.

- **NEDAP Ground Station:** move the steps in its section (`spotlight.steps` in `data/projects.js`) as the station is built: bench build, then first pictures from space. Link NEDAP's `ground-station/` web page only once it is live.
- **Preflight:** add a download link when its installer exists (its Phase 5), and change the "Beta testing" badge when it is released.
- **Syme Skyworks photos:** pictures only for now (decided Nov 18, 2026); captions with more detail wait for the developer.
- **Project Alpha:** shown as the first revision, with the launch plan in the works (decided Nov 18, 2026); update the page as the Project-Alpha repository moves.

## Every time the site is updated

1. Pull, then read `CLAUDE.md` again with `sh dev/read-rules.sh`.
2. Read each project's README, CHANGELOG and roadmap before writing about it, and its `brand/` folder for a changed logo.
3. Re-count every number that is stated on the site against `data/projects.js`.
4. Run the checks in `docs/PROJECT-NOTES.md` ("How it is checked") before pushing, and confirm the Checks run and the Pages build afterwards.

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
