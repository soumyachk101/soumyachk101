"""Render the GitHub streak graph and LeetCode calendar cards.

[INPUT]: Profile contribution, calendar and solved counts from data/*.json.
[OUTPUT]: render_card writes an SVG to out_path. main writes both profile cards.
[POS]: The profile-art workflow runs this script after fetching the local data.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
from html import escape

from theme import MONO, P, close_svg, open_svg

W, H = 860, 188


def _metric(metric: tuple, x: int, centered: bool) -> str:
    value, label, note = metric
    anchor = ' text-anchor="middle"' if centered else ""
    return f"""<g{anchor}>
  <text x="{x}" y="81" class="label">{escape(str(label).upper())}</text>
  <text x="{x if centered else x - 2}" y="127" fill="#f3f4f6" font-size="40" font-weight="600" letter-spacing="-2">{escape(str(value))}</text>
  <text x="{x}" y="{152 if centered else 153}" class="note">{escape(str(note))}</text>
</g>"""


def _commit_graph(current, longest, accent: str, accent_hi: str) -> str:
    try:
        current, longest = int(current), int(longest)
    except (ValueError, TypeError):
        return ""
    if longest <= 0:
        return ""

    # The fork is the track. Its colored extent measures current / longest streak.
    progress = min(1, max(0, current / longest))
    end = 240 + 117 * progress
    fork = "M240 95H264Q271 95 277 102L292 119Q297 125 306 125"
    parts = [
        f'<g><title>Current streak: {current} of {longest} days</title>',
        f'<path d="M222 125H360{fork}" fill="none" stroke="#373f52" stroke-width="2.5" stroke-linecap="round"/>',
        '<circle cx="222" cy="125" r="4" fill="#080a0d" stroke="#7d8799" stroke-width="2"/>',
    ]
    if progress > 0:
        parts.extend([
            f'<clipPath id="streak-progress"><rect x="233" y="86" width="{end - 233 + (7 if progress == 1 else 0):.2f}" height="48"/></clipPath>',
            '<g clip-path="url(#streak-progress)">',
            f'<path class="route" d="{fork}H357" fill="none" stroke="{accent_hi}" stroke-width="2.5" stroke-linecap="round"/>',
            f'<g fill="#080a0d" stroke="{accent}" stroke-width="2"><circle cx="240" cy="95" r="4"/><circle cx="307" cy="125" r="4"/></g>',
            f'<circle cx="357" cy="125" r="6" fill="#080a0d" stroke="{accent_hi}" stroke-width="2"/><circle cx="357" cy="125" r="2" fill="{accent_hi}"/>',
            '</g>',
        ])
    parts.append("</g>")
    return "\n".join(parts)


def render_card(
    out_path: str,
    hdr_left: str,
    hdr_right: str,
    left: tuple,
    center: tuple,
    right: tuple,
    accent: str,
    accent_hi: str,
    static: bool,
) -> None:
    calendar = hdr_left.upper().startswith("LEETCODE") or os.path.basename(out_path) == "leetcode-streak.svg"
    title = f"{hdr_left}: {center[0]} {center[1]}"
    value, label, note = center
    value = escape(str(value))
    label = escape(str(label).upper())
    note = escape(str(note))
    accent, accent_hi = escape(accent), escape(accent_hi)
    defs = '<linearGradient id="plate" x2="0" y2="1"><stop stop-color="#151820"/><stop offset="1" stop-color="#0c0e12"/></linearGradient>'
    if calendar:
        defs += '<linearGradient id="leaf" x2="0" y2="1"><stop stop-color="#25221e"/><stop offset="1" stop-color="#191612"/></linearGradient>'

    css = f"""
    text {{ font-family: {MONO}; }}
    .label {{ fill: #a1a9b8; font-size: 11px; font-weight: 600; letter-spacing: .65px; }}
    .note {{ fill: #a1a9b8; font-size: 12px; }}"""
    if not static:
        selector, length = (".page-rule", 140) if calendar else (".route", 160)
        css += f"""
    {selector} {{ stroke-dasharray: {length}; }}
    @media (prefers-reduced-motion: no-preference) {{ {selector} {{ animation: trace .9s .1s both; }} }}
    @keyframes trace {{ from {{ stroke-dashoffset: {length}; }} to {{ stroke-dashoffset: 0; }} }}"""

    parts = [
        open_svg(W, H, title, extra_css=css, extra_defs=defs),
        '<rect x=".5" y=".5" width="859" height="187" rx="6" fill="url(#plate)" stroke="#373f52"/>',
        '<path d="M1 38.5H859" stroke="#242936"/>',
    ]
    if calendar:
        parts.append(f"""<g fill="none" stroke="{accent}" stroke-linecap="round" stroke-width="1.5">
  <rect x="20.5" y="14.5" width="14" height="12" rx="2"/><path d="M24 12v5m7-5v5m-10 2h13"/>
</g>""")
    else:
        parts.append(f"""<g fill="none" stroke="{accent_hi}" stroke-width="1.5">
  <path d="M23 13v14m0-6c0-4 8-1 8-7"/>
  <circle cx="23" cy="13" r="2" fill="#151820"/><circle cx="31" cy="13" r="2" fill="#151820"/><circle cx="23" cy="27" r="2" fill="#151820"/>
</g>""")

    parts.extend([
        f'<text x="44" y="24" class="label" style="fill:#f3f4f6">{escape(hdr_left)}</text>',
        f'<text x="836" y="24" class="note" text-anchor="end">{escape(hdr_right)}</text>',
    ])
    if calendar:
        parts.extend([
            _metric(left, 141, centered=True),
            f"""<path d="M277.5 61V162m305-101v101" stroke="#242936"/>
<g stroke-linejoin="round">
  <path d="M340 63H520V153Q520 163 508 167L364 165Q352 165 344 159Z" fill="#151820" stroke="#373f52"/>
  <path d="M345 61H515V147Q515 154 506 159L361 157Q349 157 349 150Z" fill="#25221e" stroke="#595043"/>
  <path d="M351 58H509V136L494 151H351Z" fill="url(#leaf)" stroke="#93836b"/>
  <path d="M494 151V136H509" fill="#595043" stroke="#93836b"/>
  <path d="M362 77H498" stroke="#595043"/>
  <path class="page-rule" d="M362 77H498" stroke="{accent}" stroke-width="2"/>
  <path d="M377 53v11m106-11v11" stroke="#0c0e12" stroke-width="7" stroke-linecap="round"/>
  <path d="M377 53v11m106-11v11" stroke="{accent}" stroke-width="3" stroke-linecap="round"/>
</g>
<g text-anchor="middle">
  <text x="430" y="119" fill="{accent_hi}" font-size="44" font-weight="700" letter-spacing="-3">{value}</text>
  <text x="430" y="143" class="label" style="fill:{accent}">{label}</text>
  <text x="430" y="180" class="note">{note}</text>
</g>""",
            _metric(right, 714, centered=True),
        ])
    else:
        parts.extend([
            f"""<path d="M19 56H369L385 72V168H19Z" fill="#080a0d" stroke="#373f52"/>
<text x="37" y="80" class="label" style="fill:{accent_hi}">{label}</text>
<text x="33" y="133" fill="#f3f4f6" font-size="58" font-weight="700" letter-spacing="-3">{value}</text>
<text x="37" y="155" class="note">{note}</text>""",
            _commit_graph(center[0], right[0], accent, accent_hi),
            '<path d="M616.5 68V155" stroke="#242936"/>',
            _metric(left, 411, centered=False),
            _metric(right, 641, centered=False),
        ])
    parts.append(close_svg())
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote {os.path.basename(out_path)} ({W}x{H})")


def _count(data: dict, key: str, *, grouped: bool = False) -> str:
    value = data.get(key)
    if value is None:
        return "—"
    return f"{value:,}" if grouped else str(value)


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)

    contrib_path = os.path.join(root_dir, "data", "contributions.json")
    if os.path.exists(contrib_path):
        with open(contrib_path, encoding="utf-8") as f:
            gh = json.load(f)
        best_count = _count(gh.get("best_day") or {}, "count")
        render_card(
            os.path.join(root_dir, "streak-card.svg"),
            "GITHUB SHIPPING VELOCITY",
            f"@{gh.get('username', 'soumyachk101')}",
            (_count(gh, "total", grouped=True), "total contributions", "last 12 months"),
            (_count(gh, "current_streak"), "day current streak", "daily active shipping"),
            (_count(gh, "longest_streak"), "day longest streak", f"best day {best_count} contributions"),
            P("sage"),
            P("sage_hi"),
            static,
        )

    with open(os.path.join(root_dir, "data", "leetcode.json"), encoding="utf-8") as f:
        lc = json.load(f)
    calendar = lc.get("calendar") or {}
    solved = lc.get("solved") or {}
    render_card(
        os.path.join(root_dir, "leetcode-streak.svg"),
        "LEETCODE CADENCE",
        f"leetcode.com/u/{lc.get('username', 'soumya-chk101')}",
        (_count(calendar, "active_days"), "total active days", "on leetcode"),
        (_count(calendar, "max_streak"), "day max streak", "consistent problem solving"),
        (_count(solved, "All"), "problems solved", f"{_count(solved, 'Hard')} hard · {_count(solved, 'Medium')} med"),
        P("champagne"),
        P("champ_hi"),
        static,
    )


if __name__ == "__main__":
    main()
