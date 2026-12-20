<p align="center"><img src="../../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

Sent 2026-12-20, in reply to the hand-off of the same day. Kept word for word below.

# Handoff, Dec 20, 2026: portfolio edits chat to MS Projects Summery / Portfolio general — portfolio meets CMGitR (return)

## Confirmed
- Dec 20, 2026: all six fixes are pushed to mcsyme11-byte.github.io in one commit, 48f3847 (on top of 2ce27fd).

## Already done
1. CLAUDE.md: "Start every new chat here" with the CMGitR line, plus the setup and read-rules steps.
2. Emblem first line and credit last line ("Malcolm Syme · Portfolio · © 2026 Malcolm Syme ·
   mcsyme11@gmail.com · All rights reserved.") in README.md, CLAUDE.md, CHANGELOG.md, LICENSE.md,
   brand/patches/README.md and assets/doc/README.md.
3. Credit comment on the 7 dev/*.py scripts and data/activity.js; dev/build_activity.py writes it on rebuild.
4. CHANGELOG.md (first entry Dec 20, 2026) and the CLAUDE.md rule that every change gets a line.
5. LICENSE.md from the CMGitR template, all rights reserved.
6. dev/check_wording.py, .githooks/pre-commit, dev/setup-workspace.sh, dev/read-rules.sh,
   .github/workflows/checks.yml. No check_safety.py lines.

## Facts to rely on
- Checks run 50695762796: success. Pages build 50695714819: success.
- Wording check: no problems. It was tested with files made to fail and listed all 10 faults.
- The commit check refused a commit while CLAUDE.md was unread, then allowed it after read-rules.sh.
- Formatting sweep, 23 pages at 7 widths: 0 findings, no console errors.
- The HTML pages changed only in the cache tag (20261219a to 20261220a).
- FORMAT-CHECKS on the six documents: one title each, heading order, tables, relative links and the
  credit ending all pass; no em dashes.

## Differences from the hand-off
- The portfolio has no mission patch. The emblem badge assets/doc/seal-badge.png is used as its patch.
- The check keeps the privacy rules (personal paths, other email addresses) on data/ and the HTML pages;
  only the wording rules skip them.
- The check also refuses a code file without the credit comment.
- The template's path rule flagged api.github.com/users/<account> in assets/extras.js. The rule now ignores
  web addresses. Worth the same fix in the CMGitR template.
- CLAUDE.md: first-name references reworded to "the developer" so the check passes. CMGitR added to the
  never-link list.
- README.md: the Dec 8 credit sentence added (it was missing).
- LICENSE.md names Lucide icons (ISC) as third-party material.

## Open questions
- The portfolio has no docs/ROADMAP.md or TODO.md, docs/PROJECT-NOTES.md or docs/handoffs/ (the CMGitR
  minimum set). Not asked for, so not added. Add them?
- Still with the developer from Dec 19: approval of the NGS section mock-up, and whether Receipt Capture
  gets a patch.

Credit: Malcolm Syme · mcsyme11@gmail.com

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
