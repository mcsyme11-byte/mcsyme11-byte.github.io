/* Malcolm Syme · Portfolio · project data
 * © 2026 Malcolm Syme · mcsyme11@gmail.com
 *
 * Every project on the site comes from this one list. To add or update a project, edit its entry here.
 *   status:     "current" | "past" | "idea"
 *   categories: any of "Aviation", "Space", "Software", "Engineering", "Research", "Business", "Education"
 *   featured:   true puts the project in the Featured section at the top
 *   started:    shown on the card and used for the timeline (keep it short, e.g. "Oct 2026")
 */
window.PORTFOLIO = {
  updated: "December 22, 2026",

  /* The four numbers at the top of the page. "auto" counts from the project list below. */
  stats: [
    { label: "Projects", value: "auto:built", note: "current and past" },
    { label: "Apps and tools", value: "22", note: "desktop, phone and web" },
    { label: "Explainers", value: "24", note: "on Simply Aerospace" },
    { label: "Ideas", value: "auto:idea", note: "waiting their turn" }
  ],

  projects: [
    {
      id: "flight-deck-suite",
      thumbImage: "brand/patches/thumb/flight-deck-suite-232.png",
      patchImage: "brand/patches/flight-deck-suite-patch.svg",
      markImage: "brand/patches/flight-deck-suite-mark.svg",
      caseStudy: "case/flight-deck-suite.html",
      icon: "plane",
      badge: "Public release",
      title: "Flight Deck Suite",
      tagline: "Companion apps for Microsoft Flight Simulator 2024 on the VATSIM network",
      status: "current",
      categories: ["Aviation", "Software"],
      started: "Fall 2026",
      featured: true,
      role: "Designer and developer",
      summary:
        "A family of connected utilities, publicly released on November 10, 2026, that make flying online in Microsoft Flight Simulator 2024 more realistic and easier to manage: a phone app for the cockpit radio, an automatic logbook with accurate landing rates, landing replays, parked airliners at real gates, a cameras-and-sound app, an add-on finder, and Flight Deck Manager, which installs and updates them all.",
      parts: [
        { name: "Squawk", version: "6.10", text: "vPilot plugin and iPhone/iPad app: ATC messages, transponder, live map with the filed route, and flight alerts in your pocket." },
        { name: "Logbook", version: "4.16", text: "Logs every flight automatically, with landing rate, runway, crab angle and a grade per aircraft class, plus a full logbook website with a route map coloured by how often each route was flown." },
        { name: "Playback", version: "1.2.1", text: "A black box for every landing: replays flown by the sim, with screenshots and video clips." },
        { name: "Ramp", version: "0.3.4", text: "Parks realistic airliners on empty gates, sized to each stand and grouped by airline, while keeping the pilot's gate clear." },
        { name: "Vantage", version: "0.2.1", text: "Saved camera views, tower and fly-by cameras, and added runway rumble and touchdown sounds. Public release coming soon." },
        { name: "Hangar", version: "", text: "A read-only finder for every add-on installed in the simulator." },
        { name: "Flight Deck Manager", version: "0.1.5", text: "One app that checks the PC, then installs, updates, starts and removes the others." }
      ],
      highlights: [
        "Publicly released on November 10, 2026, with its own website and downloads",
        "Seven apps that share live data: the logbook feeds the phone app, Ramp tells the logbook which gate you parked at",
        "Landing grades tuned separately for light, regional, single-aisle, wide-body and very large aircraft",
        "Strict safety rules: nothing that talks to the simulator reaches the PC until it has been tested on its own",
        "Fully documented: roadmap, change log, history and an automatically rebuilt project record"
      ],
      skills: ["C#", "Python", "JavaScript", "SimConnect API", "Web apps", "Software testing", "UI design", "Release management"],
      links: [
        { label: "Website and downloads", url: "https://mcsyme11-byte.github.io/Flight-Suite-Releases/" },
        { label: "Live flight page", url: "https://mcsyme11-byte.github.io/flight/" },
        { label: "Releases repo", url: "https://github.com/mcsyme11-byte/Flight-Suite-Releases" },
        { label: "Live flight repo", url: "https://github.com/mcsyme11-byte/flight" }
      ]
    },
    {
      id: "hot-mic",
      thumbImage: "brand/patches/thumb/hot-mic-232.png",
      patchImage: "brand/patches/hot-mic-patch-outlined.svg",
      markImage: "brand/patches/hot-mic-mark-simplified.svg",
      caseStudy: "case/hot-mic.html",
      icon: "mic",
      badge: "Public testing",
      title: "Hot Mic",
      tagline: "Free, private voice dictation for Windows: press F9, speak, and clean text appears",
      status: "current",
      categories: ["Software"],
      started: "Oct 2026",
      featured: true,
      role: "Designer and developer",
      summary:
        "A free desktop app that types what you say into any program. Speech recognition runs entirely on the computer using NVIDIA's Parakeet model, then a small local AI model removes filler words and self-corrections. It is designed first for people with low vision.",
      highlights: [
        "On-device AI: no account, no subscription, no audio leaves the computer",
        "Accessibility first: sound cues, a large high-contrast indicator, read-back and full keyboard control",
        "Spoken numbers, times, dates and prices are written as digits automatically",
        "159 automated tests, automatic updates and a public download website",
        "Public testing since version 0.5.7 (now 0.5.9), with a built-in Report a problem page",
        "Version 0.5.9 redesigned Settings and made updating a single click"
      ],
      skills: ["C#", ".NET", "On-device AI", "Speech recognition", "Accessibility", "Software testing", "Release management"],
      links: [
        { label: "Website and download", url: "https://mcsyme11-byte.github.io/HotMic-releases/" },
        { label: "Releases repo", url: "https://github.com/mcsyme11-byte/HotMic-releases" }
      ]
    },
    {
      id: "simply-aerospace",
      thumbImage: "brand/patches/thumb/simply-aerospace-232.png",
      caseStudy: "case/simply-aerospace.html",
      patchImage: "brand/patches/simply-aerospace-patch.svg",
      markImage: "brand/patches/simply-aerospace-patch-notext.svg",
      patchMin: 180,
      icon: "book",
      badge: "Live site",
      title: "Simply Aerospace",
      tagline: "An educational channel and website that explain aerospace at three levels",
      status: "current",
      categories: ["Education", "Aviation", "Space"],
      started: "2026",
      featured: true,
      role: "Creator, writer and web developer",
      summary:
        "An Instagram and YouTube channel with a companion website. Every explainer is marked Junior Engineer (no math), Flight Engineer (one equation) or Senior Engineer (real equations and worked examples), so anyone can start at their level.",
      highlights: [
        "24 explainers on aviation, space and propulsion",
        "Mission Control: 8 interactive missions that teach math and critical thinking to kids aged 7 to 11",
        "Website rebuilt in December 2026 (version 4.1.0): every explainer opens as a full breakdown, with live diagrams to play with, guided flight plans and a Live from space page with a launch countdown",
        "A Kids Zone with a launch pad to play with, and a patch to earn for every mission"
      ],
      skills: ["Science communication", "Teaching", "Video and slide design", "HTML/CSS/JavaScript", "Physics"],
      links: [
        { label: "Website", url: "https://mcsyme11-byte.github.io/SimplyAerospace/" },
        { label: "YouTube", url: "https://www.youtube.com/@SimplyAerospace" },
        { label: "Instagram", url: "https://www.instagram.com/simplyaerospace" },
        { label: "Website repo", url: "https://github.com/mcsyme11-byte/SimplyAerospace" }
      ]
    },
    {
      id: "nasa-data",
      thumbImage: "brand/patches/thumb/nasa-data-232.png",
      caseStudy: "case/nasa-esa-data-projects.html",
      patchImage: "brand/patches/nedap-patch.svg",
      markImage: "brand/patches/nedap-mark.svg",
      icon: "asteroid",
      badge: "11 tools live",
      title: "NASA and ESA Data Projects",
      tagline: "Exploring real space data from NASA and the European Space Agency",
      status: "current",
      categories: ["Space", "Software"],
      started: "Nov 2026",
      featured: true,
      role: "Designer and developer",
      summary:
        "A website (short name NEDAP) that turns NASA's and ESA's public data into pages anyone can explore: near-Earth asteroids, the weather on Mars, the Earth from orbit, the satellites and junk circling the Earth, the Sun's storms, planets around other stars, and maps of the Moon and Mars. Eleven projects and tools are live, each fed by automatic data updates. Next is a ground station of my own, so the site can show signals from weather satellites and the ISS received first-hand.",
      /* The NEDAP Ground Station: shown as a section of its own in this entry, and as a line on its cards. */
      spotlight: {
        name: "NEDAP Ground Station", short: "NGS",
        kicker: "Inside this project",
        headline: "My own satellite ground station",
        line: "My own satellite ground station, in the works",
        text: "A receiving station I am building myself: a small dish and antennas of my own that will pick up weather-satellite pictures and other signals straight from space. It will feed this site with data the project collects itself, not only data pulled from NASA and ESA.",
        more: "It will receive live full-Earth pictures from a GOES weather satellite, Meteor weather pictures of passes overhead, pictures from the International Space Station during its events, and small satellites for the SatNOGS network. A meteor radar, an all-sky camera and a receiver that counts aircraft signals (statistics only) are planned for later.",
        state: "Not built yet",
        steps: [["done", "Parts chosen"], ["done", "Software written, tested on made-up data"], ["next", "Bench build"], ["later", "First pictures from space"]],
        patchImage: "brand/patches/ngs-patch.svg", markImage: "brand/patches/ngs-mark.svg", thumbImage: "brand/patches/thumb/ngs-232.png",
        links: [
          { label: "Ground station repo", url: "https://github.com/mcsyme11-byte/NEDAP-NGS-Data" },
          { label: "Station plan", url: "https://github.com/mcsyme11-byte/NASA-ESA-Data-and-API-Projects/blob/main/ground-station/README.md" }
        ]
      },
      parts: [
        { name: "Asteroid Tracker", version: "Live", text: "The near-Earth objects passing Earth, a page and orbit diagram for each, a turnable map of all 43,000, and which ones a spacecraft could reach." },
        { name: "Mars Data", version: "Live", text: "Weather measured on Mars by Curiosity and Perseverance, cleaned by written rules and charted by Mars day, season and hour." },
        { name: "Image Explorer", version: "Live", text: "The Earth from orbit on any day since 2000, and NASA's and ESA's picture libraries, searchable by subject, mission and date." },
        { name: "Orbit Watch", version: "Live", text: "The satellites and space junk around the Earth on a live globe, the closest predicted passes, a collision calculator and how orbit could be cleaned up." },
        { name: "Space Weather", version: "Live", text: "What the Sun is doing now: flares, coronal mass ejections, the solar wind, geomagnetic storms and the chance of seeing the aurora." },
        { name: "Exoplanets", version: "Live", text: "How planets around other stars are found, shown with real measurements, and every confirmed planet with its system to scale." },
        { name: "Planetary Maps", version: "Live", text: "Zoomable maps of the Moon and Mars from NASA's orbiters, with every landing site, the rovers' routes and named places." },
        { name: "Learn", version: "New", text: "Five short lessons with real data and a quiz each, a glossary of every word and unit, Compare worlds and a timeline of missions." },
        { name: "Sky Finder", version: "Live", text: "A phone web app: hold the phone up to the sky to find tonight's passing asteroid." },
        { name: "Solar system map", version: "New", text: "The planets, every near-Earth asteroid and comet, and the active spacecraft of NASA, ESA and others on one map, with filters for everything on it." },
        { name: "Space events", version: "New", text: "A calendar of space events in the visitor's own time: launches with a countdown, close asteroid passes, eclipses, meteor showers, spacewalks and dockings, and the space station's visible passes worked out in the browser." }
      ],
      highlights: [
        "Orbit & Space Watch: four new tools planned and published in November 2026, from my own list of project ideas",
        "A ground station of my own in the works: real signals from weather satellites and the ISS, received first-hand",
        "Real data from NASA and ESA, refreshed automatically by scheduled jobs with a daily health check",
        "Numbers people can picture: distances in Moon distances next to the exact value",
        "Mars weather cleaned by written, documented rules",
        "Every source checked against its official documentation and credited on the page"
      ],
      skills: ["JavaScript", "Python", "REST APIs", "Data visualization", "Data cleaning", "Orbital mechanics", "GitHub Actions"],
      links: [
        { label: "Website", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/" },
        { label: "Orbit & Space Watch", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/space-watch/" },
        { label: "Repo", url: "https://github.com/mcsyme11-byte/NASA-ESA-Data-and-API-Projects" }
      ]
    },
    {
      id: "airport-scenery",
      thumbImage: "brand/patches/thumb/airport-scenery-232.png",
      patchImage: "brand/patches/airport-scenery-patch-outlined.svg",
      markImage: "brand/patches/airport-scenery-patch-small.svg",
      patchMin: 128,
      patchName: "Airport Scenery",
      icon: "runway",
      title: "Airport Scenery (MSFS 2024)",
      tagline: "Chart-accurate airport scenery for Springbank (CYBW) and Red Deer (CYQF)",
      status: "current",
      categories: ["Aviation", "Software"],
      started: "Nov 2026",
      featured: false,
      role: "Researcher and scenery developer",
      summary:
        "Accurate airport scenery and ground-handling profiles for two Alberta airports, built so every runway, taxiway and gate matches the published charts. That way, the gate an online air traffic controller assigns is the gate that actually exists in the simulator.",
      highlights: [
        "Airport Scenery Manager 0.1.0 released on December 22, 2026: a Windows app that installs, updates and removes the airports and their ground-handling profiles",
        "A public website for the releases, with the Manager, help and what's new",
        "Springbank (CYBW) in development: the layout drawn from the current airport chart is in review; no airport is released yet",
        "Research done for both airports, with every source and edition date recorded",
        "A building kit in Blender that makes hangars and buildings from measurements",
        "First buildings modelled, including Springbank's control tower"
      ],
      skills: ["Research", "Aeronautical charts", "Blender", "3D modelling", "Python", "Attention to detail"],
      links: [
        { label: "Website", url: "https://mcsyme11-byte.github.io/Airport-Scenery-Releases/" },
        { label: "Manager 0.1.0", url: "https://github.com/mcsyme11-byte/Airport-Scenery-Releases/releases/tag/manager-0.1.0" },
        { label: "Project page", url: "https://mcsyme11-byte.github.io/airport-scenery/" }
      ]
    },
    {
      id: "glareshield",
      thumbImage: "brand/patches/thumb/glareshield-232.png",
      patchImage: "brand/patches/glareshield-patch-outlined.svg",
      markImage: "brand/patches/glareshield-mark-simplified.svg",
      icon: "plane",
      title: "Glareshield",
      tagline: "My own software for Airbus cockpit panels in Microsoft Flight Simulator 2024",
      status: "current",
      categories: ["Aviation", "Software"],
      started: "Dec 2026",
      featured: false,
      role: "Developer",
      summary:
        "Panel software I built from scratch for my Airbus cockpit hardware: the autopilot panel, the display controls, the radio panel, the flight computer keypad and the overhead. On my own setup it takes the place of the software the panels came with, and it is built to stay solid from one flight to the next with no restarts. The name is the cockpit's glareshield, the ledge under the windscreen where the autopilot panel sits. It is an independent, personal project, not made or endorsed by the hardware's maker. Started in December 2026 and built in small, tested steps, it now flies with me: all five panels show and drive an A320, on the ground and in flight, and a second aircraft, an A350, made its first flight with them on December 18. It runs from the system tray with a status window, its own installer and updates, and one click to go back to the version before (version 0.9.9).",
      highlights: [
        "Safety first: it never touches the simulator's files, never writes firmware, and keeps the original software as a fallback with a one-click way back",
        "All five panels show the aircraft and drive it, on the ground and in flight",
        "Two aircraft so far, each described in a plain data file, so one can be fixed without touching the other",
        "Every panel input decoded from the maker's published protocol documents",
        "Its own installer and updates, with one click to go back to the version before",
        "189 automated tests, and every version is installed and started on a test machine before it is released",
        "Its own mission patch, with original line art"
      ],
      skills: ["C#", ".NET", "USB devices", "Flight simulation", "Safety engineering"],
      links: []
    },
    {
      id: "preflight",
      thumbImage: "brand/patches/thumb/preflight-232.png",
      patchImage: "brand/patches/preflight-patch.svg",
      markImage: "brand/patches/preflight-mark-simplified.svg",
      icon: "plane",
      badge: "Beta testing",
      title: "Preflight",
      tagline: "A small Windows app that opens my apps for me after sign-in or wake",
      status: "current",
      categories: ["Software"],
      started: "Dec 2026",
      featured: false,
      role: "Designer and developer",
      summary:
        "A small Windows tray app that gets a PC ready before a flight: after sign-in, or after the unlock that follows a wake from sleep, it opens the apps I picked, one after another, minimized, skipping any that are already open. Because it starts other programs, it is built to be very safe: it never runs as administrator, never closes or changes another program, and uses no network. In beta testing since December 2026 (version 0.3.4): the tray app is built, and its first watched run on a real PC is under way. The settings window and the installer come next, so there is no download yet.",
      highlights: [
        "One job, done carefully: the apps I chose, in my order, and never a second copy of one that is already open",
        "A short notice before anything is launched, with Skip and Pause",
        "Every chosen program is checked before each launch: it exists, it is not in a temporary or downloads folder or on a network drive, and its publisher has not changed",
        "Safety rules checked by a script on every commit: no administrator rights, no network, no closing or changing other programs",
        "96 automated tests: 84 of its decision logic and 12 of its Windows parts, run on a Windows machine on every push",
        "Its own mission patch: a preflight checklist on a clipboard"
      ],
      skills: ["C#", ".NET", "Windows tray app", "Safety engineering", "Automated testing", "GitHub Actions"],
      links: []
    },
    {
      id: "receipt-capture",
      /* Its logo is its own app icon (a rounded square), not a patch: kept out of the patch gallery, the patch wall and the footer patches. */
      appIcon: true,
      patchImage: "brand/patches/receipt-capture-icon-1024.png",
      thumbImage: "brand/patches/thumb/receipt-capture-232.png",
      icon: "receipt",
      badge: "In use",
      title: "RAM ENVIRO Receipt Capture",
      tagline: "From a phone photo of a receipt to the company's books, built for Ram Environmental Consulting",
      status: "current",
      categories: ["Software", "Business"],
      started: "Dec 2026",
      featured: false,
      role: "Designer and developer",
      summary:
        "A business tool I built for Ram Environmental Consulting, which uses it for its bookkeeping. A receipt is photographed in a web app on an iPhone, with an optional note, and sent over a private network straight to a small Windows program, which files it with the time it was taken. A written set of rules then guides the review, done with an AI assistant: each receipt is read twice, its math and tax are checked to the cent, and it is shown in a review table. Only after that table is approved is a receipt matched to the company's records in QuickBooks Online, with its photo attached. The repository is private, because it belongs to a working business, and can be shown on request.",
      highlights: [
        "Two parts that work as one: a web app for the phone, and a Windows program that serves it, files each photo and sits in the system tray with its own dashboard",
        "Private by design: only a paired phone on the company's private network can connect, the photos stay on the company's own drive, and no cloud or scanning service is used",
        "Photos taken while the laptop is out of reach wait on the phone and send themselves later",
        "Accuracy by written rules: every receipt is read twice, anything unclear is flagged and never guessed, and nothing reaches the books without approval",
        "22 automated tests of the server, the storage and the filing, and a test that drives the phone app in a real browser",
        "In use since December 2026 (version 1.2.0)"
      ],
      skills: ["Go", "JavaScript", "Web app for iPhone", "Windows", "Private networking", "Automated testing", "Bookkeeping workflow"],
      links: []
    },
    {
      id: "settings-guide",
      thumbImage: "brand/patches/thumb/settings-guide-232.png",
      patchImage: "brand/patches/settings-guide-patch.svg",
      markImage: "brand/patches/settings-guide-mark-simplified.svg",
      icon: "plane",
      title: "MSFS 2024 Settings Recovery Guide",
      tagline: "A dated record of my simulator's settings, so any setup can be put back",
      status: "current",
      categories: ["Aviation"],
      started: "Dec 2026",
      featured: false,
      role: "Author",
      /* Every step and test below is recorded in the guide's own repository (README, CHANGELOG, settings/current.md). Nothing is added to them. */
      summary:
        "A public record of every setting that affects Microsoft Flight Simulator 2024 on my simulator PC: the sim's own graphics, traffic and camera settings, and the NVIDIA and Windows settings behind them. If a change makes the sim run worse, the earlier values are there, each with its exact menu path, and a step-by-step guide puts any recorded setup back. It records settings only and never holds simulator or aircraft files. Microsoft Flight Simulator is a trademark of Microsoft; the guide is not affiliated with Microsoft.",
      highlights: [
        "The starting setup was read off the screen and written down before anything was changed, as the safe fallback (December 19, 2026)",
        "Every change follows the same rules: record the value first, make one change per test flight, and log the date, the old value, the new value and the result",
        "Each test is measured: the frame rate, the slowest 1% of frames and the GPU and CPU load, and since December 21, 2026 the simulator's own readings of graphics memory and main-thread time",
        "Two rounds of tuning on December 20, 2026 made stutters worse, so every setting was put back to the starting setup and checked on screen",
        "What the tests showed: the graphics card was not the limit, the simulator's main thread was; one upscaling mode was rejected because the cockpit displays looked fuzzy; and V-Sync fixed tearing while panning",
        "December 21, 2026, on a fresh start of the simulator: lowering the render scaling brought graphics memory from over its budget to under it and shortened the main-thread time, which is still the limit",
        "Not finished: small stutters remain when the camera is moved with the mouse, no setup is saved as confirmed good yet, and each value not yet read back on screen stays marked unconfirmed"
      ],
      skills: ["Performance testing", "Troubleshooting", "Technical writing"],
      links: [
        { label: "Repo", url: "https://github.com/mcsyme11-byte/MSFS2024-Settings-Recovery-Guide" }
      ]
    },
    {
      id: "project-alpha",
      thumbImage: "brand/patches/thumb/project-alpha-232.png",
      patchImage: "brand/patches/project-alpha-patch-512.png",
      icon: "rocket",
      title: "Project Alpha",
      tagline: "A high-power rocketry program, designed from the math up",
      caseStudy: "alpha/", caseKind: "Build log", caseLabel: "Drawing, flight math and progress",
      status: "current",
      categories: ["Space", "Engineering"],
      started: "2026",
      featured: true,
      role: "Designer and builder",
      summary:
        "A long-term rocketry program: each rocket is designed from first principles, checked in simulation and documented from the first equation to the flight. The first build, Alpha I, is a 3-inch rocket on a 54 mm I-class motor with dual-deploy recovery (a small drogue chute at the top of the flight, then the main parachute closer to the ground). Its first version is designed, hand-calculated, simulated, reviewed and priced; nothing has been bought or built yet. The build is planned for January 2027 and the first flight for a spring 2027 club launch. Alpha II, a larger 4-inch rocket, is an early concept.",
      parts: [
        { name: "Alpha I", text: "Current build: 3-inch, 1.49 m long, 2.60 kg at lift-off, simulated to 1,013 m (3,323 ft) above ground." },
        { name: "Alpha II", text: "Early concept: 4-inch fibreglass, K-class motor, about 3,000 m (10,000 ft)." }
      ],
      highlights: [
        "Every number worked by hand and in OpenRocket; the two agree within 4%",
        "Four safety limits every design must pass: stability, thrust-to-weight, rail exit and landing speed",
        "A review against certification data caught wrong motor figures before any part was bought",
        "Designed to a budget: every part priced and every mass itemised",
        "Each build has its own mission patch"
      ],
      skills: ["Rocketry", "Physics", "Simulation", "Engineering design"],
      links: []
    },
    {
      id: "ms3d",
      thumbImage: "brand/patches/thumb/ms3d-232.png",
      patchImage: "brand/patches/ms3d-patch-512.png",
      markImage: "brand/patches/ms3d-mark.svg",
      icon: "rocket",
      title: "MS 3D Printing",
      tagline: "Parts designed in CAD and kept ready to print",
      caseStudy: "prints/", caseKind: "Gallery", caseLabel: "Every design, drawn from its print file",
      status: "current",
      categories: ["Engineering"],
      started: "Nov 2026",
      featured: false,
      role: "Designer",
      summary:
        "An archive of the parts I design for 3D printing. Each design keeps its editable source, its print-ready file and its print settings together, and is checked against the printer's limits before it is saved: a 256 mm build volume, walls at least 0.8 mm thick and no overhang steeper than about 45° without support. The archive opened in November 2026 and holds four designs so far, two of them printed.",
      highlights: [
        "Four designs so far: a mini table, a tree funnel, 1:100 line-work training miniatures and two-colour name pegs for a cribbage board",
        "One folder per design: source, print file, settings and version notes",
        "Every part checked against the build volume, wall thickness and overhang limits",
        "A gallery page that reads its designs straight from the archive",
        "Its own mission patch, with original line art"
      ],
      skills: ["CAD", "3D printing", "Design for manufacturing"],
      links: [
        { label: "Design files on GitHub", url: "https://github.com/mcsyme11-byte/3D-Printing-Files" }
      ]
    },
    {
      id: "ms-papers",
      thumbImage: "brand/patches/thumb/ms-papers-232.png",
      patchImage: "brand/patches/ms-papers-patch-512.png",
      markImage: "brand/patches/ms-papers-mark.svg",
      icon: "book",
      title: "MS Papers / Research",
      tagline: "Formal research papers on aviation and aerospace",
      status: "current",
      categories: ["Research", "Aviation", "Space"],
      started: "Dec 2026",
      featured: false,
      role: "Author",
      summary:
        "A home for my formal research papers on aviation and aerospace. Each paper answers one question from published, checkable sources, with every claim cited, every fact checked against its source before it is published, and one shared professional format. Seven papers are published: Greener Aviation (MSP-001), Winglets and Induced Drag (MSP-002), the four-paper Rocketry Lab series (MSP-003 to MSP-006), on model rocket design, propellants, reusable rockets and landing simulation, and Living in Space (MSP-007), on what weightlessness does to a crew, its food, crops and spacesuits.",
      highlights: [
        "Every fact checked against its source before a paper is published",
        "Seven papers published, from Greener Aviation to the four-paper Rocketry Lab series and Living in Space",
        "Living in Space, the longest so far, checked against 50 sources",
        "Its own mission patch, with original line art"
      ],
      skills: ["Research", "Technical writing", "Aerodynamics", "Rocketry"],
      links: [
        { label: "Papers on GitHub", url: "https://github.com/mcsyme11-byte/Research-Papers" },
        { label: "Read the papers", url: "https://mcsyme11-byte.github.io/Research-Papers/" }
      ]
    },
    {
      id: "winglets",
      patchName: "Winglets Paper",
      icon: "winglet",
      title: "Winglets Research Paper",
      tagline: "How winglets reduce induced drag, with a 3D-printed wingtip model",
      status: "current",
      categories: ["Research", "Aviation", "Engineering"],
      started: "Fall 2026",
      featured: false,
      caseStudy: "studies/paper/?paper=winglets-induced-drag", caseKind: "Paper", caseLabel: "Read it, and see the seven wingtips",
      role: "Author and designer (Makerspace course)",
      summary:
        "A formal research paper on winglets and induced drag, written for a self-directed Makerspace technology course. It is paired with a 1:35 display model designed in CAD for 3D printing: one wing section and seven wingtips that swap by hand, including an A350-style winglet.",
      highlights: [
        "14-page paper built on 13 published sources, from NASA to Airbus and Boeing",
        "Seven wingtip designs modelled in CAD at 1:35, each sized from published figures",
        "Designed to print on a 180 mm bed, with tips that swap by hand"
      ],
      skills: ["Aerodynamics", "Technical writing", "Research", "CAD", "3D printing"],
      links: []
    },
    {
      id: "vatsim-atc",
      patchName: "VATSIM ATC",
      icon: "radar",
      title: "VATSIM Air Traffic Control Training",
      tagline: "Training for a controller rating in the Edmonton FIR",
      status: "current",
      categories: ["Aviation"],
      started: "Sep 2026",
      featured: false,
      role: "Student controller",
      summary:
        "Training toward a first controller rating on VATSIM, the online network where real-world procedures are used to control simulated air traffic. Training covers phraseology, airport procedures and the radar software controllers use.",
      highlights: [
        "Completed onboarding for the Edmonton FIR",
        "Built an offline study tool for wind, METARs, procedures, phraseology and drills"
      ],
      skills: ["ATC phraseology", "Aviation weather", "Procedures", "Communication"],
      links: [{ label: "Project page", url: "https://mcsyme11-byte.github.io/vatsim-atc/" }]
    },
    {
      id: "atc-recordings",
      patchName: "ATC Recordings",
      icon: "radio",
      title: "ATC Recordings Account",
      tagline: "Sharing air traffic control audio on Instagram as @atcc_centre",
      status: "current",
      categories: ["Aviation", "Education"],
      started: "Oct 2026",
      featured: false,
      role: "Creator",
      summary: "An Instagram account that posts air traffic control recordings, to show how pilots and controllers really talk to each other.",
      highlights: ["Started October 2026"],
      skills: ["Content creation", "Aviation radio"],
      links: [{ label: "Instagram @atcc_centre", url: "https://www.instagram.com/atcc_centre/" }, { label: "Project page", url: "https://mcsyme11-byte.github.io/atc-recordings/" }]
    },
    {
      id: "syme-skyworks",
      thumbImage: "brand/patches/thumb/syme-skyworks-232.png",
      patchImage: "brand/patches/syme-skyworks-patch-512.png",
      markImage: "brand/patches/syme-skyworks-mark.svg",
      icon: "drone",
      title: "Syme Skyworks",
      tagline: "My own company: IT support, snow shoveling, drone services and construction support",
      caseStudy: "case/syme-skyworks.html",
      photos: [["lake-below-peaks", "Lake below the peaks"], ["golden-hour", "Golden hour"], ["first-snow", "First snow"]],
      status: "current",
      categories: ["Business"],
      started: "2023",
      featured: true,
      role: "Founder and President",
      summary:
        "A small business I founded in 2023, after first developing the idea in 2020. Its two main services are IT support for homes and small businesses (computers, Wi-Fi, printers, phones, security and backups) and snow shoveling through the winter, with landscaping in the warmer months. It also offers drone inspections, aerial surveys and photography, and hands-on construction help on job sites, including yurt builds and log stripping.",
      highlights: [
        "First ideas in 2020; founded in 2023",
        "IT support for homes and small businesses, the company's specialty",
        "Snow shoveling in winter and landscaping from spring to fall",
        "Drone inspections, site surveys, progress monitoring and 4K aerial video with a DJI Air 3S",
        "More than 2 years of flight experience",
        "Construction labour, material runs and on-call site support",
        "Website rebuilt in November 2026 with a page for each service and the mission patch as its logo",
        "Runs its own crew, timesheets and invoicing"
      ],
      skills: ["Entrepreneurship", "IT support", "Drone operations", "Construction", "Client communication", "Invoicing"],
      links: [
        { label: "Website", url: "https://mcsyme11-byte.github.io/SymeSkyWorks/" },
        { label: "Website repo", url: "https://github.com/mcsyme11-byte/SymeSkyWorks" }
      ]
    },
    {
      id: "a320-study",
      icon: "landing",
      title: "A320 Landing Study",
      tagline: "Reduced-flap landings combined with idle reverse thrust",
      status: "past",
      categories: ["Research", "Aviation"],
      started: "Oct 2026",
      featured: false,
      role: "Author",
      summary:
        "A formal study of landing the Airbus A320-200 with flaps at CONF 3 instead of full, together with idle reverse thrust: the effect on stopping distance, brake wear and running costs. A first version was drafted before moving on to the winglets paper.",
      highlights: ["First version drafted", "Led to the winglets research paper"],
      skills: ["Aircraft performance", "Technical writing", "Research"],
      links: [{ label: "Project page", url: "https://mcsyme11-byte.github.io/a320-study/" }]
    },

    /* Ideas */
    {
      id: "idea-off-world-base",
      icon: "dome",
      title: "Off-World Base",
      tagline: "A Moon and Mars base with habitat, farm, shielding and rover",
      status: "idea", categories: ["Space"], started: "", featured: false, role: "",
      summary: "One complete base design: a habitat prototype, radiation shielding, a lunar farm and a rover, using real Mars weather data.",
      highlights: ["Mars habitat prototype", "Moon base blueprint", "Mars rover prototype", "Lunar farming system", "Space radiation shielding"],
      skills: ["Systems engineering", "CAD"], links: []
    },
    {
      id: "idea-small-spacecraft",
      icon: "sail",
      title: "Small Spacecraft Mission",
      tagline: "A CubeSat mission powered by a solar sail",
      status: "idea", categories: ["Space"], started: "", featured: false, role: "",
      summary: "Design a CubeSat mission that uses a solar sail for propulsion, similar in spirit to real solar-sail CubeSats.",
      highlights: ["CubeSat mission design", "Solar sail prototype"],
      skills: ["Mission design", "Propulsion"], links: []
    },
    {
      id: "idea-drone-systems",
      icon: "drone",
      title: "Drone Systems",
      tagline: "Drone delivery, swarm simulation and autonomous landing",
      status: "idea", categories: ["Aviation", "Software"], started: "", featured: false, role: "",
      summary: "Builds on Syme Skyworks' drone experience: a delivery system, a simulation of many drones flying together, and automatic landing.",
      highlights: ["Drone delivery system", "Drone swarm simulation", "Autonomous landing system"],
      skills: ["Robotics", "Simulation", "Control systems"], links: []
    }
  ],

  /* Profiles shown in the Contact section. */
  social: [
    { label: "LinkedIn", url: "https://www.linkedin.com/in/malcolmsyme" },
    { label: "GitHub", url: "https://github.com/mcsyme11-byte" },
    { label: "Instagram · Simply Aerospace", url: "https://www.instagram.com/simplyaerospace" },
    { label: "YouTube · Simply Aerospace", url: "https://www.youtube.com/@SimplyAerospace" },
    { label: "Instagram · @atcc_centre", url: "https://www.instagram.com/atcc_centre/" }
  ],

  skills: [
    { group: "Programming", items: ["C# and .NET", "Python", "C++", "JavaScript", "HTML and CSS", "REST APIs", "Automated testing", "Git and GitHub Actions"] },
    { group: "Engineering and science", items: ["Physics", "Aerodynamics", "Rocketry", "CAD and 3D printing", "Technical writing", "Research"] },
    { group: "Aviation", items: ["Flight simulation (MSFS 2024)", "VATSIM ATC training", "Aeronautical charts", "Aviation weather (METARs)", "Drone operations"] },
    { group: "Working with AI", items: ["Building software with AI (Claude)", "Learning and studying with AI", "Writing instructions and rules that guide AI", "Checking and testing AI-made work"] },
    { group: "Business and communication", items: ["Founder and President, Syme Skyworks", "Teaching at three levels", "Video and slide design", "Client work, bookkeeping and invoicing"] }
  ],

  /* The Journey, drawn as a flight route. "fix" is a made-up five-letter waypoint name, like on a real chart. */
  timeline: [
    { fix: "IDEAS", when: "2020", what: "First ideas for Syme Skyworks" },
    { fix: "SKYWK", when: "2023", what: "Founded Syme Skyworks: drone services and construction support" },
    { fix: "SMPLA", when: "2026", what: "Launched Simply Aerospace, now with 24 explainers and Mission Control" },
    { fix: "ALPHA", when: "Jun 2026", what: "Designed Alpha I, the first Project Alpha rocket, and worked out its flight on paper" },
    { fix: "CZEGG", when: "Sep 2026", what: "Started VATSIM air traffic control training in the Edmonton FIR" },
    { fix: "FDECK", when: "Oct 2026", what: "Built the Flight Deck Suite (Squawk, Logbook, Playback, Ramp, Vantage, Hangar)" },
    { fix: "HOTMC", when: "Oct 2026", what: "Built Hot Mic, a free on-device dictation app for Windows" },
    { fix: "WNGLT", when: "Oct 2026", what: "Wrote the winglets research paper and designed its seven-wingtip model" },
    { fix: "NEDAP", when: "Nov 2026", what: "Launched NASA and ESA Data Projects and started Airport Scenery" },
    { fix: "PUBLC", when: "Nov 10, 2026", what: "First public release of the Flight Deck Suite" },
    { fix: "TESTG", when: "Nov 15, 2026", what: "Started public testing of Hot Mic" },
    { fix: "ORBIT", when: "Nov 17, 2026", what: "Orbit & Space Watch went live: four new space tools, from idea to published" },
    { fix: "PATCH", when: "Nov 17, 2026", what: "Six projects adopted their mission patches as official logos" },
    { fix: "ALPH1", when: "Nov 18, 2026", what: "Alpha I reviewed against certification data and redesigned to a budget" },
    { fix: "PRINT", when: "Nov 29, 2026", what: "Opened MS 3D Printing, an archive of print-ready designs" },
    { fix: "GLARE", when: "Dec 6, 2026", what: "Started Glareshield, my own software for Airbus cockpit panels" }
  ],
  destination: { fix: "UNIV", what: "Study aerospace engineering at university, and work toward a career in Canada's space industry." },

  /* Rotating line in the hero. */
  roles: ["Founder of Syme Skyworks", "Certified drone pilot", "Designer of 22 apps and tools", "Aerospace explainer", "Student air traffic controller", "Rocket builder"],

  /* Experience, certifications and strengths (from Malcolm's resume, Nov 2026).
     Public site: no town, school, grade, club or employer names. */
  experience: [
    { role: "Founder and President", org: "Syme Skyworks", when: "2023 – present", id: "syme-skyworks", points: [
      "Founded and run a contracting and drone services company for residential and job-site clients",
      "Drone services: aerial inspections and surveys, 4K photo and video, construction progress monitoring",
      "Construction and labour: log stripping, yurt builds, foundation work, site labour and material runs",
      "Hire, schedule and supervise a part-time worker; prepare client invoices and track payments" ] },
    { role: "Software designer and developer", org: "Independent projects", when: "2026 – present", id: "flight-deck-suite", points: [
      "Designed and tested the Flight Deck Suite: seven connected apps for flight simulation, with a public release, website and downloads",
      "Built Hot Mic, a free on-device dictation app for Windows, now in public testing",
      "Built NASA and ESA Data Projects: eleven live tools fed by automatic data updates" ] },
    { role: "Creator and writer", org: "Simply Aerospace", when: "2026 – present", id: "simply-aerospace", points: [
      "24 myth-busting aerospace explainers at three levels, a companion website and interactive missions for kids" ] },
    { role: "Assistant ski coach", org: "Youth cross-country ski program", when: "Nov 2025 – present", points: [
      "Help coaches lead cross-country ski sessions for young children",
      "Teach basic ski skills while keeping participants safe, engaged and supervised",
      "Completed NCCP cross-country ski coaching training through the Coaching Association of Canada" ] },
    { role: "Kitchen team", org: "Local restaurant", when: "Oct 2025 – Feb 2026", points: [
      "Kept dishes, equipment and work areas clean and stocked through busy service",
      "Worked as part of a fast-paced kitchen team and finished tasks on time" ] },
    { role: "Construction help, snow removal and yard work", org: "Self-employed", when: "Dec 2019 – present", points: [
      "Snow removal, yard care and construction help for local residents; safe operation of lawn and snow equipment" ] },
    { role: "Bookkeeping, administration and land work", org: "Family business", when: "Dec 2019 – 2026", points: [
      "Bookkeeping: kept the business's books up to date",
      "Invoicing: prepared and managed invoices and purchase orders",
      "Computer work: records, documents and day-to-day administration",
      "Land work: hands-on outdoor and property work through the seasons" ] }
  ],
  certs: [
    { name: "Drone Pilot Certificate", detail: "Basic Operations", by: "Transport Canada", year: "2025", icon: "drone" },
    { name: "Standard First Aid", detail: "CPR/AED Level C", by: "Canadian Red Cross", year: "2025", icon: "cross" },
    { name: "Bronze Star, Medallion and Cross", detail: "Aquatic lifesaving", by: "", year: "2025", icon: "wave" },
    { name: "TRUST", detail: "The Recreational UAS Safety Test", by: "Federal Aviation Administration", year: "2025", icon: "shield" },
    { name: "NCCP coaching training", detail: "Cross-country skiing", by: "Coaching Association of Canada", year: "2025", icon: "ski" },
    { name: "Babysitting course", detail: "", by: "", year: "2023", icon: "heart" }
  ],
  education: [
    { name: "High school student, Alberta, Canada", detail: "Planning to study aerospace engineering" },
    { name: "Makerspace course", detail: "Circuitry and electrical fundamentals; home of the winglets research paper and its 3D-printed model" },
    { name: "Construction course", detail: "Safe and correct use of construction tools and machinery" }
  ],
  strengths: ["Teamwork and collaboration", "Clear communication", "Calm under pressure", "Attention to detail", "Time management", "Dependable work ethic", "Organization", "Technical aptitude", "Goal-oriented", "Positive attitude", "Multitasking", "Critical thinking"],

  /* Idea Lab: the 30 ideas written down on Nov 15, 2026, in their seven groups. live: true once a group has shipped.
     A live group's url is relative to the ideas page, or a full address for another site. */
  ideaLab: [
    { title: "Orbit & Space Watch", live: true, where: "NASA and ESA Data Projects", patchOf: "nasa-data", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/space-watch/",
      ideas: ["Satellite debris tracker", "Satellite collision simulator", "Space junk cleanup", "Space weather dashboard", "Exoplanet detection tool", "Planetary mapping tool", "Asteroid mining feasibility"] },
    { title: "Rocketry Lab", live: true, where: "MS Papers / Research", patchOf: "ms-papers", url: "../studies/", ideas: ["Model rocket design", "Rocket fuel comparison", "Reusable rocket study", "Rocket landing simulator"] },
    { title: "Greener Aviation", live: true, where: "MS Papers / Research", patchOf: "ms-papers", url: "../studies/paper/?paper=greener-aviation", ideas: ["Aircraft wing optimizer", "Electric aircraft concept", "Aircraft emissions calculator", "Airport noise mapping"] },
    { title: "Living in Space", live: true, where: "MS Papers / Research", patchOf: "ms-papers", url: "../studies/paper/?paper=living-in-space", ideas: ["Zero gravity experiment", "Microgravity plant growth", "Space food experiment", "Astronaut health monitor", "Spacesuit redesign"] },
    { title: "Off-World Base", id: "idea-off-world-base", ideas: ["Mars habitat prototype", "Moon base blueprint", "Mars rover prototype", "Lunar farming system", "Space radiation shielding"] },
    { title: "Small Spacecraft Mission", id: "idea-small-spacecraft", ideas: ["CubeSat mission design", "Solar sail prototype"] },
    { title: "Drone Systems", id: "idea-drone-systems", ideas: ["Drone delivery system", "Drone swarm simulation", "Autonomous landing system"] }
  ],

  /* Idea Lab, part two: ideas written down in December 2026, in three groups: eleven on Dec 4 and three paper ideas added on Dec 20
     (space weather, density altitude, GPS jamming). note: where an idea stands. */
  ideasMore: [
    { title: "Flight sim and air traffic control", ideas: [
      { t: "ATC readback trainer: practise VATSIM phraseology by voice, using Hot Mic's speech engine" },
      { t: "Pre-flight briefing board: METAR, TAF and NOTAMs for Alberta airports in the Flight Deck Suite" },
      { t: "Landing analysis from my Logbook data" } ] },
    { title: "Build and test", ideas: [
      { t: "Weather-satellite receiver", note: "Under way: the NEDAP Ground Station" },
      { t: "Alpha II flight computer: an altimeter and data logger" },
      { t: "High-altitude balloon mission, under Transport Canada's rules" },
      { t: "Desktop wind tunnel: 3D-printed, with smoke, to test winglet models" },
      { t: "Clinostat: plants grown in simulated weightlessness, for Living in Space" } ] },
    { title: "Research papers", ideas: [
      { t: "Mountain waves and turbulence over the Rockies", note: "Next" },
      { t: "ATC separation standards" },
      { t: "Space weather and aviation: what solar storms do to radio, navigation and polar routes" },
      { t: "Density altitude: why hot days and high airports lengthen a takeoff" },
      { t: "GPS jamming: what it does to an aircraft's navigation" },
      { t: "Aircraft icing, or bird strikes" } ] }
  ],

  /* "On the workbench": what is being worked on right now. state: "Building" | "Testing" | "Writing" | "Refining" | "In review" */
  bench: [
    { id: "nasa-data", spot: true, state: "Planning", text: "The parts chosen and the station's software written and tested on made-up data; the station itself is not built yet" },
    { id: "ms-papers", state: "Planning", text: "The next paper, on mountain waves and turbulence over the Rockies" },
    { id: "flight-deck-suite", state: "Testing", text: "Vantage: tests before its first public release through Flight Deck Manager" },
    { id: "hot-mic", state: "Testing", text: "Public testing: fixing what testers report" },
    { id: "glareshield", state: "Testing", text: "A second aircraft, an A350: its controls and lights checked one by one after its first flight on December 18" },
    { id: "airport-scenery", state: "In review", text: "Springbank (CYBW), in development: the airport layout in review, with the first buildings modelled" },
    { id: "winglets", state: "Building", text: "The 3D-printed wingtip display model, to go with the published paper" },
    { id: "project-alpha", state: "Designed", text: "Alpha I: design reviewed and the build manual written; a drop test of the main parachute comes before the first flight" }
  ],

  /* "What's new". Newest first. Flight Deck Suite releases are also read live from its catalog. */
  news: [
    { date: "2026-12-22", project: "Airport Scenery", text: "Airport Scenery Manager 0.1.0: a Windows app that installs, updates and removes the airports", url: "https://mcsyme11-byte.github.io/Airport-Scenery-Releases/" },
    { date: "2026-12-20", project: "MSFS 2024 Settings Recovery Guide", text: "A new project: a dated record of my simulator's settings and the tests behind them, with its own mission patch", url: "#p/settings-guide" },
    { date: "2026-12-18", project: "Preflight", text: "A new project: a Windows startup launcher, now in beta testing, with its own mission patch", url: "#p/preflight" },
    { date: "2026-12-18", project: "Glareshield", text: "Version 0.9.0: a second aircraft, an A350, makes its first flight with the panels", url: "#p/glareshield" },
    { date: "2026-12-18", project: "MS 3D Printing", text: "A new design in the gallery: two-colour name pegs for a cribbage board", url: "prints/" },
    { date: "2026-12-17", project: "NASA and ESA Data Projects", text: "Space events: a calendar of launches with a countdown, close asteroid passes, eclipses and the space station's visible passes", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/events/" },
    { date: "2026-12-17", project: "Simply Aerospace", text: "Website 4.1: a full rebuild with live diagrams, a Live from space page, guided flight plans and a Kids Zone", url: "https://mcsyme11-byte.github.io/SimplyAerospace/" },
    { date: "2026-12-12", project: "RAM ENVIRO Receipt Capture", text: "A new project: a receipt tool for Ram Environmental Consulting, from a phone photo to the company's books", url: "#p/receipt-capture" },
    { date: "2026-12-12", project: "NASA and ESA Data Projects", text: "NEDAP Ground Station: its own decoders, scheduler and upload written and tested, with the programs for the sky camera and the meteor radar", url: "https://github.com/mcsyme11-byte/NEDAP-NGS-Data" },
    { date: "2026-12-11", project: "Glareshield", text: "First flight with Glareshield running all five panels, with its own installer and updates", url: "#p/glareshield" },
    { date: "2026-12-07", project: "Glareshield", text: "Version 0.4.0: all five panels read and lit in tests on the real hardware, and a first build that shows the aircraft on the panels", url: "#p/glareshield" },
    { date: "2026-12-07", project: "NASA and ESA Data Projects", text: "NEDAP Ground Station: the station's software designed, its upload program written and tested, and the first build guide written", url: "https://github.com/mcsyme11-byte/NEDAP-NGS-Data" },
    { date: "2026-12-06", project: "MS 3D Printing", text: "Two new designs in the gallery: a tree funnel, and 1:100 miniatures of a lattice tower, hook ladder and platform", url: "prints/" },
    { date: "2026-12-06", project: "Glareshield", text: "A new project: my own panel software for Airbus cockpit hardware in Microsoft Flight Simulator 2024, with its own mission patch", url: "#p/glareshield" },
    { date: "2026-12-04", project: "MS Papers / Research", text: "Living in Space published, the seventh paper: what weightlessness does to a crew, its food, crops and spacesuits", url: "studies/paper/?paper=living-in-space" },
    { date: "2026-12-04", project: "NASA and ESA Data Projects", text: "The NEDAP Ground Station is under way: a receiving station of my own for weather satellites and the ISS, with its own patch", url: "patches/" },
    { date: "2026-12-04", project: "NASA and ESA Data Projects", text: "The solar system map: the planets, every near-Earth asteroid and comet, and the active spacecraft on one map", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/map/" },
    { date: "2026-12-04", project: "Portfolio", text: "Eleven more ideas in the Idea Lab, from an ATC readback trainer to a desktop wind tunnel", url: "ideas/" },
    { date: "2026-12-03", project: "MS Papers / Research", text: "The Rocketry Lab series published: four papers on model rocket design, propellants, reusable rockets and landing simulation", url: "studies/" },
    { date: "2026-12-02", project: "NASA and ESA Data Projects", text: "Learn: five short lessons with real data and a quiz each, a glossary, Compare worlds and a timeline of missions", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/learn/" },
    { date: "2026-12-02", project: "MS Papers / Research", text: "Greener Aviation published, and Studies is now an index of papers with search, a page for each paper and PDF downloads", url: "studies/" },
    { date: "2026-12-01", project: "Winglets Research Paper", text: "Revision 2 of the winglets paper: fact-checked against all fifteen sources, now read straight from the papers archive", url: "studies/paper/?paper=winglets-induced-drag" },
    { date: "2026-12-01", project: "MS Papers / Research", text: "A new project: a home for formal research papers, with its own mission patch", url: "patches/" },
    { date: "2026-11-29", project: "Portfolio", text: "Airport Scenery, VATSIM training, ATC Recordings and the A320 study each have a page of their own", url: "airport-scenery/" },
    { date: "2026-11-29", project: "MS 3D Printing", text: "The first design is in the gallery: a mini table, drawn automatically from its print file", url: "prints/" },
    { date: "2026-11-29", project: "MS 3D Printing", text: "A new project: an archive of 3D printing designs, with its own mission patch and gallery page", url: "prints/" },
    { date: "2026-11-25", project: "Project Alpha", text: "A smaller main parachute considered and turned down: the 50-inch stays", url: "alpha/" },
    { date: "2026-11-23", project: "Syme Skyworks", text: "IT support, snow shoveling and landscaping added, and the website rebuilt with a page for each service", url: "https://mcsyme11-byte.github.io/SymeSkyWorks/" },
    { date: "2026-11-20", project: "Hot Mic", text: "Hot Mic 0.5.9 released: a cleaner look, a redesigned Settings and easier updates", url: "https://mcsyme11-byte.github.io/HotMic-releases/" },
    { date: "2026-11-20", project: "Project Alpha", text: "Alpha I design review: flush fins and a 50-inch main parachute, re-checked by hand and in simulation", url: "alpha/" },
    { date: "2026-11-19", project: "Project Alpha", text: "Alpha I and Alpha II each have their own official mission patch", url: "alpha/" },
    { date: "2026-11-19", project: "NASA and ESA Data Projects", text: "Site search, keyboard shortcuts and a CHEOPS light curve of the exoplanet WASP-189 b", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/" },
    { date: "2026-11-19", project: "Project Alpha", text: "Build manual written for the first version of Alpha I", url: "alpha/" },
    { date: "2026-11-18", project: "Project Alpha", text: "Alpha I redesigned after a review: new motor, resized recovery, and a budget", url: "alpha/" },
    { date: "2026-11-18", project: "Winglets Research Paper", text: "The paper and its seven CAD wingtips can now be read on the Studies page", url: "studies/" },
    { date: "2026-11-18", project: "NASA and ESA Data Projects", text: "Space Weather now updates itself with a scheduled data job", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/space-weather/" },
    { date: "2026-11-17", project: "NASA and ESA Data Projects", text: "Orbit & Space Watch is live: Orbit Watch, Space Weather, Exoplanets and Planetary Maps", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/space-watch/" },
    { date: "2026-11-17", project: "All projects", text: "Six projects adopted their mission patches as official logos" },
    { date: "2026-11-17", project: "Hot Mic", text: "Hot Mic 0.5.8 released, with the new logo", url: "https://mcsyme11-byte.github.io/HotMic-releases/" },
    { date: "2026-11-17", project: "Simply Aerospace", text: "Website 3.0: a full redesign in the shared look, with the mission patch as its logo", url: "https://mcsyme11-byte.github.io/SimplyAerospace/" },
    { date: "2026-11-17", project: "Syme Skyworks", text: "Website redesigned around the new logo", url: "https://mcsyme11-byte.github.io/SymeSkyWorks/" },
    { date: "2026-11-16", project: "NASA and ESA Data Projects", text: "Renamed to NASA and ESA Data Projects, with ESA data, Sky Finder and the Spacecraft map", url: "https://mcsyme11-byte.github.io/NASA-ESA-Data-and-API-Projects/" },
    { date: "2026-11-16", project: "Portfolio", text: "This portfolio went live" },
    { date: "2026-11-15", project: "Hot Mic", text: "Hot Mic 0.5.7: public testing begins, with a built-in Report a problem page", url: "https://mcsyme11-byte.github.io/HotMic-releases/" },
    { date: "2026-11-10", project: "Flight Deck Suite", text: "First public release, with its own website and downloads", url: "https://mcsyme11-byte.github.io/Flight-Suite-Releases/" },
    { date: "2026-11-07", project: "Airport Scenery", text: "Research started for Springbank (CYBW) and Red Deer (CYQF)" }
  ],

  /* Patches of builds inside a project, shown in the patch gallery after their project.
     official: the project's repo has adopted the patch (Alpha I and Alpha II: Project-Alpha, brand/, Nov 19, 2026).
     NGS: drawn here Dec 4, 2026 and adopted by NEDAP-NGS-Data (brand/) the same day. */
  buildPatches: [
    { after: "project-alpha", official: true, id: "alpha-i", title: "Alpha I", tagline: "Project Alpha's current build: a 3-inch rocket on an I-class motor", status: "current",
      patchImage: "brand/patches/alpha-i-patch.svg", markImage: "brand/patches/alpha-i-mark.svg", thumbImage: "brand/patches/thumb/alpha-i-232.png", link: "alpha/", linkText: "Open the build log" },
    { after: "project-alpha", official: true, id: "alpha-ii", title: "Alpha II", tagline: "Project Alpha's next build, an early concept: 4-inch, K-class motor", status: "idea",
      patchImage: "brand/patches/alpha-ii-patch.svg", markImage: "brand/patches/alpha-ii-mark.svg", thumbImage: "brand/patches/thumb/alpha-ii-232.png", link: "alpha/", linkText: "Open the build log" },
    { after: "nasa-data", official: true, id: "ngs", title: "NEDAP Ground Station", tagline: "A receiving station of my own for weather satellites and the ISS, part of NASA and ESA Data Projects", status: "current",
      patchImage: "brand/patches/ngs-patch.svg", markImage: "brand/patches/ngs-mark.svg", thumbImage: "brand/patches/thumb/ngs-232.png", link: "#p/nasa-data", linkText: "Open NASA and ESA Data Projects" }
  ],

  /* Live data read from Malcolm's own public sites (same website, so no keys are needed). */
  live: {
    flight: "/flight/data.json",
    flightPage: "/flight/",
    asteroids: "/NASA-ESA-Data-and-API-Projects/asteroid-tracker/data/soon.json",
    asteroidPage: "/NASA-ESA-Data-and-API-Projects/asteroid-tracker/",
    catalog: "/Flight-Suite-Releases/catalog.json",
    catalogPage: "/Flight-Suite-Releases/",
    /* The 3D prints page: the list and pictures the 3D-Printing-Files repository publishes (its dev/gallery/ has the format). */
    prints: "/3D-Printing-Files/gallery/index.json",
    printsBase: "/3D-Printing-Files/gallery/",
    printsFiles: "https://github.com/mcsyme11-byte/3D-Printing-Files/tree/main/designs/",
    /* The Studies page: the papers the Research-Papers repository publishes (its dev/papers/build_papers.py has the format). */
    papers: "/Research-Papers/papers/index.json",
    papersBase: "/Research-Papers/"
  }

};
