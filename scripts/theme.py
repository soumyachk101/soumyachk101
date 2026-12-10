"""Anodized Graphite, Titanium & Champagne/Nordic-Pine theme.

[INPUT]: Renderers supply panel dimensions, titles, CSS and SVG definitions.
[OUTPUT]: Provides palette tokens and SVG frame helpers. Animated frames support the #still image fragment.
[POS]: The profile generators share this module. README picture sources select the still frame for reduced motion.
[PROTOCOL]: Update this header on change, then check AGENTS.md

Single source of truth for every SVG instrument plate in Soumya Chakraborty's profile.
Palette architecture:
  - Cool brushed graphite grounds (#0c0e12 / #151820) and crisp 1px hairlines (#242936).
  - Satin alabaster ink (#f3f4f6), brushed titanium (#a1a9b8), pewter (#757f91).
  - Precious/mineral muted accents: Warm Champagne (#e0cfb4), Nordic Pine (#64a382),
    Glacier Steel (#7c9cb8), Satin Bronze (#c79263), and Tuscan Garnet (#c2706d).
  - Zero neon hexes, zero muddy brown saturation, zero fake terminal chrome,
    zero side-stripe bars, zero opacity:0 reveal traps.
"""

from html import escape

PAL = {
    "chassis":   "#0c0e12",
    "chassis2":  "#12151c",
    "surface":   "#151820",
    "surface2":  "#1b202b",
    "well":      "#080a0d",
    "track":     "#1c212c",
    "rule":      "#242936",
    "rule_hi":   "#373f52",
    "ink":       "#f3f4f6",
    "muted":     "#a1a9b8",
    "subtle":    "#7d8799",
    "champagne": "#e0cfb4",
    "champ_hi":  "#efe3cf",
    "champ_lo":  "#595043",
    "champ_bg":  "#191612",
    "sage":      "#64a382",
    "sage_hi":   "#80bd9c",
    "sage_lo":   "#2c4e3f",
    "sage_bg":   "#121d18",
    "steel":     "#7c9cb8",
    "steel_hi":  "#9cb8d1",
    "steel_lo":  "#344659",
    "steel_bg":  "#131922",
    "bronze":    "#c79263",
    "garnet":    "#c2706d",
    "garnet_hi": "#d88b88",
    "garnet_lo": "#573131",
    "garnet_bg": "#1c1314",
}

MONO = "'SF Mono', ui-monospace, 'Cascadia Mono', Menlo, Consolas, monospace"
SANS = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"


def P(key: str) -> str:
    return PAL[key]


def crisp_style(extra: str = "") -> str:
    base = (
        "text{-webkit-font-smoothing:antialiased;-moz-osx-font-smoothing:grayscale;}"
        "@media (prefers-reduced-motion: reduce){*{animation:none !important;transition:none !important;}}"
    )
    if "@keyframes" in extra:
        base += ":root:target *{animation:none !important;transition:none !important;}"
    return f"<style>{base}{extra}</style>"


def open_svg(w: int, h: int, title: str = "", extra_css: str = "", extra_defs: str = "") -> str:
    still = ' id="still"' if "@keyframes" in extra_css else ""
    aria = f' role="img" aria-label="{escape(title)}"' if title else ""
    ttl = f"<title>{escape(title)}</title>\n" if title else ""
    defs = (
        "<defs>\n"
        '  <linearGradient id="gPlate" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="{P("chassis2")}"/>'
        f'<stop offset="100%" stop-color="{P("chassis")}"/>'
        "</linearGradient>\n"
        '  <linearGradient id="gBar" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#191d27"/>'
        f'<stop offset="100%" stop-color="{P("surface")}"/>'
        "</linearGradient>\n"
        f"{extra_defs}</defs>"
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg"{still} width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"{aria} text-rendering="geometricPrecision" '
        f'shape-rendering="geometricPrecision">\n{ttl}{crisp_style(extra_css)}\n{defs}\n'
    )


def close_svg() -> str:
    return "</svg>\n"


def chassis_rect(w: int, h: int, rx: int = 6, fill: str | None = None, stroke: str | None = None) -> str:
    f = fill or "url(#gPlate)"
    s = stroke or P("rule")
    return (
        f'<rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="{rx}" '
        f'fill="{f}" stroke="{s}" stroke-width="1"/>'
        f'<line x1="{rx}" y1="1.5" x2="{w - rx}" y2="1.5" stroke="{P("rule_hi")}" stroke-opacity="0.4" stroke-width="1"/>'
    )


def plate_header(w: int, left_label: str, right_label: str = "", h: int = 34, rx: int = 6, accent: str | None = None) -> str:
    """Machined hardware bezel header strip with dual square index."""
    dot_col = accent or P("champagne")
    parts = [
        f'<path d="M1 {rx + 0.5} a{rx - 0.5} {rx - 0.5} 0 0 1 {rx - 0.5}-{rx - 0.5} '
        f'h{w - 2 * rx} a{rx - 0.5} {rx - 0.5} 0 0 1 {rx - 0.5} {rx - 0.5} '
        f'v{h - rx} h-{w - 2} z" fill="url(#gBar)"/>',
        f'<line x1="1" y1="{h}" x2="{w - 1}" y2="{h}" stroke="{P("rule")}" stroke-width="1"/>',
        f'<rect x="20" y="{h / 2 - 3:.1f}" width="6" height="6" rx="1" fill="{dot_col}"/>',
        f'<text x="34" y="{h / 2 + 4:.1f}" font-family="{MONO}" font-size="11" '
        f'font-weight="600" letter-spacing="0.8" fill="{P("ink")}">{escape(left_label)}</text>',
    ]
    if right_label:
        parts.append(
            f'<text x="{w - 20}" y="{h / 2 + 4:.1f}" text-anchor="end" font-family="{MONO}" '
            f'font-size="10.5" letter-spacing="0.5" fill="{P("muted")}">{escape(right_label)}</text>'
        )
    return "\n".join(parts)


def corner_ticks(w: int, h: int, inset: int = 12, color: str | None = None) -> str:
    """Subtle optical alignment hairlines inside instrument wells."""
    c = color or P("rule_hi")
    L = 6
    coords = [
        (inset, inset, inset + L, inset, inset, inset + L),
        (w - inset, inset, w - inset - L, inset, w - inset, inset + L),
        (inset, h - inset, inset + L, h - inset, inset, h - inset - L),
        (w - inset, h - inset, w - inset - L, h - inset, w - inset, h - inset - L),
    ]
    lines = []
    for x0, y0, x1, y1, x2, y2 in coords:
        lines.append(f'<path d="M{x1} {y1} L{x0} {y0} L{x2} {y2}" fill="none" stroke="{c}" stroke-width="1"/>')
    return "\n".join(lines)
