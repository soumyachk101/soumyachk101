"""Show one hundred percentage points as a tray of colored glass tiles.

[INPUT]: data/languages.json supplies rounded GitHub Linguist shares and dates for pinned records.
[OUTPUT]: languages-card.svg. The legend and tray consume the same validated shares.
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

LANGS = [
    ("Rust", PINE, "Agent runtimes, Tauri desktops and thread pools"),
    ("TypeScript", BLUE, "React clients and Algorand contracts"),
    ("Swift", GOLD, "Hydra agents and Git worktrees on macOS"),
    ("Python", "#c4b7ef", "DrishtiNet risk graphs and automation"),
    ("Go / C++", "#f1a6a4", "Sockets, system probes and IPC"),
]

TILE = """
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
    for name, *_ in LANGS:
        n = source.get(name)
        shares[name] = n if type(n) is int and 0 <= n <= 100 else None
    if sum(n or 0 for n in shares.values()) > 100:
        return dict.fromkeys(shares)
    return shares


def tray(shares):
    colors = [color for name, color, _ in LANGS for _ in range(shares[name] or 0)]
    cells = []
    # Paint back to front. Adjacent rows share one color until its quota runs out.
    for i in range(100):
        row, col = divmod(i, 10)
        x, y = 184 + (col-row)*15, 107 + (col+row)*8.5
        if i < len(colors):
            cells.append(f'<use href="#tile" x="{x}" y="{y}" color="{colors[i]}"/>')
        else:
            cells.append(f'<path d="M{x} {y}l14 8-14 8-14-8Z" fill="none" stroke="#56748a"/>')
    return "".join(cells)


def build_svg(data, static=False):
    shares = canonical(data)

    def display(name):
        n = shares[name]
        return "N/A" if n is None else f"{n}%"

    caption = "One tile per percentage point"
    if all(n is None for n in shares.values()):
        caption = "Language data unavailable"
    elif None in shares.values():
        caption = "Empty tiles indicate missing data"
    elif not sum(shares.values()):
        caption = "No bytes in these five groups"
    body = f"""
      <ellipse cx="175" cy="189" rx="227" ry="158" fill="url(#light)" opacity=".6"/>
      {text(29,51,"Language mix",34,PAPER,weight=650,spacing="-1")}
      {label(829,45,"GITHUB LINGUIST",BLUE,"end")}
      <path d="M31 71.5H829" stroke="{RULE}"/>
      <g aria-hidden="true">
        <path d="M21 190L184 98 347 190v7l-163 93-163-93Z" fill="#132235" stroke="#4e677b"/>
        <path d="M21 190L184 98 347 190 184 282Z" fill="#07101b" stroke="#56768d"/>
        <g class="tiles">{tray(shares)}</g>
      </g>
      {text(184,315,caption,14,MUTED,anchor="middle")}
    """
    for i, (name, color, detail) in enumerate(LANGS):
        y = 102 + i*49
        body += f'<g transform="translate(387 {y-7}) scale(.66)"><use href="#tile" color="{color}"/></g>'
        body += text(412,y,name,18,PAPER,weight=600)
        body += text(829,y+3,display(name),20,color,mono=True,weight=600,anchor="end")
        if shares[name] == 0:
            detail = "Under 1% of selected language bytes"
        body += text(412,y+19,detail,14,MUTED)
        if i < len(LANGS)-1:
            body += f'<path d="M376 {y+28}.5H829" stroke="{RULE}"/>'
    footnote = "Byte share within these five language groups."
    body += f'<path d="M31 340.5H829" stroke="{RULE}"/>' + text(31,370,footnote,15,MUTED)
    pinned = data.get("pinned", {}) if isinstance(data, dict) else {}
    if pinned:
        note = " · ".join(f"{repo.split('/')[-1]} snapshot {date}" for repo, date in pinned.items())
        body += text(829,370,note,14,GOLD,anchor="end")
        footnote += " " + note + "."
    summary = ", ".join(f"{k} {display(k)}" for k in shares)
    return plate(391,"Language mix · "+summary,footnote+" "+caption+".",body,defs=TILE,static=static,
                 motion="@keyframes lower {from {transform:translateY(-8px)} to {transform:translateY(0)}}.tiles {animation:lower .9s ease-out 1}")


if __name__ == "__main__":
    write("languages-card.svg", build_svg(snapshot(ROOT/"data"/"languages.json"), os.getenv("STATIC") == "1"))
