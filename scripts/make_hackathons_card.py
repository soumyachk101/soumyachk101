"""Draw two illuminated hackathon trophies above the event ledger.

[INPUT]: The README supplies the award wording. profile_plate draws the frame and type.
[OUTPUT]: hackathons-card.svg pairs two laurel-framed awards with four other events.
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
  <linearGradient id="plinth" x2="1" y2=".25">
    <stop stop-color="#52616c"/><stop offset=".18" stop-color="#25314a"/>
    <stop offset=".65" stop-color="#0d192a"/><stop offset="1" stop-color="#3e4b57"/>
  </linearGradient>
  <radialGradient id="star">
    <stop stop-color="white"/><stop offset=".38" stop-color="white" stop-opacity=".32"/>
    <stop offset="1" stop-color="white" stop-opacity="0"/>
  </radialGradient>
  <g id="glint" stroke="none">
    <circle r="12" fill="url(#star)"/>
    <path d="M0-9 Q.4-.5 14 0Q.3.5 0 9Q-.4.5-14 0Q-.4-.5 0-9Z" fill="#fff"/>
  </g>
  <g id="wreath" fill="currentColor">
    <path d="M-4 44Q-70 34-54-18" fill="none" stroke="currentColor"/>
    <path d="M-53-16Q-57-27-47-37Q-46-25-53-16ZM-55-5Q-63-11-62-23Q-54-18-55-5Z
       M-55 7Q-66 1-68-11Q-56-5-55 7ZM-49 20Q-63 16-68 4Q-55 6-49 20Z
       M-39 30Q-57 31-63 20Q-49 19-39 30ZM-26 38Q-43 45-55 34Q-41 31-26 38Z
       M-10 43Q-20 54-41 47Q-28 40-10 43Z" opacity=".9"/>
    <path d="M-54-4Q-53-15-45-19Q-45-8-54-4ZM-54 8Q-53-4-45-8Q-45 3-54 8Z
       M-49 19Q-51 7-44 2Q-41 11-49 19ZM-40 30Q-45 18-40 13Q-34 21-40 30Z
       M-29 35Q-38 28-33 21Q-26 27-29 35Z" opacity=".58"/>
  </g>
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
  <path d="M-26-32H26M-24-28H24M-10 6Q0 10 10 6M-8 10H8M-7 14H7M-9 20H9" stroke="#815024" fill="none" opacity=".68"/>
  <path d="M20-28Q18-5 6 5M14-28Q14-6 5 6M-15-28Q-14-4-6 5" stroke="#fff6d1" opacity=".4" fill="none"/>
  <ellipse rx="29" cy="-36" ry="4.5" fill="#573722" stroke="url(#brass)" stroke-width="2.4"/>
  <path d="M-12 24H12" stroke="#ffeab9" stroke-width="4" stroke-linecap="round"/>
  <path d="M0-26 3-19 11-18 5-12 7-4 0-8-7-4-5-12-11-18-3-19Z" fill="#986030" stroke="#fff2cc"/>
  <use href="#glint" x="-18" y="-34"/>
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
    <use href="#glint" x="9" y="-40"/>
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
      <g transform="translate({x} 100) scale(.94)" aria-hidden="true">
        <ellipse rx="167" ry="146" fill="url(#{halo})" opacity=".9"/>
        <ellipse cx="36" cy="-29" rx="56" ry="156" fill="url(#{halo})" opacity=".54" transform="rotate(27)"/>
        <ellipse rx="67" ry="10" cy="44" fill="#050a10" opacity=".52"/>
        <ellipse rx="59" ry="8" cy="44" fill="url(#{halo})"/>
        <path d="M-53-32h.1M33-44h.1M-40-42h.1M65-32h.1M-74 19h.1M41-32h.1M58-41h.1"
          stroke="{rim}" stroke-width="2" stroke-linecap="round" opacity=".8"/>
        <g color="{rim}">
          <use href="#wreath"/><use href="#wreath" transform="scale(-1 1)"/>
        </g>
        {art}
        <path d="M-22 26H22L26 41H-26Z" fill="url(#plinth)" stroke="{rim}"/>
        <path d="M-25 39H25M-24 28H24" stroke="{rim}" stroke-width="2"/>
        <path d="M-13 34H13" stroke="{rim}" stroke-width="4"/>
      </g>
    """


def build_svg(static=False):
    body = f"""
      {award(88,CUP,"amber",GOLD)}
      {award(506,CRYSTAL,"aqua",BLUE)}
      {text(29,39,"Hackathon honors",28,PAPER,weight=650,spacing="-.75")}
      {label(829,35,"2026",GOLD,"end")}
      <path d="M428 56V193M30 212.5H830" stroke="{RULE}"/>
      {label(174,76,"FUSIONIX ’26",GOLD)}
      {text(172,111,"Joint Winner",29,PAPER,weight=650,spacing="-.85")}
      {text(174,138,"Credow · Algorand track",16,GOLD)}
      {text(31,170,"Corporate credit with x402 settlement.",16)}
      {text(31,192,"Unspent balances earn yield in a vault.",16,MUTED)}
      {label(588,76,"STARTUP BUILDATHON ’26",BLUE)}
      {text(587,111,"Regional Finalist",29,PAPER,weight=650,spacing="-.85")}
      {text(588,138,"DrishtiNet · Nov 28, 2026",16,BLUE)}
      {text(454,170,"Google DeepMind × Google Cloud · VC pitch",16)}
      {text(454,192,"1 of 10 shortlisted from 22,000+ teams in eastern India",14.5,MUTED)}
    """
    for i, (event, detail, icon) in enumerate(EVENTS):
        x, y = 32+(i%2)*421, 242+(i//2)*58
        body += f'<path d="{icon}" transform="translate({x+11} {y-6})" fill="none" stroke="{PINE}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>'
        body += text(x+36,y,event,17.5,PAPER,weight=620,spacing="-.3")
        body += text(x,y+21,detail,14.5,MUTED)
    return plate(343, "Hackathon honors · 2026",
                 "Credow won jointly at FusioniX. DrishtiNet was one of 10 teams shortlisted from 22,000+ "
                 "across eastern India for the Google DeepMind × Google Cloud Startup Buildathon. "
                 "Other events include Innofusion, ISRO Bharatiya Antariksh, AKI HACKS × Hacktoberfest and Social Winter of Code.",
                 body, defs=PAINT, static=static, motion="""
                 @keyframes polish {from {stroke-dashoffset:90} to {stroke-dashoffset:0}}
                 .gleam {stroke-dasharray:100;animation:polish 1.3s ease-out 1}""")


if __name__ == "__main__":
    write("hackathons-card.svg", build_svg(os.getenv("STATIC") == "1"))
