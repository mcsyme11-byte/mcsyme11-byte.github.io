# Malcolm Syme · Portfolio · © 2026 Malcolm Syme · mcsyme11@gmail.com
"""Text and drawings for the portfolio's later pages: Project Alpha, Studies, Flight log, Lessons and Admissions.

Imported by dev/build_pages.py. Everything here is written for visitors, in Malcolm Syme's own voice.
Public site: no town, school, grade, club or employer names, and no launch-site location.
Project Alpha figures come from the Project Alpha repository (alpha-i/README.md, SIMULATION.md and
math/results.json, first version, Nov 18-19, 2026); each calculation shown was re-checked. The launch site,
purchasing details, the propellant mix and ejection-charge amounts are left out.
"""

ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 8h9M8 4l4 4-4 4"/></svg>'


def hero(eyebrow, h1, lede, extra=""):
    return f"""    <section class="cs-hero pg-hero">
      <div class="wrap">
        <p class="eyebrow reveal">{eyebrow}</p>
        <h1 class="reveal">{h1}</h1>
        <p class="lede reveal">{lede}</p>
        {extra}
      </div>
    </section>"""


def more(text, href):
    """One plain link under a section. Page-to-page links live in the footer's pager (dev/shared.py)."""
    return f'<p class="band-more reveal"><a class="xp-link" href="{href}">{text}{ARROW}</a></p>'


def strip(inner, label, cls=""):
    """A row that scrolls sideways and snaps, with previous and next buttons (assets/media.js)."""
    return (f'<div class="strip-wrap reveal"><div class="strip {cls}" tabindex="0" role="group" aria-label="{label}">{inner}</div>'
            '<div class="strip-nav"><button type="button" data-dir="-1" aria-label="Previous">'
            '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H4M8 4L4 8l4 4"/></svg></button>'
            '<span class="strip-count" aria-hidden="true"></span>'
            f'<button type="button" data-dir="1" aria-label="Next">{ARROW}</button></div></div>')


# ---------------------------------------------------------------------------------------------------------
# Project Alpha
# ---------------------------------------------------------------------------------------------------------
# Dimensions in millimetres, from the Project Alpha repository (alpha-i/README.md and alpha-i/SIMULATION.md, first version
# after the design review of Nov 20, 2026). When the design changes there, change them here.
NOSE, BAY1, BAY2, FINCAN, R = 337, 430, 200, 520, 40
TOTAL = NOSE + BAY1 + BAY2 + FINCAN            # 1487
FIN_ROOT, FIN_TIP, FIN_H, FIN_SWEEP, FIN_AFT = 130, 65, 70, 32.5, 0     # the root ends flush with the airframe
MOUNT_LEN, MOUNT_R, MOUNT_AFT = 250, 29, 5                                # the mount stands 5 mm proud of the aft end


def rocket_svg():
    cy = 190                                  # centre line
    x0 = 60                                   # nose tip
    top, bot = cy - R, cy + R
    xa, xb, xc, xe = x0 + NOSE, x0 + NOSE + BAY1, x0 + NOSE + BAY1 + BAY2, x0 + TOTAL
    fr1 = xe - FIN_AFT                        # fin root, aft end
    fr0 = fr1 - FIN_ROOT                      # fin root, forward end
    ft0 = fr0 + FIN_SWEEP
    ft1 = ft0 + FIN_TIP
    mx1 = xe + MOUNT_AFT
    mx0 = mx1 - MOUNT_LEN

    def dim(xl, xr, y, text):
        m = (xl + xr) / 2
        return (f'<g class="rk-dim"><path d="M{xl} {y - 6}V{y + 6}M{xr} {y - 6}V{y + 6}M{xl} {y}H{xr}"/>'
                f'<text x="{m}" y="{y + 22}" text-anchor="middle">{text}</text></g>')

    def tag(n, x, y):
        return f'<g class="rk-tag"><circle cx="{x}" cy="{y}" r="13"/><text x="{x}" y="{y + 4.5}" text-anchor="middle">{n}</text></g>'

    nose = f'M{x0} {cy} Q{x0 + NOSE * .55} {top - 2} {xa} {top} V{bot} Q{x0 + NOSE * .55} {bot + 2} {x0} {cy}Z'
    fin_up = f'M{fr0} {top} L{ft0} {top - FIN_H} L{ft1} {top - FIN_H} L{fr1} {top}Z'
    fin_dn = f'M{fr0} {bot} L{ft0} {bot + FIN_H} L{ft1} {bot + FIN_H} L{fr1} {bot}Z'
    # Parachutes drawn as packed bundles; electronics as a sled.
    main = f'<rect class="rk-chute" x="{xa + 70}" y="{cy - 27}" width="290" height="54" rx="27"/>'
    drogue = f'<rect class="rk-chute" x="{xc + 26}" y="{cy - 18}" width="120" height="36" rx="18"/>'
    sled = f'<rect class="rk-elec" x="{xb + 40}" y="{cy - 20}" width="120" height="40" rx="4"/>' \
           f'<path class="rk-elec-l" d="M{xb + 56} {cy - 8}h86M{xb + 56} {cy + 2}h62M{xb + 56} {cy + 12}h74"/>'
    return f"""<svg class="rocket" viewBox="0 0 {x0 * 2 + TOTAL} 436" role="img" aria-label="Side view of Alpha I, drawn to scale: nose cone, main parachute bay, avionics bay and fin can with the drogue parachute, three fins and a 54 millimetre motor mount.">
  <path class="rk-axis" d="M{x0 - 30} {cy}H{xe + 30}"/>
  <path class="rk-fin" d="{fin_up}"/><path class="rk-fin" d="{fin_dn}"/>
  <path class="rk-fin rk-fin-mid" d="M{fr0} {cy - 3}H{fr1}V{cy + 3}H{fr0}Z"/>
  <rect class="rk-mount" x="{mx0}" y="{cy - MOUNT_R}" width="{MOUNT_LEN}" height="{MOUNT_R * 2}" rx="2"/>
  <path class="rk-body" d="{nose}"/>
  <rect class="rk-body" x="{xa}" y="{top}" width="{BAY1}" height="{R * 2}"/>
  <rect class="rk-body" x="{xb}" y="{top}" width="{BAY2}" height="{R * 2}"/>
  <rect class="rk-body" x="{xc}" y="{top}" width="{FINCAN}" height="{R * 2}"/>
  <path class="rk-join" d="M{xa} {top}V{bot}M{xb} {top}V{bot}M{xc} {top}V{bot}"/>
  {main}{drogue}{sled}
  {tag(1, x0 + 120, top - 34)}{tag(2, xa + 215, top - 34)}{tag(3, xb + 100, top - 34)}{tag(4, xc + 86, top - 34)}{tag(5, ft0 + 30, top - FIN_H - 26)}{tag(6, mx0 + 150, cy)}
  {dim(x0, xa, bot + 118, f'{NOSE} mm')}{dim(xa, xb, bot + 118, f'{BAY1} mm')}{dim(xb, xc, bot + 118, f'{BAY2} mm')}{dim(xc, xe, bot + 118, f'{FINCAN} mm')}
  {dim(x0, xe, bot + 160, f'{TOTAL:,} mm overall · 79 mm diameter')}
</svg>"""


def profile_svg():
    # Flight profile of the first version after the design review: time (s) against height above ground (m).
    # Apogee, descent speeds and flight time are OpenRocket's; the points between come from the hand method
    # (certified thrust curve, 0.5 ms steps) with its drag set so the apogee matches.
    W, H, L, B, T = 1000, 420, 70, 52, 30
    tmax, hmax = 118.0, 1100.0
    X = lambda t: L + (W - L - 20) * t / tmax
    Y = lambda h: H - B - (H - B - T) * h / hmax
    # Ascent: a smooth curve through lift-off, burnout and apogee; descent in two straight legs.
    pts = [(0, 0), (1.1, 51), (2.25, 205), (4.5, 513), (7, 751), (10, 928), (12.5, 1000), (14.2, 1013)]
    P = [(X(t), Y(h)) for t, h in pts]
    d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
    for i in range(len(P) - 1):                # a smooth curve through the points (Catmull-Rom as Bézier segments)
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    d += f" L{X(56):.1f} {Y(244):.1f} L{X(110):.1f} {Y(0):.1f}"
    marks = [(0, 0, "Lift-off", "end", -10, -12), (2.25, 205, "Burnout · 2.3 s", "start", 14, 6), (14.2, 1013, "Apogee · 14.2 s", "start", 14, -10),
             (56, 244, "Main parachute · 244 m", "end", -10, 26), (110, 0, "Landing · 110 s", "end", 4, -34)]
    grid = "".join(f'<path class="pf-grid" d="M{L} {Y(h):.1f}H{W - 20}"/><text class="pf-ax" x="{L - 10}" y="{Y(h) + 4:.1f}" text-anchor="end">{h:,} m</text>'
                   for h in (0, 250, 500, 750, 1000))
    ticks = "".join(f'<text class="pf-ax" x="{X(t):.1f}" y="{H - B + 24}" text-anchor="middle">{t} s</text>' for t in (0, 25, 50, 75, 100))
    dots = "".join(f'<circle class="pf-dot" cx="{X(t):.1f}" cy="{Y(h):.1f}" r="5"/><text class="pf-lab" x="{X(t) + dx:.1f}" y="{Y(h) + dy:.1f}" text-anchor="{a}">{n}</text>'
                   for t, h, n, a, dx, dy in marks)
    drogue = f'<text class="pf-leg" x="{X(36):.1f}" y="{Y(640):.1f}" text-anchor="start">Under the drogue: 18 m/s</text>'
    main = f'<text class="pf-leg" x="{X(68):.1f}" y="{Y(300):.1f}" text-anchor="start">Under the main: 4.5 m/s</text>'
    return f"""<svg class="profile" viewBox="0 0 {W} {H}" role="img" aria-label="Simulated flight profile: 205 metres at motor burnout after 2.3 seconds, 1,013 metres at apogee after 14.2 seconds, main parachute at 244 metres, landing after 110 seconds.">
  {grid}{ticks}
  <path class="pf-line" d="{d}"/>
  {dots}{drogue}{main}
</svg>"""


def mcard(n, title, why, lines, result, note=""):
    body = "".join(f'<p class="mc-eq">{x}</p>' for x in lines)
    return (f'<article class="mcard"><span class="mc-n">{n:02d}</span><h3>{title}</h3><p class="mc-why">{why}</p>{body}'
            f'<p class="mc-res">{result}</p>' + (f'<p class="mc-note">{note}</p>' if note else "") + "</article>")


MATH = "".join([
    mcard(1, "The air at the launch site", "The design case is a club field at 800 m above sea level on a cold spring day, −5 °C. Cold air is dense air, and that means more drag.",
          ["P = 101,325 × (1 − 0.0065 × 800 ÷ 288.15)<sup>5.256</sup> = 92,076 Pa", "ρ = P ÷ (R × T) = 92,076 ÷ (287.058 × 268.15)"],
          "ρ = 1.196 kg/m³", "Speed of sound: 328 m/s."),
    mcard(2, "How efficient the motor is", "Specific impulse is a motor's fuel economy: thrust delivered per unit of propellant. The data comes from the motor's certification.",
          ["I<sub>sp</sub> = I<sub>total</sub> ÷ (m<sub>prop</sub> × g) = 492.3 ÷ (0.230 × 9.807)", "v<sub>e</sub> = I<sub>sp</sub> × g = 218.3 × 9.807"],
          "I<sub>sp</sub> = 218 s · v<sub>e</sub> = 2,140 m/s", "A 54 mm I-class motor: 491 N·s, 218 N average thrust, 2.3 s burn."),
    mcard(3, "Leaving the rail", "A rocket has to be moving fast enough for its fins to work before it leaves the launch rail.",
          ["TWR = T ÷ (m × g) = 218.6 ÷ (2.602 × 9.807)", "Limit: at least 5", "Rail exit, stepped through the thrust curve on a 1.83 m rail"],
          "TWR 8.6 · 17.5 m/s off the rail", "Above the 15 m/s the design must reach. The simulation gives 17.6 m/s."),
    mcard(4, "The rocket equation", "Tsiolkovsky's equation gives the speed the motor could add with no gravity and no air.",
          ["Δv = v<sub>e</sub> × ln(m<sub>0</sub> ÷ m<sub>1</sub>) = 2,140 × ln(2.602 ÷ 2.372)", "Ideal Δv = 198 m/s", "Gravity and drag take 37 m/s"],
          "161 m/s at burnout (Mach 0.49)", "The flight stays well below the speed of sound."),
    mcard(5, "Staying pointed the right way", "The centre of pressure has to sit behind the centre of gravity, by one to two body diameters.",
          ["Centre of gravity: 964 mm from the nose tip", "Centre of pressure (Barrowman): 1,074 mm", "Margin = (1,074 − 964) ÷ 79.4"],
          "1.4 calibres", "Inside the 1.0 to 2.0 limit, with the motor loaded. The simulation gives 1.41."),
    mcard(6, "Maximum dynamic pressure", "Max-Q is the moment the air pushes hardest on the airframe, just before burnout.",
          ["q = ½ × ρ × v² = 0.5 × 1.173 × 162.4²", "Fin flutter speed: 618 m/s"],
          "15.5 kPa at 193 m", "The fins would flutter at about four times the rocket's top speed."),
    mcard(7, "Sizing the drogue", "The small parachute opens at apogee and brings the rocket down fast, so it doesn't drift far.",
          ["v = √(2 × m × g ÷ (ρ × C<sub>d</sub> × A))", "A = π × 0.229² = 0.164 m² (18 in)", "v = √(2 × 2.372 × 9.807 ÷ (1.166 × 0.75 × 0.164))"],
          "18-inch drogue · 18 m/s", "Sized with a cautious drag coefficient of 0.75."),
    mcard(8, "Sizing the main", "The main parachute opens at 244 m (800 ft) and slows the rocket to a gentle landing.",
          ["A = π × 0.635² = 1.267 m² (50 in)", "v = √(2 × 2.372 × 9.807 ÷ (1.196 × 1.5 × 1.267)) = 4.5 m/s", "KE = ½ × m × v² = 0.5 × 2.372 × 4.52²"],
          "50-inch main · 4.5 m/s · 24 J", "Under the 6 m/s landing limit, at the canopy's published drag coefficient of 1.5. A drop test before the first flight must show at least 0.85."),
])

PARTS = [("1", "Nose cone", "Plastic ogive, 337 mm"), ("2", "Main parachute bay", "Holds the 50-inch main parachute"),
         ("3", "Avionics bay", "Altimeter, battery and switch in a fibreglass coupler"), ("4", "Fin can", "The drogue, the fins and the motor mount"),
         ("5", "Fins", "Three, cut from 3.2 mm G10 fibreglass, ending flush with the tail"), ("6", "Motor mount", "54 mm tube, 250 mm long")]

LOG = [("done", "June 2026", "The idea, and a first design", "A long-term rocketry program, starting with a rocket to learn on. The first design was a 4-inch rocket, now the Alpha II concept."),
       ("done", "June 2026", "Alpha I drawn and simulated", "A smaller 3-inch first build, worked by hand and flown in OpenRocket."),
       ("done", "July 2026", "Parts researched", "Every component matched to a real part and priced. Nothing bought."),
       ("done", "November 18, 2026", "A review that changed the design", "Checked against certification data, the motor figures in my hand calculations were wrong and the simulated motor was out of production. A new motor was chosen and the recovery resized."),
       ("done", "November 18, 2026", "First version, designed to a budget", "Pricing every part and itemising every mass changed the airframe, the nose cone, the parachutes and the fins. The hand calculation, now a script, agrees with the simulation within 4%."),
       ("done", "November 19, 2026", "Build manual written", "The step-by-step build, rewritten for the first version."),
       ("done", "November 19, 2026", "Open questions researched", "The certification route is confirmed. The parachutes are sold with about twice the drag the recovery had assumed, and next season's launch dates are not out yet."),
       ("done", "November 20, 2026", "The design review", "The whole design was checked against the four limits once more. The fins now end flush with the airframe, where the whole root has something to bond to, and a 50-inch main parachute replaced the 60-inch one, which would have left almost no room in its bay. Re-run by hand and in simulation, the rocket is lighter and flies to 1,013 m."),
       ("done", "November 20, 2026", "Build manual follows the review", "Forty-one steps, with a drop test of the main parachute added before the first flight."),
       ("done", "November 25, 2026", "A smaller parachute, turned down", "A 40-inch main would pack more easily, but it meets the landing limit only if its drag is within 13% of a figure nobody publishes. The 50-inch passes with room to spare, so it stays."),
       ("now", "In progress", "Parts", "The parts list is settled. Nothing has been bought yet."),
       ("next", "January 2027", "Build", "Airframe, fin can, avionics bay and recovery harness."),
       ("next", "Before the first flight", "Drop test", "The main parachute is dropped with a known weight to measure its drag, the one number the landing depends on that no maker publishes."),
       ("next", "Spring 2027", "First flight", "Planned for a club launch in Alberta, once certification and launch authorization are in place."),
       ("next", "Later", "Alpha II", "A larger 4-inch build, using what Alpha I teaches.")]

BUILDS = [("project-alpha", "Project Alpha", "The program", "A long-term rocketry program. Each rocket is designed from first principles, checked in simulation and documented from the first equation to the flight."),
          ("alpha-i", "Alpha I", "Current build", "A 3-inch rocket on a 54 mm I-class motor, kept subsonic and simple so the first flight is a clean, reliable one."),
          ("alpha-ii", "Alpha II", "Early concept", "A 4-inch fibreglass rocket on a K-class motor, for about 3,000 m. It was the program's first design, set aside for the smaller Alpha I.")]

ALPHA = hero("Project Alpha · Build log", "Alpha I: a rocket designed from the math up.",
             "A 3-inch rocket with two-stage parachute recovery, worked out by hand, checked in simulation and priced to a budget before a single part is bought.",
             '<div class="revnote reveal"><span class="rev-dot"></span><b>First version · designed and simulated</b><span>Nothing bought or built yet · Updated November 29, 2026</span></div>') + f"""
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The program</h2><span class="aside">One program, two builds, three patches</span></div>
        <div class="builds">{"".join(f'<article class="build reveal"><img src="../brand/patches/thumb/{k}-232.png" width="116" height="116" alt="{n} mission patch"><div><span class="p-label">{tag_}</span><h3>{n}</h3><p>{d}</p></div></article>' for k, n, tag_, d in BUILDS)}</div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The rocket</h2><span class="aside">Alpha I, drawn to scale from the design file</span></div>
        <div class="rocket-fig reveal">{rocket_svg()}</div>
        <ol class="rk-legend reveal">{"".join(f'<li><span>{n}</span><div><b>{t}</b><small>{d}</small></div></li>' for n, t, d in PARTS)}</ol>
        <dl class="tiles six reveal">
          <div class="tile"><dt>Length</dt><dd>1.49 m</dd><span class="note">nose tip to tail</span></div>
          <div class="tile"><dt>Diameter</dt><dd>79 mm</dd><span class="note">3-inch phenolic tube</span></div>
          <div class="tile"><dt>Lift-off mass</dt><dd>2.60 kg</dd><span class="note">itemised estimate</span></div>
          <div class="tile"><dt>Motor</dt><dd>I-class</dd><span class="note">54 mm, 491 N·s</span></div>
          <div class="tile"><dt>Recovery</dt><dd>2 stage</dd><span class="note">18 in drogue, 50 in main</span></div>
          <div class="tile"><dt>Simulated apogee</dt><dd>1,013 m</dd><span class="note">3,323 ft above ground</span></div>
        </dl>
      </div>
    </section>

    <section class="section" id="math">
      <div class="wrap">
        <div class="shead reveal"><h2>Flight math</h2><span class="aside">First version · eight cards</span></div>
        {strip(MATH, "Flight mathematics, eight cards", "deck")}
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The flight, second by second</h2><span class="aside">Simulated, not yet flown</span></div>
        <div class="profile-fig reveal">{profile_svg()}</div>
        <dl class="tiles reveal">
          <div class="tile"><dt>Top speed</dt><dd>162 m/s</dd><span class="note">Mach 0.50</span></div>
          <div class="tile"><dt>Peak load</dt><dd>9.4 g</dd><span class="note">during the burn</span></div>
          <div class="tile"><dt>Landing</dt><dd>4.5 m/s</dd><span class="note">under the 50-inch main</span></div>
          <div class="tile"><dt>Whole flight</dt><dd>110 s</dd><span class="note">just under two minutes</span></div>
        </dl>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>Four limits every design must pass</h2><span class="aside">A design that misses one is not ready to build</span></div>
        <dl class="tiles reveal">
          <div class="tile"><dt>Stability</dt><dd>1.41</dd><span class="note">limit: 1.0 to 2.0 calibres</span></div>
          <div class="tile"><dt>Thrust to weight</dt><dd>8.6</dd><span class="note">limit: at least 5</span></div>
          <div class="tile"><dt>Rail exit</dt><dd>17.6 m/s</dd><span class="note">limit: about 15 m/s</span></div>
          <div class="tile"><dt>Landing speed</dt><dd>4.5 m/s</dd><span class="note">limit: 6 m/s or less</span></div>
        </dl>
        <p class="fine reveal">Checked two ways: by hand and in OpenRocket. The two agree within 4%, and the simulation was re-run with every estimated mass 10% heavier and 10% lighter. One number is still to be proven: the main parachute's drag, which a drop test must confirm before the first flight.</p>
      </div>
    </section>

    <section class="section">
      <div class="wrap narrow">
        <div class="shead reveal"><h2>Build log</h2><span class="aside">Done, in progress, next</span></div>
        <ol class="blog">{"".join(f'<li class="reveal {s}"><span class="bl-when">{w}</span><div><h3>{t}</h3><p>{d}</p></div></li>' for s, w, t, d in LOG)}</ol>
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# Studies
# ---------------------------------------------------------------------------------------------------------
TIPS = [("tip1", "Plain tip", "Control, no device", "5 mm cap"), ("tip2", "Wingtip fence", "Airbus A320 family", "21 mm above, 14 mm below"),
        ("tip3", "Blended winglet", "Boeing 737NG · 2.4 m (8 ft) long", "70 mm tall"), ("tip4", "Sharklet", "Airbus A320 family · 2.4 m tall", "69 mm tall"),
        ("tip5", "Raked wingtip", "Boeing 777-300ER · 1.98 m extension", "57 mm extension"),
        ("tip6", "Split Scimitar", "Boeing 737NG · lower strake added", "70 mm tall, 21 mm strake"),
        ("tip7", "A350 winglet", "Airbus A350 · about 4.4 m tall", "126 mm tall")]

# The paper's pages come from the Research-Papers repository's published list (assets/pages.js fills the strip);
# the fallback below shows only if that list can't be read.
SEARCH_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>'
BACK_ARROW = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M13 8H4M8 4L4 8l4 4"/></svg>'
PAPERS_REPO = "https://github.com/mcsyme11-byte/Research-Papers"

# The index: one row per paper, drawn by assets/pages.js from the list the Research-Papers repository publishes.
STUDIES = hero("Studies", "Research, written down properly.",
               "Formal research papers, each answering one question from published sources with every claim cited and checked, and the flight mathematics behind my rocket.") + f"""
    <section class="section" id="papers">
      <div class="wrap">
        <div class="shead reveal"><h2>The papers</h2><span class="aside">In order of number</span></div>
        <div class="pc-tools" id="pc-tools" hidden>
          <label class="search">{SEARCH_ICON}<span class="sr">Search the papers</span><input type="search" id="pq" placeholder="Search by title, topic or number" autocomplete="off"></label>
          <p class="pc-count" id="pc-count" aria-live="polite"></p>
        </div>
        <div class="pc-list" id="pc-list"></div>
        <p class="pc-none" id="pc-none" hidden>No paper matches “<span id="pc-none-q"></span>”. <button type="button" id="pc-clear">Clear the search</button></p>
        <p class="fine" id="pc-wait"><span>The papers are loading from their archive.</span> <a href="{PAPERS_REPO}" target="_blank" rel="noopener">They are also on GitHub</a>.</p>
      </div>
    </section>

    <section class="section" id="alpha-math">
      <div class="wrap narrow">
        <div class="shead reveal"><h2>Alpha I flight mathematics</h2><span class="aside">Working paper · Revision 3, November 2026</span></div>
        <div class="prose">
          <p class="reveal big">Before any part of my rocket is built, its flight is worked out on paper: the air at the launch site, the motor, the speed off the rail, the rocket equation, stability, the load on the airframe and the size of each parachute.</p>
          <p class="reveal">This is the third revision. A review found wrong motor data in the first, so the calculation was rewritten as a script built on the motor's certified thrust curve; the third follows a design review that moved the fins and changed the main parachute. Its results agree with the OpenRocket simulation within 4%. The worked calculations are laid out as cards on the Project Alpha page.</p>
        </div>
        {more("Open the Alpha I flight math", "../alpha/#math")}
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# One paper (studies/paper/?paper=<folder name>): the shell is filled in by assets/pages.js from the same list.
# The blocks marked data-only belong to one paper and stay hidden on every other (the winglets paper's model).
# STUDIES_INDEX is the link back to the index; dev/build_pages.py fills it in after moving the page one level down.
# ---------------------------------------------------------------------------------------------------------
PAPER = f"""    <section class="cs-hero pg-hero pv-hero">
      <div class="wrap">
        <div>
          <a class="pv-back" href="STUDIES_INDEX">{BACK_ARROW}All papers</a>
          <p class="eyebrow" id="pv-eyebrow">Research paper</p>
          <h1 id="pv-title">&nbsp;</h1>
          <p class="lede" id="pv-sub"></p>
          <p class="pv-facts" id="pv-facts"><span>The paper is loading from its archive.</span> <a href="{PAPERS_REPO}" target="_blank" rel="noopener">It is also on GitHub</a>.</p>
          <div class="hero-actions" id="pv-actions"></div>
        </div>
        <div class="pv-cover" id="pv-cover" hidden></div>
      </div>
    </section>
    <section class="section" data-pv hidden>
      <div class="wrap narrow">
        <div class="shead"><h2>Abstract</h2><span class="aside">What the paper asks, and what it finds</span></div>
        <div class="prose" id="pv-abs"></div>
        <ul class="paper-kw" id="pv-kw"></ul>
      </div>
    </section>
    <section class="section" data-only="winglets-induced-drag" hidden>
      <div class="wrap">
        <div class="shead reveal"><h2>At a glance</h2><span class="aside">The figures the paper rests on</span></div>
        <dl class="tiles six reveal">
          <div class="tile"><dt>Fuel saved</dt><dd>3.5–5.5%</dd><span class="note">typical for winglets</span></div>
          <div class="tile"><dt>Induced drag</dt><dd>−20%</dd><span class="note">NASA KC-135 tests, 1979–80</span></div>
          <div class="tile"><dt>Lift-to-drag</dt><dd>+7%</dd><span class="note">same flight tests</span></div>
          <div class="tile"><dt>References</dt><dd>15</dd><span class="note">NASA, Airbus, Boeing, more</span></div>
          <div class="tile"><dt>Pages</dt><dd>14</dd><span class="note">with worked examples</span></div>
          <div class="tile"><dt>Model scale</dt><dd>1:35</dd><span class="note">seven wingtips</span></div>
        </dl>
        <div class="study-top pv-model">
          <div class="prose">
            <p class="reveal big">The second half of the paper applies the research.</p>
            <p class="reveal">I designed a 1:35 scale display model in CAD: one wing section and seven wingtips that swap by hand, each sized from the published figures and made to fit a 180 mm print bed.</p>
          </div>
          <div class="eq reveal">
            <span class="p-label">The equation at the centre of it</span>
            <p class="eq-main">C<sub>Di</sub> = C<sub>L</sub>² ÷ (π × AR × e)</p>
            <p>Induced drag falls when the aspect ratio <i>AR</i> or the span efficiency <i>e</i> rises. Winglets work on both.</p>
            <p class="eq-ex">Worked example, A320-sized wing: raising <i>e</i> from 0.80 to 0.88 cuts induced drag by about 9%.</p>
          </div>
        </div>
      </div>
    </section>
    <section class="section" data-pv hidden>
      <div class="wrap">
        <div class="shead"><h2>Read the paper</h2><span class="aside" id="pv-count"></span></div>
        {strip("", "Every page of the paper", "paper")}
      </div>
    </section>
    <section class="section" data-only="winglets-induced-drag" hidden>
      <div class="wrap">
        <div class="shead reveal"><h2>The seven wingtips</h2><span class="aside">Rendered from my CAD files</span></div>
        <div class="tips">{"".join(f'<figure class="wtip reveal"><img src="../assets/studies/winglets/{f}.webp" width="560" height="560" loading="lazy" alt="{n}, rendered from the CAD model"><figcaption><b>{n}</b><span>{b}</span><small>Model: {m}</small></figcaption></figure>' for f, n, b, m in TIPS)}
          <figure class="wtip wtip-note reveal"><figcaption><b>One wing, seven answers</b><span>Each tip slides into the same wing section on a 2 mm tongue with 0.2 mm of clearance, so the designs can be compared on equal terms.</span></figcaption></figure>
        </div>
      </div>
    </section>
    <section class="section" data-pv hidden>
      <div class="wrap">
        <div class="shead"><h2>Files and links</h2><span class="aside">The PDF, and where the paper lives</span></div>
        <p class="pv-links" id="pv-links"></p>
      </div>
    </section>
    <section class="section" id="pv-more-sec" hidden>
      <div class="wrap">
        <div class="shead"><h2>More papers</h2><span class="aside"><a href="STUDIES_INDEX">See them all</a></span></div>
        <ul class="pv-more" id="pv-more"></ul>
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# Flight log (drawn in the browser by assets/pages.js from Logbook's public data)
# ---------------------------------------------------------------------------------------------------------
FLIGHTS = hero("Flight log", "Every flight, logged by software I designed.",
               "I fly airliners in Microsoft Flight Simulator 2024 on VATSIM, a network with live air traffic control. Logbook, one of my own apps, records each flight by itself. This page is drawn from its public data.") + f"""
    <section class="section">
      <div class="wrap">
        <dl class="tiles six reveal" id="fl-tiles"></dl>
        <p class="fine fl-wait" id="fl-wait">Reading the logbook…</p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>Where I've flown</h2><span class="aside" id="fl-map-note">Every route, as the crow flies</span></div>
        <div class="fl-map reveal" id="fl-map"></div>
        <div class="fl-hubs reveal" id="fl-hubs"></div>
        {more("Watch a flight live on Share my flight", "/flight/")}
      </div>
    </section>
    <section class="section">
      <div class="wrap two-col fl-two">
        <div>
          <div class="shead reveal"><h2>Landings</h2><span class="aside">Feet per minute at touchdown; lower is smoother</span></div>
          <div class="fl-trend reveal" id="fl-trend"></div>
          <div class="fl-grades reveal" id="fl-grades"></div>
        </div>
        <div>
          <div class="shead reveal"><h2>Records</h2><span class="aside">Personal bests</span></div>
          <ul class="fl-records reveal" id="fl-records"></ul>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap narrow">
        <div class="shead reveal"><h2>The fleet</h2><span class="aside">Hours by aircraft</span></div>
        <ul class="fl-fleet reveal" id="fl-fleet"></ul>
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# Lessons learned (facts from each project's history file)
# ---------------------------------------------------------------------------------------------------------
LESSON_LIST = [
    ("Flight Deck Suite", "October 29, 2026", "The day the simulator stopped twice",
     "With the first version of my camera app connected, the simulator stopped twice, and its Safe Mode then switched every add-on off. Tested one at a time, every request passed. The likeliest cause was timing: asking for too much while a flight was still loading.",
     "Nothing that talks to the simulator reaches the PC untried. Each request runs first in a small test program, a new app's first run is a watched test and never a real flight, and an app that loses the simulator stops and waits. The next version passed a 12-hour soak test."),
    ("Flight Deck Suite", "Fall 2026", "A logbook that counted the menus",
     "Real flights showed time spent in the simulator's menus being logged as flying, and one stutter could cut a long flight in two.",
     "I had the way sessions work rebuilt so menus, pauses and gaps in the data are understood, using one request to the simulator in place of 25. Trustworthy numbers came before new features."),
    ("Hot Mic", "Fall 2026", "The update that looked broken",
     "A release showed the previous version's number on screen. The update worked, but to anyone looking at it, it had failed. The tests checked what the app did, never what version it claimed to be.",
     "Every release now follows a written checklist, step by step, and the build fails if the app shows the wrong version."),
    ("Hot Mic", "Fall 2026", "Not everyone owns a good microphone",
     "Dictation struggled with Bluetooth headphones, which sound muffled in call mode. Telling people to buy a microphone would have been the easy answer.",
     "The app learned to notice a muffled microphone and ask a second, tougher speech model to listen as well."),
    ("NASA and ESA Data Projects", "November 2026", "A marker on the wrong star",
     "A check of the sky positions I had listed by hand found a real mistake: one nebula's marker sat on the star it is named after, not on the cloud. Famous asteroid close passes also looked wrong, because simple orbit maths can't show Earth's pull bending the path.",
     "Check facts about the data. Every address, field and limit is confirmed against the agency's own documentation and the live service, and precise positions come from NASA/JPL."),
    ("NASA and ESA Data Projects", "November 2026", "Servers that say no",
     "One monthly data job needs several hundred answers from NASA/JPL, whose servers refuse an address that asks too quickly.",
     "The job now asks one question a second, and every data job keeps the previous file when a source fails."),
    ("Simply Aerospace", "November 17, 2026", "One line of CSS",
     "Right after a redesign went live, the top bar scrolled away with the page. One line meant to stop sideways scrolling had quietly broken it.",
     "Check the whole page after a redesign, not only the new parts. The site now runs an automatic check, and it was fixed the same day."),
    ("This portfolio", "November 18, 2026", "Ten tools that were nine",
     "This site said I had ten live space-data tools. Counting the list gave nine. Its animated flight route also broke on some screens, because it measured the page once and the page kept growing.",
     "Counts are re-counted from the lists they describe, and the route reads its position fresh every time."),
    ("Project Alpha", "November 18, 2026", "The review that changed my rocket",
     "Before buying any parts I had the design checked against certification data. The motor figures in my hand calculations were wrong, the motor in my simulation was out of production and too weak for a safe launch, and an earlier rail-exit number had been wrong too.",
     "Motor data now comes only from certification documents. Every design must pass four safety limits, by hand and in simulation, and the two must agree before anything is bought."),
]

LESSONS = hero("Lessons learned", "What went wrong, and what I changed.",
               "Building things means breaking things. These are the mistakes that taught me the most, and the rule each one left behind.") + f"""
    <section class="section">
      <div class="wrap">
        <div class="lessons">{"".join(f'<article class="lesson reveal"><header><span class="l-proj">{p}</span><span class="l-when">{w}</span></header><h3>{t}</h3><p>{a}</p><div class="l-rule"><span>What changed</span><p>{b}</p></div></article>' for p, w, t, a, b in LESSON_LIST)}</div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The pattern</h2><span class="aside">Three habits behind all nine</span></div>
        <div class="principles">
          <div class="principle reveal"><span>01</span><h3>Check, don't assume</h3><p>Most of these were found by looking at the real thing: the live service, the real flight, the finished page.</p></div>
          <div class="principle reveal"><span>02</span><h3>Turn the fix into a rule</h3><p>A fix solves it once. A written rule, or better an automatic check, stops it from happening again.</p></div>
          <div class="principle reveal"><span>03</span><h3>Say what went wrong</h3><p>Every project keeps a history that includes the bad days. That is where these come from.</p></div>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# For admissions
# ---------------------------------------------------------------------------------------------------------
ADMISSIONS = hero("For admissions", "Malcolm Syme, in sixty seconds.",
                  "A student in Alberta, Canada, planning to study aerospace engineering. Certified drone pilot, founder of a small company, and the designer of 22 apps and tools.",
                  '<div class="hero-actions reveal"><a class="btn" href="../?cv=1">One-page CV (PDF)</a><a class="btn ghost" href="mailto:mcsyme11@gmail.com">mcsyme11@gmail.com</a></div>') + f"""
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>If you only open three things</h2><span class="aside">About ten minutes in all</span></div>
        <div class="adm3">
          <a class="adm reveal" href="../studies/paper/?paper=winglets-induced-drag"><span class="adm-n">01</span><span class="adm-k">Research</span><h3>Winglets and Induced Drag</h3><p>A 14-page paper built on NASA and manufacturer sources, with a 1:35 model I designed in CAD.</p><span class="xp-link">Read the paper{ARROW}</span></a>
          <a class="adm reveal" href="../case/flight-deck-suite.html"><span class="adm-n">02</span><span class="adm-k">Engineering</span><h3>Flight Deck Suite</h3><p>Seven connected apps for flight simulation, a public release, and the day it went wrong.</p><span class="xp-link">Read the case study{ARROW}</span></a>
          <a class="adm reveal" href="../alpha/"><span class="adm-n">03</span><span class="adm-k">Hands-on</span><h3>Project Alpha</h3><p>A high-power rocket designed from the math up, and checked two ways before any part is bought.</p><span class="xp-link">Open the build log{ARROW}</span></a>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The evidence</h2><span class="aside">Each one links to its source</span></div>
        <dl class="tiles six reveal">
          <a class="tile" href="../#projects"><dt>Apps and tools</dt><dd>22</dd><span class="note">desktop, phone and web</span></a>
          <a class="tile" href="../case/simply-aerospace.html"><dt>Explainers</dt><dd>24</dd><span class="note">at three levels</span></a>
          <a class="tile" href="../flights/"><dt>Sim flights</dt><dd id="st-flights">63</dd><span class="note" id="st-hours">logged automatically</span></a>
          <a class="tile" href="../experience/"><dt>Certifications</dt><dd>6</dd><span class="note">drone, first aid, lifesaving</span></a>
          <a class="tile" href="../case/syme-skyworks.html"><dt>Company founded</dt><dd>2023</dd><span class="note">Syme Skyworks</span></a>
          <a class="tile" href="../lessons/"><dt>Lessons written up</dt><dd>9</dd><span class="note">what went wrong</span></a>
        </dl>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>Build activity</h2><span class="aside" id="heat-note">Changes saved per day, all repositories</span></div>
        <div class="heat reveal" id="heat"></div>
      </div>
    </section>
    <section class="section">
      <div class="wrap narrow">
        <div class="shead reveal"><h2>How I work</h2><span class="aside">And how I use AI</span></div>
        <div class="prose">
          <p class="reveal big">My part is everything that decides whether a project is good: choosing what is worth building, writing the plan, deciding how it should look and work, testing it on real flights, and refusing to ship what isn't ready. The code is written with Claude, an AI coding assistant, working to those plans, and I say so openly.</p>
          <p class="reveal">It has taught me a lot about how engineering is really done: requirements, testing, release discipline, honest documentation, and what to do when something breaks.</p>
        </div>
        <div class="goal reveal">
          <span class="p-label">What I want to study</span>
          <p>Aerospace engineering, then a career in Canada's space industry.</p>
        </div>
      </div>
    </section>"""


# ---------------------------------------------------------------------------------------------------------
# 3D prints (the designs are read from the 3D-Printing-Files repository's gallery by assets/pages.js;
# the limits in the steps are that repository's own rules)
# ---------------------------------------------------------------------------------------------------------
PRINTS = hero("3D prints", "Parts designed in CAD, ready to print.",
              "Every part here keeps its editable source, its print-ready file and its print settings together. The pictures are drawn from the print files themselves, all from the same angle and in the same light, so the page fills itself in as designs are published.") + f"""
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>The designs</h2><span class="aside" id="dz-note">Newest first</span></div>
        <dl class="tiles reveal" id="dz-tiles" hidden></dl>
        <div class="dz-grid" id="dz-grid"></div>
        <div class="dz-more" id="dz-more" hidden><button class="chip" type="button">Show every design</button></div>
        <div class="dz-empty reveal" id="dz-empty">
          <img src="../brand/patches/thumb/ms3d-232.png" width="116" height="116" alt="MS 3D Printing mission patch">
          <div>
            <h3>The archive has just opened.</h3>
            <p>Designs appear here as they are published, each with its picture, its size and its print settings.</p>
          </div>
        </div>
        <p class="band-more reveal"><a class="xp-link" href="https://github.com/mcsyme11-byte/3D-Printing-Files" target="_blank" rel="noopener">See the design files on GitHub{ARROW}</a></p>
      </div>
    </section>
    <section class="section">
      <div class="wrap">
        <div class="shead reveal"><h2>How a design gets here</h2><span class="aside">Four steps, the same every time</span></div>
        <ol class="steps four">
          <li class="reveal"><span>01</span><h3>Design</h3><p>The part is drawn in CAD, and its editable source is kept so it can be changed later.</p></li>
          <li class="reveal"><span>02</span><h3>Check</h3><p>It must fit a 256 mm build volume, with walls at least 0.8 mm thick and no overhang past about 45° without support.</p></li>
          <li class="reveal"><span>03</span><h3>Save</h3><p>The print-ready file, the print settings and the version notes go into the archive together.</p></li>
          <li class="reveal"><span>04</span><h3>Show</h3><p>One script draws the design from its print file, and this page reads the result. A design that fails a check is not shown.</p></li>
        </ol>
      </div>
    </section>"""
