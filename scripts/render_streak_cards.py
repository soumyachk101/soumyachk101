"""Draw the LeetCode streak on backlit split flaps and GitHub activity as beveled daily columns.

[INPUT]: The two local snapshots supply streaks, solve totals and recent dated contributions.
[OUTPUT]: render_card writes one 860px SVG. STATIC=1 omits the reflection.
[POS]: The profile workflow runs both renders after refreshing the snapshots.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import datetime as dt
import json
import os
from html import escape
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

W, H = 860, 214
ROOT = Path(__file__).resolve().parents[1]
FLAP = f"""
<linearGradient id="hinge" x2="0" y2="1">
  <stop stop-color="{P("champagne")}"/><stop offset=".45" stop-color="#815e3e"/>
  <stop offset=".74" stop-color="#e3c08b"/><stop offset="1" stop-color="#694725"/>
</linearGradient>
<linearGradient id="glass" x2=".65" y2="1">
  <stop stop-color="#edf7ff" stop-opacity=".19"/><stop offset=".4" stop-color="#d2deec" stop-opacity=".06"/>
  <stop offset=".41" stop-color="#939cc5" stop-opacity="0"/>
</linearGradient>
<linearGradient id="flap" x2="0" y2="1">
  <stop stop-color="#394350"/><stop offset=".49" stop-color="#1c252f"/>
  <stop offset=".51" stop-color="#313b46"/><stop offset="1" stop-color="#1c232e"/>
</linearGradient>
<linearGradient id="numeral" x2="0" y2="1">
  <stop stop-color="{P("champ_hi")}"/><stop offset="1" stop-color="#e7b872"/>
</linearGradient>
"""
COLUMN = f"""
<linearGradient id="column" x2="0" y2="1">
  <stop stop-color="#b3ffe5"/><stop offset=".1" stop-color="{P("sage_hi")}"/>
  <stop offset="1" stop-color="#327568"/>
</linearGradient>
"""
MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .reflect { animation: sweep 1.25s .12s cubic-bezier(.3,.7,.3,1); }
  @keyframes sweep { to { transform: translateX(450px); } }
}
"""


def _metric(metric: tuple, x: int, tone: str, width: int) -> str:
    value, label, note = (str(item) for item in metric)
    size = min(46, width / max(1, len(value) * .62))
    return f"""<g transform="translate({x} 0)">
  <text y="95" font-size="17" fill="{P("muted")}">{escape(label)}</text>
  <text x="-2" y="148" fill="{tone}" font-size="{size:.1f}" font-weight="650" letter-spacing="-1.5">{escape(value)}</text>
  <text y="181" font-size="15" fill="{P("muted")}">{escape(note)}</text>
</g>"""


def _split_flaps(value: str, label: str) -> str:
    width = min(75, 237 / len(value) - 6)
    start = 157 - ((width + 6) * len(value) - 6) / 2
    size = min(72, width * 1.2)
    parts = [
        f'<text x="157" y="89" font-size="16" text-anchor="middle" fill="{P("muted")}">{escape(label)}</text>',
        '<g text-anchor="middle" font-weight="700">',
    ]
    for i, digit in enumerate(value):
        x = start + i * (width + 6)
        parts.append(f"""<g transform="translate({x:g} 102)">
  <rect y="4" width="{width:g}" height="88" rx="9" fill="{P("well")}"/>
  <rect width="{width:g}" height="88" rx="9" fill="url(#flap)" stroke="#607286"/>
  <path d="M9 1H{width-9:g}" stroke="#a4b3c2" opacity=".45"/>
  <text x="{width/2:g}" y="69" font-size="{size:g}" fill="url(#numeral)">{escape(digit)}</text>
  <rect x="1" y="1" width="{width-2:g}" height="86" rx="8" fill="url(#glass)"/>
  <path d="M0 44h{width:g}" stroke="#050b0e" stroke-width="2.2"/>
  <path d="M0 46h{width:g}" stroke="#ffffff" stroke-opacity=".12"/>
  <rect x="-1" y="36" width="5" height="16" rx="2" fill="url(#hinge)"/>
  <rect x="{width-4:g}" y="36" width="5" height="16" rx="2" fill="url(#hinge)"/>
</g>""")
    parts.append("</g>")
    return "\n".join(parts)


def _chart(days: list[dict], annual_peak: str) -> str:
    """Plot one column per calendar day, keeping missing records separate from zero."""
    counts = {dt.date.fromisoformat(item["date"]): item.get("count") for item in days}
    if not counts:
        return f"""<g text-anchor="middle" font-size="16" fill="{P("muted")}">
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
            bars.append(f'<path transform="translate({x} 165)" d="{path}" stroke="{P("muted")}">'
                        f'<title>{day.isoformat()}: {label}</title></path>')
            continue
        height = 64 * count / peak
        bars.append(f"""<g transform="translate({x} 165)">
  <title>{day.isoformat()}: {count:,} contributions</title>
  <rect y="{-height:.2f}" width="7" height="{height:.2f}" fill="url(#column)"/>
  <path d="M7 0l3-2v-{height:.2f}l-3 2Z" fill="#377366"/>
  <path d="M0 {-height:.2f}l3-2h7l-3 2Z" fill="{P("champagne") if count == peak else "#c4f2e7"}"/>
</g>""")
    span = f"{start:%b %d} – {end:%b %d}" if start != end else f"{end:%b %d}"
    return f"""<g>
  <text x="506" y="84" font-size="16">Daily contributions</text>
  <text x="839" y="84" text-anchor="end" font-size="13" font-family="{MONO}" fill="{P("muted")}">{span}</text>
  <path d="M506 100H839M506 132H839" stroke="{P("rule_hi")}" stroke-dasharray="2 5"/>
  <path d="M505 166H839" stroke="{P("rule_hi")}"/>
  {"".join(bars)}
  <text x="506" y="191" font-size="15" fill="{P("muted")}">Period peak <tspan fill="{P("champagne")}">{peak_label}</tspan></text>
  <text x="839" y="191" text-anchor="end" font-size="15" fill="{P("muted")}">12-month peak <tspan fill="{P("ink")}">{escape(annual_peak)}</tspan></text>
</g>"""


def render_card(
    out_path: Path,
    hdr_left: str,
    hdr_right: str,
    left: tuple,
    center: tuple,
    right: tuple,
    accent: str,
    accent_hi: str,
    static: bool,
    days: list[dict] | None = None,
) -> None:
    calendar = hdr_left.upper().startswith("LEETCODE")
    title = f"{hdr_left}: {center[1]}, {center[0]}"
    summary = ". ".join(f"{label}: {value}, {note}" if note else f"{label}: {value}" for value, label, note in (left, center, right))
    icon = (
        '<rect x="29" y="22" width="21" height="19" rx="3"/><path d="M34 19v7m11-7v7M29 30h21M34 35h4"/>'
        if calendar else
        '<path d="M32 25v11m1-4c6 0 13 0 13-7"/><circle cx="32" cy="22" r="3"/>'
        '<circle cx="46" cy="22" r="3"/><circle cx="32" cy="39" r="3"/>'
    )
    light = f"""<radialGradient id="backlight" cx="{.18 if calendar else .8}" cy=".68" r=".33">
  <stop stop-color="{accent}" stop-opacity=".15"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="line" gradientUnits="userSpaceOnUse" x1="28" x2="832">
  <stop stop-color="{accent}" stop-opacity=".72"/><stop offset=".53" stop-color="{P('rule_hi')}"/>
  <stop offset="1" stop-color="{P('rule')}"/>
</linearGradient>"""
    parts = [
        open_svg(W, H, title, extra_css="" if static else MOTION, extra_defs=light + (FLAP if calendar else COLUMN)),
        f'<desc>{escape(summary)}</desc>',
        chassis_rect(W, H, rx=14),
        '<rect x="1" y="1" width="858" height="212" rx="13" fill="url(#backlight)"/>',
        f'<g fill="{P("ink")}" font-family="{SANS}">',
        f'<g stroke="{accent}" stroke-linecap="round" fill="none" stroke-width="2.2">{icon}</g>',
        f'<text x="64" y="40" font-size="26" font-weight="660" letter-spacing="-.6">{escape(hdr_left)}</text>',
        f'<text x="832" y="38" text-anchor="end" font-family="{MONO}" fill="{P("muted")}" font-size="14">{escape(hdr_right)}</text>',
        '<path d="M28 58.5H832" stroke="url(#line)"/>',
    ]
    if calendar:
        parts.extend([
            _split_flaps(*center[:2]),
            f'<path d="M312 84v102M563 84v102" stroke="{P("rule")}"/>',
            _metric(left, 352, P("ink"), 195),
            _metric(right, 603, P("ink"), 221),
        ])
    else:
        parts.extend([
            _metric(center, 28, accent_hi, 179),
            f'<path d="M224 84v102M466 84v102" stroke="{P("rule")}"/>',
            _metric(left, 251, P("ink"), 199),
            _chart(days or [], right[0]),
        ])
    if not static:
        start, end, y = (40, 271, 103) if calendar else (506, 839, 166)
        parts.append(f"""<clipPath id="limit"><rect x="{start}" y="{y-2}" width="{end-start}" height="4"/></clipPath>
<g clip-path="url(#limit)">
  <path class="reflect" d="M{start-54} {y}h45" stroke="{accent_hi}" stroke-width="2"/>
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
            P("sage_hi"),
            P("sage_hi"),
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
        P("champagne"),
        P("champ_hi"),
        static,
    )


if __name__ == "__main__":
    main()
