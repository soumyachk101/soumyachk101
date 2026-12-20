"""Draw a single example of each project's workflow below the project description.

[INPUT]: bengal_print supplies the portfolio inks. theme supplies UI and code fonts.
[OUTPUT]: hydra, gate, review, treasury and network each return a 420 × 74 SVG strip.
[POS]: make_project_cards shares each strip across layouts. Examples use no live account data.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from html import escape

from bengal_print import INK, MUTED, TEAL
from theme import MONO, SANS

BORDER = "#cad8eb"
BLUE = "#1c5ac3"
PURPLE = "#6549a7"
CHECK = "M-5 0-1 4 6-5"
BRANCH = "M-5-4V5M-5 3Q5 3 5-3M-7-6a2 2 0 1 0 4 0a2 2 0 1 0-4 0M-7 7a2 2 0 1 0 4 0a2 2 0 1 0-4 0M3-5a2 2 0 1 0 4 0a2 2 0 1 0-4 0"


def text(x, y, value, size, color=INK, *, weight=500, font=SANS, spacing=0, anchor="start"):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'font-family="{font}" letter-spacing="{spacing}" '
            f'text-anchor="{anchor}">{escape(value)}</text>')


def glyph(x, y, d, color):
    return (f'<path transform="translate({x} {y})" d="{d}" fill="none" stroke="{color}" '
            'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')


def hydra():
    """A Git branch links the task in each Hydra worktree to its current state."""
    states = (
        ("ui/settings", "Coding", BLUE, '<path class="spin" d="M0-6A6 6 0 1 1-6 0" stroke="currentColor" stroke-width="2" fill="none"/>'),
        ("test/sync", "Testing", PURPLE, glyph(0, 0, "M-5 4V-2M0 5V-6M5 3V-3", PURPLE)),
        ("docs/setup", "Ready", TEAL, glyph(0, 0, CHECK, TEAL)),
    )
    parts = [f'<path d="M145 14V60M281 14V60" stroke="{BORDER}"/>']
    for x, (name, state, color, marker) in zip((17, 160, 297), states):
        parts.append(f"""
          {glyph(x+5,23,BRANCH,MUTED)}
          {text(x+20,28,name,13.5,INK,font=MONO)}
          <g transform="translate({x+5} 51)" color="{color}">{marker}</g>
          {text(x+20,56,state,14.5,color,weight=650)}
        """)
    return "".join(parts)


def gate():
    checks = "".join(f"""
        <rect x="{x}" y="10" width="15" height="15" rx="4" fill="#d1f2e8"/>
        {glyph(x+7.5,17.5,"M-4 0-1 3 4-3",TEAL)}
        {text(x+23,22,title,14.5,weight=550)}
    """ for x,title in ((17,"Code"), (104,"Dependencies"), (250,"Secrets")))
    return f"""
      {checks}
      <path d="M0 35.5H420" stroke="{BORDER}"/>
      {glyph(25,55,"M0-9 8-6V-1Q8 5 0 9Q-8 5-8-1V-6ZM-3-1 0 2 4-3",TEAL)}
      {text(44,60,"Release gate",15.5,weight=650)}
      <g class="notice">
        <rect x="334" y="42" width="72" height="25" rx="12" fill="#ddf6ec" stroke="#98d6c3"/>
        {glyph(350,54,CHECK,TEAL)}
        {text(364,59,"Pass",14.5,TEAL,weight=650)}
      </g>
    """


def review():
    return f"""
      <rect width="420" height="35" fill="#e3f7ef"/>
      {text(17,23,"+  return retries || DEFAULT",14.5,"#0b614a",font=MONO)}
      <g class="notice">
        {glyph(26,54,"M-8-7H8V4H0L-5 8V4H-8ZM-4-3H4M-4 0H1",PURPLE)}
        {text(45,60,"Use ?? to keep zero retries valid.",15.5,weight=550)}
      </g>
    """


def treasury():
    return f"""
      <rect x="15" y="13" width="77" height="48" rx="6" fill="#0c514b"/>
      <path d="M42 60 89 20M55 60 91 30M68 60 91 42" stroke="#58a68f" fill="none"/>
      <rect x="23" y="22" width="16" height="12" rx="2" fill="#ffe7a8"/>
      <path d="M30 22V34M23 28H39" stroke="#b99456"/>
      <path d="M25 50H58" stroke="#fff" stroke-linecap="round" stroke-width="2.5" stroke-dasharray=".1 4"/>
      {text(105,33,"Treasury",16.5,weight=650)}
      {text(105,52,"Algorand",13.5,MUTED)}
      <g class="notice">
        <rect x="192" y="19" width="103" height="36" rx="8" fill="#086757"/>
        {text(244,42,"x402 claim",14.5,"white",weight=620,anchor="middle")}
        <rect x="304" y="19" width="103" height="36" rx="8" fill="#f4fafe" stroke="{BORDER}"/>
        {text(355,42,"Yield vault",14.5,weight=620,anchor="middle")}
      </g>
    """


def network():
    nodes = (
        (58,"Gateway","M-8-1H8V6H-8ZM-5-1V-7M5-1V-7M-4 2h1m4 0h1"),
        (209,"API","M-5-4-9 0-5 4M5-4 9 0 5 4M2-7-2 7"),
        (361,"Database","M-7-5a7 3 0 1 0 14 0a7 3 0 1 0-14 0V5a7 3 0 0 0 14 0V-5M-7 0a7 3 0 0 0 14 0"),
    )
    route = "".join(f"""
        <circle cx="{x}" cy="26" r="17" fill="#e2edff" stroke="#91b3ec"/>
        {glyph(x,26,path,BLUE)}
        {text(x,63,name,14.5,weight=600,anchor="middle")}
    """ for x,name,path in nodes)
    return f"""
      <path d="M58 26H361" stroke="#809bcc" stroke-width="1.6"/>
      <path d="M58 26H361" stroke="{BLUE}" stroke-width="2" stroke-dasharray="26 360" stroke-dashoffset="-314" class="pass"/>
      <path d="M133 21l9 5-9 5ZM283 21l9 5-9 5Z" fill="{BLUE}"/>
      {route}
    """
