<p align="center"><img src="../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Project notes

Decisions, how the site is built and checked, and declined ideas. The standing rules are in `CLAUDE.md`; open to-dos are in `docs/ROADMAP.md`; each change is in `CHANGELOG.md`.

## Decisions

Newest first. Each is the developer's decision unless it says otherwise.

| Date | Decision |
|---|---|
| Dec 20, 2026 | The MSFS 2024 Settings Recovery Guide gets a very small entry on the site. It outlines the steps taken to make sure the settings work and the tests done, taken only from what that repository records |
| Dec 20, 2026 | The trademark line for that patch is "The Settings Recovery Guide patch is a trademark of Malcolm Syme." "MSFS 2024" stays out of the claim, because it is Microsoft's name |
| Dec 20, 2026 | The patch's ring keeps the short text "SETTINGS RECOVERY GUIDE" |
| Dec 20, 2026 | The guide's own `brand/` is the master copy of its patch (adopted there on Dec 20, 2026). The copy staged here was removed, and the site keeps its own copies of the master files, as for Preflight |
| Dec 20, 2026 | The MSFS 2024 Settings Recovery Guide keeps its mission patch (this overrides the cancellation recorded in that repository the same day). The developer chose option B of three mock-ups: three settings sliders under a restore arrow. The final files are drawn here and handed to that repository, whose `brand/` becomes the master copy |
| Dec 20, 2026 | The repository's own Markdown documents are kept off the published website with the Pages setting file `_config.yml`. Before this, GitHub Pages published each one as a page that could be opened by address |
| Dec 20, 2026 | The saved hand-off of Dec 19, 2026 that names the private-network product stays as written |
| Dec 20, 2026 | The home page's opening line keeps "a drone company of my own" |
| Dec 20, 2026 | Three paper ideas join the Idea Lab as ideas, not papers in progress: space weather and aviation, density altitude, GPS jamming. The lab's second list is now fourteen ideas, and the site says forty-four ideas in all |
| Dec 20, 2026 | RAM ENVIRO Receipt Capture's logo is its own app icon, not a mission patch. It is copied unchanged from that repository (`receiver/web/shared/icon-1024.png`) to `brand/patches/receipt-capture-icon-1024.png`, with a 232 px thumbnail, and keeps its rounded-square shape. It is not a patch, so it stays out of the patch gallery, the patch wall and the footer's patches |
| Dec 20, 2026 | The NEDAP Ground Station section was approved from the mock-up of Dec 19, 2026 and built: a section of its own inside the NEDAP entry, a line on NEDAP's cards, its own patch and name on its workbench row, and its patch in every footer |
| Dec 20, 2026 | The CMGitR minimum set of documents is added: this file, `docs/ROADMAP.md` and `docs/handoffs/` |
| Dec 20, 2026 | CMGitR is the baseline for every project. Its safety, privacy, confidentiality and accuracy rules are the minimum; this repository's own rules win on everything else. CMGitR is private: neither it nor its patch is added to the site unless the developer decides to |
| Dec 19, 2026 | Preflight is shown now, marked "Beta testing", with no download link until its installer exists |
| Dec 19, 2026 | The NEDAP Ground Station stays inside the NEDAP entry but is made prominent wherever NEDAP appears |
| Dec 19, 2026 | RAM ENVIRO Receipt Capture is shown as a business tool, described by its workflow and code only. The company, Ram Environmental Consulting, may be named. Nothing confidential is published |
| Dec 19, 2026 | Site changes are made by the portfolio edits chat. The general chat of the same Claude project sends it hand-offs |
| Dec 8, 2026 | Credit wording: the developer is credited with the idea, design, direction and testing. AI assistance is stated once, where the project is credited: "the code is written with Claude, an AI coding assistant" |
| Dec 2, 2026 | Studies is an index of papers in order of number, one row per paper, with a page for each paper |
| Nov 29, 2026 | The 3D prints page fills itself in from the 3D-Printing-Files repository's published list |
| Nov 18, 2026 | The footer is identical and complete on every page, and a "Keep exploring" list of pages replaced the Previous / Next bar |
| Nov 18, 2026 | Every word on the site is written for visitors, in the developer's voice. Notes about an update and working rules never appear on the site |
| Nov 18, 2026 | Approved additions: Syme Skyworks photos (pictures only for now), the flight log, lessons learned, the Studies page, case studies, the page for admissions, sample explainers and the build-activity chart |
| Nov 18, 2026 | Project Alpha is shown as the first revision, with the launch plan described as in the works |
| Nov 17, 2026 | Each project's logo is taken from that project's own repository (`brand/`), which is its master copy |
| Nov 17, 2026 | Approved features: the live strip, the Latest feed, the time-of-day sky, the Journey as a flight route, mission patches, the squawk codes and the case studies |
| Nov 16, 2026 | The portfolio is a public site on GitHub Pages, in the navy, brass and cream look of the developer's other projects, kept modern. The phone number is shown at the developer's request |

## How the site is built

- Plain HTML, CSS and JavaScript on GitHub Pages, published from `main`. GitHub Pages copies the pages as they are; `_config.yml` only lists the repository documents it leaves out.
- All content is in `data/projects.js`. `assets/app.js`, `assets/extras.js`, `assets/pages.js`, `assets/media.js` and `assets/patches.js` draw the pages from it.
- The extra pages and the shared footer are generated: `python3 dev/build_pages.py` (text there and in `dev/pages_extra.py`, footer in `dev/shared.py`) and `python3 dev/build_cases.py`. The generated HTML is never edited by hand.
- Share cards come from `python3 dev/build_og.py`. It redraws every card with small rendering differences, so only the card that was meant to change is committed.
- `data/activity.js` comes from `dev/build_activity.py`, run over clones of every repository with full history. Only counts and dates are written.
- Four parts fill themselves in from files other repositories publish on the same domain: the last flight and flight log, the next close asteroid, Flight Deck Suite release versions, the 3D prints and the papers. `README.md` lists the files.
- After every change the `?v=` tag is raised in every page, in `dev/build_pages.py` and in `dev/build_cases.py` with one search-and-replace, and the pages are rebuilt.

## How it is checked

Before every push:

1. `python3 dev/check_wording.py`: wording, privacy and branding of documents and code. The commit check runs it on the files being committed.
2. Syntax: `node --check` on each changed script, and a run of both page generators.
3. A formatting sweep of every page at 390, 600, 820, 1024, 1100, 1200 and 1440 px for sideways overflow, text cut off or running off screen, broken images and console errors. The changed parts are also looked at in screenshots.
4. A read of every new line of site text: it speaks to a visitor, states only what the project's own repository shows, links no private repository, and every count matches its list.
5. The one-page CV (`experience/?cv=1`) still prints on one page.

After every push: the Checks run and the Pages build on GitHub both pass. After a change to `_config.yml`: a repository document's address (for example `CLAUDE.html`) does not open on the site, and every real page still does. A fetch tool can return a stored copy of an address it has read before, so an address is checked in a form not read before (`/CLAUDE` for `CLAUDE.html`, `/index.html` for the home page) or in a browser.

Two requests fail in a local preview and are expected there: the flight data file, which lives in another repository, and GitHub's public API when its request limit is reached. Both parts hide themselves when their request fails.

## Declined ideas

Not to be proposed again.

| Date | Idea | Reason |
|---|---|---|
| Nov 17, 2026 | A landing mini-game | It could not be made realistic |
| Dec 20, 2026 | Changing the home page's "a drone company of my own" to "a company of my own" | The line stays as it is |
| Nov 18, 2026 | A Previous / Next bar at the foot of each page | Replaced by the "Keep exploring" list |

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
