"""Draw the profile's compact link and achievement badges.

[INPUT]: Each record pairs an 18-unit icon with its label, tint and link treatment.
[OUTPUT]: main writes 30px section tabs and 36px link badges to badges/.
[POS]: README groups these links below the hero, projects, awards and language tray.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from dataclasses import dataclass
from html import escape
from pathlib import Path

from theme import SANS, P, chassis_rect, close_svg, open_svg

HEIGHT = 36
MINT, ICE, GOLD = P("sage_hi"), P("steel_hi"), P("champagne")
LINK_WIDTH = 134  # Two demo or contact links fit a 278px profile column.


@dataclass(frozen=True)
class Badge:
    name: str
    label: str
    width: int
    tint: str
    icon: str
    arrow: bool = False


# --- Glyphs use the same optical center at (9, 9) -----------------------------
# Widths include fallback font clearance and the optional outbound arrow.

# Four tabs fit above three in the narrowest GitHub profile column.
TABS = (
    Badge("nav-about", "About", 67, MINT,
          '<circle cx="9" cy="5" r="3.25"/><path d="M2.5 16v-1.5A4.5 4.5 0 0 1 7 10h4a4.5 4.5 0 0 1 4.5 4.5V16"/>'),
    Badge("nav-work", "Work", 64, MINT,
          '<path d="M1 4h6l2 2h8v9H1ZM3 2h5l2 2h5"/>'),
    Badge("nav-prs", "PRs", 55, MINT,
          '<path d="M4 6v6m5-8h3q2 0 2 2v6M11 1 8 4l3 3"/><circle cx="4" cy="4" r="2"/>'
          '<circle cx="4" cy="14" r="2"/><circle cx="14" cy="14" r="2"/>'),
    Badge("nav-honors", "Honors", 75, GOLD,
          '<path d="M5 2h8v5a4 4 0 0 1-8 0ZM5 4H1.5Q2 9 5 9m8-5h3.5Q16 9 13 9M9 11v5m-3 0h6"/>'),
    Badge("nav-stats", "Stats", 80, ICE,
          '<path d="M2 15v-4m5 4V6m5 9V9m4 6V2" stroke-width="2.1"/>'),
    Badge("nav-stack", "Stack", 83, ICE,
          '<path d="m1 5 8-4 8 4-8 4zM1 9l8 4 8-4M1 13l8 4 8-4"/>'),
    Badge("nav-contact", "Contact", 96, ICE,
          '<rect x="1" y="3" width="16" height="12" rx="2"/><path d="M1 4l8 6 8-6"/>'),
)

PLAY = ('<circle cx="9" cy="9" r="8" fill="currentColor" fill-opacity=".12"/>'
        '<path d="M7 5.5 12.5 9 7 12.5Z" fill="currentColor" stroke-width=".75"/>')

BADGES = (
    Badge("ensembyte", "Ensembyte", LINK_WIDTH, MINT, PLAY, arrow=True),
    Badge("veylqorix", "Veylqorix", LINK_WIDTH, ICE, PLAY, arrow=True),
    Badge("credow", "Credow", LINK_WIDTH, GOLD, PLAY, arrow=True),
    Badge("drishti", "DrishtiNet", LINK_WIDTH, P("garnet_hi"), PLAY, arrow=True),
    Badge("portfolio", "Portfolio", LINK_WIDTH, MINT,
          '<path d="M1.5 9a7.5 7.5 0 1 0 15 0 7.5 7.5 0 1 0-15 0Z" fill="currentColor" fill-opacity=".17"/>'
          '<path d="M12 6 10 10 6 12 8 8Z" fill="currentColor"/>'),
    Badge("email", "Email", LINK_WIDTH, MINT,
          '<rect x="1.5" y="3.25" width="15" height="11.5" rx="2.25"/>'
          '<path d="m2 4 7 5.8L16 4M2 14l4.5-4.5M16 14l-4.5-4.5"/>'),
    Badge("x", "@soumya_chk", LINK_WIDTH, P("ink"),
          '<path d="M2 2h4l10 14h-4ZM15.4 2 10 8m-2 2.3L2.6 16"/>'),
    Badge("leetcode", "LeetCode", LINK_WIDTH, GOLD,
          '<path d="M11.6 1.4 4 9a3 3 0 0 0 0 4.3l2.2 2.2a3 3 0 0 0 4.3 0l2.3-2.3'
          'M5.6 7.4a3.9 3.9 0 0 1 5.6 0l1.4 1.4" stroke-width="2.2"/>'
          '<path d="M8.8 11.2h6.9" stroke="#eaf4fc" stroke-width="2"/>'),
    Badge("fusionix", "FusioniX joint winner", 188, GOLD,
          '<path d="M5 2h8v5a4 4 0 0 1-8 0ZM9 11v4m-3 1h6" fill="currentColor" fill-opacity=".23"/>'
          '<path d="M5 4H1.5Q2 9 5 9m8-5h3.5Q16 9 13 9"/>'),
    Badge("innofusion", "Innofusion 3.0", 148, GOLD,
          '<path d="M9 1l3 5-3 3-3-3ZM1 15l3-5 4 1-1 4Zm16 0-3-5-4 1 1 4Z" '
          'fill="currentColor" fill-opacity=".38"/>'),
    Badge("deepmind-buildathon", "Buildathon finalist", 190, GOLD,
          '<path d="M2 5 9 1l7 4v8l-7 4-7-4ZM2 5l7 4 7-4m-7 4v8"/>'
          '<path d="m5.5 3 7 4v4" stroke-width="1.1"/>', arrow=True),
    Badge("isro-cert", "ISRO cert", 135, GOLD,
          '<circle cx="9" cy="9" r="5" fill="currentColor" fill-opacity=".18"/>'
          '<ellipse cx="9" cy="9" rx="9" ry="3" transform="rotate(-36 9 9)"/>', arrow=True),
    Badge("hacktoberfest-cert", "Hacktoberfest ’26", 190, GOLD,
          '<path d="m5 5-4 4 4 4m8-8 4 4-4 4M11 2 7 16" stroke-width="1.9"/>', arrow=True),
    Badge("swoc-cert", "SWOC season 7", 174, GOLD,
          '<path d="M9 1v16M2.1 5l13.8 8M2.1 13 15.9 5M7 3l2 2 2-2M7 15l2-2 2 2" />', arrow=True),
    Badge("swarmai", "SwarmAI repo", 146, ICE,
          '<path d="m3 6 11-3-4 12Z"/>'
          '<g fill="currentColor"><circle cx="3" cy="6" r="2"/>'
          '<circle cx="14" cy="3" r="2"/><circle cx="10" cy="15" r="2"/></g>'),
    Badge("orbit", "Orbit repo", 122, ICE,
          '<ellipse cx="9" cy="9" rx="9" ry="4" transform="rotate(-40 9 9)"/>'
          '<circle cx="9" cy="9" r="2" fill="currentColor"/>'
          '<circle cx="14.5" cy="3" r="1.25" fill="currentColor"/>'),
    Badge("vercode", "VERCODE repo", 154, MINT,
          '<path d="M3 6v5q0 4 4 4h4M7 8l3 3 6-7"/>'
          '<circle cx="3" cy="4" r="2" fill="currentColor" fill-opacity=".32"/>'),
)


def render_tab(tab: Badge) -> str:
    """Give internal anchors a quieter surface than the external links."""
    inset = 6 if tab.width < 80 else 12
    return f"""{open_svg(tab.width, 30, tab.label)}
  <rect x=".5" y=".5" width="{tab.width-1}" height="29" rx="6" fill="{P('chassis2')}" stroke="{P('rule')}"/>
  <g transform="translate({inset} 8) scale(.78)" fill="none"
     stroke="{tab.tint}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">
    {tab.icon}
  </g>
  <text x="{inset+18}" y="19.25" font-family="{SANS}" font-size="12.25" font-weight="550"
        fill="{P('ink')}">{escape(tab.label)}</text>
{close_svg()}"""


def render_badge(badge: Badge) -> str:
    width, tint = badge.width, badge.tint
    defs = f"""
  <linearGradient id="satin" x2=".2" y2="1">
    <stop stop-color="#243242"/><stop offset="1" stop-color="#0d151e"/>
  </linearGradient>
  <linearGradient id="edge" x2=".85" y2="1">
    <stop stop-color="{tint}" stop-opacity=".73"/><stop offset=".48" stop-color="#324457"/>
    <stop offset="1" stop-color="#46596b"/>
  </linearGradient>
  <radialGradient id="tint" cx="0" cy=".5" r="1">
    <stop stop-color="{tint}" stop-opacity=".17"/><stop offset="1" stop-color="{tint}" stop-opacity="0"/>
  </radialGradient>
"""
    frame = open_svg(width, HEIGHT, badge.label, extra_defs=defs)
    label_x = 34 if badge.width == LINK_WIDTH else 38
    arrow = ""
    if badge.arrow:
        arrow = (f'<path d="m{width - 20} 22 8-8m-7 0h7v7" fill="none" stroke="{tint}" '
                 'stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"/>\n')
    return f"""{frame}{chassis_rect(width, HEIGHT, 10, 'url(#satin)', 'url(#edge)')}
  <rect x="1" y="1" width="53" height="34" rx="9" fill="url(#tint)"/>
  <g transform="translate(10 9)" color="{tint}" fill="none" stroke="currentColor"
     stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
    {badge.icon}
  </g>
  <text x="{label_x}" y="22.6" font-family="{SANS}" font-size="13" font-weight="600"
        fill="{P("ink")}">{escape(badge.label)}</text>
{arrow}{close_svg()}"""


def main() -> None:
    output = Path(__file__).resolve().parent.parent / "badges"
    output.mkdir(exist_ok=True)
    for tab in TABS:
        (output / f"{tab.name}.svg").write_text(render_tab(tab), encoding="utf-8")
    for badge in BADGES:
        (output / f"{badge.name}.svg").write_text(render_badge(badge), encoding="utf-8")
    print(f"wrote {len(TABS)} tabs and {len(BADGES)} badges to badges/")


if __name__ == "__main__":
    main()
