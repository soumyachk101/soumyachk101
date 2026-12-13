"""Shared typesetting and composition for the 860-wide profile artwork.

[INPUT]: theme supplies the frame, fonts, palette and motion controls. data/ supplies snapshots.
[OUTPUT]: snapshot and count validate records. text and label escape copy. plate clips artwork and adds its description. write saves the result.
[POS]: Identity, honors, highlights, languages and contact cards use the same margins and type scale.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import json
from html import escape
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent
PAPER, MUTED, INK = P("ink"), P("muted"), P("chassis")
PINE, GOLD, BLUE, RULE = P("sage_hi"), P("champagne"), P("steel_hi"), P("rule")


def snapshot(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def count(data, name):
    val = data.get(name) if isinstance(data, dict) else None
    return val if type(val) is int and val >= 0 else None


def metric(value, suffix=""):
    return f"{value:,}{suffix}" if value is not None else "—"


def text(x, y, value, size=14, color=PAPER, *, mono=False, weight=400, spacing=None, anchor=None):
    attributes = f' font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" fill="{color}"'
    if spacing is not None:
        attributes += f' letter-spacing="{spacing}"'
    if anchor:
        attributes += f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}"{attributes}>{escape(str(value))}</text>'


def label(x, y, value, color=MUTED, anchor=None):
    return text(x, y, value, 12, color, mono=True, spacing=".9", weight=550, anchor=anchor)


def plate(height, title, description, body, *, defs="", motion="", static=False):
    css = ""
    if motion and not static:
        css = f"@media (prefers-reduced-motion:no-preference){{{motion}}}"
    clip = f'<clipPath id="page"><rect x="1" y="1" width="858" height="{height-2}" rx="13"/></clipPath>'
    markup = (
        open_svg(860, height, title, css, clip + defs)
        + f'<desc>{escape(description)}</desc>\n'
        + chassis_rect(860, height)
        + f'\n<g clip-path="url(#page)">{body}</g>\n'
        + close_svg()
    )
    return "\n".join(line.rstrip() for line in markup.splitlines() if line.strip()) + "\n"


def write(filename, svg):
    (ROOT / filename).write_text(svg, encoding="utf-8")
    print(f"wrote {filename}")
