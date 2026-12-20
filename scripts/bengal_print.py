"""Typography, blue paper and gold rules from Soumya's portfolio.

[INPUT]: The canvas uses the local Fraunces 500 figure subset and each renderer’s values.
[OUTPUT]: figure typesets changing numbers. figure_style embeds the WOFF2 file in standalone SVGs.
[POS]: All visible cards share these colors. Each chart owns its data and marks.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from base64 import b64encode
from functools import cache
from html import escape
from pathlib import Path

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


@cache
def figure_style():
    """Use the portfolio's Fraunces 500 lining figures without fetching a font at view time."""
    font = Path(__file__).resolve().parents[1] / "assets" / "fraunces-figures.woff2"
    payload = b64encode(font.read_bytes()).decode("ascii")
    return (
        "<style>@font-face{font-family:Fraunces;src:url(data:font/woff2;base64,"
        + payload
        + ") format('woff2');font-weight:500}"
        ".figure{font-family:Fraunces,Georgia,serif;font-weight:500;"
        "font-variant-numeric:lining-nums proportional-nums;letter-spacing:-.055em}</style>"
    )


def figure(x, y, value, size, color=INK, *, anchor="start"):
    return (f'<text class="figure" x="{x}" y="{y}" fill="{color}" font-size="{size:g}" '
            f'text-anchor="{anchor}">{escape(str(value))}</text>')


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
