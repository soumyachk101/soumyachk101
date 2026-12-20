"""Show solved problems, rank and completion by difficulty on a portfolio sheet.

[INPUT]: bengal_print supplies the inks. data/leetcode.json supplies solved counts, problem totals, activity and badges.
[OUTPUT]: Writes leetcode-card.svg. STATIC=1 leaves the completion bars still.
[POS]: The total comes from the snapshot or the sum of all three tiers. Each scale compares one tier to its catalog.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
import re
from html import escape
from pathlib import Path

from bengal_print import (
    BLUE,
    INK,
    MUTED,
    RULE,
    chart_sheet,
    heading,
)
from theme import SANS, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
W, H = 860, 256
LC = {"Easy": "#19834a", "Medium": "#9a6000", "Hard": "#bd3f43"}
BAR_MOTION = """
@media (prefers-reduced-motion: no-preference) {
  .completion { animation: settle .9s ease-out; }
  @keyframes settle { from { transform:scaleX(.75) } to { transform:scaleX(1) } }
}
"""


def pick_badge_label(d: dict) -> str:
    badges = d.get("badges") or []
    names = [str(b.get("displayName") or b.get("name") or "Badge").strip() for b in badges]
    best_days = 0
    for name in names:
        match = re.search(r"\b(\d+)\s+Days?\s+Badge\b", name, re.IGNORECASE)
        if match:
            best_days = max(best_days, int(match.group(1)))
    if best_days:
        return f"{best_days} {'Day' if best_days == 1 else 'Days'} Badge"
    if names or (d.get("contest") or {}).get("badge"):
        return (d.get("contest") or {}).get("badge") or names[0]
    return "No badges earned" if d.get("badges") == [] else "Badges unavailable"


def metric(value: int | None) -> str:
    return str(value) if type(value) is int and value >= 0 else "N/A"


def difficulty_rows(solved: dict, totals: dict) -> str:
    parts = []
    for i, (name, color) in enumerate(LC.items()):
        count, total = solved.get(name), totals.get(name)
        fraction = (min(1, count / total) if type(count) is int and count >= 0
                    and type(total) is int and total > 0 else None)
        progress = f"{fraction:.1%}" if fraction is not None else "N/A"
        y = 101 + 52 * i
        parts.extend([
            f'<g transform="translate(264 {y})">',
            f'<circle cx="5" cy="-6" r="4.5" fill="{color}"/>',
            f'<text x="19" font-weight="600" font-size="17">{name}</text>',
            (f'<text x="216" text-anchor="end" font-family="{SANS}" font-size="15">{metric(count)}'
            f'<tspan fill="{MUTED}" font-size="14"> / {metric(total)}</tspan></text>'),
            f'<text x="294" text-anchor="end" font-family="{SANS}" font-size="14" fill="{color}">{progress}</text>',
            '<rect y="11" width="294" height="8" rx="4" fill="#d3e2f8"/>',
        ])
        if fraction:
            parts.append(f'<rect class="completion" y="11" width="{294 * fraction:.3f}" height="8" rx="4" fill="{color}"/>')
        parts.append("</g>")
    return "\n".join(parts)


def build_svg(data: dict, static: bool) -> str:
    solved = data.get("solved") or {}
    total_solved = solved.get("All")
    if total_solved is None and all(type(solved.get(name)) is int and solved[name] >= 0 for name in LC):
        total_solved = sum(solved[name] for name in LC)
    totals = data.get("totals") or {}
    calendar = data.get("calendar") or {}
    ranking = data.get("ranking")
    rank_label = f"#{ranking:,}" if ranking is not None else "N/A"
    rank_size = min(39, 220 / (.62 * len(rank_label)))
    label = pick_badge_label(data)
    short_label = label if len(label) <= 24 else label[:23] + "…"
    title = f"LeetCode: {metric(total_solved)} solved ({metric(solved.get('Hard'))} hard)"
    value = metric(total_solved)
    size = min(82, 196 / (len(value)*.63))
    return "\n".join([
        open_svg(W, H, title, extra_css="" if static else BAR_MOTION),
        f'<desc>Each bar shows solved problems as a share of its tier. Rank {rank_label}.</desc>',
        chart_sheet(H),
        f'<g font-family="{SANS}" fill="{INK}">',
        heading("LeetCode", "@" + str(data.get("username") or "soumya-chk101")[:32]),
        f'<text x="28" y="155" font-family="{SANS}" font-size="{size:g}" font-weight="650" letter-spacing="-2">{value}</text>',
        f'<text x="32" y="195" fill="{MUTED}" font-size="19">Problems solved</text>',
        f'<path d="M235 80V224M584 80V224" stroke="{RULE}"/>',
        difficulty_rows(solved, totals),
        f'<text x="610" y="89" font-weight="600" font-size="16" fill="{MUTED}">Global rank</text>',
        f'<text x="608" y="130" font-family="{SANS}" font-size="{rank_size:g}" font-weight="650" letter-spacing="-1">{rank_label}</text>',
        f'<text x="610" y="160" font-size="16" fill="{MUTED}">Best streak</text>',
        f'<text x="830" y="160" text-anchor="end" font-size="17" font-weight="600">{metric(calendar.get("max_streak"))} days</text>',
        f'<text x="610" y="186" font-size="16" fill="{MUTED}">Active days</text>',
        f'<text x="830" y="186" text-anchor="end" font-size="17" font-weight="600">{metric(calendar.get("active_days"))}</text>',
        f'<g transform="translate(610 218)" stroke="{BLUE}" stroke-width="1.5" stroke-linejoin="round" fill="none">',
        '<path d="M3-3l-2 8 6-3 6 3-1-8"/><circle cx="7" cy="-7" r="6.5"/><path d="M4-7l2 2 4-4"/></g>',
        (f'<g><title>{escape(label)}</title><text x="636" y="218" font-size="15" font-weight="600" '
        f'fill="{BLUE}">{escape(short_label)}</text></g></g>'),
        close_svg(),
    ])


def main() -> None:
    data = json.loads((ROOT / "data" / "leetcode.json").read_text(encoding="utf-8"))
    svg = build_svg(data, static=os.environ.get("STATIC") == "1")
    (ROOT / "leetcode-card.svg").write_text(svg, encoding="utf-8")
    print(f"wrote leetcode-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
