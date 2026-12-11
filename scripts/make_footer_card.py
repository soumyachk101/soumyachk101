"""Draw the collaboration endplate with a miniature branching bus.

[INPUT]: Fixed contact copy from the profile. STATIC=1 disables the finite signal pass.
[OUTPUT]: Writes footer-card.svg in the profile directory.
[POS]: Compact colophon, immediately below the profile's contact links.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os
from profile_plate import GOLD, MUTED, PAPER, PINE, RULE, label, plate, text, write


def build_svg(static=False):
    route = "M-6 42h25l12-12h34l13-12h30 M18 42h62l11 12h19 M42 42l11-11h13"
    body = f'''
      <rect width="123" height="86" fill="#1b2e21"/>
      <rect width="123" height="86" fill="url(#dimples)"/>
      <path d="{route}" fill="none" stroke="#5f8d67" stroke-width="2"/>
      <path class="signal" d="M-6 42h25l12-12h34l13-12h30" fill="none" stroke="{PINE}" stroke-width="2"/>
      <g fill="{PINE}"><circle cx="108" cy="18" r="3"/><circle cx="110" cy="54" r="3"/></g>
      <path d="M123 0v86 M636 15v56" fill="none" stroke="{RULE}"/>
      {label(146,30,"SOUMYA CHAKRABORTY",PINE)}
      {text(145,58,"Open for systems & devtools collaboration",23,PAPER,weight=600,spacing="-.65")}
      {label(831,36,"KOLKATA, INDIA",GOLD,anchor="end")}
      {text(831,57,"UTC+5:30",13,MUTED,mono=True,anchor="end")}
    '''
    return plate(86,"Soumya Chakraborty · Contact","Kolkata, India · UTC+5:30. Open for systems and devtools collaboration.",body,motion="@keyframes pulse{0%{stroke-dasharray:16 175;stroke-dashoffset:24}100%{stroke-dasharray:16 175;stroke-dashoffset:-138}}.signal{animation:pulse 1.6s ease-out 1}",static=static)


if __name__=="__main__":
    write("footer-card.svg",build_svg(os.getenv("STATIC")=="1"))
