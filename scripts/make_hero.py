"""Generate the Anodized Graphite & Champagne Hero Plate (hero-sc.svg).

Asymmetric 2-zone composition:
  - Left: Display identity, systems thesis, and a 4-column live telemetry strip
    populated from data/contributions.json & data/leetcode.json.
  - Right: Hand-crafted geometric interlocking SC monogram inside a calibrated
    360-degree optical bezel.

    python scripts/make_hero.py
"""

import json
import math
import os
from html import escape

from theme import P, SANS, MONO, open_svg, close_svg, chassis_rect

W = 860
H = 308


def load_metrics(root_dir: str) -> tuple[str, str, str]:
    gh_total, gh_streak = "12,354", "247d"
    contrib_path = os.path.join(root_dir, "data", "contributions.json")
    if os.path.exists(contrib_path):
        try:
            with open(contrib_path, encoding="utf-8") as f:
                gh = json.load(f)
            if gh.get("total"):
                gh_total = f"{gh['total']:,}"
            streak = gh.get("current_streak") or gh.get("longest_streak")
            if streak:
                gh_streak = f"{streak}d"
        except Exception:
            pass

    lc_solved, lc_hard = 454, 89
    lc_path = os.path.join(root_dir, "data", "leetcode.json")
    if os.path.exists(lc_path):
        try:
            with open(lc_path, encoding="utf-8") as f:
                lc = json.load(f)
            solved = lc.get("solved", {})
            if solved.get("All"):
                lc_solved = solved["All"]
            if solved.get("Hard"):
                lc_hard = solved["Hard"]
        except Exception:
            pass

    return gh_total, gh_streak, f"{lc_solved} ({lc_hard} Hard)"


def build_reticle(cx: float, cy: float, static: bool) -> list[str]:
    """Build precision degree reticle and geometric interlocking SC mark."""
    out: list[str] = []

    out.append(f'<circle cx="{cx}" cy="{cy}" r="94" fill="none" stroke="{P("rule")}" stroke-width="1"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="74" fill="none" stroke="{P("rule")}" stroke-width="0.8"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="58" fill="{P("well")}" stroke="{P("rule_hi")}" stroke-width="0.9"/>')

    # Optical axis hairlines inside central lens aperture
    out.append(
        f'<line x1="{cx - 46}" y1="{cy}" x2="{cx - 34}" y2="{cy}" stroke="{P("rule")}" stroke-width="0.8"/>'
        f'<line x1="{cx + 34}" y1="{cy}" x2="{cx + 46}" y2="{cy}" stroke="{P("rule")}" stroke-width="0.8"/>'
        f'<line x1="{cx}" y1="{cy - 46}" x2="{cx}" y2="{cy - 34}" stroke="{P("rule")}" stroke-width="0.8"/>'
        f'<line x1="{cx}" y1="{cy + 34}" x2="{cx}" y2="{cy + 46}" stroke="{P("rule")}" stroke-width="0.8"/>'
    )

    for deg in range(0, 360, 10):
        rad = math.radians(deg)
        is_cardinal = deg % 90 == 0
        is_major = deg % 30 == 0
        r1 = 75.0 if is_cardinal else (79.0 if is_major else 82.0)
        r2 = 88.0 if is_cardinal else 86.0
        x1 = cx + r1 * math.cos(rad)
        y1 = cy + r1 * math.sin(rad)
        x2 = cx + r2 * math.cos(rad)
        y2 = cy + r2 * math.sin(rad)
        col = P("champagne") if is_cardinal else (P("subtle") if is_major else P("rule_hi"))
        sw = "1.4" if is_cardinal else "0.9"
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"/>')

    arc_anim = (
        f'<animateTransform attributeName="transform" type="rotate" '
        f'from="0 {cx} {cy}" to="360 {cx} {cy}" dur="48s" repeatCount="indefinite"/>'
        if not static
        else ""
    )
    circ_outer = 2 * math.pi * 94.0
    seg = circ_outer * 0.14
    gap = circ_outer * 0.36
    out.append(
        f'<circle cx="{cx}" cy="{cy}" r="94" fill="none" stroke="{P("champ_lo")}" '
        f'stroke-width="1.5" stroke-dasharray="{seg:.1f} {gap:.1f}" stroke-linecap="round">'
        f"{arc_anim}</circle>"
    )

    out.append(f'<g transform="translate({cx},{cy})">')
    # 'S' in satin alabaster
    out.append(
        f'<path d="M-2 -18 L-20 -18 L-26 -12 L-26 -3 L-20 2 L-4 2 L-4 14 L-10 20 L-26 20" '
        f'fill="none" stroke="{P("ink")}" stroke-width="4.0" stroke-linecap="square" stroke-linejoin="miter"/>'
    )
    # 'C' in warm champagne platinum
    out.append(
        f'<path d="M26 -13 L20 -19 L4 -19 L-2 -13 L-2 13 L4 19 L20 19 L26 13" '
        f'fill="none" stroke="{P("champagne")}" stroke-width="4.0" stroke-linecap="square" stroke-linejoin="miter"/>'
    )
    out.append(f'<circle cx="0" cy="0" r="1.8" fill="{P("champ_hi")}"/>')
    out.append("</g>")
    return out


def main() -> None:
    static = os.environ.get("STATIC") == "1"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    gh_total, gh_streak, lc_summary = load_metrics(root_dir)

    extra_css = (
        ".fade-in{animation:fi .45s cubic-bezier(0.22,1,0.36,1) both;}"
        "@keyframes fi{from{transform:translateY(4px)}to{transform:none}}"
    )
    parts = [open_svg(W, H, "Soumya Chakraborty: Systems & AI Engineer", "" if static else extra_css)]
    parts.append(chassis_rect(W, H, rx=6))

    # Top anodized instrument header
    parts.append(f'<path d="M1 6.5 a5.5 5.5 0 0 1 5.5-5.5 h{W - 13} a5.5 5.5 0 0 1 5.5 5.5 v27.5 h-{W - 2} z" fill="url(#gBar)"/>')
    parts.append(f'<line x1="1" y1="34" x2="{W - 1}" y2="34" stroke="{P("rule")}" stroke-width="1"/>')
    parts.append(f'<rect x="24" y="14" width="6" height="6" rx="1" fill="{P("champagne")}"/>')
    parts.append(
        f'<text x="38" y="21" font-family="{MONO}" font-size="11" letter-spacing="0.6" fill="{P("muted")}">'
        f'<tspan fill="{P("ink")}" font-weight="600">SOUMYA CHAKRABORTY</tspan>  /  KOLKATA, IN · UTC+5:30</text>'
    )
    parts.append(
        f'<text x="{W - 24}" y="21" text-anchor="end" font-family="{MONO}" font-size="10.5" '
        f'letter-spacing="0.6" fill="{P("sage_hi")}">OPEN FOR SYSTEMS &amp; DEVTOOLS</text>'
    )

    # Left editorial typography & thesis zone (pure typography hierarchy, zero spacer bar)
    lx = 36
    parts.append(
        f'<g class="fade-in">'
        f'<text x="{lx}" y="100" font-family="{SANS}" font-size="40" font-weight="700" '
        f'letter-spacing="-1.0" fill="{P("ink")}">Soumya Chakraborty</text>'
        f'<text x="{lx}" y="136" font-family="{SANS}" font-size="14.5" fill="{P("muted")}">'
        f'Systems engineer building multi-agent runtimes, deterministic PR</text>'
        f'<text x="{lx}" y="158" font-family="{SANS}" font-size="14.5" fill="{P("muted")}">'
        f'analyzers, and attack-path security graphs.</text>'
        f'</g>'
    )

    # Left bottom: 4-cell engraved telemetry ledger
    tx, ty, tw, th = 36, 196, 504, 86
    parts.append(
        f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="4" '
        f'fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>'
    )
    stats = [
        (gh_total, "COMMITS (12M)", P("ink")),
        (gh_streak, "ACTIVE STREAK", P("sage_hi")),
        (lc_summary.split(" ")[0], f"LC · {lc_summary.split('(')[1].rstrip(')')}", P("steel_hi")),
        ("17x", "HACKATHONS · '26", P("champ_hi")),
    ]
    col_w = tw / len(stats)
    for i, (val, lbl, col) in enumerate(stats):
        cx_cell = tx + i * col_w + 16
        if i > 0:
            sx = tx + i * col_w
            parts.append(f'<line x1="{sx:.0f}" y1="{ty + 14}" x2="{sx:.0f}" y2="{ty + th - 14}" stroke="{P("rule")}" stroke-width="1"/>')
        parts.append(
            f'<text x="{cx_cell:.0f}" y="{ty + 41}" font-family="{MONO}" font-size="22" font-weight="700" fill="{col}">{escape(val)}</text>'
            f'<text x="{cx_cell:.0f}" y="{ty + 63}" font-family="{MONO}" font-size="9.5" letter-spacing="0.5" fill="{P("muted")}">{escape(lbl)}</text>'
        )

    # Right Zone: Recessed Instrument Well with Precision SC Reticle
    wx, wy, ww, wh = 568, 52, 260, 230
    parts.append(
        f'<rect x="{wx}" y="{wy}" width="{ww}" height="{wh}" rx="4" '
        f'fill="{P("well")}" stroke="{P("rule")}" stroke-width="1"/>'
    )
    L = 6
    for x0, y0, dx, dy in [
        (wx + 8, wy + 8, L, L),
        (wx + ww - 8, wy + 8, -L, L),
        (wx + 8, wy + wh - 8, L, -L),
        (wx + ww - 8, wy + wh - 8, -L, -L),
    ]:
        parts.append(f'<path d="M{x0 + dx} {y0} L{x0} {y0} L{x0} {y0 + dy}" fill="none" stroke="{P("rule_hi")}" stroke-width="1"/>')

    parts.extend(build_reticle(wx + ww / 2, wy + wh / 2 - 4, static))
    parts.append(
        f'<text x="{wx + ww / 2}" y="{wy + wh - 11}" text-anchor="middle" '
        f'font-family="{MONO}" font-size="9.5" letter-spacing="1.2" fill="{P("subtle")}">'
        f'SC-26  //  SYSTEMS &amp; AI</text>'
    )

    parts.append(close_svg())
    out_path = os.path.join(root_dir, "hero-sc.svg")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote hero-sc.svg ({W}x{H})")


if __name__ == "__main__":
    main()
