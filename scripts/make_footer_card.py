"""Close the profile with Kolkata's Howrah Bridge at dusk.

[INPUT]: Contact copy, Kolkata's time zone and the palette from profile_plate.
[OUTPUT]: footer-card.svg. STATIC=1 leaves the river still.
[POS]: The contact links sit directly above this panorama in the README.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from profile_plate import BLUE, GOLD, MUTED, PAPER, PINE, label, plate, text, write

PAINT = """
  <radialGradient id="dusk" cx=".62" cy=".75" r=".7">
    <stop stop-color="#835c45"/><stop offset=".33" stop-color="#445265"/>
    <stop offset=".68" stop-color="#233449"/><stop offset="1" stop-color="#101a28" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="steel" x2="0" y2="1">
    <stop stop-color="#d0e4ed"/><stop offset="1" stop-color="#537784"/>
  </linearGradient>
  <linearGradient id="river" x2="0" y2="1">
    <stop stop-color="#274459"/><stop offset="1" stop-color="#11202f" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="west"><stop stop-color="white" stop-opacity="0"/><stop offset=".25" stop-color="white"/></linearGradient>
  <mask id="shore"><rect x="419" width="445" height="158" fill="url(#west)"/></mask>
"""


def truss():
    # The two cantilevers support a short, level center span.
    roof = (91, 85, 77, 66, 53, 36, 39, 47, 54, 60, 65, 69, 72, 73, 73)
    roof += roof[-2::-1]
    xs = [457+i*15 for i in range(len(roof))]
    top = "M" + " ".join(f"{x},{y}" for x, y in zip(xs, roof))
    braces = []
    for i, (x, y) in enumerate(zip(xs, roof)):
        braces.append(f"M{x} {y}V94")
        if i:
            braces.append(f"M{x-15} {roof[i-1]}L{x} 94" if i % 2 else f"M{x-15} 94L{x} {y}")
    return f"""
      <path d="M525 118l6-79h4l5 79M795 118l6-79h4l5 79" fill="#101b28" stroke="#74919f" stroke-width="1.6"/>
      <path d="{top}" stroke="#24374a" fill="none" stroke-width="4"/>
      <path d="{' '.join(braces)}" stroke="url(#steel)" stroke-width="1.1" fill="none"/>
      <path d="{top}" fill="none" stroke="#a5c4d3" stroke-width="2"/>
      <path d="M454 96h420" stroke="#0a1420" stroke-width="6"/>
      <path d="M454 95h420" stroke="#ffda9e" stroke-width="2" stroke-dasharray="2 5"/>
      <path d="M454 99h420" stroke="#a1b8c8"/>
      <path d="M519 118h26l-3-12h-20ZM789 118h26l-3-12h-20Z" fill="#09121e"/>
    """


def panorama():
    skyline = []
    for i in range(35):
        x, h = 441 + i*13, 10 + i*29 % 21
        skyline.append(f'<rect x="{x}" y="{118-h}" width="14" height="{h}" fill="#111f2e"/>')
        for j in range(1 + i % 3):
            skyline.append(f'<path d="M{x+3+j*4} {123-h}v{h-6}" stroke="#ffd49a" opacity=".6" stroke-dasharray="1 4"/>')
    ripples = []
    for i in range(57):
        x, y = 447 + 73*i % 425, 121 + 11*i % 36
        tint = GOLD if abs(x-706) < 19 or i % 7 == 0 else BLUE
        ripples.append(f'<path d="M{x} {y}h{4+i%16}" stroke="{tint}" opacity="{.65-(y-120)*.016:.2f}"/>')
    return f"""
      <g aria-hidden="true" mask="url(#shore)">
        <rect x="419" y="-42" width="460" height="211" fill="url(#dusk)"/>
        <circle cx="715" cy="53" r="21" fill="#ffe4b6"/>
        <path d="M698 59h50M708 64h32m-82-17h44" stroke="#6e6870" opacity=".65"/>
        <path d="M601 28q6 0 8 4 2-6 9-7m8 12q4 0 6 3 2-4 6-5" fill="none" stroke="#96b3c9" stroke-width="1.4"/>
        {''.join(skyline)}{truss()}
        <rect x="419" y="118" width="445" height="40" fill="url(#river)"/>
        <path d="M450 118H860" stroke="#ffcf90" opacity=".6" stroke-dasharray="4 6 9 7"/>
        <g class="tide">{''.join(ripples)}</g>
        <path d="M622 129h47l-7 6h-35zM631 123h26v6h-26z" fill="#091321"/>
        <path d="M633 126h22" stroke="#fcce8f" stroke-width="2" stroke-dasharray="3 2"/>
        <path d="M615 136h58" stroke="#6f93a2"/>
      </g>
    """


def build_svg(static=False):
    body = f"""
      {panorama()}
      {label(32,36,"SOUMYA CHAKRABORTY",PINE)}
      {text(30,77,"Let’s build together.",36,PAPER,weight=650,spacing="-1.15")}
      {text(32,106,"Open to collaborations on systems and developer tools.",16,MUTED)}
      {text(32,134,"Kolkata, India   ·   UTC+5:30",13,GOLD,mono=True)}
    """
    return plate(158, "Soumya Chakraborty · Contact",
                 "Howrah Bridge at dusk. Kolkata, India · UTC+5:30. Open for systems and devtools collaboration.",
                 body, defs=PAINT, static=static, motion="""
                 @keyframes drift {from {transform:translateX(-10px)} to {transform:translateX(0)}}
                 .tide {animation:drift 2.8s ease-out 1}""")


if __name__ == "__main__":
    write("footer-card.svg", build_svg(os.getenv("STATIC") == "1"))
