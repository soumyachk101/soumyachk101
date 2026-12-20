"""Present the portfolio's hackathon and community honors with its original badge art.

[INPUT]: portfolio_art embeds both award thumbnails. README supplies event names and distinctions.
[OUTPUT]: hackathons-card.svg pairs two distinctions with four further events.
[POS]: The gallery directly beneath this panel opens the original certificates.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import BLUE, INK, MUTED, RULE, TEAL
from kolkata import backdrop, field, rule, title
from portfolio_art import image
from profile_plate import plate, text, write

EVENTS = (
    ("Innofusion 3.0", "DrishtiNet ranked attack paths by financial impact."),
    ("ISRO Bharatiya Antariksh ’26", "National space technology hackathon submission."),
    ("AKI HACKS × Hacktoberfest ’26", "Diversion 2K27 community hackathon in Kolkata."),
    ("Social Winter of Code", "Season 7 contributor to Citadel and HackTropica."),
)

SWOC = "SWOC_Season_7_Badge_Card-thumb.webp"
BUILDATHON = "Startup_Buildathon_India_2026_Regional_Finalist_Card-thumb.webp"

MOTION = """
  @keyframes settle {from {transform:translateY(-6px)} to {transform:translateY(0)}}
  .editions {animation:settle .85s ease-out 1}
"""


def badge(file, x, y, angle, width):
    return f"""
      <g transform="translate({x} {y}) rotate({angle})" aria-hidden="true">
        <rect x="-5" y="2" width="{width+10}" height="177" rx="8" fill="#18315b" opacity=".13"/>
        <rect x="-5" y="-1" width="{width+10}" height="177" rx="8" fill="#18315b" opacity=".09"/>
        <rect x="-5" y="-5" width="{width+10}" height="177" rx="8" fill="white" stroke="#b7c9e3"/>
        {image(file,0,0,width,167)}
      </g>
    """


def build_svg(static=False):
    body = f"""
      {backdrop(409)}
      {title(28,49,"Hackathon honors")}
      {rule(353,39,402)}
      {text(831,46,"2026",17,BLUE,weight=600,anchor="end")}
      <g class="editions">
        {badge(SWOC,58,93,-9,126)}
        {badge(BUILDATHON,137,74,7,134)}
      </g>
      {text(315,96,"Joint Winner",24,INK,weight=670,spacing="-.6")}
      {text(315,122,"FusioniX ’26  ·  Credow  ·  Algorand track",17,TEAL,weight=600)}
      {text(315,146,"Corporate credit, x402 claims and a yield vault.",16,MUTED)}
      <path d="M315 164.5H830" stroke="{RULE}"/>
      {text(315,196,"Regional Finalist",24,INK,weight=670,spacing="-.6")}
      {text(315,222,"Google DeepMind × Google Cloud Startup Buildathon ’26",17,BLUE,weight=600)}
      {text(315,246,"Our team was one of 10 selected from 22,000+ teams",16,MUTED)}
      {text(315,267,"in eastern India. We pitched DrishtiNet on November 28.",16,MUTED)}
      <path d="M30 287.5H830M430 303V389" stroke="{RULE}"/>
    """
    for i, (event, detail) in enumerate(EVENTS):
        x, y = 30 + (i % 2)*423, 318 + (i // 2)*54
        body += text(x,y,event,17,INK,weight=620)
        body += text(x,y+20,detail,14.5,MUTED)
    return plate(409, "Hackathon honors · 2026",
                 "Credow won jointly at FusioniX. DrishtiNet reached the Google DeepMind × Google Cloud "
                 "Startup Buildathon regional final and pitched on Nov 28, 2026. One of 10 teams shortlisted "
                 "from 22,000+ in eastern India. The original thumbnails show the Buildathon and SWOC badges.",
                 body, defs=field(), static=static, motion=MOTION)


if __name__ == "__main__":
    write("hackathons-card.svg", build_svg(os.getenv("STATIC") == "1"))
