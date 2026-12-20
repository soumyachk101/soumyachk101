"""Set the shared portfolio title, sparkle rule and pale dotted ground.

[INPUT]: bengal_print provides the navy ink, blue rules and Georgia title face.
[OUTPUT]: title, rule, field and backdrop supply inline SVG for the three portfolio panels.
[POS]: The contact panorama, tram line and certificate gallery share these details.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from html import escape

from bengal_print import INK, RULE, SERIF


def title(x, y, value, size=34, *, color=INK):
    return (
        f'<text x="{x}" y="{y}" fill="{color}" font-family="{SERIF}" '
        f'font-size="{size}" font-weight="700" letter-spacing="{-.035*size:.2f}">{escape(value)}</text>'
    )


def rule(x, y, length):
    return f"""
      <g transform="translate({x} {y})" aria-hidden="true">
        <path d="M0 0H{length}" stroke="{RULE}"/>
        <path d="M0 0H80" stroke="#eda247"/>
        <path d="M0-8Q0 0 8 0Q0 0 0 8Q0 0-8 0Q0 0 0-8" fill="#e99532"/>
      </g>
    """


def field():
    return """
      <linearGradient id="wash" x2=".86" y2="1">
        <stop stop-color="#eaf3ff"/><stop offset=".35" stop-color="#fff"/>
        <stop offset=".72" stop-color="#fff"/><stop offset="1" stop-color="#edf5ff"/>
      </linearGradient>
      <pattern id="points" width="14" height="14" patternUnits="userSpaceOnUse">
        <circle cx="4" cy="4" r=".9" fill="#9abef8"/>
      </pattern>
    """


def backdrop(height):
    return f"""
      <rect width="860" height="{height}" fill="url(#wash)"/>
      <rect width="860" height="{height}" fill="url(#points)" opacity=".25"/>
    """
