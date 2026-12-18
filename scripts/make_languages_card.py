"""Draw the profile's language shares on an illuminated tray of one hundred glass tiles.

[INPUT]: data/languages.json supplies rounded GitHub Linguist shares for public repositories.
[OUTPUT]: languages-card.svg. Each segmented bar and glass tile uses the same validated share.
[POS]: The profile's language panel follows the selected repositories in README.md.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from profile_plate import (
    BLUE,
    GOLD,
    MUTED,
    PAPER,
    PINE,
    ROOT,
    RULE,
    label,
    plate,
    snapshot,
    text,
    write,
)

LANGS = (
    ("Rust", PINE),
    ("TypeScript", BLUE),
    ("Swift", GOLD),
    ("Python", "#c4b7ef"),
    ("Go / C++", "#f1a6a4"),
)

TILE = """
  <linearGradient id="edge" x2="1" y2=".1">
    <stop stop-color="#80c4e8"/><stop offset=".2" stop-color="#24475c"/>
    <stop offset=".5" stop-color="#83d3cb"/><stop offset=".51" stop-color="#0f283a"/>
    <stop offset=".87" stop-color="#1a3852"/><stop offset="1" stop-color="#5582a0"/>
  </linearGradient>
  <g id="tile">
    <path d="M-14 0L0 7.8 14 0v7L0 15-14 7Z" fill="currentColor"/>
    <path d="M-14 0L0 7.8V15L-14 7Z" fill="#011324" opacity=".49"/>
    <path d="M14 0L0 7.8V15L14 7Z" fill="#091421" opacity=".7"/>
    <path d="M-14 0L0-7.8 14 0 0 7.8Z" fill="currentColor"/>
    <path d="M-14 0L0-7.8 14 0 0 7.8Z" fill="url(#facet)"/>
    <path d="M-14 0L0 7.8 14 0" stroke="#fff" stroke-width=".65" stroke-opacity=".65" fill="none"/>
  </g>
  <linearGradient id="facet" x2=".2" y2="1">
    <stop stop-color="white" stop-opacity=".45"/><stop offset=".5" stop-color="white" stop-opacity=".05"/>
    <stop offset="1" stop-color="#091823" stop-opacity=".2"/>
  </linearGradient>
  <radialGradient id="light"><stop stop-color="#255568"/><stop offset="1" stop-color="#193446" stop-opacity="0"/></radialGradient>
"""


def canonical(data):
    source = data.get("percentages") if isinstance(data, dict) else None
    source = source if isinstance(source, dict) else {}
    shares = {}
    for name, _ in LANGS:
        n = source.get(name)
        shares[name] = n if type(n) is int and 0 <= n <= 100 else None
    if sum(n or 0 for n in shares.values()) > 100:
        return dict.fromkeys(shares)
    return shares


def tray(shares):
    colors = [color for name, color in LANGS for _ in range(shares[name] or 0)]
    cells = []
    # Paint back to front. Adjacent rows share one color until its quota runs out.
    for i in range(100):
        row, col = divmod(i, 10)
        x, y = 184 + (col-row)*15, 107 + (col+row)*8.5
        if i < len(colors):
            cells.append(f'<use href="#tile" x="{x}" y="{y}" color="{colors[i]}"/>')
        else:
            cells.append(f'<path d="M{x} {y}l14 8-14 8-14-8Z" fill="none" stroke="#56748a"/>')
    return f"""
      <g transform="translate(12 -18) scale(.9 .815)" aria-hidden="true">
        <path d="M21 194L184 102 347 194v13l-163 93-163-93Z" fill="url(#edge)"/>
        <path d="M21 194L184 102 347 194 184 286Z" fill="#061523" stroke="#94bdce"/>
        <path d="M21 195L184 287 347 195" fill="none" stroke="#bce7fa" stroke-opacity=".68"/>
        <path d="M27 204L184 293 341 204" fill="none" stroke="#bce7fa" stroke-dasharray="1.4 4" stroke-width="3"/>
        <g class="tiles">{"".join(cells)}</g>
      </g>
    """


def display(share):
    return "N/A" if share is None else f"{share}%"


def row(y, name, color, share):
    # Each of the 100 well positions has the same weight as one glass tile.
    result = f"""
       <g transform="translate(388 {y-6}) scale(.77)"><use href="#tile" color="{color}"/></g>
       {text(414,y,name,19,PAPER,weight=600)}
       <path d="M551 {y-6}h200" stroke="{RULE}" stroke-width="10" stroke-dasharray="1.3 .7"/>
       {text(829,y+1,display(share),20,color,mono=True,weight=600,anchor="end")}
    """
    if share:
        result += f'<path d="M551 {y-6}h{share*2}" stroke="{color}" stroke-width="10" stroke-dasharray="1.3 .7"/>'
    return result


def build_svg(data, static=False):
    shares = canonical(data)

    caption = "One tile per percentage point"
    if all(n is None for n in shares.values()):
        caption = "Language data unavailable"
    elif None in shares.values():
        caption = "Empty tiles indicate missing data"
    elif not sum(shares.values()):
        caption = "No bytes in these five groups"
    repositories = data.get("repositories") if isinstance(data, dict) else None
    source = "Selected repositories"
    if isinstance(repositories, dict) and repositories:
        source = f"{len(repositories)} public {'repo' if len(repositories) == 1 else 'repos'}"
    body = f"""
      <ellipse cx="166" cy="150" rx="222" ry="158" fill="url(#light)" opacity=".68"/>
      {text(29,42,"Language mix",30,PAPER,weight=650,spacing="-.8")}
      {tray(shares)}
      {text(177,250,caption,14,MUTED,anchor="middle")}
      {label(377,39,"GITHUB LINGUIST",BLUE)}
      {text(829,39,f"Byte share · {source}",15,MUTED,anchor="end")}
      <path d="M377 54.5H829" stroke="{RULE}"/>
    """
    for i, (name, color) in enumerate(LANGS):
        body += row(86 + i*40, name, color, shares[name])
    summary = ", ".join(f"{name} {display(value)}" for name, value in shares.items())
    return plate(270, "Language mix · "+summary,
                 "GitHub Linguist byte shares for five groups across selected public repositories. "+caption+".",
                 body, defs=TILE, static=static, motion="""
                 @keyframes lower {from {transform:translateY(-4px)} to {transform:translateY(0)}}
                 .tiles {animation:lower .9s ease-out 1}""")


if __name__ == "__main__":
    write("languages-card.svg", build_svg(snapshot(ROOT/"data"/"languages.json"), os.getenv("STATIC") == "1"))
