"""Render data/leetcode.json as a Titanium & Mineral telemetry instrument (leetcode-card.svg).

All numerals render cleanly separated and visible at rest (zero opacity:0 traps).

    python scripts/render_leetcode_svg.py
    STATIC=1 python scripts/render_leetcode_svg.py
"""

import json
import math
import os
import re
from html import escape

from theme import P, MONO, SANS, open_svg, close_svg, chassis_rect, plate_header

LC = {"Easy": P("steel"), "Medium": P("bronze"), "Hard": P("garnet")}
W, H = 860, 214
CX, CY, R = 114.0, 124.0, 56.0
STROKE = 9.5
GAP_DEG = 7.0


def pick_badge_label(d: dict) -> str:
    best_days = 0
    for b in d.get("badges", []):
        m = re.search(r"(\d+)\s+Days\s+Badge", b.get("displayName", ""))
        if m:
            best_days = max(best_days, int(m.group(1)))
    if best_days:
        return f"{best_days} Days Badge"
    contest_badge = (d.get("contest") or {}).get("badge") or ""
    if contest_badge:
        return contest_badge
    badges = d.get("badges") or []
    if badges:
        return badges[0].get("displayName", "LeetCode")[:18]
    return "Active Coder"


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)

    with open(os.path.join(root_dir, "data", "leetcode.json"), encoding="utf-8") as f:
        d = json.load(f)

    solved, totals = d["solved"], d["totals"]
    ranking = d.get("ranking", 0)
    cal = d.get("calendar", {})
    streak = cal.get("max_streak", 0)
    active_days = cal.get("active_days", 0)
    username = d.get("username", "soumya-chk101")

    circ = 2 * math.pi * R
    parts = [open_svg(W, H, f"LeetCode Stats: {solved['All']} solved ({solved['Hard']} Hard)")]
    parts.append(chassis_rect(W, H, rx=6))
    parts.append(plate_header(W, "LEETCODE TELEMETRY", f"leetcode.com/u/{username}", accent=P("steel_hi")))

    # Left: Calibrated Donut dial inside subtle inner bezel ring
    parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R - 9:.1f}" fill="none" stroke="{P("rule")}" stroke-width="0.8"/>')
    parts.append(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{P("track")}" stroke-width="{STROKE}"/>')
    start_deg = -90.0
    order = ["Easy", "Medium", "Hard"]
    total_solved = max(solved["All"], 1)
    for i, name in enumerate(order):
        frac = solved[name] / total_solved
        sweep_deg = max(frac * 360.0 - GAP_DEG, 2.0)
        seg = circ * sweep_deg / 360.0
        rot = start_deg + GAP_DEG / 2.0
        arc = (
            f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{LC[name]}" '
            f'stroke-width="{STROKE}" stroke-linecap="butt" '
            f'stroke-dasharray="{seg:.1f} {circ - seg:.1f}" '
            f'transform="rotate({rot:.1f} {CX} {CY})"'
        )
        if static:
            parts.append(arc + "/>")
        else:
            parts.append(
                arc + f' stroke-dashoffset="{seg:.1f}">'
                f'<animate attributeName="stroke-dashoffset" from="{seg:.1f}" to="0" '
                f'begin="{0.1 + i * 0.2:.2f}s" dur="0.65s" fill="freeze"/></circle>'
            )
        start_deg += frac * 360.0

    parts.append(
        f'<g text-anchor="middle">'
        f'<text x="{CX}" y="{CY + 4}" font-family="{MONO}" font-size="28" font-weight="700" fill="{P("ink")}">{solved["All"]}</text>'
        f'<text x="{CX}" y="{CY + 23}" font-family="{MONO}" font-size="10" letter-spacing="0.8" fill="{P("muted")}">SOLVED</text>'
        f'</g>'
    )

    # Middle: 3 calibrated horizontal meters with collision-free numerator/denominator spacing
    bx = 216.0
    bar_x = bx + 78.0
    bar_w = 184.0
    num_x = bar_x + bar_w + 48.0   # end-anchored (526)
    den_x = num_x + 7.0            # start-anchored (533 -> up to ~585)
    y = 82.0
    for name in order:
        s_val = solved[name]
        t_val = max(totals[name], 1)
        frac = s_val / t_val
        parts.append(
            f'<rect x="{bx}" y="{y - 8}" width="7" height="7" rx="1.5" fill="{LC[name]}"/>'
            f'<text x="{bx + 15}" y="{y}" font-family="{SANS}" font-size="12.5" font-weight="600" fill="{P("ink")}">{name}</text>'
            f'<rect x="{bar_x}" y="{y - 8}" width="{bar_w}" height="6" rx="2" fill="{P("track")}"/>'
            f'<rect x="{bar_x}" y="{y - 8}" width="{max(bar_w * frac, 8):.1f}" height="6" rx="2" fill="{LC[name]}"/>'
            f'<text x="{num_x}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" fill="{P("ink")}">{s_val}</text>'
            f'<text x="{den_x}" y="{y}" text-anchor="start" font-family="{MONO}" font-size="11.5" fill="{P("muted")}">/ {t_val}</text>'
        )
        y += 42

    # Right: Streak & Rank bay cleanly separated at x=614
    rx = 636.0
    parts.append(f'<line x1="{rx - 22}" y1="52" x2="{rx - 22}" y2="{H - 22}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{rx}" y="94" font-family="{MONO}" font-size="34" font-weight="700" fill="{P("champ_hi")}">{streak}</text>'
        f'<text x="{rx}" y="114" font-family="{MONO}" font-size="10.5" letter-spacing="0.5" fill="{P("muted")}">DAY MAX STREAK</text>'
    )
    badge_label = pick_badge_label(d)
    bw = round(len(badge_label) * 7.2 + 22)
    parts.append(
        f'<rect x="{rx}" y="130" width="{bw}" height="24" rx="3" fill="{P("champ_bg")}" stroke="{P("champ_lo")}" stroke-width="1"/>'
        f'<text x="{rx + bw / 2:.1f}" y="146" text-anchor="middle" font-family="{MONO}" font-size="11" '
        f'font-weight="600" fill="{P("champ_hi")}">{escape(badge_label)}</text>'
        f'<text x="{rx}" y="180" font-family="{MONO}" font-size="11" fill="{P("muted")}">'
        f'Rank #{ranking:,}  ·  {active_days} active days</text>'
    )

    parts.append(close_svg())
    with open(os.path.join(root_dir, "leetcode-card.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote leetcode-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
