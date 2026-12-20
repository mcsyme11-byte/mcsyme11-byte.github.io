<p align="center"><img src="assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Changelog

Every change to this repository, newest first. Changes made before Dec 20, 2026 are in the Git history; what shipped for visitors is in the `news` list in `data/projects.js`.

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
