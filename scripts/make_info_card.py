"""Draw the engineering introduction and a miniature glass processor.

[INPUT]: profile_plate supplies type, material colors, the clipped frame and motion controls.
[OUTPUT]: info-card.svg shows the worktree model, languages, tools and platforms. STATIC=1 omits the reflection.
[POS]: This panel connects the identity plate to the five project illustrations.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os

from profile_plate import (
    BLUE,
    MUTED,
    PAPER,
    PINE,
    RULE,
    label,
    plate,
    text,
    write,
)

STACK = (
    ("Languages", "Rust, Swift, TypeScript, Python, Go, C++ and SQL"),
    ("Tools", "GPUI, Tauri v2, Loro CRDT and SQLite"),
    ("Platforms", "macOS, Linux and Windows"),
)

PAINT = """
  <radialGradient id="pool">
    <stop stop-color="#3a7c89"/><stop offset=".56" stop-color="#12324a"/>
    <stop offset="1" stop-color="#132538" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="edge" x2="1" y2="0">
    <stop stop-color="#4a718e"/><stop offset=".05" stop-color="#304960"/>
    <stop offset=".46" stop-color="#192e44"/><stop offset=".5" stop-color="#a2c5d5"/>
    <stop offset=".51" stop-color="#0b192a"/><stop offset=".96" stop-color="#21374c"/>
    <stop offset="1" stop-color="#6da2b5"/>
  </linearGradient>
  <linearGradient id="wafer" x2=".8" y2="1">
    <stop stop-color="#366e89"/><stop offset=".48" stop-color="#152d42"/><stop offset="1" stop-color="#152433"/>
  </linearGradient>
  <linearGradient id="glass" x2=".4" y2="1">
    <stop stop-color="#87eeea"/><stop offset=".35" stop-color="#357682"/>
    <stop offset=".65" stop-color="#204b5f"/><stop offset="1" stop-color="#65bcba"/>
  </linearGradient>
  <linearGradient id="gold">
    <stop stop-color="#8e6746"/><stop offset=".44" stop-color="#ffe7b7"/><stop offset="1" stop-color="#b39061"/>
  </linearGradient>
  <radialGradient id="glint">
    <stop stop-color="white"/><stop offset=".2" stop-color="#abfdf6" stop-opacity=".8"/>
    <stop offset="1" stop-color="#54d7de" stop-opacity="0"/>
  </radialGradient>
  <clipPath id="lid"><path d="M-59 0 0-32 59 0 0 32Z"/></clipPath>
"""

MOTION = """
  @keyframes polish {to {transform:translateX(188px)}}
  .polish {animation:polish 1.8s cubic-bezier(.25,.55,.34,1) 1}
"""


def processor():
    # Gold contact rows follow the two exposed sides of the silicon die.
    pins = "".join(
        f'<rect x="{side*i*5-1.6}" y="{34-i*2.7:.1f}" width="3.2" height="12" fill="url(#gold)"/>'
        for side in (-1, 1)
        for i in range(1, 12)
    )
    return f"""
      <g transform="translate(100 89)" aria-hidden="true" stroke-linejoin="round">
        <ellipse rx="130" ry="118" fill="url(#pool)" opacity=".85"/>
        <path d="M-94 24 -64 40 -64 60 -29 79 M-85-3 -50 16 M94 24 64 40 64 60 29 79 M85-3 50 16"
              stroke="#6da4b9" fill="none" opacity=".49"/>
        <ellipse cy="56" rx="70" ry="19" fill="#060c16" opacity=".56"/>
        <path d="M-78 25V35L0 77 78 35V25Z" fill="url(#edge)" stroke="#6d8eab"/>
        <path d="M-78 25 0-17 78 25 0 67Z" fill="url(#wafer)" stroke="#9cbdcc"/>
        <path d="M-70 25 0-13 70 25 0 63Z" fill="#0e192a" stroke="#6197aa"/>
        <path d="M-69 25 0-12 69 25 0 62Z" fill="none" stroke="#7599ae" stroke-width="4" stroke-dasharray="1 4"/>
        {pins}
        <path d="M-64-6V4L0 39 64 4V-6Z" fill="url(#edge)" stroke="#75b7c8"/>
        <path d="M-64-6 0-41 64-6 0 29Z" fill="url(#wafer)" stroke="#8ec3ce"/>
        <path d="M-62 1 0 35 62 1" fill="none" stroke="#8fafc7" opacity=".5"/>
        <path d="M-56-6 0-36 56-6 0 24Z" fill="#0b1927" stroke="#75dbd0" stroke-width="2"/>
        <ellipse cy="22" rx="47" ry="14" fill="url(#glint)" opacity=".43"/>
        <g transform="translate(0 -34)">
          <path d="M-59 0V10L0 42 59 10V0Z" fill="url(#glass)" stroke="#84cad2"/>
          <path d="M-59 6 0 38 59 6" stroke="#baf0df" opacity=".6" fill="none"/>
          <g clip-path="url(#lid)">
            <rect x="-60" y="-33" width="120" height="66" fill="url(#glass)"/>
            <path d="M-51 0 0-28 51 0 0 28Z" fill="#122b43" stroke="#7bb1bd"/>
            <path d="M-54-5 14-19 34-4-29 14Z" fill="#aef5ee" opacity=".09"/>
            <path class="polish" d="M-85-33-119 33" stroke="white" stroke-width="18" opacity=".23"/>
          </g>
          <path d="M-59 0 0-32 59 0 0 32Z" fill="none" stroke="#ccfff6" stroke-width="1.4"/>
          <path d="M-11-12-23 0-11 12M11-12 23 0 11 12M4-16-4 16"
                transform="matrix(.92 .5 -.92 .5 0 0)" stroke="#c1fff7" stroke-width="5" fill="none"/>
          <ellipse cx="42" cy="-9" rx="21" ry="9" fill="url(#glint)"/>
          <path d="M42-17Q42-9 53-9Q42-9 42-1Q42-9 31-9Q42-9 42-17" fill="white"/>
        </g>
      </g>
    """


def build_svg(static=False):
    body = f"""
      {processor()}
      {label(206,29,"B.TECH CSE   ·   KOLKATA, INDIA",PINE)}
      {text(829,29,"soumyachakraborty.dev",13,BLUE,mono=True,anchor="end")}
      {text(204,64,"I work on runtimes for coding agents.",29,PAPER,weight=640,spacing="-.9")}
      {text(206,88,"I use Git worktrees to isolate edits and CRDTs to sync desktop clients.",17,MUTED)}
      <path d="M206 103.5H829" stroke="{RULE}"/>
    """
    for i, (role, detail) in enumerate(STACK):
        y = 126 + i * 23
        body += label(206, y, role.upper(), BLUE)
        body += text(313, y, detail, 16, PAPER)
    return plate(
        192,
        "Engineering profile · B.Tech CSE in Kolkata, India",
        "Hydra runs coding agents in separate Git worktrees. " + ". ".join(value for _, value in STACK) + ".",
        body,
        defs=PAINT,
        motion=MOTION,
        static=static,
    )


if __name__ == "__main__":
    write("info-card.svg", build_svg(os.getenv("STATIC") == "1"))
