"""Render glass contribution tiles above a week-aligned GitHub activity trace.

[INPUT]: data/contributions.json supplies the dated contribution series and summaries.
[OUTPUT]: build_svg returns SVG text. main writes contrib-heatmap.svg.
[POS]: Profile artwork renderer using the shared SVG theme.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from __future__ import annotations

import datetime as dt
import json
import os
from itertools import groupby
from pathlib import Path
from statistics import median
from xml.sax.saxutils import escape

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "contributions.json"
OUT_PATH = ROOT / "contrib-heatmap.svg"

W, H = 860, 423
LEFT, RIGHT = 64, 834
LEVEL_COLORS = ("#101925", "#397e77", "#49a291", "#76cfb6", "#b2f4d8")
MONTH_NAMES = (
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
)


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def percentile_tiers(days: list[dict]) -> list[int]:
    """Map daily contribution counts to 0..4 visual tiers without losing baseline nuance."""
    # The caller passes only observed days. A recorded zero always uses the empty tier.
    nz = sorted(int(d.get("count", 0)) for d in days if int(d.get("count", 0)) > 0)
    if len(nz) < 12:
        return [
            max(1, min(4, int(d.get("level") or 1))) if int(d["count"]) > 0 else 0
            for d in days
        ]
    t2 = nz[int(len(nz) * 0.30)]
    t3 = nz[int(len(nz) * 0.65)]
    t4 = nz[int(len(nz) * 0.90)]
    tiers: list[int] = []
    for d in days:
        c = int(d.get("count", 0))
        if c <= 0:
            tiers.append(0)
        elif c <= t2:
            tiers.append(1)
        elif c <= t3:
            tiers.append(2)
        elif c <= t4:
            tiers.append(3)
        else:
            tiers.append(4)
    return tiers


def _weekly_trace(weekly: list[int | None], peak: int, static: bool) -> str:
    left, right, top, baseline = LEFT, RIGHT, 298, 350
    parts = [f'<path d="M{left} {top}H{right}" stroke="{P("rule")}" stroke-dasharray="2 4"/>',
             f'<path d="M{left} {baseline}H{right}" stroke="{P("rule_hi")}"/>']
    step = (right - left) / max(1, len(weekly))
    for recorded, run in groupby(enumerate(weekly), key=lambda item: item[1] is not None):
        if not recorded:
            continue
        points = [(left + (col + .5) * step,
                   baseline - (value / max(1, peak)) ** .5 * (baseline - top))
                  for col, value in run]
        if len(points) == 1:
            x, y = points[0]
            parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2" fill="{P("sage_hi")}"/>')
            continue
        line = "M" + " L".join(f"{x:.2f} {y:.2f}" for x, y in points)
        parts.append(f'<path d="{line} V{baseline} H{points[0][0]:.2f}Z" fill="url(#weekly-ink)"/>')
        parts.append(f'<path d="{line}" fill="none" stroke="{P("sage_hi")}" stroke-width="1.6" stroke-linejoin="round"/>')
        if not static:
            parts.append(f'<path d="{line}" fill="none" stroke="{P("ink")}" stroke-opacity=".55" '
                         'stroke-width="1.6" stroke-linejoin="round" clip-path="url(#weekly-glint)"/>')
    if peak:
        for col, value in enumerate(weekly):
            if value == peak:
                x = left + (col + .5) * step
                parts.append(f'<circle cx="{x:.2f}" cy="{top}" r="4.25" fill="{P("champagne")}" stroke="{P("well")}" stroke-width="1.8"/>')
    return "\n".join(parts)


def _calendar(weeks, first, last, grid_start, best_date, peak) -> str:
    """Draw consecutive Sunday columns, leaving dates outside the window blank."""
    left, right = LEFT, RIGHT
    pitch = (right - left) / len(weeks)
    cell = min(12, pitch * .84)
    y, row_step = 174, 15
    parts = []
    months = []
    previous_month = None
    for row, label in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        baseline = y + row * row_step + cell / 2 + 3
        parts.append(f'<text x="{left - 9}" y="{baseline:.1f}" text-anchor="end" '
                     f'font-size="12" fill="{P("subtle")}">{label}</text>')

    for col in range(len(weeks)):
        week = weeks[col]
        sunday = grid_start + dt.timedelta(weeks=col)
        center = left + (col + .5) * pitch
        x = center - cell / 2
        total = sum(count for _, count, _ in week.values())
        summary = f'Week of {sunday.isoformat()}: {total:,} contributions' if week else (
            f'Week of {sunday.isoformat()}: no observations')
        if week and len(week) < 7:
            summary += f' ({len(week)}/7 days recorded)'
        is_peak = peak > 0 and total == peak
        if is_peak:
            summary += ' · Peak week'
        pad = min(1.4, (pitch - cell) / 2)
        frame_width = cell + 2 * pad
        frame_height = 6 * row_step + cell + 2 * pad
        stroke = f' stroke="{P("champagne")}" stroke-width="1.6"' if is_peak else ""
        parts.append(f'<g><title>{summary}</title><rect x="{x - pad:.1f}" y="{y - pad:.1f}" '
                     f'width="{frame_width:.1f}" height="{frame_height:.1f}" rx="3" '
                     f'fill="transparent"{stroke}/>')
        for row in range(7):
            day = sunday + dt.timedelta(days=row)
            if day < first or day > last:
                continue
            month = (day.year, day.month)
            if month != previous_month:
                label = MONTH_NAMES[day.month - 1]
                months.append((x, label))
                previous_month = month
            cy = y + row * row_step
            if row not in week:
                parts.append(f'<g><title>{day.isoformat()}: no contribution data</title>'
                             f'<rect x="{x:.1f}" y="{cy:.1f}" width="{cell:.1f}" '
                             f'height="{cell:.1f}" fill="transparent"/>'
                             f'<path d="M{center - cell * .2:.1f} {cy + cell * .7:.1f} '
                             f'l{cell * .4:.1f} {-cell * .4:.1f}" stroke="{P("subtle")}"/></g>')
                continue
            date, count, tier = week[row]
            border = ""
            if date == best_date:
                border = f' stroke="{P("ink")}" stroke-width="2.1"'
            elif tier == 0:
                border = f' stroke="{P("rule_hi")}" stroke-width=".8"'
            parts.append(f'<rect x="{x:.1f}" y="{cy:.1f}" width="{cell:.1f}" '
                         f'height="{cell:.1f}" rx="2.5" fill="url(#tier{tier})"{border}>'
                         f'<title>{escape(date)}: {count:,} contributions</title></rect>')
            if date == best_date:
                parts.append(f'<circle cx="{center:.1f}" cy="{cy+cell/2:.1f}" r="3.2" '
                             f'fill="{P("well")}" pointer-events="none"/>')
        parts.append('</g>')

    # A Sunday column can contain two months. Keep both labels on the plate.
    labels = []
    next_x = left
    for x, label in months:
        width = len(label) * 7.6
        label_x = max(x, next_x)
        labels.append((label_x, width, label))
        next_x = label_x + width + 6
    end_x = right
    for x, width, label in reversed(labels):
        label_x = min(x, end_x - width)
        parts.append(f'<text x="{label_x:.1f}" y="{y - 10:.1f}" font-size="12.5">{label}</text>')
        end_x = label_x - 6
    return "\n".join(parts)


def build_svg(data: dict) -> str:
    static = os.environ.get("STATIC") == "1"
    days = sorted(data.get("days") or [], key=lambda day: day["date"])
    observed = [day for day in days if day.get("count") is not None]
    recorded_total = sum(int(day["count"]) for day in observed)
    total = data.get("total")
    if total is None and observed:
        total = recorded_total
    total_label = f"{int(total):,}" if total is not None else "N/A"
    best = max(observed, key=lambda day: int(day["count"]), default=data.get("best_day") or {})
    best_count = best.get("count")
    best_label = f"{int(best_count):,}" if best_count is not None else "N/A"
    best_date = str(best.get("date") or "") if best_count and int(best_count) > 0 else ""
    best_ties = sum(int(day["count"]) == int(best_count) for day in observed) if best_date else 0
    best_note = f"First of {best_ties} tied days" if best_ties > 1 else ""
    streak = data.get("current_streak")
    streak_label = str(streak) if streak is not None else "N/A"
    active = sum(int(day["count"]) > 0 for day in observed)
    active_label = f"{active}" if observed else "N/A"
    mean_day = f"{recorded_total / len(observed):.1f}" if observed else "N/A"
    fetched = escape(str(data.get("fetched") or "N/A"))

    weeks = []
    period = "Dates unavailable"
    has_missing = False
    if days:
        first, last = (dt.date.fromisoformat(day["date"]) for day in (days[0], days[-1]))
        grid_start = first - dt.timedelta(days=(first.weekday() + 1) % 7)
        weeks = [{} for _ in range((last - grid_start).days // 7 + 1)]
        for day, tier in zip(observed, percentile_tiers(observed)):
            date = dt.date.fromisoformat(day["date"])
            col, row = divmod((date - grid_start).days, 7)
            weeks[col][row] = (day["date"], int(day["count"]), tier)
        week_unit = "week" if len(weeks) == 1 else "weeks"
        period = f"{len(weeks)} {week_unit} · {first.isoformat()} – {last.isoformat()}"
        has_missing = len(observed) < (last - first).days + 1
    weekly = [sum(count for _, count, _ in week.values()) if week else None for week in weeks]
    samples = [value for value in weekly if value is not None]
    peak = max(samples, default=0)
    median_label = f"{median(samples):,g}" if samples else "N/A"
    peak_label = f"{peak:,}" if samples else "N/A"
    peak_note = "No weekly data"
    if samples:
        peak_note = "No positive weeks"
        if peak:
            ties = weekly.count(peak)
            if ties == 1:
                peak_start = grid_start + dt.timedelta(weeks=weekly.index(peak))
                peak_note = f"Week of {peak_start:%b %d}"
            else:
                peak_note = f"{ties} weeks tied for peak"

    css = ""
    defs = f"""<radialGradient id="backlight" cx=".09" cy=".15" r=".47">
  <stop stop-color="{P('sage_hi')}" stop-opacity=".12"/><stop offset="1" stop-color="{P('sage_hi')}" stop-opacity="0"/>
</radialGradient>
<linearGradient id="line" gradientUnits="userSpaceOnUse" x1="28" x2="832">
  <stop stop-color="{P("sage_hi")}" stop-opacity=".72"/><stop offset=".53" stop-color="{P('rule_hi')}"/>
  <stop offset="1" stop-color="{P('rule')}"/>
</linearGradient>
<linearGradient id="weekly-ink" x2="0" y2="1">
  <stop stop-color="{P("sage")}" stop-opacity=".5"/>
  <stop offset="1" stop-color="{P("sage")}" stop-opacity=".05"/>
</linearGradient>"""
    for index, color in enumerate(LEVEL_COLORS):
        defs += f"""<linearGradient id="tier{index}" x2=".28" y2="1">
  <stop stop-color="{color}"/><stop offset=".44" stop-color="{color}" stop-opacity=".99"/>
  <stop offset=".45" stop-color="{color}" stop-opacity=".88"/><stop offset="1" stop-color="{color}" stop-opacity=".73"/>
</linearGradient>"""
    if not static:
        defs += '<clipPath id="weekly-glint"><rect class="sweep" x="-50" y="291" width="45" height="63"/></clipPath>'
        css = """@media (prefers-reduced-motion: no-preference) {
  .sweep { animation: pass 1.6s .15s ease-out; }
  @keyframes pass { to { transform: translateX(890px); } }
}"""

    measured = "Recorded total" if has_missing and data.get("total") is None else "Contributions"
    best_day = f"Best day · {dt.date.fromisoformat(best_date):%b %d}" if best_date else "Best day"
    summary = (
        f"{total_label} contributions, {active_label} active days over {period}. "
        f"Best day {best_date} with {best_label} contributions. {best_note} "
        f"Last updated {fetched}. {len(observed)} days recorded."
    )
    parts = [
        open_svg(W, H, title=f"GitHub contribution calendar: {total_label} contributions",
                 extra_defs=defs, extra_css=css),
        f"<desc>{summary}</desc>",
        chassis_rect(W, H, rx=14),
        f'<g font-family="{SANS}" fill="{P("ink")}">',
        f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="13" fill="url(#backlight)"/>',
        (f'<g transform="translate(29 20)" fill="{P("sage_hi")}">'
         '<rect width="9" height="9" rx="2" opacity=".5"/><rect x="12" width="9" height="9" rx="2" opacity=".8"/>'
         '<rect y="12" width="9" height="9" rx="2" opacity=".72"/><rect x="12" y="12" width="9" height="9" rx="2"/></g>'),
        '<text x="64" y="40" font-size="26" font-weight="660" letter-spacing="-.6">GitHub contributions</text>',
        f'<text x="832" y="38" font-family="{MONO}" text-anchor="end" font-size="14" fill="{P("muted")}">{period}</text>',
        '<path d="M28 58.5H832" stroke="url(#line)"/>',
    ]
    for x, width, value, label, accent in (
        (28, 169, total_label, measured, "sage_hi"),
        (217, 126, active_label, "Active days", "ink"),
        (361, 118, mean_day, "Daily mean", "ink"),
        (507, 170, best_label, best_day, "champagne"),
        (697, 136, streak_label, "Streak in days", "ink"),
    ):
        size = min(38, width / (.62 * len(value)))
        parts.append(f'<text x="{x-1}" y="104" font-size="{size:.1f}" font-weight="660" letter-spacing="-1" '
                     f'fill="{P(accent)}">{escape(value)}</text>')
        parts.append(f'<text x="{x}" y="129" font-size="16" fill="{P("muted")}">{label}</text>')
    parts.append(f'<g font-family="{MONO}" fill="{P("muted")}" font-size="12">')
    if weeks:
        parts.append(_calendar(weeks, first, last, grid_start, best_date, peak))
        parts.append(_weekly_trace(weekly, peak, static))
    else:
        parts.append('<text x="430" y="250" text-anchor="middle" font-size="17">No contribution data</text>')

    parts.extend([
        f'<text x="28" y="376" fill="{P("ink")}" font-family="{SANS}" font-size="16" font-weight="600">Weekly totals</text>',
        '<text x="150" y="376">Square root scale</text>',
        f'<text x="832" y="376" text-anchor="end">Median {median_label} · Peak {peak_label} · {peak_note}</text>',
    ])
    if best_date:
        parts.append(f'<rect x="28" y="392" width="12" height="12" rx="2.5" fill="url(#tier4)" stroke="{P("ink")}" stroke-width="2"/>')
        parts.append(f'<circle cx="34" cy="398" r="3.2" fill="{P("well")}"/>')
        parts.append('<text x="48" y="403">Best day</text>')
    if peak:
        parts.append(f'<rect x="126" y="391" width="8" height="15" rx="2" fill="none" stroke="{P("champagne")}"/>')
        parts.append('<text x="142" y="403">Peak week</text>')
    if has_missing:
        parts.append(f'<path d="M228 402l6-7" stroke="{P("subtle")}"/><text x="241" y="403">Missing</text>')
    parts.append('<text x="652" y="403" text-anchor="end">Daily percentile</text>')
    parts.append('<text x="684" y="403" text-anchor="end">0</text>')
    for i in range(len(LEVEL_COLORS)):
        border = f' stroke="{P("rule_hi")}" stroke-width=".8"' if i == 0 else ""
        parts.append(f'<rect x="{692 + 19 * i}" y="391" width="14" height="14" rx="2.5" fill="url(#tier{i})"{border}/>')
    parts.append('<text x="832" y="403" text-anchor="end">More</text></g></g>')
    parts.append(close_svg())
    return "\n".join(parts)


def main() -> None:
    data = load_data()
    OUT_PATH.write_text(build_svg(data), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
