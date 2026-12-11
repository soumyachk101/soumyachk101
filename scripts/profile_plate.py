"""Shared drawing primitives for the identity, honors, language and contact plates.

[INPUT]: Editorial text and local snapshots supplied by the generator.
[OUTPUT]: Self-contained 860-wide SVG. Default artwork is the final, still composition.
[POS]: Imported by the four profile plate generators; no runtime or remote assets.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAPER = "#eef4e8"
MUTED = "#b3c5b9"
PINE = "#9cf2ad"
GOLD = "#f0cd83"
INK = "#101713"
RULE = "#384b40"
MONO = "ui-monospace, 'SF Mono', Consolas, 'Liberation Mono', monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"


def text(x, y, value, size=14, color=PAPER, *, mono=False, weight=400, spacing=None, anchor=None):
    attributes = f' font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" fill="{color}"'
    if spacing is not None:
        attributes += f' letter-spacing="{spacing}"'
    if anchor:
        attributes += f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}"{attributes}>{escape(str(value))}</text>'


def label(x, y, value, color=MUTED, anchor=None):
    return text(x, y, value, 11.5, color, mono=True, spacing=".7", weight=500, anchor=anchor)


def plate(height, title, description, body, *, defs="", motion="", static=False):
    css = ""
    if motion and not static:
        css = f'<style>@media (prefers-reduced-motion:no-preference){{{motion}}} #still:target *{{animation:none!important}}</style>'
    markup = f'''<svg xmlns="http://www.w3.org/2000/svg" width="860" height="{height}" viewBox="0 0 860 {height}"
  id="still" role="img" aria-labelledby="plate-title plate-desc">
  <title id="plate-title">{escape(title)}</title>
  <desc id="plate-desc">{escape(description)}</desc>
  <defs>
    <pattern id="dimples" width="12" height="12" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".8" fill="#78927e" opacity=".35"/></pattern>
    <clipPath id="page"><rect x=".5" y=".5" width="859" height="{height-1}" rx="16"/></clipPath>
    {defs}
  </defs>{css}
  <g clip-path="url(#page)">
    <rect width="860" height="{height}" fill="{INK}"/>
    {body}
  </g>
  <rect x=".5" y=".5" width="859" height="{height-1}" rx="16" fill="none" stroke="{RULE}"/>
</svg>
'''
    return "\n".join(line.rstrip() for line in markup.splitlines() if line.strip()) + "\n"


def write(filename, svg):
    (ROOT / filename).write_text(svg, encoding="utf-8")
    print(f"wrote {filename}")
