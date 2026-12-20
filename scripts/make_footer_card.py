"""Close the profile with the portfolio's daylight view of Howrah Bridge.

[INPUT]: portfolio_art embeds the local ask-day skyline and studio-plane artwork.
[OUTPUT]: footer-card.svg shows the ferry, bridge, paper plane and collaboration note.
[POS]: Below the contact links, this postcard ends the profile. STATIC=1 leaves the plane at rest.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import BLUE, INK, MUTED
from kolkata import title
from portfolio_art import image
from profile_plate import plate, text, write

PAINT = """
  <linearGradient id="mist" x2="0" y2="1">
    <stop stop-color="#fff"/><stop offset=".48" stop-color="#f9fcff"/>
    <stop offset=".55" stop-color="#edf6ff" stop-opacity=".94"/>
    <stop offset=".82" stop-color="#eff7ff" stop-opacity=".19"/>
    <stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="veil" cx=".1" cy=".39" r=".59">
    <stop stop-color="#f7fbff"/><stop offset=".6" stop-color="#f7fbff" stop-opacity=".86"/>
    <stop offset="1" stop-color="#f7fbff" stop-opacity="0"/>
  </radialGradient>
"""

MOTION = """
  @keyframes arrival { from { transform: translate(-33px, 12px) } to { transform: translate(0) } }
  @keyframes trail { from {stroke-dashoffset:32} to {stroke-dashoffset:0} }
  .plane {animation:arrival 1.45s cubic-bezier(.17,.7,.3,1) 1}
  .trail {animation:trail 1.45s ease-out 1}
"""


def build_svg(static=False):
    body = f"""
      <g aria-hidden="true">
        {image('ask-day.webp',0,76,860,285,fit="xMidYMid slice")}
        <rect width="860" height="161" fill="url(#mist)"/>
        <rect width="844" height="188" fill="url(#veil)"/>
        <path class="trail" d="M537 79C567 89 645 75 635 46C625 17 579 76 656 80Q699 82 758 47"
              fill="none" stroke="#4279e9" stroke-linecap="round" stroke-width="1.75" stroke-dasharray="3 5"/>
        <g class="plane">{image('studio-plane.webp',721,12,111,70)}</g>
      </g>
      {title(30,57,"Let’s build together.",43)}
      <path d="M37 69Q115 60 220 66Q139 66 96 73" fill="none" stroke="#3374fc"
            stroke-width="2.5" stroke-linecap="round"/>
      {text(33,100,"Have a project in systems or developer tools?",19,INK,weight=480)}
      <g transform="translate(33 115)" fill="none" stroke="{BLUE}" stroke-width="1.8">
        <path d="M7 16S.5 10 .5 6.5a6.5 6.5 0 1 1 13 0C13.5 10 7 16 7 16Z"/><circle cx="7" cy="6.5" r="2.3"/>
      </g>
      {text(56,129,"Kolkata, India   ·   UTC+5:30",15,MUTED,weight=570)}
    """
    return plate(340, "Soumya Chakraborty · Contact",
                 "Open to collaborations on systems and developer tools. A ferry passes beneath Howrah "
                 "Bridge in Kolkata, India. UTC+5:30.",
                 body, defs=PAINT, static=static, motion=MOTION)


if __name__ == "__main__":
    write("footer-card.svg", build_svg(os.getenv("STATIC") == "1"))
