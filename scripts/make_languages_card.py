"""Play the selected repositories' language mix on a miniature turntable.

[INPUT]: The Linguist snapshot supplies grouped bytes and shares. portfolio_art embeds the GitHub cat.
[OUTPUT]: build_svg draws a desktop or stacked mobile record with Fraunces figures and a matching track list.
[POS]: The local workflow and the Vercel routes call the same renderer. STATIC=1 keeps the stylus still.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from html import escape

from bengal_print import BLUE, INK, MUTED, RULE, figure, figure_style
from kolkata import backdrop, field, title
from portfolio_art import image
from profile_plate import ROOT, count, snapshot, text, write
from theme import close_svg, open_svg

COLORS = {
    "Rust": "#ed6432",
    "Swift": "#8753ec",
    "TypeScript": "#1669e9",
    "HTML": "#c22e75",
    "Python": "#009780",
    "Other": "#597391",
}
ALTERNATES = ("#bc8211", "#156566", "#a13c45", "#5158b2", "#3b8ea5")

# --- রেকর্ড আর প্লেয়ারের রং ও আলো ------------------------------------------

MATERIALS = """
  <linearGradient id="body" x2=".42" y2="1">
    <stop stop-color="#eef8ff"/><stop offset=".18" stop-color="#c5ddfc"/>
    <stop offset=".54" stop-color="#eff6ff"/><stop offset=".81" stop-color="#b9d5fb"/>
    <stop offset="1" stop-color="#86ade3"/>
  </linearGradient>
  <linearGradient id="lip" x2="1" y2="0">
    <stop stop-color="#3862ab"/><stop offset=".04" stop-color="#a5c4ed"/>
    <stop offset=".29" stop-color="#416dbc"/><stop offset=".53" stop-color="#2e549a"/>
    <stop offset=".88" stop-color="#729bdd"/><stop offset=".97" stop-color="#cee6ff"/>
    <stop offset="1" stop-color="#3763ac"/>
  </linearGradient>
  <linearGradient id="chrome" x2=".76" y2="1">
    <stop stop-color="#7892c0"/><stop offset=".15" stop-color="#fff"/>
    <stop offset=".3" stop-color="#a0b4ce"/><stop offset=".49" stop-color="#e5f5ff"/>
    <stop offset=".52" stop-color="#8296b5"/><stop offset=".68" stop-color="#465e80"/>
    <stop offset=".91" stop-color="#f8fcff"/><stop offset="1" stop-color="#768da9"/>
  </linearGradient>
  <linearGradient id="vinyl" x2="1" y2=".64">
    <stop stop-color="#05132e"/><stop offset=".25" stop-color="#182c58"/>
    <stop offset=".42" stop-color="#08152f"/><stop offset=".69" stop-color="#0e2246"/>
    <stop offset="1" stop-color="#040c21"/>
  </linearGradient>
  <linearGradient id="cobalt" x2=".26" y2="1">
    <stop stop-color="#7cdcff"/><stop offset=".23" stop-color="#228cff"/>
    <stop offset=".59" stop-color="#063fd6"/><stop offset="1" stop-color="#001d75"/>
  </linearGradient>
  <linearGradient id="needle" x2="1" y2=".41">
    <stop stop-color="#405276"/><stop offset=".25" stop-color="#ebfcff"/>
    <stop offset=".55" stop-color="#b2cdee"/><stop offset=".69" stop-color="#fff"/>
    <stop offset="1" stop-color="#637da1"/>
  </linearGradient>
  <linearGradient id="light" x2="1" y2="0">
    <stop stop-color="#b5dfff" stop-opacity="0"/><stop offset=".42" stop-color="#a6d5ff" stop-opacity=".3"/>
    <stop offset=".52" stop-color="#fff" stop-opacity=".48"/><stop offset="1" stop-color="#cfe9ff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="label">
    <stop stop-color="#fff"/><stop offset=".91" stop-color="#fff"/>
    <stop offset="1" stop-color="#acbeef"/>
  </radialGradient>
  <filter id="shadow" x="-25%" y="-25%" width="160%" height="165%">
    <feDropShadow dx="0" dy="8" stdDeviation="7" flood-color="#294887" flood-opacity=".27"/>
  </filter>
  <filter id="raise" x="-50%" y="-50%" width="200%" height="200%">
    <feDropShadow dx="1" dy="3" stdDeviation="2.3" flood-color="#06163f" flood-opacity=".45"/>
  </filter>
  <clipPath id="photo"><circle r="48"/></clipPath>
  <g id="screw">
    <circle r="4.5" fill="url(#chrome)" stroke="#718db8"/>
    <path d="M-2.5 2.5 2.5-2.5" stroke="#3b5480"/>
  </g>
  <g id="glare">
    <path d="M-40-96A104 104 0 0 1 40-96L0 0Z" fill="url(#light)"/>
    <path d="M-2-103L0 0 7-103Z" fill="#d9efff" opacity=".15"/>
  </g>
  <g id="joint">
    <circle r="24" fill="#263f70" stroke="#8baad1" stroke-width="3"/>
    <circle r="20" fill="url(#chrome)" stroke="#fff"/>
    <circle r="14" fill="#294673"/>
    <circle r="12" fill="url(#chrome)"/>
    <circle r="8" fill="url(#cobalt)" stroke="#d6ebff"/>
  </g>
"""

MOTION = """
  @media (prefers-reduced-motion:no-preference){
    .tonearm {animation:lower 1.65s cubic-bezier(.22,.7,.22,1) 1}
    .gloss {animation:rotate 2.6s cubic-bezier(.22,.7,.22,1) 1}
    @keyframes lower {from{transform:rotate(-18deg)}to{transform:rotate(0deg)}}
    @keyframes rotate {from{transform:rotate(-140deg)}to{transform:rotate(0deg)}}
  }
"""


def tracks(data):
    shares = data.get("percentages")
    if not isinstance(shares, dict) or len(shares) > 6:
        return []
    if any(not isinstance(k, str) or type(n) not in (int, float) or not 0 <= n <= 100
           for k, n in shares.items()) or abs(sum(shares.values()) - 100) > .001:
        return []
    sizes = data.get("group_bytes")
    names = sorted(shares, key=lambda k: (k == "Other", -shares[k], -(count(sizes, k) or 0), k))
    return [(k, COLORS.get(k, ALTERNATES[i % len(ALTERNATES)]), shares[k]) for i, k in enumerate(names)]


def share_label(value):
    return f"{value:g}%" if value else "<0.1%"


def byte_label(n):
    if type(n) is not int or n < 0:
        return ""
    for scale, suffix in ((1_000_000_000, "GB"), (1_000_000, "MB"), (1_000, "KB")):
        if n >= scale:
            return f"{n / scale:.2f}".rstrip("0").rstrip(".") + " " + suffix
    return f"{n} B"


def record(rows):
    """Use the same rounded shares for the grooves and the labels."""
    arcs = []
    position = 0
    for name, color, share in rows:
        if not share:
            continue
        arcs.append(
            f'<circle transform="rotate(-112)" r="114" pathLength="100" stroke="{color}" '
            f'stroke-dasharray="{share:g} {100-share:g}" stroke-dashoffset="{-position:g}" '
            f'fill="none" stroke-width="15"><title>{escape(name)} {share:g}%</title></circle>'
        )
        position += share
    grooves = "".join(
        f'<circle r="{r}" stroke-width="{.95 if r % 9 == 0 else .5}"/>'
        for r in range(58, 106, 2)
    )
    return f"""
      <g transform="translate(149 145)">
        <circle cy="4" r="135" fill="#415884" stroke="#ddedff" stroke-width="2"/>
        <circle r="134" fill="url(#chrome)" stroke="#7994b9"/>
        <circle r="130" fill="#1d3159" stroke="#fff"/>
        <circle r="127" fill="#07142c" stroke="#bed8f9" stroke-width="3" stroke-dasharray="1 4"/>
        <circle r="114" fill="url(#vinyl)" stroke="#506181" stroke-width="15"/>
        {''.join(arcs)}
        <circle r="120" fill="none" stroke="#fff" stroke-opacity=".32"/>
        <circle r="108" fill="none" stroke="#050b25" stroke-opacity=".35"/>
        <g fill="none" stroke="#abe2ff" stroke-opacity=".28">{grooves}</g>
        <g class="gloss">
          <use href="#glare" transform="rotate(-41)"/>
          <use href="#glare" transform="rotate(139)" opacity=".76"/>
          <use href="#glare" transform="rotate(49) scale(.55 1)" opacity=".32"/>
          <use href="#glare" transform="rotate(229) scale(.55 1)" opacity=".32"/>
        </g>
        <circle r="55" fill="url(#cobalt)" stroke="#8daadc"/>
        <circle r="50.5" fill="url(#label)"/>
        <g clip-path="url(#photo)">{image("github-cat.jpg",-48,-48,96,96)}</g>
      </g>
    """


def player(rows):
    grooves = "".join(f'<path d="M{22+i*6} 296v11"/>' for i in range(17))
    return f"""
    <g aria-hidden="true">
      <g filter="url(#shadow)">
        <rect y="6" width="350" height="319" rx="24" fill="url(#lip)" stroke="#476dab"/>
        <rect width="350" height="319" rx="24" fill="url(#body)" stroke="#82a6d8"/>
        <rect x="3" y="3" width="344" height="313" rx="21" fill="none" stroke="#fff" stroke-width="2"/>
      </g>
      <use href="#screw" x="19" y="19"/>
      <use href="#screw" x="331" y="19"/>
      <g stroke="#526c9a" stroke-linecap="round" stroke-width="2.4">{grooves}</g>
      <g transform="translate(0 1.5)" stroke="white" opacity=".74">{grooves}</g>
      {record(rows)}
      <path d="M313 111V222" stroke="#fff" stroke-width="7" stroke-linecap="round"/>
      <path d="M313 111V222" stroke="#385278" stroke-width="4" stroke-linecap="round"/>
      <rect x="302" y="134" width="22" height="14" rx="3" fill="url(#chrome)" stroke="#5975a4"/>
      <path d="M304 141H322" stroke="#193965"/>
      <g transform="translate(300 52)" filter="url(#raise)">
        <use href="#joint"/>
        <g class="tonearm">
          <path d="M3-17L-6 80Q-8 96-23 109L-61 143" stroke="#293e62" stroke-width="12" stroke-linecap="round" fill="none"/>
          <path d="M3-17L-6 80Q-8 96-23 109L-61 143" stroke="url(#needle)" stroke-width="9" stroke-linecap="round" fill="none"/>
          <path d="M1-17L-8 80Q-10 95-25 108L-61 141" stroke="white" opacity=".86" stroke-width="1.3" fill="none"/>
          <g transform="translate(-59 140) rotate(48)">
            <rect x="-11" y="-11" width="22" height="40" rx="4" fill="#112451" stroke="#92b7eb"/>
            <rect x="-8" y="-9" width="16" height="29" rx="2" fill="url(#cobalt)"/>
            <path d="M-4-2H4M-4 3H4M-4 8H4" stroke="#d5f6ff" stroke-width="1.5"/>
            <rect x="-7" y="23" width="14" height="6" rx="2" fill="#ffc14b"/>
          </g>
          <circle r="8" fill="url(#chrome)" stroke="#486083"/>
        </g>
      </g>
      <g transform="translate(310 272)" filter="url(#raise)">
        <circle r="31" fill="none" stroke="#475a77" stroke-width="4" stroke-dasharray="1.2 6.92"/>
        <circle r="25" fill="#3e5c8b" stroke="#f7feff"/>
        <circle r="21" fill="url(#chrome)" stroke="#6580ac"/>
        <circle r="16" fill="url(#cobalt)" stroke="white"/>
        <path d="M0-10V-15" stroke="white" stroke-width="3" stroke-linecap="round" transform="rotate(42)"/>
      </g>
      <circle cx="268" cy="294" r="5" fill="#008679" stroke="#fff"/>
      <circle cx="268" cy="294" r="2.6" fill="#52ffd1"/>
    </g>
    """


# --- ভাষার চিহ্ন ---------------------------------------------------------

def mark(name, color):
    if name == "Rust":
        teeth = "".join(f'<path transform="rotate({i*22.5})" d="M-2-13 0-17 2-13Z"/>' for i in range(16))
        return (f'<g fill="{color}">{teeth}<circle r="14.2"/></g><circle r="11" fill="white"/>'
                f'<path d="M-7-6H2Q9-6 7-1Q6 1 4 1Q6 1 6 4H8V6H3Q2 1 0 2H-2V4H0V6H-7V4H-5V-4H-7ZM-2-4V-1H2Q5-2 2-4Z" fill="{color}" fill-rule="evenodd"/>')
    if name == "Swift":
        return (f'<rect x="-15" y="-15" width="30" height="30" rx="7" fill="{color}"/>'
                '<path d="M-11-6Q-3 0 1 1L-8-9 5 1Q8-3 4-11Q12-5 10 4L12 10Q8 6 5 8Q-6 13-12 3Q-5 7 0 5Z" fill="white"/>')
    if name == "Python":
        return (f'<path id="python-block" d="M-8-8V-12Q-8-15 0-15Q8-15 8-11V-3Q8 0 3 0H-3Q-9 0-9 7Q-15 7-15 0Q-15-7-11-7H1V-8ZM-5-12a1.25 1.25 0 1 0 2.5 0a1.25 1.25 0 1 0-2.5 0" fill-rule="evenodd" fill="{color}"/>'
                '<use href="#python-block" transform="rotate(180) translate(-1 -1)"/>')
    if name == "HTML":
        return (f'<path d="M-14-15H14L11 12 0 16-11 12Z" fill="{color}"/>'
                '<path d="M8-8H-8L-7 0H6L5 6 0 8-5 6-5 3" stroke="white" stroke-width="3" fill="none"/>')
    if name == "Other":
        return (f'<circle r="15" fill="{color}"/>'
                '<path stroke="#fff" stroke-width="4" stroke-linecap="round" d="M-7 0h.1M0 0h.1M7 0h.1"/>')
    if name == "TypeScript":
        return (f'<rect x="-15" y="-15" width="30" height="30" rx="5" fill="{color}"/>'
                + text(1,9,"TS",14,"white",weight=750,anchor="middle"))
    return (f'<path d="M0-16L14-8V8L0 16-14 8V-8Z" fill="{color}"/>'
            '<path d="M-4-5-9 0-4 5M4-5 9 0 4 5" stroke="#fff" stroke-width="2.2" fill="none"/>')


def track(y, name, color, share, byte_count):
    label = name if len(name) <= 14 else name[:13] + "…"
    return f"""
      <g transform="translate(0 {y})">
        <g transform="translate(18 0) scale(.9)">{mark(name, color)}</g>
        {text(47,7,label,20 if len(label) <= 11 else 17,INK,weight=610,spacing="-.4")}
        {text(293,6,byte_label(byte_count),15,MUTED,anchor="end")}
        {figure(406,9,share_label(share),28,anchor="end")}
      </g>
    """


def build_svg(data, static=False, *, mobile=False):
    data = data if isinstance(data, dict) else {}
    byte_counts = data.get("group_bytes")
    repos = data.get("repositories")
    scope = ""
    if isinstance(repos, dict) and repos:
        scope = f"{len(repos)} public " + ("repository" if len(repos) == 1 else "repositories")
    rows = tracks(data)
    width, height = (470, 684) if mobile else (860, 386)
    deck = "translate(86 80) scale(.85)" if mobile else "translate(24 28)"
    listing = "translate(31 375)" if mobile else "translate(418 79)"
    size = byte_label(data.get("total_bytes"))
    caption = "GitHub Linguist" + (f" · {size} total" if size else "")
    if rows:
        step = min(56, 258 / len(rows))
        start = (258 - step * len(rows)) / 2
        lines = "".join(
            track(start + step * (i + .5), name, color, value, count(byte_counts, name))
            + f'<path d="M0 {start+step*(i+1):g}H406" stroke="{RULE}"/>'
            for i, (name, color, value) in enumerate(rows)
        )
    else:
        status = "No language bytes detected" if count(data, "total_bytes") == 0 else "Language data unavailable"
        lines = text(0,130,status,21,INK,weight=560)
    body = f"""
      {backdrop(height)}
      <g transform="{deck}">{player(rows)}</g>
      <g transform="{listing}">
        {lines}
        {text(0,284,caption,15,MUTED,weight=480)}
      </g>
    """
    heading_x = 29 if mobile else 418
    body += title(heading_x, 51 if mobile else 57, "Language mix", 33)
    body += text(width-32, 46 if mobile else 52, scope, 14, BLUE, anchor="end", weight=560)
    summary = ", ".join(f"{name} {share_label(value)}" for name, _, value in rows) if rows else status
    defs = field() + MATERIALS + figure_style()
    motion = "" if static else MOTION
    svg = open_svg(width, height, "Language mix · "+summary, motion, defs)
    if static and mobile:
        svg = svg.replace("<svg ", '<svg id="still" ', 1)
    markup = f"""{svg}
      <desc>GitHub Linguist byte shares by language. {escape(summary)}. {caption}.</desc>
      <clipPath id="sheet"><rect width="{width}" height="{height}" rx="18"/></clipPath>
      <g clip-path="url(#sheet)">{body}</g>
      <rect x=".5" y=".5" width="{width-1}" height="{height-1}" rx="18" fill="none" stroke="{RULE}"/>
      {close_svg()}"""
    return "\n".join(line.rstrip() for line in markup.splitlines() if line.strip()) + "\n"


if __name__ == "__main__":
    static = os.getenv("STATIC") == "1"
    data = snapshot(ROOT / "data" / "languages.json")
    for mobile, filename in ((False, "languages-card.svg"), (True, "languages-mobile.svg")):
        write(filename, build_svg(data, static, mobile=mobile))
