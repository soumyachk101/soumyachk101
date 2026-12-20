"""Connect the featured tools along the portfolio's Kolkata tram line.

[INPUT]: PROJECTS supplies project descriptions. portfolio_art embeds the local nightliner sprite.
[OUTPUT]: highlights-card.svg presents four developer tools and two award projects.
[POS]: After the activity charts, the profile uses the portfolio tram for navigation imagery.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
import os

from bengal_print import BLUE, INK, MUTED, RULE, TEAL
from kolkata import backdrop, field, rule, title
from portfolio_art import image
from profile_plate import plate, text, write

PROJECTS = (
    ("Ensembyte", "Parallel coding agents", "Swift, GPUI and Loro CRDT"),
    ("Orbit", "Local runtime for Codex,", "Claude Code and Cursor"),
    ("SwarmAI", "Worktree memory with", "BM25 and dense n-grams"),
    ("VERCODE", "AI code review with", "Semgrep and ESLint"),
)

MOTION = """
  @keyframes arrive {from {transform:translateX(-36px)} to {transform:translateX(0)}}
  .tram {animation:arrive 1.5s cubic-bezier(.2,.7,.2,1) 1}
"""


def build_svg(static=False):
    body = f"""
      {backdrop(280)}
      {title(28,50,"Developer tools")}
      {rule(306,40,467)}
      <g aria-hidden="true">
        <defs><path d="M-10 94C75 108 167 74 273 87S435 100 512 89S722 87 875 92" id="track"/></defs>
        <g fill="none">
          <use href="#track" stroke="#849ec7" stroke-width="10" stroke-dasharray="1.5 6"/>
          <use href="#track" stroke="#365c91" stroke-width="1.2" y="-2.7"/>
          <use href="#track" stroke="#365c91" stroke-width="1.2" y="2.7"/>
        </g>
        <g class="tram">{image("kolkata-nightliner.webp",766,13,79,79)}</g>
      </g>
    """
    for i, (name, line1, line2) in enumerate(PROJECTS):
        x = 115 + i*210
        y = (94, 93, 87, 89)[i]
        body += f"""
          <circle cx="{x}" cy="{y}" r="8" stroke="{BLUE}" fill="white" stroke-width="1.8"/>
          <circle cx="{x}" cy="{y}" r="3.7" fill="{BLUE}"/>
          {text(x,138,name,23,INK,weight=650,anchor="middle",spacing="-.65")}
          {text(x,165,line1,15.5,MUTED,anchor="middle")}
          {text(x,186,line2,15.5,MUTED,anchor="middle")}
        """
    body += f"""
      <path d="M30 211H830M402 226V262" stroke="{RULE}"/>
      {text(29,250,"Credow",18,TEAL,weight=630)}
      {text(109,250,"FusioniX ’26 joint winner",16,INK)}
      {text(425,250,"DrishtiNet",18,BLUE,weight=630)}
      {text(522,250,"DeepMind × Cloud ’26 regional finalist",16,INK)}
    """
    return plate(
        280, "Developer tools and distinctions",
        "A Kolkata tram connects Ensembyte, Orbit, SwarmAI and VERCODE. Credow won jointly at FusioniX. "
        "DrishtiNet reached the regional final of the Google DeepMind × Google Cloud Startup Buildathon.",
        body, defs=field(), motion=MOTION, static=static,
    )


if __name__ == "__main__":
    write("highlights-card.svg", build_svg(os.getenv("STATIC") == "1"))
