"""Generate the core language stack panel with python scripts/make_languages_card.py.

[INPUT]: data/languages.json supplies byte shares for the README's selected projects.
[OUTPUT]: build_svg returns the language panel. main writes languages-card.svg at the profile root.
[POS]: Supplies the README language panel for the profile artwork workflow.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W = 860
LANGS = [
    ("Rust", "#f2ce92", "Systems agent runtimes, Tauri v2 desktop, thread pools"),
    ("TypeScript", "#d1d6df", "Algorand x402 contracts, React, client engines"),
    ("Swift", "#a5aebb", "Ensembyte Hydra agent heads, macOS worktrees"),
    ("Python", "#7b8798", "DrishtiNet attack graphs, ML pipelines, automation"),
    ("Go / C++", "#566273", "Low-level IPC, socket protocols, system probes"),
]

STYLE = """<style>
  text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; fill: #f3f4f6; }
  .heading { font-size: 22px; font-weight: 650; }
  .mono { font-family: 'SF Mono', Consolas, 'Liberation Mono', monospace; }
  .measure { font-size: 17px; font-weight: 600; }
  .language { font-size: 16px; font-weight: 650; }
  .work { fill: #c9ced6; font-size: 13px; }
  .note { fill: #abb3c0; font-size: 11px; }
</style>"""


def percentage_grid(percentages: dict) -> str:
    runs = []
    cell = 0
    for name, color, _ in LANGS:
        end = cell + percentages.get(name, 0)
        while cell < end:
            row, column = divmod(cell, 10)
            count = min(10 - column, end - cell)
            runs.append(
                f'<rect x="{16 * column}" y="{16 * row}" width="{16 * count}" '
                f'height="16" fill="{color}"/>'
            )
            cell += count
    return "\n".join(runs)


def language_row(index: int, name: str, color: str, work: str, share: str) -> str:
    y = 81 + index * 36
    accent = f' style="fill:{color}"' if index == 0 else ""
    return f"""<g>
    <path d="M223 {y - 11}h10v10h-10Z" fill="{color}"/>
    <text class="language" x="246" y="{y}">{escape(name)}</text>
    <text class="measure mono" x="412" y="{y}" text-anchor="end"{accent}>{share}</text>
    <text class="work" x="438" y="{y - 1}">{escape(work)}</text>
  </g>"""


def build_svg(snapshot: dict) -> str:
    percentages = snapshot.get("percentages", {})
    labels = {name: f"{percentages[name]}%" if name in percentages else "—" for name, _, _ in LANGS}
    height = max(288, 108 + 36 * len(LANGS))
    title = escape("Core Language Stack: " + ", ".join(name for name, *_ in LANGS))
    shares = ", ".join(f"{escape(name)} {share}" for name, share in labels.items())
    footer = "Source: GitHub Linguist · Share of bytes among the listed languages in Selected Systems"
    if not percentages:
        footer = "Language data unavailable"
    rules = " ".join(f"M222 {93.5 + i * 36}H836" for i in range(len(LANGS) - 1))
    rows = "\n  ".join(
        language_row(i, name, color, work, labels[name])
        for i, (name, color, work) in enumerate(LANGS)
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{height}" viewBox="0 0 {W} {height}" role="img" aria-label="{title}" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>{title}</title>
  <desc>Each square represents one percentage point. {shares}.</desc>
  <defs>
    <pattern id="cells" width="16" height="16" patternUnits="userSpaceOnUse">
      <path d="M0 0H16V16H0Z" fill="none" stroke="#101318" stroke-width="4"/>
    </pattern>
  </defs>
  {STYLE}
  <rect x=".5" y=".5" width="{W - 1}" height="{height - 1}" rx="8" fill="#101318" stroke="#363d49"/>
  <text class="heading" x="24" y="33">Core Language Stack</text>
  <text class="mono note" x="836" y="29" text-anchor="end" letter-spacing=".65">SELECTED PROJECTS</text>
  <path d="M24 46.5H836 M24 {height - 43.5}H836" fill="none" stroke="#343b46"/>
  <g transform="translate(32 67)" aria-hidden="true">
    {percentage_grid(percentages)}
    <rect width="160" height="160" fill="url(#cells)"/>
    <path d="M-6 7V-6H7 M153 166h13v-13" fill="none" stroke="#939eab"/>
  </g>
  <path d="{rules}" fill="none" stroke="#343b46"/>
  {rows}
  <text class="mono note" x="24" y="{height - 17}">{footer}</text>
</svg>
"""


def main() -> None:
    source = ROOT / "data" / "languages.json"
    snapshot = json.loads(source.read_text(encoding="utf-8")) if source.exists() else {}
    (ROOT / "languages-card.svg").write_text(build_svg(snapshot), encoding="utf-8")
    print("wrote languages-card.svg")


if __name__ == "__main__":
    main()
