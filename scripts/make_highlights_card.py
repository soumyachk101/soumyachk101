"""Join four developer tool sculptures above the two project awards.

[INPUT]: PROJECTS supplies tool names and descriptions. profile_plate supplies type and frame colors.
[OUTPUT]: highlights-card.svg. STATIC=1 omits the single pass of light across the rail.
[POS]: This portfolio index follows the activity charts in README.md.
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
    plate,
    text,
    write,
)

PROJECTS = (
    ("Ensembyte", PINE, "Parallel coding agents", "Swift, GPUI and Loro CRDT"),
    ("Orbit", BLUE, "Local runtime for Codex,", "Claude Code and Cursor"),
    ("SwarmAI", "#c4b7ef", "Worktree memory with", "BM25 and dense n-grams"),
    ("VERCODE", GOLD, "AI code review with", "Semgrep and ESLint"),
)

# --- Studio lighting and materials ------------------------------------------

PAINT = """
  <linearGradient id="rail" gradientUnits="userSpaceOnUse" x1="115" x2="745">
    <stop stop-color="#86ddc2"/><stop offset=".34" stop-color="#96c7f1"/>
    <stop offset=".67" stop-color="#c4b7ef"/><stop offset="1" stop-color="#f1d198"/>
  </linearGradient>
  <linearGradient id="metal" x2="1" y2=".12">
    <stop stop-color="#0f253c"/><stop offset=".18" stop-color="#4c6883"/>
    <stop offset=".34" stop-color="#7d93ab"/><stop offset=".54" stop-color="#1b2f4a"/>
    <stop offset=".92" stop-color="#07101e"/><stop offset="1" stop-color="#435673"/>
  </linearGradient>
  <linearGradient id="ice" x2=".88" y2="1">
    <stop stop-color="#d9f9ff"/><stop offset=".29" stop-color="#6eb4c6"/>
    <stop offset=".65" stop-color="#18293e"/><stop offset="1" stop-color="#526782"/>
  </linearGradient>
  <radialGradient id="planet" cx=".31" cy=".22" r=".79">
    <stop stop-color="#e4f5ff"/><stop offset=".2" stop-color="#96c7f1"/>
    <stop offset=".52" stop-color="#3d78af"/><stop offset=".84" stop-color="#14304b"/>
    <stop offset="1" stop-color="#385c87"/>
  </radialGradient>
  <linearGradient id="prism" x2=".8" y2=".6">
    <stop stop-color="#dbd5ff"/><stop offset=".38" stop-color="#9b95dc"/>
    <stop offset="1" stop-color="#514e94"/>
  </linearGradient>
  <linearGradient id="paper" x2=".6" y2="1">
    <stop stop-color="#ffe7b0"/><stop offset=".33" stop-color="#996f46"/>
    <stop offset=".84" stop-color="#624736"/><stop offset="1" stop-color="#322d31"/>
  </linearGradient>
  <radialGradient id="beam">
    <stop stop-color="white"/><stop offset="1" stop-color="white" stop-opacity="0"/>
  </radialGradient>
  <g id="flare">
    <circle r="10" fill="url(#beam)" opacity=".55"/>
    <path d="M0-8Q0 0 10 0Q0 0 0 8Q0 0-10 0Q0 0 0-8Z" fill="#fff"/>
  </g>
  <g id="platelet" stroke-linejoin="round">
    <path d="M-38 0V8L0 27 38 8V0" fill="#393965" stroke="#a79ae8"/>
    <path d="M-38 0 0-19 38 0 0 19Z" fill="url(#prism)" stroke="#eee9ff"/>
    <path d="M-28 0 0-14 28 0 0 14Z" fill="#231c42" opacity=".55"/>
    <path d="M0 19V26" stroke="#efe6ff"/>
  </g>
  <path id="award" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"
    d="M0-9 3-3 10-2 5 3 6 10 0 7-6 10-5 3-10-2-3-3Z"/>
"""

TOOLS = (
    """
    <g transform="translate(0 -3)">
      <path d="M-34-18 0-38 34-18V20L0 39-34 20Z" fill="url(#metal)" stroke="#8fbdc2"/>
      <path d="M-34-23 0-42 34-23V14L0 33-34 14Z" fill="url(#ice)" stroke="#c1fff1"/>
      <path d="M-29-20 0-36 29-20V11L0 27-29 11Z" fill="#103342" stroke="#83ebd7"/>
      <path d="M-29-20 0-36 28-21-29 7Z" fill="#7fd8ca" opacity=".17"/>
      <g stroke="#b3ffed" fill="none" stroke-linecap="round" stroke-width="3.5">
        <path d="M-17-4H16M-10-4C-3-4-3-18 7-18H16M-10-4C-3-4-3 10 7 10H16"/>
      </g>
      <g fill="currentColor">
        <circle cx="-17" cy="-4" r="4"/><circle cx="16" cy="-4" r="3.5"/>
        <circle cx="16" cy="-18" r="3.5"/><circle cx="16" cy="10" r="3.5"/>
      </g>
      <use href="#flare" x="-28" y="-26"/>
    </g>
    """,
    """
    <g transform="rotate(-30)">
      <ellipse rx="49" ry="15" stroke="#a6c8fa" stroke-width="2" fill="none"/>
      <circle r="32" fill="url(#planet)" stroke="#a7d7ff"/>
      <path d="M-49 0A49 15 0 0 0 49 0" stroke="#0f1836" stroke-width="6" fill="none" opacity=".55"/>
      <path d="M-49 0A49 15 0 0 0 49 0" stroke="#d4edff" stroke-width="3" fill="none"/>
      <path d="M-57 0A57 18 0 0 0 57 0" stroke="#9ac5f4" stroke-width="1" fill="none"/>
      <circle cx="41" cy="8" r="6.2" fill="url(#planet)" stroke="#d6ecff"/>
      <use href="#flare" x="-32" y="11"/>
    </g>
    """,
    """
    <g transform="translate(0 -4)">
      <use href="#platelet" y="16"/><use href="#platelet"/><use href="#platelet" y="-16"/>
      <path d="M-14-17 7-23 10-11Z" fill="none" stroke="#e4e0ff" stroke-width="1.5"/>
      <g fill="white">
        <circle cx="-14" cy="-17" r="3.5"/><circle cx="7" cy="-23" r="3.5"/>
        <circle cx="10" cy="-11" r="3.5"/>
      </g>
      <use href="#flare" x="29" y="-20"/>
    </g>
    """,
    """
    <g transform="translate(-5 -1)" stroke-linejoin="round">
      <rect x="-28" y="-36" width="60" height="61" rx="6" fill="url(#metal)" stroke="#927b63" transform="rotate(14)"/>
      <path d="M-34-27Q-34-32-28-32H25Q31-32 31-26V13Q31 19 25 19H-8L-24 34V19H-28Q-34 19-34 13Z"
        fill="url(#paper)" stroke="#ffe6b2" stroke-width="1.6"/>
      <path d="M-25-20H19M-25-10H11M-25 0H-5" fill="none" stroke="#ffebc6" stroke-width="3" stroke-linecap="round"/>
      <circle cx="25" cy="16" r="18" fill="#1d242b" stroke="#ffdf9c" stroke-width="2"/>
      <path d="M16 16l6 6 12-13" fill="none" stroke="#ffe4b1" stroke-width="3.5" stroke-linecap="round"/>
      <use href="#flare" x="-30" y="-31"/>
    </g>
    """,
)

MOTION = """
  @keyframes connect {from {stroke-dashoffset:50} to {stroke-dashoffset:-700}}
  .signal {animation:connect 1.9s ease-in-out 1}
"""


def build_svg(static=False):
    body = """
      <g fill="none" stroke="url(#rail)">
        <path d="M115 67H745" stroke-width="5" opacity=".11"/>
        <path d="M115 67H745" stroke-width="1.3" opacity=".75"/>
        <path d="M115 63H745M115 71H745" opacity=".38" stroke-dasharray="1 5"/>
        <path d="M115 67H745" class="signal" stroke="#ffffff" stroke-width="1.8"
          stroke-dasharray="25 800" stroke-dashoffset="-700"/>
      </g>
    """
    for i, ((name, tint, line1, line2), glyph) in enumerate(zip(PROJECTS, TOOLS, strict=True)):
        x = 115 + 210 * i
        body += f"""
          <g transform="translate({x} 61)" aria-hidden="true" color="{tint}">
            <ellipse rx="95" ry="83" fill="url(#light{i})" opacity=".22"/>
            <ellipse rx="51" ry="13" cy="36" fill="#050b14" opacity=".7"/>
            <ellipse cy="36" rx="43" ry="9" fill="url(#metal)" stroke="{tint}" stroke-opacity=".36"/>
            <ellipse cy="34" rx="43" ry="8" fill="#162132" stroke="{tint}" stroke-width="1.25"/>
            <ellipse cy="34" rx="31" ry="4" fill="currentColor" opacity=".22"/>
            {glyph}
          </g>
          {text(x,138,name,23,PAPER,weight=660,anchor="middle",spacing="-.6")}
          {text(x,162,line1,15,MUTED,anchor="middle")}
          {text(x,182,line2,15,MUTED,anchor="middle")}
        """
    body += f"""
      <path d="M30 203.5H830M405 221V247" stroke="{RULE}"/>
      <use href="#award" x="44" y="233" color="{GOLD}"/>
      {text(65,239,"Credow",18,GOLD,weight=650)}
      {text(151,239,"FusioniX ’26 · Joint Winner",16,PAPER)}
      <use href="#award" x="437" y="233" color="{BLUE}"/>
      {text(458,239,"DrishtiNet",18,BLUE,weight=650)}
      {text(556,239,"DeepMind × Cloud ’26 · Regional Finalist",15,PAPER)}
    """
    lights = "".join(
        f'<radialGradient id="light{i}"><stop stop-color="{tint}"/>'
        f'<stop offset="1" stop-color="{tint}" stop-opacity="0"/></radialGradient>'
        for i, (_, tint, _, _) in enumerate(PROJECTS)
    )
    return plate(
        263,
        "Engineering highlights",
        "Ensembyte, Orbit, SwarmAI and VERCODE. Credow won jointly at FusioniX. "
        "DrishtiNet was a Google DeepMind × Google Cloud Startup Buildathon regional finalist.",
        body,
        defs=PAINT + lights,
        motion=MOTION,
        static=static,
    )


if __name__ == "__main__":
    write("highlights-card.svg", build_svg(os.getenv("STATIC") == "1"))
