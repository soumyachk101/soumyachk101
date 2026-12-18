"""Illustrate the selected systems as five compact optical cutaways.

[INPUT]: Project facts and vector geometry use the typography, frame and metals from theme.py.
[OUTPUT]: main writes five 860 x 204 system plates and three 36px dock links in assets/.
[POS]: README stacks the plates. Static viewers see the complete paths. STATIC=1 omits moving reflections.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

from theme import FRAME_PAINT, MONO, SANS, P, chassis_rect, close_svg, open_svg

MINT, BLUE, GOLD = P("sage_hi"), P("steel_hi"), P("champagne")
INK, MUTED, ROSE = P("ink"), P("muted"), P("garnet_hi")
VIOLET = "#c1aaff"
HEIGHT = 204
BRANCH = "M2 9h14M5 9q3 0 4-4t4-3h3M5 9q3 0 4 4t4 3h3"
SHIELD = "M9 1 16 4v4q0 6-7 9Q2 14 2 8V4Z M5.5 8.5l2.5 2.5 4.5-5"
TROPHY = "M4 2h10v4q0 6-5 6T4 6ZM4 4H1q0 6 5 6m8-6h3q0 6-5 6M9 12v4m-4 1h8"

STYLES = f"""
  text {{ font-family: {SANS}; fill: {INK}; }}
  .name {{ font-size: 46px; font-weight: 710; letter-spacing: -1.65px; }}
  .summary {{ font-size: 19px; fill: #d9e4ee; }}
  .category, .stack, .event {{
    font-family: {MONO}; font-size: 13.5px; font-weight: 550; fill: {MUTED};
  }}
  .category {{ font-weight: 650; letter-spacing: 1.3px; fill: currentColor; }}
  .stack {{ letter-spacing: .5px; }}
  .award {{ font-size: 15px; font-weight: 620; fill: {GOLD}; }}
  .event {{ font-size: 12.5px; fill: #d7c3a5; }}
"""

SIGNAL_PASS = """
  @media (prefers-reduced-motion: no-preference) {
    :root:not(:target) .signal {
      animation: flow 1.65s cubic-bezier(.34,.05,.45,.95) .1s both;
    }
    @keyframes flow { from { stroke-dashoffset: 15; } to { stroke-dashoffset: -103; } }
  }
"""


@dataclass(frozen=True)
class Project:
    name: str
    category: str
    glyph: str
    copy: tuple[str, str]
    stack: str
    accent: str
    honor: str = ""


def materials(accent):
    """Define surface reflections and light sources shared by the five illustrations."""
    return f"""
  <clipPath id="aperture"><rect x="1" y="1" width="858" height="{HEIGHT-2}" rx="13"/></clipPath>
  <radialGradient id="bloom">
    <stop stop-color="{accent}" stop-opacity=".34"/>
    <stop offset=".5" stop-color="{accent}" stop-opacity=".115"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="shade">
    <stop stop-color="#02050c"/><stop offset=".46" stop-color="#02050c" stop-opacity=".8"/>
    <stop offset="1" stop-color="#02050c" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="light">
    <stop stop-color="#fff"/><stop offset=".11" stop-color="{accent}" stop-opacity=".95"/>
    <stop offset=".45" stop-color="{accent}" stop-opacity=".27"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="metal" x2="1" y2="1">
    <stop stop-color="#a3bace"/><stop offset=".27" stop-color="#4c647b"/>
    <stop offset=".51" stop-color="#283e58"/><stop offset=".88" stop-color="#0f1b2c"/>
    <stop offset="1" stop-color="#41546b"/>
  </linearGradient>
  <linearGradient id="rim" x2=".74" y2="1">
    <stop stop-color="#fff"/><stop offset=".24" stop-color="{accent}"/>
    <stop offset=".58" stop-color="#576d87"/><stop offset=".76" stop-color="#ceddec"/>
    <stop offset="1" stop-color="{accent}"/>
  </linearGradient>
  <linearGradient id="edge">
    <stop stop-color="#62788e"/><stop offset=".06" stop-color="#122034"/>
    <stop offset=".31" stop-color="#283954"/><stop offset=".48" stop-color="#33455d"/>
    <stop offset=".5" stop-color="#6f879f"/><stop offset=".51" stop-color="#0e1625"/>
    <stop offset=".94" stop-color="#182638"/><stop offset="1" stop-color="#5b7591"/>
  </linearGradient>
  <linearGradient id="glass" x2=".75" y2="1">
    <stop stop-color="#f7feff" stop-opacity=".86"/>
    <stop offset=".14" stop-color="{accent}" stop-opacity=".73"/>
    <stop offset=".38" stop-color="{accent}" stop-opacity=".36"/>
    <stop offset=".39" stop-color="{accent}" stop-opacity=".21"/>
    <stop offset=".75" stop-color="{accent}" stop-opacity=".055"/>
    <stop offset="1" stop-color="{accent}" stop-opacity=".46"/>
  </linearGradient>
  <linearGradient id="foil" x2="1" y2=".22">
    <stop stop-color="{accent}"/><stop offset=".23" stop-color="#fffcf4"/>
    <stop offset=".47" stop-color="{accent}"/><stop offset=".78" stop-color="{accent}" stop-opacity=".54"/>
    <stop offset=".97" stop-color="#fffbe8"/>
  </linearGradient>
  <g id="star">
    <circle r="13" fill="url(#light)"/>
    <path d="M-8 0Q0 0 0-6Q0 0 8 0Q0 0 0 6Q0 0-8 0" fill="#f7fbff"/>
    <circle r="1.15" fill="#fff"/>
  </g>
"""


def glyph(x, y, d, color):
    return (f'<path transform="translate({x} {y})" d="{d}" fill="none" stroke="{color}" '
            'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/>')


def text(x, y, style, value):
    return f'<text x="{x}" y="{y}" class="{style}">{escape(value)}</text>'


def sparkle(x, y, size=1):
    return f'<use href="#star" transform="translate({x} {y}) scale({size})"/>'


def light(x, y, rx, ry, strength=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#light)" opacity="{strength}"/>'


def shade(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="url(#shade)"/>'


def orbit(cx, cy, rx, ry, tilt, color):
    """One reflected rim and a graduated set of orbiting points on the same ellipse."""
    return f"""
      <g transform="translate({cx} {cy}) rotate({tilt})" stroke="{color}">
        <ellipse rx="{rx}" ry="{ry}" stroke-opacity=".31" stroke-width=".8"/>
        <ellipse rx="{rx+7}" ry="{ry+4}" stroke-opacity=".35" stroke-dasharray=".8 5"/>
        <path d="M{-rx} 0a{rx} {ry} 0 0 1 {rx} {-ry}" stroke="url(#rim)" stroke-opacity=".6"/>
        <circle cx="{-rx}" r="2.3" fill="{color}"/>
        <circle cx="{rx}" r="2" fill="{color}"/>
      </g>"""


def trace(d, color):
    """Keep the complete route visible if the viewer ignores CSS or animation."""
    signal = ""
    if os.environ.get("STATIC") != "1":
        signal = (f'<path d="{d}" class="signal" pathLength="100" stroke="#f7fcff" '
                  'stroke-width="3" stroke-dasharray="10 120" stroke-dashoffset="15"/>')
    return (f'<path d="{d}" stroke="{color}" stroke-width="15" stroke-opacity=".055"/>'
            f'<path d="{d}" stroke="{color}" stroke-width="6" stroke-opacity=".18"/>'
            f'<path d="{d}" stroke="{color}" stroke-width="2.2"/>'
            f'<path d="{d}" stroke="#f9fdff" stroke-width=".68"/>{signal}')


def base(x, y, scale=1):
    """Isometric socket with a recessed aperture and a ribbed reflector."""
    return f"""
    <g transform="translate({x} {y}) scale({scale})">
      {shade(0,24,100,34)}
      <path d="M-70 0v12L0 47l70-35V0" fill="url(#edge)" stroke="#526c82"/>
      <path d="M-65 9 0 41.5 65 9" stroke="#91acd1" stroke-linecap="butt" stroke-width="5" stroke-dasharray="1.3 3.3"/>
      <path d="M-70 0 0-35 70 0 0 35Z" fill="url(#metal)" stroke="url(#rim)"/>
      <path d="M-57 0 0-28.5 57 0 0 28.5Z" fill="#08131e" stroke="#a5bdcf"/>
      <path d="M-61 9-7 36M7 36 61 9" stroke="#a0bed5" stroke-opacity=".48"/>
    </g>"""


def dossier(out_dir, project, diagram, defs=""):
    title = f"{project.name}: {project.category}"
    description = " ".join((*project.copy, project.stack, project.honor)).strip()
    css = STYLES if os.environ.get("STATIC") == "1" else STYLES + SIGNAL_PASS
    svg = open_svg(860, HEIGHT, title, css, materials(project.accent) + defs)
    # A sparse deterministic field carries the illuminated routes past each model.
    stars = []
    for i in range(85):
        x, y = (59*i + 3*i*i) % 411, (113*i + 7*i*i) % 205
        stars.append(f'M{x} {y}h.3')
    parts = [
        svg,
        f"<desc>{escape(description)}</desc>",
        chassis_rect(860, HEIGHT, rx=14),
        '<g clip-path="url(#aperture)" aria-hidden="true">',
        '<ellipse cx="652" cy="105" rx="265" ry="164" fill="url(#bloom)"/>',
        '<g transform="translate(426 0)" fill="none" stroke-linejoin="round" stroke-linecap="round">',
        f'<path d="{"".join(stars)}" stroke="{project.accent}" opacity=".55" stroke-width="1.15"/>',
        *diagram,
        '</g></g>',
        f'<g color="{project.accent}">',
        glyph(31, 19, project.glyph, project.accent),
        text(58, 33, "category", project.category.upper()),
        '</g>',
        text(28, 82, "name", project.name),
        text(31, 116, "summary", project.copy[0]),
        text(31, 140, "summary", project.copy[1]),
        glyph(31, 162, "M5 4 0 9l5 5m8-10 5 5-5 5M11 1 7 17", project.accent),
        text(58, 176, "stack", project.stack),
    ]
    if project.honor:
        event, distinction = project.honor.split(" · ")
        x = 220 if project.name == "Credow" else 267
        parts.extend([
            f'<path d="M{x-16} 49v33" stroke="{GOLD}" stroke-opacity=".38"/>',
            glyph(x, 52, TROPHY, GOLD),
            text(x+25, 63, "event", event),
            text(x+25, 83, "award", distinction),
        ])
    output = "\n".join(part.rstrip() for part in parts + [close_svg()]) + "\n"
    (out_dir / f"card-{project.name.lower()}.svg").write_text(output, encoding="utf-8")


def make_ensembyte(out_dir):
    project = Project("Ensembyte", "Agent orchestration", BRANCH,
                      ("Run coding agents in parallel.",
                       "Hydra gives each agent its own Git worktree."),
                      "SWIFT  /  RUST", MINT)
    diagram = [
        orbit(209, 103, 185, 57, -16, MINT),
        '<path d="M4 47Q28 84 100 98M6 152Q38 114 102 98M8 109Q23 106 83 98" stroke="#7fddc4" opacity=".34"/>',
        '<path d="M4 47h.1M6 152h.1M8 109h.1" stroke="#7fddc4" stroke-width="3" opacity=".6"/>',
    ]
    for x, y, tint in [(301, 42, MINT), (351, 102, BLUE), (301, 161, MINT)]:
        route = f"M98 109 C181 109 204 {y} {x} {y}"
        diagram.extend([
            trace(route, tint),
            f'<path d="{route}" transform="translate(0 7)" stroke="{tint}" opacity=".5"/>',
            f'<path d="{route}" transform="translate(0 -6)" stroke="{tint}" opacity=".52" stroke-dasharray="1 5"/>',
            base(x, y, .69),
            f"""
            <g transform="translate({x} {y-9})">
              <path d="M-40 0v10L0 30 40 10V0Z" fill="url(#edge)" stroke="{tint}"/>
              <path d="M-40 0 0-20 40 0 0 20Z" fill="#103042" stroke="{tint}" stroke-width="1.5"/>
              <path d="M-40 0 0-20 40 0 0 20Z" fill="{tint}" opacity=".24"/>
              <path d="M-40 0 0-20 40 0 0 20Z" fill="url(#glass)"/>
              <g transform="matrix(1 .5 -1 .5 0 0)" stroke="#e8fff9" stroke-width="2.2">
                <path d="M-7-5V5m0 0q0-6 7-6t7-4"/>
                <g fill="#204258">
                  <circle cx="-7" cy="-8" r="3"/><circle cx="-7" cy="8" r="3"/>
                  <circle cx="7" cy="-8" r="3"/>
                </g>
              </g>
              <path d="M-36 9 0 27 36 9" stroke="{tint}" stroke-dasharray="1 3"/>
            </g>""",
        ])
    diagram.extend([
        base(108, 122, 1.24),
        base(108, 104, 1.11),
        light(108, 123, 116, 47, .8),
        f"""
        <g transform="translate(108 79)">
          <path d="M-67 0V18L0 51.5 67 18V0Z" fill="url(#edge)" stroke="{MINT}"/>
          <path d="M-67 0V18L0 51.5 67 18V0Z" fill="url(#glass)"/>
          <path d="M-64 11 0 43 64 11" stroke="{MINT}" stroke-width="4" stroke-dasharray="1 4"/>
          <path d="M-67 0 0-33.5 67 0 0 33.5Z" fill="#0f453f" stroke="#cafff3" stroke-width="1.7"/>
          <path d="M-67 0 0-33.5 67 0 0 33.5Z" fill="url(#glass)"/>
          <path d="M-57 0 0-28.5 57 0 0 28.5Z" stroke="#bdffe7" stroke-opacity=".7"/>
          <path d="M-27 0h52M-9 0 6-12h10M-9 0 6 12h10" stroke="#d1ffea" stroke-width="3.5"/>
          <g fill="#effff8">
            <circle cx="-27" r="3.5"/><circle cx="25" r="3.5"/>
            <circle cx="16" cy="-12" r="3.5"/><circle cx="16" cy="12" r="3.5"/>
          </g>
        </g>""",
        sparkle(67, 58), sparkle(251, 45, .88), sparkle(222, 104, 1.15), sparkle(266, 162, .7),
    ])
    dossier(out_dir, project, diagram)


def make_veylqorix(out_dir):
    project = Project("Veylqorix", "Security & quality", SHIELD,
                      ("Unify scanner findings in a single schema.",
                       "A Rust engine applies deterministic rules."),
                      "TYPESCRIPT  /  RUST", BLUE)
    glass = """
      <linearGradient id="sapphire" x2=".95" y2=".4">
        <stop stop-color="#c9e6ff"/><stop offset=".12" stop-color="#457eae"/>
        <stop offset=".5" stop-color="#25568a"/><stop offset=".51" stop-color="#183760"/>
        <stop offset=".88" stop-color="#0b254b"/><stop offset="1" stop-color="#5887ab"/>
      </linearGradient>
      <path id="shield" d="M0-59Q23-44 50-40V-4Q50 39 0 64Q-50 39-50-4V-40Q-23-44 0-59Z"/>
    """
    diagram = [
        orbit(214, 104, 183, 47, 17, BLUE),
        light(205, 86, 142, 107, .8),
        shade(204, 164, 125, 39),
        '<ellipse cx="204" cy="156" rx="83" ry="23" fill="url(#edge)" stroke="#66809e"/>',
        '<ellipse cx="204" cy="150" rx="83" ry="23" fill="url(#metal)" stroke="url(#rim)"/>',
        '<ellipse cx="204" cy="150" rx="75" ry="19" fill="#071727" stroke="#92d2f6" stroke-width="2"/>',
        light(204, 151, 96, 27),
        trace("M245 98C306 98 291 59 357 59", MINT),
        trace("M245 98C306 98 291 137 357 137", ROSE),
    ]
    for y, tint in [(44, BLUE), (99, MINT), (154, GOLD)]:
        diagram.append(trace(f"M47 {y}C109 {y} 100 99 166 99", tint))
        diagram.append(f"""
        <g transform="translate(54 {y})">
          {shade(0,12,41,14)}
          <path d="M-27-5v9L0 19 27 4V-5Z" fill="url(#edge)" stroke="#7999b4"/>
          <path d="M-27-5 0-19 27-5 0 9Z" fill="url(#metal)" stroke="url(#rim)"/>
          <path d="M-18-5 0-14 18-5 0 4Z" fill="#082336" stroke="{tint}"/>
          <path d="M-11-5 0-10 11-5 0 0Z" fill="{tint}" stroke="#e0ffff"/>
        </g>""")
    for i in range(2):
        diagram.append(f"""
        <g transform="translate({164 + i*27} {78 + i*5}) skewY(-19)">
          <use href="#shield" fill="#1b3650" fill-opacity=".65" stroke="#638bb1"/>
          <use href="#shield" fill="url(#glass)" stroke="url(#rim)"/>
          <use href="#shield" transform="scale(.91)" stroke="#d9f0ff" opacity=".48" stroke-dasharray="2 3"/>
        </g>""")
    diagram.extend([
        f"""
        <g transform="translate(222 92) skewY(-13)">
          <use href="#shield" transform="translate(-7)" fill="url(#edge)" stroke="url(#rim)"/>
          <use href="#shield" fill="url(#metal)" stroke="url(#rim)" stroke-width="3"/>
          <use href="#shield" transform="scale(.9)" fill="url(#sapphire)" stroke="#accdea"/>
          <use href="#shield" transform="scale(.83)" fill="url(#glass)" stroke="#89ceff"/>
          <path d="M-23-2-6 15 23-18" stroke="#102745" stroke-width="10"/>
          <path d="M-23-5-6 12 23-21" stroke="#f2fbff" stroke-width="8"/>
        </g>
        <g transform="translate(357 59)" stroke="{MINT}">
          <circle r="19" cy="3" fill="#0a1927"/><circle r="19" fill="#0e3a36" stroke-width="2"/>
          <circle r="16" fill="url(#glass)" opacity=".56"/>
          <path d="M-9 0-3 6 9-7" stroke-width="3.5"/>
        </g>
        <g transform="translate(357 137)" stroke="{ROSE}">
          <circle r="19" cy="3" fill="#0a1927"/><circle r="19" fill="#4c242d" stroke-width="2"/>
          <circle r="16" fill="url(#glass)" opacity=".36"/>
          <path d="M-7-7 7 7m-14 0 14-14" stroke-width="3.5"/>
        </g>
        """,
        sparkle(231, 36, 1.5), sparkle(300, 119, .82), sparkle(119, 128, .75),
    ])
    dossier(out_dir, project, diagram, glass)


def make_vercode(out_dir):
    review = "M1 3h16v10h-6l-4 4v-4H1ZM5 7h8m-8 3h5"
    project = Project("VERCODE", "Pull request review", review,
                      ("Run static checks, then route diffs to an LLM.",
                       "Post findings as inline PR comments."),
                      "TYPESCRIPT  /  MONOREPO", VIOLET)
    diagram = [
        orbit(211, 97, 188, 42, -17, VIOLET),
        '<ellipse cx="205" cy="102" rx="84" ry="78" fill="url(#bloom)"/>',
        trace("M80 107C175 107 162 81 210 81S263 97 346 97", VIOLET),
        trace("M80 131C175 131 162 91 210 91S263 115 346 115", BLUE),
        shade(83, 170, 80, 27),
        f"""
        <g transform="translate(19 59) skewY(-15)">
          <rect y="10" width="122" height="114" rx="8" fill="url(#edge)" stroke="#546181"/>
          <rect y="5" width="122" height="114" rx="8" fill="url(#edge)" stroke="url(#rim)"/>
          <rect width="122" height="114" rx="8" fill="#13192f" stroke="url(#rim)" stroke-width="2"/>
          <rect width="122" height="114" rx="8" fill="url(#glass)" opacity=".7"/>
          <path d="M14 18h12m7 0h34M14 28h27m7 0h7m7 0h26M14 96h33m8 0h6m7 0h27" stroke="#c8d1f6" stroke-width="3"/>
          <rect x="8" y="39" width="106" height="20" rx="3" fill="#542533" stroke="{ROSE}" stroke-opacity=".78"/>
          <rect x="8" y="65" width="106" height="20" rx="3" fill="#113f3c" stroke="{MINT}" stroke-opacity=".78"/>
          <path d="M15 49h6m10 0h16m7 0h38" stroke="{ROSE}" stroke-width="2.6"/>
          <path d="M15 75h6m-3-3v6m12-3h29m7 0h21m7 0h9" stroke="{MINT}" stroke-width="2.6"/>
        </g>
        """,
        base(210, 139, .92),
        light(210, 139, 73, 23),
        """
        <g transform="translate(210 81)">
          <path d="M0-47 37 0 0 47-37 0Z" fill="#75529f" stroke="{VIOLET}" stroke-width="2"/>
          <path d="M0-47-37 0 0-15Z" fill="#f0e4ff"/>
          <path d="M0-47 37 0 0-15Z" fill="#8567b8"/>
          <path d="M0-47 0-15-37 0Z" fill="url(#glass)"/>
          <path d="M0 47-37 0 0 15Z" fill="#59448b"/>
          <path d="M0 47 37 0 0 15Z" fill="url(#glass)"/>
          <path d="M-37 0 0-15 37 0 0 15Z" fill="url(#foil)" stroke="#ece2ff"/>
          <path d="M-37 0 0 47 37 0 0-47Z" stroke="#fff" stroke-opacity=".6"/>
        </g>
        """,
        sparkle(209, 81, 1.7), sparkle(210, 34), sparkle(136, 78, .6),
        shade(330, 149, 84, 28),
        f"""
        <g transform="translate(272 59) skewY(-14)">
          <path d="M5 14q0-10 10-10h100q10 0 10 10v69q0 10-10 10H50L25 112V93H15q-10 0-10-10Z"
                fill="url(#edge)" stroke="url(#rim)"/>
          <path d="M0 10Q0 0 10 0H110Q120 0 120 10V79Q120 89 110 89H45L20 108V89H10Q0 89 0 79Z"
                fill="#261941" stroke="url(#rim)" stroke-width="2"/>
          <path d="M0 10Q0 0 10 0H110Q120 0 120 10V79Q120 89 110 89H45L20 108V89H10Q0 89 0 79Z"
                fill="url(#glass)"/>
          <circle cx="26" cy="26" r="12" fill="#25504d" stroke="{MINT}" stroke-width="1.6"/>
          <path d="M20 26l4 4 8-9" stroke="{MINT}" stroke-width="2.5"/>
          <path d="M48 26h40M16 53h85m-85 13h57" stroke="#ede9ff" stroke-width="4"/>
        </g>""",
        sparkle(361, 37, .9),
    ]
    dossier(out_dir, project, diagram)


def make_credow(out_dir):
    card = "M1 3h16v12H1Zm0 4h16M4 11h3"
    project = Project("Credow", "On-chain corporate credit", card,
                      ("Issue corporate credit on Algorand.",
                       "Claim via x402 and keep the rest in a vault."),
                      "TYPESCRIPT  /  ALGORAND", GOLD, "FusioniX ’26 · Joint Winner")
    brass = """
      <linearGradient id="brass" x2=".96" y2=".13">
        <stop stop-color="#765034"/><stop offset=".13" stop-color="#daa065"/>
        <stop offset=".29" stop-color="#fff0b8"/><stop offset=".6" stop-color="#c89656"/>
        <stop offset=".86" stop-color="#83582d"/><stop offset="1" stop-color="#e2b36b"/>
      </linearGradient>
      <clipPath id="credit"><rect width="173" height="102" rx="12"/></clipPath>
    """
    engravings = "".join(f'<path d="M{x} -5q82 61 21 119"/>' for x in range(46, 158, 6))
    diagram = [
        orbit(210, 105, 183, 64, -10, GOLD),
        trace("M104 108H215C253 108 241 59 310 59", GOLD),
        trace("M215 108C253 108 241 148 310 148", BLUE),
        shade(101, 165, 96, 26),
        f"""
        <circle cx="215" cy="108" r="5" fill="#292028" stroke="{GOLD}" stroke-width="2"/>
        <g transform="translate(18 77) skewY(-17)">
          <rect x="10" y="12" width="173" height="102" rx="12" fill="url(#metal)" stroke="#8396ad"/>
          <rect x="6" y="7" width="173" height="102" rx="12" fill="url(#edge)" stroke="#b79c6d"/>
          <rect x="2" y="3" width="173" height="102" rx="12" fill="url(#brass)" stroke="{GOLD}"/>
          <rect width="173" height="102" rx="12" fill="#352820" stroke="url(#foil)" stroke-width="2"/>
          <rect width="173" height="102" rx="12" fill="url(#glass)"/>
          <g clip-path="url(#credit)" stroke="{GOLD}" stroke-width=".82" opacity=".6">{engravings}</g>
          <rect x="16" y="20" width="33" height="25" rx="5" fill="url(#brass)" stroke="#fff4c8"/>
          <path d="M16 32h33M25 20v25m14-25v25" stroke="#865938" stroke-width="1.6"/>
          <rect x="24" y="26" width="16" height="13" rx="3" fill="url(#foil)" stroke="#865938"/>
          <path d="M58 29q3 4 0 8m5-12q5 8 0 16m5-20q7 12 0 24" stroke="#fff1cb" stroke-width="2"/>
          <path d="M18 68h16m8 0h16m8 0h16m8 0h16M18 84h32m7 0h12" stroke="url(#foil)" stroke-width="4"/>
        </g>""",
        sparkle(129, 43, .96), sparkle(246, 87, .88),
        shade(308, 80, 76, 21),
    ]
    for i in range(4):
        diagram.append(f"""
        <g transform="translate({309+i%2*4} {68-11*i})">
          <path d="M-42 0v10a42 15 0 0 0 84 0V0Z" fill="url(#brass)" stroke="{GOLD}"/>
          <path d="M-40 6a40 15 0 0 0 80 0" stroke="#76502c" stroke-width="6" stroke-dasharray=".75 3"/>
          <ellipse rx="42" ry="15" fill="#916232" stroke="#ffe6ad" stroke-width="1.6"/>
        </g>""")
    diagram.extend([
        f"""
        <ellipse cx="313" cy="35" rx="35" ry="11.5" fill="url(#glass)" stroke="{GOLD}"/>
        <path d="M296 35l17-7 17 7-17 7Z" fill="url(#foil)" stroke="#ffeab2"/>
        <g transform="translate(268 124)">
          {shade(51,51,82,26)}
          <path d="M0 0l48-23 54 17-48 24Z" fill="url(#metal)" stroke="url(#rim)"/>
          <path d="M0 0v48l54 18V18Z" fill="url(#edge)" stroke="#92a2b4"/>
          <g transform="translate(54 18) skewY(-26.565)">
            <rect width="48" height="48" fill="url(#metal)" stroke="url(#rim)"/>
            <rect x="4" y="4" width="40" height="40" rx="2" fill="#132135" stroke="{BLUE}"/>
            <g transform="translate(24 24)" stroke="{GOLD}">
              <circle r="15" fill="url(#metal)"/><circle r="12" fill="#102134"/>
              <path d="M0-12V12M-10-6 10 6m0-12-20 12" stroke-width="2.5"/>
              <circle r="4" fill="url(#foil)"/>
            </g>
          </g>
          <path d="M8 13l36 12M8 19l36 12M8 25l36 12" stroke="#91acbf" stroke-width="1.6"/>
        </g>""",
        sparkle(295, 21, 1.2), sparkle(365, 121, .8),
    ])
    dossier(out_dir, project, diagram, brass)


def make_drishtinet(out_dir):
    network = "M1 4h5v5H1ZM12 1h5v5h-5ZM9 12h5v5H9ZM6 6l6-2M5 9l4 4m5-7-2 6"
    project = Project("DrishtiNet", "Local network evidence", network,
                      ("Trace network flows and paths locally.",
                       "Export a redacted report you can share."),
                      "TAURI  /  PYTHON  /  SQLITE", ROSE, "Buildathon ’26 · Regional Finalist")
    ruby = """
      <radialGradient id="ruby" cx=".31" cy=".21" r=".78">
        <stop stop-color="#fff7dd"/><stop offset=".23" stop-color="#f79a82"/>
        <stop offset=".52" stop-color="#c14642"/><stop offset=".83" stop-color="#592132"/>
        <stop offset="1" stop-color="#fa8874"/>
      </radialGradient>
      <linearGradient id="server">
        <stop stop-color="#561c27"/><stop offset=".09" stop-color="#ac454d"/>
        <stop offset=".27" stop-color="#fe9886"/><stop offset=".56" stop-color="#973f42"/>
        <stop offset=".87" stop-color="#421b2c"/><stop offset="1" stop-color="#964549"/>
      </linearGradient>
    """
    diagram = [
        orbit(203, 113, 180, 56, -4, ROSE),
        """
        <g stroke="#8fadd0" opacity=".56">
          <ellipse cx="196" cy="111" rx="148" ry="52" stroke-dasharray="3 4"/>
          <ellipse cx="196" cy="111" rx="109" ry="38" stroke-dasharray="1 5"/>
          <path d="M49 113 148 166 231 129M148 66V166L337 82M49 113 229 42 298 158 148 166"/>
          <path d="M229 42 148 66 298 158 337 82" stroke-dasharray="3 4"/>
        </g>
        """,
        trace("M49 100Q94 12 148 52Q211 64 231 115Q257 31 337 73", ROSE),
        """
        <path d="M77 57l9-1-1 8M193 65l3 8-8 2M265 60l9 1-3 8" stroke="#fff0d6" stroke-width="2.6"/>
        """,
    ]
    for x, y, scale, color in [(229, 42, .5, BLUE), (298, 158, .58, BLUE),
                               (148, 166, .77, BLUE), (148, 66, 1, ROSE),
                               (49, 113, 1.07, ROSE), (231, 129, 1.05, ROSE)]:
        diagram.append(f"""
        <g transform="translate({x} {y}) scale({scale})">
          {shade(0,10,42,16)}
          <ellipse rx="34" ry="16" stroke="{color}" stroke-opacity=".53"/>
          <path d="M-24-4V3a24 10 0 0 0 48 0v-7" fill="url(#edge)" stroke="{color}"/>
          <ellipse cy="-4" rx="24" ry="10" fill="url(#metal)" stroke="{color}"/>
          <ellipse cy="-4" rx="19" ry="7" fill="#111626" stroke="{color}"/>
          <circle cy="-16" r="14" fill="{'url(#ruby)' if color==ROSE else 'url(#metal)'}" stroke="{color}"/>
          <path d="M-8-21q2-5 8-5" stroke="#fff5db" opacity=".8" stroke-width="2.5"/>
        </g>""")
    diagram.append(base(345, 96, .87))
    for y in (84, 64, 44):
        diagram.append(f"""
        <g transform="translate(345 {y})">
          <path d="M-34-12V3a34 13 0 0 0 68 0v-15Z" fill="url(#server)" stroke="{ROSE}"/>
          <ellipse rx="34" ry="13" cy="-12" fill="#74373b" stroke="#ffd3cb" stroke-width="1.5"/>
          <path d="M-31 2a31 12 0 0 0 62 0" stroke="{ROSE}" opacity=".65"/>
          <path d="M25 4v1M20 6v1" stroke="#ffebdc" stroke-width="2.6"/>
        </g>""")
    diagram.extend([
        f'<ellipse cx="345" cy="32" rx="28" ry="9" fill="url(#glass)" stroke="{ROSE}"/>',
        sparkle(337, 19, .9), sparkle(112, 42, .86), sparkle(287, 58, 1.22),
    ])
    dossier(out_dir, project, diagram, ruby)


def make_dock_buttons(out_dir):
    buttons = [
        ("live", 140, "Live demo", MINT, "M1 2h16v11H1Z M7 5l4 2.5-4 2.5Z M5 16h8"),
        ("arch", 158, "Architecture", BLUE, "M9 1l8 4-8 4-8-4Z M1 9l8 4 8-4 M1 13l8 4 8-4"),
        ("repo", 146, "Repository", GOLD, "M2 15V3q0-2 2-2h12v12H4a2 2 0 0 0 0 4h12 M6 1v7l2.5-2L11 8V1"),
    ]
    for name, width, caption, color, icon in buttons:
        parts = [
            open_svg(width, 36, caption, extra_defs=FRAME_PAINT),
            chassis_rect(width, 36, rx=10, fill="url(#gPlate)", stroke="url(#gRim)"),
            glyph(12, 9, icon, color),
            f'<text x="39" y="23" font-family="{SANS}" fill="{INK}" font-size="13" font-weight="600">{caption}</text>',
            glyph(width - 24, 13, "M0 9 9 0M2 0h7v7", MUTED),
            close_svg(),
        ]
        (out_dir / f"dock-btn-{name}.svg").write_text("\n".join(parts), encoding="utf-8")


def main():
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for generate in (make_ensembyte, make_veylqorix, make_vercode, make_credow, make_drishtinet, make_dock_buttons):
        generate(out_dir)
    print("wrote five 860px system plates and three navigation buttons to assets/")


if __name__ == "__main__":
    main()
