"""Generate a radial language index from the profile's GitHub Linguist snapshot.

[INPUT]: data/languages.json supplies rounded byte shares of five listed language groups.
[OUTPUT]: languages-card.svg. Missing shares remain N/A; STATIC=1 disables animation.
[POS]: The radial gauge and numeric legend use the same validated percentage values.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import json
import math
import os

from profile_plate import GOLD, MUTED, PAPER, PINE, ROOT, RULE, label, plate, text, write

LANGS = [
    ("Rust", PINE, "Systems agent runtimes, Tauri v2 desktop, thread pools"),
    ("TypeScript", "#86cfc9", "Algorand x402 contracts, React, client engines"),
    ("Swift", GOLD, "Ensembyte Hydra agent heads, macOS worktrees"),
    ("Python", "#b5a9e1", "DrishtiNet attack graphs, ML pipelines, automation"),
    ("Go / C++", "#d2dccc", "Low-level IPC, socket protocols, system probes"),
]


def canonical(snapshot):
    source = snapshot.get("percentages", {}) if isinstance(snapshot,dict) else {}
    source = source if isinstance(source,dict) else {}
    result = {name: source.get(name) for name,_,_ in LANGS}
    result = {k:(v if type(v) is int and 0 <= v <= 100 else None) for k,v in result.items()}
    # A bad record must not be drawn as more than one revolution.
    if sum(x or 0 for x in result.values()) > 100:
        return dict.fromkeys(result)
    return result


def dial(shares):
    colors = [color for name,color,_ in LANGS for _ in range(shares[name] or 0)]
    missing = any(shares[name] is None for name,_,_ in LANGS)
    cx,cy = 142,193
    body = []
    for i in range(100):
        a = (i/100)*math.tau - math.pi/2
        px,py = math.cos(a), math.sin(a)
        end = i < len(colors)
        body.append(f'<path d="M{cx+70*px:.2f} {cy+70*py:.2f}l{20*px:.2f} {20*py:.2f}" stroke="{colors[i] if end else "#728176" if missing else "#304438"}" stroke-width="{3.5 if end else 2}"'+(' stroke-dasharray="2 3"' if not end and missing else '')+'/>')
        if i%5 == 0:
            body.append(f'<path d="M{cx+94*px:.2f} {cy+94*py:.2f}l{(6 if i%25==0 else 3)*px:.2f} {(6 if i%25==0 else 3)*py:.2f}" stroke="#859c89"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="59" fill="none" stroke="{RULE}" stroke-dasharray="1 5"/>')
    body.append(text(cx,192,"BYTE",24,PAPER,mono=True,weight=600,anchor="middle"))
    body.append(label(cx,214,"MIX",PINE,anchor="middle"))
    return "".join(body)


def build_svg(snapshot, static=False):
    shares = canonical(snapshot)
    def display(k):
        return "N/A" if shares[k] is None else f"{shares[k]}%"
    summary = ", ".join(f"{k}: {display(k)}" for k in shares)
    footer = "Byte share within the five listed groups across Selected Systems."
    if all(x is None for x in shares.values()):
        footer = "Language data unavailable. Dashed marks indicate missing data."
    elif None in shares.values():
        footer += " Dashed marks = unavailable."
    elif sum(shares.values()) == 0:
        footer = "Zero bytes recorded for the five listed groups across Selected Systems."
    body = f'''
      <rect width="860" height="84" fill="#17231b"/>
      {label(28,28,"ENGINEERING / MATERIALS",PINE)}
      {text(26,66,"Core language stack",37,PAPER,weight=630,spacing="-1.2")}
      {label(831,55,"GITHUB LINGUIST",anchor="end")}
      <path d="M0 84.5H860 M274 84.5V309 M0 309.5H860" stroke="{RULE}"/>
      <g aria-hidden="true" class="dial">{dial(shares)}</g>
    '''
    for i,(name,color,detail) in enumerate(LANGS):
        y=114+i*42
        body += f'<path d="M294 {y-6}h12" stroke="{color}" stroke-width="4"/>'
        body += text(318,y,name,16,PAPER,weight=620)
        body += text(831,y,display(name),18,color,mono=True,weight=600,anchor="end")
        body += text(318,y+17,detail,12.6,MUTED)
        if i != len(LANGS)-1:
            body += f'<path d="M293 {y+23}.5H832" stroke="{RULE}"/>'
    body += text(28,336,footer,14,MUTED)
    desc = f"{summary}. Each radial mark represents a percentage point. {footer}"
    return plate(357,"Core language stack: "+summary,desc,body,static=static,motion="@keyframes meterIn{from{opacity:.55}to{opacity:1}}.dial{animation:meterIn 1.2s ease-out 1}")


def main():
    try:
        snapshot = json.loads((ROOT/"data"/"languages.json").read_text(encoding="utf-8"))
    except (OSError,ValueError):
        snapshot = {}
    write("languages-card.svg", build_svg(snapshot, os.getenv("STATIC") == "1"))


if __name__ == "__main__":
    main()
