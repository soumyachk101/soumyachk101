"""Generate Titanium & Champagne hardware-bevel link badges (badges/*.svg).

Calibrated 4px-chamfered hardware keys with subtle square accent indices and
inline vector diagonal arrows (zero font glyph fallback).

    python scripts/make_badges.py
"""

import os
from html import escape

from theme import P, MONO

H = 32

# (filename, label, accent_color)
BADGES = [
    ("portfolio", "portfolio", P("champagne")),
    ("email", "email", P("champagne")),
    ("x", "x / @soumya_chk", P("steel_hi")),
    ("leetcode", "leetcode", P("sage")),
    ("fusionix", "fusionix '26 (winner)", P("champ_hi")),
    ("credow", "credow app ↗", P("champagne")),
    ("innofusion", "innofusion 3.0", P("garnet_hi")),
    ("drishti", "drishti demo ↗", P("steel_hi")),
    ("deepmind-buildathon", "google deepmind '26 ↗", P("champ_hi")),
    ("isro-cert", "isro cert ↗", P("steel_hi")),
    ("hacktoberfest-cert", "hacktoberfest '26 ↗", P("sage")),
    ("swoc-cert", "swoc season 7 ↗", P("steel_hi")),
    ("swarmai", "swarmai repo", P("muted")),
    ("orbit", "orbit repo", P("muted")),
    ("ensembyte", "ensembyte app ↗", P("champ_hi")),
    ("veylqorix", "veylqorix app ↗", P("champ_hi")),
    ("vercode", "vercode repo", P("muted")),
]


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    out_dir = os.path.join(root_dir, "badges")
    os.makedirs(out_dir, exist_ok=True)

    fs = 11.5
    cw = fs * 0.61
    for name, label, accent in BADGES:
        has_arrow = label.endswith("↗")
        clean = label[:-1].rstrip() if has_arrow else label
        text = escape(clean)
        arrow_pad = 16 if has_arrow else 0
        w = round(26 + len(clean) * cw + arrow_pad + 14)
        arrow_svg = ""
        if has_arrow:
            ax = w - 20
            ay = H / 2 - 3.5
            arrow_svg = (
                f'<path d="M{ax:.1f} {ay + 7:.1f} L{ax + 7:.1f} {ay:.1f} '
                f'M{ax + 2:.1f} {ay:.1f} H{ax + 7:.1f} V{ay + 5:.1f}" '
                f'fill="none" stroke="{accent}" stroke-width="1.35" '
                f'stroke-linecap="round" stroke-linejoin="round"/>'
            )
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H}" viewBox="0 0 {w} {H}" '
            f'text-rendering="geometricPrecision" shape-rendering="geometricPrecision">'
            f'<rect x="0.5" y="0.5" width="{w - 1}" height="{H - 1}" rx="4" '
            f'fill="{P("surface")}" stroke="{P("rule")}" stroke-width="1"/>'
            f'<line x1="4" y1="1.5" x2="{w - 4}" y2="1.5" stroke="{P("rule_hi")}" stroke-opacity="0.35" stroke-width="1"/>'
            f'<rect x="12" y="{H / 2 - 2.5:.1f}" width="5" height="5" rx="1" fill="{accent}"/>'
            f'<text x="24" y="{H / 2 + 4:.1f}" font-family="{MONO}" font-size="{fs}" '
            f'font-weight="600" fill="{P("ink")}">{text}</text>{arrow_svg}</svg>'
        )
        path = os.path.join(out_dir, f"{name}.svg")
        with open(path, "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote badges/{name}.svg ({w}x{H})")


if __name__ == "__main__":
    main()
