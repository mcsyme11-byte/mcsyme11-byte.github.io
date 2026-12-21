<p align="center"><img src="../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Roadmap

Every open to-do for the portfolio. An item is removed in the same change that finishes it, and that change gets a line in `CHANGELOG.md`. Decisions are recorded in `docs/PROJECT-NOTES.md`.

## Waiting for the developer

| Item | Since | What is needed |
|---|---|---|
| The MSFS 2024 Settings Recovery Guide patch: adoption | Dec 20, 2026 | The developer chose option B (sliders under a restore arrow) on Dec 20, 2026. The final files are staged in `brand/patches/settings-guide/` and were handed to that repository's chat. When it has copied them into its own `brand/` (its master copy), the staged folder here is removed and the patch is listed in `brand/patches/README.md` |
| The patch's ring text | Dec 20, 2026 | To confirm. The short form "SETTINGS RECOVERY GUIDE" was used, which the request allowed; the long form adds "MSFS 2024", which is Microsoft's product name |
| The trademark line for that patch | Dec 20, 2026 | A decision on its wording before it is added anywhere. Suggested: "The Settings Recovery Guide patch is a trademark of Malcolm Syme", leaving "MSFS 2024" out of the claim. This is not legal advice |
| Whether the MSFS 2024 Settings Recovery Guide gets an entry on the site | Dec 20, 2026 | A decision. The repository is public; it is not listed on the site |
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
