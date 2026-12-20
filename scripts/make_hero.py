"""Compose the portfolio studio and signature as a postcard.

[INPUT]: portfolio_art embeds the studio and GitHub cat avatar. bengal_print sets the snapshot figures.
[OUTPUT]: hero-sc.svg combines the studio panorama, postage stamp and four activity figures.
[POS]: The README opens with this image. profile_plate reads saved counts. STATIC=1 omits motion.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import figure, figure_style
from portfolio_art import NAME, image
from profile_plate import ROOT, count, metric, snapshot, text, write
from theme import SANS, close_svg, open_svg

INK, MUTED, BLUE = "#10192c", "#465469", "#164ebe"
HEIGHT = 607

MOTION = """
  @media (prefers-reduced-motion:no-preference) {
    @keyframes flight {from {transform:translate(-18px,8px)} to {transform:translate(0,0)}}
    @keyframes pen {from {stroke-dashoffset:80} to {stroke-dashoffset:0}}
    .plane {animation:flight 1.5s cubic-bezier(.15,.72,.23,1) 1}
    .pen {stroke-dasharray:440;animation:pen 1.15s ease-out 1}
  }
"""

# --- Paper and postage -------------------------------------------------------

def perforations():
    """Cut a semicircle from each ten-pixel interval around the stamp."""
    sides = (
        "h2.5a2.5 2.5 0 0 0 5 0h2.5" * 13,
        "v2.5a2.5 2.5 0 0 0 0 5v2.5" * 13,
        "h-2.5a2.5 2.5 0 0 0-5 0h-2.5" * 13,
        "v-2.5a2.5 2.5 0 0 0 0-5v-2.5" * 13,
    )
    return "M0 0" + "".join(sides) + "Z"


def definitions():
    return f"""
      <clipPath id="postcard"><rect width="860" height="{HEIGHT}" rx="23"/></clipPath>
      <linearGradient id="paper" x2="1" y2=".45">
        <stop stop-color="#fffdf7"/><stop offset=".72" stop-color="#f8fbff"/>
      </linearGradient>
      <radialGradient id="wash" cx="1" cy=".02" r=".53">
        <stop stop-color="#d4e5ff"/><stop offset="1" stop-color="#d4e5ff" stop-opacity="0"/>
      </radialGradient>
      <linearGradient id="wing" x2=".75" y2=".4">
        <stop stop-color="#4489ff"/><stop offset="1" stop-color="#0749c0"/>
      </linearGradient>
      <pattern id="airmail" width="54" height="4" patternUnits="userSpaceOnUse">
        <path d="M2 0h18l-2 4H0Z" fill="#316bd3"/>
        <path d="M29 0h18l-2 4H27Z" fill="#df674d"/>
      </pattern>
      <path id="stamp" d="{perforations()}"/>
      <filter id="lift" x="-40%" y="-40%" width="180%" height="190%">
        <feDropShadow dx="1" dy="2" stdDeviation="1.6" flood-color="#081844" flood-opacity=".18"/>
        <feDropShadow dx="2" dy="7" stdDeviation="7" flood-color="#142747" flood-opacity=".13"/>
      </filter>
    """


def portrait():
    rings = ''.join(
        f'<circle cx="755" cy="423" r="{radius}" stroke-opacity="{(195-radius)/1150:.3f}"/>'
        for radius in range(51, 195, 12)
    )
    return f"""
      <g aria-hidden="true">
        <g stroke="#376baf" fill="none">{rings}</g>
        <g transform="translate(690 358) rotate(8 65 65)">
          <use href="#stamp" fill="#fdf9ed" filter="url(#lift)"/>
          {image("github-cat.jpg",10,10,110,110)}
        </g>
      </g>
    """


def paper_plane():
    return """
      <g transform="translate(591 470)" aria-hidden="true">
        <path d="M-35 10C-22 12-2-11-18-15C-31-19-32 11 4 3" fill="none"
          stroke="#3874e9" stroke-width="1.55" stroke-linecap="round" stroke-dasharray="2.5 5.5"/>
        <g class="plane">
          <path d="M10-4L70-25 47 11 36 4 29 14 28 2Z" fill="#142b51" opacity=".15" transform="translate(1 4)"/>
          <path d="M10-4L70-25 47 11 36 4 29 14 28 2Z" fill="url(#wing)"/>
          <path d="M28 2L70-25 34 2 29 14Z" fill="#0b255d"/>
          <path d="M29 14L34 2 39 5Z" fill="#5c9bff"/>
          <path d="M34 2L70-25 47 11Z" fill="#1358d2"/>
          <path d="M10-4L70-25 28 2Z" fill="#3980ef"/>
          <path d="M34 2L70-25 46 5Z" fill="#8dc5ff" opacity=".65"/>
        </g>
      </g>
    """


def activity(github, leetcode):
    streak = count(github, "current_streak")
    streak_label = "GitHub streak"
    if streak is None and count(github, "longest_streak") is not None:
        streak = count(github, "longest_streak")
        streak_label = "Longest streak"
    return (
        ("Contributions · 12 mo", metric(count(github, "total"))),
        (f"{streak_label} (days)", metric(streak)),
        ("LeetCode solved", metric(count(leetcode.get("solved"), "All"))),
        ("LeetCode active days", metric(count(leetcode.get("calendar"), "active_days"))),
    )


def build_svg(github, leetcode, static=False):
    figures = activity(github, leetcode)
    summary = ". ".join(f"{label} {value}" for label, value in figures)
    title = "Soumya Chakraborty · Systems & AI engineer"
    svg = open_svg(860, HEIGHT, title, "" if static else MOTION, definitions() + figure_style())
    body = f"""
      <desc>I build desktop apps and open-source coding tools.
        A stamp shows my GitHub cat wearing sunglasses and headphones. {summary}.</desc>
      <g clip-path="url(#postcard)">
        <rect width="860" height="{HEIGHT}" fill="url(#paper)"/>
        <rect y="344" width="860" height="263" fill="url(#wash)"/>
        {portrait()}
        {image("studio-day.webp",0,0,860,344)}
        <path transform="translate(29 357)" d="{NAME}" fill="{INK}"><title>Soumya Chakraborty</title></path>
        <path class="pen" d="M33 455Q119 435 236 441Q159 442 99 455" fill="none" stroke="#2574ee"
           stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/>
        <text x="32" y="487" font-family="{SANS}" font-size="19" font-weight="450" fill="{MUTED}">I build desktop apps and <tspan fill="{BLUE}" font-weight="550">open-source coding tools.</tspan></text>
        {paper_plane()}
        <path d="M32 509.5H828" stroke="#c8d7ef"/>
    """
    for i, (caption, value) in enumerate(figures):
        x = (34, 257, 453, 658)[i]
        if i:
            body += f'<path d="M{x-25} 524v52" stroke="#d4deed"/>'
        body += figure(x,550,value,37,INK)
        body += text(x+1,573,caption,15,MUTED,weight=500)
    body += f"""
        <rect x="28" y="593" width="804" height="4" rx="2" fill="url(#airmail)" opacity=".62"/>
      </g>
      <rect x=".5" y=".5" width="859" height="{HEIGHT-1}" rx="22.5" fill="none" stroke="#1c4b92" stroke-opacity=".2"/>
    """
    return "\n".join(line.rstrip() for line in (svg + body + close_svg()).splitlines() if line.strip()) + "\n"


if __name__ == "__main__":
    write("hero-sc.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"),
                                  snapshot(ROOT/"data"/"leetcode.json"), os.getenv("STATIC") == "1"))
