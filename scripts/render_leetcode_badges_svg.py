"""Show the highest LeetCode milestone beside the remaining badges grouped by category.

[INPUT]: data/leetcode.json supplies earned badges and icon URLs. The last render retains their thumbnails.
[OUTPUT]: main writes the standalone leetcode-badges.svg. STATIC=1 keeps the featured badge still.
[POS]: The profile refresh supplies badge records. bengal_print supplies the light card frame.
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

from bengal_print import (
    BLUE,
    INK,
    MUTED,
    RULE,
    TEAL,
    chart_sheet,
    heading,
)
from PIL import Image
from theme import MONO, SANS, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "leetcode.json"
OUT_PATH = ROOT / "leetcode-badges.svg"
W = 860
COLS, CELL_W, ROW_H = 3, 202, 90
MEDAL_MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .featured { animation: lift 1s ease-out; }
  @keyframes lift { from { transform:translateY(5px) } to { transform:translateY(0) } }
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
        f'font-size="{size // 3}" font-weight="700" fill="{BLUE}">{escape(mark)}</text>'
    )


def title_svg(badge: dict, x: float, y: int, featured: bool = False) -> str:
    title = short_title(badge)
    size, width, leading = (20, 208, 22) if featured else (14.5, 133, 17)
    lines = textwrap.wrap(title, width=round(width / (size * .55)), max_lines=2, placeholder="…")
    color = BLUE if featured else INK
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


def featured_medal(badge: dict, icons: dict[str, str], alone: bool) -> str:
    cx = W / 2 if alone else 125
    return f"""<g text-anchor="middle" transform="translate({cx:g} 174)">
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "N/A")}</title>
  <circle r="95" fill="none" stroke="{RULE}" stroke-dasharray="3 6"/>
  <circle r="86" fill="white" stroke="{RULE}"/>
  <ellipse cy="66" rx="39" ry="5" fill="#bfd3f6" opacity=".55"/>
  <g class="featured">{icon_svg(badge, 0, -3, 134, icons)}</g>
  {title_svg(badge, 0, 125, featured=True)}
  <text y="157" font-family="{SANS}" font-size="14" fill="{BLUE}">{escape(date_earned(badge) or "N/A")}</text>
</g>"""


def ledger_entry(badge: dict, index: int, icons: dict[str, str]) -> str:
    row, col = divmod(index, COLS)
    x, y = 276 + col * CELL_W, 109 + row * ROW_H
    ink = {"ANNUAL": BLUE, "QUEST": TEAL, "DAILY": INK}.get(category(badge), MUTED)
    return f"""<g>
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "N/A")}</title>
  <circle cx="{x}" cy="{y}" r="29" fill="#ffffff" stroke="{RULE}"/>
  {icon_svg(badge, x, y, 54, icons)}
  <text x="{x + 37}" y="{y - 24}" font-family="{MONO}" font-size="11" letter-spacing="1" fill="{ink}">{category(badge)}</text>
  {title_svg(badge, x + 37, y + 4)}
  <text x="{x + 37}" y="{y + 32}" font-family="{SANS}" font-size="13" fill="{MUTED}">{escape(date_earned(badge) or "N/A")}</text>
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
        open_svg(W, height, f"LeetCode badges: @{username}",
                 extra_css=MEDAL_MOTION if not static else ""),
        chart_sheet(height),
        f'<g font-family="{SANS}">',
        heading("LeetCode badges", earned),
    ]
    if badges:
        featured = max(badges, key=milestone_days)
        badges.remove(featured)
        icons = cached_icons or {}
        description = ", ".join(f"{badge_name(b)} {date_earned(b)}".strip() for b in [featured, *badges])
        parts.insert(1, f"<desc>{escape(description)}</desc>")
        parts.append(featured_medal(featured, icons, alone=not badges))
        for row in range(1, rows):
            width = min(COLS, len(badges) - row * COLS) * CELL_W - 21
            parts.append(f'<path d="M247 {64.5 + row * ROW_H}h{width}" stroke="{RULE}"/>')
        parts.extend(ledger_entry(badge, i, icons) for i, badge in enumerate(badges))
    else:
        message = "No medals recorded yet" if records is not None else "Medal data unavailable"
        parts.append(f'<text x="430" y="117" text-anchor="middle" font-size="17" fill="{MUTED}">{message}</text>')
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
