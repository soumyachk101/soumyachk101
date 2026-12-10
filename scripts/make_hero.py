"""Generate the profile hero with python scripts/make_hero.py.

[INPUT]: Read GitHub and LeetCode snapshots from data/. STATIC=1 disables motion.
[OUTPUT]: Write hero-sc.svg at the profile root.
[POS]: Pair the profile metrics with the engraved graphite SC monogram.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
from pathlib import Path
from string import Template


HERO = Template("""<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" id="still"
     width="860" height="308" viewBox="0 0 860 308"
     role="img" aria-label="Soumya Chakraborty: Systems &amp; AI Engineer"
     text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Soumya Chakraborty: Systems &amp; AI Engineer</title>
  <desc>Soumya builds multi-agent runtimes, deterministic PR analyzers, and attack-path security graphs in Kolkata. Curved grooves catch the light across the metal SC monogram. Profile figures: $summary</desc>
  <defs>
    <radialGradient id="ground" cx="78%" cy="35%" r="78%">
      <stop stop-color="#20252d"/>
      <stop offset=".65" stop-color="#12151c"/>
      <stop offset="1" stop-color="#0c0e12"/>
    </radialGradient>
    <linearGradient id="face" x1=".08" y1=".1" x2=".92" y2=".9">
      <stop stop-color="#434e5e"/>
      <stop offset=".22" stop-color="#bdcbd0"/>
      <stop offset=".37" stop-color="#75848b"/>
      <stop offset=".51" stop-color="#39414c"/>
      <stop offset=".72" stop-color="#ab9a83"/>
      <stop offset=".83" stop-color="#ded2b9"/>
      <stop offset="1" stop-color="#606975"/>
    </linearGradient>
    <linearGradient id="rim" x1=".1" y1="0" x2=".8" y2="1">
      <stop stop-color="#efe3cf"/>
      <stop offset=".44" stop-color="#e0cfb4"/>
      <stop offset=".72" stop-color="#756c60"/>
      <stop offset="1" stop-color="#c3b59f"/>
    </linearGradient>
    <path id="sc" d="M122 21L106 44H73C54 44 45 49 45 58
      C45 65 51 69 65 72L83 76C105 81 116 91 116 110
      C116 137 94 155 60 155H4L20 132H60C78 132 87 126 87 116
      C87 109 81 105 67 102L48 98C25 93 16 82 16 64
      C16 38 39 21 74 21Z
      M244 4L228 27H199C167 27 147 53 147 85
      C147 107 160 119 182 119H226L210 142H179
      C142 142 118 122 118 88C118 43 153 8 199 8H219Q234 8 244 4Z"/>
    <clipPath id="letter-face"><use xlink:href="#sc"/></clipPath>
    <path id="grooves" d="$grooves"/>
    <path id="c-edge" d="M118 88C118 43 153 8 199 8H219Q234 8 244 4L228 27"/>
    <mask id="edge-only" maskUnits="userSpaceOnUse" x="114" y="1" width="134" height="91">
      <use xlink:href="#c-edge" fill="none" stroke="white" stroke-width="2.6"/>
    </mask>
    <linearGradient id="reflection">
      <stop stop-color="#fff8eb" stop-opacity="0"/>
      <stop offset=".52" stop-color="#fff8eb"/>
      <stop offset="1" stop-color="#fff8eb" stop-opacity="0"/>
    </linearGradient>
    <style>
      :root:target * { animation: none !important; }
      text { font-family: -apple-system, BlinkMacSystemFont, 'SF Pro Display', 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; }
      .mono { font-family: 'SF Mono', ui-monospace, 'Cascadia Mono', Menlo, Consolas, monospace; }
      .caption { fill: #a1a9b8; font-size: 10.5px; letter-spacing: .45px; }
      .count { fill: #f3f4f6; font-size: 25px; font-weight: 600; }
$reflection_style    </style>
  </defs>
  <rect x=".5" y=".5" width="859" height="307" rx="6" fill="url(#ground)" stroke="#373f52"/>
  <text x="36" y="41" class="mono caption">KOLKATA, IN · UTC+5:30</text>
  <text x="824" y="41" class="mono caption" text-anchor="end" style="fill:#e0cfb4">OPEN FOR SYSTEMS &amp; DEVTOOLS</text>

  <text x="33" y="114" fill="#f3f4f6" font-size="50" font-weight="700" letter-spacing="-1.8">Soumya Chakraborty</text>
  <text x="36" y="152" fill="#c8cdd5" font-size="16">
    <tspan x="36">Systems engineer building multi-agent runtimes,</tspan>
    <tspan x="36" dy="24">deterministic PR analyzers, and attack-path security graphs.</tspan>
  </text>

  <path d="M36 210.5H520" stroke="#373f52"/>
  <g class="mono">
    <text x="35" y="249" class="count" style="fill:#e0cfb4">$total</text>
    <text x="176" y="249" class="count">$streak</text>
    <text x="291" y="249" class="count">$solved</text>
    <text x="429" y="249" class="count">$active_days</text>
    <g class="caption">
      <text x="36" y="272">12M CONTRIBUTIONS</text>
      <text x="177" y="272">$streak_label</text>
      <text x="292" y="272">LC SOLVED · $hard HARD</text>
      <text x="430" y="272">LC ACTIVE DAYS</text>
    </g>
  </g>

  <g transform="translate(547 69) scale(1.12)" aria-hidden="true" stroke-linejoin="round">
    <use xlink:href="#sc" transform="translate(7 10)" fill="#151820" stroke="#494e57"/>
    <use xlink:href="#sc" transform="translate(4 6)" fill="#353942" stroke="#646973"/>
    <use xlink:href="#sc" fill="url(#face)" stroke="url(#rim)" stroke-width="2.2"/>
    <g clip-path="url(#letter-face)" fill="none">
      <g class="face-light">
        <path d="M-89 -8h66l-57 180h-66Z" fill="url(#reflection)" opacity=".7"/>
        <path d="M-19 -8h3l-57 180h-3Z" fill="#fff8eb" opacity=".46"/>
      </g>
      <use xlink:href="#grooves" transform="translate(0 .85)" stroke="#ddd6ca" stroke-opacity=".35" stroke-width=".65"/>
      <use xlink:href="#grooves" stroke="#282c34" stroke-opacity=".84" stroke-width=".9"/>
    </g>
    <use xlink:href="#c-edge" fill="none" stroke="#e0cfb4" stroke-width="1.65"/>
    <g mask="url(#edge-only)">
      <rect class="reflection" x="59" y="1" width="48" height="91" fill="url(#reflection)"/>
    </g>
  </g>
</svg>
""")


REFLECTION_STYLE = """      @media (prefers-reduced-motion: no-preference) {
        .face-light { animation: face-pass 2.8s cubic-bezier(.77,0,.175,1) .16s 1; }
        .reflection { animation: edge-pass 1.15s linear 1.15s 1; }
        @keyframes face-pass {
          from { transform: translateX(0); }
          to { transform: translateX(397px); }
        }
        @keyframes edge-pass {
          from { transform: translateX(0); }
          to { transform: translateX(195px); }
        }
      }
"""


def engraving_curves() -> str:
    return " ".join(
        f"M-24 {108 + y}C42 {105 + y} 48 {12 + y} 125 {12 + y}"
        f"S217 {43 + y} 260 {y - 13}"
        for y in range(-108, 181, 5)
    )


def read_snapshot(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as stream:
            snapshot = json.load(stream)
    except (OSError, ValueError):
        return {}
    return snapshot if isinstance(snapshot, dict) else {}


def count(data: dict, key: str) -> int | None:
    value = data.get(key)
    return value if type(value) is int and value >= 0 else None


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    github = read_snapshot(root / "data" / "contributions.json")
    leetcode = read_snapshot(root / "data" / "leetcode.json")
    solved_counts = leetcode.get("solved") or {}

    total = count(github, "total")
    streak = count(github, "current_streak")
    streak_kind = "active"
    if streak is None and count(github, "longest_streak") is not None:
        streak = count(github, "longest_streak")
        streak_kind = "longest"
    solved = count(solved_counts, "All") if isinstance(solved_counts, dict) else None
    hard = count(solved_counts, "Hard") if isinstance(solved_counts, dict) else None
    calendar = leetcode.get("calendar")
    active_days = count(calendar, "active_days") if isinstance(calendar, dict) else None

    summary = [
        f"{total:,} contributions in 12 months" if total is not None else "contribution count unavailable",
        f"a {streak}-day {streak_kind} streak" if streak is not None else "active streak unavailable",
        f"{solved} LeetCode problems" if solved is not None else "LeetCode total unavailable",
    ]
    if hard is not None:
        summary[-1] += f" including {hard} Hard"
    else:
        summary[-1] += " (Hard count unavailable)"

    summary.append(f"{active_days} active LeetCode days" if active_days is not None else "active days unavailable")
    svg = HERO.substitute(
        summary=", ".join(summary) + ".",
        total=f"{total:,}" if total is not None else "—",
        streak=f"{streak}d" if streak is not None else "—",
        streak_label=f"{streak_kind.upper()} STREAK",
        solved=solved if solved is not None else "—",
        hard=hard if hard is not None else "—",
        active_days=active_days if active_days is not None else "—",
        grooves=engraving_curves(),
        reflection_style="" if os.environ.get("STATIC") == "1" else REFLECTION_STYLE,
    )
    (root / "hero-sc.svg").write_text(svg, encoding="utf-8")
    print("wrote hero-sc.svg (860x308)")


if __name__ == "__main__":
    main()
