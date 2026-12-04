"""Generate tiered architectural project cards and beveled action buttons.

Every project card uses the native 860px hardware plate width and uniform
typographic scale (20-23px display title, 13px body copy, 10px mono kicker)
so cards never scale out of proportion across GitHub or Markdown previews:
  - Flagship Split (860x228): Ensembyte with Hydra worktree DAG schematic
  - Honor Bezel Plates (860x176): DrishtiNet (attack-path graph) & Credow (x402 vault flow)
  - Engineering Strips (860x154): Veylqorix & VERCODE with horizontal pipeline schematics

    python scripts/make_project_cards.py
"""

import os
import textwrap
from html import escape

from theme import P, SANS, MONO, open_svg, close_svg, chassis_rect, plate_header

REPO_ICON = (
    "M2 2.5A2.5 2.5 0 0 1 4.5 0h8.75a.75.75 0 0 1 .75.75v12.5a.75.75 0 0 1-.75.75h-2.5a.75.75 0 0 1 0-1.5h1.75"
    "v-2h-8a1 1 0 0 0-.714 1.7.75.75 0 1 1-1.072 1.05A2.495 2.495 0 0 1 2 11.5Zm10.5-1h-8a1 1 0 0 0-1 1v6.708"
    "A2.486 2.486 0 0 1 4.5 9h8ZM5 12.25a.25.25 0 0 1 .25-.25h3.5a.25.25 0 0 1 .25.25v3.25a.25.25 0 0 1-.4.2"
    "l-1.45-1.087a.249.249 0 0 0-.3 0L5.4 15.7a.25.25 0 0 1-.4-.2Z"
)


def node_box(x: float, y: float, w: float, h: float, label: str, sub: str = "", stroke: str = "", fill: str = "", text_col: str = "") -> str:
    st = stroke or P("rule_hi")
    fl = fill or P("surface")
    tc = text_col or P("ink")
    parts = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fl}" stroke="{st}" stroke-width="1"/>']
    if sub:
        parts.append(
            f'<text x="{x + w / 2:.1f}" y="{y + h / 2 - 2:.1f}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="9.5" font-weight="700" fill="{tc}">{escape(label)}</text>'
            f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + 10:.1f}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="8.5" fill="{P("muted")}">{escape(sub)}</text>'
        )
    else:
        parts.append(
            f'<text x="{x + w / 2:.1f}" y="{y + h / 2 + 3.5:.1f}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="9.5" font-weight="600" fill="{tc}">{escape(label)}</text>'
        )
    return "\n".join(parts)


def make_ensembyte(out_dir: str) -> None:
    w, h = 860, 228
    parts = [open_svg(w, h, "soumyachk101/Ensembyte: Multi-Agent Coding Client")]
    parts.append(chassis_rect(w, h, rx=6))

    lx = 28
    parts.append(
        f'<text x="{lx}" y="34" font-family="{MONO}" font-size="10.5" font-weight="600" '
        f'letter-spacing="0.8" fill="{P("champagne")}">FLAGSHIP SYSTEM  ·  SWIFT &amp; RUST</text>'
    )
    parts.append(
        f'<path d="{REPO_ICON}" fill="{P("muted")}" transform="translate({lx},49) scale(1.15)"/>'
        f'<text x="{lx + 26}" y="65" font-family="{SANS}" font-size="23" font-weight="700" '
        f'letter-spacing="-0.4" fill="{P("ink")}">Ensembyte</text>'
    )

    desc = (
        "Open-source multi-agent coding client. macOS runs Hydra delegating "
        "parallel heads across isolated Git worktrees; Windows and Linux run on "
        "GPUI with Loro CRDT sync."
    )
    dy = 96
    for line in textwrap.wrap(desc, 56):
        parts.append(f'<text x="{lx}" y="{dy}" font-family="{SANS}" font-size="13.5" fill="{P("muted")}">{escape(line)}</text>')
        dy += 20

    tags = ["Swift ∞ Hydra", "GPUI", "Loro CRDT", "Git Worktrees"]
    tx = lx
    ty = 176
    for t in tags:
        tw = round(len(t) * 6.5 + 18)
        parts.append(
            f'<rect x="{tx}" y="{ty}" width="{tw}" height="22" rx="3" '
            f'fill="{P("surface")}" stroke="{P("rule")}" stroke-width="1"/>'
            f'<text x="{tx + tw / 2:.1f}" y="{ty + 14.5}" text-anchor="middle" '
            f'font-family="{MONO}" font-size="10" fill="{P("ink")}">{escape(t)}</text>'
        )
        tx += tw + 8

    wx, wy, ww, wh = 496, 18, 344, 192
    parts.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{wx + 14}" y="{wy + 20}" font-family="{MONO}" font-size="9.5" '
        f'letter-spacing="0.6" fill="{P("subtle")}">HYDRA TOPOLOGY  //  WORKTREE GRAPH</text>'
    )
    parts.append(f'<line x1="{wx + 14}" y1="{wy + 28}" x2="{wx + ww - 14}" y2="{wy + 28}" stroke="{P("rule")}" stroke-width="1"/>')

    hx, hy = wx + 18, wy + 86
    mx = wx + 126
    rx = wx + 244
    for row_y, col in [(wy + 52, P("champagne")), (wy + 94, P("steel_hi")), (wy + 136, P("sage"))]:
        parts.append(
            f'<path d="M{hx + 74} {hy + 18} C{hx + 94} {hy + 18}, {mx - 20} {row_y + 14}, {mx} {row_y + 14}" '
            f'fill="none" stroke="{col}" stroke-width="1.2" opacity="0.85"/>'
            f'<path d="M{mx + 90} {row_y + 14} C{mx + 110} {row_y + 14}, {rx - 20} {hy + 18}, {rx} {hy + 18}" '
            f'fill="none" stroke="{P("rule_hi")}" stroke-width="1.2"/>'
        )
    parts.append(node_box(hx, hy, 74, 36, "HYDRA", "dispatcher", stroke=P("champ_lo"), fill=P("champ_bg"), text_col=P("champ_hi")))
    parts.append(node_box(mx, wy + 52, 90, 28, "wt/head-01", stroke=P("champ_lo")))
    parts.append(node_box(mx, wy + 94, 90, 28, "wt/head-02", stroke=P("steel_lo")))
    parts.append(node_box(mx, wy + 136, 90, 28, "wt/head-∞", stroke=P("sage_lo")))
    parts.append(node_box(rx, hy, 82, 36, "LORO CRDT", "state sync", stroke=P("steel_lo"), fill=P("steel_bg"), text_col=P("steel_hi")))

    parts.append(close_svg())
    with open(os.path.join(out_dir, "card-ensembyte.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def make_honor_plates(out_dir: str) -> None:
    """Two full-width 860x176 honor plates matching exact system typography scale."""
    w, h = 860, 176
    bar_h = 30
    lx = 28
    wx, wy, ww, wh = 496, 42, 344, 118

    # 1. DrishtiNet (Google DeepMind x Cloud Buildathon '26 Regional Finalist)
    p = [open_svg(w, h, "soumyachk101/DrishtiNet: Attack-Path Graph Risk Engine")]
    p.append(chassis_rect(w, h, rx=6))
    p.append(plate_header(w, "GOOGLE DEEPMIND × CLOUD '26", "REGIONAL FINALIST · NOV 28, 2026", h=bar_h, accent=P("garnet")))
    p.append(
        f'<path d="{REPO_ICON}" fill="{P("muted")}" transform="translate({lx},50)"/>'
        f'<text x="{lx + 24}" y="64" font-family="{SANS}" font-size="20" font-weight="700" fill="{P("ink")}">DrishtiNet</text>'
        f'<text x="472" y="63" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{P("muted")}">Python · Innofusion 3.0</text>'
    )
    for idx, ln in enumerate(textwrap.wrap(
        "Maps enterprise networks as attack-path graphs and ranks nodes by financial blast radius instead of static CVSS scores.",
        62,
    )):
        p.append(f'<text x="{lx}" y="{92 + idx * 19}" font-family="{SANS}" font-size="13" fill="{P("muted")}">{escape(ln)}</text>')
    p.append(
        f'<text x="{lx}" y="152" font-family="{MONO}" font-size="10" fill="{P("subtle")}">'
        f'NETWORK TOPOLOGY  ·  BLAST-RADIUS SCORING  ·  10 CITY BUILDATHONS</text>'
    )

    p.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    p.append(
        f'<text x="{wx + 12}" y="{wy + 18}" font-family="{MONO}" font-size="9" letter-spacing="0.6" fill="{P("subtle")}">'
        f'ATTACK-PATH RISK GRAPH  //  BLAST RADIUS</text>'
    )
    p.append(
        f'<line x1="{wx + 80}" y1="{wy + 62}" x2="{wx + 124}" y2="{wy + 46}" stroke="{P("garnet")}" stroke-width="1.4"/>'
        f'<line x1="{wx + 80}" y1="{wy + 70}" x2="{wx + 124}" y2="{wy + 88}" stroke="{P("rule_hi")}" stroke-width="1"/>'
        f'<line x1="{wx + 206}" y1="{wy + 46}" x2="{wx + 244}" y2="{wy + 64}" stroke="{P("garnet")}" stroke-width="1.4"/>'
        f'<line x1="{wx + 206}" y1="{wy + 88}" x2="{wx + 244}" y2="{wy + 70}" stroke="{P("rule_hi")}" stroke-width="1"/>'
    )
    p.append(node_box(wx + 14, wy + 50, 66, 30, "DMZ Edge", stroke=P("steel_lo")))
    p.append(node_box(wx + 124, wy + 31, 82, 28, "IAM Priv", stroke=P("garnet_lo"), fill=P("garnet_bg"), text_col=P("garnet_hi")))
    p.append(node_box(wx + 124, wy + 74, 82, 26, "API Node", stroke=P("rule_hi")))
    p.append(node_box(wx + 244, wy + 47, 86, 36, "$2.4M DB", "critical path", stroke=P("champ_lo"), fill=P("champ_bg"), text_col=P("champ_hi")))
    p.append(close_svg())
    with open(os.path.join(out_dir, "card-drishtinet.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(p))

    # 2. Credow (FusioniX'26 Joint Winner)
    p = [open_svg(w, h, "soumyachk101/Credow: Algorand x402 Corporate Credit")]
    p.append(chassis_rect(w, h, rx=6))
    p.append(plate_header(w, "FUSIONIX '26", "JOINT WINNER · ALGORAND", h=bar_h, accent=P("champagne")))
    p.append(
        f'<path d="{REPO_ICON}" fill="{P("muted")}" transform="translate({lx},50)"/>'
        f'<text x="{lx + 24}" y="64" font-family="{SANS}" font-size="20" font-weight="700" fill="{P("ink")}">Credow</text>'
        f'<text x="472" y="63" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{P("muted")}">TypeScript · Algorand</text>'
    )
    for idx, ln in enumerate(textwrap.wrap(
        "On-chain corporate credit claimed via x402 payments; unspent treasury balances accrue continuous yield in an Algorand vault.",
        62,
    )):
        p.append(f'<text x="{lx}" y="{92 + idx * 19}" font-family="{SANS}" font-size="13" fill="{P("muted")}">{escape(ln)}</text>')
    p.append(
        f'<text x="{lx}" y="152" font-family="{MONO}" font-size="10" fill="{P("subtle")}">'
        f'ATOMIC TREASURY  ·  x402 INSTANT CLAIM  ·  UNSPENT YIELD</text>'
    )

    p.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    p.append(
        f'<text x="{wx + 12}" y="{wy + 18}" font-family="{MONO}" font-size="9" letter-spacing="0.6" fill="{P("subtle")}">'
        f'ALGORAND VAULT  //  x402 SETTLEMENT</text>'
    )
    p.append(
        f'<line x1="{wx + 100}" y1="{wy + 70}" x2="{wx + 122}" y2="{wy + 70}" stroke="{P("champ_lo")}" stroke-width="1.4"/>'
        f'<line x1="{wx + 216}" y1="{wy + 70}" x2="{wx + 238}" y2="{wy + 70}" stroke="{P("sage_lo")}" stroke-width="1.4"/>'
    )
    p.append(node_box(wx + 14, wy + 50, 86, 40, "Treasury", "allowance", stroke=P("rule_hi")))
    p.append(node_box(wx + 122, wy + 50, 94, 40, "x402 Claim", "instant pay", stroke=P("champ_lo"), fill=P("champ_bg"), text_col=P("champ_hi")))
    p.append(node_box(wx + 238, wy + 50, 92, 40, "Yield Vault", "unspent APR", stroke=P("sage_lo"), fill=P("sage_bg"), text_col=P("sage_hi")))
    p.append(close_svg())
    with open(os.path.join(out_dir, "card-credow.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(p))


def make_strip_card(
    out_dir: str,
    filename: str,
    category: str,
    title: str,
    lang: str,
    desc: str,
    schem_label: str,
    stages: list[tuple[str, str]],
    end_accent: str = "champagne",
) -> None:
    """Compact horizontal engineering strip (860x154) with 3-node pipeline schematic."""
    w, h = 860, 154
    parts = [open_svg(w, h, f"soumyachk101/{title}")]
    parts.append(chassis_rect(w, h, rx=6))

    lx = 28
    parts.append(
        f'<text x="{lx}" y="34" font-family="{MONO}" font-size="10" font-weight="600" '
        f'letter-spacing="0.8" fill="{P("champagne")}">{escape(category)}</text>'
        f'<text x="{lx}" y="60" font-family="{SANS}" font-size="20" font-weight="700" fill="{P("ink")}">{escape(title)}</text>'
        f'<text x="470" y="59" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{P("muted")}">{escape(lang)}</text>'
    )
    for idx, ln in enumerate(textwrap.wrap(desc, 64)):
        parts.append(f'<text x="{lx}" y="{88 + idx * 19}" font-family="{SANS}" font-size="13" fill="{P("muted")}">{escape(ln)}</text>')

    wx, wy, ww, wh = 496, 18, 344, 118
    parts.append(f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(
        f'<text x="{wx + 14}" y="{wy + 18}" font-family="{MONO}" font-size="9" '
        f'letter-spacing="0.6" fill="{P("subtle")}">{escape(schem_label)}</text>'
    )
    bw, bh = 90, 44
    gap = 20
    sx = wx + 16
    sy = wy + 44
    line_col = P("sage_lo") if end_accent == "sage" else P("champ_lo")
    st_lo = P(f"{end_accent}_lo") if end_accent in ("sage", "champ") else P("champ_lo")
    st_bg = P(f"{end_accent}_bg") if end_accent in ("sage", "champ") else P("champ_bg")
    st_hi = P(f"{end_accent}_hi") if end_accent in ("sage", "champ") else P("champ_hi")

    for i, (st_title, st_sub) in enumerate(stages):
        bx = sx + i * (bw + gap)
        if i > 0:
            parts.append(
                f'<line x1="{bx - gap}" y1="{sy + bh / 2}" x2="{bx}" y2="{sy + bh / 2}" '
                f'stroke="{line_col}" stroke-width="1.3"/>'
            )
        is_last = i == len(stages) - 1
        parts.append(
            node_box(
                bx, sy, bw, bh, st_title, st_sub,
                stroke=st_lo if is_last else P("rule_hi"),
                fill=st_bg if is_last else P("surface"),
                text_col=st_hi if is_last else P("ink"),
            )
        )

    parts.append(close_svg())
    with open(os.path.join(out_dir, filename), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))


def make_dock_buttons(out_dir: str) -> None:
    """Clean 4px beveled action links with vector arrows (zero font tofu)."""
    buttons = [
        ("dock-btn-live.svg", 132, "Live demo", P("champ_hi"), P("champ_lo"), P("champ_bg")),
        ("dock-btn-arch.svg", 148, "Architecture", P("steel_hi"), P("steel_lo"), P("surface")),
        ("dock-btn-repo.svg", 136, "Repository", P("ink"), P("rule_hi"), P("surface")),
    ]
    for fname, w, label, fg, stroke, bg in buttons:
        h = 28
        ax = w - 22
        ay = h / 2 - 3.5
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'text-rendering="geometricPrecision" shape-rendering="geometricPrecision">'
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="4" fill="{bg}" stroke="{stroke}" stroke-width="1"/>'
            f'<text x="15" y="18" font-family="{MONO}" font-size="11" '
            f'font-weight="600" fill="{fg}">{escape(label)}</text>'
            f'<path d="M{ax:.1f} {ay + 7:.1f} L{ax + 7:.1f} {ay:.1f} '
            f'M{ax + 2:.1f} {ay:.1f} H{ax + 7:.1f} V{ay + 5:.1f}" '
            f'fill="none" stroke="{fg}" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        )
        with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
            f.write(svg)


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    out_dir = os.path.join(root_dir, "assets")
    os.makedirs(out_dir, exist_ok=True)

    make_ensembyte(out_dir)
    make_honor_plates(out_dir)
    make_strip_card(
        out_dir,
        "card-veylqorix.svg",
        "SECURITY & QUALITY GATE",
        "Veylqorix",
        "TypeScript · Rust Engine",
        "Orchestrates real security scanners, normalizes findings into one schema, and enforces deterministic gate rules.",
        "SECURITY NORMALIZER  //  RUST GATE",
        [("Scanners", "multi-tool"), ("Schema", "normalized"), ("Rust Gate", "pass / block")],
        end_accent="champ",
    )
    make_strip_card(
        out_dir,
        "card-vercode.svg",
        "DETERMINISTIC AI PR REVIEW",
        "VERCODE",
        "TypeScript · Monorepo",
        "Runs deterministic static analysis first (ESLint, Semgrep, secrets), then task-routed LLM reasoning with inline findings.",
        "PR REVIEW PIPELINE  //  TRIAGE",
        [("PR Diff", "parsed"), ("Static", "semgrep+lint"), ("Routed LLM", "inline fix")],
        end_accent="sage",
    )
    make_dock_buttons(out_dir)
    print("wrote uniform-scale 860px project cards & dock buttons to assets/")


if __name__ == "__main__":
    main()
