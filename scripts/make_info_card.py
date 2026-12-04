"""Generate the Titanium & Champagne Asymmetric Engineering Dossier (info-card.svg).

Replaces uniform two-column tables with a structured 2-zone studio layout:
  - Left column: Core identity, focus, portal, and featured Buildathon distinction bay
  - Right 2x2 grid: Languages, Runtimes, Systems Focus, and Verified Ship Log

    python scripts/make_info_card.py
    STATIC=1 python scripts/make_info_card.py
"""

import json
import os
from html import escape

from theme import P, SANS, MONO, open_svg, close_svg, chassis_rect, plate_header

W = 860


def get_live_activity(root_dir: str) -> tuple[int, int]:
    contrib_path = os.path.join(root_dir, "data", "contributions.json")
    if os.path.exists(contrib_path):
        try:
            with open(contrib_path, "r", encoding="utf-8") as f:
                cdata = json.load(f)
            total = int(cdata.get("total", 12354))
            streak = int(cdata.get("current_streak", cdata.get("longest_streak", 247)))
            return total, streak
        except Exception:
            pass
    return 12354, 247


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    gh_total, gh_streak = get_live_activity(root_dir)

    bar_h = 34
    height = 286

    parts = [
        open_svg(W, height, "Soumya Chakraborty: Engineering Dossier"),
        chassis_rect(W, height, rx=6),
        plate_header(W, "ENGINEERING DOSSIER", "PROFILE & ARCHITECTURE SPEC", h=bar_h),
    ]

    # Left Zone: Identity & Featured Recognition Bay (x=22..314)
    lx, ly, lw, lh = 22, 48, 292, height - 66
    parts.append(f'<rect x="{lx}" y="{ly}" width="{lw}" height="{lh}" rx="4" fill="{P("surface")}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{lx + 16}" y="{ly + 24}" font-family="{MONO}" font-size="9.5" font-weight="600" '
        f'letter-spacing="0.8" fill="{P("subtle")}">IDENTITY</text>'
        f'<text x="{lx + 16}" y="{ly + 48}" font-family="{SANS}" font-size="18.5" font-weight="700" '
        f'fill="{P("ink")}">Soumya Chakraborty</text>'
        f'<text x="{lx + 16}" y="{ly + 68}" font-family="{SANS}" font-size="12.5" '
        f'fill="{P("muted")}">B.Tech CSE, 3rd Year · Kolkata, IN</text>'
        f'<text x="{lx + 16}" y="{ly + 88}" font-family="{MONO}" font-size="11" '
        f'fill="{P("steel_hi")}">soumyachakraborty.dev</text>'
    )
    parts.append(f'<line x1="{lx + 16}" y1="{ly + 104}" x2="{lx + lw - 16}" y2="{ly + 104}" stroke="{P("rule")}" stroke-width="1"/>')

    # Recessed featured honor sub-panel inside left column
    fx, fy, fw, fh = lx + 12, ly + 116, lw - 24, lh - 128
    parts.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="4" fill="{P("well")}" stroke="{P("champ_lo")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{fx + 12}" y="{fy + 20}" font-family="{MONO}" font-size="9" font-weight="700" '
        f'letter-spacing="0.6" fill="{P("champagne")}">DEEPMIND × CLOUD &#x27;26</text>'
        f'<text x="{fx + 12}" y="{fy + 41}" font-family="{SANS}" font-size="15" font-weight="700" '
        f'fill="{P("champ_hi")}">Regional Finalist</text>'
        f'<text x="{fx + 12}" y="{fy + 61}" font-family="{SANS}" font-size="12" '
        f'fill="{P("muted")}">DrishtiNet · 10 City Buildathons</text>'
        f'<text x="{fx + 12}" y="{fy + 80}" font-family="{MONO}" font-size="10" '
        f'fill="{P("subtle")}">Nov 28, 2026 · Pitch Showcase</text>'
    )

    # Right Zone: 2x2 Architectural Spec Grid (x=328..838)
    gx0 = 328
    cw = 248
    ch = 104
    cgap = 12
    tiles = [
        (
            "LANGUAGES", P("champagne"),
            "Rust · TypeScript · Swift",
            "Python · Go / C++ · SQL",
            "macOS · Linux · Windows",
        ),
        (
            "RUNTIMES & SYNC", P("steel_hi"),
            "Hydra · GPUI · Tauri v2",
            "Loro CRDT · SQLite Local-First",
            "Parallel Git Worktree Isolation",
        ),
        (
            "ENGINEERING FOCUS", P("sage_hi"),
            "Multi-Agent Orchestration",
            "Deterministic Static Analysis",
            "Attack-Path Risk & x402 Vaults",
        ),
        (
            "SHIP LOG & TELEMETRY", P("bronze"),
            "FusioniX '26 Joint Winner",
            "17x Shipped Hackathons in 2026",
            f"{gh_total:,} commits · {gh_streak}d streak",
        ),
    ]
    for idx, (lbl, accent, l1, l2, l3) in enumerate(tiles):
        col = idx % 2
        row = idx // 2
        tx = gx0 + col * (cw + cgap)
        ty = ly + row * (ch + cgap)
        parts.append(f'<rect x="{tx}" y="{ty}" width="{cw}" height="{ch}" rx="4" fill="{P("surface")}" stroke="{P("rule")}" stroke-width="1"/>')
        parts.append(
            f'<rect x="{tx + 14}" y="{ty + 15}" width="5" height="5" rx="1" fill="{accent}"/>'
            f'<text x="{tx + 25}" y="{ty + 21}" font-family="{MONO}" font-size="9.5" font-weight="600" '
            f'letter-spacing="0.8" fill="{P("subtle")}">{escape(lbl)}</text>'
            f'<text x="{tx + 14}" y="{ty + 46}" font-family="{SANS}" font-size="13.5" font-weight="600" fill="{P("ink")}">{escape(l1)}</text>'
            f'<text x="{tx + 14}" y="{ty + 67}" font-family="{SANS}" font-size="12.5" fill="{P("muted")}">{escape(l2)}</text>'
            f'<text x="{tx + 14}" y="{ty + 87}" font-family="{MONO}" font-size="10.5" fill="{P("subtle")}">{escape(l3)}</text>'
        )

    parts.append(close_svg())
    with open(os.path.join(root_dir, "info-card.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote info-card.svg ({W}x{height}, {'static' if static else 'animated'})")


if __name__ == "__main__":
    main()
