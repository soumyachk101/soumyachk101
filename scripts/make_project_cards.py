"""Compose the selected projects with a small example of each product in use.

[INPUT]: theme supplies colors and typography. project_demos draws the treasury and network views.
[OUTPUT]: Paired 860 x 274 and 470 x 494 project SVGs plus three dock buttons in assets/.
[POS]: README links each project to its repository or demo. STATIC=1 omits the entrance motion.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

import project_demos
from theme import FRAME_PAINT, MONO, SANS, P, chassis_rect, close_svg, open_svg

MINT, BLUE, GOLD = P("sage_hi"), P("steel_hi"), P("champagne")
INK, MUTED, ROSE = P("ink"), P("muted"), P("garnet_hi")
VIOLET = "#c1aaff"
DESKTOP = (860, 274)
MOBILE = (470, 494)

# --- Outline symbols share an 18-unit square --------------------------------

BRANCH = "M1 9H17M4 9Q7 9 8 6T13 2H17M4 9Q7 9 8 12T13 16H17M16 1v2M16 8v2M16 15v2"
SHIELD = "M9 1 16 4v4q0 6-7 9Q2 14 2 8V4Z M5.5 8.5l2.5 2.5 4.5-5"
REVIEW = "M1 2H17V13H9L5 17V13H1ZM5 6H13M5 9H10"
CARD = "M1 3H17V15H1ZM1 7H17M4 11H7"
NETWORK = "M1 2H6V7H1ZM12 2H17V7H12ZM7 12H12V17H7ZM6 4.5H12M4 7L8 12M14 7L11 12"
TROPHY = "M4 2h10v4q0 6-5 6T4 6ZM4 4H1q0 6 5 6m8-6h3q0 6-5 6M9 12v4m-4 1h8"
CODE = "M5 4 0 9l5 5m8-10 5 5-5 5M11 1 7 17"
DOCUMENT = "M3 1H10L15 6V17H3ZM10 1V6H15M6 10H12M6 13H10"
CHECK = "M3.5 9 7 12.5 14.5 5"

MOTION = """
  @media (prefers-reduced-motion: no-preference) {
    .notice {animation:settle .68s cubic-bezier(.21,.76,.26,1) 1}
    .run {animation:turn 1.2s ease-out 1}
    .check {animation:brighten .85s ease-out 1}
    @keyframes settle {from {transform:translateY(5px);opacity:.68} to {transform:translateY(0);opacity:1}}
    @keyframes turn {from {transform:rotate(-270deg)} to {transform:rotate(0)}}
    @keyframes brighten {from {opacity:.68} to {opacity:1}}
  }
"""


@dataclass(frozen=True)
class Project:
    name: str
    category: str
    symbol: str
    accent: str
    copy: tuple[str, str]
    stack: str
    heading: str
    context: str
    illustration: str
    honor: str = ""


def glyph(x, y, d, color):
    return (f'<path transform="translate({x} {y})" d="{d}" fill="none" stroke="{color}" '
            'stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"/>')


def text(x, y, value, size, color=INK, *, weight=500, mono=False, spacing=0, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'font-family="{MONO if mono else SANS}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}">{escape(value)}</text>')


def definitions(accent, width, height):
    return f"""
  <clipPath id="page"><rect x="1" y="1" width="{width-2}" height="{height-2}" rx="13"/></clipPath>
  <radialGradient id="backlight" cx=".78" cy=".1" r=".65">
    <stop stop-color="{accent}" stop-opacity=".27"/>
    <stop offset=".58" stop-color="{accent}" stop-opacity=".07"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="frame" x2=".36" y2="1">
    <stop stop-color="{accent}" stop-opacity=".65"/>
    <stop offset=".44" stop-color="#546578"/><stop offset="1" stop-color="#303c4a"/>
  </linearGradient>
  <linearGradient id="header">
    <stop stop-color="{accent}" stop-opacity=".12"/>
    <stop offset="1" stop-color="#9cb1ce" stop-opacity=".07"/>
  </linearGradient>
  <linearGradient id="track">
    <stop stop-color="{accent}" stop-opacity=".18"/>
    <stop offset="1" stop-color="{accent}" stop-opacity=".035"/>
  </linearGradient>
  <linearGradient id="rule" gradientUnits="userSpaceOnUse" x1="33" x2="375">
    <stop stop-color="{accent}" stop-opacity=".36"/>
    <stop offset="1" stop-color="{accent}" stop-opacity="0"/>
  </linearGradient>
"""


def title_block(project, mobile):
    y = 0 if project.honor else 9
    if mobile:
        y -= 3
    award_y = 228 if mobile else 244
    award = ""
    if project.honor:
        award = glyph(33, award_y-14, TROPHY, GOLD) + text(60, award_y, project.honor, 15, GOLD, weight=600)
    return f"""
    {glyph(33,26+y,project.symbol,project.accent)}
    {text(61,40+y,project.category.upper(),13,project.accent,mono=True,weight=600,spacing=1.25)}
    {text(30,98+y,project.name,48,weight=690,spacing=-1.7)}
    {text(33,136+y,project.copy[0],18,"#d4deeb",weight=420)}
    {text(33,161+y,project.copy[1],18,"#d4deeb",weight=420)}
    <path d="M33 {181.5+1.75*y}H375" stroke="url(#rule)"/>
    {glyph(33,196+2*y,CODE,MUTED)}
    {text(61,210+2*y,project.stack,14,MUTED,mono=True)}
    {award}
    """


def app_window(project, demo, mobile):
    x, y = (27, 250) if mobile else (414, 28)
    return f"""
  <g transform="translate({x} {y})" aria-hidden="true" font-family="{SANS}" fill="{INK}">
    <rect x="-6" y="4" width="428" height="226" rx="19" fill="#02060d" opacity=".18"/>
    <rect x="-2" y="4" width="420" height="218" rx="15" fill="#030711" opacity=".6"/>
    <rect width="416" height="218" rx="13" fill="#0d121a" stroke="url(#frame)" stroke-width="1.2"/>
    <path d="M1 44V13Q1 1 13 1H403Q415 1 415 13V44Z" fill="url(#header)"/>
    <path d="M1 44.5H415" stroke="#334352"/>
    {glyph(17,13,project.symbol,project.accent)}
    {text(46,28,project.heading,17,weight=620,spacing=-.25)}
    {text(398,27,project.context,13,project.accent,mono=True,anchor="end")}
    {demo}
  </g>
    """


def write_project(out_dir, project, demo, *, mobile=False):
    width, height = MOBILE if mobile else DESKTOP
    motion = "" if os.getenv("STATIC") == "1" else MOTION
    description = " ".join(filter(None, (*project.copy, project.stack + ".", project.honor, project.illustration)))
    defs = definitions(project.accent, width, height)
    # theme automatically supplies the frame and still target only at full width.
    if mobile:
        defs = FRAME_PAINT + defs
    opening = open_svg(width, height, f"{project.name} · {project.category}", motion, defs)
    if mobile and not motion:
        opening = opening.replace("<svg ", '<svg id="still" ', 1)
    body = [
        opening,
        f"<desc>{escape(description)}</desc>",
        chassis_rect(width, height, fill="url(#gPlate)", stroke="url(#gRim)"),
        '<g clip-path="url(#page)">',
        f'<rect width="{width}" height="{height}" fill="url(#backlight)"/>',
        title_block(project, mobile),
        app_window(project, demo, mobile),
        '</g>',
        close_svg(),
    ]
    prefix = "mobile" if mobile else "card"
    lines = "\n".join(body).splitlines()
    output = "\n".join(line.rstrip() for line in lines if line.strip()) + "\n"
    (out_dir / f"{prefix}-{project.name.lower()}.svg").write_text(output, encoding="utf-8")


# --- App examples ------------------------------------------------------------

def hydra():
    rows = [
        ("Build settings view", "ui/settings", "Coding", MINT, CODE),
        ("Test sync changes", "test/sync", "Testing", BLUE, "M6 1h6M8 1V7L3 16H15L10 7V1M6 11H12"),
        ("Update the guide", "docs/setup", "Ready", "#bfb3f5", DOCUMENT),
    ]
    parts = [
        ('<path d="M25 64V169Q25 184 42 184H51M25 113Q25 131 42 131H51M25 61Q25 78 42 78H51" '
         'stroke="#48776c" stroke-width="1.7" fill="none"/>'),
        '<circle cx="25" cy="61" r="3" fill="#9fe9d0"/>',
        '<path d="M54 104.5H399M54 157.5H399" stroke="#233140"/>',
    ]
    for i, (task, branch, state, color, icon) in enumerate(rows):
        y = 78 + i*53
        marker = [
            '<path class="run" d="M0-6A6 6 0 1 1-6 0" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
            '<path d="M-5 3V0M0 5V-5M5 3V-2" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
            glyph(-9,-9,CHECK,color),
        ][i]
        parts.append(f"""
        <rect x="51" y="{y-16}" width="32" height="32" rx="8" fill="{color}" fill-opacity=".11"/>
        {glyph(58,y-9,icon,color)}
        {text(96,y-2,task,16,weight=590)}
        {text(96,y+16,branch,13,MUTED,mono=True)}
        <g transform="translate(318 {y})" color="{color}">{marker}</g>
        {text(333,y+5,state,14.5,color,weight=560)}
        """)
    return "".join(parts)


def gate():
    checks = []
    for i, name in enumerate(("Source code", "Dependencies", "Secrets")):
        y = 87 + i*43
        checks.append(f"""
          <circle cx="187" cy="{y-5}" r="9" fill="{MINT}" fill-opacity=".17"/>
          {glyph(178,y-14,CHECK,MINT)}
          {text(207,y,name,15.5,weight=530)}
          {text(394,y,"Pass",14,MINT,anchor="end")}
        """)
    return f"""
      <g transform="translate(81 119)">
        <circle r="54" fill="#18293e" stroke="#334e6d"/>
        <circle r="48" fill="#0d1725" stroke="#6da6da" stroke-width="4" stroke-dasharray="1.2 3.825"/>
        <circle r="40" fill="url(#track)"/>
        <path d="M0-28 24-19V-3Q24 17 0 28Q-24 17-24-3V-19Z"
          fill="#264668" stroke="{BLUE}" stroke-width="2"/>
        <path class="check" d="M-10-1-3 6 11-9" stroke="#d7f0ff" stroke-width="4" stroke-linecap="round"
          stroke-linejoin="round" fill="none"/>
      </g>
      {text(81,198,"Gate passed",16,BLUE,weight=650,anchor="middle")}
      <path d="M156 65V198M177 104.5H397M177 147.5H397" stroke="#253546"/>
      {''.join(checks)}
    """


def review():
    return f"""
      <rect x="15" y="59" width="386" height="30" rx="4" fill="#301e27"/>
      <rect x="15" y="89" width="386" height="30" rx="4" fill="#122f28"/>
      {text(30,79,"−",16,ROSE,mono=True)}
      {text(30,109,"+",16,MINT,mono=True)}
      {text(58,79,"return retries",15.5,"#f4b9b7",mono=True)}
      {text(58,109,"return retries || DEFAULT",15.5,"#a2e9cf",mono=True)}
      <path d="M36 120V152Q36 161 46 161H59" fill="none" stroke="{VIOLET}" stroke-opacity=".65" stroke-width="1.5"/>
      <circle cx="36" cy="120" r="3" fill="{VIOLET}"/>
      <g class="notice">
        <rect x="58" y="135" width="342" height="66" rx="8" fill="#1b1c2f" stroke="#504971"/>
        {glyph(73,146,REVIEW,VIOLET)}
        {text(100,160,"VERCODE",14,VIOLET,weight=680,spacing=.3)}
        {text(74,185,"Use ?? to keep zero retries valid.",16,INK,weight=490)}
      </g>
    """


def projects():
    yield Project(
        "Ensembyte", "Agent orchestration", BRANCH, MINT,
        ("Run coding agents in parallel.", "Hydra gives each its own Git worktree."),
        "Swift  /  Rust", "Hydra workspace", "Worktrees",
        "Example agent tasks run on separate Git branches.",
    ), hydra()
    yield Project(
        "Veylqorix", "Security & quality", SHIELD, BLUE,
        ("Unify findings from multiple scanners.", "Enforce review rules in Rust."),
        "TypeScript  /  Rust", "Quality gate", "Rust engine",
        "Example gate showing three passed checks.",
    ), gate()
    yield Project(
        "VERCODE", "Pull request review", REVIEW, VIOLET,
        ("Pair static checks with AI review.", "Read comments on the lines you edit."),
        "TypeScript  /  Monorepo", "Inline review", "client/retry.ts",
        "Example review of a default value that overrides zero retries.",
    ), review()
    yield Project(
        "Credow", "Corporate credit", CARD, GOLD,
        ("Issue corporate credit on Algorand.", "Claim via x402. Save the rest in a vault."),
        "TypeScript  /  Algorand", "Treasury", "Algorand",
        "Example credit claim and vault allocation.", "FusioniX ’26 · Joint Winner",
    ), project_demos.credow()
    yield Project(
        "DrishtiNet", "Network evidence", NETWORK, ROSE,
        ("Trace network traffic locally.", "Share findings in a redacted report."),
        "Tauri  /  Python  /  SQLite", "Network paths", "Local",
        "Example network path traced between hosts.", "Buildathon ’26 · Regional Finalist",
    ), project_demos.drishtinet()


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
    for project, demo in projects():
        write_project(out_dir, project, demo)
        write_project(out_dir, project, demo, mobile=True)
    make_dock_buttons(out_dir)
    print("wrote five paired project miniatures and three navigation buttons to assets/")


if __name__ == "__main__":
    main()
