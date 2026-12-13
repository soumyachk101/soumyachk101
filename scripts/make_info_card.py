"""Draw a personal profile with a tilted wire globe above Kolkata.

[INPUT]: profile_plate supplies type, color and validated GitHub contribution counts.
[OUTPUT]: info-card.svg. STATIC=1 leaves the orbit at rest.
[POS]: The README shows this introduction before the five selected projects.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import math
import os

from profile_plate import (
    BLUE,
    GOLD,
    MUTED,
    PAPER,
    PINE,
    ROOT,
    RULE,
    count,
    label,
    metric,
    plate,
    snapshot,
    text,
    write,
)

GLOBE = """
  <radialGradient id="ocean" cx=".25" cy=".18" r=".85">
    <stop stop-color="#306482"/><stop offset=".65" stop-color="#112b42"/>
    <stop offset="1" stop-color="#071420"/>
  </radialGradient>
  <linearGradient id="orbit" x2="1" y2="0">
    <stop stop-color="#45788e"/><stop offset=".33" stop-color="#9bf4de"/>
    <stop offset=".74" stop-color="#65a7c4"/><stop offset="1" stop-color="#26526a"/>
  </linearGradient>
  <radialGradient id="atmosphere">
    <stop stop-color="#4cb8d7" stop-opacity=".52"/><stop offset="1" stop-color="#164062" stop-opacity="0"/>
  </radialGradient>
"""


def globe():
    lines = []
    for angle in range(-75, 90, 15):
        lat = math.radians(angle)
        dy, r = 87*math.sin(lat), 87*math.cos(lat)
        lines.append(f'<path d="M{-r:.2f} {dy:.2f}Q0 {dy+9:.2f} {r:.2f} {dy:.2f}"/>')
        if angle > 0:
            lines.append(f'<ellipse rx="{dy:.2f}" ry="87"/>')
    return f"""
      <g transform="translate(143 136)" aria-hidden="true">
        <circle r="157" fill="url(#atmosphere)"/>
        <g transform="rotate(-24)" fill="none" stroke="url(#orbit)">
          <ellipse rx="128" ry="29" stroke-width="1.7"/>
          <ellipse rx="116" ry="26" opacity=".6"/>
        </g>
        <circle r="87" fill="url(#ocean)" stroke="#92cce5" stroke-width="1.5"/>
        <g transform="rotate(17)" fill="none" stroke="#7fcfda" stroke-width=".85" opacity=".62">
          <path d="M0-87V87"/>{''.join(lines)}
        </g>
        <circle r="82" stroke="#cae6ff" stroke-opacity=".25" fill="none"/>
        <g transform="rotate(-24)" fill="none" stroke="url(#orbit)">
          <path d="M-128 0A128 29 0 0 0 128 0" stroke-width="2"/>
          <path d="M-116 0A116 26 0 0 0 116 0" opacity=".6"/>
          <path class="spark" d="M-128 0A128 29 0 0 0 128 0" stroke-width="3" stroke="#efffff"
            stroke-dasharray="18 300" stroke-dashoffset="-284" pathLength="260"/>
          <circle cx="-81" cy="22.5" r="5" fill="{PINE}"/>
        </g>
        <g transform="translate(30 -26)" stroke="{GOLD}">
          <circle r="19" fill="#fec36d" fill-opacity=".07" stroke-opacity=".28"/>
          <circle r="11" fill="#ffdda3" fill-opacity=".19"/>
          <circle r="4.5" fill="#ffe7bb"/>
        </g>
      </g>
    """


def build_svg(data, static=False):
    total = metric(count(data, "total"))
    streak = count(data, "current_streak")
    caption = "current streak"
    if streak is None and count(data, "longest_streak") is not None:
        streak, caption = count(data, "longest_streak"), "longest streak"
    body = f"""
      {globe()}
      {label(143,252,"KOLKATA, INDIA",BLUE,"middle")}
      {text(289,54,"Soumya Chakraborty",34,PAPER,weight=650,spacing="-1.15")}
      {text(291,82,"B.Tech CSE",16,MUTED)}
      {text(416,82,"soumyachakraborty.dev",15,PINE,mono=True)}
      <path d="M397 69v16M291 104.5H830" stroke="{RULE}"/>
      {text(291,136,"I build desktop tools for parallel coding agents.",18,PAPER)}
      {text(291,162,"Hydra gives each agent its own Git worktree.",18,PAPER)}
      {label(291,196,"LANGUAGES",BLUE)}
      {text(415,196,"Rust, Swift, TypeScript, Python, Go, C++ and SQL",16)}
      {label(291,224,"RUNTIMES",BLUE)}
      {text(415,224,"GPUI, Tauri v2, Loro CRDT and SQLite",16)}
      {label(291,252,"PLATFORMS",BLUE)}
      {text(415,252,"macOS, Linux and Windows",16)}
      <path d="M30 276.5H830" stroke="{RULE}"/>
      {text(30,310,"GitHub",18,PINE,weight=650)}
      {text(110,310,f"{total} contributions  ·  {metric(streak,'d')} {caption}",15,MUTED)}
      {text(829,310,"FusioniX joint winner  ·  Buildathon regional finalist",15,GOLD,anchor="end")}
    """
    return plate(336,"Soumya Chakraborty · Engineering profile",
                 f"Desktop systems, developer tools and static analysis in Kolkata. GitHub contributions {total}. "
                 f"GitHub {caption} {metric(streak,' days')}.",
                 body, defs=GLOBE, static=static,
                 motion="@keyframes orbit {from {stroke-dashoffset:18} to {stroke-dashoffset:-284}}.spark {animation:orbit 1.7s ease-out 1}")


if __name__ == "__main__":
    write("info-card.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"), os.getenv("STATIC") == "1"))
