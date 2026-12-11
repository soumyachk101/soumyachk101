"""Draw Soumya's identity plate and a wire-engraved orbital SC seal.

[INPUT]: GitHub and LeetCode snapshots from data/. STATIC=1 disables motion.
[OUTPUT]: hero-sc.svg; unavailable metrics use an em dash, never an invented zero.
[POS]: First plate in the profile; runs in the profile-art workflow.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import json
import math
import os

from profile_plate import GOLD, INK, MUTED, PAPER, PINE, ROOT, RULE, label, plate, text, write


def snapshot(path):
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
        return value if isinstance(value, dict) else {}
    except (OSError, ValueError):
        return {}


def count(data, name):
    val = data.get(name) if isinstance(data, dict) else None
    return val if type(val) is int and val >= 0 else None


def coil():
    """A projected toroidal spring, drawn back to front; this is geometry, not telemetry."""
    pieces = []
    for i in range(104):
        a = math.tau * i / 104
        pts = []
        for j in range(41):
            b = math.tau * j / 40
            # Shape the ring with a small twist; pitch the near edge towards the viewer.
            radial = 90 + (18 + 6 * math.sin(a - .6)) * math.cos(b)
            x, y, z = radial * math.cos(a), radial * math.sin(a), 28 * math.sin(b) + 10 * math.sin(2*a)
            px, py = x, y * .73 - z * .68
            pts.append(f"{685+px*.96-py*.29:.1f},{130+px*.29+py*.96:.1f}")
        highlight = (1 + math.cos(a + 1.15))/2
        start, end = (38, 76, 55), (183, 242, 181)
        rgb = tuple(round(lo + (hi-lo)*highlight) for lo,hi in zip(start,end))
        stroke = "#%02x%02x%02x" % rgb
        pieces.append((math.sin(a), f'<path d="M{"L".join(pts)}Z" fill="#1a3022" stroke="{stroke}" stroke-width=".95"/>'))
    return "".join(v for _,v in sorted(pieces))


SC = """M122 21L106 44H73C54 44 45 49 45 58C45 65 51 69 65 72L83 76C105 81 116 91 116 110C116 137 94 155 60 155H4L20 132H60C78 132 87 126 87 116C87 109 81 105 67 102L48 98C25 93 16 82 16 64C16 38 39 21 74 21ZM244 4L228 27H199C167 27 147 53 147 85C147 107 160 119 182 119H226L210 142H179C142 142 118 122 118 88C118 43 153 8 199 8H219Q234 8 244 4Z"""
MOTION = """@keyframes develop{0%{opacity:.65;transform:rotate(-13deg) scale(.94)}100%{opacity:1;transform:rotate(0) scale(1)}}.sculpture{transform-origin:685px 130px;animation:develop 1.6s cubic-bezier(.2,.75,.3,1) 1}
@keyframes indexLight{from{stroke-dashoffset:250}to{stroke-dashoffset:0}}.index{animation:indexLight 1.6s ease-out 1}"""


def build_svg(github, leetcode, static=False):
    total, streak = count(github, "total"), count(github, "current_streak")
    streak_kind = "Active"
    if streak is None and count(github, "longest_streak") is not None:
        streak, streak_kind = count(github, "longest_streak"), "Longest"
    solved = count(leetcode.get("solved"), "All")
    hard = count(leetcode.get("solved"), "Hard")
    days = count(leetcode.get("calendar"), "active_days")
    def fmt(n):
        return f"{n:,}" if n is not None else "—"
    metrics = [
        ("12M CONTRIBUTIONS", fmt(total)), (f"{streak_kind.upper()} STREAK", fmt(streak) + ("d" if streak is not None else "")),
        (f"LC SOLVED · {fmt(hard)} HARD", fmt(solved)), ("LC ACTIVE DAYS", fmt(days)),
    ]
    summary = "; ".join(f"{k}: {v.replace('—','unavailable')}" for k,v in metrics)
    metal = f'''<linearGradient id="foil" x1="0" y1="0" x2="1" y2=".8"><stop stop-color="{PAPER}"/><stop offset=".45" stop-color="{GOLD}"/><stop offset="1" stop-color="#b59b69"/></linearGradient>'''
    body = f'''
      <rect x="514" y="0" width="346" height="254" fill="#152119"/>
      <rect x="514" y="0" width="346" height="254" fill="url(#dimples)"/>
      <path d="M514 0V254" stroke="{RULE}"/>
      <g aria-hidden="true">
        <path d="M530 30V17h13m271 0h29v13m-313 192v15h15m298-15v15h-15" fill="none" stroke="#647e69"/>
        <g class="sculpture">{coil()}</g>
        <path d="{SC}" transform="translate(651 108) scale(.29)" fill="url(#foil)"/>
        <path d="M550 219h30l15-15h12" fill="none" stroke="{GOLD}" opacity=".68"/>
      </g>
      {label(838,226,"FIG. 01",anchor="end")}
      <path d="M31 33h13m-6.5-6.5v13" fill="none" stroke="{PINE}" stroke-width="2"/>
      {label(56,37,"SYSTEMS & AI ENGINEER",PINE)}
      {text(29,111,"Soumya",61,PAPER,weight=650,spacing="-2.4")}
      {text(29,170,"Chakraborty",61,PAPER,weight=650,spacing="-2.4")}
      {text(33,210,"Multi-agent runtimes, deterministic PR analyzers,",16,MUTED)}
      {text(33,231,"and attack-path security graphs.",16,MUTED)}
      <rect x="0" y="253" width="860" height="94" fill="#152018"/>
      <path d="M0 253.5H860" stroke="{RULE}"/>
      <path class="index" d="M24 253.5H235" stroke="{PINE}" stroke-width="2" stroke-dasharray="250 250"/>
    '''
    for i,(key,val) in enumerate(metrics):
        x = 32+i*211
        if i:
            body += f'<path d="M{x-16} 273v54" stroke="{RULE}"/>'
        body += text(x,300,val,31,PINE if i == 0 else PAPER,weight=650,spacing="-1") + label(x,325,key)
    body += f'<path d="M0 346.5H860" stroke="{RULE}"/>' + label(32,373,"KOLKATA, IN · UTC+5:30") + label(829,373,"OPEN FOR SYSTEMS & DEVTOOLS",GOLD,anchor="end")
    return plate(391, "Soumya Chakraborty: Systems & AI Engineer", f"Soumya builds multi-agent runtimes, deterministic PR analyzers and attack-path security graphs in Kolkata. A sculpted wire ring surrounds his SC monogram. {summary}.", body, defs=metal, motion=MOTION, static=static)


def main():
    write("hero-sc.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"), snapshot(ROOT/"data"/"leetcode.json"), os.getenv("STATIC")=="1"))


if __name__ == "__main__":
    main()
