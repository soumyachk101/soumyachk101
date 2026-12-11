"""Draw five editorial project dossiers and three navigation buttons.

[INPUT]: Verified project descriptions, shared font stacks and SVG geometry; STATIC=1 omits motion.
[OUTPUT]: Accessible 860px project cards and compact navigation buttons in assets/.
[POS]: Run python scripts/make_project_cards.py from the profile checkout.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

from theme import MONO, SANS, open_svg


MINT, GOLD, INK, MUTED = "#9cf2ad", "#e9c990", "#eff6f0", "#adc0b2"
CARD_STYLE = f"""
  text {{ font-family: {SANS}; fill: {INK}; }}
  .title {{ font-size: 39px; font-weight: 720; letter-spacing: -1.6px; }}
  .body {{ font-size: 15.5px; }}
  .label {{ font-size: 13px; font-weight: 650; }}
  .micro, .legend, .diagram-title, .eyebrow {{
    font-family: {MONO}; font-size: 11px; letter-spacing: .2px; fill: {MUTED};
  }}
  .diagram-title, .eyebrow {{ font-weight: 650; letter-spacing: 1.1px; }}
  .eyebrow {{ fill: {MINT}; }}
  .honor {{ fill: {GOLD}; font-weight: 650; }}
  .muted {{ fill: {MUTED}; }}
  .tile {{ fill: #18271f; stroke: #3a5344; }}
  .wire, .signal, .glyph {{ fill: none; stroke-linecap: round; stroke-linejoin: round; }}
  .wire {{ stroke: #547462; stroke-width: 1.5px; }}
  .signal {{ stroke: {MINT}; stroke-width: 1.8px; }}
  .glyph {{ stroke: {MINT}; stroke-width: 1.45px; }}
  .gold {{ stroke: {GOLD}; }}
"""

PANEL_ENTRANCE = '''
  @media (prefers-reduced-motion: no-preference) {
    .diagram-enter { animation: dossier-reveal .8s cubic-bezier(.2,.75,.3,1) both; }
    @keyframes dossier-reveal { from { opacity: .48; } to { opacity: 1; } }
  }
'''

TRACE_STYLE = """
  .trace { display: none; }
  @media (prefers-reduced-motion: no-preference) {
    .trace { display: inline; animation: dispatch 1.2s ease-out .18s 1 both; }
    :root:target .trace { display: none; }
    @keyframes dispatch {
      from { stroke-dashoffset: 12; opacity: 0; }
      15% { opacity: 1; }
      75% { opacity: 1; }
      to { stroke-dashoffset: -100; opacity: 0; }
    }
  }
"""

CARD_DEFS = """
  <linearGradient id="dossier-bg" x1="0" x2="1" y1="0" y2="1">
    <stop stop-color="#17231c"/><stop offset="1" stop-color="#101713"/>
  </linearGradient>
  <pattern id="diagram-grid" width="12" height="12" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r=".65" fill="#476451" fill-opacity=".35"/>
  </pattern>
"""


@dataclass(frozen=True)
class Project:
    slug: str
    name: str
    index: str
    category: str
    copy: tuple[str, str]
    stack: str
    diagram_title: str
    honor: str = ""


def txt(x, y, style, value, anchor="start"):
    return f'<text x="{x}" y="{y}" class="{style}" text-anchor="{anchor}">{escape(value)}</text>'


def rect(x, y, width, height, cls="tile", radius=7):
    return f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" class="{cls}"/>'


def path(d, cls="wire"):
    return f'<path d="{d}" class="{cls}"/>'


def write_svg(out_dir, name, parts):
    (Path(out_dir) / name).write_text("\n".join([*parts, "</svg>", ""]), encoding="utf-8")


def dossier(out_dir, project, diagram, motion=False):
    title = f"{project.name}: {project.category}"
    desc = " ".join([*project.copy, project.stack, project.honor]).strip()
    svg = open_svg(860, 212, title, extra_css=CARD_STYLE + ((PANEL_ENTRANCE + (TRACE_STYLE if motion else ""))
                                          if os.environ.get("STATIC") != "1" else ""),
                   extra_defs=CARD_DEFS)
    if 'id="still"' not in svg:
        svg = svg.replace("<svg ", '<svg id="still" ', 1)
    parts = [
        svg,
        f"<desc>{escape(desc)}</desc>",
        '<rect x=".5" y=".5" width="859" height="211" rx="17" fill="url(#dossier-bg)" stroke="#385144"/>',
        '<path d="M21 1.5H839" stroke="#71917d" stroke-opacity=".35"/>',
        '<rect x="458" y="15" width="386" height="182" rx="12" fill="#0c1410" stroke="#324a3e"/>',
        '<rect x="459" y="16" width="384" height="180" rx="11" fill="url(#diagram-grid)"/>',
        txt(28, 39, "eyebrow", project.category.upper()),
        txt(28, 79, "title", project.name),
        txt(29, 113, "body", project.copy[0]),
        txt(29, 137, "body", project.copy[1]),
        '<path d="M29 156H429" stroke="#395345"/>',
        txt(29, 179, "legend", project.stack),
        txt(29, 197, "legend honor", project.honor) if project.honor else "",
        txt(476, 42, "diagram-title", project.diagram_title.upper()),
        txt(825, 42, "micro", project.index, "end"),
        '<path d="M476 52H825" stroke="#324a3e"/>',
        '<g transform="translate(476 65)" class="diagram-enter" aria-hidden="true">',
        *diagram,
        '</g>',
    ]
    write_svg(out_dir, f"card-{project.slug}.svg", parts)


def make_ensembyte(out_dir):
    project = Project("ensembyte", "Ensembyte", "01", "Agent orchestration",
                      ("Run parallel coding agents in one workspace.",
                       "Hydra isolates each head in a Git worktree."),
                      "SWIFT / RUST", "Hydra dispatch")
    motion = os.environ.get("STATIC") != "1"
    route = "M125 63h34c22 0 18 -41 48 -41h27"
    diagram = [
        path(route, "signal"), path("M125 63h109 M159 63c22 0 18 41 48 41h27"),
        rect(1, 38, 124, 50), txt(13, 61, "label", "Hydra"), txt(13, 77, "micro", "dispatcher"),
        path("M91 65h7m0 0 7-8h8m-15 8h15m-15 0 7 8h8", "glyph"),
    ]
    if motion:
        diagram.append(
            f'<path class="trace" d="{route}" pathLength="100" fill="none" stroke="{INK}" '
            'stroke-width="2.8" stroke-linecap="round" stroke-dasharray="10 118"/>'
        )
    for i, (y, head) in enumerate([(8, "worktree / 01"), (49, "worktree / 02"), (90, "worktree / 03")]):
        diagram.extend([
            rect(234, y, 114, 28),
            f'<circle cx="246" cy="{y + 14}" r="2.5" fill="{MINT if i == 0 else MUTED}"/>',
            txt(255, y + 18, "micro", head),
        ])
    dossier(out_dir, project, diagram, motion)


def make_veylqorix(out_dir):
    project = Project("veylqorix", "Veylqorix", "02", "Security & quality",
                      ("Combine security findings in one schema.",
                       "The Rust engine applies deterministic rules."),
                      "TYPESCRIPT / RUST", "Quality gate")
    diagram = [
        path("M93 28h20l30 32 M93 60h50 M93 92h20l30-32"),
        path("M228 60h37m-6-5 6 5-6 5", "signal"),
        rect(142, 36, 85, 48),
        txt(184, 57, "label", "Schema", "middle"), txt(184, 73, "micro", "normalize", "middle"),
        rect(266, 25, 82, 70), path("M307 38l10 4v8q0 7-10 12-10-5-10-12v-8Z M302 49l4 4 6-7", "glyph"),
        txt(307, 81, "label", "Rust gate", "middle"),
    ]
    for i, y in enumerate((15, 47, 79), 1):
        diagram += [rect(1, y, 92, 26), txt(12, y + 17, "micro", f"Scanner {i}")]
    diagram += [txt(1, 121, "micro", "Multiple inputs"), txt(348, 121, "micro", "Pass / block", "end")]
    dossier(out_dir, project, diagram)


def make_vercode(out_dir):
    project = Project("vercode", "VERCODE", "03", "Pull request review",
                      ("Run static checks, then route a diff to an LLM.",
                       "Send the findings back as inline PR comments."),
                      "TYPESCRIPT / MONOREPO", "Review pipeline")
    diagram = [
        rect(1, 7, 160, 111), path("M1 35h160"),
        txt(12, 26, "micro", "01  Pull request diff"),
        f'<rect x="11" y="44" width="140" height="20" rx="4" fill="#332925" stroke="#694d41"/>',
        f'<rect x="11" y="70" width="140" height="20" rx="4" fill="#203c2a" stroke="#45694e"/>',
        txt(19, 58, "micro", "− older line"), txt(19, 84, "micro", "+ proposed line"),
        txt(12, 106, "micro", "Lint + scan"),
        path("M161 81h22q9 0 9 10v4h13m-6-5 6 5-6 5", "signal"),
        rect(206, 31, 142, 87), path("M206 59h142"),
        txt(218, 50, "micro", "02  Inline finding"),
        path("M220 71h12m-12 7h8", "glyph"),
        txt(240, 77, "label", "Routed LLM"),
        path("M220 93h108 M220 103h72"),
    ]
    dossier(out_dir, project, diagram)


def make_credow(out_dir):
    project = Project("credow", "Credow", "04", "On-chain corporate credit",
                      ("Issue corporate credit on Algorand.",
                       "Recipients claim via x402; the rest stays in a vault."),
                      "TYPESCRIPT / ALGORAND", "Treasury allocation", "FusioniX ’26 · Joint Winner")
    diagram = [
        path("M135 62h27q17 0 17 -18v-5q0 -13 15 -13h24", "signal"),
        path("M162 62q17 0 17 18v5q0 13 15 13h24", "signal gold"),
        rect(1, 31, 134, 62),
        path("M14 51l10-5 10 5m-18 2h16m-14 2v8m6-8v8m6-8v8m-15 3h18", "glyph"),
        txt(43, 57, "label", "Treasury"), txt(43, 74, "micro", "credit balance"),
        rect(218, 6, 130, 40),
        path("M231 25h11m-5-4 5 4-5 4", "glyph"),
        txt(250, 31, "label", "x402 claim"),
        rect(218, 78, 130, 40),
        path("M231 93h12v11h-12Z M234 93v-2a3 3 0 0 1 6 0v2", "glyph gold"),
        txt(250, 103, "label", "Yield vault"),
    ]
    dossier(out_dir, project, diagram)


def make_drishtinet(out_dir):
    project = Project("drishtinet", "DrishtiNet", "05", "Local network evidence",
                      ("Review network flows and trace paths locally.",
                       "Export a redacted report you can share."),
                      "TAURI / PYTHON / SQLITE", "Network evidence map",
                      "Buildathon ’26 · Regional Finalist")
    diagram = [
        path("M39 60 127 24 236 47 319 74 M39 60l88 38 109-51m-109 51 192-24 M127 24v74"),
        path("M39 60 127 24 236 47 319 74", "signal"),
        f'<circle cx="319" cy="74" r="22" fill="none" stroke="{GOLD}" stroke-opacity=".42"/>',
        f'<circle cx="319" cy="74" r="30" fill="none" stroke="{GOLD}" stroke-opacity=".18"/>',
        txt(39, 89, "micro", "Gateway", "middle"),
        txt(127, 14, "micro", "Identity", "middle"),
        txt(127, 121, "micro", "API", "middle"),
        txt(236, 76, "micro", "Service", "middle"),
        txt(319, 121, "micro honor", "Critical DB", "middle"),
    ]
    for x, y, r, color in [(39, 60, 8, MINT), (127, 24, 7, MINT), (127, 98, 6, MUTED),
                           (236, 47, 7, MINT), (319, 74, 9, GOLD)]:
        diagram += [
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="#17261e" stroke="{color}" stroke-width="1.8"/>',
            f'<circle cx="{x}" cy="{y}" r="2.3" fill="{color}"/>',
        ]
    dossier(out_dir, project, diagram)


def make_dock_buttons(out_dir):
    buttons = [
        ("live", 130, "Live demo", "M1 2h15v11H1Z M6.5 5l4 2.5-4 2.5Z M5 16h7"),
        ("arch", 145, "Architecture", "M8.5 1l8 4.5-8 4.5-8-4.5Z M.5 9l8 4.5 8-4.5 M.5 13l8 4.5 8-4.5"),
        ("repo", 133, "Repository", "M2 15V3q0-2 2-2h12v13H4q-2 0-2 2t2 2h12 M6 1v7l2.5-2L11 8V1"),
    ]
    for name, width, label, outline in buttons:
        parts = [
            open_svg(width, 30, label),
            f'<rect x=".5" y=".5" width="{width - 1}" height="29" rx="8" fill="#121e17" stroke="#3b5948"/>',
            '<rect x="3" y="3" width="26" height="24" rx="6" fill="#22372a"/>',
            f'<path transform="translate(7 6)" d="{outline}" fill="none" stroke="{MINT}" '
            'stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>',
            f'<text x="37" y="19.5" font-family="{SANS}" fill="{INK}" font-size="12" font-weight="650">{label}</text>',
            f'<path d="m{width - 18} 18 6-6m-5 0h5v5" fill="none" stroke="{MUTED}" '
            'stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"/>',
        ]
        write_svg(out_dir, f"dock-btn-{name}.svg", parts)


def main():
    out_dir = Path(__file__).resolve().parent.parent / "assets"
    out_dir.mkdir(exist_ok=True)
    for generate in (make_ensembyte, make_veylqorix, make_vercode, make_credow, make_drishtinet, make_dock_buttons):
        generate(out_dir)
    print("wrote five 860px project dossiers and three navigation buttons to assets/")


if __name__ == "__main__":
    main()
