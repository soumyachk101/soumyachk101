"""Generate the profile hero with python scripts/make_hero.py.

[INPUT]: Read GitHub and LeetCode snapshots from data/. STATIC=1 disables motion.
[OUTPUT]: Write hero-sc.svg at the profile root.
[POS]: Combine profile metrics with the stacked graphite SC artwork.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
from pathlib import Path
from string import Template


HERO = Template("""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="308" viewBox="0 0 860 308"
     role="img" aria-label="Soumya Chakraborty: Systems &amp; AI Engineer"
     text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Soumya Chakraborty: Systems &amp; AI Engineer</title>
  <desc>Soumya builds multi-agent runtimes, deterministic PR analyzers, and attack-path security graphs in Kolkata. Three branching signal paths cross a stack of graphite plates beneath the SC monogram. Profile figures: $summary</desc>
  <defs>
    <linearGradient id="ground" x2="1" y2="0.3">
      <stop stop-color="#101318"/>
      <stop offset="0.62" stop-color="#12151c"/>
      <stop offset="1" stop-color="#1e232c"/>
    </linearGradient>
    <linearGradient id="silicon" x2="1" y2="1">
      <stop stop-color="#525863"/>
      <stop offset="0.5" stop-color="#343943"/>
      <stop offset="1" stop-color="#252a32"/>
    </linearGradient>
    <pattern id="field" width="14" height="14" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r="0.8" fill="#a1a9b8" opacity="0.23"/>
    </pattern>
    <style>
      text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Arial, sans-serif; }
      .mono { font-family: 'SF Mono', Menlo, Consolas, monospace; }
      .caption { fill: #b7beca; font-size: 10.5px; letter-spacing: 0.6px; }
      .count { fill: #f3f4f6; font-size: 27px; font-weight: 600; }
$entrance_style    </style>
  </defs>
  <rect x="0.5" y="0.5" width="859" height="307" rx="6" fill="url(#ground)" stroke="#373f52"/>
  <path d="M635 1H854Q859 1 859 6V302Q859 307 854 307H501Z" fill="url(#field)"/>
  <path d="M635 1L501 307" fill="none" stroke="#373f52" opacity="0.65"/>

  <g transform="translate(34 32)" fill="none" stroke="#f2ce92" stroke-width="1.6">
    <path d="M0 3H6L10 -1H16M6 3L10 7H16"/>
    <path d="M15 -3H19V1H15ZM15 5H19V9H15Z" fill="#f2ce92" stroke="none"/>
  </g>
  <text x="65" y="39" class="mono caption">KOLKATA, IN · UTC+5:30</text>
  <text class="identity" x="34" y="111" fill="#f3f4f6" font-size="49" font-weight="700" letter-spacing="-2.3">Soumya Chakraborty</text>
  <text x="36" y="149" fill="#c8cdd5" font-size="15.5">
    <tspan x="36">Systems engineer building multi-agent runtimes,</tspan>
    <tspan x="36" dy="23">deterministic PR analyzers, and attack-path security graphs.</tspan>
  </text>

  <path d="M36 204H523" stroke="#414753"/>
  <g class="mono">
    <text x="34" y="246" class="count" style="fill:#f2ce92">$total</text>
    <text x="172" y="246" class="count">$streak</text>
    <text x="287" y="246" class="count">$solved</text>
    <text x="406" y="246" class="count">$active_days</text>
    <g class="caption">
      <text x="36" y="271">12M CONTRIBUTIONS</text>
      <text x="173" y="271">$streak_label</text>
      <text x="288" y="271">LC · $hard Hard</text>
      <text x="407" y="271">LC ACTIVE DAYS</text>
    </g>
  </g>
  <g aria-hidden="true" stroke-linejoin="round">
    <path d="M580 191L703 133L830 191V200L706 259L580 201Z" fill="#11151b" stroke="#3f4651"/>
    <path d="M580 191L704 132L830 191L706 250Z" fill="#212630" stroke="#69717e"/>
    <path d="M594 187L706 240L815 188M608 178L721 231M625 170L737 224M641 163L753 216"
          fill="none" stroke="#373e4b"/>
    <path d="M580 163L704 104L830 163V173L706 232L580 173Z" fill="#13171e" stroke="#454c57"/>
    <path d="M580 163L704 104L830 163L706 222Z" fill="#303640" stroke="#737a86"/>
    <path d="M612 162L644 147L677 163L704 151L738 167L772 151M677 163V177L705 190L735 176"
          fill="none" stroke="#99a1ae" stroke-width="1.5"/>
    <path d="M580 135L704 76L830 135V145L706 204L580 145Z" fill="#1c2129" stroke="#68707b"/>
    <path d="M580 135L704 76L830 135L706 194Z" fill="url(#silicon)" stroke="#b3b6b9"/>
    <g fill="none" stroke="#838996" stroke-width="1.25">
      <path d="M591 135L623 120H638L654 112M608 143L630 133H651L662 127M660 162L677 154H700L716 146"/>
      <path d="M717 101L733 109H746L766 119M753 141L773 132H791"/>
    </g>
    <path d="M610 140L637 153L667 139L690 150L714 139M690 150V158L710 168H729L738 172M690 150L691 138L670 128"
          fill="none" stroke="#f2ce92" stroke-width="2.2"/>
    <g fill="#f2ce92">
      <ellipse cx="611" cy="140" rx="4" ry="2.3"/>
      <ellipse cx="738" cy="172" rx="4" ry="2.3"/>
      <ellipse cx="670" cy="128" rx="4" ry="2.3"/>
    </g>
    <path d="M659 115L704 94L751 116V128L706 149L659 127Z" fill="#171b23" stroke="#9198a2"/>
    <path d="M659 115L704 94L751 116L706 137Z" fill="#2a2f38" stroke="#d1c8ba"/>
    <g transform="matrix(.82 .39 -.68 .33 705 115)" fill="none" stroke-width="4" stroke-linecap="square" stroke-linejoin="miter">
      <path d="M-2 -18L-20 -18L-26 -12L-26 -3L-20 2L-4 2L-4 14L-10 20L-26 20" stroke="#f3f4f6"/>
      <path d="M26 -13L20 -19L4 -19L-2 -13L-2 13L4 19L20 19L26 13" stroke="#f2ce92"/>
    </g>
  </g>
  <g class="mono" text-anchor="end">
    <text x="826" y="39" class="caption" style="fill:#f2ce92">OPEN FOR SYSTEMS &amp; DEVTOOLS</text>
    <text x="826" y="284" class="caption">SC-26  //  SYSTEMS &amp; AI</text>
  </g>
</svg>
""")


ENTRANCE_STYLE = """      @media (prefers-reduced-motion: no-preference) {
        .identity { animation: settle .45s cubic-bezier(.22,1,.36,1) both; }
        @keyframes settle { from { transform: translateY(4px); } to { transform: none; } }
      }
"""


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
        entrance_style="" if os.environ.get("STATIC") == "1" else ENTRANCE_STYLE,
    )
    (root / "hero-sc.svg").write_text(svg, encoding="utf-8")
    print("wrote hero-sc.svg (860x308)")


if __name__ == "__main__":
    main()
