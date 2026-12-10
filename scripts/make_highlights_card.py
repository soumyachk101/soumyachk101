"""Generate the engineering highlights panel with local GitHub and LeetCode data.

[INPUT]: Reads data/contributions.json and data/leetcode.json.
[OUTPUT]: Writes highlights-card.svg in the profile root.
[POS]: The profile art workflow invokes this script after fetching both datasets.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
from pathlib import Path
from string import Template


PANEL = Template("""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="290" viewBox="0 0 860 290" role="img" aria-label="Engineering Highlights: Systems, Awards &amp; Telemetry" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Engineering Highlights: Systems, Awards &amp; Telemetry</title>
  <style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: #f3f4f6; -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }
    .label, .metric { font-family: 'SF Mono', ui-monospace, 'Cascadia Mono', Menlo, Consolas, monospace; }
    .label { font-size: 10px; font-weight: 600; letter-spacing: .8px; fill: #a1a9b8; }
    .name { font-size: 18px; font-weight: 700; }
    .note { font-size: 13px; }
    .secondary { font-size: 12.5px; fill: #a1a9b8; }
    .metric { font-size: 19px; font-weight: 700; }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
  </style>
  <defs>
    <linearGradient id="plate" x2="0%" y2="100%"><stop stop-color="#151820"/><stop offset="1" stop-color="#0c0e12"/></linearGradient>
    <linearGradient id="signal" x2="100%" y2="0%"><stop stop-color="#263342"/><stop offset="1" stop-color="#151820"/></linearGradient>
  </defs>
  <rect x=".5" y=".5" width="859" height="289" rx="6" fill="url(#plate)" stroke="#373f52"/>
  <text x="24" y="29" font-size="20" font-weight="700">ENGINEERING HIGHLIGHTS</text>
  <text x="836" y="27" text-anchor="end" class="label">SYSTEMS · AWARDS · TELEMETRY</text>
  <path d="M24 41.5H836" stroke="#373f52"/>
  <path d="M20.5 52.5H493.5l9 9v42H20.5Z" fill="url(#signal)" stroke="#435667"/>
  <path d="M22 162.5H503 M22 219.5H503 M521.5 52V272" fill="none" stroke="#373f52"/>

  <g aria-hidden="true" stroke-linecap="round" stroke-linejoin="round" fill="none">
    <g transform="translate(42 78)">
      <path d="M-10 0h5c5 0 6-10 11-10h5M-6 0H11M-5 0c5 0 6 10 11 10h5" stroke="#9cb8d1" stroke-width="1.8"/>
      <path d="m-12-4 4 4-4 4-4-4Z" fill="#c5d7e5"/>
      <path d="M9-13h6v6H9Zm0 10h6v6H9Zm0 10h6v6H9Z" fill="#9cb8d1"/>
    </g>
    <g transform="translate(42 136)" stroke="#a1a9b8" stroke-width="1.6">
      <ellipse rx="16" ry="7" transform="rotate(-34)"/>
      <circle r="3.5" fill="#a1a9b8" stroke="none"/><circle cx="11" cy="-9" r="2.7" fill="#f3f4f6" stroke="none"/>
    </g>
    <g transform="translate(42 193)" stroke="#a1a9b8" stroke-width="1.6">
      <path d="m-13-5 13-7 13 7L0 2Zm0 6L0 8l13-7m-26 6L0 14l13-7"/>
    </g>
    <g transform="translate(42 249)" stroke="#a1a9b8" stroke-width="1.6">
      <path d="M-8 8V-8m15 1v3c0 5-3 7-9 7h-5"/>
      <g fill="#151820"><circle cx="-8" cy="-9" r="3"/><circle cx="-8" cy="10" r="3"/><circle cx="7" cy="-8" r="3"/></g>
    </g>
  </g>

  <g transform="translate(70 0)">
    <text y="73" class="label" style="fill:#9cb8d1">MULTI-AGENT CLIENT</text>
    <text y="94" class="name">Ensembyte</text>
    <text y="131" class="label">DEVICE ENGINE</text>
    <text y="152" class="name">Orbit</text>
    <text y="188" class="label">WORKTREE MEMORY</text>
    <text y="209" class="name">SwarmAI</text>
    <text y="245" class="label">AI PR REVIEW</text>
    <text y="266" class="name">VERCODE</text>
  </g>
  <g transform="translate(235 0)">
    <text y="75" class="note">Swift ∞ Hydra parallel heads</text>
    <text y="93" class="secondary">GPUI + Loro CRDT across OS</text>
    <text y="133" class="note">Lightweight orchestration runtime</text>
    <text y="151" class="secondary">Drives Claude Code, Cursor &amp; Codex</text>
    <text y="190" class="note">Hybrid BM25 + dense n-gram</text>
    <text y="208" class="secondary">Shared recall across parallel worktrees</text>
    <text y="247" class="note">Deterministic static analysis</text>
    <text y="265" class="secondary">Semgrep &amp; ESLint + task-routed LLM</text>
  </g>

  <g transform="translate(543 0)">
    <text y="68" class="label">VERIFIED RECOGNITION</text>
    <text y="95" font-size="13.5" font-weight="600">Credow · FusioniX '26 Joint Winner</text>
    <text y="117" font-size="13.5" font-weight="600">DrishtiNet · DeepMind × Cloud '26 Finalist</text>
    <text y="143" class="secondary">ISRO BAH '26 · Hacktoberfest '26 · SWOC S7</text>
    <path d="M0 161.5H293" stroke="#373f52"/>
    <text y="184" class="label">LIVE TELEMETRY</text>
    <text y="208" class="metric">${gh_total}</text>
    <text y="225" class="secondary">Contributions</text>
    <text x="158" y="208" class="metric">${gh_streak}</text>
    <text x="158" y="225" class="secondary">${gh_streak_label}</text>
    <text y="253" class="metric">${lc_all}</text>
    <text y="270" class="secondary">LC solved</text>
    <text x="97" y="253" class="metric">${lc_hard}</text>
    <text x="97" y="270" class="secondary">Hard</text>
    <text x="187" y="253" class="metric">${lc_streak}</text>
    <text x="187" y="270" class="secondary">Max LC streak</text>
  </g>
</svg>
""")


def load_data(path: Path) -> dict:
    try:
        with path.open(encoding="utf-8") as source:
            data = json.load(source)
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def metric(value: object, suffix: str = "", *, grouped: bool = False) -> str:
    try:
        count = int(value)
    except (TypeError, ValueError, OverflowError):
        return "—"
    digits = f"{count:,}" if grouped else str(count)
    return digits + suffix


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    github = load_data(root / "data" / "contributions.json")
    leetcode = load_data(root / "data" / "leetcode.json")
    solved = leetcode.get("solved")
    calendar = leetcode.get("calendar")
    svg = PANEL.substitute(
        gh_total=metric(github.get("total"), grouped=True),
        gh_streak=metric(github.get("current_streak", github.get("longest_streak")), "d"),
        gh_streak_label="Current streak" if github.get("current_streak") is not None else "Longest streak",
        lc_all=metric(solved.get("All") if isinstance(solved, dict) else None),
        lc_hard=metric(solved.get("Hard") if isinstance(solved, dict) else None),
        lc_streak=metric(calendar.get("max_streak") if isinstance(calendar, dict) else None, "d"),
    )
    (root / "highlights-card.svg").write_text(svg, encoding="utf-8")
    print("wrote highlights-card.svg (860x290)")


if __name__ == "__main__":
    main()
