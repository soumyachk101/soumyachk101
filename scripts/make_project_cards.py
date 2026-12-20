"""Pair portfolio book jackets with project summaries and example workflows.

[INPUT]: portfolio_art embeds local cover WebPs. project_demos draws the five interface strips.
[OUTPUT]: Five pairs of 860px and 470px project SVGs and three standalone dock links in assets/.
[POS]: README selects the phone layout at 600px. STATIC=1 removes one-time UI movement.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

import project_demos as demos
from bengal_print import INK, MUTED, PAPER, RULE, SERIF, TEAL
from portfolio_art import image
from project_demos import glyph, text
from theme import MONO, SANS, close_svg, open_svg

DESKTOP = (860, 300)
MOBILE = (470, 352)
TROPHY = "M-5-7H5V-3Q5 3 0 3T-5-3ZM-5-5H-8Q-8 1-3 1M5-5H8Q8 1 3 1M0 3V8M-4 8H4"
MOTION = """
  @media (prefers-reduced-motion: no-preference) {
    .notice {animation:settle .66s cubic-bezier(.21,.76,.26,1) 1}
    .spin {animation:turn 1.2s ease-out 1}
    .pass {animation:trace 1.2s ease-out 1}
    @keyframes settle {from {transform:translateY(3px);opacity:.78} to {transform:translateY(0);opacity:1}}
    @keyframes turn {from {transform:rotate(-270deg)} to {transform:rotate(0)}}
    @keyframes trace {from {stroke-dashoffset:30} to {stroke-dashoffset:-314}}
  }
"""

BINDING = """
  <clipPath id="cover"><rect width="180" height="240" rx="4"/></clipPath>
  <clipPath id="interface"><rect width="420" height="74" rx="10"/></clipPath>
  <linearGradient id="spine">
    <stop stop-color="#101a34" stop-opacity=".55"/>
    <stop offset=".016" stop-color="#fff" stop-opacity=".19"/>
    <stop offset=".028" stop-color="#fff" stop-opacity=".36"/>
    <stop offset=".045" stop-color="#090c22" stop-opacity=".03"/>
    <stop offset=".058" stop-color="#0d1532" stop-opacity=".22"/>
    <stop offset=".068" stop-color="#fff" stop-opacity=".24"/>
    <stop offset=".082" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".96" stop-color="#fff" stop-opacity="0"/>
    <stop offset=".985" stop-color="#fff" stop-opacity=".13"/>
    <stop offset="1" stop-color="#132137" stop-opacity=".22"/>
  </linearGradient>
  <linearGradient id="pages" x2="0" y2="1">
    <stop stop-color="#c3bac3"/><stop offset=".25" stop-color="#fff9ec"/>
    <stop offset=".31" stop-color="#cfc7c3"/><stop offset=".5" stop-color="#faf4ee"/>
    <stop offset=".67" stop-color="#c1bcbe"/><stop offset=".84" stop-color="#f4f0e7"/>
    <stop offset="1" stop-color="#a19aa2"/>
  </linearGradient>
  <filter id="penumbra" x="-30%" y="-30%" width="170%" height="170%" color-interpolation-filters="sRGB">
    <feGaussianBlur stdDeviation="9"/>
  </filter>
  <filter id="near" x="-20%" y="-20%" width="150%" height="150%" color-interpolation-filters="sRGB">
    <feGaussianBlur stdDeviation="3"/>
  </filter>
"""


@dataclass(frozen=True)
class Project:
    name: str
    subject: str
    stack: str
    copy: tuple[str, str]
    phone_copy: tuple[str, str, str, str]
    illustration: str
    slug: str
    tint: str
    ink: str
    accent: str
    face: str
    size: float
    angle: int
    honor: str = ""


def vercode_jacket():
    """A translucent violet diff sheet emerging from the review pane."""
    changes = []
    for y, color, length, sign in ((142, "#ffada9", 68, "M0 0h11"), (169, "#82f4d2", 82, "M0 0h11M5.5-5.5v11")):
        changes.append(f"""
        <rect x="24" y="{y-11}" width="132" height="22" rx="4" fill="{color}" opacity=".15"/>
        <path d="{sign}M24 0h{length}" transform="translate(31 {y})" fill="none" stroke="{color}"
          stroke-width="3" stroke-linecap="round"/>
        """)
    return f"""
      <defs>
        <linearGradient id="lilac" x2=".45" y2="1">
          <stop stop-color="#e3ddfa"/><stop offset=".52" stop-color="#c3b2f3"/><stop offset="1" stop-color="#9875da"/>
        </linearGradient>
        <linearGradient id="glass" x2=".75" y2="1">
          <stop stop-color="#674cae"/><stop offset=".45" stop-color="#291e62"/><stop offset="1" stop-color="#251847"/>
        </linearGradient>
        <linearGradient id="polish" x2="1" y2=".35">
          <stop stop-color="#fff"/><stop offset=".13" stop-color="#a28adf"/>
          <stop offset=".43" stop-color="#433074"/><stop offset=".67" stop-color="#b7a9ed"/>
          <stop offset="1" stop-color="#f5eeff"/>
        </linearGradient>
      </defs>
      <rect width="180" height="240" fill="url(#lilac)"/>
      <g transform="rotate(-13 90 155)">
        <rect x="10" y="108" width="160" height="108" rx="13" fill="#392373" opacity=".6" filter="url(#penumbra)"/>
        <rect x="10" y="106" width="160" height="101" rx="10" fill="url(#glass)" stroke="url(#polish)" stroke-width="3"/>
        <rect x="10" y="99" width="160" height="101" rx="10" fill="#7762be" stroke="url(#polish)" stroke-width="3"/>
        <rect x="10" y="92" width="160" height="101" rx="10" fill="url(#glass)" stroke="url(#polish)" stroke-width="2.5"/>
        <path d="M12 116h156" stroke="#aa93dd" opacity=".63"/>
        <path d="M24 106h27m6 0h9m6 0h34M25 123h67m6 0h26" stroke="#e5ddff" stroke-width="3.5" stroke-linecap="round"/>
        {''.join(changes)}
        <path d="M12 103Q12 94 21 94H145L34 191H18Q12 191 12 182Z" fill="white" opacity=".08"/>
        <path d="M112 173h48v30h-26l-12 9v-9h-10z" fill="url(#polish)" stroke="#432b78"
              stroke-width="4" stroke-linejoin="round"/>
        <path d="M112 170h48v30h-26l-12 9v-9h-10z" fill="#e9deff" stroke="#fff" stroke-linejoin="round"/>
        <path d="M127 185l6 6 12-13" stroke="#6246a7" stroke-width="4" fill="none" stroke-linecap="round"/>
      </g>
    """


def jacket(project, index, phone):
    x, y, scale = (26, 31, .78) if phone else (49, 27, 1)
    cover = image(f"work-{project.slug}.webp", 0, 0, 180, 240) if project.slug else vercode_jacket()
    return f"""
      <g transform="translate({x} {y}) scale({scale}) rotate({project.angle} 90 120)" aria-hidden="true">
        <rect x="3" y="13" width="178" height="237" rx="7" fill="#122449" opacity=".23" filter="url(#penumbra)"/>
        <rect x="0" y="8" width="179" height="239" rx="6" fill="#0c1630" opacity=".26" filter="url(#near)"/>
        <rect y="7" width="180" height="240" rx="4" fill="{project.ink}"/>
        <path d="M5 236h172v8H12q-7 0-7-4Z" fill="url(#pages)"/>
        <g clip-path="url(#cover)">
          {cover}
          <path d="M20 29H166" stroke="{project.ink}" stroke-width="1" opacity=".85"/>
          {text(20,23,f"No. {index:02}",13.5,project.ink,font=SANS,weight=650,spacing=.3)}
          {text(166,23,"SC",13.5,project.ink,font=SANS,weight=650,spacing=1.2,anchor="end")}
          {text(93,57,project.name,project.size,project.ink,font=project.face,weight=700,spacing=-.9,anchor="middle")}
          {text(93,73,project.subject.upper(),9.75,project.ink,weight=650,spacing=.9,anchor="middle")}
          <rect width="180" height="240" fill="url(#spine)"/>
        </g>
        <rect x=".5" y=".5" width="179" height="239" rx="4" fill="none" stroke="#0e2048" opacity=".24"/>
        <path d="M2 12V4Q2 1 6 1H175" fill="none" stroke="#fff" opacity=".48"/>
      </g>
    """


def title_block(project, phone):
    x, title_y = (189, 79) if phone else (273, 86)
    heading = text(x-1,title_y,project.name,36 if phone else 46,INK,font=SERIF,weight=700,spacing=-1.5)
    body = [heading]
    if phone:
        body.append(text(x,37,project.subject.upper(),11.5,project.accent,font=MONO,weight=630,spacing=1.15))
        for row, line in enumerate(project.phone_copy):
            body.append(text(x,title_y+30+row*22,line,17,MUTED,weight=470))
        body.append(text(x,206,project.stack,13.5,project.accent,font=MONO,weight=600))
    else:
        body.append(text(x,40,project.stack,14,project.accent,font=MONO,weight=600,spacing=.4))
        for row, line in enumerate(project.copy):
            body.append(text(x,title_y+35+row*26,line,19,MUTED,weight=450))
    if project.honor:
        hx, hy = (28,249) if phone else (821, 39)
        body.append(text(hx+25 if phone else hx,hy,project.honor,15,"#825009",weight=630,
                         anchor="start" if phone else "end"))
        if phone:
            body.append(glyph(hx+8,hy-5,TROPHY,"#af7118"))
    return "\n".join(body)


def write_project(out_dir, project, demo, index, *, phone=False):
    width, height = MOBILE if phone else DESKTOP
    if phone and project.honor:
        height += 34
    motion = "" if os.getenv("STATIC") == "1" else MOTION
    desc = " ".join(filter(None, (*project.copy, project.stack + ".", project.honor, project.illustration)))
    defs = BINDING + f"""
      <linearGradient id="paper" x2="{'.72' if phone else '.87'}" y2=".28">
        <stop stop-color="{project.tint}"/><stop offset=".6" stop-color="{PAPER}"/>
        <stop offset="1" stop-color="#f8fbff"/>
      </linearGradient>
    """
    opening = open_svg(width,height,f"{project.name} · {project.subject}",motion,defs)
    if phone and not motion:
        opening = opening.replace("<svg ", '<svg id="still" ', 1)
    x, y, scale = (25, height-112, 1) if phone else (272, 177, 1.305)
    body = f"""{opening}
      <desc>{escape(desc)}</desc>
      <rect x=".75" y=".75" width="{width-1.5}" height="{height-1.5}" rx="16"
            fill="url(#paper)" stroke="{RULE}" stroke-width="1.5"/>
      {jacket(project,index,phone)}
      {title_block(project,phone)}
      <g transform="translate({x} {y}) scale({scale})" aria-hidden="true">
        <rect y="3" width="420" height="74" rx="10" fill="#122a50" opacity=".035"/>
        <rect width="420" height="74" rx="10" fill="#fff" stroke="{demos.BORDER}"/>
        <g clip-path="url(#interface)">{demo}</g>
      </g>
    {close_svg()}"""
    prefix = "mobile" if phone else "card"
    output = "\n".join(line.rstrip() for line in body.splitlines() if line.strip()) + "\n"
    (out_dir / f"{prefix}-{project.name.lower()}.svg").write_text(output, encoding="utf-8")


def projects():
    yield Project(
        "Ensembyte", "Desktop tools", "Swift · Rust",
        ("Run coding agents side by side on your desktop.", "Hydra gives each agent a separate Git worktree."),
        ("Run coding agents in", "parallel on your desktop.", "Hydra gives each agent", "a separate Git worktree."),
        "Example tasks in separate Git branches.",
        "ensembyte", "#f4e8dd", "#45251b", "#884723", SERIF, 26, -5,
    ), demos.hydra()
    yield Project(
        "Veylqorix", "Release checks", "TypeScript · Rust",
        ("Catch missing security checks before you ship.", "A Rust engine applies one policy across scanners."),
        ("Spot skipped checks before", "you ship. A Rust engine", "applies one security policy", "across all scanners."),
        "Example gate and scanner decisions.",
        "veylqorix", "#d6eeef", "#082e46", "#075e73", MONO, 23, 4,
    ), demos.gate()
    yield Project(
        "VERCODE", "Code review", "TypeScript · Monorepo",
        ("Pair static checks with AI review. Get feedback", "on the exact lines you changed in a pull request."),
        ("Combine static checks and", "AI review. Read feedback", "on the lines you changed", "in each pull request."),
        "Example inline review of an unintended fallback value.",
        "", "#ece6ff", "#332456", demos.PURPLE, SANS, 26, -4,
    ), demos.review()
    yield Project(
        "Credow", "Finance", "TypeScript · Algorand",
        ("Teams claim corporate credit on Algorand via x402.", "Unused credit earns yield in a vault."),
        ("Teams claim credit on", "Algorand via x402.", "Unused credit earns", "yield in a vault."),
        "Example credit claim and vault allocation.",
        "credo", "#d6f0e9", "#acffdf", TEAL, SERIF, 32, 4, "FusioniX ’26 · Joint Winner",
    ), demos.treasury()
    yield Project(
        "DrishtiNet", "Network analysis", "Tauri · Python · SQLite",
        ("Trace network traffic locally, even when offline.", "Redact identifiers before sharing a report."),
        ("Study network traffic on", "your laptop, even offline.", "Redact identifiers before", "sharing a report."),
        "Example route between a gateway, an API and a database.",
        "drishtinet", "#dce7ff", "#162c80", demos.BLUE, SANS, 26, -4, "Buildathon ’26 · Regional Finalist",
    ), demos.network()


def make_dock_buttons(out_dir):
    buttons = [
        ("live",140,"Live demo","M1 2h16v11H1Z M7 5l4 2.5-4 2.5Z M5 16h8"),
        ("arch",158,"Architecture","M9 1l8 4-8 4-8-4Z M1 9l8 4 8-4 M1 13l8 4 8-4"),
        ("repo",146,"Repository","M2 15V3q0-2 2-2h12v12H4a2 2 0 0 0 0 4h12 M6 1v7l2.5-2L11 8V1"),
    ]
    for name, width, caption, icon in buttons:
        parts = [
            open_svg(width,36,caption),
            f'<rect x=".5" y=".5" width="{width-1}" height="35" rx="9" fill="{PAPER}" stroke="#9bb4da"/>',
            glyph(12,9,icon,demos.BLUE),
            text(39,23,caption,13,INK,weight=600),
            glyph(width-24,13,"M0 9 9 0M2 0h7v7",demos.BLUE),
            close_svg(),
        ]
        (out_dir / f"dock-btn-{name}.svg").write_text("\n".join(parts), encoding="utf-8")


def main():
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for index, (project, demo) in enumerate(projects(), 1):
        write_project(out_dir, project, demo, index)
        write_project(out_dir, project, demo, index, phone=True)
    make_dock_buttons(out_dir)
    print("wrote five paired project miniatures and three navigation buttons to assets/")


if __name__ == "__main__":
    main()
