#!/usr/bin/env python3
"""Render the featured LeetCode medal and the earned-badge ledger.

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
from theme import MONO, P, SANS, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "leetcode.json"
OUT_PATH = ROOT / "leetcode-badges.svg"
W = 860
COLS, CELL_W, ROW_H = 3, 202, 80
MEDAL_LIGHT = (
    '<radialGradient id="medalLight" cx="50%" cy="42%" r="75%">'
    '<stop stop-color="#3d352c"/><stop offset=".64" stop-color="#24221f"/>'
    '<stop offset="1" stop-color="#17191c"/></radialGradient>'
    '<linearGradient id="struckRim" x1="0" y1="0" x2="1" y2="1">'
    f'<stop stop-color="{P("champ_hi")}"/><stop offset=".28" stop-color="{P("champagne")}"/>'
    f'<stop offset=".52" stop-color="{P("champ_lo")}"/><stop offset=".78" stop-color="{P("champagne")}"/>'
    f'<stop offset="1" stop-color="{P("champ_lo")}"/></linearGradient>'
    '<clipPath id="upperBevel"><path d="M67 151a52.5 52.5 0 0 1 105 0h-3a49.5 49.5 0 0 0-99 0Z"/></clipPath>'
)
RIM_MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .rim-glint { animation: graze 1.2s cubic-bezier(.77,0,.175,1) .2s 1 both; }
  @keyframes graze { from { transform: translateX(0); } to { transform: translateX(145px); } }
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
        with urllib.request.urlopen(request, timeout=8) as response:
            with Image.open(BytesIO(response.read())) as icon:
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
    size, width, leading = (18, 174, 20) if featured else (13, 137, 15)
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
    offset = (W / 2 - 119.5) if alone else 0
    glint = "" if static else (
        f'<g clip-path="url(#upperBevel)"><path class="rim-glint" d="M50 96h9l-17 56h-9Z" '
        f'fill="{P("champ_hi")}"/></g>'
    )
    return f"""<g text-anchor="middle" transform="translate({offset:g} 0)">
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "—")}</title>
  <rect x="22.5" y="58.5" width="194" height="235" rx="4" fill="url(#medalLight)" stroke="{P("champ_lo")}"/>
  <text x="119.5" y="84" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{P("champagne")}">{category(badge)}</text>
  <path d="m104 185-6 36 12-6 7 9 6-34m5-5 13 35-12-5-6 9-8-34" fill="{P("champ_lo")}" stroke="#a39175" stroke-linejoin="round"/>
  <circle cx="119.5" cy="153" r="54" fill="{P("well")}" stroke="{P("champ_lo")}"/>
  <circle cx="119.5" cy="151" r="54" fill="url(#struckRim)" stroke="{P("champagne")}"/>
  <circle cx="119.5" cy="151" r="51" fill="none" stroke="{P("champ_lo")}" stroke-width="3" stroke-dasharray="1 3"/>
  {glint}
  <circle cx="119.5" cy="151" r="46" fill="{P("well")}" stroke="{P("champ_hi")}" stroke-width="1.5"/>
  {icon_svg(badge, 119.5, 151, 64, icons)}
  {title_svg(badge, 119.5, 247, featured=True)}
  <text x="119.5" y="277" font-family="{MONO}" font-size="11" fill="{P("champagne")}">{escape(date_earned(badge) or "—")}</text>
</g>"""


def ledger_entry(badge: dict, index: int, icons: dict[str, str]) -> str:
    row, col = divmod(index, COLS)
    x, y = 262 + col * CELL_W, 72 + row * ROW_H
    return f"""<g>
  <title>{escape(badge_name(badge))} · {escape(date_earned(badge) or "—")}</title>
  <path d="m{x} {y} 22 12.5v25L{x} {y + 50}l-22-12.5v-25Z" fill="{P("surface")}" stroke="{P("rule_hi")}"/>
  {icon_svg(badge, x, y + 25, 42, icons)}
  <text x="{x + 30}" y="{y + 3}" font-family="{MONO}" font-size="9" letter-spacing="1" fill="{P("muted")}">{category(badge)}</text>
  {title_svg(badge, x + 30, y + 28)}
  <text x="{x + 30}" y="{y + 53}" font-family="{MONO}" font-size="11" fill="{P("muted")}">{escape(date_earned(badge) or "—")}</text>
</g>"""


def build_svg(data: dict, cached_icons: dict[str, str] | None = None, static: bool = False) -> str:
    username = str(data.get("username") or "soumya-chk101")
    records = data.get("badges")
    badges = sort_badges(records or [])
    count = len(badges)
    earned = str(count) if records is not None else "—"
    rows = (max(0, count - 1) + COLS - 1) // COLS
    height = 92 + max(3, rows) * ROW_H if count else 204
    parts = [
        open_svg(W, height, f"LeetCode Medals and Milestones: @{username}", extra_defs=MEDAL_LIGHT,
                 extra_css=RIM_MOTION if badges and not static else ""),
        f'<rect x=".5" y=".5" width="{W - 1}" height="{height - 1}" rx="6" '
        f'fill="{P("chassis")}" stroke="{P("rule_hi")}"/>',
        f'<text x="22" y="31" font-family="{SANS}" font-size="21" font-weight="650" '
        f'fill="{P("ink")}">LeetCode medals and milestones</text>',
        f'<text x="838" y="29" text-anchor="end" font-family="{MONO}" font-size="10.5" '
        f'letter-spacing=".6" fill="{P("muted")}">{earned} EARNED  /  @{escape(username.upper())}</text>',
        f'<path d="M22 46.5h816" stroke="{P("rule_hi")}"/>',
    ]
    if badges:
        featured = max(badges, key=milestone_days)
        badges.remove(featured)
        icons = cached_icons or {}
        description = ", ".join(f"{badge_name(b)} {date_earned(b)}".strip() for b in [featured, *badges])
        parts.append(f"<desc>{escape(description)}</desc>")
        parts.append(featured_medal(featured, icons, alone=not badges, static=static))
        for row in range(1, rows):
            width = min(COLS, len(badges) - row * COLS) * CELL_W
            parts.append(f'<path d="M232 {56.5 + row * ROW_H}h{width}" stroke="{P("rule")}"/>')
        for col in range(1, min(COLS, len(badges))):
            occupied_rows = (len(badges) - col + COLS - 1) // COLS
            parts.append(
                f'<path d="M{231 + col * CELL_W} 61.5v{occupied_rows * ROW_H - 10}" stroke="{P("rule")}"/>'
            )
        parts.extend(ledger_entry(badge, i, icons) for i, badge in enumerate(badges))
    else:
        message = "NO BADGES RECORDED YET" if records is not None else "BADGE DATA UNAVAILABLE"
        parts.append(
            f'<text x="{W / 2}" y="{height / 2}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="11" fill="{P("muted")}">{message}</text>'
        )
    parts.extend([
        f'<path d="M22 {height - 27.5}h816" stroke="{P("rule")}"/>',
        f'<g font-family="{MONO}" font-size="9" fill="{P("muted")}">',
        f'<text x="22" y="{height - 11}">LEETCODE.COM/U/{escape(username.upper())}</text>',
        f'<text x="838" y="{height - 11}" text-anchor="end">ANNUAL  /  CHALLENGE  /  QUEST LEDGER</text>',
        "</g>",
        close_svg(),
    ])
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
