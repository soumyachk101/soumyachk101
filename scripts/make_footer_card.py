"""Close the profile with Howrah Bridge under the hero's star field.

[INPUT]: Contact copy, Kolkata's time zone, and the type and palette in profile_plate.
[OUTPUT]: footer-card.svg depicts the cantilevers, a ferry and moonlit water. STATIC=1 leaves the river still.
[POS]: The collaboration note and panorama sit beside the README contact links.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os
from random import Random

from profile_plate import BLUE, GOLD, MUTED, PAPER, PINE, label, plate, text, write

PAINT = """
  <radialGradient id="dusk" cx=".56" cy=".88" r=".75">
    <stop stop-color="#c09c74"/><stop offset=".28" stop-color="#446784"/>
    <stop offset=".62" stop-color="#173450"/><stop offset="1" stop-color="#08121e"/>
  </radialGradient>
  <radialGradient id="halo">
    <stop stop-color="#ffefd2"/><stop offset=".22" stop-color="#ffd586" stop-opacity=".77"/>
    <stop offset=".55" stop-color="#ffc569" stop-opacity=".18"/><stop offset="1" stop-color="#ffb771" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="moon" x2=".45" y2="1">
    <stop stop-color="#ffffef"/><stop offset=".55" stop-color="#ffefd0"/><stop offset="1" stop-color="#fac47e"/>
  </linearGradient>
  <linearGradient id="steel" x2="0" y2="1">
    <stop stop-color="#e2f5ff"/><stop offset=".54" stop-color="#84bdd7"/><stop offset="1" stop-color="#6695bb"/>
  </linearGradient>
  <linearGradient id="river" x2="0" y2="1">
    <stop stop-color="#306081"/><stop offset=".32" stop-color="#163659"/><stop offset="1" stop-color="#0a1827"/>
  </linearGradient>
  <linearGradient id="west"><stop stop-color="white" stop-opacity="0"/><stop offset=".26" stop-color="white"/></linearGradient>
  <mask id="shore"><rect x="401" width="460" height="158" fill="url(#west)"/></mask>
  <g id="light"><circle r="10" fill="url(#halo)"/><circle r="1.4" fill="#fffcf1"/></g>
"""


def night_sky():
    # Fixed geometry keeps the artwork identical across scheduled renders.
    rng = Random(17)
    stars = "".join(f"M{rng.randrange(430,861)} {rng.randrange(4,88)}h.2" for _ in range(123))
    shining = "".join(f'<use href="#light" transform="translate({x} {y}) scale({scale})"/>'
                      for x,y,scale in [(480,32,.44),(523,20,.5),(585,42,.7),(626,20,.58),
                                        (651,52,.7),(768,34,.44),(836,23,.63),(819,57,.45)])
    return f"""
      <rect x="401" width="460" height="122" fill="url(#dusk)"/>
      <path d="{stars}" stroke="#e1f6ff" stroke-opacity=".65" stroke-linecap="round"/>
      <path d="M437 112Q633-33 886 31M427 121Q634-34 894 34" fill="none" stroke="#8bd8eb"
        stroke-opacity=".3" stroke-width=".8"/>
      <path d="M659 20Q695 14 749 15" stroke="#cff8ff" stroke-opacity=".7" fill="none"/>
      {shining}
      <circle cx="713" cy="49" r="77" fill="url(#halo)"/>
      <circle cx="713" cy="49" r="24" fill="url(#moon)"/>
      <path d="M687 59h27M698 62h23m-4-8h45" stroke="#b7856d" opacity=".42"/>
      <path d="M558 62q6 0 8 4 2-6 9-7m8 12q4 0 6 3 2-4 6-5" fill="none" stroke="#0f2136" stroke-width="1.6"/>
    """


def truss():
    # Cantilevers rise over the piers and support the level suspended span.
    roof = (92, 82, 73, 61, 48, 31, 34, 42, 50, 56, 61, 65, 68, 69, 69)
    roof += roof[-2::-1]
    xs = [457+i*15 for i in range(len(roof))]
    top = "M" + " ".join(f"{x},{y}" for x, y in zip(xs, roof))
    braces = []
    for i, (x, y) in enumerate(zip(xs, roof)):
        braces.append(f"M{x} {y}V94")
        if i:
            braces.append(f"M{x-15} {roof[i-1]}L{x} 94" if i % 2 else f"M{x-15} 94L{x} {y}")
    lamps = "".join(f'<use href="#light" transform="translate({x} 94) scale(.64)"/>' for x in xs)
    return f"""
      <path d="M525 118l6-87h4l5 87M795 118l6-87h4l5 87" fill="#0b1624" stroke="#a1ccdd" stroke-width="1.7"/>
      <path d="{top}" transform="translate(-4 5)" stroke="#0f293f" fill="none" stroke-width="3"/>
      <path d="{top}" stroke="#0d2438" fill="none" stroke-width="5"/>
      <path d="{' '.join(braces)}" stroke="#061527" stroke-width="2.7" fill="none"/>
      <path d="{' '.join(braces)}" stroke="url(#steel)" stroke-width="1.05" fill="none"/>
      <path d="{top}" fill="none" stroke="#cbe3ef" stroke-linejoin="round" stroke-width="1.9"/>
      <path d="M454 97h420" stroke="#09101f" stroke-width="9"/>
      <path d="M454 95h420" stroke="#f4b269" stroke-width="1.65"/>
      <path d="M454 100h420" stroke="#94cee4"/>
      <path d="M454 97.5h420" stroke="#e29f68" stroke-dasharray="8 3 1 2" opacity=".7"/>
      <path d="M519 118h26l-3-12h-20ZM789 118h26l-3-12h-20Z" fill="#09121e"/>
      <use href="#light" x="532" y="31"/><use href="#light" x="802" y="31"/>
      {lamps}
    """


def skyline():
    rng = Random(24)
    buildings, lit, dim = [], [], []
    for layer in range(2):
        x = 422
        color = "#1f374e" if layer == 0 else "#0c192a"
        while x < 860:
            h = rng.randrange(19,45) if layer == 0 else rng.randrange(9,33)
            w = rng.randrange(9,23)
            y = 118-h
            buildings.append(f'<path d="M{x} 118V{y}h{w}V118Z" fill="{color}"/>')
            if layer:
                for col in range(x+2,x+w-2,4):
                    for row in range(y+3,117,4):
                        if rng.random() < .44:
                            (lit if rng.random() < .72 else dim).append(f"M{col} {row}h2")
            x += w
    return (''.join(buildings)
            + f'<path d="{"".join(lit)}" stroke="#ffc377" stroke-width="1.3"/>'
            + f'<path d="{"".join(dim)}" stroke="#94cff6" stroke-width="1.4"/>')


def river():
    rng = Random(55)
    paths = []
    for cx, n, tint in [(713,42,"#ffe1a3"), (532,20,PINE), (802,20,BLUE), (604,13,GOLD), (759,14,BLUE)]:
        strokes = []
        for _ in range(n):
            y = rng.randrange(119,158)
            width = rng.randrange(2, 17)
            offset = rng.randrange(-1-(y-117)//2, 1+(y-117)//2)
            strokes.append(f"M{cx+offset-width//2} {y}h{width}")
        paths.append(f'<path d="{"".join(strokes)}" stroke="{tint}" stroke-opacity=".72"/>')
    ripples = "".join(f"M{rng.randrange(443,861)} {rng.randrange(119,158)}h{rng.randrange(3,24)}" for _ in range(105))
    return f"""
      <rect x="401" y="118" width="459" height="40" fill="url(#river)"/>
      <ellipse cx="713" cy="115" rx="48" ry="52" fill="url(#halo)" opacity=".52"/>
      <path d="M450 118H860" stroke="#ffcf90" opacity=".75" stroke-dasharray="4 6 9 7"/>
      <g class="tide">
        <path d="{ripples}" stroke="#97cee3" stroke-opacity=".34"/>
        {''.join(paths)}
      </g>
      <path d="M609 132h55l-8 7h-41zM619 126h32v6h-32zM623 123h17v3h-17z" fill="#06111f"/>
      <path d="M621 129h28" stroke="#fcce8f" stroke-width="2" stroke-dasharray="3 2"/>
      <path d="M603 140h67m-61 2h12m15 1h16" stroke="#88b1be"/>
      <use href="#light" transform="translate(640 123) scale(.57)"/>
    """


def build_svg(static=False):
    body = f"""
      <g aria-hidden="true" mask="url(#shore)">
        {night_sky()}{skyline()}{truss()}{river()}
      </g>
      {label(32,36,"SOUMYA CHAKRABORTY",PINE)}
      {text(30,77,"Let’s build together.",36,PAPER,weight=650,spacing="-1.15")}
      {text(32,106,"Open to collaborations on systems and developer tools.",16,MUTED)}
      {text(32,134,"Kolkata, India   ·   UTC+5:30",13,GOLD,mono=True)}
    """
    return plate(158, "Soumya Chakraborty · Contact",
                 "Howrah Bridge by moonlight. Kolkata, India · UTC+5:30. Open for systems and devtools collaboration.",
                 body, defs=PAINT, static=static, motion="""
                 @keyframes drift {from {transform:translateX(-6px)} to {transform:translateX(0)}}
                 .tide {animation:drift 2.8s ease-out 1}""")


if __name__ == "__main__":
    write("footer-card.svg", build_svg(os.getenv("STATIC") == "1"))
