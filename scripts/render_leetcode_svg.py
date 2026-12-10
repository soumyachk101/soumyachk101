"""Render the LeetCode difficulty breakdown and activity card.

[INPUT]: Reads solved counts, problem totals, activity and badges from data/leetcode.json.
[OUTPUT]: Writes leetcode-card.svg at 860 by 214. STATIC=1 disables the segment animation.
[POS]: Profile card renderer. The medal renderer presents the individual earned badges.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
import re
from html import escape
from pathlib import Path

from theme import MONO, P, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
W, H = 860, 214
LC = {"Easy": P("steel"), "Medium": P("bronze"), "Hard": P("garnet")}


def pick_badge_label(d: dict) -> str:
    badges = d.get("badges") or []
    names = [b.get("displayName") or b.get("name") or "Badge" for b in badges]
    best_days = 0
    for name in names:
        match = re.search(r"\b(\d+)\s+Days?\s+Badge\b", name, re.I)
        if match:
            best_days = max(best_days, int(match.group(1)))
    if best_days:
        return f"{best_days} {'Day' if best_days == 1 else 'Days'} Badge"
    if names or (d.get("contest") or {}).get("badge"):
        return (d.get("contest") or {}).get("badge") or names[0]
    return "No badges earned" if d.get("badges") == [] else "Badges unavailable"


def metric(value: int | None) -> str:
    return str(value) if type(value) is int and value >= 0 else "—"


def solved_bar(solved: dict) -> str:
    parts = ['<g clip-path="url(#plot)" fill="none" stroke-width="14">',
             f'<path d="M40 158h200" stroke="{P("rule")}"/>']
    if any(solved.get(name) is None for name in LC):
        return "\n".join([*parts, "</g>"])
    total = sum(solved[name] for name in LC)
    x = 40.0
    separators = []
    for name, color in LC.items():
        if solved[name] <= 0:
            continue
        width = 200 * solved[name] / total
        if x > 40:
            separators.append(f'M{x:.2f} 151v14')
        parts.append(
            f'<path class="segment {name.lower()}" pathLength="100" stroke-dasharray="100 100" '
            f'd="M{x:.2f} 158h{width:.2f}" stroke="{color}"/>'
        )
        x += width
    if separators:
        parts.append(f'<path d="{" ".join(separators)}" stroke="{P("chassis2")}" stroke-width="2"/>')
    parts.append('</g>')
    return "\n".join(parts)


def difficulty_rows(solved: dict, totals: dict) -> str:
    parts = [f'<path d="M280.5 96.5H588m-307.5 49H588" stroke="{P("rule")}"/>']
    for i, (name, color) in enumerate(LC.items()):
        count, total = solved.get(name), totals.get(name)
        width = 304 * min(1, max(0, count / total)) if count is not None and total and total > 0 else 0
        y = 72 + 49 * i
        bar_y = y + 11.5
        parts.extend([
            f'<text x="281" y="{y}" class="tier">{name}</text>',
            f'<text x="585" y="{y}" text-anchor="end" class="count">{metric(count)}'
            f'<tspan class="note"> / {metric(total)}</tspan></text>',
            f'<path d="M281 {bar_y}H585" stroke="{P("rule")}" stroke-width="5"/>',
            f'<path d="M281 {bar_y}h{width:.2f}" stroke="{color}" stroke-width="5"/>',
        ])
    return "\n".join(parts)


def build_svg(data: dict, static: bool) -> str:
    solved = data.get("solved") or {}
    total_solved = solved.get("All")
    if total_solved is None and all(solved.get(name) is not None for name in LC):
        total_solved = sum(solved[name] for name in LC)
    totals = data.get("totals") or {}
    calendar = data.get("calendar") or {}
    username = escape(data.get("username", "soumya-chk101"))
    ranking = data.get("ranking")
    rank_label = f"Rank #{ranking:,}" if ranking is not None else "Rank —"
    active_days = calendar.get("active_days")
    label = pick_badge_label(data)
    short_label = label if len(label) <= 24 else label[:23] + "…"
    title = f"LeetCode Stats: {metric(total_solved)} solved ({metric(solved.get('Hard'))} Hard)"
    css = f"""
    text {{ font-family: {MONO}; }}
    .label {{ fill: {P("muted")}; font-size: 11px; font-weight: 600; letter-spacing: .65px; }}
    .tier {{ fill: {P("ink")}; font: 600 14px -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; }}
    .note {{ fill: {P("muted")}; font-size: 12px; }}
    .count {{ fill: {P("ink")}; font-size: 14px; font-weight: 600; }}
    """
    if not static:
        css += """
        @media (prefers-reduced-motion: no-preference) {
          .segment { animation: draw .65s both; }
          .medium { animation-delay: .2s; } .hard { animation-delay: .4s; }
        }
        @keyframes draw { from { stroke-dashoffset: 100; } to { stroke-dashoffset: 0; } }
        """
    defs = f"""
    <linearGradient id="plate" x2="0" y2="1"><stop stop-color="{P("surface")}"/><stop offset="1" stop-color="{P("chassis")}"/></linearGradient>
    <linearGradient id="well" x2="1" y2="0"><stop stop-color="#191d27"/><stop offset="1" stop-color="{P("chassis2")}"/></linearGradient>
    <clipPath id="plot"><rect x="40" y="151" width="200" height="14" rx="2"/></clipPath>
    """
    return "\n".join([
        open_svg(W, H, title, extra_css=css, extra_defs=defs),
        f'<rect x=".5" y=".5" width="{W-1}" height="{H-1}" rx="6" fill="url(#plate)" stroke="{P("rule_hi")}"/>',
        f'<path d="M1 38.5H859" stroke="{P("rule")}"/>',
        f'<path d="M21 26V16h3v10zm5 0V12h3v14zm5 0v-7h3v7z" fill="{P("steel_hi")}"/>',
        f'<text x="44" y="24" class="label" style="fill:{P("ink")}">LEETCODE TELEMETRY</text>',
        f'<text x="836" y="24" class="note" text-anchor="end">leetcode.com/u/{username}</text>',
        f'<path d="M19 56H244L259 71V195H19Z" fill="url(#well)" stroke="{P("rule_hi")}"/>',
        '<text x="39" y="75" class="label">SOLVED</text>',
        f'<text x="36" y="136" font-size="58" font-weight="700" letter-spacing="-3.5" fill="{P("ink")}">{metric(total_solved)}</text>',
        solved_bar(solved),
        f'<path d="M40.5 171v6m50-6v3m50-3v6m50-6v3m49-3v6" stroke="{P("subtle")}"/>',
        difficulty_rows(solved, totals),
        f'<path d="M611.5 56V195" stroke="{P("rule_hi")}"/>',
        '<text x="636" y="73" class="label">DAY MAX STREAK</text>',
        f'<text x="633" y="115" font-size="44" font-weight="600" letter-spacing="-2" fill="{P("champ_hi")}">{metric(calendar.get("max_streak"))}</text>',
        f'<g stroke="{P("champagne")}" stroke-linejoin="round">',
        '<path d="M640 137l-1 8 5-3 4 3 1-8" fill="#25221e"/>',
        f'<path d="M644 126l6 3v6l-6 4-6-4v-6z" fill="{P("champ_lo")}"/>',
        '<path d="m641 132 2 2 4-4" fill="none" stroke-width="1.3"/>',
        '</g>',
        f'<g><title>{escape(label)}</title><text x="659" y="139" font-size="12" fill="{P("champagne")}">{escape(short_label)}</text></g>',
        f'<path d="M635 152.5h201" stroke="{P("rule")}"/>',
        f'<text x="636" y="172" class="note">{rank_label}</text>',
        f'<text x="636" y="189" class="note">{metric(active_days)} active {"day" if active_days == 1 else "days"}</text>',
        close_svg(),
    ])


def main() -> None:
    data = json.loads((ROOT / "data" / "leetcode.json").read_text(encoding="utf-8"))
    svg = build_svg(data, static=os.environ.get("STATIC") == "1")
    (ROOT / "leetcode-card.svg").write_text(svg, encoding="utf-8")
    print(f"wrote leetcode-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
