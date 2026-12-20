<p align="center"><img src="../../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

Received 2026-12-20. Done 2026-12-20: all six fixes (commit 48f3847). Kept word for word below.

# Handoff, Dec 20, 2026: MS Projects Summery / Portfolio general to portfolio edits chat — portfolio meets CMGitR

## Confirmed
- Decided Dec 20, 2026: CMGitR (mcsyme11-byte/CMGitR, private) is the baseline for every project. Its safety, privacy, confidentiality and accuracy rules are the minimum; the portfolio's own rules win on everything else.
- Dec 20, 2026: the developer gave the go-ahead for the fixes below.

## What is needed (in mcsyme11-byte.github.io; pull first, it is at 2ce27fd)
1. CLAUDE.md: add a "Start every new chat here" section at the top with this line:
   Also read the CMGitR baseline (mcsyme11-byte/CMGitR): README road plan, CORE-RULES.md, NO-AI-SLOP.md. This repository's own rules win, except that CMGitR's safety, privacy, confidentiality and accuracy rules are the minimum.
2. README.md and CLAUDE.md: the portfolio's own patch as the first line, and the credit line as the last line: "Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com" (keep "All rights reserved.").
3. Credit comment at the top of the 7 dev/*.py scripts (line 2 where line 1 is the #! line) and of data/activity.js, in the format assets/*.js already use.
4. New CHANGELOG.md: dated entries in neutral documentation style. The first entry is "Dec 20, 2026: adopted the CMGitR baseline" plus these fixes. Add a CLAUDE.md rule that every change gets a CHANGELOG line (the visitor-facing `news` in data/projects.js stays as it is).
5. New LICENSE.md from CMGitR modules/licence/LICENSE-template.md (all rights reserved, which matches the README).
6. Add the wording and privacy check from CMGitR modules/checks/ (template copied from Preflight b9fcc8f): dev/check_wording.py, .githooks/pre-commit, dev/setup-workspace.sh, dev/read-rules.sh, .github/workflows/checks.yml. Set its branding strings to the portfolio's patch and credit line, and drop the check_safety.py lines. It checks repository documents and code only: the site's visitor text is in the developer's own voice (first person) by the portfolio's rule, so exclude data/, the page folders and index.html, or the check will flag them.

## Facts to rely on
- Checked Dec 20, 2026: no links to private repos, no slop words from CMGitR NO-AI-SLOP.md and no em dashes in data/projects.js, dev/pages_extra.py or case/*.html, and the Dec 8 credit wording is in CLAUDE.md. The phone number on the site is allowed by the portfolio's own rules (CMGitR CORE-RULES section 2 permits that).
- The CMGitR patch exists on CMGitR branch brand-patch. CMGitR is private: do not add it or its patch to the site unless the developer decides to.

## Open questions
- None.

## Done when
- All 6 are pushed, CMGitR FORMAT-CHECKS.md passes for every changed file (re-checked after each fix), the new Checks run on GitHub passes and the site still builds. Send back a short return handoff with the commits.

Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
