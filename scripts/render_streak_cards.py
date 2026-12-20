"""Draw the LeetCode streak on a calendar and GitHub activity in daily blue bars.

[INPUT]: bengal_print sets the chart palette. Two local snapshots supply streaks, solve totals and recent dated contributions.
[OUTPUT]: render_card writes one 860px SVG. STATIC=1 omits the single chart accent.
[POS]: The profile workflow runs both renders after refreshing the snapshots.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import datetime as dt
import json
import os
from html import escape
from pathlib import Path

from bengal_print import (
    BLUE,
    GOLD,
    INK,
    MUTED,
    RULE,
    chart_sheet,
    heading,
)
from theme import MONO, SANS, close_svg, open_svg

W, H = 860, 214
ROOT = Path(__file__).resolve().parents[1]
MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .reflect { animation: sweep 1.25s .12s cubic-bezier(.3,.7,.3,1); }
  @keyframes sweep { to { transform: translateX(902px); } }
}
"""


def _metric(metric: tuple, x: int, tone: str, width: int) -> str:
    value, label, note = (str(item) for item in metric)
    size = min(46, width / max(1, len(value) * .62))
    return f"""<g transform="translate({x} 0)">
  <text y="95" font-size="17" fill="{MUTED}">{escape(label)}</text>
  <text x="-2" y="148" fill="{tone}" font-family="{SANS}" font-size="{size:.1f}" font-weight="650" letter-spacing="-1.5">{escape(value)}</text>
  <text y="181" font-size="15" fill="{MUTED}">{escape(note)}</text>
</g>"""


def _calendar_digits(value: str, label: str) -> str:
    width = min(69, 237 / len(value) - 6)
    start = 157 - ((width + 6) * len(value) - 6) / 2
    size = min(54, width * .96)
    parts = [
        f'<text x="157" y="89" font-size="16" text-anchor="middle" fill="{MUTED}">{escape(label)}</text>',
        '<g text-anchor="middle" font-weight="620">',
    ]
    for i, digit in enumerate(value):
        x = start + i * (width + 6)
        parts.append(f"""<g transform="translate({x:g} 102)">
  <rect y="3" width="{width:g}" height="88" rx="10" fill="#bdcfea"/>
  <rect width="{width:g}" height="88" rx="10" fill="white" stroke="#afcaef"/>
  <path d="M0 14V10Q0 0 10 0H{width-10:g}Q{width:g} 0 {width:g} 10V14Z" fill="url(#sky-blue)"/>
  <path d="M11 1v7M{width-11:g} 1v7" stroke="white" stroke-linecap="round" stroke-width="3"/>
  <text x="{width/2:g}" y="{51+size*.34:g}" font-family="{SANS}" font-size="{size:g}" fill="{INK}">{escape(digit)}</text>
</g>""")
    parts.append("</g>")
    return "\n".join(parts)


def _chart(days: list[dict], annual_peak: str) -> str:
    """Plot one column per calendar day, keeping missing records separate from zero."""
    counts = {dt.date.fromisoformat(item["date"]): item.get("count") for item in days}
    if not counts:
        return f"""<g text-anchor="middle" font-size="16" fill="{MUTED}">
  <text x="668" y="121">Daily activity unavailable</text>
  <text x="668" y="150">12-month peak · {escape(annual_peak)}</text>
</g>"""
    end = max(counts)
    start = max(min(counts), end - dt.timedelta(days=27))
    dates = [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]
    peak = max((counts[day] for day in dates if counts.get(day) is not None), default=None)
    peak_label = f"{peak:,}" if peak is not None else "N/A"
    bars = []
    for i, day in enumerate(dates):
        x = 506 + (28 - len(dates) + i) * 12
        count = counts.get(day)
        if not count:
            path = "M0 0h8" if count == 0 else "M2 0l4-5"
            label = "0 contributions" if count == 0 else "no data"
            bars.append(f'<path transform="translate({x} 165)" d="{path}" stroke="{MUTED}">'
                        f'<title>{day.isoformat()}: {label}</title></path>')
            continue
        height = 64 * count / peak
        bars.append(f"""<g transform="translate({x} 165)">
  <title>{day.isoformat()}: {count:,} contributions</title>
  <rect y="{-height:.2f}" width="8" height="{height:.2f}" rx="3" fill="{"#103a9c" if count == peak else "url(#sky-blue)"}"/>
</g>""")
    span = f"{start:%b %d} – {end:%b %d}" if start != end else f"{end:%b %d}"
    return f"""<g>
  <text x="506" y="89" font-size="16">Daily contributions</text>
  <text x="839" y="89" text-anchor="end" font-size="13" font-family="{MONO}" fill="{MUTED}">{span}</text>
  <path d="M506 100H839M506 132H839" stroke="{RULE}" stroke-dasharray="2 5"/>
  <path d="M505 166H839" stroke="{RULE}"/>
  {"".join(bars)}
  <text x="506" y="191" font-size="15" fill="{MUTED}">Period peak <tspan fill="{BLUE}">{peak_label}</tspan></text>
  <text x="839" y="191" text-anchor="end" font-size="15" fill="{MUTED}">12-month peak <tspan fill="{INK}">{escape(annual_peak)}</tspan></text>
</g>"""


def render_card(
    out_path: Path,
    hdr_left: str,
    hdr_right: str,
    left: tuple,
    center: tuple,
    right: tuple,
    static: bool,
    days: list[dict] | None = None,
) -> None:
    calendar = hdr_left.upper().startswith("LEETCODE")
    title = f"{hdr_left}: {center[1]}, {center[0]}"
    summary = ". ".join(f"{label}: {value}, {note}" if note else f"{label}: {value}" for value, label, note in (left, center, right))
    parts = [
        open_svg(W, H, title, extra_css="" if static else MOTION),
        f'<desc>{escape(summary)}</desc>',
        chart_sheet(H),
        f'<g font-family="{SANS}" fill="{INK}">',
        heading(hdr_left, hdr_right),
    ]
    if calendar:
        parts.extend([
            _calendar_digits(*center[:2]),
            f'<path d="M312 84v102M563 84v102" stroke="{RULE}"/>',
            _metric(left, 352, INK, 195),
            _metric(right, 603, INK, 221),
        ])
    else:
        parts.extend([
            _metric(center, 28, BLUE, 179),
            f'<path d="M224 84v102M466 84v102" stroke="{RULE}"/>',
            _metric(left, 251, INK, 199),
            _chart(days or [], right[0]),
        ])
    if not static:
        start, end, y = 300, 660, 33.5
        parts.append(f"""<clipPath id="limit"><rect x="{start}" y="{y-2}" width="{end-start}" height="4"/></clipPath>
<g clip-path="url(#limit)">
  <path class="reflect" d="M{start-54} {y}h45" stroke="{GOLD}" stroke-width="2"/>
</g>""")
    parts.extend(["</g>", close_svg()])
    Path(out_path).write_text("\n".join(parts), encoding="utf-8")
    print(f"wrote {Path(out_path).name} ({W}x{H})")


def _count(data: dict, key: str, *, grouped: bool = False) -> str:
    value = data.get(key)
    if value is None:
        return "N/A"
    return f"{value:,}" if grouped else str(value)


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    contrib_path = ROOT / "data" / "contributions.json"
    if contrib_path.exists():
        gh = json.loads(contrib_path.read_text(encoding="utf-8"))
        best_count = _count(gh.get("best_day") or {}, "count", grouped=True)
        longest = _count(gh, "longest_streak")
        render_card(
            ROOT / "streak-card.svg",
            "GitHub activity",
            f"@{gh.get('username', 'soumyachk101')}",
            (_count(gh, "total", grouped=True), "Contributions", "Last 12 months"),
            (_count(gh, "current_streak"), "Current streak in days", f"Best streak · {longest} days"),
            (best_count, "Best day", "Last 12 months"),
            static,
            days=gh.get("days"),
        )

    lc = json.loads((ROOT / "data" / "leetcode.json").read_text(encoding="utf-8"))
    calendar = lc.get("calendar") or {}
    solved = lc.get("solved") or {}
    render_card(
        ROOT / "leetcode-streak.svg",
        "LeetCode activity",
        f"@{lc.get('username', 'soumya-chk101')}",
        (_count(calendar, "active_days"), "Active days", "Days with submissions"),
        (_count(calendar, "max_streak"), "Longest streak in days", ""),
        (_count(solved, "All"), "Problems solved", f"{_count(solved, 'Medium')} medium · {_count(solved, 'Hard')} hard"),
        static,
    )


if __name__ == "__main__":
    main()
