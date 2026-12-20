"""Typography, blue paper and gold rules from Soumya's portfolio.

[INPUT]: Renderers supply the canvas size, section name and source caption.
[OUTPUT]: A light surface for illustrations and dotted sheets for activity and language figures.
[POS]: All visible cards share these colors. Each chart owns its data and marks.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from html import escape

from theme import SANS

PAPER = "#ffffff"
INK = "#101b34"
BLUE = "#1455cb"
TEAL = "#087360"
GOLD = "#edb444"
ORANGE = "#ed9d3d"
MUTED = "#475a77"
RULE = "#c8d9f0"
SERIF = "Georgia, 'Times New Roman', serif"


def paper(height, color=PAPER):
    return f'<rect width="860" height="{height}" rx="16" fill="{color}"/>'


def chart_sheet(height):
    return f"""
    <defs>
      <linearGradient id="sky-sheet" x2="1" y2=".6">
        <stop stop-color="#fff"/><stop offset=".55" stop-color="#f6faff"/><stop offset="1" stop-color="#dfedff"/>
      </linearGradient>
      <linearGradient id="sky-blue" x2="0" y2="1">
        <stop stop-color="#48b1ff"/><stop offset=".7" stop-color="#2174ff"/><stop offset="1" stop-color="#124ad8"/>
      </linearGradient>
      <pattern id="sky-dots" width="13" height="13" patternUnits="userSpaceOnUse">
        <circle cx="6.5" cy="6.5" r=".85" fill="#84b4ff" opacity=".4"/>
      </pattern>
    </defs>
    <rect x=".6" y=".6" width="858.8" height="{height-1.2:g}" rx="17" fill="url(#sky-sheet)" stroke="{RULE}"/>
    <rect x="1" y="1" width="858" height="{height-2}" rx="17" fill="url(#sky-dots)"/>
    """.strip()


def heading(title, detail):
    """Keep the separator clear of the longest heading at fallback font widths."""
    return f"""
      <text x="28" y="45" font-size="32" font-weight="bold" letter-spacing="-1.1" font-family="{SERIF}" fill="{INK}">{escape(title)}</text>
      <text x="830" y="39" font-size="15" text-anchor="end" font-family="{SANS}" font-weight="550" fill="{MUTED}">{escape(detail)}</text>
      <path d="M29 62.5H831" stroke="{RULE}"/>
      <path d="M29 62.5H60" stroke="#e29529"/>
      <path d="M61 57q0 5.5 6 5.5-6 0-6 5.5 0-5.5-6-5.5 6 0 6-5.5" fill="#e29529"/>
    """.strip()
