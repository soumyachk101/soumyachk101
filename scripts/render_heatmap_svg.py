#!/usr/bin/env python3
"""Render the GitHub contribution matrix and weekly velocity chart.

[INPUT]: data/contributions.json supplies the dated contribution series and summaries.
[OUTPUT]: build_svg returns SVG text. main writes contrib-heatmap.svg.
[POS]: Profile artwork renderer using the shared SVG theme.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from statistics import median
from xml.sax.saxutils import escape

from theme import MONO, P, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "contributions.json"
OUT_PATH = ROOT / "contrib-heatmap.svg"

W, H = 860, 358
LEVEL_COLORS = (
    "#151821",  # tier 0: 0 contributions
    "#1d332a",  # tier 1: quiet active day
    "#2b5040",  # tier 2: steady daily shipping
    "#3e765c",  # tier 3: high-output sprint
    "#64a382",  # tier 4: peak burst (muted nordic pine, non-neon)
)
MONTH_NAMES = (
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
)


def load_data() -> dict:
    return json.loads(DATA_PATH.read_text(encoding="utf-8"))


def percentile_tiers(days: list[dict]) -> list[int]:
    """Map daily contribution counts to 0..4 visual tiers without losing baseline nuance."""
    nz = sorted(int(d.get("count", 0)) for d in days if int(d.get("count", 0)) > 0)
    if len(nz) < 12:
        return [
            max(0, min(4, int(d.get("level", int(d.get("count", 0)) > 0))))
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


def build_svg(data: dict) -> str:
    days = sorted(data.get("days") or [], key=lambda d: d["date"])
    total = int(data.get("total", sum(int(d.get("count", 0)) for d in days)))
    best = data.get("best_day") or max(days, key=lambda d: int(d.get("count", 0)), default={})
    best_count = int(best.get("count", 0))
    best_date = str(best.get("date") or "") if best_count else ""
    cur_streak = int(data.get("current_streak", 0))
    fetched = str(data.get("fetched") or "—")
    active_days = sum(1 for d in days if int(d.get("count", 0)) > 0)
    mean_day = f"{total / len(days):.1f}" if days else "—"

    cols = 0
    if days:
        first_dt = dt.date.fromisoformat(days[0]["date"])
        last_dt = dt.date.fromisoformat(days[-1]["date"])
        grid_start = first_dt - dt.timedelta(days=(first_dt.weekday() + 1) % 7)
        cols = (last_dt - grid_start).days // 7 + 1

    day_tiers = percentile_tiers(days)
    weekly_totals = [0] * cols
    week_month_label: dict[int, str] = {}
    cells: list[tuple[int, int, int, str]] = []

    for d, tier in zip(days, day_tiers):
        cur = dt.date.fromisoformat(d["date"])
        col = (cur - grid_start).days // 7
        row = (cur.weekday() + 1) % 7
        weekly_totals[col] += int(d.get("count", 0))
        cells.append((col, row, tier, d["date"]))

    prev_month = None
    for col in range(cols):
        week_date = max(first_dt, grid_start + dt.timedelta(weeks=col))
        if col == 0 or week_date.month != prev_month:
            week_month_label[col] = MONTH_NAMES[week_date.month - 1]
        prev_month = week_date.month

    max_week_val = max(weekly_totals, default=0)
    week_summary = (
        f"MEDIAN {median(weekly_totals):,g}/WK · PEAK {max_week_val:,}"
        if weekly_totals else "No weekly data"
    )
    vel_def = (
        '  <linearGradient id="velFill" x1="0" y1="0" x2="0" y2="1">'
        f'<stop stop-color="{P("sage_hi")}" stop-opacity=".38"/>'
        f'<stop offset="1" stop-color="{P("sage")}" stop-opacity=".04"/>'
        "</linearGradient>\n"
    )
    parts = [
        open_svg(W, H, title=f"GitHub Contribution Matrix: {total:,} contributions", extra_defs=vel_def),
        f'<rect x=".5" y=".5" width="859" height="357" rx="6" fill="{P("chassis")}" stroke="{P("rule_hi")}"/>',
        f'<path d="M1 6a5 5 0 0 1 5-5h848a5 5 0 0 1 5 5v92H1Z" fill="{P("surface")}"/>',
        f"""<g font-family="'SF Mono', Menlo, Consolas, monospace" fill="{P("muted")}">
  <g fill="{P("sage_hi")}" transform="translate(23 15)">
    <rect width="4" height="4" x="0" y="8"/><rect width="4" height="8" x="6" y="4"/><rect width="4" height="12" x="12"/>
  </g>
  <text x="49" y="26" font-size="13" fill="{P("ink")}" font-weight="600">GitHub contribution matrix</text>
  <text x="838" y="25" text-anchor="end" font-size="10" letter-spacing=".7">{cols} WEEKS</text>
  <text x="22" y="47" font-size="9.5" letter-spacing=".8">ANNUAL CONTRIBUTIONS</text>
  <text x="20" y="85" font-size="36" letter-spacing="-2" font-weight="700" fill="{P("ink")}">{total:,}</text>
  <text x="166" y="81" font-size="10">{len(days)}d window</text>
  <path d="M287 45v40m191-40v40m183-40v40" fill="none" stroke="{P("rule_hi")}"/>
  <text x="305" y="52" font-size="9.5" letter-spacing=".8">PEAK OUTPUT</text>
  <text x="304" y="80" font-size="22" fill="{P("sage_hi")}">{best_count:,}</text>
  <text x="354" y="80" font-size="10">{escape(best_date)}</text>
  <text x="497" y="52" font-size="9.5" letter-spacing=".8">CURRENT STREAK</text>
  <text x="496" y="80" font-size="22" fill="{P("ink")}">{cur_streak}d</text>
  <text x="558" y="80" font-size="9">continuous daily</text>
  <text x="680" y="52" font-size="9.5" letter-spacing=".8">DAILY MEAN</text>
  <text x="679" y="80" font-size="22" fill="{P("ink")}">{mean_day}</text>
  <text x="740" y="80" font-size="9.5">{active_days} active days</text>
  <path d="M1 98.5h858" stroke="{P("rule_hi")}"/>
  <text x="22" y="120" font-size="10" letter-spacing=".7" fill="{P("ink")}">WEEKLY VELOCITY</text>
  <text x="140" y="120" font-size="9.5">SQRT SCALE</text>
  <text x="838" y="120" font-size="10" text-anchor="end">{week_summary}</text>
</g>""",
    ]

    gx = 48.0
    gw = W - 22 - gx
    step = gw / max(1, cols)
    sq = min(11.6, step * 0.8)
    grid_y = 204.0
    row_step = 15.2

    vel_top = 136.0
    vel_bot = 178.0
    vel_h = vel_bot - vel_top

    parts.append(
        f'<line x1="{gx:.1f}" y1="{vel_top:.1f}" x2="{gx + gw:.1f}" y2="{vel_top:.1f}" '
        f'stroke="{P("rule")}" stroke-opacity="0.55" stroke-dasharray="2 4" stroke-width="0.8"/>'
        f'<line x1="{gx:.1f}" y1="{vel_top + vel_h * 0.5:.1f}" x2="{gx + gw:.1f}" '
        f'y2="{vel_top + vel_h * 0.5:.1f}" stroke="{P("rule")}" stroke-dasharray="2 3" stroke-width="0.8"/>'
        f'<line x1="{gx:.1f}" y1="{vel_bot:.1f}" x2="{gx + gw:.1f}" y2="{vel_bot:.1f}" '
        f'stroke="{P("rule")}" stroke-width="1"/>'
    )

    pts: list[tuple[float, float]] = []
    for c in range(cols):
        px = gx + c * step + sq / 2
        lin_ratio = weekly_totals[c] / max(1, max_week_val)
        ratio = lin_ratio ** 0.52 if lin_ratio > 0 else 0.0
        py = vel_bot - ratio * (vel_h - 3)
        pts.append((px, py))

    if len(pts) >= 2:
        line_d = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        area_d = (
            f"M {pts[0][0]:.1f},{vel_bot:.1f} "
            + " ".join(f"L {x:.1f},{y:.1f}" for x, y in pts)
            + f" L {pts[-1][0]:.1f},{vel_bot:.1f} Z"
        )
        parts.append(f'<path d="{area_d}" fill="url(#velFill)"/>')
        parts.append(
            f'<path d="{line_d}" fill="none" stroke="{P("sage_hi")}" stroke-width="2" '
            f'stroke-linejoin="round" stroke-linecap="round"/>'
        )
    if max_week_val:
        pk_x, pk_y = pts[weekly_totals.index(max_week_val)]
        parts.append(
            f'<path d="M{pk_x:.1f} {pk_y + 5:g}V{vel_bot:g}" fill="none" '
            f'stroke="{P("sage_hi")}" stroke-opacity=".55" stroke-dasharray="2 3"/>'
            f'<path d="m{pk_x:.1f} {pk_y - 5:g} 5 5-5 5-5-5Z" fill="#b6ddc9" '
            f'stroke="{P("chassis")}" stroke-width="1.4"/>'
        )
    elif not days:
        parts.append(
            f'<text x="443" y="254" text-anchor="middle" font-family="{MONO}" '
            f'font-size="12" fill="{P("muted")}">No contribution data</text>'
        )

    last_label_x = gx - 24
    for c, mlabel in week_month_label.items():
        mx = min(gx + c * step, W - 40)
        if mx - last_label_x < 24:
            continue
        last_label_x = mx
        parts.append(
            f'<text x="{mx:.1f}" y="{grid_y - 7:.1f}" font-family="{MONO}" '
            f'font-size="9.5" fill="{P("muted")}">{mlabel}</text>'
        )

    for row_idx, dlabel in ((1, "M"), (3, "W"), (5, "F")):
        dy = grid_y + row_idx * row_step + sq * 0.78
        parts.append(
            f'<text x="22" y="{dy:.1f}" font-family="{MONO}" font-size="9.5" '
            f'fill="{P("muted")}">{dlabel}</text>'
        )

    for col, row, lvl, dstr in cells:
        cx = gx + col * step
        cy = grid_y + row * row_step
        fill = LEVEL_COLORS[lvl]
        is_best = dstr == best_date and best_date != ""
        if is_best:
            stroke = "#b6ddc9"
            sw = "1.3"
        elif lvl == 0:
            stroke = P("rule")
            sw = "0.7"
        else:
            stroke = "none"
            sw = "0"
        stroke_attr = f' stroke="{stroke}" stroke-width="{sw}"' if stroke != "none" else ""
        parts.append(
            f'<rect x="{cx:.1f}" y="{cy:.1f}" width="{sq:.1f}" height="{sq:.1f}" '
            f'rx="1.4" fill="{fill}"{stroke_attr}/>'
        )

    foot_y = H - 18
    parts.append(f'<line x1="22" y1="{H - 37}" x2="{W - 22}" y2="{H - 37}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="22" y="{foot_y}" font-family="{MONO}" font-size="9" '
        f'fill="{P("muted")}">SYNCED {escape(fetched)}  //  {active_days}/{len(days)} DAYS ACTIVE  //  PERCENTILE SCALE</text>'
    )

    sw_size = 10
    sw_gap = 4
    rx_end = W - 22
    parts.append(
        f'<text x="{rx_end}" y="{foot_y}" text-anchor="end" font-family="{MONO}" '
        f'font-size="9.5" fill="{P("muted")}">MORE</text>'
    )
    sw_start = rx_end - 36 - len(LEVEL_COLORS) * (sw_size + sw_gap)
    parts.append(
        f'<text x="{sw_start - 8}" y="{foot_y}" text-anchor="end" font-family="{MONO}" '
        f'font-size="9.5" fill="{P("muted")}">LESS</text>'
    )
    for i, hex_c in enumerate(LEVEL_COLORS):
        sx = sw_start + i * (sw_size + sw_gap)
        border = f' stroke="{P("rule")}" stroke-width="0.7"' if i == 0 else ""
        parts.append(
            f'<rect x="{sx:.1f}" y="{foot_y - 8.5:.1f}" width="{sw_size}" height="{sw_size}" '
            f'rx="2" fill="{hex_c}"{border}/>'
        )

    parts.append(close_svg())
    return "\n".join(parts)


def main() -> None:
    data = load_data()
    OUT_PATH.write_text(build_svg(data), encoding="utf-8")
    print(f"Wrote {OUT_PATH}")


if __name__ == "__main__":
    main()
