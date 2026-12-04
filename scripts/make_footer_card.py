"""Generate the Titanium & Champagne architectural colophon footer SVG.

Clean left-to-right balance, zero overlapping tspans, zero em dashes.
"""

import os

from theme import P, SANS, MONO, open_svg, close_svg, chassis_rect

W = 860
H = 46


def main() -> None:
    parts = [
        open_svg(W, H, "Soumya Chakraborty: Kolkata, India · Open for systems & devtools collaboration"),
        chassis_rect(W, H, rx=6, fill="url(#gBar)"),
        f'<rect x="20" y="20" width="6" height="6" rx="1" fill="{P("champagne")}"/>',
        f'<text x="34" y="27" font-family="{MONO}" font-size="11" font-weight="600" '
        f'fill="{P("ink")}">SOUMYA CHAKRABORTY</text>',
        f'<text x="{W / 2:.1f}" y="27" text-anchor="middle" font-family="{SANS}" font-size="12" '
        f'fill="{P("muted")}">Open for systems &amp; devtools collaboration</text>',
        f'<text x="{W - 20}" y="27" text-anchor="end" font-family="{MONO}" font-size="11" '
        f'fill="{P("subtle")}">KOLKATA, IN · UTC+5:30</text>',
        close_svg(),
    ]
    script_dir = os.path.dirname(os.path.abspath(__file__))
    root_dir = os.path.dirname(script_dir)
    with open(os.path.join(root_dir, "footer-card.svg"), "w", encoding="utf-8") as f:
        f.write("".join(parts))
    print(f"wrote footer-card.svg ({W}x{H})")


if __name__ == "__main__":
    main()
