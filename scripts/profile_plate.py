"""Shared typesetting and composition for the 860-wide profile artwork.

[INPUT]: bengal_print supplies paper. theme supplies fonts and motion controls. data/ supplies snapshots.
[OUTPUT]: snapshot and count validate records. text escapes copy. plate clips artwork and adds its description. write saves the result.
[POS]: The portfolio panels share a frame. The wider hero image uses only the data and text helpers.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import json
from html import escape
from pathlib import Path

from bengal_print import INK, RULE, paper
from theme import MONO, SANS, close_svg, open_svg

ROOT = Path(__file__).resolve().parent.parent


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


def text(x, y, value, size=14, color=INK, *, mono=False, weight=400, spacing=None, anchor=None):
    attributes = f' font-family="{MONO if mono else SANS}" font-size="{size}" font-weight="{weight}" fill="{color}"'
    if spacing is not None:
        attributes += f' letter-spacing="{spacing}"'
    if anchor:
        attributes += f' text-anchor="{anchor}"'
    return f'<text x="{x}" y="{y}"{attributes}>{escape(str(value))}</text>'


def plate(height, title, description, body, *, defs="", motion="", static=False):
    css = ""
    if motion and not static:
        css = f"@media (prefers-reduced-motion:no-preference){{{motion}}}"
    clip = f'<clipPath id="page"><rect width="860" height="{height}" rx="16"/></clipPath>'
    markup = (
        open_svg(860, height, title, css, clip + defs)
        + f'<desc>{escape(description)}</desc>\n'
        + paper(height)
        + f'\n<g clip-path="url(#page)">{body}</g>\n'
        + f'<rect x=".5" y=".5" width="859" height="{height-1}" rx="16" fill="none" stroke="{RULE}"/>'
        + close_svg()
    )
    return "\n".join(line.rstrip() for line in markup.splitlines() if line.strip()) + "\n"


def write(filename, svg):
    (ROOT / filename).write_text(svg, encoding="utf-8")
    print(f"wrote {filename}")
