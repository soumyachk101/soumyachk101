"""Draw the SC processor and the identity plate.

[INPUT]: GitHub and LeetCode snapshots supply activity. profile_plate typesets the card.
[OUTPUT]: hero-sc.svg shows the finished assembly even without CSS animation.
[POS]: Opening artwork in the README. STATIC=1 omits the assembly motion.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from profile_plate import (
    BLUE,
    GOLD,
    MUTED,
    PAPER,
    PINE,
    ROOT,
    RULE,
    count,
    metric,
    plate,
    snapshot,
    text,
    write,
)

# The three slabs share a projection. Side faces join the front edges after extrusion.
PLANE = "matrix(.94 .445 -.79 .55 0 0)"
MONOGRAM = ("M-5-31H-42L-55-18V-4L-44 7H-21V16H-55V31H-17L-5 19V4L-17-8H-40V-16H-5Z"
            "M55-31H17L4-18V18L17 31H55V15H24L20 11V-11L24-15H55Z")

PAINT = """
  <radialGradient id="sky"><stop stop-color="#407c88"/><stop offset=".53" stop-color="#204054"/>
    <stop offset="1" stop-color="#102436" stop-opacity="0"/></radialGradient>

  <linearGradient id="wall" x2="1" y2="0">
    <stop stop-color="#466581"/><stop offset=".03" stop-color="#182639"/>
    <stop offset=".46" stop-color="#23374b"/><stop offset=".54" stop-color="#6395b2"/>
    <stop offset=".55" stop-color="#142839"/><stop offset=".94" stop-color="#0d1e2b"/>
    <stop offset="1" stop-color="#496e88"/></linearGradient>
  <linearGradient id="carrier" x2=".72" y2=".75">
    <stop stop-color="#708fa7"/><stop offset=".33" stop-color="#253f55"/>
    <stop offset=".8" stop-color="#101d2b"/><stop offset="1" stop-color="#315068"/></linearGradient>
  <linearGradient id="glass" x2="1" y2=".7">
    <stop stop-color="#84e7d3"/><stop offset=".16" stop-color="#317e88"/>
    <stop offset=".51" stop-color="#205870"/><stop offset="1" stop-color="#65e2cd"/></linearGradient>
  <linearGradient id="die" x2=".94" y2=".92">
    <stop stop-color="#4c899e"/><stop offset=".32" stop-color="#203e52"/>
    <stop offset=".325" stop-color="#1b3446"/><stop offset=".42" stop-color="#142939"/><stop offset="1" stop-color="#091825"/>
  </linearGradient>
  <linearGradient id="foil" x2=".3" y2="1">
    <stop stop-color="#fffcef"/><stop offset=".43" stop-color="#fce1b5"/>
    <stop offset=".6" stop-color="#ffefd2"/><stop offset="1" stop-color="#c99455"/></linearGradient>
  <linearGradient id="pins">
    <stop stop-color="#977247"/><stop offset=".32" stop-color="#f9e5bc"/><stop offset="1" stop-color="#ae7b42"/>
  </linearGradient>
  <linearGradient id="name" x2=".95" y2=".15"><stop stop-color="#ffffff"/><stop offset="1" stop-color="#c8deef"/></linearGradient>
  <linearGradient id="fade"><stop stop-color="white" stop-opacity="0"/><stop offset=".31" stop-color="white"/>
    <stop offset=".87" stop-color="white"/><stop offset="1" stop-color="white" stop-opacity=".25"/></linearGradient>
  <pattern id="mesh" patternUnits="userSpaceOnUse" width="25" height="13">
    <path d="M0 0L25 13M0 13L25 0" stroke="#6098b5" stroke-width=".5" opacity=".23"/>
  </pattern>
  <mask id="board"><rect x="391" width="469" height="310" fill="url(#fade)"/></mask>
  <radialGradient id="shine"><stop stop-color="#d4fffa"/><stop offset=".26" stop-color="#86fff4" stop-opacity=".6"/>
    <stop offset="1" stop-color="#65e6e5" stop-opacity="0"/></radialGradient>
"""

MOTION = """
  @keyframes assemble {from {transform:translateY(18px)} to {transform:translateY(0)}}
  @keyframes settle {from {transform:translateY(32px)} to {transform:translateY(0)}}
  @keyframes light {from {stroke-dashoffset:14} to {stroke-dashoffset:-108}}
  .wafer {animation:assemble 1s cubic-bezier(.15,.7,.18,1) 1}
  .cap {animation:settle 1.35s cubic-bezier(.15,.7,.18,1) 1}
  .transit {animation:light 1.7s ease-out 1}
"""


def circuit(static):
    """Route the substrate beyond the package, with open vias at the ends."""
    lines = []
    for flip in (1, -1):
        lines.append(f'<g transform="translate(643 180) scale({flip} 1)">')
        for i, length in enumerate((190, 241, 222, 270, 198, 229, 181, 266, 189, 218, 207, 235)):
            y = i * 11 - 60
            bend = (i - 5) * 11
            d = f"M60 {y}H{137 - abs(i-5)*2}l{abs(bend)} {bend}H{length}"
            tint = PINE if i in (2, 6, 9) else BLUE
            lines.append(f'<path d="{d}" stroke="{tint}" opacity=".49" fill="none"/>')
            lines.append(f'<circle cx="{length}" cy="{y+bend}" r="2.4" fill="#173040" stroke="{tint}"/>')
            if i in (2, 6, 9) and not static:
                lines.append(f'<path d="{d}" class="transit" pathLength="100" stroke="#e8ffff" '
                             'stroke-dasharray="9 120" stroke-dashoffset="-108" fill="none"/>')
        lines.append('</g>')
    return "".join(lines)


def slab(r, depth, face, rim, inside):
    """Project a square of radius r and extrude the visible edges down by depth."""
    x, z, y = 1.73*r, .15*r, .995*r
    edge = f"M{-x:.2f} {.105*r:.2f}L{z:.2f} {y:.2f} {x:.2f} {-.105*r:.2f}"
    wall = (f"{edge}v{depth}L{z:.2f} {y+depth:.2f} {-x:.2f} {.105*r+depth:.2f}Z")
    return f"""
      <path d="{wall}" fill="url(#wall)" stroke="#0a1a29" stroke-linejoin="round"/>
      <path d="{edge}" transform="translate(0 {depth-1})" stroke="{rim}" stroke-width="1.4" fill="none"/>
      <g transform="{PLANE}">
        <rect x="{-r}" y="{-r}" width="{2*r}" height="{2*r}" fill="url(#{face})" stroke="{rim}" stroke-width="1.7"/>
        {inside}
      </g>
    """


def contacts(radius, n, width):
    row = "".join(
        f'<rect x="{i * 8 - width/2}" y="{radius-12}" width="{width}" height="9" rx=".8" fill="url(#pins)"/>'
        for i in range(-n, n + 1)
    )
    return "".join(f'<g transform="rotate({a})">{row}</g>' for a in range(0, 360, 90))


def processor():
    base = slab(98, 12, "carrier", "#98bdd0", contacts(98, 10, 4.6))
    wafer = slab(87, 6, "glass", "#a9fae9", """
      <rect x="-80" y="-80" width="160" height="160" fill="#17394d" stroke="#6fc7c4"/>
      <rect x="-78" y="-78" width="156" height="156" fill="none" stroke="#8ce4d5" stroke-width="3" stroke-dasharray="1 3"/>
    """)
    etched = f"""
      <rect x="-65" y="-65" width="130" height="130" fill="none" stroke="#80acb9"/>
      <path d="M-59-46V-59H-45M46-59H59V-46M59 46V59H46M-45 59H-59V46" stroke="#bde5ef" fill="none" stroke-width="2"/>
      <circle cx="-51" cy="-51" r="3.2" fill="{GOLD}"/>
      <path d="M-35 50H-15M15 50H35M-35-50H35" stroke="#72aac0" fill="none"/>
      <path d="M-9 46V54M-3 46H3V54H-3ZM9 46V54" stroke="{GOLD}" stroke-width="1.9" fill="none"/>
      <path d="{MONOGRAM}" transform="translate(3 3)" fill="#9b693e" stroke="#a37043" stroke-width="2"/>
      <path d="{MONOGRAM}" transform="translate(1 1)" fill="#c29b6b" stroke="#f2d09b" stroke-width="1"/>
      <path d="{MONOGRAM}" fill="url(#foil)" stroke="#fff7db" stroke-width=".7"/>
    """
    cap = slab(72, 16, "die", "#afd8e1", etched)
    pins = []
    for sign in (-1, 1):
        for i in range(1, 18):
            x = .15*85 + ((sign*1.73 - .15)*85) * i / 18
            y = .995*85 - ((.995 + sign*.105)*85) * i / 18
            pins.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="4" height="12" fill="url(#pins)"/>')
    return f"""
      <g transform="translate(641 183)">
        <path d="M-190 13L-16-102 190-12 17 114Z" fill="#091521" stroke="#385c71" opacity=".75"/>
        {base}
        <g class="wafer"><g transform="translate(0 -38)">
          {''.join(pins)}{wafer}
          <ellipse cy="88" cx="8" rx="91" ry="14" fill="url(#shine)" opacity=".52"/>
          <path d="M-150 9 13 87 150-9" stroke="#baffee" stroke-width="1.2" fill="none"/>
          <ellipse cx="-143" cy="13" rx="26" ry="8" fill="url(#shine)"/>
        </g></g>
        <g class="cap"><g transform="translate(0 -78)">
          {cap}
          <path d="M-121 15 11 78 121 2" stroke="#6d9db4" opacity=".7" fill="none"/>
          <ellipse cx="112" cy="1" rx="29" ry="9" fill="url(#shine)" opacity=".72"/>
        </g></g>
      </g>
    """


def build_svg(github, leetcode, static=False):
    streak = count(github, "current_streak")
    streak_label = "GitHub streak"
    if streak is None and count(github, "longest_streak") is not None:
        streak = count(github, "longest_streak")
        streak_label = "Longest streak"
    metrics = [
        ("Contributions · 12 mo", metric(count(github, "total")), PINE, "M1 16V9m5 7V4m5 12V7m5 9V1"),
        (streak_label, metric(streak, "d"), BLUE, "M3 5V12M5 11Q14 11 14 6M1 3a2 2 0 1 0 4 0a2 2 0 1 0-4 0M1 14a2 2 0 1 0 4 0a2 2 0 1 0-4 0M12 4a2 2 0 1 0 4 0a2 2 0 1 0-4 0"),
        ("LeetCode solved", metric(count(leetcode.get("solved"), "All")), GOLD, "M5 4 1 9l4 5M13 4l4 5-4 5M11 1 7 17"),
        ("LeetCode active days", metric(count(leetcode.get("calendar"), "active_days")), GOLD, "M1 4H17V16H1ZM1 8H17M5 2V5M13 2V5M5 11h2m3 0h2"),
    ]
    body = f"""
      <g aria-hidden="true">
        <ellipse cx="648" cy="147" rx="300" ry="240" fill="url(#sky)"/>
        <g mask="url(#board)">
          <rect x="390" width="470" height="310" fill="url(#mesh)"/>
          {circuit(static)}
        </g>
        {processor()}
      </g>
      <g fill="none" stroke="{PINE}" stroke-width="2" stroke-linejoin="round">
        <path d="M34 40l12-7 12 7-12 7ZM34 46l12 7 12-7"/>
      </g>
      {text(70,48,"SYSTEMS & AI ENGINEER",14,PINE,mono=True,weight=600,spacing="1.7")}
      {text(30,115,"Soumya",65,"url(#name)",weight=700,spacing="-2.8")}
      {text(30,192,"Chakraborty",65,"url(#name)",weight=700,spacing="-2.8")}
      {text(35,232,"I build desktop apps and developer tools",19,PAPER)}
      {text(35,256,"and contribute to open source.",19,PAPER)}
      <g stroke="{BLUE}" stroke-width="1.5" fill="none" transform="translate(36 276)">
        <path d="M7 16S.5 10 .5 6.5a6.5 6.5 0 1 1 13 0C13.5 10 7 16 7 16Z"/><circle cx="7" cy="6.5" r="2"/>
      </g>
      {text(59,289,"Kolkata, India",14,MUTED,weight=500)}
      {text(166,289,"·   UTC+5:30",13,MUTED,mono=True)}
      <rect y="312" width="860" height="106" fill="#0b121b" opacity=".91"/>
      <path d="M26 312.5H834" stroke="{RULE}"/>
    """
    for i, (caption, value, tint, icon) in enumerate(metrics):
        x = (35, 257, 452, 654)[i]
        if i:
            body += f'<path d="M{x-27} 336v55" stroke="{RULE}"/>'
        body += f'<path d="{icon}" transform="translate({x} 341)" stroke="{tint}" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        body += text(x+29, 362, value, 34, PAPER, weight=650, spacing="-1.1")
        body += text(x, 389, caption, 15, MUTED, weight=500)
    summary = ". ".join(f"{key} {value}" for key, value, *_ in metrics)
    return plate(418, "Soumya Chakraborty · Systems & AI Engineer",
                 "Kolkata, India. Open-source desktop apps and developer tools. "
                 f"An SC processor sits above a circuit board. {summary}.",
                 body, defs=PAINT, motion=MOTION, static=static)


if __name__ == "__main__":
    write("hero-sc.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"),
                                  snapshot(ROOT/"data"/"leetcode.json"), os.getenv("STATIC") == "1"))
