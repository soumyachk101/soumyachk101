"""Connect four developer tools, two awards and the activity totals in one index.

[INPUT]: profile_plate reads the GitHub and LeetCode snapshots. PROJECTS supplies the tool descriptions.
[OUTPUT]: highlights-card.svg with unavailable counts marked by a dash.
[POS]: The README closes the activity section with this cross-project index.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""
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
    metric,
    plate,
    snapshot,
    text,
    write,
)

PROJECTS = (
    ("Ensembyte", "Swift · Hydra", "Parallel coding agents", "GPUI and Loro CRDT keep clients in sync.",
     PINE, "M-12 0H12M-7 0Q-3 0 1-9H12M-7 0Q-3 0 1 9H12"),
    ("Orbit", "Device runtime", "Local orchestration", "Runs Claude Code, Cursor and Codex.",
     BLUE, "M-8 0A8 8 0 1 0 8 0A8 8 0 1 0-8 0M-9-1C-26 17 13 5 14-5Q14-9 9-7"),
    ("SwarmAI", "Shared memory", "Cross-worktree recall", "Combines BM25 and dense n-gram search.",
     "#c4b7ef", "M-12-5 0-11 12-5 0 1ZM-12 0 0 6 12 0M-12 5 0 11 12 5"),
    ("VERCODE", "Code review", "Static checks + LLMs", "Routes findings from Semgrep and ESLint.",
     GOLD, "M-12-9H12V5H-2L-8 11V5H-12ZM-5-2-1 1 5-5"),
)


def keycap(x, y, color, icon):
    return f"""
      <g transform="translate({x} {y})" aria-hidden="true">
        <path d="M-21-15 0-25 21-15V14L0 25-21 14Z" fill="#07101c" stroke="#47647c"/>
        <path d="M-21-15 0-25 21-15V10L0 21-21 10Z" fill="{color}" fill-opacity=".14" stroke="{color}"/>
        <path class="etched" d="{icon}" transform="translate(0 -2)" stroke="{color}" fill="none" stroke-width="1.9"
          stroke-linejoin="round" stroke-linecap="round"/>
      </g>
    """


def build_svg(gh, lc, static=False):
    streak = count(gh, "current_streak")
    streak_label = "GitHub streak"
    if streak is None and count(gh, "longest_streak") is not None:
        streak, streak_label = count(gh, "longest_streak"), "Best GitHub streak"
    figures = (
        ("Contributions", metric(count(gh, "total")), PINE),
        (streak_label, metric(streak,"d"), PINE),
        ("LeetCode solved", metric(count(lc.get("solved"), "All")), GOLD),
        ("Hard solved", metric(count(lc.get("solved"), "Hard")), GOLD),
        ("Best LC streak", metric(count(lc.get("calendar"), "max_streak"),"d"), GOLD),
    )
    body = f"""
      {text(29,51,"Engineering highlights",34,PAPER,weight=650,spacing="-1")}
      <path d="M30 72.5H830M430 87V259M30 272.5H830" stroke="{RULE}"/>
    """
    for i, (name, kind, summary, detail, tint, glyph) in enumerate(PROJECTS):
        x, y = 31+(i%2)*421, 111+(i//2)*94
        body += keycap(x+22,y+1,tint,glyph)
        body += text(x+61,y-2,name,22,PAPER,weight=650,spacing="-.6")
        body += text(x+61,y+20,kind,14,tint,mono=True)
        body += text(x+376,y-1,summary,14.5,MUTED,weight=500,anchor="end")
        body += text(x,y+46,detail,15,MUTED)
    body += f"""
      {text(31,305,"Credow",19,GOLD,weight=650)}
      {text(31,329,"FusioniX ’26 · Joint Winner",16,PAPER)}
      {text(452,305,"DrishtiNet",19,BLUE,weight=650)}
      {text(452,329,"DeepMind × Cloud ’26 · Regional Finalist",16,PAPER)}
      <path d="M30 353.5H830" stroke="{RULE}"/>
    """
    for x, (title, value, color) in zip((31,198,377,549,688), figures):
        body += text(x,398,value,30,color,weight=650,spacing="-.8")
        body += text(x,421,title,14.5,MUTED)
    return plate(447,"Engineering highlights",
                 "Ensembyte, Orbit, SwarmAI and VERCODE. Awards for Credow and DrishtiNet. "
                 + ". ".join(f"{title} {value}" for title,value,_ in figures),
                 body, static=static, motion="""@keyframes catch {from {stroke-dashoffset:40} to {stroke-dashoffset:0}}
                 .etched {stroke-dasharray:110;animation:catch 1.1s ease-out 1}""")


if __name__ == "__main__":
    write("highlights-card.svg", build_svg(snapshot(ROOT/"data"/"contributions.json"),
                                          snapshot(ROOT/"data"/"leetcode.json"), os.getenv("STATIC") == "1"))
