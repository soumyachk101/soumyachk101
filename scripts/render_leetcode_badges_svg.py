#!/usr/bin/env python3
"""Render LeetCode Medals & Milestones specimen grid from data/leetcode.json."""
from __future__ import annotations

import base64
import json
import re
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

from theme import (
    MONO,
    P,
    SANS,
    chassis_rect,
    close_svg,
    corner_ticks,
    open_svg,
    plate_header,
)

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "leetcode.json"
OUT_PATH = ROOT / "leetcode-badges.svg"

W = 860


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def short_title(badge: dict) -> str:
    dn = str(badge.get("displayName", badge.get("name", "Badge"))).strip()
    dn = dn.replace(" Badge 2026", " 2026").replace(" Badge 2025", " 2025")
    dn = dn.replace(" LeetCoding Challenge", " Challenge")
    if dn.endswith(" Badge"):
        dn = dn[:-6]
    return dn[:22]


def category_tag(badge: dict) -> tuple[str, str]:
    name = str(badge.get("name", "")).lower()
    if "annual" in name:
        return ("ANNUAL", P("champagne"))
    if "quest" in name:
        return ("QUEST", P("steel_hi"))
    return ("DAILY", P("muted"))


def load_cached_icons() -> dict[str, str]:
    """Read cached base64 PNG URIs from existing leetcode-badges.svg keyed by creationDate."""
    cache: dict[str, str] = {}
    if not OUT_PATH.exists():
        return cache
    svg = OUT_PATH.read_text(encoding="utf-8", errors="ignore")

    for m in re.finditer(
        r'<image[^>]*data-date="([^"]+)"[^>]*href="(data:image/[^"]+)"',
        svg,
    ):
        cache[m.group(1)] = m.group(2)
    if cache:
        return cache

    tokens = re.findall(r"(<image[^>]+>|<text[^>]*>[^<]+</text>)", svg)
    cur_uri: str | None = None
    for tok in tokens:
        if tok.startswith("<image"):
            hm = re.search(r'href="(data:image/[^"]+)"', tok)
            cur_uri = hm.group(1) if hm else None
        elif cur_uri is not None:
            txt = re.sub(r"<[^>]+>", "", tok).strip()
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", txt):
                cache[txt] = cur_uri
                cur_uri = None
    return cache


def fetch_icon_uri(icon_path: str, date_key: str, cache: dict[str, str]) -> str | None:
    if date_key in cache:
        return cache[date_key]
    if not icon_path:
        return None
    url = (
        icon_path
        if icon_path.startswith("http")
        else f"https://leetcode.com{icon_path}"
    )
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Mozilla/5.0 (compatible; ProfileTelemetry/1.0)"},
        )
        with urllib.request.urlopen(req, timeout=8) as resp:
            raw = resp.read()
        if raw[:4] == b"\x89PNG":
            b64 = base64.b64encode(raw).decode("ascii")
            return f"data:image/png;base64,{b64}"
    except Exception:
        return None
    return None


def sort_badges(badges: list[dict]) -> list[dict]:
    def key(b: dict) -> tuple[int, str]:
        name = str(b.get("name", "")).lower()
        prio = 0 if "annual" in name else (1 if "quest" in name else 2)
        return (prio, "".join(chr(255 - ord(c)) for c in str(b.get("creationDate", ""))))

    return sorted(badges, key=key)


def build_svg(data: dict, cached_icons: dict[str, str]) -> str:
    username = str(data.get("username", "soumya-chk101"))
    raw_badges = data.get("badges", [])
    badges = sort_badges(raw_badges)

    cols = 5
    rows = max(1, (len(badges) + cols - 1) // cols)
    gx, gy = 22.0, 48.0
    gap = 12.0
    tw = (W - 2 * gx - (cols - 1) * gap) / cols
    th = 116.0
    footer_h = 40.0
    H = int(round(gy + rows * th + (rows - 1) * gap + footer_h))

    parts: list[str] = [
        open_svg(W, H, title=f"LeetCode Medals and Milestones: @{username}"),
        chassis_rect(W, H, rx=6),
        plate_header(
            W,
            "LEETCODE MEDALS // MILESTONES",
            f"{len(badges)} EARNED  //  @{username.upper()}",
            accent=P("champagne"),
        ),
        corner_ticks(W, H),
    ]

    if not badges:
        parts.append(
            f'<text x="{W / 2}" y="{H / 2}" text-anchor="middle" font-family="{MONO}" '
            f'font-size="11" fill="{P("muted")}">NO BADGES RECORDED YET</text>'
        )
    else:
        for idx, badge in enumerate(badges):
            r = idx // cols
            c = idx % cols
            tx = gx + c * (tw + gap)
            ty = gy + r * (th + gap)
            cat_label, cat_color = category_tag(badge)
            title = short_title(badge)
            cdate = str(badge.get("creationDate", ""))
            is_annual = cat_label == "ANNUAL"
            tile_stroke = P("champ_lo") if is_annual else P("rule")

            parts.append(
                f'<rect x="{tx:.1f}" y="{ty:.1f}" width="{tw:.1f}" height="{th:.1f}" '
                f'rx="5" fill="{P("surface")}" stroke="{tile_stroke}" stroke-width="1"/>'
            )
            parts.append(
                f'<text x="{tx + 10:.1f}" y="{ty + 17:.1f}" font-family="{MONO}" '
                f'font-size="8" font-weight="600" letter-spacing="0.8" fill="{cat_color}">{cat_label}</text>'
            )
            parts.append(
                f'<text x="{tx + tw - 10:.1f}" y="{ty + 17:.1f}" text-anchor="end" '
                f'font-family="{MONO}" font-size="8" fill="{P("subtle")}">{escape(cdate)}</text>'
            )

            cx = tx + tw / 2
            cy = ty + 55.0
            ring_col = P("champ_lo") if is_annual else P("rule_hi")
            parts.append(
                f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="28" fill="{P("well")}" '
                f'stroke="{ring_col}" stroke-width="1"/>'
            )

            uri = fetch_icon_uri(str(badge.get("icon", "")), cdate, cached_icons)
            if uri:
                parts.append(
                    f'<image data-date="{escape(cdate)}" x="{cx - 22:.1f}" y="{cy - 22:.1f}" '
                    f'width="44" height="44" href="{uri}" preserveAspectRatio="xMidYMid meet"/>'
                )
            else:
                monogram = "".join(ch for ch in title.upper() if ch.isalnum())[:3] or "LC"
                parts.append(
                    f'<text x="{cx:.1f}" y="{cy + 4:.1f}" text-anchor="middle" '
                    f'font-family="{MONO}" font-size="13" font-weight="700" '
                    f'fill="{cat_color}">{escape(monogram)}</text>'
                )

            parts.append(
                f'<text x="{cx:.1f}" y="{ty + 101:.1f}" text-anchor="middle" '
                f'font-family="{SANS}" font-size="10.5" font-weight="600" '
                f'fill="{P("ink")}">{escape(title)}</text>'
            )

    sep_y = H - 30
    parts.append(
        f'<line x1="22" y1="{sep_y}" x2="{W - 22}" y2="{sep_y}" stroke="{P("rule")}" stroke-width="1"/>'
    )
    parts.append(
        f'<text x="22" y="{H - 12}" font-family="{MONO}" font-size="9" '
        f'fill="{P("subtle")}">LEETCODE.COM/U/{escape(username).upper()}</text>'
    )
    parts.append(
        f'<text x="{W - 22}" y="{H - 12}" text-anchor="end" font-family="{MONO}" '
        f'font-size="9" fill="{P("subtle")}">ANNUAL // CHALLENGE // QUEST LEDGER</text>'
    )

    parts.append(close_svg())
    return "\n".join(parts)


def main() -> None:
    cached_icons = load_cached_icons()
    data = load_data()
    OUT_PATH.write_text(build_svg(data, cached_icons), encoding="utf-8")
    print(f"Wrote {OUT_PATH} (cached={len(cached_icons)} icons)")


if __name__ == "__main__":
    main()
