"""Render Titanium & Nordic-Pine / Champagne streak instrumentation cards.

Writes:
  - streak-card.svg      (GitHub Shipping Velocity: Nordic Pine dial)
  - leetcode-streak.svg  (LeetCode Cadence: Warm Champagne dial)

    python scripts/render_streak_cards.py
    STATIC=1 python scripts/render_streak_cards.py
"""

import json
import math
import os
from html import escape

from theme import P, MONO, open_svg, close_svg, chassis_rect, plate_header

W = 860
H = 188
R = 40.0


def render_card(
    out_path: str,
    hdr_left: str,
    hdr_right: str,
    left: tuple,
    center: tuple,
    right: tuple,
    accent: str,
    accent_hi: str,
    static: bool,
) -> None:
    parts = [open_svg(W, H, f"{hdr_left}: {center[0]} {center[1]}")]
    parts.append(chassis_rect(W, H, rx=6))
    parts.append(plate_header(W, hdr_left, hdr_right, accent=accent))

    for cx, (val, lbl, sub) in ((144.0, left), (W - 144.0, right)):
        parts.append(
            f'<g text-anchor="middle">'
            f'<text x="{cx}" y="102" font-family="{MONO}" font-size="30" font-weight="700" fill="{P("ink")}">{escape(val)}</text>'
            f'<text x="{cx}" y="126" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="{P("muted")}">{escape(lbl.upper())}</text>'
            f'<text x="{cx}" y="145" font-family="{MONO}" font-size="10.5" fill="{P("subtle")}">{sub}</text>'
            f'</g>'
        )

    for x in (290, W - 290):
        parts.append(f'<line x1="{x}" y1="50" x2="{x}" y2="{H - 18}" stroke="{P("rule")}" stroke-width="1"/>')

    # Center precision calibrated dial ring + cardinal hairlines
    cx, cy = W / 2, 98.0
    circumference = 2 * math.pi * R
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R + 6:.1f}" fill="none" stroke="{P("rule")}" stroke-width="0.8"/>')
    for deg in (0, 90, 180, 270):
        rad = math.radians(deg)
        x1, y1 = cx + (R + 4) * math.cos(rad), cy + (R + 4) * math.sin(rad)
        x2, y2 = cx + (R + 9) * math.cos(rad), cy + (R + 9) * math.sin(rad)
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{P("rule_hi")}" stroke-width="1"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{P("track")}" stroke-width="3.5"/>')

    ring = (
        f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{accent}" '
        f'stroke-width="3.5" stroke-linecap="butt" transform="rotate(-90 {cx} {cy})"'
    )
    if static:
        parts.append(ring + "/>")
    else:
        parts.append(
            ring + f' stroke-dasharray="{circumference:.1f}" stroke-dashoffset="0">'
            f'<animate attributeName="stroke-dashoffset" from="{circumference:.1f}" to="0" '
            f'begin="0.1s" dur="0.9s" fill="freeze"/></circle>'
        )

    val, lbl, sub = center
    parts.append(
        f'<g text-anchor="middle">'
        f'<text x="{cx}" y="{cy + 10}" font-family="{MONO}" font-size="30" font-weight="700" fill="{accent_hi}">{escape(val)}</text>'
        f'<text x="{cx}" y="{cy + R + 21}" font-family="{MONO}" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="{P("muted")}">{escape(lbl.upper())}</text>'
        f'<text x="{cx}" y="{cy + R + 38}" font-family="{MONO}" font-size="10.5" fill="{P("subtle")}">{sub}</text>'
        f'</g>'
    )

    parts.append(close_svg())
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote {os.path.basename(out_path)} ({W}x{H})")


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)

    contrib_path = os.path.join(root_dir, "data", "contributions.json")
    if os.path.exists(contrib_path):
        with open(contrib_path, encoding="utf-8") as f:
            gh = json.load(f)
        render_card(
            os.path.join(root_dir, "streak-card.svg"),
            "GITHUB SHIPPING VELOCITY",
            f"@{gh.get('username', 'soumyachk101')}",
            (f"{gh['total']:,}", "total contributions", "last 12 months"),
            (str(gh["current_streak"]), "day current streak", "daily active shipping"),
            (str(gh["longest_streak"]), "day longest streak", f"best day {gh['best_day']['count']} commits"),
            P("sage"),
            P("sage_hi"),
            static,
        )

    with open(os.path.join(root_dir, "data", "leetcode.json"), encoding="utf-8") as f:
        lc = json.load(f)

    active_days = lc["calendar"]["active_days"]
    max_streak = lc["calendar"]["max_streak"]
    solved_all = lc["solved"]["All"]
    hard_solved = lc["solved"]["Hard"]
    med_solved = lc["solved"]["Medium"]

    render_card(
        os.path.join(root_dir, "leetcode-streak.svg"),
        "LEETCODE CADENCE",
        f"leetcode.com/u/{lc.get('username', 'soumya-chk101')}",
        (str(active_days), "total active days", "on leetcode"),
        (str(max_streak), "day max streak", "consistent problem solving"),
        (str(solved_all), "problems solved", f"{hard_solved} hard · {med_solved} med"),
        P("champagne"),
        P("champ_hi"),
        static,
    )


if __name__ == "__main__":
    main()
