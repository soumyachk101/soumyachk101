"""Draw a LeetCode dial with a brushed bezel and three difficulty scales.

[INPUT]: data/leetcode.json supplies solved counts, problem totals, activity and badges.
[OUTPUT]: Writes leetcode-card.svg. STATIC=1 omits the single reflection on the dial.
[POS]: The dial compares the mix of solved problems. Each scale compares one tier to its catalog.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import math
import os
import re
from html import escape
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
W, H = 860, 256
LC = {"Easy": P("steel_hi"), "Medium": P("champagne"), "Hard": P("garnet_hi")}
GLINT = """
@media (prefers-reduced-motion: no-preference) {
  .reflection { animation: turn 1.3s cubic-bezier(.2,.6,.3,1); }
  @keyframes turn { from { transform: rotate(-85deg); } to { transform: rotate(275deg); } }
}
"""
DIAL = f"""
<linearGradient id="metal" x2=".78" y2=".93">
  <stop stop-color="#487391"/><stop offset=".13" stop-color="#d7f6ff"/>
  <stop offset=".21" stop-color="#77a9c9"/><stop offset=".36" stop-color="#203041"/>
  <stop offset=".53" stop-color="#586b88"/><stop offset=".66" stop-color="#162c46"/>
  <stop offset=".85" stop-color="#b9dded"/><stop offset="1" stop-color="#607896"/>
</linearGradient>
<radialGradient id="dial" cx=".34" cy=".2" r=".8">
  <stop stop-color="#344f6c"/><stop offset=".55" stop-color="#15263a"/>
  <stop offset="1" stop-color="{P('chassis')}"/>
</radialGradient>
<radialGradient id="halo" cx=".15" cy=".46" r=".22" gradientTransform="translate(0 -1.38) scale(1 4)">
  <stop stop-color="#79e6fa" stop-opacity=".46"/><stop offset="1" stop-color="#437fb5" stop-opacity="0"/>
</radialGradient>
<radialGradient id="glint">
  <stop stop-color="#fff"/><stop offset=".17" stop-color="#b2fffa" stop-opacity=".8"/>
  <stop offset="1" stop-color="#6ebbf9" stop-opacity="0"/>
</radialGradient>
<linearGradient id="bevel" x2="0" y2="1">
  <stop stop-color="#ffffff" stop-opacity=".4"/><stop offset=".46" stop-color="#ffffff" stop-opacity=".05"/>
  <stop offset="1" stop-color="#09111c" stop-opacity=".28"/>
</linearGradient>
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


def solved_dial(solved: dict, total: str) -> str:
    summary = ", ".join(f"{name} {metric(solved.get(name))}" for name in LC)
    parts = [
        '<g transform="translate(130 128)" text-anchor="middle">',
        f'<title>Solved by difficulty: {summary}</title>',
        '<ellipse rx="124" ry="114" transform="rotate(-19)" fill="none" stroke="#8cb8cf" stroke-dasharray="1 5" opacity=".55"/>',
        '<circle cy="4" r="110" fill="#060910" opacity=".6"/>',
        '<circle r="109" fill="#0a1726" stroke="url(#metal)" stroke-width="4"/>',
        '<circle r="105" fill="url(#dial)" stroke="url(#metal)" stroke-width=".8"/>',
        '<circle r="98" fill="none" stroke="#d8eaff" stroke-width="7" stroke-dasharray="2 59.575" opacity=".82"/>',
        f'<circle r="99" fill="none" stroke="{P("muted")}" stroke-width="5" stroke-dasharray="1 4.184" opacity=".65"/>',
        f'<circle r="84" fill="none" stroke="{P("well")}" stroke-width="21"/>',
        ('<g class="reflection" transform="rotate(-85)">'
        '<path d="M-28 -102A106 106 0 0 1 28 -102" fill="none" stroke="#d5edff" stroke-width="1.6"/></g>'),
    ]
    counts = [solved.get(name) for name in LC]
    if all(type(n) is int and n >= 0 for n in counts) and sum(counts):
        circumference = 2 * math.pi * 84
        position = 0
        for name, color in LC.items():
            if not solved[name]:
                continue
            length = circumference * solved[name] / sum(counts)
            parts.append(
                f'<circle transform="rotate(-90)" r="84" fill="none" stroke="{color}" stroke-width="15" '
                f'stroke-dasharray="{length:.3f} {circumference:.3f}" stroke-dashoffset="{-position:.3f}"/>'
            )
            position += length
        parts.append('<circle r="84" fill="none" stroke="url(#bevel)" stroke-width="15"/>')
    size = min(58, 127 / (.62 * len(total)))
    parts.extend([
        '<circle r="72" fill="url(#dial)" stroke="url(#metal)" stroke-width="2"/>',
        '<path d="M-65-20A68 68 0 0 1 47-49Q-27-60-65-20Z" fill="#cbeaff" opacity=".13"/>',
        '<circle cx="-57" cy="-93" r="17" fill="url(#glint)"/>',
        '<path d="M-68-93Q-57-93-57-101Q-57-93-46-93Q-57-93-57-85Q-57-93-68-93Z" fill="#fff"/>',
        f'<text y="12" font-size="{size:.1f}" letter-spacing="-2" font-weight="700">{total}</text>',
        f'<text y="38" class="caption" fill="{P("muted")}">SOLVED</text>',
        '</g>',
    ])
    return "\n".join(parts)


def difficulty_rows(solved: dict, totals: dict) -> str:
    parts = []
    for i, (name, color) in enumerate(LC.items()):
        count, total = solved.get(name), totals.get(name)
        fraction = (min(1, count / total) if type(count) is int and count >= 0
                    and type(total) is int and total > 0 else None)
        progress = f"{fraction:.1%}" if fraction is not None else "N/A"
        y = 92 + 57 * i
        parts.extend([
            f'<g transform="translate(264 {y})">',
            f'<circle cx="5" cy="-6" r="4.5" fill="{color}"/>',
            f'<text x="19" font-weight="600" font-size="17">{name}</text>',
            (f'<text x="216" text-anchor="end" font-family="{MONO}" font-size="15">{metric(count)}'
            f'<tspan fill="{P("muted")}" font-size="14"> / {metric(total)}</tspan></text>'),
            f'<text x="294" text-anchor="end" font-family="{MONO}" font-size="14" fill="{color}">{progress}</text>',
            f'<rect y="11" width="294" height="8" rx="4" fill="{P("track")}" stroke="{P("rule_hi")}"/>',
        ])
        if fraction:
            parts.append(f'<rect y="11" width="{294 * fraction:.3f}" height="8" rx="4" fill="{color}"/>')
            parts.append(f'<rect y="11" width="{294 * fraction:.3f}" height="8" rx="4" fill="url(#bevel)"/>')
        parts.append("</g>")
    return "\n".join(parts)


def build_svg(data: dict, static: bool) -> str:
    solved = data.get("solved") or {}
    total_solved = solved.get("All")
    if total_solved is None and all(type(solved.get(name)) is int and solved[name] >= 0 for name in LC):
        total_solved = sum(solved[name] for name in LC)
    totals = data.get("totals") or {}
    calendar = data.get("calendar") or {}
    username = str(data.get("username") or "soumya-chk101")
    username = escape(username if len(username) <= 32 else username[:31] + "…")
    ranking = data.get("ranking")
    rank_label = f"#{ranking:,}" if ranking is not None else "N/A"
    rank_size = min(39, 220 / (.62 * len(rank_label)))
    label = pick_badge_label(data)
    short_label = label if len(label) <= 24 else label[:23] + "…"
    title = f"LeetCode: {metric(total_solved)} solved ({metric(solved.get('Hard'))} hard)"
    css = f".caption {{ font-family: {MONO}; font-size: 13px; font-weight: 600; letter-spacing: 1px; }}"
    return "\n".join([
        open_svg(W, H, title, extra_css=css + ("" if static else GLINT), extra_defs=DIAL),
        f'<desc>Ring segments show the solved mix. Each bar shows solved problems as a share of its tier. Rank {rank_label}.</desc>',
        chassis_rect(W, H, rx=14),
        '<rect x="1" y="1" width="858" height="254" rx="13" fill="url(#halo)"/>',
        f'<g font-family="{SANS}" fill="{P("ink")}">',
        solved_dial(solved, metric(total_solved)),
        (f'<path d="M275 28l-10 10 10 10m8-20 10 10-10 10" stroke="{P("champagne")}" '
        'stroke-linecap="round" stroke-linejoin="round" stroke-width="3" fill="none"/>'),
        '<text x="307" y="47" font-size="27" font-weight="680" letter-spacing="-.6">LeetCode</text>',
        f'<text x="830" y="44" text-anchor="end" font-family="{MONO}" fill="{P("muted")}" font-size="14">@{username}</text>',
        f'<path d="M584 70V227" stroke="{P("rule_hi")}"/>',
        difficulty_rows(solved, totals),
        f'<text x="610" y="89" class="caption" fill="{P("champagne")}">GLOBAL RANK</text>',
        f'<text x="608" y="130" font-size="{rank_size:g}" font-weight="660" letter-spacing="-1">{rank_label}</text>',
        f'<text x="610" y="160" font-size="16" fill="{P("muted")}">Best streak</text>',
        f'<text x="830" y="160" text-anchor="end" font-size="17" font-weight="600">{metric(calendar.get("max_streak"))} d</text>',
        f'<text x="610" y="186" font-size="16" fill="{P("muted")}">Active days</text>',
        f'<text x="830" y="186" text-anchor="end" font-size="17" font-weight="600">{metric(calendar.get("active_days"))}</text>',
        f'<g transform="translate(610 218)" stroke="{P("champagne")}" stroke-width="1.5" stroke-linejoin="round" fill="none">',
        '<path d="M3-3l-2 8 6-3 6 3-1-8"/><circle cx="7" cy="-7" r="6.5"/><path d="M4-7l2 2 4-4"/></g>',
        (f'<g><title>{escape(label)}</title><text x="636" y="218" font-size="15" font-weight="600" '
        f'fill="{P("champagne")}">{escape(short_label)}</text></g></g>'),
        close_svg(),
    ])


def main() -> None:
    data = json.loads((ROOT / "data" / "leetcode.json").read_text(encoding="utf-8"))
    svg = build_svg(data, static=os.environ.get("STATIC") == "1")
    (ROOT / "leetcode-card.svg").write_text(svg, encoding="utf-8")
    print(f"wrote leetcode-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
