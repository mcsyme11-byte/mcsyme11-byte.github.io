<p align="center"><img src="assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Changelog

Every change to this repository, newest first. Changes made before Dec 20, 2026 are in the Git history; what shipped for visitors is in the `news` list in `data/projects.js`.

## Dec 22, 2026: Airport Scenery's website and first release

- **Airport Scenery entry updated** from the hand-off of Dec 22, 2026 (saved in `docs/handoffs/`) and that project's CHANGELOG: links to the public website (Airport-Scenery-Releases) and to the Airport Scenery Manager 0.1.0 release; the status reads Manager 0.1.0 released on Dec 22, 2026, Springbank (CYBW) in development with its layout in review, no airport released. The project's main repository stays private and is not linked.
- **News:** "Airport Scenery Manager 0.1.0: a Windows app that installs, updates and removes the airports". The workbench line now says Springbank is in development.
- A project page with more than one link now leaves space between them (`.band-more .xp-link + .xp-link` in `assets/style.css`), so "Website" and "Manager 0.1.0" read as two links.
- Generated pages rebuilt (`dev/build_pages.py`, `dev/build_cases.py`); cache tag raised to `?v=20261222a`.

## Dec 21, 2026: the Settings Recovery Guide's entry follows its Dec 21 test; brand files recopied

- **Entry updated** from that repository's CHANGELOG (its commit 1da53fd): on Dec 21, 2026, on a fresh start, lowering the render scaling brought graphics memory from over budget to under budget and shortened the main-thread time, which is still the limit. The entry still says the check is not finished: small stutters remain, no setup is saved as confirmed good, and 23 values are still marked unconfirmed there. Hardware, aircraft, airport and every figure are left out, as before. The line on how tests are measured now covers the simulator's own readings.
- **Brand files recopied** from that repository's `brand/` at its commit af214e9 (the patch, both small marks, eight PNGs), each checked with `cmp`. Only the credit comments and the PNG copyright fields changed there (the trademark line); every PNG is identical pixel for pixel to the earlier copy.
- The two hand-offs received on Dec 21, 2026 were saved in `docs/handoffs/`; the return in the commit after this change.
- Cache tag raised to `?v=20261221a`.

## Dec 20, 2026: the Settings Recovery Guide's entry; its staged patch files removed

- **New entry:** the MSFS 2024 Settings Recovery Guide, a very small entry (decided Dec 20, 2026). Its six lines on the steps and tests come only from that repository's README, CHANGELOG and settings files, and the last one says what is not finished. The site now lists 20 projects, 17 of them built; a news line was added.
- **Its patch on the site:** the patch, both small marks and eight PNGs in `brand/patches/`, copied unchanged from that repository's `brand/` (its commit 349a656) and checked with `cmp`, plus two thumbnails made from its 1024 px PNG. Its patch is in every footer (13 patches), and the Mission patches page says twelve projects use their patch as their official logo.
- **Staged copy removed:** `brand/patches/settings-guide/` is gone. That repository adopted the files on Dec 20, 2026, so its `brand/` is the master copy.
- **Decisions recorded** (Dec 20, 2026): the ring keeps the short text, and the trademark line is "The Settings Recovery Guide patch is a trademark of Malcolm Syme." Both are already in that repository. The three rows they close are off `docs/ROADMAP.md`.
- `CLAUDE.md`: the rule for the guide's entry, the count of official logos, and the Claude project's current name.
- The two hand-offs received were saved in `docs/handoffs/`; the return was saved in the commit after this change, because it names its commit.
- Cache tag raised to `?v=20261220d`.

## Dec 20, 2026: the Settings Recovery Guide patch, documents kept off the site, three paper ideas

- **MSFS 2024 Settings Recovery Guide patch:** the developer chose option B of three mock-ups on Dec 20, 2026. The final files (drawing script, patch, two small marks and ten PNGs) are staged in `brand/patches/settings-guide/` for that repository to adopt. Nothing on the site uses them.
- **Repository documents off the website:** new `_config.yml`. GitHub Pages no longer publishes `CLAUDE.md`, `README.md`, `CHANGELOG.md`, `LICENSE.md`, `docs/` and the two folder READMEs as pages. The wording check refuses a Markdown document the list does not cover.
- **Idea Lab:** three paper ideas added to the December list (space weather and aviation, density altitude, GPS jamming), as ideas. The list is now fourteen, and the site says forty-four ideas in all (`data/projects.js`, `dev/build_pages.py`, `dev/shared.py`, `index.html`).
- **Decisions recorded** in `docs/PROJECT-NOTES.md`: the home page's "a drone company of my own" line stays, and the saved hand-off of Dec 19 stays as written. `docs/ROADMAP.md` loses the three items these changes close.
- `CLAUDE.md`: the Claude project's new name, and the rule for `_config.yml`.
- Cache tag raised to `?v=20261220c`.
- The return hand-off and the hand-off to the Settings Recovery Guide's chat were saved in `docs/handoffs/` in the commit after this change, because they name its commit.

## Dec 20, 2026: the NEDAP Ground Station section, the Receipt Capture logo and the project documents

- **NEDAP Ground Station:** built from the mock-up the developer approved on Dec 20, 2026. The station has a section of its own in the NEDAP entry (patch, headline, status, four steps and its two links), a line on NEDAP's cards, its own patch and name on its workbench row, and its patch in every footer (12 patches). It left the "What's inside" list, which the section replaces (11 parts). Its status is unchanged: not built yet. `assets/app.js`, `assets/extras.js`, `assets/style.css`, `data/projects.js`, `dev/shared.py`.
- **RAM ENVIRO Receipt Capture:** its logo is its own app icon (decided Dec 20, 2026), copied unchanged to `brand/patches/receipt-capture-icon-1024.png` with a 232 px thumbnail. It replaces the plain placeholder and keeps its rounded-square shape. It is not a patch, so `appIcon: true` keeps it out of the patch gallery, the patch wall and the footer's patches.
- **New documents:** `docs/ROADMAP.md` (every open to-do), `docs/PROJECT-NOTES.md` (dated decisions, how the site is built and checked, declined ideas) and `docs/handoffs/` (the hand-offs of Dec 19 and Dec 20, 2026 and their returns, word for word). `CLAUDE.md` lists them under "Start every new chat here" and says when each is updated; `README.md` lists them.
- **Wording check:** the hand-offs are now checked for privacy and branding; the wording rules skip them, because they are kept as written.
- Cache tag raised to `?v=20261220b`.
- The return hand-off for this change was saved in `docs/handoffs/` in the commit after it, because it names that commit.

## Dec 20, 2026: adopted the CMGitR baseline

Decided Dec 20, 2026: CMGitR is the baseline for every project. Its safety, privacy, confidentiality and accuracy rules are the minimum; this repository's own rules win on everything else. The site's pages, text and look are unchanged.

- `CLAUDE.md`: a "Start every new chat here" section that names the CMGitR baseline, the commit check and the files to read first; a rule that every change gets a line in this file; the rules for the wording and privacy check and for branding on every file; CMGitR added to the private repositories that are never linked. First-name references were reworded to "the developer"; no rule changed its meaning.
- `README.md`, `CLAUDE.md`, `brand/patches/README.md` and `assets/doc/README.md`: the portfolio emblem on the first line and the credit line on the last. In `brand/patches/README.md` a credit line that sat in the middle of the document was removed.
- `README.md`: the credit wording decided Dec 8, 2026 ("the code is written with Claude, an AI coding assistant") stated once, and the new files listed.
- The seven `dev/*.py` scripts and `data/activity.js`: the credit comment at the top, in the format `assets/*.js` use. `dev/build_activity.py` writes the same comment when it rebuilds `data/activity.js`.
- New `CHANGELOG.md` (this file) and `LICENSE.md` (all rights reserved).
- New wording and privacy check: `dev/check_wording.py`, `.githooks/pre-commit`, `dev/setup-workspace.sh`, `dev/read-rules.sh` and `.github/workflows/checks.yml`, adapted from the CMGitR checks module. It checks documents and code only. The site's visitor text (`data/`, the page folders, `index.html` and `404.html`) is left out of the wording rules, because it is written in the first person by this repository's rule, and stays under the privacy rules.
- Cache tag raised to `?v=20261220a`.

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
