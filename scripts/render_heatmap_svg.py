#!/usr/bin/env python3
"""Render the GitHub contribution calendar in bands beside its full-period weekly trace.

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

from theme import MONO, P, SANS, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "contributions.json"
OUT_PATH = ROOT / "contrib-heatmap.svg"

W, H = 860, 358
LEVEL_COLORS = (
    "#080a0d",  # recorded zero, recessed graphite
    "#29483b",
    "#406b54",
    "#609174",
    "#80bd9c",  # highest daily tier, Nordic Pine highlight
)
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
    left, right, top, baseline = 22, 246, 249, 280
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
                parts.append(f'<circle cx="{x:.2f}" cy="{top}" r="1.9" fill="{P("ink")}"/>')
    return "\n".join(parts)


def _calendar_band(weeks, start_col, stop_col, first, last, grid_start,
                   y, pitch, cell, best_date, peak) -> str:
    """Draw consecutive Sunday columns, leaving dates outside the window blank."""
    left, right = 304, 844
    row_step = cell + 2
    parts = []
    months = []
    previous_month = None
    for row, label in enumerate(("Su", "Mo", "Tu", "We", "Th", "Fr", "Sa")):
        baseline = y + row * row_step + cell / 2 + 3
        parts.append(f'<text x="{left - 4}" y="{baseline:.1f}" text-anchor="end" '
                     f'font-size="9" fill="{P("subtle")}">{label}</text>')

    for col in range(start_col, stop_col):
        week = weeks[col]
        sunday = grid_start + dt.timedelta(weeks=col)
        center = left + (col - start_col + .5) * pitch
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
        stroke = f' stroke="{P("sage_hi")}" stroke-width="1"' if is_peak else ""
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
                if previous_month is None or previous_month[0] != day.year:
                    label += f' {day.year}'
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
                border = f' stroke="{P("ink")}" stroke-width="1.7"'
            elif tier == 0:
                border = f' stroke="{P("rule_hi")}" stroke-width=".8"'
            parts.append(f'<rect x="{x:.1f}" y="{cy:.1f}" width="{cell:.1f}" '
                         f'height="{cell:.1f}" rx="2" fill="{LEVEL_COLORS[tier]}"{border}>'
                         f'<title>{escape(date)}: {count:,} contributions</title></rect>')
        parts.append('</g>')

    # A Sunday column can contain two months. Keep both labels on the plate.
    labels = []
    next_x = left
    for x, label in months:
        width = len(label) * 6
        label_x = max(x, next_x)
        labels.append((label_x, width, label))
        next_x = label_x + width + 6
    end_x = right
    for x, width, label in reversed(labels):
        label_x = min(x, end_x - width)
        parts.append(f'<text x="{label_x:.1f}" y="{y - 7:.1f}" font-size="10">{label}</text>')
        end_x = label_x - 6
    return "\n".join(parts)


def build_svg(data: dict) -> str:
    w, h = W, H
    static = os.environ.get("STATIC") == "1"
    days = sorted(data.get("days") or [], key=lambda day: day["date"])
    observed = [day for day in days if day.get("count") is not None]
    recorded_total = sum(int(day["count"]) for day in observed)
    total = data.get("total")
    if total is None and observed:
        total = recorded_total
    total_label = f"{int(total):,}" if total is not None else "—"
    best = max(observed, key=lambda day: int(day["count"]), default=data.get("best_day") or {})
    best_count = best.get("count")
    best_label = f"{int(best_count):,}" if best_count is not None else "—"
    best_date = str(best.get("date") or "") if best_count and int(best_count) > 0 else ""
    best_ties = sum(int(day["count"]) == int(best_count) for day in observed) if best_date else 0
    best_note = f"First of {best_ties} tied days" if best_ties > 1 else ""
    streak = data.get("current_streak")
    streak_label = f"{streak}d" if streak is not None else "—"
    active = sum(int(day["count"]) > 0 for day in observed)
    active_label = f"{active} active days" if observed else "Activity unavailable"
    mean_day = f"{recorded_total / len(observed):.1f}" if observed else "—"
    fetched = escape(str(data.get("fetched") or "—"))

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
        if not observed:
            active_label = "No contribution data"
        elif has_missing:
            active_label += f" · {len(observed)} days recorded"

    weekly = [sum(count for _, count, _ in week.values()) if week else None for week in weeks]
    samples = [value for value in weekly if value is not None]
    peak = max(samples, default=0)
    median_label = f"{median(samples):,g}" if samples else "—"
    peak_label = f"{peak:,}" if samples else "—"
    peak_note = "No weekly data"
    if samples:
        peak_note = "No positive weeks"
        if peak:
            ties = weekly.count(peak)
            if ties == 1:
                peak_start = grid_start + dt.timedelta(weeks=weekly.index(peak))
                peak_note = f"Peak week of {peak_start.isoformat()}"
            else:
                peak_note = f"{ties} weeks tied for peak"

    css = ""
    defs = f"""<linearGradient id="weekly-ink" x2="0" y2="1">
  <stop stop-color="{P("sage")}" stop-opacity=".25"/><stop offset="1" stop-color="{P("sage")}" stop-opacity=".03"/>
</linearGradient>"""
    if samples and not static:
        defs += '<clipPath id="weekly-glint"><rect class="sweep" x="-25" y="242" width="22" height="45"/></clipPath>'
        css = """@media (prefers-reduced-motion: no-preference) {
  .sweep { animation: pass 1.1s .15s ease-out; }
  @keyframes pass { to { transform: translateX(278px); } }
}"""

    annual_size = min(53, 226 / (.62 * len(total_label)))
    total_heading = "RECORDED CONTRIBUTIONS" if has_missing and data.get("total") is None else "ANNUAL CONTRIBUTIONS"
    parts = [
        open_svg(w, h, title=f"GitHub Contribution Matrix: {total_label} contributions",
                 extra_defs=defs, extra_css=css),
        f'<rect x=".5" y=".5" width="859" height="357" rx="6" fill="{P("chassis")}" stroke="{P("rule_hi")}"/>',
        f'<path d="M6 1H267V357H6a5 5 0 0 1-5-5V6a5 5 0 0 1 5-5Z" fill="{P("surface")}"/>',
        f"""<g font-family="{MONO}" fill="{P("muted")}" font-size="10.5">
  <path d="M267.5 1v356M1 326.5h858" stroke="{P("rule_hi")}"/>
  <text x="21" y="28" letter-spacing=".8">{total_heading}</text>
  <text x="18" y="82" font-size="{annual_size:g}" font-weight="650" letter-spacing="-2" fill="{P("ink")}">{total_label}</text>
  <text x="21" y="102" fill="{P("sage_hi")}">{active_label}</text>
  <path d="M21 114.5h225M21 214.5h225" stroke="{P("rule_hi")}"/>
  <text x="21" y="139">Best day</text>
  <text x="246" y="139" text-anchor="end" font-size="21" fill="{P("ink")}">{best_label}</text>
  <text x="21" y="154">{best_note}</text>
  <text x="246" y="154" text-anchor="end">{escape(best_date)}</text>
  <text x="21" y="178">Current streak</text>
  <text x="246" y="178" text-anchor="end" font-size="18" fill="{P("ink")}">{escape(streak_label)}</text>
  <text x="21" y="202">Daily mean</text>
  <text x="246" y="202" text-anchor="end" font-size="18" fill="{P("ink")}">{mean_day}</text>
  <text x="21" y="235" fill="{P("ink")}" font-weight="600">WEEKLY TOTALS</text>
  <text x="246" y="235" text-anchor="end">SQRT SCALE</text>
  <text x="21" y="299">Median {median_label}/wk</text>
  <text x="246" y="299" text-anchor="end">Peak {peak_label}</text>
  <text x="21" y="316">{peak_note}</text>
  <text x="21" y="346">SYNCED {fetched}</text>
  <text x="283" y="27" font-family="{SANS}" font-size="21" font-weight="600" fill="{P("ink")}">GitHub contribution calendar</text>
  <text x="844" y="26" text-anchor="end">{period}</text>""",
        _weekly_trace(weekly, peak, static),
    ]

    if weeks:
        cols = len(weeks)
        two_bands = cols > 27
        band_cols = (cols + 1) // 2 if two_bands else cols
        pitch = min(30, 540 / band_cols)
        cell = min(15 if two_bands else 24, pitch * .82)
        tops = (56, 201) if two_bands else ((358 - (7 * cell + 12)) / 2,)
        for band, top in enumerate(tops):
            start = band * band_cols
            parts.append(_calendar_band(weeks, start, min(start + band_cols, cols), first, last,
                                        grid_start, top, pitch, cell, best_date, peak))
    else:
        parts.append(f'<text x="564" y="181" text-anchor="middle" font-size="13" '
                     f'fill="{P("ink")}">No contribution data</text>')

    if best_date:
        parts.append(f'<rect x="284" y="337" width="10" height="10" rx="2" fill="{P("sage_lo")}" stroke="{P("ink")}" stroke-width="1.7"/>')
        parts.append('<text x="300" y="346">Best day</text>')
    if peak:
        parts.append(f'<rect x="367" y="336" width="7" height="13" rx="2" fill="none" stroke="{P("sage_hi")}"/>')
        parts.append('<text x="380" y="346">Peak week</text>')
    if has_missing:
        parts.append(f'<path d="M457 346l6-7" stroke="{P("subtle")}"/><text x="469" y="346">Missing</text>')
    parts.append('<text x="687" y="346" text-anchor="end">PERCENTILE SCALE</text>')
    parts.append('<text x="710" y="346" text-anchor="end">0</text>')
    for i, color in enumerate(LEVEL_COLORS):
        border = f' stroke="{P("rule_hi")}" stroke-width=".8"' if i == 0 else ""
        parts.append(f'<rect x="{718 + 16 * i}" y="336" width="12" height="12" rx="2" fill="{color}"{border}/>')
    parts.append('<text x="844" y="346" text-anchor="end">More</text></g>')
    parts.append(close_svg())
    return "\n".join(parts)


def main() -> None:
    data = load_data()
    OUT_PATH.write_text(build_svg(data), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
