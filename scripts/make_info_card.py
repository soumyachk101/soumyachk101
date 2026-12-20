"""Set the engineering introduction next to an illustration of the Rasmancha.

[INPUT]: rasmancha supplies the original temple illustration. kolkata and bengal_print share the portfolio style.
[OUTPUT]: info-card.svg describes Soumya’s work and engineering stack. STATIC=1 leaves the birds still.
[POS]: README shows this note after the studio panorama and before the selected work.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import BLUE, INK, MUTED, RULE, SERIF
from kolkata import backdrop, field, rule, title
from profile_plate import plate, text, write
from rasmancha import blocks, landscape

STACK = (
    ("Languages", "Rust, Swift, TypeScript, Python, Go, C++ and SQL"),
    ("Tools", "GPUI, Tauri v2, Loro CRDT and SQLite"),
    ("Platforms", "macOS, Linux and Windows"),
)
HEIGHT = 272
MOTION = """
  @keyframes fly {from {transform:translate(-30px,12px)} to {transform:translate(0,0)}}
  .flock {animation:fly 2.75s ease-out 1}
"""

PHOTO = """
  <clipPath id="view"><rect width="240" height="160" rx="2"/></clipPath>
  <filter id="lift" x="-30%" y="-30%" width="160%" height="175%">
    <feDropShadow dx="1" dy="1" stdDeviation=".7" flood-color="#344e71" flood-opacity=".25"/>
    <feDropShadow dx="2" dy="7" stdDeviation="7" flood-color="#30476d" flood-opacity=".15"/>
  </filter>
  <linearGradient id="tape" x2="1" y2="1">
    <stop stop-color="#f8ddb4"/><stop offset=".5" stop-color="#fddba0"/><stop offset="1" stop-color="#f1c998"/>
  </linearGradient>
"""


def photograph():
    return f"""
      <g transform="translate(38 46) rotate(-4 120 80)" aria-hidden="true">
        <rect x="-10" y="-10" width="260" height="210" rx="2" fill="#fffdf8" filter="url(#lift)"/>
        <g clip-path="url(#view)">{landscape()}</g>
        <rect width="240" height="160" rx="2" fill="none" stroke="#172047" stroke-opacity=".1"/>
        <text x="120" y="186" text-anchor="middle" font-family="{SERIF}" font-size="17"
              font-style="italic" fill="#2c477b">Rasmancha, Bishnupur</text>
        <path transform="rotate(8 120 0)" d="M79-23H166l-1 4 1 4-2 4 2 5-2 5 2 4H79l2-4-2-6 2-5-2-4 2-3Z"
              fill="url(#tape)" fill-opacity=".75"/>
      </g>
    """


def build_svg(static=False):
    notes = (
        "I study computer science and build developer tools.",
        "In Ensembyte, each coding agent gets its own Git worktree.",
        "I use CRDTs to keep desktop clients in sync.",
    )
    body = f"""
      {backdrop(HEIGHT)}
      {photograph()}
      {title(319,51,"About me",34)}
      {rule(497,41,331)}
      {text(320,86,notes[0],17.5,INK)}
      {text(320,117,notes[1],17.5,MUTED)}
      {text(320,141,notes[2],17.5,MUTED)}
      <path d="M320 164.5H828" stroke="{RULE}"/>
    """
    for i, (role, detail) in enumerate(STACK):
        y = 192+i*26
        body += text(320,y,role,15,BLUE,weight=600)
        body += text(418,y,detail,16,INK,weight=500)
    return plate(
        HEIGHT, "About Soumya Chakraborty · B.Tech CSE",
        "An illustration of the Rasmancha accompanies my profile. " + " ".join(notes) + " "
        + ". ".join(value for _, value in STACK) + ".",
        body, defs=field()+PHOTO+blocks(), motion=MOTION, static=static,
    )


if __name__ == "__main__":
    write("info-card.svg", build_svg(os.getenv("STATIC") == "1"))
