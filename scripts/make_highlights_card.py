"""Generate Architectural Engineering Highlights Bento (highlights-card.svg).

Structured 2-column executive layout:
  - Left 2x2 systems bays: Ensembyte, Orbit, SwarmAI, VERCODE
  - Right stack: Honors & Events summary + Verified Live Telemetry ledger

    python scripts/make_highlights_card.py
"""

import json
import os
from html import escape

from theme import P, MONO, SANS, open_svg, close_svg, chassis_rect, plate_header

W = 860


def read_telemetry(root_dir: str) -> tuple[int, int, int, int, int]:
    gh_total, gh_streak = 12354, 247
    c_path = os.path.join(root_dir, "data", "contributions.json")
    if os.path.exists(c_path):
        try:
            with open(c_path, encoding="utf-8") as f:
                gh = json.load(f)
            gh_total = int(gh.get("total", gh_total))
            gh_streak = int(gh.get("current_streak", gh.get("longest_streak", gh_streak)))
        except Exception:
            pass

    lc_all, lc_hard, lc_streak = 454, 89, 180
    l_path = os.path.join(root_dir, "data", "leetcode.json")
    if os.path.exists(l_path):
        try:
            with open(l_path, encoding="utf-8") as f:
                lc = json.load(f)
            lc_all = int(lc.get("solved", {}).get("All", lc_all))
            lc_hard = int(lc.get("solved", {}).get("Hard", lc_hard))
            lc_streak = int(lc.get("calendar", {}).get("max_streak", lc_streak))
        except Exception:
            pass

    return gh_total, gh_streak, lc_all, lc_hard, lc_streak


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    gh_total, gh_streak, lc_all, lc_hard, lc_streak = read_telemetry(root_dir)

    bar_h = 34
    height = 290

    parts = [open_svg(W, height, "Engineering Highlights: Systems, Awards & Telemetry")]
    parts.append(chassis_rect(W, height, rx=6))
    parts.append(plate_header(W, "ENGINEERING HIGHLIGHTS", "SYSTEMS · AWARDS · TELEMETRY", h=bar_h))

    # Left 2x2 Systems Grid (x=22..534)
    systems = [
        ("Ensembyte", "MULTI-AGENT CLIENT", P("champagne"), "Swift ∞ Hydra parallel heads", "GPUI + Loro CRDT across OS"),
        ("Orbit", "DEVICE ENGINE", P("steel_hi"), "Lightweight orchestration runtime", "Drives Claude Code, Cursor & Codex"),
        ("SwarmAI", "WORKTREE MEMORY", P("sage_hi"), "Hybrid BM25 + dense n-gram", "Shared recall across parallel worktrees"),
        ("VERCODE", "AI PR REVIEW", P("bronze"), "Deterministic static analysis", "Semgrep & ESLint + task-routed LLM"),
    ]
    sw, sh, gap = 248, 106, 12
    for idx, (name, role, acc, l1, l2) in enumerate(systems):
        col = idx % 2
        row = idx // 2
        sx = 22 + col * (sw + gap)
        sy = 48 + row * (sh + gap)
        parts.append(f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" rx="4" fill="{P("surface")}" stroke="{P("rule")}" stroke-width="1"/>')
        parts.append(
            f'<rect x="{sx + 14}" y="{sy + 15}" width="5" height="5" rx="1" fill="{acc}"/>'
            f'<text x="{sx + 25}" y="{sy + 21}" font-family="{MONO}" font-size="9" letter-spacing="0.7" fill="{P("subtle")}">{escape(role)}</text>'
            f'<text x="{sx + 14}" y="{sy + 46}" font-family="{SANS}" font-size="16" font-weight="700" fill="{P("ink")}">{escape(name)}</text>'
            f'<text x="{sx + 14}" y="{sy + 69}" font-family="{SANS}" font-size="12" fill="{P("muted")}">{escape(l1)}</text>'
            f'<text x="{sx + 14}" y="{sy + 88}" font-family="{SANS}" font-size="12" fill="{P("subtle")}">{escape(l2)}</text>'
        )

    # Right Stack: Top Recognition Summary + Bottom Telemetry Readout (x=544..838)
    rx, rw = 544, 294
    # Top Box: Recognition & Events
    parts.append(f'<rect x="{rx}" y="48" width="{rw}" height="122" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{rx + 14}" y="68" font-family="{MONO}" font-size="9.2" font-weight="600" '
        f'letter-spacing="0.8" fill="{P("subtle")}">VERIFIED RECOGNITION</text>'
        f'<text x="{rx + 14}" y="91" font-family="{SANS}" font-size="13" font-weight="600" fill="{P("champ_hi")}">'
        f'Credow · FusioniX &#x27;26 Joint Winner</text>'
        f'<text x="{rx + 14}" y="112" font-family="{SANS}" font-size="13" font-weight="600" fill="{P("garnet_hi")}">'
        f'DrishtiNet · DeepMind × Cloud &#x27;26 Finalist</text>'
        f'<line x1="{rx + 14}" y1="126" x2="{rx + rw - 14}" y2="126" stroke="{P("rule")}" stroke-width="0.9"/>'
        f'<text x="{rx + 14}" y="148" font-family="{MONO}" font-size="10.2" fill="{P("muted")}">'
        f'ISRO BAH &#x27;26 · Hacktoberfest &#x27;26 · SWOC S7</text>'
    )

    # Bottom Box: Telemetry Ledger
    parts.append(f'<rect x="{rx}" y="182" width="{rw}" height="90" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{rx + 14}" y="202" font-family="{MONO}" font-size="9.2" font-weight="600" '
        f'letter-spacing="0.8" fill="{P("subtle")}">LIVE TELEMETRY</text>'
        f'<text x="{rx + 14}" y="230" font-family="{MONO}" font-size="15" font-weight="700" fill="{P("sage_hi")}">'
        f'{gh_total:,}+ <tspan font-family="{SANS}" font-size="12" font-weight="500" fill="{P("muted")}">commits · </tspan>'
        f'<tspan fill="{P("ink")}">{gh_streak}d streak</tspan></text>'
        f'<text x="{rx + 14}" y="254" font-family="{MONO}" font-size="15" font-weight="700" fill="{P("steel_hi")}">'
        f'{lc_all} <tspan font-family="{SANS}" font-size="12" font-weight="500" fill="{P("muted")}">LC (</tspan>'
        f'<tspan fill="{P("garnet_hi")}">{lc_hard} Hard</tspan>'
        f'<tspan font-family="{SANS}" font-size="12" font-weight="500" fill="{P("muted")}">) · </tspan>'
        f'<tspan fill="{P("ink")}">{lc_streak}d max</tspan></text>'
    )

    parts.append(close_svg())
    with open(os.path.join(root_dir, "highlights-card.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote highlights-card.svg ({W}x{height})")


if __name__ == "__main__":
    main()
