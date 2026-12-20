<p align="center"><img src="../../assets/doc/seal-badge.png" width="96" height="96" alt="Malcolm Syme portfolio emblem"></p>

# Hand-off, Dec 19, 2026: MS Projects Summery / Portfolio general to portfolio edits chat: Preflight, Receipt Capture, NGS and a refresh

Received 2026-12-19. Done 2026-12-19: every item except the NGS section's layout, which was sent as a mock-up (commit 2ce27fd). Done 2026-12-20: the NGS section, built from the approved mock-up. Kept word for word below.

```
Handoff to the portfolio edits chat (Dec 19, 2026)
From: MS Projects Summery / Portfolio (advisor chat)

Pull first. Before writing any site text, read each repo's README, CHANGELOG and TODO/ROADMAP. The status lines
below were true on Dec 19, 2026. Portfolio is at 5b234dc (Dec 18).

DECISIONS (by the developer, Dec 19, 2026)
 - RAM ENVIRO Receipt Capture: goes on the portfolio as a business tool, described by what it does and the code
   behind it. The company using it may be named: Ram Environmental Consulting. Nothing confidential.
 - NGS: stays inside the NEDAP entry, but is made prominent everywhere NEDAP appears. It should draw attention.
 - Preflight: goes on now, marked as in beta testing.

1. NEW PROJECTS
 a) Preflight (private repo, mcsyme11-byte/Preflight)
    - What it is: a small Windows tray app that opens the developer's chosen apps after sign-in or wake from sleep,
      one after another, minimized, skipping any already open. Never runs as administrator, never closes or changes
      another program, uses no network.
    - Status to show: "Beta testing". Phase 3 (the tray app) is built (version 0.3.4, Dec 18, 2026), and its first
      watched run on the PC is under way. There is no download yet (the installer is Phase 5), so don't add a
      download link.
    - Entry: status current, category Software, started Dec 2026, link to its Project Record
      (docs/Preflight - Project Record.pdf). Skills from its README (C#/.NET, Windows tray app, safety rules,
      automated Windows builds). Check each against the repo before listing it.
    - Patch: adopted Dec 18. The master copy is Preflight's brand/; use its brand/export PNGs and never redraw them.
      The site's own copies stay.
    - News item: "Preflight: a new project, a Windows startup launcher, now in beta testing" (Dec 2026).

 b) RAM ENVIRO Receipt Capture (private repo, mcsyme11-byte/RAM-ENVIRO-Receipt-Capture)
    - What it is: a business tool, built for and used by Ram Environmental Consulting. Receipts are photographed in
      an iPhone web app that sends them over a private network (Tailscale) to a small Windows program, which files
      them. A set of written rules (docs/RULES.md, docs/WORKFLOW.md) then guides the review and matching of each
      receipt to the company's QuickBooks Online records, after approval.
    - Describe only the workflow and the code (the phone web app, the Windows receiver, the rule-based processing
      and the QuickBooks import). Leave out anything confidential: no receipts, amounts, vendors, clients,
      accounts, bank or QuickBooks details, screenshots of real data, addresses or people. Use made-up example
      data in any picture.
    - Categories: Software and Business; status from the repo (last commit Dec 14). The repo is private, so there's
      no repo link; say it is private and can be shown on request.
    - There is no patch. Ask the developer before making one, as a mock-up first. Until then, use a plain
      placeholder in the site's style.

2. NGS INSIDE NEDAP: MAKE IT PROMINENT
 - Keep NGS inside the nasa-data entry, but give it a clear section of its own there, near the top: its patch, a
   short headline paragraph, and its status. On the homepage card and anywhere else NEDAP is listed, add a
   visible NGS line or badge, so it draws attention.
 - What to say: the developer's own satellite ground station, which will receive weather-satellite pictures and
   other signals and feed NEDAP with data the project collects itself, not only data pulled from NASA and ESA.
 - Get the exact status from NEDAP-NGS-Private TODO.md and NEDAP-NGS-Data CHANGELOG.md. Update the "Now" line
   (line ~566), which still says "Planning".
 - Links: the public NEDAP-NGS-Data repo (MIT) and the NEDAP repo's ground-station/README.md (station plan) are
   fine. Never link the private repo.
 - Hard rules:
   (1) Never show or imply where the station is: no photos of the house or mast, no bearings, elevations or
       cable routes.
   (2) Never link NEDAP's ground-station/ web page publicly yet. It is kept off the site (soon: true, noindex)
       until the station has real data. When it goes live, a link can be added.
   (3) Non-broadcast signals are never published (statistics only, e.g. for ADS-B).

3. ENTRIES TO REFRESH
 - nasa-data: add Space events (events/), which isn't mentioned yet; the solar system map already is. The old
   spacecraft/ page is gone. No portfolio links to it were found, so just confirm that.
 - glareshield: the repo was updated Dec 19. Check the status line ("three short checks on the real hardware
   next") and "88 automated tests" against its README, TODO.md and CHANGELOG.md.
 - Every other "Now" line (lines ~566-572): recheck each one against its repo.
 - News: nothing newer than early December. Add dated items for what has happened since (Preflight, Receipt
   Capture, NGS progress, Glareshield milestones, NEDAP Space events), each checked against its CHANGELOG.

4. ALREADY DONE (no change needed)
 MSP-007 Living in Space (seven papers published); the NGS patch; the eleven Dec 2026 ideas; the Preflight staged
 copy removed (5b234dc).

5. RULES FOR THIS WORK
 - Credit wording (Dec 8, 2026): the developer is credited with the idea, design, direction and testing. AI help is
   stated once, where the project is credited: "the code is written with Claude, an AI coding assistant". Never
   "built with Claude".
 - Public site: no personal info (paths, PC names, callsigns, addresses, family details). Keep "Malcolm Syme ·
   mcsyme11@gmail.com" on everything.
 - Never suggest changing MSFS or aircraft files.
 - Patches come from each repo's brand/ master copy.
 - New visual work (the NGS section's layout, a Receipt Capture patch) starts as a mock-up the developer approves.
 - When done: commit, push, check that the site builds, and send back a short list of what changed.

FYI: the private Project Links page was updated the same day (16 tiles, including Preflight and Receipt Capture)
and needs no portfolio change.```

---
Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com · All rights reserved.
