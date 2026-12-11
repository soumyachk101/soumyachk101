"""Generate compact graphite link and honors badges with individual vector icons.

[INPUT]: Badge labels, icon paths, and emerald / award-gold accents.
[OUTPUT]: main() writes the labeled 32px SVGs to badges/.
[POS]: Profile link artwork generator, alongside make_project_cards.py.
[PROTOCOL]: Update this header on change, then check AGENTS.md

    python scripts/make_badges.py
"""

import os
from html import escape

H = 32
MINT = "#9cf2ad"
GOLD = "#e9c990"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

# (filename, label, icon color). A trailing arrow requests a vector link mark.
BADGES = [
    ("portfolio", "Portfolio", MINT),
    ("email", "Email", MINT),
    ("x", "X / @soumya_chk", MINT),
    ("leetcode", "LeetCode", MINT),
    ("fusionix", "FusioniX joint winner", GOLD),
    ("credow", "Credow app ↗", MINT),
    ("innofusion", "Innofusion 3.0", GOLD),
    ("drishti", "DrishtiNet demo ↗", MINT),
    ("deepmind-buildathon", "Buildathon finalist ↗", GOLD),
    ("isro-cert", "ISRO cert ↗", GOLD),
    ("hacktoberfest-cert", "Hacktoberfest ’26 ↗", GOLD),
    ("swoc-cert", "SWOC season 7 ↗", GOLD),
    ("swarmai", "SwarmAI repo", MINT),
    ("orbit", "Orbit repo", MINT),
    ("ensembyte", "Ensembyte app ↗", MINT),
    ("veylqorix", "Veylqorix app ↗", MINT),
    ("vercode", "VERCODE repo", MINT),
]

ICONS = {
    "portfolio": (
        '<path d="M2 4h4l1.4 1.6H14v7.2H2z"/>'
        '<path d="M2.2 7.2h11.6"/>'
    ),
    "email": (
        '<rect x="1.8" y="3.5" width="12.4" height="9" rx="1.2"/>'
        '<path d="m2.3 4.1 5.7 4.5 5.7-4.5"/>'
    ),
    "x": (
        '<path d="M2.6 2.5h3l7.8 11h-3zM12.8 2.5 9 7m-2 2.4-3.8 4.1"/>'
    ),
    "leetcode": (
        '<path d="m10.1 1.8-6 5.9a2.8 2.8 0 0 0 0 4l1.5 1.5a2.7 2.7 0 0 0 3.8 0l1.7-1.6M5.6 6.1a2.7 2.7 0 0 1 3.8 0l1.7 1.6M7.3 9.7h6"/>'
    ),
    "fusionix": (
        '<path d="M4.6 2.7h6.8v3.6a3.4 3.4 0 0 1-6.8 0zM4.5 4H2v1.3a3.1 3.1 0 0 0 3.1 3.1M11.5 4H14v1.3a3.1 3.1 0 0 1-3.1 3.1M8 10v3.1m-3 0h6"/>'
    ),
    "credow": (
        '<path d="m9 13 7-3.5 7 3.5-7 3.5z" fill="currentColor"/>\n    '
        '<path d="m9 16.5 7 3.5 7-3.5m-14 3.5 7 3.5 7-3.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/>'
    ),
    "innofusion": (
        '<path d="m16 6.8 3 5.2-3 3.1-3-3.1zM8.2 20.8l3.1-5.3 4.1 1.2-1.1 4.2zM23.8 20.8h-6.1l-1.1-4.1 4.2-1.2z" fill="currentColor"/>'
    ),
    "drishti": (
        '<path d="M7.5 16q8.5-13 17 0-8.5 13-17 0Z" fill="none" stroke="currentColor" stroke-width="1.6"/>\n    '
        '<circle cx="16" cy="16" r="3.1" fill="currentColor"/>'
    ),
    "deepmind-buildathon": (
        '<path d="m8 1.5 5.7 3.2v6.6L8 14.5l-5.7-3.2V4.7zM2.5 5 8 8.2l5.5-3.2M8 8.2v6"/>'
        '<path d="M5.2 3.1 11 6.4"/>'
    ),
    "isro-cert": (
        '<circle cx="8" cy="8" r="4.2"/>'
        '<ellipse cx="8" cy="8" rx="7.4" ry="2.7" transform="rotate(-38 8 8)"/>'
    ),
    "hacktoberfest-cert": (
        '<path d="m4.6 5-3 3 3 3m6.8-6 3 3-3 3M9.3 3.5l-2.6 9"/>'
    ),
    "swoc-cert": (
        '<path d="M8 1.3v13.4m-5.8-10 11.6 6.6m0-6.6L2.2 11.3M6.2 2.8 8 4.6l1.8-1.8M6.2 13.2 8 11.4l1.8 1.8"/>'
    ),
    "swarmai": (
        '<path d="m12 12 8-1-3 9z" fill="none" stroke="currentColor" stroke-width="1.35"/>\n    '
        '<g fill="currentColor" stroke="#21372a" stroke-width="1">'
        '<circle cx="11.5" cy="12" r="3.2"/>'
        '<circle cx="21" cy="10.8" r="2.8"/>'
        '<circle cx="17" cy="21" r="3.4"/>'
        '</g>'
    ),
    "orbit": (
        '<ellipse cx="16" cy="16" rx="9" ry="4.4" transform="rotate(-36 16 16)" fill="none" stroke="currentColor" stroke-width="1.4"/>\n    '
        '<circle cx="16" cy="16" r="2.4" fill="currentColor"/>'
        '<circle cx="21.5" cy="10" r="1.7" fill="currentColor"/>'
    ),
    "ensembyte": (
        '<path d="M3 8h4m0 0 4-5h3m-7 5h7m-7 0 4 5h3"/>'
        '<path d="M2 7v2m12-7v2m0 3v2m0 3v2"/>'
    ),
    "veylqorix": (
        '<path d="m8 1.5 5.5 2v4.2c0 3.2-2.1 5.1-5.5 7-3.4-1.9-5.5-3.8-5.5-7V3.5z"/>'
        '<path d="m5.4 7.8 1.8 2 3.6-4"/>'
    ),
    "vercode": (
        '<path d="M9.5 11v5q0 3.5 3.5 3.5H16" fill="none" stroke="currentColor" stroke-width="1.5"/>\n    '
        '<circle cx="9.5" cy="10.5" r="2" fill="currentColor"/>\n    '
        '<path d="m14.5 15 3 3 6-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
}


def render_badge(name: str, label: str, accent: str) -> tuple[int, str]:
    has_arrow = label.endswith("↗")
    clean = label[:-1].rstrip() if has_arrow else label
    text = escape(clean, quote=False)
    # Monospace width is predictable across GitHub's font-fallback stacks.
    width = round(43 + len(clean) * 6.9 + (13 if has_arrow else 0))
    legacy = name in {"credow", "innofusion", "drishti", "swarmai", "orbit", "vercode"}
    transform = "translate(5 6) scale(.62)" if legacy else "translate(7 8)"
    well = "#302819" if accent == GOLD else "#21372a"
    edge = "#584a31" if accent == GOLD else "#3b5948"
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}" '
        f'viewBox="0 0 {width} {H}" role="img" aria-labelledby="title" '
        'text-rendering="geometricPrecision" shape-rendering="geometricPrecision">',
        f'  <title id="title">{text}</title>',
        f'  <rect x=".5" y=".5" width="{width - 1}" height="31" rx="9" fill="#101713" stroke="{edge}"/>',
        f'  <rect x="3" y="3" width="25" height="26" rx="6" fill="{well}"/>',
        f'  <g transform="{transform}" color="{accent}" fill="none" '
        f'stroke="{("none" if legacy else "currentColor")}" stroke-width="1.45" '
        'stroke-linecap="round" stroke-linejoin="round">',
        f'    {ICONS[name]}',
        '  </g>',
        f'  <text x="35" y="20" font-family="{MONO}" font-size="11.25" '
        f'font-weight="600" fill="#eff6f0">{text}</text>',
    ]
    if has_arrow:
        parts.append(
            f'  <path d="m{width - 17} 19 6-6m-4.8 0h4.8v4.8" fill="none" stroke="{accent}" '
            'stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"/>'
        )
    parts.append("</svg>")
    return width, "\n".join(parts) + "\n"


def main() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(os.path.dirname(script_dir), "badges")
    os.makedirs(out_dir, exist_ok=True)

    for name, label, accent in BADGES:
        width, svg = render_badge(name, label, accent)
        with open(os.path.join(out_dir, f"{name}.svg"), "w", encoding="utf-8") as f:
            f.write(svg)
        print(f"wrote badges/{name}.svg ({width}x{H})")


if __name__ == "__main__":
    main()
