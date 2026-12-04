#!/usr/bin/env python3
"""Render GitHub Contribution Matrix & Weekly Velocity SVG from data/contributions.json.

Calibrated Nordic Pine intensity scale driven by real daily count percentiles
(avoiding flat-color distortion on high-spike accounts), paired with a
power-scaled Weekly Velocity curve with full header clearance.
"""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path
from xml.sax.saxutils import escape

from theme import (
    MONO,
    P,
    chassis_rect,
    close_svg,
    corner_ticks,
    open_svg,
    plate_header,
)

ROOT = Path(__file__).resolve().parent.parent
DATA_PATH = ROOT / "data" / "contributions.json"
OUT_PATH = ROOT / "contrib-heatmap.svg"

W, H = 860, 358
LEVEL_COLORS = (
    "#151821",  # tier 0: 0 commits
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
    """Map daily commit counts to 0..4 visual tiers without losing baseline nuance."""
    nz = sorted(int(d.get("count", 0)) for d in days if int(d.get("count", 0)) > 0)
    if len(nz) < 12:
        return [max(0, min(4, int(d.get("level", 0)))) for d in days]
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
    days = data.get("days", [])
    total = int(data.get("total", sum(int(d.get("count", 0)) for d in days)))
    best = data.get("best_day") or {}
    best_date = str(best.get("date", ""))
    best_count = int(best.get("count", 0))
    cur_streak = int(data.get("current_streak", 0))
    fetched = str(data.get("fetched", ""))
    active_days = sum(1 for d in days if int(d.get("count", 0)) > 0)
    mean_day = total / max(1, len(days))

    if days:
        first_dt = dt.date.fromisoformat(days[0]["date"])
        last_dt = dt.date.fromisoformat(days[-1]["date"])
    else:
        last_dt = dt.date.today()
        first_dt = last_dt - dt.timedelta(days=364)

    grid_start = first_dt - dt.timedelta(days=(first_dt.weekday() + 1) % 7)
    cols = ((last_dt - grid_start).days // 7) + 1

    day_tiers = percentile_tiers(days)
    weekly_totals = [0] * cols
    week_month_label: dict[int, str] = {}
    prev_month = None
    cells: list[tuple[int, int, int, int, str]] = []

    for d, tier in zip(days, day_tiers):
        cur = dt.date.fromisoformat(d["date"])
        col = (cur - grid_start).days // 7
        row = (cur.weekday() + 1) % 7
        if 0 <= col < cols:
            cnt = int(d.get("count", 0))
            weekly_totals[col] += cnt
            cells.append((col, row, tier, cnt, d["date"]))
            if row == 0 and cur.month != prev_month and cur.day <= 14:
                week_month_label[col] = MONTH_NAMES[cur.month - 1]
                prev_month = cur.month
            elif prev_month is None and col == 0:
                prev_month = cur.month

    best_week = max(range(cols), key=lambda i: weekly_totals[i]) if cols else 0
    max_week_val = max(weekly_totals) if weekly_totals else 1
    med_week = sorted(weekly_totals)[len(weekly_totals) // 2] if weekly_totals else 0

    vel_def = (
        '  <linearGradient id="velFill" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{P("sage")}" stop-opacity="0.30"/>'
        f'<stop offset="100%" stop-color="{P("sage")}" stop-opacity="0.02"/>'
        "</linearGradient>\n"
    )
    parts: list[str] = [
        open_svg(W, H, title=f"GitHub Contribution Matrix: {total:,} contributions", extra_defs=vel_def),
        chassis_rect(W, H, rx=6),
        plate_header(
            W,
            "GITHUB CONTRIBUTION MATRIX",
            f"{total:,} COMMITS  //  {cols} WEEKS",
            accent=P("sage"),
        ),
        corner_ticks(W, H),
    ]

    # 1. Recessed 4-cell KPI ledger
    lx, ly, lw, lh = 22, 46, W - 44, 54
    parts.append(
        f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="4" '
        f'fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>'
    )
    kpis = [
        ("ANNUAL COMMITS", f"{total:,}", P("ink"), f"{len(days)}d window"),
        ("PEAK OUTPUT", f"{best_count:,}", P("champ_hi"), best_date if best_date else "single day"),
        ("CURRENT STREAK", f"{cur_streak}d", P("sage_hi"), "continuous daily"),
        ("DAILY MEAN", f"{mean_day:.1f}", P("steel_hi"), f"{active_days} active days"),
    ]
    cell_w = lw / 4
    for idx, (label, val, col_hex, sub) in enumerate(kpis):
        cx = lx + idx * cell_w
        if idx > 0:
            parts.append(
                f'<line x1="{cx:.1f}" y1="{ly + 9}" x2="{cx:.1f}" y2="{ly + lh - 9}" '
                f'stroke="{P("rule")}" stroke-width="1"/>'
            )
        tx = cx + 16
        parts.append(
            f'<text x="{tx:.1f}" y="{ly + 18}" font-family="{MONO}" font-size="8.5" '
            f'letter-spacing="1.0" fill="{P("subtle")}">{label}</text>'
            f'<text x="{tx:.1f}" y="{ly + 41}" font-family="{MONO}" font-size="18" '
            f'font-weight="700" fill="{col_hex}">{escape(val)}</text>'
            f'<text x="{cx + cell_w - 14:.1f}" y="{ly + 40}" text-anchor="end" '
            f'font-family="{MONO}" font-size="8.5" fill="{P("muted")}">{escape(sub)}</text>'
        )

    # 2. Separated Weekly Velocity Sparkline (clear 16px headroom below label row)
    gx = 48.0
    gw = W - 22 - gx
    step = gw / max(1, cols)
    sq = min(11.6, step - 3.0)
    grid_y = 204.0
    row_step = 15.2

    label_y = 120.0
    vel_top = 136.0
    vel_bot = 178.0
    vel_h = vel_bot - vel_top

    parts.append(
        f'<text x="22" y="{label_y:.0f}" font-family="{MONO}" font-size="8.5" '
        f'letter-spacing="1.0" fill="{P("subtle")}">WEEKLY VELOCITY  ·  SQRT SCALE</text>'
    )
    parts.append(
        f'<text x="{W - 22}" y="{label_y:.0f}" text-anchor="end" font-family="{MONO}" '
        f'font-size="8.5" fill="{P("champagne")}">MEDIAN {med_week}/WK  ·  PEAK {weekly_totals[best_week]:,}</text>'
    )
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
            f'<path d="{line_d}" fill="none" stroke="{P("sage_hi")}" stroke-width="1.5" '
            f'stroke-linejoin="round" stroke-linecap="round"/>'
        )
        pk_x, pk_y = pts[best_week]
        parts.append(
            f'<circle cx="{pk_x:.1f}" cy="{pk_y:.1f}" r="3.4" '
            f'fill="{P("champ_hi")}" stroke="{P("chassis")}" stroke-width="1.4"/>'
        )

    # 3. Month labels & Weekday axis
    for c, mlabel in week_month_label.items():
        mx = gx + c * step
        parts.append(
            f'<text x="{mx:.1f}" y="{grid_y - 7:.1f}" font-family="{MONO}" '
            f'font-size="8.8" fill="{P("muted")}">{mlabel}</text>'
        )

    for row_idx, dlabel in ((1, "M"), (3, "W"), (5, "F")):
        dy = grid_y + row_idx * row_step + sq * 0.78
        parts.append(
            f'<text x="22" y="{dy:.1f}" font-family="{MONO}" font-size="8.8" '
            f'fill="{P("subtle")}">{dlabel}</text>'
        )

    # 4. Heatmap Matrix Cells
    for col, row, lvl, _cnt, dstr in cells:
        cx = gx + col * step
        cy = grid_y + row * row_step
        fill = LEVEL_COLORS[lvl]
        is_best = dstr == best_date and best_date != ""
        if is_best:
            stroke = P("champ_hi")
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
            f'rx="2.2" fill="{fill}"{stroke_attr}/>'
        )

    # 5. Bottom Calibration Legend
    foot_y = H - 18
    parts.append(f'<line x1="22" y1="{H - 37}" x2="{W - 22}" y2="{H - 37}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="22" y="{foot_y}" font-family="{MONO}" font-size="9" '
        f'fill="{P("subtle")}">SYNCED {escape(fetched)}  //  {active_days}/{len(days)} DAYS ACTIVE  //  PERCENTILE SCALE</text>'
    )

    sw_size = 10
    sw_gap = 4
    rx_end = W - 22
    parts.append(
        f'<text x="{rx_end}" y="{foot_y}" text-anchor="end" font-family="{MONO}" '
        f'font-size="8.8" fill="{P("subtle")}">MORE</text>'
    )
    sw_start = rx_end - 36 - len(LEVEL_COLORS) * (sw_size + sw_gap)
    parts.append(
        f'<text x="{sw_start - 8}" y="{foot_y}" text-anchor="end" font-family="{MONO}" '
        f'font-size="8.8" fill="{P("subtle")}">LESS</text>'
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
