#!/bin/sh
# Malcolm Syme · Portfolio · workspace setup · © 2026 Malcolm Syme · mcsyme11@gmail.com
# Run once in every new clone:   sh dev/setup-workspace.sh
# Switches on the commit check: no commit while CLAUDE.md has changed since it was last read (sh dev/read-rules.sh),
# and none that breaks the writing, privacy or branding rules (dev/check_wording.py). It installs nothing.
set -e
R=$(cd "$(dirname "$0")/.." && pwd)
git -C "$R" config core.hooksPath .githooks && echo "commit check on (.githooks); read the rules: sh dev/read-rules.sh"
command -v python3 >/dev/null || echo "missing: python3 (the check and the page generators need it)"
echo "Ready. Check: python3 dev/check_wording.py"
