#!/usr/bin/env python3
# Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com
#
# The wording and privacy check. Checks the repository against CLAUDE.md's writing and privacy rules:
#   wording   neutral project documentation ("the developer", never a first name on its own) and no chat narrating
#             its own work, in documents and code;
#   privacy   no personal file paths and no email address other than the developer credit, in every text file;
#   branding  every Markdown document starts with the portfolio emblem and ends with the credit line, and every
#             script, style sheet and data file carries the credit comment at its top;
#   site      every Markdown document is on the exclude list of _config.yml, so GitHub Pages does not publish the
#             repository's own documents as pages of the website.
# Run by the commit check (.githooks/pre-commit), by GitHub after every push (.github/workflows/checks.yml) and by
# hand:   python3 dev/check_wording.py   (exit 1 lists every problem).
#
# The site's visitor text is left out of the wording rules on purpose: by CLAUDE.md's rule it is written in the
# developer's own voice, in the first person, for visitors. That is every .html page (index.html, 404.html, the page
# folders, case/) and data/ (the text the pages are filled from). The privacy rules still apply to it.
# The hand-offs in docs/handoffs/ are kept word for word as written, so the wording rules skip them too; the privacy
# and branding rules still apply to them, because this repository is public.
# Adapted from the CMGitR checks module (a copy of Preflight's check).
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT = ('.md', '.txt', '.py', '.js', '.html', '.yml', '.sh', '.json', '.css', '.xml', '.svg')
SKIP_DIRS = ('node_modules/', '.git/')
SKIP_FILES = {'dev/check_wording.py'}
EMAILS_OK = {'mcsyme11@gmail.com', 'noreply@anthropic.com', '41898282+github-actions[bot]@users.noreply.github.com'}

EMBLEM = 'seal-badge.png'                                    # on the first line of every document
CREDIT = 'Malcolm Syme · Portfolio · © 2026 Malcolm Syme'    # in the last line of every document
CODE_CREDIT = '© 2026 Malcolm Syme · mcsyme11@gmail.com'     # in the first lines of every code file
CODE = ('.py', '.js', '.css', '.sh', '.yml')


def kept_as_written(f):
    return f.endswith('.html') or f.startswith(('data/', 'docs/handoffs/'))


WORDING = [
    # a first name on its own (the credit "Malcolm Syme" is fine everywhere)
    ('first name', re.compile(r'\bMalcolm\b(?!\s+Syme)'), None),
    # a chat narrating its work in a document ("Claude copies", "Claude will")
    ('chat narration', re.compile(r'\bClaude\s+(copies|copied|runs|ran|installs|installed|will|wrote|writes|did|does|checks|checked|built|builds|made|makes|moved|fixed|added|asks|asked|reads|read|says|said|thinks|tried)\b'), {'CLAUDE.md'}),
]
PRIVACY = [
    # a real Windows or Mac user folder (generic ones such as %LOCALAPPDATA% or C:\Users\Pilot are fine). A web
    # address such as api.github.com/users/<account> is not a folder: the path must not follow a letter, digit or dot.
    ('personal path', re.compile(r'(?i)[A-Z]:\\+Users\\+(?!public\b|default\b|pilot\b|<|%|\.\.\.)[A-Za-z0-9._-]+|(?<![\w.])/Users/(?!pilot\b|<|\$)[A-Za-z0-9._-]+'), None),
]
EMAIL = re.compile(r'[A-Za-z0-9._%+\-\[\]]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')


def files():
    if '--files' in sys.argv:
        out = sys.argv[sys.argv.index('--files') + 1:]
    else:
        out = subprocess.run(['git', 'ls-files'], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split('\n')
    for f in out:
        if f and (f.endswith(TEXT) or f.startswith('.githooks/')) and not f.startswith(SKIP_DIRS) and f not in SKIP_FILES:
            yield f


def off_site():
    """The paths _config.yml keeps off the published website: the entries of its exclude list."""
    try:
        lines = open(os.path.join(ROOT, '_config.yml'), encoding='utf-8').read().split('\n')
    except OSError:
        return []
    out, inside = [], False
    for line in lines:
        if line.startswith('exclude:'):
            inside = True
        elif inside and line.strip().startswith('- '):
            out.append(line.strip()[2:].strip().strip('"\'').rstrip('/'))
        elif inside and line.strip() and not line.startswith((' ', '#')):
            inside = False
    return out


OFF_SITE = off_site()


def branding(f, text):
    out = []
    if f.endswith('.md'):
        if not any(f == e or f.startswith(e + '/') for e in OFF_SITE):
            out.append('%s  document that GitHub Pages would publish as a page (add it, or its folder, to exclude in _config.yml)' % f)
        if EMBLEM not in text.split('\n', 1)[0]:
            out.append('%s:1  document without the emblem at the top (copy the first line of any other document)' % f)
        if CREDIT not in text.rstrip().split('\n')[-1]:
            out.append('%s  document without the credit line at the end (copy the last line of any other document)' % f)
    elif f.endswith(CODE) or f.startswith('.githooks/'):
        if CODE_CREDIT not in '\n'.join(text.split('\n')[:3]):
            out.append('%s:1  code file without the credit comment at the top (copy it from any other code file)' % f)
    return out


def main():
    problems = []
    for f in files():
        try:
            text = open(os.path.join(ROOT, f), encoding='utf-8', errors='replace').read()
        except (OSError, IsADirectoryError):
            continue
        problems += branding(f, text)
        rules = PRIVACY if kept_as_written(f) else WORDING + PRIVACY
        for n, line in enumerate(text.split('\n'), 1):
            for name, rx, allowed in rules:
                if allowed and f in allowed:
                    continue
                if rx.search(line):
                    problems.append('%s:%d  %s  "%s"' % (f, n, name, line.strip()[:140]))
            for m in EMAIL.findall(line):
                if m.lower() not in EMAILS_OK and not m.lower().endswith('@example.com'):
                    problems.append('%s:%d  email address  "%s"' % (f, n, m))
    if problems:
        print('Wording check: %d problem%s (CLAUDE.md, "The wording and privacy check" and "Branding on every file"):' % (len(problems), '' if len(problems) == 1 else 's'))
        print('\n'.join(problems))
        return 1
    print('Wording check: no problems.')
    return 0


sys.exit(main())
