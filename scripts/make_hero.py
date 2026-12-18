"""Project a braided light sculpture around Soumya’s SC monogram.

[INPUT]: profile_plate supplies snapshot validation, typography and the clipped frame.
[OUTPUT]: hero-sc.svg places GitHub and LeetCode activity beneath the identity and orbital sculpture.
[POS]: The README opens with this card. STATIC=1 omits the one-time orbital movement.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from math import cos, sin, tau
from random import Random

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
from theme import SANS

# --- Optical materials -------------------------------------------------------

PAINT = """
  <linearGradient id="name" x2=".84" y2=".6">
    <stop stop-color="#fff"/><stop offset=".6" stop-color="#f3f8ff"/><stop offset="1" stop-color="#c8d9eb"/>
  </linearGradient>
  <radialGradient id="sky">
    <stop stop-color="#34738a"/><stop offset=".35" stop-color="#194056"/>
    <stop offset=".75" stop-color="#0d1d30"/><stop offset="1" stop-color="#0a1423" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="bloom">
    <stop stop-color="#d5fffa"/><stop offset=".14" stop-color="#78ebdc" stop-opacity=".75"/>
    <stop offset=".42" stop-color="#48b6cd" stop-opacity=".36"/><stop offset="1" stop-color="#468cda" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="lens" cx=".45" cy=".42" r=".59">
    <stop stop-color="#101a2a"/><stop offset=".65" stop-color="#0c1422"/>
    <stop offset=".82" stop-color="#112b3d"/><stop offset=".93" stop-color="#346374"/>
    <stop offset="1" stop-color="#0d2238"/>
  </radialGradient>
  <linearGradient id="rim" x2=".42" y2="1">
    <stop stop-color="#e9fffd"/><stop offset=".18" stop-color="#669ca8"/>
    <stop offset=".51" stop-color="#152b44"/><stop offset=".86" stop-color="#55899c"/>
    <stop offset="1" stop-color="#b1ddff"/>
  </linearGradient>
  <linearGradient id="silk" x2=".95" y2=".46">
    <stop stop-color="#5b82a6"/><stop offset=".25" stop-color="#c4fff1"/>
    <stop offset=".52" stop-color="#469c9f"/><stop offset=".77" stop-color="#6fa6df"/>
    <stop offset=".94" stop-color="#a7dcff"/><stop offset="1" stop-color="#6586b4"/>
  </linearGradient>
  <linearGradient id="gold" x2=".15" y2="1">
    <stop stop-color="#fffff6"/><stop offset=".36" stop-color="#ffe2a8"/><stop offset=".52" stop-color="#eed4a4"/>
    <stop offset=".54" stop-color="#f4d5a4"/><stop offset=".75" stop-color="#ffeac0"/><stop offset="1" stop-color="#d19d63"/>
  </linearGradient>
  <linearGradient id="bevel" x2="1" y2=".36">
    <stop stop-color="#76502f"/><stop offset=".29" stop-color="#b6844e"/><stop offset=".56" stop-color="#5b412e"/>
    <stop offset="1" stop-color="#af8c56"/>
  </linearGradient>
  <radialGradient id="needle">
    <stop stop-color="#fff"/><stop offset=".1" stop-color="#d4fffa" stop-opacity=".7"/>
    <stop offset=".65" stop-color="#acebff" stop-opacity=".28"/><stop offset="1" stop-color="#b0e4ff" stop-opacity="0"/>
  </radialGradient>
  <g id="flare">
    <circle r="17" fill="url(#bloom)"/>
    <path d="M0-8Q.5-.5 12 0Q.5.5 0 8Q-.5.5-12 0Q-.5-.5 0-8Z" fill="#e2fffd"/>
    <circle r="1.7" fill="white"/>
  </g>
  <path id="sc" transform="skewX(-12)"
    d="M-2-25H-30A15.5 15.5 0 0 0-30 6H-18A3.5 3.5 0 0 1-18 13H-38L-46 25H-18A15.5 15.5 0 0 0-18-6H-30A3.5 3.5 0 0 1-30-13H-10Z
       M46-25H27A25 25 0 0 0 27 25H38L46 13H27A13 13 0 0 1 27-13H38Z"/>
"""

MOTION = """
  @keyframes turn {from {transform:rotate(-17deg)} to {transform:rotate(0)}}
  @keyframes drift {from {transform:rotate(12deg)} to {transform:rotate(0)}}
  .filaments {animation:turn 2.15s cubic-bezier(.15,.72,.23,1) 1}
  .dust {animation:drift 2.4s cubic-bezier(.12,.65,.2,1) 1}
"""


# --- Orbit projection -------------------------------------------------------

def strand(angle, phase):
    """Project a torus strand into the view plane after tilting its axis."""
    twist = 2 * angle + phase + .4 + .45 * sin(angle - .6)
    radius = 108 + 31 * cos(twist) + 9 * cos(angle)
    x, y, z = radius * cos(angle), radius * sin(angle), 47 * sin(twist)
    return complex(x, .695 * y + .719 * z)


def curve(phase):
    """Interpolate a closed loop with matched tangents at all joins."""
    samples = [strand(tau * i / 24, phase) for i in range(24)]

    def pair(point):
        return f"{round(point.real)} {round(point.imag)}"

    start = samples[0]
    handle = start + (samples[1] - samples[-1]) / 6
    path = [f"M{pair(start)}C{pair(handle)}"]
    for i, point in enumerate(samples[1:] + [start]):
        handle = point - (samples[(i+2) % len(samples)] - samples[i]) / 6
        path.append(f"{pair(handle)} {pair(point)}")
        if i == 0:
            path.append("S")
    return " ".join(path) + "Z"


def braid():
    fibers = []
    # Two fans of closely spaced filaments share one winding and a half-turn offset.
    for i in range(48):
        j = i % 24
        phase = tau * (i // 24 * .50 + j / 82) - 1.68
        opacity = .29 + .66 * (j/23)**1.6
        path = curve(phase)
        fibers.append(f'<path opacity="{opacity:.2f}" d="{path}"/>')
        if j in (0, 10, 23):
            fibers.append(f'<path stroke-width="1.2" stroke="#dffffa" stroke-dasharray="2 3 10 185" '
                          f'pathLength="500" stroke-dashoffset="{j*17}" d="{path}"/>')
    return "".join(fibers)


def particles():
    """Keep the stars anchored across hourly refreshes."""
    random = Random(101)
    stars = []
    for i in range(4):
        dots = []
        for _ in range(75):
            angle = random.uniform(0, tau)
            radius = random.uniform(82, 241)
            x, y = round(radius * cos(angle)), round(radius * sin(angle) * .62)
            dots.append(f"M{x} {y}h.1")
        stars.append(f'<path d="{"".join(dots)}" stroke-width="{.65 + i*.31}" opacity="{.2+i*.14}"/>')
    return "".join(stars)


def sculpture():
    return f"""
      <g transform="translate(640 132) scale(.955)" aria-hidden="true">
        <ellipse rx="268" ry="196" fill="url(#sky)"/>
        <g class="dust" fill="none" stroke="#c2e7f5" stroke-linecap="round">
          {particles()}
        </g>
        <ellipse cx="-76" cy="-25" rx="101" ry="70" fill="url(#bloom)" opacity=".38"/>
        <ellipse cx="86" cy="26" rx="93" ry="60" fill="url(#bloom)" opacity=".27"/>
        <g transform="rotate(-18)" stroke="url(#silk)" fill="none">
          <ellipse rx="193" ry="59" opacity=".36" stroke-width=".8"/>
          <ellipse rx="202" ry="63" opacity=".6" stroke-dasharray=".1 6" stroke-linecap="round" stroke-width="1.4"/>
          <ellipse rx="144" ry="106" opacity=".3" stroke-width=".6"/>
          <ellipse rx="132" ry="100" opacity=".44" stroke-dasharray="1 5" stroke-width="1.3"/>
          <g class="filaments" stroke-width="1">{braid()}</g>
        </g>
        <circle r="67" fill="url(#lens)" stroke="url(#rim)" stroke-width="1.6"/>
        <circle r="60" fill="none" stroke="#89b2d3" stroke-width=".7" opacity=".46"/>
        <path d="M-52-27Q-31-69 12-57Q-25-54-52-27Z" fill="#8ecdd8" opacity=".25"/>
        <path d="M-59 16A61 61 0 0 0 51 33" stroke="#6cc5df" stroke-width="2" fill="none" opacity=".43"/>
        <use href="#sc" y="3" fill="#060f19" stroke="#060f19" stroke-width="3"/>
        <use href="#sc" y="1" fill="url(#bevel)" stroke="url(#bevel)" stroke-width="1.2"/>
        <use href="#sc" y="-1" fill="url(#gold)" stroke="#fff2ce" stroke-width=".8"/>
        <ellipse cx="-60" cy="-30" rx="77" ry="1.7" fill="url(#needle)" opacity=".6" transform="rotate(-10 -60 -30)"/>
        <use href="#flare" x="-60" y="-30"/>
        <use href="#flare" x="84" y="42"/>
        <use href="#flare" transform="translate(-165 75) scale(.64)"/>
        <use href="#flare" transform="translate(157 -89) scale(.72)"/>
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
      {sculpture()}
      <g transform="translate(34 22)" fill="none" stroke="{PINE}" stroke-width="1.9" stroke-linejoin="round">
        <path d="M0 7 12 0 24 7 12 14ZM0 13 12 20 24 13"/>
      </g>
      {text(70,37,"SYSTEMS & AI ENGINEER",14,PINE,mono=True,weight=600,spacing="1.6")}
      <text x="29" y="105" font-family="{SANS}" font-size="66" fill="url(#name)" font-weight="700" letter-spacing="-2.8">
        Soumya <tspan x="29" dy="64">Chakraborty</tspan>
      </text>
      {text(34,207,"I build desktop apps and open-source",19,PAPER)}
      {text(34,232,"developer tools in Kolkata, India.",19,PAPER)}
      <rect y="260" width="860" height="90" fill="#09111d" opacity=".84"/>
      <path d="M26 260.5H834" stroke="{RULE}"/>
    """
    for i, (caption, value, tint, icon) in enumerate(metrics):
        x = (35, 257, 452, 654)[i]
        if i:
            body += f'<path d="M{x-27} 280v50" stroke="{RULE}"/>'
        body += f'<path d="{icon}" transform="translate({x} 285)" stroke="{tint}" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
        body += text(x+29,306,value,32,PAPER,weight=650,spacing="-1.1")
        body += text(x,331,caption,15,MUTED,weight=500)
    summary = ". ".join(f"{key} {value}" for key, value, *_ in metrics)
    return plate(350, "Soumya Chakraborty · Systems & AI Engineer",
                 "Kolkata, India. Desktop apps, developer tools and open source. "
                 f"Braided orbits surround an SC monogram. {summary}.",
                 body, defs=PAINT, motion=MOTION, static=static)


if __name__ == "__main__":
    write("hero-sc.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"),
                                  snapshot(ROOT/"data"/"leetcode.json"), os.getenv("STATIC") == "1"))
