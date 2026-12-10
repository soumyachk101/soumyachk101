"""Generate the engineering dossier with python scripts/make_info_card.py.

[INPUT]: Reads totals and streaks from data/contributions.json. Accepts STATIC=1.
[OUTPUT]: Writes info-card.svg at the profile root.
[POS]: Supplies the profile artwork workflow with the identity, medal, and ship log.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from string import Template

DOSSIER = Template("""<svg xmlns="http://www.w3.org/2000/svg" width="860" height="286" viewBox="0 0 860 286" role="img" aria-label="Soumya Chakraborty: Engineering Dossier" text-rendering="geometricPrecision" shape-rendering="geometricPrecision">
  <title>Soumya Chakraborty: Engineering Dossier</title>
  <style>
    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: #f3f4f6; -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; }
    .label, .technical { font-family: 'SF Mono', ui-monospace, 'Cascadia Mono', Menlo, Consolas, monospace; }
    .label { font-size: 10px; letter-spacing: 1px; font-weight: 600; fill: #a1a9b8; }
    .lead { font-size: 15px; font-weight: 600; }
    .detail { font-size: 13px; fill: #a1a9b8; }
    .technical { font-size: 11px; fill: #a1a9b8; }
    @media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
  </style>
  <defs>
    <linearGradient id="plate" x2="0%" y2="100%"><stop stop-color="#151820"/><stop offset="1" stop-color="#0c0e12"/></linearGradient>
    <linearGradient id="medal" x1="0%" y1="0%" x2="100%" y2="85%"><stop stop-color="#efe3cf"/><stop offset=".55" stop-color="#e0cfb4"/><stop offset="1" stop-color="#a69377"/></linearGradient>
  </defs>
  <rect x=".5" y=".5" width="859" height="285" rx="6" fill="url(#plate)" stroke="#373f52"/>
  <g class="label">
    <text class="label" x="24" y="25">ENGINEERING DOSSIER</text>
    <text class="label" x="836" y="25" text-anchor="end">PROFILE &amp; ARCHITECTURE SPEC</text>
  </g>
  <path d="M24 38.5H836 M325.5 53V266 M579.5 53V266 M344 155.5H836" fill="none" stroke="#373f52"/>
  <text x="24" y="67" class="label">IDENTITY</text>
  <text x="23" y="98" font-size="25" font-weight="700">Soumya Chakraborty</text>
  <text x="24" y="122" class="detail">B.Tech CSE · Kolkata, IN</text>
  <text x="24" y="143" class="technical">soumyachakraborty.dev</text>

  <path d="M24.5 162.5H295.5L307.5 174.5V263.5H24.5Z" fill="#151820" stroke="#4a443d"/>
  <g transform="translate(59 204)" aria-hidden="true">
    <path d="m-13 11-6 28 12-7 6 6 4-26m0-2 7 27 5-7 10 2-11-26" fill="#595043" stroke="#a69377" stroke-width="1.2" stroke-linejoin="round"/>
    <path d="m0-24 20 11v23L0 22l-20-12v-23Z" fill="url(#medal)"/>
    <path d="m0-18 15 8V8L0 17l-15-9v-18Z" fill="#191d27"/>
    <path d="M0-13 3-3 11 0 3 3 0 12-3 3-11 0-3-3Z" fill="#efe3cf"/>
  </g>
  <text x="95" y="184" class="label" style="fill:#e0cfb4">DEEPMIND × CLOUD '26</text>
  <text x="94" y="209" font-size="19" font-weight="700" fill="#efe3cf" style="fill:#efe3cf">Regional Finalist</text>
  <text x="95" y="231" class="detail">DrishtiNet · 10 City Buildathons</text>
  <text x="95" y="250" class="technical">Nov 28, 2026 · Pitch Showcase</text>

  <g transform="translate(347 0)">
    <text y="68" class="label">LANGUAGES</text>
    <text y="96" class="lead">Rust · TypeScript · Swift</text>
    <text y="118" class="detail">Python · Go / C++ · SQL</text>
    <text y="138" class="technical">macOS · Linux · Windows</text>
    <text y="182" class="label">ENGINEERING FOCUS</text>
    <text y="210" class="lead">Multi-Agent Orchestration</text>
    <text y="232" class="detail">Deterministic Static Analysis</text>
    <text y="252" class="technical">Attack-Path Risk &amp; x402 Vaults</text>
  </g>
  <g transform="translate(602 0)">
    <text y="68" class="label">RUNTIMES &amp; SYNC</text>
    <text y="96" class="lead">Hydra · GPUI · Tauri v2</text>
    <text y="118" class="detail">Loro CRDT · SQLite Local-First</text>
    <text y="138" class="technical">Parallel Git Worktree Isolation</text>
    <text y="182" class="label">SHIP LOG &amp; TELEMETRY</text>
    <text y="210" class="lead">FusioniX '26 Joint Winner</text>
    <text y="232" class="detail">Credow · Algorand track</text>
    <text y="252" class="technical">$activity</text>
  </g>
</svg>
""")


def get_live_activity(root_dir: str) -> tuple[int | None, int | None]:
    try:
        with (Path(root_dir) / "data" / "contributions.json").open(encoding="utf-8") as source:
            data = json.load(source)
    except (OSError, ValueError):
        return None, None
    if not isinstance(data, dict):
        return None, None

    def count(key: str) -> int | None:
        try:
            return int(data[key])
        except (KeyError, TypeError, ValueError, OverflowError):
            return None

    total = count("total")
    current = count("current_streak")
    return total, current if current is not None else count("longest_streak")


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    total, streak = get_live_activity(str(root))
    figures = []
    if total is not None:
        figures.append(f"{total:,} contributions")
    if streak is not None:
        figures.append(f"{streak}d streak")
    activity = " · ".join(figures) or "Activity unavailable"
    output = root / "info-card.svg"
    output.write_text(DOSSIER.substitute(activity=activity), encoding="utf-8")
    mode = "static" if os.environ.get("STATIC") == "1" else "animated"
    print(f"wrote {output.name} (860x286, {mode})")


if __name__ == "__main__":
    main()
