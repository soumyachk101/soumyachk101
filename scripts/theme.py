"""Shared SVG primitives for Soumya Chakraborty's profile.

[INPUT]: Renderers supply a viewBox, accessible title, paint definitions and optional CSS.
[OUTPUT]: Palette, typography, graphite background, edge lighting and motion controls.
[POS]: Project, contribution and metric renderers draw on this frame. profile_plate adds editorial copy.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from html import escape

PAL = {
    "chassis":   "#0b1018",
    "chassis2":  "#18232f",
    "surface":   "#131e2a",
    "surface2":  "#1b2a38",
    "well":      "#070c13",
    "track":     "#1f2c39",
    "rule":      "#2b3b4b",
    "rule_hi":   "#43596c",
    "ink":       "#f3f6fa",
    "muted":     "#b1bfce",
    "subtle":    "#91a6ba",
    "champagne": "#f1d198",
    "champ_hi":  "#ffebc5",
    "champ_lo":  "#595043",
    "champ_bg":  "#191612",
    "sage":      "#61bba6",
    "sage_hi":   "#86ddc2",
    "sage_lo":   "#2c4e3f",
    "sage_bg":   "#121d18",
    "steel":     "#77a6cf",
    "steel_hi":  "#96c7f1",
    "steel_lo":  "#344659",
    "steel_bg":  "#131922",
    "bronze":    "#dfa573",
    "garnet":    "#c2706d",
    "garnet_hi": "#f3a49e",
    "garnet_lo": "#573131",
    "garnet_bg": "#1c1314",
}

MONO = "'SFMono-Regular', Menlo, Consolas, 'Liberation Mono', monospace"
SANS = "'SF Pro Display', -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Arial, sans-serif"


def P(key: str) -> str:
    return PAL[key]


def crisp_style(extra: str = "") -> str:
    base = (
        "text{-webkit-font-smoothing:antialiased;font-variant-numeric:tabular-nums}"
        "@media (prefers-reduced-motion: reduce){*{animation:none !important;transition:none !important;}}"
    )
    if "@keyframes" in extra:
        base += ":root:target *{animation:none !important;transition:none !important;}"
    return f"<style>{base}{extra}</style>"


def open_svg(w: int, h: int, title: str = "", extra_css: str = "", extra_defs: str = "") -> str:
    still = ' id="still"' if w == 860 or "@keyframes" in extra_css else ""
    aria = f' role="img" aria-label="{escape(title)}"' if title else ""
    ttl = f"<title>{escape(title)}</title>\n" if title else ""
    defs = f"<defs>\n{FRAME_PAINT if w == 860 else ''}{extra_defs}</defs>"
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg"{still} width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}"{aria} text-rendering="geometricPrecision" '
        f'shape-rendering="geometricPrecision">\n{ttl}{crisp_style(extra_css)}\n{defs}\n'
    )


def close_svg() -> str:
    return "</svg>\n"


FRAME_PAINT = f"""
  <linearGradient id="gPlate" x2=".94" y2="1">
    <stop stop-color="{P('chassis2')}"/><stop offset=".52" stop-color="{P('chassis')}"/>
    <stop offset="1" stop-color="#0e1722"/>
  </linearGradient>
  <linearGradient id="gRim" x2=".65" y2="1">
    <stop stop-color="#63788c"/><stop offset=".27" stop-color="#34495d"/>
    <stop offset=".7" stop-color="#1e2a39"/><stop offset="1" stop-color="#405363"/>
  </linearGradient>
"""


def chassis_rect(w: int, h: int, rx: int = 14, fill: str | None = None, stroke: str | None = None) -> str:
    paint = fill or ("url(#gPlate)" if w == 860 else P("chassis"))
    edge = stroke or ("url(#gRim)" if w == 860 else P("rule_hi"))
    return (
        f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" '
        f'fill="{paint}" stroke="{edge}"/>'
        f'<path d="M{rx} 1.5H{w - rx}" stroke="#c0deff" stroke-opacity=".09"/>'
    )
