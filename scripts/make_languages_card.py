"""Compare the selected repositories by their GitHub Linguist language shares.

[INPUT]: data/languages.json supplies byte shares. kolkata supplies the portfolio heading and dot field.
[OUTPUT]: languages-card.svg uses the same validated shares for the colored bar and Fraunces percentages.
[POS]: The language summary follows the activity charts. STATIC=1 leaves the key at rest.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import INK, MUTED, RULE, figure, figure_style
from kolkata import backdrop, field, rule, title
from profile_plate import ROOT, plate, snapshot, text, write

LANGS = (
    ("Rust", "#ed7039"),
    ("TypeScript", "#2565db"),
    ("Swift", "#7454cc"),
    ("Python", "#008579"),
    ("Go / C++", "#628096"),
)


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


def build_svg(data, static=False):
    shares = canonical(data)
    repositories = data.get("repositories") if isinstance(data, dict) else None
    if isinstance(repositories, dict) and repositories:
        n = len(repositories)
        scope = f"{n} public " + ("repository" if n == 1 else "repositories")
    else:
        scope = "Selected repositories"
    caption = "Share of bytes across the five language groups shown"
    if all(value is None for value in shares.values()):
        caption = "Language data unavailable"
    elif None in shares.values():
        caption = "Some shares are unavailable"
    elif not sum(shares.values()):
        caption = "No bytes recorded for these five groups"
    parts = [
        backdrop(228), title(27, 48, "Language mix"), rule(281, 38, 310),
        text(830, 43, scope, 16, MUTED, anchor="end", weight=520),
        '<rect x="30" y="78" width="800" height="17" rx="8.5" fill="#d9e6fb"/>',
        '<g clip-path="url(#shares)">',
    ]
    values = []
    position = 30
    for i, (name, color) in enumerate(LANGS):
        share = shares[name]
        if share:
            parts.append(f'<rect x="{position}" y="78" width="{share*8}" height="17" fill="{color}"/>')
            position += share * 8
        x = 32 + i*164
        label = f"{share}%" if share is not None else "N/A"
        values.extend([
            f'<circle cx="{x+5}" cy="126" r="5" fill="{color}"/>',
            text(x+18,132,name,17,INK,weight=550),
            figure(x,171,label,34),
        ])
    parts.extend([
        '</g>', '<g class="legend">', *values, '</g>',
        f'<path d="M30 187H830" stroke="{RULE}"/>',
        text(30,211,caption,14,MUTED), text(830,211,"GitHub Linguist",14,MUTED,anchor="end"),
    ])
    defs = field() + figure_style() + '<clipPath id="shares"><rect x="30" y="78" width="800" height="17" rx="8.5"/></clipPath>'
    summary = ", ".join(f"{name} {value}%" if value is not None else f"{name} unavailable"
                        for name, value in shares.items())
    return plate(228, "Language mix", f"{summary}. {caption}.", "\n".join(parts), defs=defs, static=static,
                 motion="""@keyframes raise {from {transform:translateY(4px)} to {transform:translateY(0)}}
                           .legend {animation:raise .6s ease-out 1}""")


if __name__ == "__main__":
    write("languages-card.svg", build_svg(snapshot(ROOT/"data"/"languages.json"), os.getenv("STATIC") == "1"))
