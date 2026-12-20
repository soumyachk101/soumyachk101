"""Draw the profile's links in the blue and white portfolio button style.

[INPUT]: bengal_print supplies the palette. Each record pairs an 18-unit icon with its link label.
[OUTPUT]: main writes 30px section tabs and 36px link badges to badges/.
[POS]: README groups these links below the hero, projects, awards and language chart.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from dataclasses import dataclass
from html import escape
from pathlib import Path

from bengal_print import BLUE, GOLD, INK, PAPER, TEAL
from theme import SANS, close_svg, open_svg

HEIGHT = 36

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
    Badge("nav-about", "About", 67, BLUE,
          '<circle cx="9" cy="5" r="3.25"/><path d="M2.5 16v-1.5A4.5 4.5 0 0 1 7 10h4a4.5 4.5 0 0 1 4.5 4.5V16"/>'),
    Badge("nav-work", "Work", 64, BLUE,
          '<path d="M1 4h6l2 2h8v9H1ZM3 2h5l2 2h5"/>'),
    Badge("nav-prs", "PRs", 55, BLUE,
          '<path d="M4 6v6m5-8h3q2 0 2 2v6M11 1 8 4l3 3"/><circle cx="4" cy="4" r="2"/>'
          '<circle cx="4" cy="14" r="2"/><circle cx="14" cy="14" r="2"/>'),
    Badge("nav-honors", "Honors", 75, GOLD,
          '<path d="M5 2h8v5a4 4 0 0 1-8 0ZM5 4H1.5Q2 9 5 9m8-5h3.5Q16 9 13 9M9 11v5m-3 0h6"/>'),
    Badge("nav-stats", "Stats", 80, BLUE,
          '<path d="M2 15v-4m5 4V6m5 9V9m4 6V2" stroke-width="2.1"/>'),
    Badge("nav-stack", "Stack", 83, BLUE,
          '<path d="m1 5 8-4 8 4-8 4zM1 9l8 4 8-4M1 13l8 4 8-4"/>'),
    Badge("nav-contact", "Contact", 96, BLUE,
          '<rect x="1" y="3" width="16" height="12" rx="2"/><path d="M1 4l8 6 8-6"/>'),
)

PLAY = ('<circle cx="9" cy="9" r="8" fill="currentColor" fill-opacity=".12"/>'
        '<path d="M7 5.5 12.5 9 7 12.5Z" fill="currentColor" stroke-width=".75"/>')

BADGES = (
    Badge("ensembyte", "Ensembyte", LINK_WIDTH, BLUE, PLAY, arrow=True),
    Badge("veylqorix", "Veylqorix", LINK_WIDTH, BLUE, PLAY, arrow=True),
    Badge("credow", "Credow", LINK_WIDTH, BLUE, PLAY, arrow=True),
    Badge("drishti", "DrishtiNet", LINK_WIDTH, BLUE, PLAY, arrow=True),
    Badge("portfolio", "Portfolio", LINK_WIDTH, BLUE,
          '<path d="M1.5 9a7.5 7.5 0 1 0 15 0 7.5 7.5 0 1 0-15 0Z" fill="currentColor" fill-opacity=".17"/>'
          '<path d="M12 6 10 10 6 12 8 8Z" fill="currentColor"/>'),
    Badge("email", "Email", LINK_WIDTH, BLUE,
          '<rect x="1.5" y="3.25" width="15" height="11.5" rx="2.25"/>'
          '<path d="m2 4 7 5.8L16 4M2 14l4.5-4.5M16 14l-4.5-4.5"/>'),
    Badge("x", "@soumya_chk", LINK_WIDTH, INK,
          '<path d="M2 2h4l10 14h-4ZM15.4 2 10 8m-2 2.3L2.6 16"/>'),
    Badge("leetcode", "LeetCode", LINK_WIDTH, GOLD,
          '<path d="M11.6 1.4 4 9a3 3 0 0 0 0 4.3l2.2 2.2a3 3 0 0 0 4.3 0l2.3-2.3'
          'M5.6 7.4a3.9 3.9 0 0 1 5.6 0l1.4 1.4" stroke-width="2.2"/>'
          '<path d="M8.8 11.2h6.9" stroke="#132e3b" stroke-width="2"/>'),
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
    Badge("swarmai", "SwarmAI repo", 146, INK,
          '<path d="m3 6 11-3-4 12Z"/>'
          '<g fill="currentColor"><circle cx="3" cy="6" r="2"/>'
          '<circle cx="14" cy="3" r="2"/><circle cx="10" cy="15" r="2"/></g>'),
    Badge("orbit", "Orbit repo", 122, INK,
          '<ellipse cx="9" cy="9" rx="9" ry="4" transform="rotate(-40 9 9)"/>'
          '<circle cx="9" cy="9" r="2" fill="currentColor"/>'
          '<circle cx="14.5" cy="3" r="1.25" fill="currentColor"/>'),
    Badge("vercode", "VERCODE repo", 154, TEAL,
          '<path d="M3 6v5q0 4 4 4h4M7 8l3 3 6-7"/>'
          '<circle cx="3" cy="4" r="2" fill="currentColor" fill-opacity=".32"/>'),
)


WHITE_FACE = """
  <linearGradient id="face" x2="0" y2="1">
    <stop stop-color="#f1f6ff"/><stop offset=".16" stop-color="white"/>
    <stop offset=".68" stop-color="#f5f9ff"/><stop offset="1" stop-color="#d4e3f9"/>
  </linearGradient>
"""

BLUE_FACE = """
  <linearGradient id="face" x2="0" y2="1">
    <stop stop-color="#75c7ff"/><stop offset=".12" stop-color="#1671fe"/>
    <stop offset=".46" stop-color="#0437d9"/><stop offset=".78" stop-color="#072a9d"/>
    <stop offset="1" stop-color="#1c8eff"/>
  </linearGradient>
  <linearGradient id="sun" x2="0" y2="1">
    <stop stop-color="#fff4af"/><stop offset=".6" stop-color="#ffbd35"/><stop offset="1" stop-color="#ef850d"/>
  </linearGradient>
"""


def face(width, height, primary):
    """A pressed lower lip and two fine reflections define the button silhouette."""
    radius = height/2-2
    edge, lip, inset = ("#123caa", "#012581", "#8bd2ff") if primary else ("#95add0", "#94aaca", PAPER)
    return f"""
  <rect x=".5" y="2.5" width="{width-1}" height="{height-3}" rx="{radius}" fill="{lip}"/>
  <rect x=".5" y=".5" width="{width-1}" height="{height-3}" rx="{radius}" fill="url(#face)" stroke="{edge}"/>
  <rect x="2.1" y="2" width="{width-4.2}" height="{height-6}" rx="{radius-1.6}" fill="none" stroke="{inset}" stroke-width="1.25"/>
  <path d="M7 8Q11 3 {radius+2} 3H{width-radius-1}" stroke="white" stroke-opacity=".77" fill="none"/>
"""


def render_tab(tab: Badge) -> str:
    """Keep each anchor individually clickable as the tabs wrap."""
    inset = 6 if tab.width < 80 else 12
    accent = "#a05e00" if tab.tint == GOLD else tab.tint
    return f"""{open_svg(tab.width, 30, tab.label, extra_defs=WHITE_FACE)}
{face(tab.width, 30, False)}
  <g transform="translate({inset} 7.5) scale(.72)" fill="none" stroke="{accent}"
     stroke-width="1.95" stroke-linejoin="round" stroke-linecap="round">
    {tab.icon}
  </g>
  <text x="{inset+16}" y="18.5" font-family="{SANS}" font-size="12" font-weight="625"
        fill="{INK}">{escape(tab.label)}</text>
{close_svg()}"""


def render_badge(badge: Badge) -> str:
    width = badge.width
    primary = badge.icon == PLAY or badge.name == "portfolio"
    surface = BLUE_FACE if primary else WHITE_FACE
    icon = PAPER if primary else "#a05e00" if badge.tint == GOLD else badge.tint
    ink = PAPER if primary else INK
    arrow = ""
    if badge.arrow or primary:
        arrow = f"""
      <g transform="translate({width-19} 17)">
        <circle r="10" fill="{'url(#sun)' if primary else '#e1edff'}" stroke="{'#895300' if primary else '#bdd2f6'}"/>
        <path d="M-4 4 4-4M-3-4H4V3" fill="none" stroke="{INK if primary else BLUE}"
              stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
      </g>"""
    glint = ""
    if primary:
        glint = ('<path d="M25 1Q25 6 30 6Q25 6 25 11Q25 6 20 6Q25 6 25 1Z" fill="white"/>'
                 f'<circle cx="{width-38}" cy="6" r="1" fill="white"/>')
    font_size = 11.8 if badge.name == "x" else 12.75
    x = 11 if badge.arrow or primary or badge.name == "x" or width > LINK_WIDTH else 21
    label_x = x + 24
    if badge.icon == PLAY:
        font_size = 12.25
        x, label_x = 9, 31
    elif badge.name == "email":
        x, label_x = 36, 60
    return f"""{open_svg(width, HEIGHT, badge.label, extra_defs=surface)}
{face(width, HEIGHT, primary)}
  <g transform="translate({x} 8)" color="{icon}" fill="none" stroke="currentColor"
     stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">
    {badge.icon}
  </g>
  <text x="{label_x}" y="21.75" font-family="{SANS}" font-size="{font_size}" font-weight="650"
        fill="{ink}">{escape(badge.label)}</text>
{arrow}{glint}
{close_svg()}"""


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
