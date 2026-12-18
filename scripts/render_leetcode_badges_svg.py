"""Render the highest LeetCode milestone with gold laurels and the other earned badges in date order per category.

[INPUT]: data/leetcode.json supplies earned badges and icon URLs. The last render retains their thumbnails.
[OUTPUT]: main writes the standalone leetcode-badges.svg. STATIC=1 omits the rim reflection.
[POS]: The profile refresh runs this renderer after fetch_leetcode.py.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from __future__ import annotations

import base64
import json
import os
import re
import textwrap
import urllib.request
import xml.etree.ElementTree as ET
from html import escape
from http.client import HTTPException
from io import BytesIO
from pathlib import Path
from urllib.parse import urljoin

from PIL import Image
from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "leetcode.json"
OUT_PATH = ROOT / "leetcode-badges.svg"
W = 860
COLS, CELL_W, ROW_H = 3, 202, 90
MEDAL_LIGHT = f"""
<linearGradient id="line" gradientUnits="userSpaceOnUse" x1="28" x2="832">
  <stop stop-color="{P('champagne')}" stop-opacity=".72"/><stop offset=".53" stop-color="{P('rule_hi')}"/>
  <stop offset="1" stop-color="{P('rule')}"/>
</linearGradient>
<radialGradient id="medalLight">
  <stop stop-color="#d39545" stop-opacity=".72"/>
  <stop offset="1" stop-color="#a47e49" stop-opacity="0"/>
</radialGradient>
<linearGradient id="struckRim" x2=".85" y2="1">
  <stop stop-color="#896444"/><stop offset=".18" stop-color="#fff2d2"/>
  <stop offset=".37" stop-color="#dfa569"/><stop offset=".48" stop-color="#865c3c"/>
  <stop offset=".7" stop-color="#f7d7a3"/><stop offset=".78" stop-color="#fffae3"/>
  <stop offset="1" stop-color="#a67042"/>
</linearGradient>
<linearGradient id="ribbon" x2="1" y2=".1">
  <stop stop-color="#593c29"/><stop offset=".18" stop-color="#ae7846"/>
  <stop offset=".23" stop-color="#efc98b"/><stop offset=".29" stop-color="#6c472e"/>
  <stop offset=".7" stop-color="#ac7343"/><stop offset=".77" stop-color="#edc98c"/>
  <stop offset=".85" stop-color="#956339"/><stop offset="1" stop-color="#513524"/>
</linearGradient>
<radialGradient id="enamel" cx=".3" cy=".25" r=".8">
  <stop stop-color="#3c4653"/><stop offset="1" stop-color="{P("well")}"/>
</radialGradient>
<radialGradient id="glint">
  <stop stop-color="#fff"/><stop offset=".18" stop-color="#ffedbf" stop-opacity=".88"/>
  <stop offset="1" stop-color="#f6c575" stop-opacity="0"/>
</radialGradient>
<path id="laurel" d="M0 0Q-8-7-5-19Q3-14 0 0Z" fill="url(#struckRim)"/>
<g id="wreath">
  <path d="M-39 85Q-116 47-90-34" stroke="#c99e68" fill="none"/>
  <use href="#laurel" transform="translate(-90 -34) rotate(30)"/>
  <use href="#laurel" transform="translate(-93 -20) rotate(-15)"/>
  <use href="#laurel" transform="translate(-94 -13) rotate(45)"/>
  <use href="#laurel" transform="translate(-95 -3) rotate(-23)"/>
  <use href="#laurel" transform="translate(-94 4) rotate(40)"/>
  <use href="#laurel" transform="translate(-92 14) rotate(-30)"/>
  <use href="#laurel" transform="translate(-90 22) rotate(29)"/>
  <use href="#laurel" transform="translate(-86 32) rotate(-41)"/>
  <use href="#laurel" transform="translate(-82 39) rotate(23)"/>
  <use href="#laurel" transform="translate(-76 49) rotate(-54)"/>
  <use href="#laurel" transform="translate(-72 54) rotate(13)"/>
  <use href="#laurel" transform="translate(-63 65) rotate(-64)"/>
  <use href="#laurel" transform="translate(-58 69) rotate(4)"/>
  <use href="#laurel" transform="translate(-48 79) rotate(-77)"/>
</g>
<clipPath id="upperBevel">
  <path d="M-70 0a70 70 0 0 1 140 0h-13a57 57 0 0 0-114 0Z"/>
</clipPath>
"""
RIM_MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .rim-glint { animation: graze 1.35s cubic-bezier(.5,0,.25,1) .2s; }
  @keyframes graze { to { transform: translateX(210px); } }
}
"""


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def badge_name(badge: dict) -> str:
    return str(badge.get("displayName") or badge.get("name") or "Badge").strip()


def short_title(badge: dict) -> str:
    title = re.sub(r"\s+Badge(?=\s+\d{4}$|$)", "", badge_name(badge))
    return title.replace(" LeetCoding Challenge", " Challenge")


def category(badge: dict) -> str:
    name = str(badge.get("name") or "").lower()
    if "annual" in name:
        return "ANNUAL"
    if "quest" in name:
        return "QUEST"
    if "challenge" in name or "daily" in name:
        return "DAILY"
    return "BADGE"


def date_earned(badge: dict) -> str:
    return str(badge.get("creationDate") or "")


def sort_badges(badges: list[dict]) -> list[dict]:
    by_date = sorted(badges, key=date_earned, reverse=True)
    priority = {"ANNUAL": 0, "QUEST": 1, "DAILY": 2, "BADGE": 3}
    return sorted(by_date, key=lambda badge: priority[category(badge)])


def milestone_days(badge: dict) -> int:
    match = re.search(r"\b(\d+)[\s-]+days?\b", badge_name(badge), re.IGNORECASE)
    return int(match.group(1)) if match else 0


def fetch_icon_uri(icon_path: str, date_key: str, cache: dict[str, str]) -> str | None:
    cached = cache.get(icon_path) or cache.get(date_key) or ""
    if re.fullmatch(r"data:image/png;base64,[A-Za-z0-9+/]+=*", cached):
        return cached
    if not icon_path:
        return None

    url = urljoin("https://leetcode.com/", icon_path)
    if not url.startswith(("https://", "http://")):
        return None
    try:
        request = urllib.request.Request(
            url, headers={"User-Agent": "Mozilla/5.0 (compatible; ProfileTelemetry/1.0)"}
        )
        with (
            urllib.request.urlopen(request, timeout=8) as response,
            Image.open(BytesIO(response.read())) as icon,
        ):
            if icon.format != "PNG":
                return None
            thumbnail = icon.convert("RGBA")
            thumbnail.thumbnail((128, 128), Image.Resampling.LANCZOS)
            buf = BytesIO()
            thumbnail.save(buf, format="PNG", optimize=True)
    except (OSError, ValueError, HTTPException):
        return None
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def icon_svg(badge: dict, cx: float, cy: int, size: int, icons: dict[str, str]) -> str:
    date = date_earned(badge)
    uri = fetch_icon_uri(str(badge.get("icon") or ""), date, icons)
    if uri:
        return (
            f'<image data-icon="{escape(str(badge.get("icon") or ""))}" data-date="{escape(date)}" '
            f'x="{cx - size / 2:g}" y="{cy - size / 2:g}" '
            f'width="{size}" height="{size}" href="{uri}" preserveAspectRatio="xMidYMid meet"/>'
        )
    days = milestone_days(badge)
    initials = "".join(word[0] for word in short_title(badge).split()[:3])
    mark = str(days) if days else initials.upper() or "LC"
    return (
        f'<text x="{cx:g}" y="{cy + 5}" text-anchor="middle" font-family="{MONO}" '
        f'font-size="{size // 3}" font-weight="700" fill="{P("champagne")}">{escape(mark)}</text>'
    )


def title_svg(badge: dict, x: float, y: int, featured: bool = False) -> str:
    title = short_title(badge)
    size, width, leading = (20, 208, 22) if featured else (14.5, 133, 17)
    lines = textwrap.wrap(title, width=round(width / (size * .55)), max_lines=2, placeholder="…")
    color = P("champ_hi" if featured else "ink")
    weight = 650 if featured else 600
    spans = []
    for i, line in enumerate(lines):
        baseline = y + i * leading - (len(lines) - 1) * leading / 2
        fit = f' textLength="{width}" lengthAdjust="spacingAndGlyphs"' if len(line) * size * .60 > width else ""
        spans.append(f'<tspan x="{x:g}" y="{baseline:g}"{fit}>{escape(line)}</tspan>')
    return (
        f'<text font-family="{SANS}" font-size="{size}" font-weight="{weight}" fill="{color}">'
        f'{"".join(spans)}</text>'
    )


def featured_medal(badge: dict, icons: dict[str, str], alone: bool, static: bool = False) -> str:
    cx = W / 2 if alone else 125
    glint = "" if static else (
        '<g clip-path="url(#upperBevel)"><path class="rim-glint" d="M-85-75h9l-32 78h-9Z" '
        'fill="#fffce9" opacity=".75"/></g>'
    )
    return f"""<g text-anchor="middle" transform="translate({cx:g} 159)">
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "N/A")}</title>
  <circle r="120" fill="url(#medalLight)"/>
  <use href="#wreath"/><use href="#wreath" transform="scale(-1 1)"/>
  <g fill="url(#ribbon)" stroke="#ca9862" stroke-linejoin="round">
    <path d="M-32 45l-21 63 22-10 12 17L0 50Z"/>
    <path d="M32 45l21 63-22-10-12 17L0 50Z"/>
  </g>
  <circle cy="4" r="71" fill="{P("well")}" stroke="#b88753"/>
  <circle r="71" fill="url(#struckRim)" stroke="#fedca0"/>
  <circle r="66" fill="none" stroke="#4e2a16" stroke-width="5" stroke-dasharray="1.1 2.67" opacity=".72"/>
  <circle r="62" fill="none" stroke="#fff1cc"/>
  {glint}
  <circle cx="-33" cy="-63" r="21" fill="url(#glint)"/>
  <path d="M-46-63Q-33-63-33-73Q-33-63-20-63Q-33-63-33-53Q-33-63-46-63Z" fill="#fff"/>
  <circle r="58" fill="url(#enamel)" stroke="#5d4029" stroke-width="2"/>
  <circle r="54" fill="none" stroke="{P("champagne")}" stroke-opacity=".48" stroke-dasharray="1 3"/>
  {icon_svg(badge, 0, 0, 96, icons)}
  {title_svg(badge, 0, 143, featured=True)}
  <text y="171" font-family="{MONO}" font-size="12" fill="{P("champagne")}">{escape(date_earned(badge) or "N/A")}</text>
</g>"""


def ledger_entry(badge: dict, index: int, icons: dict[str, str]) -> str:
    row, col = divmod(index, COLS)
    x, y = 276 + col * CELL_W, 109 + row * ROW_H
    metal = {"ANNUAL": "champagne", "QUEST": "sage_hi", "DAILY": "steel_hi"}.get(category(badge), "muted")
    return f"""<g>
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "N/A")}</title>
  <circle cx="{x}" cy="{y}" r="29" fill="url(#enamel)" stroke="{P("rule_hi")}"/>
  {icon_svg(badge, x, y, 54, icons)}
  <text x="{x + 37}" y="{y - 24}" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{P(metal)}">{category(badge)}</text>
  {title_svg(badge, x + 37, y + 4)}
  <text x="{x + 37}" y="{y + 32}" font-family="{MONO}" font-size="12" fill="{P("muted")}">{escape(date_earned(badge) or "N/A")}</text>
</g>"""


def build_svg(data: dict, cached_icons: dict[str, str] | None = None, static: bool = False) -> str:
    username = str(data.get("username") or "soumya-chk101")
    records = data.get("badges")
    badges = sort_badges(records or [])
    count = len(badges)
    earned = f"{count} earned" if records is not None else "Unavailable"
    rows = (max(0, count - 1) + COLS - 1) // COLS
    height = 84 + max(3, rows) * ROW_H if count else 180
    parts = [
        open_svg(W, height, f"LeetCode medals: @{username}", extra_defs=MEDAL_LIGHT,
                 extra_css=RIM_MOTION if not static else ""),
        chassis_rect(W, height, rx=14),
        f'<g font-family="{SANS}">',
        (f'<path transform="translate(29 20)" d="M2 0H8L12 7M19 0H13L9 7M10.5 7a7 7 0 1 1 0 14a7 7 0 1 1 0-14M8 14l2 2 3-4" '
         f'stroke="{P("champagne")}" stroke-width="2" stroke-linecap="round" fill="none"/>'),
        f'<text x="64" y="40" font-size="26" font-weight="660" letter-spacing="-.6" fill="{P("ink")}">LeetCode medals</text>',
        f'<text x="832" y="38" text-anchor="end" font-family="{MONO}" font-size="14" fill="{P("champagne")}">{earned}</text>',
        '<path d="M28 58.5h804" stroke="url(#line)"/>',
    ]
    if badges:
        featured = max(badges, key=milestone_days)
        badges.remove(featured)
        icons = cached_icons or {}
        description = ", ".join(f"{badge_name(b)} {date_earned(b)}".strip() for b in [featured, *badges])
        parts.insert(1, f"<desc>{escape(description)}</desc>")
        parts.append(featured_medal(featured, icons, alone=not badges, static=static))
        for row in range(1, rows):
            width = min(COLS, len(badges) - row * COLS) * CELL_W - 21
            parts.append(f'<path d="M247 {64.5 + row * ROW_H}h{width}" stroke="{P("rule")}"/>')
        parts.extend(ledger_entry(badge, i, icons) for i, badge in enumerate(badges))
    else:
        message = "No medals recorded yet" if records is not None else "Medal data unavailable"
        parts.append(f'<text x="430" y="117" text-anchor="middle" font-size="17" fill="{P("muted")}">{message}</text>')
    parts.extend(["</g>", close_svg()])
    return "\n".join(parts)


def main() -> None:
    try:
        previous = ET.parse(OUT_PATH)
        icons = {image.get("data-icon"): image.get("href", "")
                 for image in previous.iter("{http://www.w3.org/2000/svg}image") if image.get("data-icon")}
    except (OSError, ET.ParseError):
        icons = {}
    svg = build_svg(load_data(), cached_icons=icons, static=os.environ.get("STATIC") == "1")
    OUT_PATH.write_text(svg, encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
