"""Generate the profile's five project schematics and three dock buttons.

[INPUT]: Use project descriptions, vector paths and the shared theme. STATIC=1 disables motion.
[OUTPUT]: Write accessible project cards and dock buttons to assets/.
[POS]: Run python scripts/make_project_cards.py from the profile checkout.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from html import escape
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, open_svg


CARD_STYLE = f"""
  text {{ font-family: {SANS}; fill: {P('ink')}; }}
  .title {{ font-size: 23px; font-weight: 700; letter-spacing: -.55px; }}
  .copy {{ font-size: 13.5px; }}
  .label {{ font-size: 12px; font-weight: 600; }}
  .meta, .note {{ font-family: {MONO}; font-size: 10.5px; fill: {P('muted')}; }}
  .wire, .edge, .accent {{ fill: none; stroke-linecap: round; stroke-linejoin: round; }}
  .wire {{ stroke: {P('subtle')}; stroke-width: 1.5; }}
  .edge {{ stroke: {P('rule_hi')}; }}
  .accent {{ stroke: currentColor; stroke-width: 1.8; }}
  .metal {{ fill: url(#gBar); stroke: {P('subtle')}; stroke-linejoin: round; }}
"""

TRACE_STYLE = """
  .dispatch-trace { display: none; }
  @media (prefers-reduced-motion: no-preference) {
    .dispatch-trace {
      display: inline;
      stroke-dasharray: 9 120;
      stroke-dashoffset: 10;
      animation: dispatch 1.15s ease-out .2s 1 forwards;
    }
    @keyframes dispatch { to { stroke-dashoffset: -102; } }
  }
"""


def text(x, y, style, value, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{escape(value)}</text>'


def card_frame(height, title, accent, bay=463, top=0, extra_css=""):
    return [
        open_svg(860, height, title, extra_css=CARD_STYLE + extra_css),
        chassis_rect(860, height),
        f'<path d="M{bay} {top + 1}H853q6 0 6 6v{height - top - 14}q0 6 -6 6H{bay + 15}l-15 -15Z" '
        f'fill="{P("well")}" stroke="{P("rule")}"/>',
        f'<g color="{P(accent)}">',
    ]


def write_card(out_dir, name, parts):
    write_svg(out_dir, name, [*parts, "</g>"])


def write_svg(out_dir, name, parts):
    (Path(out_dir) / name).write_text("\n".join([*parts, "</svg>", ""]), encoding="utf-8")


def caption(x, y, label, detail):
    return [text(x, y, "label", label, "middle"), text(x, y + 16, "note", detail, "middle")]


def make_ensembyte(out_dir):
    static = os.environ.get("STATIC") == "1"
    parts = card_frame(228, "soumyachk101/Ensembyte: Multi-Agent Coding Client", "steel_hi",
                       bay=417, extra_css="" if static else TRACE_STYLE)
    parts += [
        text(24, 30, "meta", "Flagship system"),
        text(24, 65, "title", "Ensembyte"),
        text(24, 98, "copy", "Hydra dispatches parallel coding agents on macOS."),
        text(24, 119, "copy", "Each head works in an isolated Git worktree."),
        text(24, 150, "copy", "Windows and Linux use GPUI with Loro CRDT sync."),
        '<path class="edge" d="M24 175H393"/>',
        text(24, 201, "meta", "Open source  ·  Swift  /  Rust"),
        text(442, 30, "label", "Hydra dispatch"),
        text(835, 30, "note", "Isolated Git worktrees", "end"),
    ]
    # The tracing overlay shares the upper branch's geometry with the static wire.
    upper = "M526 116H554C586 116 580 65 619 65H656"
    parts += [
        f'<path d="{upper}" class="accent"/>',
        '<path d="M526 116H656 M554 116C586 116 580 167 619 167H656" class="wire"/>',
    ]
    if not static:
        parts.append(f'<path class="dispatch-trace" d="{upper}" pathLength="100" fill="none" '
                     f'stroke="{P("ink")}" stroke-width="2.2" stroke-linecap="round"/>')
    parts += [
        '<path class="metal" d="M470 87H511l15 15v28l-15 15h-41l-15 -15v-28Z"/>',
        '<path class="edge" d="M459 103l13 -12h37l13 12"/>',
        '<path class="accent" d="M473 116h10c9 0 9 -10 18 -10h6m-24 10h24m-24 0c9 0 9 10 18 10h6"/>',
        *caption(491, 169, "Hydra", "dispatcher"),
    ]
    for y, head in [(65, "wt/head-01"), (116, "wt/head-02"), (167, "wt/head-∞")]:
        parts += [
            f'<g transform="translate(655 {y})">',
            '<path class="metal" d="M0 -12l10 -6h144v25l-10 7H0Z"/>',
            '<path class="edge" d="M0 -12h144l10 -6m-10 6v26"/>',
            '<path class="wire" d="M13 5v-10m0 7c7 0 9 -3 9 -8"/>',
            '<circle cx="13" cy="5" r="2" fill="currentColor"/>',
            text(36, 4, "label", head),
            '</g>',
        ]
    write_card(out_dir, "card-ensembyte.svg", parts)


def honor_plate(title, subtitle, event, award, language, description, footer, schematic, accent):
    return [
        *card_frame(176, f"soumyachk101/{title}: {subtitle}", accent, top=32),
        '<path d="M1 32H859" class="edge"/>',
        text(24, 21, "label", event),
        text(836, 21, "meta", award, "end"),
        text(24, 70, "title", title),
        text(440, 68, "meta", language, "end"),
        *(text(24, 99 + i * 19, "copy", line) for i, line in enumerate(description)),
        text(24, 156, "note", footer),
        text(483, 55, "label", schematic),
    ]


def make_honor_plates(out_dir):
    station_style = ".station { font-size: 15px; font-weight: 600; }"
    diagram_defs = """
    <linearGradient id="drum-metal">
      <stop stop-color="#352326"/><stop offset=".22" stop-color="#74464a"/>
      <stop offset=".39" stop-color="#493136"/><stop offset=".78" stop-color="#231b21"/>
      <stop offset="1" stop-color="#493036"/>
    </linearGradient>
    <linearGradient id="facet" x2=".8" y2="1">
      <stop stop-color="#e7aaa2"/><stop offset=".45" stop-color="#995f61"/>
      <stop offset="1" stop-color="#453039"/>
    </linearGradient>"""
    parts = [
        open_svg(860, 282, "soumyachk101/DrishtiNet: Attack-Path Graph Risk Engine",
                 extra_css=CARD_STYLE + station_style, extra_defs=diagram_defs),
        '<desc>The garnet route runs from DMZ Edge through IAM Priv and a relay to the critical '
        'database. A second branch passes through API Node.</desc>',
        chassis_rect(860, 282),
        text(24, 22, "label", "Google DeepMind × Google Cloud Startup Buildathon India 2026"),
        text(836, 22, "meta", "Regional Finalist · Nov 28, 2026", "end"),
        text(24, 55, "title", "DrishtiNet"),
        text(836, 54, "meta", "Python · Innofusion 3.0", "end"),
        text(24, 79, "copy", "Maps attack paths across enterprise networks and ranks nodes "
             "by financial blast radius instead of static CVSS scores."),
        f'<path d="M1 95H859V275q0 6 -6 6H7q-6 0 -6 -6Z" fill="{P("well")}" stroke="{P("rule")}"/>',
        text(24, 117, "label", "Attack-path risk graph"),
        text(836, 117, "note", "Network topology  /  Blast-radius scoring", "end"),
        f'<g color="{P("garnet_hi")}" stroke-linejoin="round" stroke-linecap="round">',
        f'<path d="M1 199l171 -53h496l191 57v18l-114 31H166L1 210Z" '
        f'fill="{P("chassis")}" stroke="{P("rule")}"/>',
        f'<path d="M1 205l165 42h579l114 -31" fill="none" stroke="{P("rule")}"/>',
    ]

    # Draw the impact rings and both routes on the ground before placing the six stations.
    for rx, ry, opacity in [(105, 32, ".32"), (82, 25, ".50"), (59, 18, ".72")]:
        parts.append(f'<ellipse cx="743" cy="215" rx="{rx}" ry="{ry}" fill="none" '
                     f'stroke="currentColor" stroke-width="1.5" stroke-opacity="{opacity}"/>')
    parts += [
        f'<path d="M89 201L234 228H478L743 210 M234 228L342 175 M478 228L546 175" '
        f'fill="none" stroke="{P("subtle")}" stroke-width="2.2" stroke-opacity=".58"/>',
        f'<path d="M89 201H203L275 175H546L647 210H743" fill="none" '
        f'stroke="{P("garnet")}" stroke-width="4"/>',

        # DMZ Edge: the cutout in the front face leaves a passage through the gateway.
        '<g transform="translate(89 203)" stroke-width="1.7">',
        '<path class="metal" d="M-43 -2l27 -14 63 13 -27 14Z"/>',
        f'<path d="M-17 -27l19 -9v24l-19 9Z" fill="{P("surface")}" stroke="{P("rule_hi")}"/>',
        '<path class="metal" d="M-29 -4v-39l48 9v39L7 3v-26l-24 -4v26Z"/>',
        f'<path d="M-29 -43l21 -10 48 9 -21 10Z" fill="{P("rule_hi")}" stroke="{P("muted")}"/>',
        f'<path d="M19 -34l21 -10v39L19 5Z" fill="{P("surface")}" stroke="{P("subtle")}"/>',
        '<path d="M-22 -36l33 6" stroke="currentColor" stroke-width="2.5"/>',
        '</g>',

        # The two unnamed junctions retain their positions on their respective branches.
        f'<path d="M224 228l10 -5 10 5v3l-10 5 -10 -5Z" fill="{P("surface")}" stroke="{P("subtle")}"/>',
        f'<path d="M539 175l7 -5 7 5 -7 5Z" fill="{P("garnet_bg")}" stroke="currentColor" stroke-width="2"/>',

        # IAM Priv: the raised apex and asymmetric facets distinguish it from the low relay.
        '<g transform="translate(342 175)" stroke="currentColor" stroke-width="1.8">',
        f'<path d="M-27 0l23 -20 29 12 5 11 -23 12 -30 -7Z" fill="{P("garnet_bg")}"/>',
        '<path d="M-27 0l23 -20 9 19Z" fill="url(#facet)"/>',
        '<path d="M5 -1l20 -7m-20 7 2 16m-2 -16 25 4" fill="none"/>',
        '</g>',

        # API Node: a dark inset wall separates the sunken module from its flush metal rim.
        '<g transform="translate(478 226)" stroke-width="1.7">',
        '<path class="metal" d="M-51 -3l28 -16 74 12 -29 17Z"/>',
        f'<path d="M-40 -3l19 -11 60 9 -19 11Z" fill="{P("well")}" stroke="{P("rule_hi")}"/>',
        f'<path d="M-40 -3l19 -11v5L-34 -2Z" fill="{P("subtle")}"/>',
        f'<path d="M-21 -14l60 9 -7 4 -53 -8Z" fill="{P("surface")}"/>',
        f'<path d="M-20 -5l28 4m-18 -5 28 4" fill="none" stroke="{P("muted")}"/>',
        '</g>',
    ]

    # Each drum covers the upper seam of the drum below it.
    for y in (203, 190, 177):
        parts += [
            f'<g transform="translate(743 {y})" stroke-width="1.8">',
            f'<path d="M-39 0a39 10 0 0 0 78 0v9a39 10 0 0 1 -78 0Z" '
            f'fill="url(#drum-metal)" stroke="{P("garnet")}"/>',
            f'<ellipse rx="39" ry="10" fill="{P("garnet_bg")}" stroke="currentColor"/>',
            '</g>',
        ]
    parts += [
        '<path d="M728 177a15 3.5 0 1 0 30 0a15 3.5 0 1 0 -30 0Z" '
        'fill="none" stroke="currentColor" stroke-width="1.5"/>',
        text(89, 255, "station", "DMZ Edge", "middle"),
        text(342, 144, "station", "IAM Priv", "middle"),
        text(478, 262, "station", "API Node", "middle"),
        text(743, 266, "station", "DB · critical", "middle"),
    ]
    write_card(out_dir, "card-drishtinet.svg", parts)

    parts = honor_plate(
        "Credow", "Algorand x402 Corporate Credit", "FusioniX '26", "Joint Winner · Algorand",
        "TypeScript · Algorand",
        ["Companies issue on-chain credit that recipients claim via x402.",
         "Unspent treasury balances earn yield in an Algorand vault."],
        "Atomic treasury  /  Continuous yield", "Treasury allocation", "champagne",
    )
    parts += [
        '<path class="wire" d="M559 108h44l28 -26h48m-5 -4 5 4 -5 4"/>',
        '<path class="accent" d="M603 108l28 26h48m-5 -4 5 4 -5 4"/>',
        '<path class="metal" d="M498 96l31 -14 31 14v5h-62Z M502 120h54v5h-54Z"/>',
        '<path class="wire" d="M508 104v13m8 -13v13m9 -13v13m8 -13v13m9 -13v13m8 -13v13"/>',
        text(529, 148, "label", "Treasury", "middle"),
        '<path class="metal" d="M691 71h25l6 6v17h-31Z"/>',
        '<path class="wire" d="M696 80h19m-5 -4 5 4 -5 4"/>',
        text(733, 81, "label", "x402 claim"), text(733, 97, "note", "Instant payment"),
        '<rect x="690" y="121" width="34" height="26" rx="3" class="metal"/>',
        '<circle cx="707" cy="134" r="7" class="accent"/>',
        '<path class="accent" d="M707 130v4l3 2"/>',
        text(733, 133, "label", "Yield vault"), text(733, 149, "note", "Unspent balance"),
    ]
    write_card(out_dir, "card-credow.svg", parts)


def strip_card(title, category, language, description, accent):
    return [
        *card_frame(154, f"soumyachk101/{title}", accent),
        text(24, 28, "meta", category),
        text(24, 65, "title", title),
        text(440, 64, "meta", language, "end"),
        *(text(24, 99 + i * 20, "copy", line) for i, line in enumerate(description)),
    ]


def make_veylqorix(out_dir):
    parts = strip_card("Veylqorix", "Security & quality gate", "TypeScript · Rust engine",
                       ["Runs security scanners, normalizes findings into one schema,",
                        "and enforces deterministic gate rules."], "sage_hi")
    parts += [
        '<path class="wire" d="M548 38h20l29 23h28 M548 61h77 M548 84h20l29 -23"/>',
        '<path class="metal" d="M494 31h54v14h-54Z M494 54h54v14h-54Z M494 77h54v14h-54Z"/>',
        '<path class="wire" d="M501 38h6m6 0h24 M501 61h6m6 0h18 M501 84h6m6 0h27"/>',
        '<path class="metal" d="M623 42h16l43 13v12l-43 13h-16Z"/>',
        '<path class="edge" d="M632 43v36m8 -34v32"/>',
        '<path class="accent" d="M683 61h72m-5 -4 5 4 -5 4"/>',
        '<path class="metal" d="M765 34l23 5 11 -5v30c0 13 -15 22 -22 25 -8 -5 -17 -13 -17 -25V36Z"/>',
        '<path class="accent" d="M769 60l7 7 15 -17"/>',
        *caption(522, 112, "Scanners", "Multi-tool"),
        *caption(650, 112, "Schema", "Normalized"),
        *caption(780, 112, "Rust Gate", "Pass / block"),
    ]
    write_card(out_dir, "card-veylqorix.svg", parts)


def make_vercode(out_dir):
    parts = strip_card("VERCODE", "Deterministic AI PR review", "TypeScript · Monorepo",
                       ["Runs ESLint, Semgrep and secrets checks on a pull request.",
                        "A task-routed LLM reviews the diff and posts inline findings."], "steel_hi")
    parts += [
        '<path class="wire" d="M550 42h33q8 0 8 8v10q0 8 8 8h30"/>',
        '<path class="accent" d="M672 68h31q8 0 8 8v9q0 8 8 8h28m-5 -4 5 4 -5 4"/>',
        '<path class="metal" d="M508 20h31l11 11v31h-42Z"/>',
        '<path class="edge" d="M539 21v10h10"/>',
        '<path class="wire" d="M514 36h7m-3.5 -3.5v7m8 -3.5h13m-24 10h7m4 0h10"/>',
        '<path class="metal" d="M634 52h33l8 16 -8 16h-33l-8 -16Z"/>',
        '<path class="wire" d="M644 61l-7 7 7 7m13 -14 7 7 -7 7"/>',
        '<path class="metal" d="M752 77h63v30h-40l-10 8v-8h-13Z"/>',
        '<path class="accent" d="M761 87h42m-42 9h26"/>',
        *caption(529, 83, "PR Diff", "Parsed"),
        *caption(651, 104, "Static", "Lint + scan"),
        *caption(783, 129, "Routed LLM", "Inline findings"),
    ]
    write_card(out_dir, "card-vercode.svg", parts)


def make_dock_buttons(out_dir):
    buttons = [
        ("live", 132, "Live demo", "M6 7h15v11H6Z M11.5 10l4 2.5 -4 2.5Z M10 21h7"),
        ("arch", 148, "Architecture", "M13.5 5l8 4.5 -8 4.5 -8 -4.5Z M5.5 13l8 4.5 8 -4.5 M5.5 17l8 4.5 8 -4.5"),
        ("repo", 136, "Repository", "M7 19V8q0 -2 2 -2h12v13H9q-2 0 -2 2t2 2h12 M11 6v7l2.5 -2 2.5 2V6"),
    ]
    for name, width, label, outline in buttons:
        title_id = "label" if name == "repo" else "title"
        parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="28" viewBox="0 0 {width} 28" '
            f'role="img" aria-labelledby="{title_id}" shape-rendering="geometricPrecision">',
            f'<title id="{title_id}">{label}</title>',
            f'<rect x=".5" y=".5" width="{width - 1}" height="27" rx="4" fill="{P("surface")}" stroke="{P("rule_hi")}"/>',
            f'<path d="M28 3v22" stroke="{P("rule_hi")}"/>',
            f'<path d="{outline}" fill="none" stroke="{P("champagne")}" stroke-width="1.4" '
            'stroke-linecap="round" stroke-linejoin="round"/>',
            f'<text x="37" y="18" font-family="{MONO}" fill="{P("ink")}" font-size="11.5">{label}</text>',
            f'<path d="m{width - 19} 17 6 -6m-5 0h5v5" fill="none" stroke="{P("muted")}" '
            'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        write_svg(out_dir, f"dock-btn-{name}.svg", parts)


def main():
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    make_ensembyte(out_dir)
    make_honor_plates(out_dir)
    make_veylqorix(out_dir)
    make_vercode(out_dir)
    make_dock_buttons(out_dir)
    print("wrote uniform-scale 860px project cards & dock buttons to assets/")


if __name__ == "__main__":
    main()
