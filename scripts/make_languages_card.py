"""Generate the core language stack panel with python scripts/make_languages_card.py.

[INPUT]: data/languages.json supplies rounded shares of bytes in the five listed groups.
[OUTPUT]: build_svg returns the language panel. main writes languages-card.svg. STATIC=1 disables motion.
[POS]: The README embeds this plate. theme supplies its frame, typefaces and colors.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from html import escape
import json
import os
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
W = 860
LANGS = [
    ("Rust", P("bronze"), "Systems agent runtimes, Tauri v2 desktop, thread pools"),
    ("TypeScript", P("steel"), "Algorand x402 contracts, React, client engines"),
    ("Swift", P("champagne"), "Ensembyte Hydra agent heads, macOS worktrees"),
    ("Python", P("sage"), "DrishtiNet attack graphs, ML pipelines, automation"),
    ("Go / C++", P("subtle"), "Low-level IPC, socket protocols, system probes"),
]

MISSING_FILL = "url(#unavailable)"
DEFS = f"""<pattern id="unavailable" width="6" height="6" patternUnits="userSpaceOnUse">
  <rect width="6" height="6" fill="{P('surface')}"/>
  <path d="M-1 1l2-2m-2 8 8-8m-2 8 2-2" stroke="{P('subtle')}"/>
</pattern>"""
MOTION = f"""@media (prefers-reduced-motion: no-preference) {{
  @keyframes settleIndex {{ from {{ stroke: {P('champ_hi')}; }} to {{ stroke: {P('rule_hi')}; }} }}
  .plate-index {{ animation: settleIndex .6s ease-out; }}
}}"""


def percentage_grid(percentages: dict) -> str:
    fills = []
    missing = False
    for name, color, _ in LANGS:
        share = percentages.get(name)
        if share is None:
            missing = True
        else:
            fills.extend([color] * share)
    empty = MISSING_FILL if missing else P("track")
    cells = []
    for index in range(100):
        row, column = divmod(index, 10)
        color = fills[index] if index < len(fills) else empty
        cells.append(
            f'<rect x="{column * 16}" y="{row * 16}" width="14" height="14" rx="2" fill="{color}"/>'
        )
    return "\n".join(cells)


def language_row(index: int, name: str, color: str, work: str, share: str) -> str:
    y = 82 + index * 36
    return f"""<g>
    <rect x="222" y="{y - 12}" width="14" height="14" rx="2" fill="{color}"/>
    <text x="250" y="{y}" font-size="16" font-weight="600">{escape(name)}</text>
    <text x="410" y="{y}" text-anchor="end" font-family="{MONO}" font-size="16" font-weight="600">{escape(share)}</text>
    <text x="436" y="{y - 1}" font-size="13" fill="{P('muted')}">{escape(work)}</text>
  </g>"""


def build_svg(snapshot: dict, static: bool = False) -> str:
    percentages = snapshot.get("percentages") or {}
    labels = {
        name: "N/A" if percentages.get(name) is None else f"{percentages[name]}%"
        for name, _, _ in LANGS
    }
    shares = ", ".join(
        f"{name} {'unavailable' if share == 'N/A' else share}" for name, share in labels.items()
    )
    footer = "GitHub Linguist · Byte share within the five listed language groups across Selected Systems"
    if all(share == "N/A" for share in labels.values()):
        footer = "GitHub Linguist · Language data unavailable"
    elif "N/A" in labels.values():
        footer += " · N/A = unavailable"
    elif not any(percentages[name] for name, _, _ in LANGS):
        footer = "GitHub Linguist · Zero bytes recorded for the five listed language groups across Selected Systems"
    rules = " ".join(f"M222 {95.5 + i * 36}H836" for i in range(len(LANGS) - 1))
    rows = "\n".join(
        language_row(i, name, MISSING_FILL if labels[name] == "N/A" else color, work, labels[name])
        for i, (name, color, work) in enumerate(LANGS)
    )
    height = 288
    return f"""{open_svg(W, height, f'Core Language Stack: {shares}', extra_css='' if static else MOTION, extra_defs=DEFS)}
  <desc>Each colored cell represents one percentage point of bytes among the listed groups. Hatching marks unavailable data.</desc>
  {chassis_rect(W, height)}
  <g font-family="{SANS}" fill="{P('ink')}">
    <text x="24" y="33" font-size="22" font-weight="650">Core Language Stack</text>
    <text x="836" y="30" text-anchor="end" font-family="{MONO}" font-size="11" fill="{P('muted')}">Selected Systems</text>
    <path d="M24 46.5H836 M24 244.5H836 {rules}" fill="none" stroke="{P('rule')}"/>
    <g aria-hidden="true">
      <rect x="24.5" y="58.5" width="181" height="177" rx="4" fill="{P('well')}" stroke="{P('rule_hi')}"/>
      <g transform="translate(36 68)">{percentage_grid(percentages)}</g>
      <path class="plate-index" d="M32.5 75V64.5H43" fill="none" stroke="{P('rule_hi')}"/>
    </g>
    {rows}
    <text x="24" y="271" font-family="{MONO}" font-size="11" fill="{P('muted')}">{footer}</text>
  </g>
{close_svg()}"""


def main() -> None:
    source = ROOT / "data" / "languages.json"
    snapshot = json.loads(source.read_text(encoding="utf-8")) if source.exists() else {}
    svg = build_svg(snapshot, static=os.environ.get("STATIC") == "1")
    (ROOT / "languages-card.svg").write_text(svg, encoding="utf-8")
    print("wrote languages-card.svg")


if __name__ == "__main__":
    main()
