"""Draw the two editorial distinctions and four events as a numbered awards ledger.

[INPUT]: Award descriptions and hackathon entries carried from the existing profile.
[OUTPUT]: Writes hackathons-card.svg. Set STATIC=1 for motion-free output.
[POS]: The profile-art workflow runs this standalone generator.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import math
import os

from profile_plate import GOLD, MUTED, PAPER, PINE, RULE, label, plate, text, write


def seal(cx, cy, tint, shape):
    """Offset linework forms a print rosette; the center differs for each award."""
    loops = []
    for phase in range(6):
        pts = []
        for step in range(217):
            a = step/216*math.tau
            r = 28+4.5*math.cos(9*a+phase*math.tau/6)
            pts.append(f"{r*math.cos(a):.2f},{r*math.sin(a):.2f}")
        loops.append('<path d="M'+"L".join(pts)+'Z"/>')
    if shape == "diamond":
        mark = '<path d="M0-13 9 0 0 13-9 0Zm0-7V7M-5 0H5"/>'
    else:
        mark = '<path d="M-13 8 0-13 13 8Zm6-2 7-11 7 11M-10 12h20"/>'
    return f'<g transform="translate({cx} {cy})" fill="none" stroke="{tint}" aria-hidden="true"><g class="rosette" stroke-width=".64">{"".join(loops)}</g><circle r="18" stroke-opacity=".72"/><g stroke-width="1.5">{mark}</g></g>'


def build_svg(static=False):
    body = f'''
      <rect width="860" height="83" fill="#17231b"/>
      {label(28,27,"FIELD NOTES / RECOGNITION",PINE)}
      {text(26,65,"Honors & ship log",37,PAPER,weight=630,spacing="-1.25")}
      {text(831,59,"2026",24,GOLD,mono=True,anchor="end")}
      <path d="M0 83.5H860 M430 83.5V258 M22 258.5H838" stroke="{RULE}"/>
      {seal(66,142,GOLD,"diamond")}
      {seal(475,142,PINE,"summit")}
      {label(112,118,"FUSIONIX ’26",GOLD)}
      {text(111,152,"Joint Winner",31,PAPER,weight=600,spacing="-.8")}
      {text(113,176,"Credow · Algorand / x402 track",15,MUTED)}
      {text(28,212,"On-chain corporate credit via x402.",15)}
      {text(28,234,"Unspent balances earn yield in a vault.",15,MUTED)}
      {label(520,118,"STARTUP BUILDATHON ’26",PINE)}
      {text(519,152,"Regional Finalist",31,PAPER,weight=600,spacing="-.8")}
      {text(521,176,"Google DeepMind × Google Cloud",15,MUTED)}
      {text(448,204,"DrishtiNet · Attack-path graph security engine",14)}
      {text(448,225,"VC pitch showcase · Nov 28, 2026",14,MUTED)}
      {text(448,245,"1 of 10 shortlisted · 22,000+ teams across eastern India",12.8,MUTED)}
    '''
    events = [
        ("01","Innofusion 3.0", "CYBERSECURITY","DrishtiNet maps network attack paths by dollar impact."),
        ("02","Bharatiya Antariksh ’26","ISRO SPACE TECH","National space tech hackathon submission & verified cert."),
        ("03","AKI HACKS × Hacktoberfest ’26","MLH · DEV","Diversion 2K27 community hackathon · Kolkata, Oct 31."),
        ("04","Social Winter of Code","OPEN SOURCE","Season 7 · Citadel, HackTropica & more."),
    ]
    for i,(num,event,tag,detail) in enumerate(events):
        x = 28 + (i%2)*420
        y = 288 + (i//2)*81
        body += label(x,y,num,GOLD) + label(x+34,y,tag)
        body += text(x,y+24,event,18,PAPER,weight=620,spacing="-.35")
        body += text(x,y+44,detail,12.8,MUTED)
    body += f'<path d="M28 343.5h387m33 0h382" stroke="{RULE}"/>'
    desc = "Credow: FusioniX Algorand track joint winner. DrishtiNet: Regional Finalist, Google DeepMind × Google Cloud Startup Buildathon; one of ten shortlisted from 22,000+ teams across eastern India. Also: Innofusion 3.0, ISRO Bharatiya Antariksh, AKI HACKS × Hacktoberfest, and Social Winter of Code Season 7."
    return plate(436,"Honors & ship log · 2026",desc,body,static=static,motion="@keyframes strike{from{stroke-dasharray:1 4;opacity:.6}to{stroke-dasharray:6 0;opacity:1}}.rosette{animation:strike 1.4s ease-out 1}")


if __name__ == "__main__":
    write("hackathons-card.svg", build_svg(os.getenv("STATIC") == "1"))
