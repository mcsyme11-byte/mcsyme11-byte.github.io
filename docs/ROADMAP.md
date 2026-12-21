<p align="center"><img src="../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Roadmap

Every open to-do for the portfolio. An item is removed in the same change that finishes it, and that change gets a line in `CHANGELOG.md`. Decisions are recorded in `docs/PROJECT-NOTES.md`.

## Waiting for the developer

| Item | Since | What is needed |
|---|---|---|
| References and quotes from other people | Nov 18, 2026 | On hold until the developer has some to show |

## When a project changes

These follow the projects, so they have no date of their own.

- **NEDAP Ground Station:** move the steps in its section (`spotlight.steps` in `data/projects.js`) as the station is built: bench build, then first pictures from space. Link NEDAP's `ground-station/` web page only once it is live.
- **MSFS 2024 Settings Recovery Guide:** the entry states only what that repository records. It covers that repository's record up to the test of Dec 21, 2026 (render scaling). Update it when a setup is saved as confirmed good, when the remaining stutter is dealt with, and when the planned tests in its to-do list are flown.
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
