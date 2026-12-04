"""Generate the Titanium & Mineral Core Language Stack plate (languages-card.svg).

Continuous proportional stacked vector distribution ribbon + calibrated horizontal
meter bars using non-neon mineral & metallic accents.

    python scripts/make_languages_card.py
"""

import os
from html import escape

from theme import P, MONO, SANS, open_svg, close_svg, chassis_rect, plate_header

W = 860

LANGS = [
    ("Rust",       P("bronze"),    36, "Systems agent runtimes, Tauri v2 desktop, thread pools"),
    ("TypeScript", P("steel"),     26, "Algorand x402 contracts, React, client engines"),
    ("Swift",      P("champagne"), 18, "Ensembyte Hydra agent heads, macOS worktrees"),
    ("Python",     P("sage"),      12, "DrishtiNet attack graphs, ML pipelines, automation"),
    ("Go / C++",   P("subtle"),     8, "Low-level IPC, socket protocols, system probes"),
]


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)

    bar_h = 34
    stack_y = bar_h + 22
    stack_h = 10
    row_start = stack_y + stack_h + 30
    row_h = 32
    footer_y = row_start + len(LANGS) * row_h + 14
    H = footer_y + 18

    sx, sw = 28, W - 56
    clip_def = f'<clipPath id="stackClip"><rect x="{sx}" y="{stack_y}" width="{sw}" height="{stack_h}" rx="3"/></clipPath>\n'
    parts = [open_svg(W, H, "Core Language Stack: Rust, TypeScript, Swift, Python, Go / C++", extra_defs=clip_def)]
    parts.append(chassis_rect(W, H, rx=6))
    parts.append(plate_header(W, "CORE LANGUAGE STACK", "PRODUCTION DISTRIBUTION", h=bar_h))

    # Proportional stacked vector ribbon inside recessed well
    parts.append(f'<rect x="{sx}" y="{stack_y}" width="{sw}" height="{stack_h}" rx="3" fill="{P("track")}"/>')
    parts.append('<g clip-path="url(#stackClip)">')
    cur_x = float(sx)
    for i, (name, col, pct, _) in enumerate(LANGS):
        seg_w = sw * (pct / 100.0)
        gap = 2.0 if i < len(LANGS) - 1 else 0.0
        parts.append(f'<rect x="{cur_x:.1f}" y="{stack_y}" width="{max(seg_w - gap, 2):.1f}" height="{stack_h}" fill="{col}"/>')
        cur_x += seg_w
    parts.append("</g>")

    # 5-row specification table with individual calibrated bars
    y = row_start
    meter_x = 152
    meter_w = 184
    for i, (name, col, pct, desc) in enumerate(LANGS):
        if i > 0:
            parts.append(f'<line x1="28" y1="{y - 19}" x2="{W - 28}" y2="{y - 19}" stroke="#181c24" stroke-width="1"/>')
        fill_w = max(meter_w * (pct / 100.0), 6.0)
        parts.append(
            f'<rect x="28" y="{y - 8}" width="7" height="7" rx="1.5" fill="{col}"/>'
            f'<text x="44" y="{y}" font-family="{SANS}" font-size="13" font-weight="600" fill="{P("ink")}">{escape(name)}</text>'
            f'<rect x="{meter_x}" y="{y - 8}" width="{meter_w}" height="6" rx="2" fill="{P("track")}"/>'
            f'<rect x="{meter_x}" y="{y - 8}" width="{fill_w:.1f}" height="6" rx="2" fill="{col}"/>'
            f'<text x="{meter_x + meter_w + 18}" y="{y}" font-family="{MONO}" font-size="12" font-weight="700" fill="{P("champ_hi")}">{pct:>2}%</text>'
            f'<text x="{meter_x + meter_w + 64}" y="{y}" font-family="{SANS}" font-size="12.5" fill="{P("muted")}">{escape(desc)}</text>'
        )
        y += row_h

    parts.append(
        f'<text x="28" y="{footer_y}" font-family="{MONO}" font-size="10.5" fill="{P("subtle")}">'
        f'Production systems across macOS, Linux, and bare-metal devices  ·  Zero framework bloat</text>'
    )
    parts.append(close_svg())

    with open(os.path.join(root_dir, "languages-card.svg"), "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print(f"wrote languages-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
