"""Render a GitHub streak on a branch graph and a LeetCode streak on a folded leaf.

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
    width = 242 if centered else 198
    value_size = min(40, width / max(1, len(str(value)) * .62))
    note_size = min(12, width / max(1, len(str(note)) * .62))
    return f"""<g{anchor}>
  <text x="{x}" y="81" class="label">{escape(str(label).upper())}</text>
  <text x="{x if centered else x - 2}" y="127" fill="#f3f4f6" font-size="{value_size:g}" font-weight="600" letter-spacing="-2">{escape(str(value))}</text>
  <text x="{x}" y="{152 if centered else 153}" class="note" style="font-size:{note_size:.1f}px">{escape(str(note))}</text>
</g>"""


def _commit_graph(current, longest, accent: str, accent_hi: str) -> str:
    try:
        current, longest = int(current), int(longest)
    except (ValueError, TypeError):
        progress = None
        title = "Streak comparison unavailable"
    else:
        progress = min(1, max(0, current / longest)) if longest > 0 else 0
        title = f"Current streak: {current} of {longest} days"

    branch = "M208 124H224C236 124 240 97 253 97H281C294 97 300 124 312 124H358"
    highlight = ""
    if progress:
        highlight = f"""<clipPath id="streak-progress"><rect x="203" y="90" width="{5 + 150 * progress:.2f}" height="40"/></clipPath>
    <use href="#commit-branch" clip-path="url(#streak-progress)" color="{accent_hi}"/>"""
    return f"""<g><title>{title}</title>
  <text x="360" y="81" text-anchor="end" fill="#a1a9b8" font-size="9" letter-spacing=".6">CURRENT / LONGEST</text>
  <path d="M208 124H358" fill="none" stroke="#596273"/>
  <g color="#667181"><g id="commit-branch" fill="#080a0d" stroke="currentColor" stroke-width="1.8">
    <path d="{branch}" fill="none"/>
    <circle cx="208" cy="124" r="3"/><circle cx="253" cy="97" r="3.5"/>
    <circle cx="281" cy="97" r="3.5"/><circle cx="312" cy="124" r="3.5"/>
  </g></g>
  {highlight}
  <path d="M358 119l5 5-5 5-5-5Z" fill="#080a0d" stroke="{accent if progress == 1 else '#667181'}" stroke-width="1.8"/>
</g>"""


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
    value_size = min(46 if calendar else 58, (122 if calendar else 158) / max(1, len(str(value)) * .62))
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
    glint = ""
    if calendar and not static:
        css += """
    @media (prefers-reduced-motion: no-preference) {
      .leaf-glint { animation: leaf-glint .8s ease-out 1; }
      @keyframes leaf-glint {
        0% { transform: translateX(0); opacity: 0; }
        24%, 65% { opacity: .85; }
        100% { transform: translateX(111px); opacity: 0; }
      }
    }"""
        glint = f'<path class="leaf-glint" d="M364 76.5h21" opacity="0" stroke="{accent_hi}" stroke-width="2"/>'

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
  <path d="M342 62L511 65L520 155L357 166Q351 166 351 160Z" fill="#151820" stroke="#49443b"/>
  <path d="M348 60L514 62L512 154L352 159Z" fill="#29251e" stroke="#6f624e"/>
  <path d="M351 58H509V127L482 152H351Z" fill="url(#leaf)" stroke="#a9987c"/>
  <path d="M482 152Q487 143 484 127H509Z" fill="#51483a" stroke="#a9987c"/>
  <path d="M488 130h12m-12 4h8m-8 4h4" stroke="#82745e"/>
  <path d="M362 76.5H498" stroke="{accent}"/>
  {glint}
  <path d="M372 61h14m88 0h14" stroke="#080a0d" stroke-width="5" stroke-linecap="round"/>
  <path d="M375 61V54a4 4 0 0 1 8 0v7m94 0V54a4 4 0 0 1 8 0v7" fill="none" stroke="{accent}" stroke-width="2.5"/>
</g>
<g text-anchor="middle">
  <text x="430" y="121" fill="{accent_hi}" font-size="{value_size:g}" font-weight="700" letter-spacing="-3">{value}</text>
  <text x="417" y="143" class="label" style="fill:{accent}">{label}</text>
  <text x="430" y="180" class="note">{note}</text>
</g>""",
            _metric(right, 714, centered=True),
        ])
    else:
        parts.extend([
            f"""<path d="M19 56H369L385 72V168H19Z" fill="#080a0d" stroke="#373f52"/>
<text x="37" y="80" class="label" style="fill:{accent_hi}">{label}</text>
<text x="33" y="133" fill="#f3f4f6" font-size="{value_size:g}" font-weight="700" letter-spacing="-3">{value}</text>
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
        best_count = _count(gh.get("best_day") or {}, "count", grouped=True)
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
