"""Generate the profile's five project schematics and three dock buttons.

[INPUT]: Project descriptions, stage labels, and vector artwork below.
[OUTPUT]: Write accessible project cards and dock buttons to assets/.
[POS]: Run python scripts/make_project_cards.py from the profile checkout.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
import textwrap
from html import escape
from pathlib import Path

from theme import MONO, P


REPO_ICON = (
    "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75"
    "v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708"
    "A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2"
    "l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"
)

GOLD = "#F2CE92"
DOCK_FONT = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

CARD_STYLE = """<style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; }
    .title { fill: #F2F3F5; font-size: 29px; font-weight: 700; letter-spacing: -.8px; }
    .flagship { font-size: 38px; letter-spacing: -1.4px; }
    .copy { fill: #C5CAD2; font-size: 14px; }
    .mono, .index, .label, .note { font-family: 'SFMono-Regular', Consolas, 'Liberation Mono', monospace; }
    .index { fill: #F2CE92; font-size: 10px; font-weight: 600; letter-spacing: .8px; }
    .mono { fill: #C1C7D0; font-size: 10.5px; }
    .label { fill: #E6E9EE; font-weight: 600; font-size: 11px; }
    .note { fill: #A5ADBB; font-size: 10px; }
    .wire, .hot { fill: none; stroke: #778190; stroke-width: 1.5; stroke-linecap: round; stroke-linejoin: round; }
    .hot { stroke: #F2CE92; }
  </style>"""


def text(x, y, style, value, anchor=None, spacing=None):
    attrs = f' text-anchor="{anchor}"' if anchor else ""
    if spacing:
        attrs += f' letter-spacing="{spacing}"'
    return f'<text x="{x}" y="{y}" class="{style}"{attrs}>{escape(value)}</text>'


def copy_lines(value, width, y, leading):
    return [text(24, y + i * leading, "copy", line)
            for i, line in enumerate(textwrap.wrap(value, width))]


def card_frame(height, title, top=0):
    title = escape(title)
    face = f"M476 {top}h383v{height - top - 1}H498l-22 -22Z"
    return [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{height}" viewBox="0 0 860 {height}" '
        f'role="img" aria-label="{title}" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">',
        f'<title>{title}</title>',
        CARD_STYLE,
        '<defs><pattern id="points" width="12" height="12" patternUnits="userSpaceOnUse">'
        '<circle cx="1" cy="1" r=".65" fill="#414955"/></pattern></defs>',
        f'<rect x=".5" y=".5" width="859" height="{height - 1}" rx="3" fill="#101318" stroke="#343A43"/>',
        f'<path d="{face}" fill="#0C0F13"/>',
        f'<path d="{face}" fill="url(#points)" opacity=".6"/>',
        f'<path d="M476 {top + 1}V{height - 23}l22 22" fill="none" stroke="#353D48"/>',
    ]


def index_mark(y, label):
    return [f'<path d="M24 {y}l4 -4 4 4 -4 4Z" fill="{GOLD}"/>',
            text(43, y + 4, "index", label)]


def repo_mark(y):
    return f'<path fill="#A3ABB7" transform="translate(24 {y})" d="{REPO_ICON}"/>'


def node(x, y, radius, color):
    return (f'<circle cx="{x}" cy="{y}" r="{radius}" fill="#101318" '
            f'stroke="{color}" stroke-width="1.6"/>')


def caption(x, y, label, detail):
    return [text(x, y, "label", label, "middle"), text(x, y + 16, "note", detail, "middle")]


def write_svg(out_dir, filename, parts):
    markup = parts[0] + "\n" + "".join(f"  {part}\n" for part in parts[1:]) + "</svg>\n"
    (Path(out_dir) / filename).write_text(markup, encoding="utf-8")


def make_ensembyte(out_dir: str) -> None:
    parts = card_frame(228, "soumyachk101/Ensembyte: Multi-Agent Coding Client")
    parts += index_mark(28, "FLAGSHIP SYSTEM  ·  SWIFT & RUST")
    parts += [repo_mark(61), text(50, 79, "title flagship", "Ensembyte")]
    parts += copy_lines(
        "Open-source multi-agent coding client. macOS runs Hydra delegating "
        "parallel heads across isolated Git worktrees; Windows and Linux run on "
        "GPUI with Loro CRDT sync.", 56, 112, 21,
    )
    parts.append('<path d="M24 177H445" stroke="#39404A"/>')
    for x, tag in [(24, "Swift ∞ Hydra"), (144, "GPUI"), (208, "Loro CRDT"), (317, "Git Worktrees")]:
        parts.append(text(x, 201, "mono", tag))
    for x in (128, 191, 300):
        parts.append(f'<path d="M{x} 189v15" stroke="#3B424D"/>')
    parts += [
        text(501, 32, "note", "HYDRA TOPOLOGY  //  WORKTREE GRAPH", spacing=".4"),
        '<path class="hot" d="M545 110h31l30 -43h113l34 43h26 M545 110h234"/>',
        '<path class="wire" d="M547 112h29l30 43h113l34 -43h24"/>',
        '<path class="wire" d="M543 121v9m242 -9v9"/>',
        node(544, 110, 10, GOLD), node(782, 110, 10, GOLD),
        f'<path d="M540 110l4 -4 4 4 -4 4Z M778 110l4 -4 4 4 -4 4Z" fill="{GOLD}"/>',
        *caption(544, 148, "HYDRA", "dispatcher"),
        *caption(782, 148, "LORO CRDT", "state sync"),
    ]
    for y, head, color in [(67, "wt/head-01", GOLD), (110, "wt/head-02", GOLD),
                            (155, "wt/head-∞", "#8993A1")]:
        parts += [
            f'<path d="M610 {y - 12}h93l9 12 -9 12h-93l-9 -12Z" fill="#171C22" stroke="{color}"/>',
            text(656, y + 4, "label", head, "middle"),
        ]
    write_svg(out_dir, "card-ensembyte.svg", parts)


def honor_plate(title, subtitle, event, award, language, description, footer, schematic):
    return [
        *card_frame(176, f"soumyachk101/{title}: {subtitle}", top=32),
        '<path d="M1 1h858v30H1Z" fill="#191D23"/>',
        '<path d="M1 32h858" stroke="#3B424C"/>',
        *index_mark(17, event),
        text(837, 21, "mono", award, "end"),
        repo_mark(52),
        text(50, 69, "title", title),
        text(450, 67, "mono", language, "end"),
        *copy_lines(description, 62, 100, 20),
        text(24, 154, "note", footer),
        text(501, 54, "note", schematic, spacing=".4"),
    ]


# Each stage glyph is centered on its pipeline connection.
STAGE_GLYPHS = {
    "Treasury": '<path d="M-18 -7l18 -12 18 12Z M-17 15h34m-31 -3h28m-22 -16V9m9 -13V9m9 -13V9"/>',
    "x402 Claim": '<path d="M-18 -10h30l-4 -4m4 4l-4 4m10 16h-30l4 4m-4 -4l4 -4"/><circle cx="0" cy="0" r="5"/>',
    "Yield Vault": '<path d="M-18 -16h36v32h-36Z M-13 -10h26v20h-26Z"/><circle r="5"/>'
                   '<path d="M0 -8v3m0 10v3m-8 -8h3m10 0h3"/>',
    "Scanners": '<path d="M-17 -14h16l10 8h8m-34 6H17m-34 14h16l10 -8h8"/>'
                '<circle cx="-19" cy="-14" r="2.5"/><circle cx="-19" cy="0" r="2.5"/>'
                '<circle cx="-19" cy="14" r="2.5"/>',
    "Schema": '<path d="M-20 -15h40l-14 13v12l-12 6V-2Z M-10 -10h20"/>',
    "Rust Gate": '<path d="M0 -19l18 6v12q0 10 -18 20Q-18 8 -18 -1v-12Z M-8 0l6 6 11 -13"/>',
    "PR Diff": '<path d="M-14 -17h19l9 9v25h-28Z M5 -16v9h8 M-8 -3h7m-3.5 -3.5v7m-3.5 6h7m5 -10h5m-5 10h5"/>',
    "Static": '<path d="M-11 -13l-9 13 9 13 M11 -13l9 13 -9 13 M4 -14l-8 28"/>',
    "Routed LLM": '<path d="M-18 -15h36v24H0l-10 9v-9h-8Z M-9 -5h19M-9 0h12"/>',
}


def pipeline(y, stages, end_accent="champagne"):
    parts = []
    arrowhead = "m-4 -3l4 3 -4 3"
    if len(stages) > 1:
        links = f"M579 {y}h59{arrowhead}"
        if len(stages) > 2:
            links += f"m66 -3h60{arrowhead}"
            links += f"m60 -3h60{arrowhead}" * (len(stages) - 3)
        parts.append(f'<path class="wire" d="{links}"/>')
    for i, (label, detail) in enumerate(stages):
        x = 553 + i * 116
        style = 'class="wire"'
        if i == len(stages) - 1:
            style = 'class="hot"'
            if end_accent == "sage":
                style += f' style="stroke:{P("sage_hi")}"'
        glyph = STAGE_GLYPHS.get(label, '<circle r="12"/>')
        parts.append(f'<g transform="translate({x} {y})" {style}>{glyph}</g>')
        parts += caption(x, y + 37, label, detail)
    return parts


def make_honor_plates(out_dir: str) -> None:
    parts = honor_plate(
        "DrishtiNet", "Attack-Path Graph Risk Engine",
        "GOOGLE DEEPMIND × CLOUD '26", "REGIONAL FINALIST · NOV 28, 2026", "Python · Innofusion 3.0",
        "Maps enterprise networks as attack-path graphs and ranks nodes by financial blast radius instead of static CVSS scores.",
        "NETWORK TOPOLOGY  ·  BLAST-RADIUS SCORING  ·  10 CITY BUILDATHONS",
        "ATTACK-PATH RISK GRAPH  //  BLAST RADIUS",
    )
    parts += [
        '<path class="hot" d="M539 109l98 -27 113 27"/>',
        '<path class="wire" d="M539 109l98 31 113 -31"/>',
        node(535, 109, 6, "#B2BBC7"), node(641, 82, 5, GOLD), node(641, 140, 4, "#B2BBC7"),
        '<circle cx="752" cy="109" r="24" fill="none" stroke="#575047" stroke-dasharray="3 4"/>',
        '<circle cx="752" cy="109" r="16" fill="none" stroke="#9B8564"/>',
        node(752, 109, 7, GOLD),
        text(535, 132, "label", "DMZ Edge", "middle"), text(641, 74, "label", "IAM Priv", "middle"),
        text(641, 160, "label", "API Node", "middle"),
        text(778, 107, "label", "DB"), text(778, 123, "note", "critical path"),
    ]
    write_svg(out_dir, "card-drishtinet.svg", parts)

    parts = honor_plate(
        "Credow", "Algorand x402 Corporate Credit",
        "FUSIONIX '26", "JOINT WINNER · ALGORAND", "TypeScript · Algorand",
        "On-chain corporate credit claimed via x402 payments; unspent treasury balances accrue continuous yield in an Algorand vault.",
        "ATOMIC TREASURY  ·  x402 INSTANT CLAIM  ·  UNSPENT YIELD",
        "ALGORAND VAULT  //  x402 SETTLEMENT",
    )
    parts += pipeline(98, [("Treasury", "allowance"), ("x402 Claim", "instant pay"), ("Yield Vault", "unspent APR")])
    write_svg(out_dir, "card-credow.svg", parts)


def make_strip_card(
    out_dir: str,
    filename: str,
    category: str,
    title: str,
    lang: str,
    desc: str,
    schem_label: str,
    stages: list[tuple[str, str]],
    end_accent: str = "champagne",
) -> None:
    parts = card_frame(154, f"soumyachk101/{title}")
    parts += index_mark(22, category)
    parts += [
        text(24, 65, "title", title),
        text(450, 64, "mono", lang, "end"),
        *copy_lines(desc, 62, 100, 21),
        text(501, 26, "note", schem_label, spacing=".4"),
        *pipeline(70, stages, end_accent),
    ]
    write_svg(out_dir, filename, parts)


def make_dock_buttons(out_dir: str) -> None:
    stroke = f'fill="none" stroke="{GOLD}" stroke-width="1.4"'
    rounded = f'{stroke} stroke-linecap="round" stroke-linejoin="round"'
    buttons = [
        ("live", 132, "Live demo", f'<path d="m10 9 8 5-8 5Z" fill="{GOLD}"/>'),
        ("arch", 148, "Architecture",
         f'<path d="m14 6.8 6 3.5-6 3.5-6-3.5Z" {stroke} stroke-linejoin="round"/>'
         f'<path d="m8 14 6 3.5 6-3.5m-12 4 6 3.5 6-3.5" {rounded}/>'),
        ("repo", 136, "Repository",
         f'<g fill="none" stroke="{P("steel_hi")}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M10.5 18.5v-9a2 2 0 0 1 2-2H22v11H13a2 2 0 0 0 0 4h9" transform="translate(0 -1)"/>'
         f'<path d="M15 7v6l2-1.6 2 1.6V7" fill="{P("steel_hi")}" stroke="none"/></g>'),
    ]
    for name, w, label, glyph in buttons:
        title_id = "label" if name == "repo" else "title"
        label = escape(label)
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="28" viewBox="0 0 {w} 28" '
            f'role="img" aria-labelledby="{title_id}" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">',
            f'<title id="{title_id}">{label}</title>',
        ]
        if name == "repo":
            parts += [
                f'<rect x=".5" y=".5" width="{w - 1}" height="27" rx="4" fill="{P("surface")}" stroke="{P("rule_hi")}"/>',
                glyph,
                f'<text x="32" y="18.2" font-family="{MONO}" font-size="11.5" font-weight="600" fill="{P("ink")}">{label}</text>',
                f'<path d="m{w - 22} 18 7.5-7.5m-6 0h6v6" fill="none" stroke="{P("muted")}" '
                'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>',
            ]
        else:
            parts += [
                f'<path d="M5 .5H{w - .5}V21l-6.5 6.5H.5v-22Z" fill="#101318" stroke="#636A74"/>',
                '<path d="M5.5 1h21v20l-6 6h-19V5Z" fill="#22272E"/>',
                glyph,
                f'<text x="32" y="18" fill="#F1F2F4" font-family="{DOCK_FONT}" font-size="11" font-weight="600">{label}</text>',
                f'<path d="m{w - 21} 17.5 7-7m-5.5 0h5.5V16" {rounded}/>',
            ]
        write_svg(out_dir, f"dock-btn-{name}.svg", parts)


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    out_dir = os.path.join(root_dir, "assets")
    os.makedirs(out_dir, exist_ok=True)

    make_ensembyte(out_dir)
    make_honor_plates(out_dir)
    make_strip_card(
        out_dir,
        "card-veylqorix.svg",
        "SECURITY & QUALITY GATE",
        "Veylqorix",
        "TypeScript · Rust Engine",
        "Orchestrates real security scanners, normalizes findings into one schema, and enforces deterministic gate rules.",
        "SECURITY NORMALIZER  //  RUST GATE",
        [("Scanners", "multi-tool"), ("Schema", "normalized"), ("Rust Gate", "pass / block")],
        end_accent="champ",
    )
    make_strip_card(
        out_dir,
        "card-vercode.svg",
        "DETERMINISTIC AI PR REVIEW",
        "VERCODE",
        "TypeScript · Monorepo",
        "Runs deterministic static analysis first (ESLint, Semgrep, secrets), then task-routed LLM reasoning with inline findings.",
        "PR REVIEW PIPELINE  //  TRIAGE",
        [("PR Diff", "parsed"), ("Static", "semgrep+lint"), ("Routed LLM", "inline fix")],
    )
    make_dock_buttons(out_dir)
    print("wrote uniform-scale 860px project cards & dock buttons to assets/")


if __name__ == "__main__":
    main()
