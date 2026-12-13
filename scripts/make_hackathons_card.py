"""Draw the hackathon honors with a gold cup and a cut-glass finalist award.

[INPUT]: The README supplies the award wording. profile_plate draws the frame and type.
[OUTPUT]: hackathons-card.svg includes two distinctions and four further events.
[POS]: Recognition panel above the linked certificates. STATIC=1 skips the light pass.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from profile_plate import (
    BLUE,
    GOLD,
    MUTED,
    PAPER,
    PINE,
    RULE,
    label,
    plate,
    text,
    write,
)

PAINT = """
  <linearGradient id="brass">
    <stop stop-color="#85542e"/><stop offset=".14" stop-color="#e2b36a"/><stop offset=".27" stop-color="#fff3cd"/>
    <stop offset=".44" stop-color="#f8d18a"/><stop offset=".69" stop-color="#a06a37"/>
    <stop offset=".89" stop-color="#d59c55"/><stop offset="1" stop-color="#ffedc6"/>
  </linearGradient>
  <linearGradient id="ice" x2=".8" y2="1">
    <stop stop-color="#f1fffd"/><stop offset=".38" stop-color="#83cff1"/>
    <stop offset=".73" stop-color="#548ec6"/><stop offset="1" stop-color="#193153"/>
  </linearGradient>
  <radialGradient id="amber"><stop stop-color="#775635" stop-opacity=".6"/>
    <stop offset="1" stop-color="#714727" stop-opacity="0"/></radialGradient>
  <radialGradient id="aqua"><stop stop-color="#295379"/><stop offset="1" stop-color="#1c4874" stop-opacity="0"/></radialGradient>
"""

CUP = """
  <path d="M-23-30H-39Q-39 1-15 2M23-30H39Q39 1 15 2" fill="none" stroke="url(#brass)" stroke-width="5"/>
  <path d="M-27-36H27C26-8 19 4 5 10Q2 20 14 23H-14Q-2 20-5 10C-19 4-26-8-27-36Z"
    fill="url(#brass)" stroke="#e9c078"/>
  <path d="M-28-36H28M-12 24H12" stroke="#ffeab9" stroke-width="4" stroke-linecap="round"/>
  <path d="M0-26 3-19 11-18 5-12 7-4 0-8-7-4-5-12-11-18-3-19Z" fill="#986030" stroke="#fff2cc"/>
  <path class="gleam" d="M-19-31Q-16-2-3 2" stroke="#fff4da" stroke-width="2" fill="none"/>
"""

CRYSTAL = """
  <g stroke-linejoin="round" stroke="#c0e5ff" stroke-width=".8">
    <path d="M-33 20-19-21 10-43 34 7 17 26H-16Z" fill="url(#ice)"/>
    <path d="M-33 20-19-21-13-3Z" fill="#b5d9f2"/>
    <path d="M-19-21 10-43-13-3Z" fill="#6b9bbe"/>
    <path d="M-13-3 10-43 5-4-13 26Z" fill="#e4faff"/>
    <path d="M10-43 18-15 5-4Z" fill="#83d6f9"/>
    <path d="M18-15 34 7 5-4Z" fill="#4677a7"/>
    <path d="M34 7 3 26 5-4Z" fill="#86c3de"/>
    <path d="M-13 26 5-4 3 26Z" fill="#5286ae"/>
    <path class="gleam" d="M10-43-13-3-33 20" fill="none" stroke="white" stroke-width="2.2"/>
  </g>
"""

EVENTS = (
    ("Innofusion 3.0", "DrishtiNet ranked attack paths by financial impact.",
     "M0-10 10-6V1Q10 7 0 12-10 7-10 1V-6ZM-5 0l4 4 6-7"),
    ("ISRO Bharatiya Antariksh ’26", "National space technology hackathon submission.",
     "M-9 0a9 9 0 1 0 18 0a9 9 0 1 0-18 0M-7-2C-25 12-3 12 10 0Q18-8 8-7"),
    ("AKI HACKS × Hacktoberfest ’26", "Diversion 2K27 community hackathon in Kolkata.",
     "M-6-6l-6 6 6 6M6-6l6 6-6 6M3-10-3 10"),
    ("Social Winter of Code", "Season 7 contributor to Citadel and HackTropica.",
     "M0-12V12M-10-6 10 6M-10 6 10-6M-4-10 0-6 4-10M-4 10 0 6 4 10M-11-1-6-3-7-8M11 1 6 3 7 8"),
)


def award(x, art, halo, rim):
    return f"""
      <g transform="translate({x} 140)" aria-hidden="true">
        <ellipse rx="115" ry="100" fill="url(#{halo})"/>
        <ellipse rx="46" ry="6" cy="42" fill="#050a10" opacity=".7"/>
        {art}
        <path d="M-22 26H22L26 41H-26Z" fill="#1c2834" stroke="{rim}"/>
        <path d="M-25 39H25M-24 28H24" stroke="{rim}" stroke-width="2"/>
        <path d="M-13 34H13" stroke="{rim}" stroke-width="4"/>
      </g>
    """


def build_svg(static=False):
    body = f"""
      {text(29,50,"Hackathon honors",34,PAPER,weight=650,spacing="-1.1")}
      {label(829,44,"2026",GOLD,"end")}
      <path d="M30 71.5H830M430 88V259M30 279.5H830" stroke="{RULE}"/>
      {award(77,CUP,"amber",GOLD)}
      {label(137,114,"FUSIONIX ’26",GOLD)}
      {text(135,151,"Joint Winner",31,PAPER,weight=650,spacing="-1")}
      {text(137,177,"Credow · Algorand / x402 track",16,GOLD)}
      {text(31,219,"Credow issues corporate credit via x402.",16)}
      {text(31,244,"Unspent balances earn yield in a vault.",16,MUTED)}
      {award(498,CRYSTAL,"aqua",BLUE)}
      {label(558,114,"STARTUP BUILDATHON ’26",BLUE)}
      {text(556,151,"Regional Finalist",31,PAPER,weight=650,spacing="-1")}
      {text(558,177,"Google DeepMind × Google Cloud",16,BLUE)}
      {text(454,210,"DrishtiNet · VC pitch on Nov 28, 2026",16)}
      {text(454,233,"One of 10 teams shortlisted from 22,000+",16,MUTED)}
      {text(454,254,"across eastern India.",16,MUTED)}
    """
    for i, (event, detail, icon) in enumerate(EVENTS):
        x, y = 32+(i%2)*421, 317+(i//2)*76
        body += f'<path d="{icon}" transform="translate({x+11} {y-6})" fill="none" stroke="{PINE}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>'
        body += text(x+36,y,event,18,PAPER,weight=620,spacing="-.3")
        body += text(x,y+26,detail,14.5,MUTED)
    body += f'<path d="M31 362.5H404M454 362.5H829" stroke="{RULE}"/>'
    return plate(444, "Hackathon honors · 2026",
                 "Credow won jointly at FusioniX. DrishtiNet reached the regional final of the Google DeepMind × Google Cloud Startup Buildathon. "
                 "Other events include Innofusion, ISRO Bharatiya Antariksh, AKI HACKS × Hacktoberfest and Social Winter of Code.",
                 body, defs=PAINT, static=static, motion="""
                 @keyframes polish {from {stroke-dashoffset:90} to {stroke-dashoffset:0}}
                 .gleam {stroke-dasharray:100;animation:polish 1.3s ease-out 1}""")


if __name__ == "__main__":
    write("hackathons-card.svg", build_svg(os.getenv("STATIC") == "1"))
