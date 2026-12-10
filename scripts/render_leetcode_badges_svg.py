#!/usr/bin/env python3
"""Render the featured LeetCode medal and the earned-badge ledger.

[INPUT]: data/leetcode.json supplies the earned badges, dates and icon paths.
[OUTPUT]: main writes leetcode-badges.svg. build_svg returns a standalone SVG.
[POS]: The profile refresh runs this renderer after fetch_leetcode.py.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from __future__ import annotations

import base64
import json
import re
import urllib.request
from html import escape
from http.client import HTTPException
from pathlib import Path
from urllib.parse import urljoin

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
)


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
            raw = response.read()
    except (OSError, ValueError, HTTPException):
        return None
    if raw.startswith(b"\x89PNG\r\n\x1a\n"):
        return "data:image/png;base64," + base64.b64encode(raw).decode("ascii")
    return None


def icon_svg(badge: dict, cx: float, cy: int, size: int, icons: dict[str, str]) -> str:
    date = date_earned(badge)
    uri = fetch_icon_uri(str(badge.get("icon") or ""), date, icons)
    if uri:
        return (
            f'<image data-date="{escape(date)}" x="{cx - size / 2:g}" y="{cy - size / 2:g}" '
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
    size, width = (19, 174) if featured else (13, 137)
    fit = f' textLength="{width}" lengthAdjust="spacingAndGlyphs"' if len(title) * size * 0.55 > width else ""
    color = P("champ_hi" if featured else "ink")
    weight = 650 if featured else 600
    return (
        f'<text x="{x:g}" y="{y}" font-family="{SANS}" font-size="{size}" '
        f'font-weight="{weight}" fill="{color}"{fit}>{escape(title)}</text>'
    )


def featured_medal(badge: dict, icons: dict[str, str], alone: bool) -> str:
    offset = (W / 2 - 119.5) if alone else 0
    return f"""<g text-anchor="middle" transform="translate({offset:g} 0)">
  <title>{escape(badge_name(badge))}</title>
  <rect x="22.5" y="58.5" width="194" height="235" rx="4" fill="url(#medalLight)" stroke="{P("champ_lo")}"/>
  <text x="119.5" y="84" font-family="{MONO}" font-size="10" letter-spacing="1.5" fill="{P("champagne")}">{category(badge)}</text>
  <path d="m108 184-6 31 10-5 6 8 5-29m4-6 10 30-11-4-5 8-7-28" fill="{P("champ_lo")}" stroke="#a39175" stroke-linejoin="round"/>
  <path d="m119.5 100 37 21.5v43l-37 21.5-37-21.5v-43Z" fill="#15171a" stroke="{P("champagne")}" stroke-width="1.5"/>
  <path d="m119.5 106 32 18.5v36l-32 18.5-32-18.5v-36Z" fill="none" stroke="{P("champ_lo")}"/>
  {icon_svg(badge, 119.5, 143, 62, icons)}
  {title_svg(badge, 119.5, 249, featured=True)}
  <text x="119.5" y="272" font-family="{MONO}" font-size="11" fill="#c4b9a8">{escape(date_earned(badge))}</text>
</g>"""


def ledger_entry(badge: dict, index: int, icons: dict[str, str]) -> str:
    row, col = divmod(index, COLS)
    x, y = 262 + col * CELL_W, 72 + row * ROW_H
    return f"""<g>
  <title>{escape(badge_name(badge))}</title>
  <path d="m{x} {y} 22 12.5v25L{x} {y + 50}l-22-12.5v-25Z" fill="{P("surface")}" stroke="{P("rule_hi")}"/>
  {icon_svg(badge, x, y + 25, 42, icons)}
  <text x="{x + 30}" y="{y + 11}" font-family="{MONO}" font-size="9" letter-spacing="1" fill="{P("muted")}">{category(badge)}</text>
  {title_svg(badge, x + 30, y + 30)}
  <text x="{x + 30}" y="{y + 47}" font-family="{MONO}" font-size="10" fill="{P("muted")}">{escape(date_earned(badge))}</text>
</g>"""


def build_svg(data: dict, cached_icons: dict[str, str] | None = None) -> str:
    username = str(data.get("username") or "soumya-chk101")
    records = data.get("badges")
    badges = sort_badges(records or [])
    count = len(badges)
    earned = str(count) if records is not None else "—"
    rows = (max(0, count - 1) + COLS - 1) // COLS
    height = 92 + max(3, rows) * ROW_H if count else 204
    parts = [
        open_svg(W, height, f"LeetCode Medals and Milestones: @{username}", extra_defs=MEDAL_LIGHT),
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
        parts.append(featured_medal(featured, icons, alone=not badges))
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
    OUT_PATH.write_text(build_svg(load_data()), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
