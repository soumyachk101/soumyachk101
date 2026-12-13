"""Illustrate each selected system as a cutaway of its architecture.

[INPUT]: Project copy and vector paths use the frame, type and colors from theme.py.
[OUTPUT]: main writes five 860px system plates and three 36px dock links in assets/.
[POS]: The profile refresh builds self-contained images for README. STATIC=1 omits the signal pass.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

from theme import FRAME_PAINT, MONO, SANS, P, chassis_rect, close_svg, open_svg

MINT, BLUE, GOLD = P("sage_hi"), P("steel_hi"), P("champagne")
INK, MUTED, ROSE = P("ink"), P("muted"), P("garnet_hi")
HEIGHT = 226
CODE = "M5 4 0 9l5 5m8-10 5 5-5 5M11 1 7 17"
BRANCH = "M2 9h14M5 9q3 0 4-4t4-3h3M5 9q3 0 4 4t4 3h3"
SHIELD = "M9 1 16 4v4q0 6-7 9Q2 14 2 8V4Z M5.5 8.5l2.5 2.5 4.5-5"
TROPHY = "M4 2h10v4q0 6-5 6T4 6ZM4 4H1q0 6 5 6m8-6h3q0 6-5 6M9 12v4m-4 1h8"

STYLES = f"""
  text {{ font-family: {SANS}; fill: {INK}; }}
  .name {{ font-size: 46px; font-weight: 720; letter-spacing: -1.8px; }}
  .summary {{ font-size: 19px; fill: #d3dee9; }}
  .category, .stack, .caption {{
    font-family: {MONO}; font-size: 14px; font-weight: 550; fill: {MUTED};
  }}
  .category {{ font-weight: 650; letter-spacing: 1.35px; fill: currentColor; }}
  .stack {{ letter-spacing: .7px; }}
  .caption {{
    font-size: 12.5px; letter-spacing: .25px; fill: #c8d9e8;
    paint-order: stroke; stroke: {P("chassis")}; stroke-width: 3;
  }}
  .award {{ font-size: 15px; font-weight: 620; fill: {GOLD}; }}
"""

SIGNAL_PASS = """
  @media (prefers-reduced-motion: no-preference) {
    :root:not(:target) .signal {
      animation: flow 1.6s cubic-bezier(.34,.05,.45,.95) .1s both;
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
    """The glass, milled edges and circuit grid share the system's accent."""
    return f"""
  <radialGradient id="bloom">
    <stop stop-color="{accent}" stop-opacity=".16"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="falloff">
    <stop stop-color="white"/>
    <stop offset="1" stop-color="white" stop-opacity="0"/>
  </radialGradient>
  <mask id="fade"><rect x="397" y="2" width="460" height="222" fill="url(#falloff)"/></mask>
  <pattern id="mesh" width="44" height="22" patternUnits="userSpaceOnUse">
    <path d="M0 0 44 22M0 22 44 0" stroke="{accent}" stroke-opacity=".15" stroke-width=".75"/>
    <circle cx="22" cy="11" r="1" fill="{accent}" fill-opacity=".4"/>
  </pattern>
  <linearGradient id="metal" x2="1" y2="1">
    <stop stop-color="#526981"/><stop offset=".43" stop-color="#27374d"/>
    <stop offset=".5" stop-color="#213044"/><stop offset="1" stop-color="#0a1424"/>
  </linearGradient>
  <linearGradient id="rim" x2=".35" y2="1">
    <stop stop-color="#f5faff"/><stop offset=".28" stop-color="{accent}"/>
    <stop offset=".64" stop-color="#546b82"/><stop offset="1" stop-color="#adbdca"/>
  </linearGradient>
  <linearGradient id="edge">
    <stop stop-color="#40566c"/><stop offset=".08" stop-color="#1d2c40"/>
    <stop offset=".49" stop-color="#314456"/><stop offset=".5" stop-color="#122031"/>
    <stop offset=".91" stop-color="#101b29"/><stop offset="1" stop-color="#35495c"/>
  </linearGradient>
  <linearGradient id="glass" x2=".75" y2="1">
    <stop stop-color="{accent}" stop-opacity=".75"/><stop offset=".41" stop-color="{accent}" stop-opacity=".33"/>
    <stop offset=".42" stop-color="{accent}" stop-opacity=".2"/><stop offset="1" stop-color="{accent}" stop-opacity=".04"/>
  </linearGradient>
  <linearGradient id="foil" x2="1" y2=".22">
    <stop stop-color="{accent}"/><stop offset=".29" stop-color="#fff"/>
    <stop offset=".54" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity=".56"/>
  </linearGradient>
"""


def glyph(x, y, d, color):
    return (f'<path transform="translate({x} {y})" d="{d}" fill="none" stroke="{color}" '
            'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/>')


def text(x, y, style, value, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{escape(value)}</text>'


def label(x, y, value):
    return text(x, y, "caption", value, "middle")


def trace(d, color):
    """Keep the complete route visible if the image viewer ignores CSS or animation."""
    signal = ""
    if os.environ.get("STATIC") != "1":
        signal = (f'<path d="{d}" class="signal" pathLength="100" stroke="#f7fcff" '
                  'stroke-width="2.5" stroke-dasharray="10 120" stroke-dashoffset="15"/>')
    return (f'<path d="{d}" stroke="{color}" stroke-width="7" stroke-opacity=".08"/>'
            f'<path d="{d}" stroke="{color}" stroke-width="1.6"/>{signal}')


def base(x, y, scale=1):
    """Isometric socket with a front bevel and recessed top."""
    return f"""
    <g transform="translate({x} {y}) scale({scale})">
      <path d="M-70 0v10L0 45l70-35V0" fill="url(#edge)" stroke="#526c82"/>
      <path d="M-70 0 0-35 70 0 0 35Z" fill="url(#metal)" stroke="url(#rim)"/>
      <path d="M-57 0 0-28.5 57 0 0 28.5Z" fill="#0f1e2e" stroke="#4f697f"/>
      <path d="M-60 9-7 35.5M7 35.5 60 9" stroke="#879aac" stroke-opacity=".47"/>
    </g>"""


def dossier(out_dir, project, diagram):
    height = HEIGHT + (29 if project.honor else 0)
    title = f"{project.name}: {project.category}"
    description = " ".join((*project.copy, project.stack, project.honor)).strip()
    css = STYLES if os.environ.get("STATIC") == "1" else STYLES + SIGNAL_PASS
    svg = open_svg(860, height, title, css, materials(project.accent))
    parts = [
        svg,
        f"<desc>{escape(description)}</desc>",
        chassis_rect(860, height, rx=14),
        f'<g transform="translate(0 {(height-HEIGHT)/2})" aria-hidden="true">',
        '<ellipse cx="627" cy="113" rx="230" ry="111" fill="url(#bloom)"/>',
        '<rect x="397" y="2" width="460" height="222" fill="url(#mesh)" mask="url(#fade)"/>',
        '<g transform="translate(430)" fill="none" stroke-linejoin="round" stroke-linecap="round">',
        *diagram,
        '</g></g>',
        f'<g color="{project.accent}">',
        glyph(33, 24, project.glyph, project.accent),
        text(62, 38, "category", project.category.upper()),
        '</g>',
        text(30, 91, "name", project.name),
        text(32, 126, "summary", project.copy[0]),
        text(32, 151, "summary", project.copy[1]),
        glyph(33, 181, CODE, MUTED),
        text(62, 195, "stack", project.stack),
    ]
    if project.honor:
        parts.extend([glyph(33, 209, TROPHY, GOLD), text(62, 224, "award", project.honor)])
    output = "\n".join(part.rstrip() for part in parts + [close_svg()]) + "\n"
    (out_dir / f"card-{project.name.lower()}.svg").write_text(output, encoding="utf-8")


def make_ensembyte(out_dir):
    project = Project("Ensembyte", "Agent orchestration", BRANCH,
                      ("Run coding agents in parallel.",
                       "Hydra isolates each agent in a Git worktree."),
                      "SWIFT  /  RUST", MINT)
    diagram = [
        '<path d="M12 72 89 110 12 148M37 59l77 39M37 161l77-39" stroke="#577e86" opacity=".65"/>',
        trace("M99 111 197 62h46l44-22", MINT),
        trace("M99 111H321", BLUE),
        trace("M99 111 197 160h46l44 22", MINT),
        f'<path d="M176 106v10m6-10v10m6-10v10M208 57v10m0 88v10" stroke="{MINT}" opacity=".6"/>',
        base(99, 117, 1.1),
        base(99, 104, .94),
        f"""
        <path d="M45 86v15l54 27 54-27V86Z" fill="url(#edge)" stroke="{MINT}"/>
        <path d="M45 86 99 59 153 86 99 113Z" fill="#142c36" stroke="{MINT}"/>
        <path d="M45 86 99 59 153 86 99 113Z" fill="url(#glass)"/>
        <path d="M54 86 99 63.5 144 86 99 108.5Z" stroke="url(#rim)" stroke-opacity=".56"/>
        <path d="M78 86h43M92 86l14-9h8m-22 9 14 9h8" stroke="#d6fff5" stroke-width="2.5"/>
        <path d="M51 96l43 21.5m10 0L147 96" stroke="{MINT}" stroke-dasharray="2 3"/>
        """,
        label(99, 190, "Hydra"),
    ]
    for x, y, color in [(287, 40, MINT), (321, 111, BLUE), (287, 182, MINT)]:
        diagram.extend([
            base(x, y, .62),
            f"""
            <g transform="translate({x} {y-8})">
              <path d="M-37 0v6L0 25 37 6V0Z" fill="url(#edge)" stroke="{color}" stroke-opacity=".65"/>
              <path d="M-37 0 0-19 37 0 0 19Z" fill="#173143" stroke="{color}" stroke-width="1.35"/>
              <path d="M-37 0 0-19 37 0 0 19Z" fill="{color}" fill-opacity=".17"/>
              <g transform="matrix(1 .5 -1 .5 0 0)" stroke="{color}" stroke-width="2">
                <path d="M-6-4V4m0 0q0-5 6-5t6-4"/>
                <circle cx="-6" cy="-7" r="2.5"/><circle cx="-6" cy="7" r="2.5"/>
                <circle cx="6" cy="-7" r="2.5"/>
              </g>
            </g>""",
        ])
    diagram.append(label(225, 136, "Worktrees"))
    dossier(out_dir, project, diagram)


def make_veylqorix(out_dir):
    project = Project("Veylqorix", "Security & quality", SHIELD,
                      ("Unify scanner findings in a single schema.",
                       "A Rust engine applies deterministic rules."),
                      "TYPESCRIPT  /  RUST", BLUE)
    diagram = []
    for y, color in [(57, BLUE), (110, MINT), (163, GOLD)]:
        diagram.append(trace(f"M46 {y}h35L134 110", color))
        diagram.append(f"""
        <g transform="translate(46 {y})">
          <path d="M-23-1v7L0 18 23 6V-1Z" fill="url(#edge)" stroke="#587796"/>
          <path d="M-23-1 0-13 23-1 0 11Z" fill="url(#metal)" stroke="url(#rim)"/>
          <path d="M-12-1 0-7 12-1 0 5Z" fill="{color}" stroke="#d6e7f4"/>
        </g>""")
    diagram.extend([
        label(50, 201, "Scanners"),
        trace("M134 110H292", MINT),
        base(209, 144, 1.15),
        '<ellipse cx="209" cy="144" rx="46" ry="22" stroke="#9fcee9" stroke-dasharray="3 4"/>',
    ])
    for i in range(3):
        diagram.append(f"""
        <g transform="translate({167 + 33 * i} {35 + 13 * i}) skewY(-25)">
          <rect x="-24" width="48" height="104" rx="5" fill="url(#glass)" stroke="url(#rim)"/>
          <rect x="-20" y="4" width="40" height="96" rx="3" stroke="#d8eeff" stroke-opacity=".4"/>
          <path d="M-14 14H4m-18 6h9M8 90h7m-7 4h7" stroke="#daefff" stroke-width="1.5"/>
        </g>""")
    diagram.extend([
        f"""
        <g transform="translate(237 108) skewY(-25)">
          <path d="M0-31 26-20v16Q26 20 0 34-26 20-26-4v-16Z" fill="#112c45" stroke="url(#rim)" stroke-width="2"/>
          <path d="M0-26 21-17v13Q21 17 0 29-21 17-21-4v-13Z" fill="url(#glass)" stroke="{BLUE}"/>
          <path d="M-11-1-3 7 11-9" stroke="#f4fbff" stroke-width="3.5"/>
        </g>
        <path d="M292 110l39-27h20M292 110l39 27h20" stroke="{BLUE}" stroke-width="1.6"/>
        <circle cx="351" cy="83" r="11" fill="#173a3a" stroke="{MINT}"/>
        <path d="M346 82l4 4 6-7" stroke="{MINT}" stroke-width="2"/>
        <circle cx="351" cy="137" r="11" fill="#37222e" stroke="{ROSE}"/>
        <path d="M347 133l8 8m0-8-8 8" stroke="{ROSE}" stroke-width="2"/>
        """,
        label(210, 213, "Rust gate"),
        label(351, 58, "Pass"),
        label(351, 172, "Block"),
    ])
    dossier(out_dir, project, diagram)


def make_vercode(out_dir):
    review = "M1 3h16v10h-6l-4 4v-4H1ZM5 7h8m-8 3h5"
    project = Project("VERCODE", "Pull request review", review,
                      ("Run static checks, then route diffs to an LLM.",
                       "Post findings as inline PR comments."),
                      "TYPESCRIPT  /  MONOREPO", MINT)
    diagram = [
        trace("M99 96l82 41h51l79-39", MINT),
        f"""
        <g transform="translate(21 63) skewY(-15)">
          <rect y="8" width="116" height="106" rx="8" fill="url(#edge)" stroke="#4c6175"/>
          <rect y="4" width="116" height="106" rx="8" fill="url(#edge)" stroke="#637b92"/>
          <rect width="116" height="106" rx="8" fill="url(#metal)" stroke="url(#rim)"/>
          <path d="M13 16h13m7 0h22M13 27h31m7 0h27M13 88h18m7 0h46" stroke="#849eb8" stroke-width="3"/>
          <rect x="7" y="37" width="102" height="18" rx="2" fill="#462e3a" stroke="{ROSE}" stroke-opacity=".52"/>
          <rect x="7" y="60" width="102" height="18" rx="2" fill="#133e3b" stroke="{MINT}" stroke-opacity=".58"/>
          <path d="M14 46h6m10 0h16m7 0h18" stroke="{ROSE}" stroke-width="2.4"/>
          <path d="M14 69h6m-3-3v6m10-3h26m7 0h21m7 0h9" stroke="{MINT}" stroke-width="2.4"/>
        </g>
        """,
        base(206, 139, .66),
        f"""
        <path d="M165 124v9l41 21 41-21v-9" fill="url(#edge)" stroke="{MINT}"/>
        <path d="M165 124l41-21 41 21-41 21Z" fill="url(#metal)" stroke="{MINT}"/>
        <path d="M173 124l33-17 33 17-33 17Z" fill="url(#glass)" stroke="{MINT}"/>
        <path d="M206 112q0 12 22 12-22 0-22 12 0-12-22-12 22 0 22-12Z" fill="url(#foil)"/>
        <g transform="translate(267 62) skewY(-15)">
          <path d="M4 12q0-8 8-8h94q8 0 8 8v61q0 8-8 8H45L22 96V81H12q-8 0-8-8Z" fill="url(#edge)" stroke="{MINT}"/>
          <path d="M0 8q0-8 8-8h94q8 0 8 8v61q0 8-8 8H41L18 92V77H8q-8 0-8-8Z" fill="#173343" stroke="url(#rim)"/>
          <path d="M0 8q0-8 8-8h94q8 0 8 8v61q0 8-8 8H41L18 92V77H8q-8 0-8-8Z" fill="url(#glass)"/>
          <circle cx="21" cy="22" r="10" fill="#163b3e" stroke="{MINT}"/>
          <path d="M17 22l3 3 6-7" stroke="{MINT}" stroke-width="2"/>
          <path d="M39 21h40M15 44h79m-79 12h53" stroke="#d2ede6" stroke-width="3"/>
        </g>""",
        label(78, 199, "PR diff"),
        label(206, 199, "Routed LLM"),
        label(318, 199, "Inline finding"),
    ]
    dossier(out_dir, project, diagram)


def make_credow(out_dir):
    card = "M1 3h16v12H1Zm0 4h16M4 11h3"
    project = Project("Credow", "On-chain corporate credit", card,
                      ("Issue corporate credit on Algorand.",
                       "Claim via x402 and keep the rest in a vault."),
                      "TYPESCRIPT  /  ALGORAND", GOLD, "FusioniX ’26 · Joint Winner")
    diagram = [
        trace("M100 114h92l87-44", GOLD),
        trace("M192 114l87 44", BLUE),
        f"""
        <circle cx="192" cy="114" r="4" fill="#182538" stroke="{GOLD}" stroke-width="2"/>
        <g transform="translate(21 84) skewY(-20)">
          <rect x="6" y="9" width="144" height="92" rx="10" fill="url(#metal)" stroke="#697e91"/>
          <rect x="3" y="5" width="144" height="92" rx="10" fill="url(#edge)" stroke="#a38d70"/>
          <rect width="144" height="92" rx="10" fill="#342d27" stroke="url(#rim)" stroke-width="1.4"/>
          <rect width="144" height="92" rx="10" fill="url(#glass)"/>
          <rect x="13" y="17" width="26" height="20" rx="4" fill="url(#foil)"/>
          <path d="M13 27h26M20 17v20m12-20v20" stroke="#9e8156"/>
          <path d="M48 23q3 4 0 8m4-12q5 8 0 16m4-20q7 12 0 24" stroke="{GOLD}" stroke-width="1.5"/>
          <g fill="none" stroke="{GOLD}" stroke-opacity=".44">
            <path d="M64 0Q125 58 90 92M75 0q57 51 26 92M86 0q53 45 26 92M97 0q49 40 26 92M108 0q44 36 26 92"/>
          </g>
          <path d="M15 62h16m8 0h16m8 0h16m-64 14h39" stroke="url(#foil)" stroke-width="3.5"/>
        </g>
        """,
        label(95, 202, "Treasury"),
    ]
    for i in range(4):
        diagram.append(f"""
        <g transform="translate(278 {61-9*i})">
          <path d="M-32 0v9a32 13 0 0 0 64 0V0Z" fill="#735636" stroke="{GOLD}"/>
          <path d="M-32 0v9a32 13 0 0 0 64 0V0Z" fill="url(#foil)" fill-opacity=".5"/>
          <ellipse rx="32" ry="13" fill="#70573a" stroke="{GOLD}"/>
        </g>""")
    diagram.extend([
        f"""
        <ellipse cx="278" cy="34" rx="27" ry="10" fill="url(#glass)" stroke="{GOLD}"/>
        <path d="M267 34l11-6 11 6-11 6Z" fill="url(#foil)"/>
        <g transform="translate(243 131)">
          <path d="M0 0l46-23 48 21-46 23Z" fill="url(#metal)" stroke="url(#rim)"/>
          <path d="M0 0v58l48 21V21Z" fill="url(#edge)" stroke="#748aa0"/>
          <g transform="translate(48 21) skewY(-26.565) scale(1.4375 1)">
            <rect width="32" height="58" fill="url(#metal)" stroke="url(#rim)"/>
            <rect x="3" y="5" width="26" height="48" rx="2" fill="#172639" stroke="{BLUE}"/>
            <g transform="translate(16 29) scale(.64 1)" stroke="{GOLD}">
              <circle r="14" fill="url(#metal)"/><circle r="11" fill="#102134"/>
              <path d="M0-12V12M-10-6 10 6m0-12-20 12" stroke-width="2.5"/>
              <circle r="4" fill="url(#foil)"/>
            </g>
          </g>
          <path d="M8 16l30 13M8 22l30 13M8 28l30 13" stroke="#738da1"/>
        </g>""",
        label(357, 56, "x402 claim"),
        label(368, 146, "Yield"),
        label(368, 162, "vault"),
    ])
    dossier(out_dir, project, diagram)


def make_drishtinet(out_dir):
    network = "M1 4h5v5H1ZM12 1h5v5h-5ZM9 12h5v5H9ZM6 6l6-2M5 9l4 4m5-7-2 6"
    project = Project("DrishtiNet", "Local network evidence", network,
                      ("Trace network flows and paths locally.",
                       "Export a redacted report you can share."),
                      "TAURI  /  PYTHON  /  SQLITE", ROSE, "Buildathon ’26 · Regional Finalist")
    diagram = [
        """
        <g stroke="#7391b0" opacity=".52">
          <ellipse cx="190" cy="112" rx="177" ry="75" stroke-dasharray="1 6"/>
          <ellipse cx="190" cy="112" rx="151" ry="62"/>
          <ellipse cx="190" cy="112" rx="126" ry="50" stroke-dasharray="5 4"/>
          <path d="M42 111 151 165 239 121M151 58v107L335 73M42 111 237 44 294 147 151 165"/>
          <path d="M237 44 151 58l143 89 41-74" stroke-dasharray="3 3"/>
        </g>
        """,
        trace("M42 111 151 58 239 121 335 73", ROSE),
        f"""
        <path d="M9 111h9m175-82v8m164 74h9m-173 76v8" stroke="#829eb7"/>
        <path d="M90 82l8 2-4 8M194 82l3 9-9 1M283 93l8 2-3 8" stroke="{ROSE}" stroke-width="2"/>
        """,
    ]
    for x, y, scale, color in [(237, 44, .4, BLUE), (294, 147, .48, BLUE),
                               (151, 165, .8, BLUE), (151, 58, .9, ROSE),
                               (42, 111, 1, ROSE), (239, 121, 1, ROSE)]:
        diagram.append(f"""
        <g transform="translate({x} {y}) scale({scale})">
          <ellipse rx="30" ry="15" stroke="{color}" stroke-opacity=".53"/>
          <path d="M-19-5v7a19 9 0 0 0 38 0v-7" fill="url(#edge)" stroke="{color}"/>
          <ellipse cy="-5" rx="19" ry="9" fill="url(#metal)" stroke="{color}"/>
          <ellipse cy="-5" rx="10" ry="5" fill="{color}"/>
        </g>""")
    diagram.extend([
        base(335, 86, .66),
        f"""
        <ellipse cx="335" cy="86" rx="34" ry="17" fill="url(#glass)" stroke="{ROSE}"/>
        <path d="M310 44v39a25 10 0 0 0 50 0V44Z" fill="#41202c" stroke="{ROSE}"/>
        <path d="M310 44v39a25 10 0 0 0 50 0V44Z" fill="url(#glass)"/>
        <path d="M310 57a25 10 0 0 0 50 0m-50 13a25 10 0 0 0 50 0" stroke="{ROSE}"/>
        <ellipse cx="335" cy="44" rx="25" ry="10" fill="#985459" stroke="#ffd3cb" stroke-width="1.5"/>
        <ellipse cx="335" cy="44" rx="20" ry="7" fill="url(#glass)" stroke="{ROSE}"/>
        <path d="M353 54v2m0 11v2m0 11v2" stroke="#ffd3cb" stroke-width="3"/>
        """,
        label(45, 149, "Gateway"),
        label(150, 27, "Identity"),
        label(151, 202, "API"),
        label(239, 160, "Service"),
        label(338, 136, "Critical DB"),
    ])
    dossier(out_dir, project, diagram)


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
