"""Draw each merged pull request as two branch tracks joining at a lens.

[INPUT]: Local merge records supply repository, PR number, copy and a subject glyph.
[OUTPUT]: main writes each 860 x 180 assets/card-*.svg. STATIC=1 omits the trace.
[POS]: The profile README embeds the featured merge. This file owns the archive too.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import os
from dataclasses import dataclass
from html import escape
from pathlib import Path

from theme import MONO, SANS, P, chassis_rect, close_svg, open_svg


@dataclass(frozen=True)
class Merge:
    slug: str
    project: str
    number: int
    glyph: str
    lines: tuple[str, str]
    description: str


REPOSITORIES = {
    "RSCode": "rokartur/rscode",
    "T3 Code": "pingdotgg/t3code",
    "Promptfoo": "promptfoo/promptfoo",
    "Graphify Docs": "Graphify-Labs/docs",
    "Apache ShenYu": "apache/shenyu-website",
}

MERGES = (
    Merge("rscode-windows-bundle", "RSCode", 559, "package_check",
          ("Windows bundles keep the right", "version of each root dependency."),
          "Merged PR #559 keeps nested dependencies from replacing root versions in Windows bundles."),
    Merge("t3code-hindi-dictation-spacing", "T3 Code", 55992, "speech_spacing",
          ("Automatic dictation keeps", "Hindi words separated."),
          "Merged PR #55992 preserves Devanagari word spacing in automatic dictation."),
    Merge("t3code-color-picker-thumb", "T3 Code", 55948, "color_thumb",
          ("Color pickers keep the same", "color until you drag."),
          "Merged PR #55948 keeps accent colors unchanged when grabbing a picker thumb."),
    Merge("t3code-image-preview-pinch", "T3 Code", 55868, "image_fit",
          ("Image previews stay fitted", "when you pinch to zoom out."),
          "Merged PR #55868 prevents zoom-out from enlarging a fitted image preview."),
    Merge("t3code-terminal-sidebar-contrast", "T3 Code", 55816, "terminal_outline",
          ("The active terminal stays", "visible in forced colors."),
          "Merged PR #55816 adds an inset outline to the active terminal row in forced colors."),
    Merge("t3code-thread-show-zero-messages", "T3 Code", 55775, "terminal",
          ("Thread status skips history", "when zero messages are requested."),
          "Merged PR #55775 avoids an extra history fetch in t3 thread show --messages 0."),
    Merge("t3code-whole-word-indexing", "T3 Code", 55758, "search",
          ("Whole-word regex matches", "stay consistent while indexing."),
          "Merged PR #55758 fixes missing whole-word regex matches while the workspace index builds."),
    Merge("t3code-review-diff-filenames", "T3 Code", 55730, "docs",
          ("Chat review diffs keep", "the full filename."),
          "Merged PR #55730 preserves filenames containing tabs or line breaks in chat review diff excerpts."),
    Merge("t3code-git-remote-reset", "T3 Code", 55684, "branch",
          ("PR matching follows Git", "after a remote URL reset."),
          "Merged PR #55684 matches the correct pull request after a Git remote URL reset."),
    Merge("t3code-bangla-dictation", "T3 Code", 55599, "mic",
          ("Automatic dictation keeps", "Bangla words separated."),
          "Merged PR #55599 preserves Bangla word spacing in automatic dictation, including mixed Bangla–English drafts."),
    Merge("t3code-service-env-multiline", "T3 Code", 55093, "settings",
          ("LAN changes preserve", "multiline service.env values."),
          "Merged PR #55093 preserves multiline service.env values when changing LAN settings."),
    Merge("t3code-update-mirror-yaml", "T3 Code", 55032, "code",
          ("CLI update mirrors accept", "quoted version keys."),
          "Merged PR #55032 accepts quoted version keys in managed CLI update mirrors."),
    Merge("t3code-workspace-search-filters", "T3 Code", 54999, "filter",
          ("Workspace search respects", "filters on the first try."),
          "Merged PR #54999 keeps workspace search filters working during indexing."),
    Merge("t3code-gitlab-activity", "T3 Code", 54957, "timeline",
          ("GitLab issue timelines keep", "later closes and reopens."),
          "Merged PR #54957 retains close and reopen events from later pages of GitLab issue "
          "history."),
    Merge("t3code-notebook-progress", "T3 Code", 54947, "notebook",
          ("Saved Jupyter notebooks show", "the final progress value."),
          "Merged PR #54947 keeps the final value from a progress redraw in saved Jupyter "
          "notebooks."),
    Merge("t3code-worktree-cache", "T3 Code", 54940, "database",
          ("macOS worktrees reuse the cache", "for filenames starting with U+FEFF."),
          "Merged PR #54940 preserves leading U+FEFF in Git index filenames so macOS worktrees can "
          "reuse the cache."),
    Merge("t3code-codex-usage", "T3 Code", 54918, "usage",
          ("Late Codex usage reports no longer", "count the same response twice."),
          "Merged PR #54918 prevents late Codex usage updates from counting the same response "
          "twice."),
    Merge("t3code-worktree-import", "T3 Code", 54906, "branch",
          ("Claude sessions are no longer skipped", "when the worktree ends in a space."),
          "Merged PR #54906 restores Claude sessions in Git worktrees whose directory names end in "
          "a space, preserving the exact path."),
    Merge("t3code-schedule-dst", "T3 Code", 54891, "clock",
          ("Saturday tasks stay on schedule", "when clocks spring forward in Nuuk."),
          "Merged PR #54891 keeps fixed-time tasks on their scheduled weekday when clocks spring "
          "forward. In Nuuk, the scheduler now finds the Saturday 09:00 run instead of skipping "
          "it."),
    Merge("t3code-thread-search", "T3 Code", 54880, "chat",
          ("Thread search now finds “Москва”", "for “москва” even without an index."),
          "Merged PR #54880 keeps case-insensitive matches when thread search scans messages, "
          "including mixed-script queries."),
    Merge("t3code-viewed-revision", "T3 Code", 54854, "eye",
          ("Marking a PR file Viewed no longer", "saves a stale revision."),
          "Merged PR #54854 prevents a stale revision from being saved when marking a pull request "
          "file Viewed."),
    Merge("t3code-cli-startup", "T3 Code", 54842, "folder",
          ("A trailing space no longer opens", "the wrong project folder."),
          "Merged PR #54842 keeps the full working directory and stops the CLI from registering "
          "the wrong project when the path ends in whitespace."),
    Merge("t3code-onboarding-origin", "T3 Code", 54823, "origin",
          ("Onboarding now shows", "the correct Git origin."),
          "Merged PR #54823 keeps the correct Git origin when onboarding reads a configuration "
          "with a leading byte-order mark."),
    Merge("t3-code-trace-summary", "T3 Code", 54427, "pulse",
          ("Trace reports now exclude", "spans outside the time window."),
          "Merged PR #54427 excludes future-dated spans from time-filtered CLI trace summaries."),
    Merge("t3-code-jfif-preview", "T3 Code", 54293, "photo",
          ("JFIF photos now preview", "in the chat image gallery."),
          "Merged PR #54293 lets JFIF photos appear as thumbnails and open alongside JPGs in the "
          "chat gallery."),
    Merge("t3-code-ripgrep-context", "T3 Code", 54261, "file",
          ("Stopped ripgrep context lines", "from replacing filenames."),
          "Merged PR #54261 fixed single-file ACP search results that showed a leading ripgrep "
          "context line instead of the filename."),
    Merge("t3-code-sharp-s", "T3 Code", 54232, "sharp-s",
          ("Fixed workspace search for", "German ß and ẞ."),
          "Merged PR #54232 fixed case-insensitive workspace search for ß and ẞ, including Whole "
          "Word searches. SS remains a separate spelling."),
    Merge("t3-code-model-mentions", "T3 Code", 54160, "mention",
          ("Fixed model mention search", "by catalog ID."),
          "Merged PR #54160 fixed composer suggestions for model mentions typed with a full "
          "catalog ID, such as @moonshotai/kimi-k2.5, on web, classic mobile and Nitro."),
    Merge("t3-code-secret-request", "T3 Code", 53535, "lock",
          ("Kept line breaks in", "secret-request instructions."),
          "Pull request 53535 preserved plain-text line breaks in secret-request reasons and was "
          "merged upstream."),
    Merge("t3-code-voice-settings", "T3 Code", 53482, "mic",
          ("Clarified when voice dictation", "updates the draft."),
          "Pull request 53482 clarified when voice dictation updates the draft and was merged "
          "upstream."),
    Merge("t3-code-workspace-search", "T3 Code", 53442, "search",
          ("Fixed case-insensitive search", "for accented text."),
          "Pull request 53442 addressed case-insensitive workspace search for accented text and "
          "was merged upstream."),
    Merge("t3-code-cli-docs", "T3 Code", 53386, "terminal",
          ("Clarified CLI setup for the", "launcher and background service."),
          "Pull request 53386 addressed the CLI docs for installing the launcher and background "
          "service and was merged upstream."),
    Merge("t3-code-contribution", "T3 Code", 53302, "trace",
          ("Fixed a broken link in", "the OpenTelemetry docs."),
          "Pull request 53302 fixed a broken link in the OpenTelemetry docs and was merged "
          "upstream."),
    Merge("promptfoo-eval-reruns", "Promptfoo", 13168, "alert",
          ("Unreadable eval results", "now fail instead of passing."),
          "Merged PR #13168 reports an error rather than a false success when an eval rerun cannot "
          "read previous results."),
    Merge("apache-shenyu-contribution", "Apache ShenYu", 1196, "link",
          ("Fixed a broken Contributor", "Guide link on the website."),
          "Pull request 1196 fixed a broken Contributor Guide link on the project website and was "
          "merged upstream."),
    Merge("graphify-docs", "Graphify Docs", 515, "docs",
          ("Matched local docs link checks", "to the CI version."),
          "Pull request 515 aligned the local Mintlify link check with CI and was merged upstream."),
)

# --- Subject engravings in a 24-unit square ----------------------------------

GLYPHS = {
    "package_check": "M3 7l9-5 9 5-9 5zM7.5 4.5l9 5M3 7v10l9 5v-10M21 7v5M15 18l2.5 2.5 5-6",
    "speech_spacing": "M2 4h20v13H11l-5 4v-4H2zM5 9h5m4 0h5M5 12h4m6 0h4M11 14h2",
    "color_thumb": "M3 3h18v12H3zM5 20h6m6 0h2M10 8a2 2 0 1 0 4 0 2 2 0 1 0-4 0M11 20a3 3 0 1 0 6 0 3 3 0 1 0-6 0",
    "image_fit": "M7 3H3v4m14-4h4v4M3 17v4h4m10 0h4v-4M6 8h12v8H6zM7 15l4-4 2 2 2-2 2 3",
    "terminal_outline": "M2 3h20v18H2zM2 7h20M9 7v14M4 12h3v5H4zM12 11l3 2.5-3 2.5m5 1h3",
    "settings": "M2 5h3m5 0h12M2 12h12m5 0h3M2 19h3m5 0h12"
                "M5 5a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0"
                "M14 12a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0"
                "M5 19a2.5 2.5 0 1 0 5 0 2.5 2.5 0 1 0-5 0",
    "code": "M7 6l-5 6 5 6M17 6l5 6-5 6M14 3l-4 18",
    "filter": "M2 4h20l-8 9v6l-4 2v-8Z",
    "timeline": "M6 8v8M4 6a2 2 0 1 0 4 0 2 2 0 1 0-4 0"
                "M4 18a2 2 0 1 0 4 0 2 2 0 1 0-4 0M12 6h9M12 12h6M12 18h9",
    "notebook": "M5 2h15v20H5zM2 7h5m-5 5h5m-5 5h5M11 8h5m-5 4h4",
    "database": "M3 6a9 4 0 1 0 18 0 9 4 0 1 0-18 0v12a9 4 0 0 0 18 0V6"
                "M3 12a9 4 0 0 0 18 0",
    "usage": "M3 3v18h19M9 16V9m5 7V4m5 12v-5",
    "branch": "M6 3v13M3 19a3 3 0 1 0 6 0 3 3 0 1 0-6 0"
              "M15 5a3 3 0 1 0 6 0 3 3 0 1 0-6 0M18 8c0 8-7 3-10 9",
    "clock": "M2 12a10 10 0 1 0 20 0 10 10 0 1 0-20 0M12 6v6l4 3",
    "chat": "M3 3h18v14H9l-6 5ZM8 8h8m-8 5h5",
    "eye": "M1 12Q12-5 23 12 12 29 1 12ZM8 12a4 4 0 1 0 8 0 4 4 0 1 0-8 0",
    "folder": "M2 5h8l3 3h9v12H2zM2 11h20",
    "pulse": "M1 12h5l3-9 5 18 3-9h6",
    "photo": "M2 3h20v18H2ZM2 17l5-5 4 4 5-5 6 6M7 8a1 1 0 1 0 2 0 1 1 0 1 0-2 0",
    "file": "M5 2h9l5 5v15H5ZM14 2v5h5M9 12h6m-6 5h6",
    "sharp-s": "M5 22V8a6 6 0 1 1 9 5c8 4 3 12-4 7",
    "trace": "M2 4h20M6 9h7M10 14h9M13 19h3",
    "origin": "M2 12h5m10 0h5M7 12a5 5 0 1 0 10 0 5 5 0 1 0-10 0",
    "search": "M2 10a8 8 0 1 0 16 0 8 8 0 1 0-16 0M16 16l6 6",
    "mention": "M8 12a4 4 0 1 0 8 0 4 4 0 1 0-8 0M16 8v5a3 3 0 0 0 6 0v-1"
               "a10 10 0 1 0-5 8.66",
    "lock": "M4 10h16v11H4ZM7 10V7a5 5 0 0 1 10 0v3M12 14v3",
    "mic": "M8 6a4 4 0 0 1 8 0v4a4 4 0 0 1-8 0ZM4 10a8 8 0 0 0 16 0M12 18v4",
    "terminal": "M2 4h20v16H2ZM6 9l3 3-3 3m6 0h5",
    "link": "M10 7l3-3a5 5 0 0 1 7 7l-3 3M7 10l-3 3a5 5 0 0 0 7 7l3-3M8 16l8-8",
    "alert": "M2 12a10 10 0 1 0 20 0 10 10 0 1 0-20 0M12 6v7m0 4v.3",
    "docs": "M2 4q6-2 10 1 4-3 10-1v15q-6-2-10 1-4-3-10-1ZM12 5v15",
}


# --- Branch tracks and merge lens -------------------------------------------

MINT, ICE, GOLD = P("sage_hi"), P("steel_hi"), P("champagne")
MAIN = "M410 158 868 44"
BRANCH = "M420 11 549 81Q600 111 650 98L700 86"
MOTION = """
  @media (prefers-reduced-motion:no-preference) {
    .trace {animation:merge 1.5s cubic-bezier(.5,0,.4,1) .15s 1 both}
    @keyframes merge {from {stroke-dashoffset:12} to {stroke-dashoffset:-102}}
  }
"""

DEFS = f"""
  <linearGradient id="falloff">
    <stop stop-color="white" stop-opacity="0"/>
    <stop offset=".23" stop-color="white"/>
    <stop offset=".85" stop-color="white"/>
    <stop offset="1" stop-color="white" stop-opacity="0"/>
  </linearGradient>
  <mask id="field" maskUnits="userSpaceOnUse" x="410" y="2" width="448" height="176">
    <rect x="410" y="2" width="448" height="176" fill="url(#falloff)"/>
  </mask>
  <pattern id="mesh" width="52" height="26" patternUnits="userSpaceOnUse">
    <path d="M0 0 52 26M52 0 0 26" fill="none" stroke="{ICE}" stroke-opacity=".1"/>
    <circle cx="26" cy="13" r=".95" fill="{ICE}" opacity=".35"/>
  </pattern>
  <linearGradient id="alloy">
    <stop stop-color="#526778"/><stop offset=".09" stop-color="#263242"/>
    <stop offset=".21" stop-color="#526b7e"/><stop offset=".34" stop-color="#182431"/>
    <stop offset=".67" stop-color="#0c151e"/><stop offset=".87" stop-color="#364b5d"/>
    <stop offset="1" stop-color="#152634"/>
  </linearGradient>
  <linearGradient id="bevel" x2="1" y2="1">
    <stop stop-color="#e1effc"/><stop offset=".26" stop-color="#47627b"/>
    <stop offset=".5" stop-color="#1d3743"/><stop offset=".8" stop-color="#92b1bf"/>
    <stop offset="1" stop-color="#2a4956"/>
  </linearGradient>
  <radialGradient id="aura">
    <stop stop-color="{MINT}" stop-opacity=".45"/>
    <stop offset="1" stop-color="{MINT}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glass" cx=".36" cy=".22" r=".87">
    <stop stop-color="#376466"/><stop offset=".65" stop-color="#112432"/>
    <stop offset=".87" stop-color="#18434a"/><stop offset="1" stop-color="#479288"/>
  </radialGradient>
"""


def rail(route: str, tone: str, motion: bool) -> str:
    lines = [
        f'<path d="{route}" stroke="{color}" stroke-width="{width}" opacity="{alpha}"/>'
        for color, width, alpha in [
            ("#516374", 13, .38), ("#050b10", 11, 1), (tone, 7, .24), (tone, 3, .86),
            ("#f5ffff", 1, .55),
        ]
    ]
    if motion:
        lines.append(f'<path class="trace" d="{route}" pathLength="100" stroke="#f5ffff" '
                     'stroke-width="4" stroke-dasharray="10 120" stroke-dashoffset="-102"/>')
    return "\n".join(lines)


def pin(x: int, y: int, tone: str) -> str:
    return f"""<g transform="translate({x} {y})">
      <ellipse rx="17" ry="11" cy="2" fill="#050b10" stroke="#2d404e"/>
      <path d="M-13-5v6a13 8 0 0 0 26 0v-6" fill="url(#alloy)" stroke="#445b72"/>
      <ellipse rx="13" ry="8" cy="-5" fill="#132330" stroke="url(#bevel)" stroke-width="2"/>
      <ellipse rx="7" ry="4.3" cy="-5" stroke="{tone}" stroke-width="2"/>
      <ellipse rx="3" ry="1.9" cy="-5" fill="{tone}"/>
    </g>"""


def lens(glyph: str) -> str:
    return f"""<g transform="translate(694 88)">
      <ellipse rx="130" ry="80" fill="url(#aura)"/>
      <ellipse rx="79" ry="48" cy="4" fill="#050c15" stroke="#405466"/>
      <path d="M-72-5v7a72 44 0 0 0 144 0v-7" fill="url(#alloy)" stroke="#3b5664"/>
      <ellipse rx="72" ry="44" cy="-5" fill="#162736" stroke="url(#bevel)" stroke-width="2"/>
      <ellipse rx="65" ry="39" cy="-5" stroke="{ICE}" stroke-dasharray="1 5" stroke-width="5"/>
      <ellipse rx="57" ry="35" cy="-5" fill="#0b1e26" stroke="{MINT}" stroke-width="2"/>
      <path d="M-53-19v12a53 32 0 0 0 106 0v-12" fill="url(#alloy)" stroke="#487371"/>
      <path d="M-53-13a53 32 0 0 0 106 0" stroke="{MINT}" stroke-width="2"/>
      <ellipse rx="53" ry="33" cy="-19" fill="url(#glass)" stroke="{MINT}" stroke-width="1.6"/>
      <ellipse rx="47" ry="29" cy="-19" stroke="#c2fff3" opacity=".22"/>
      <path d="M-47-26Q-37-46 2-48L32-39Q-23-34-35-2Z" fill="#e5fcff" opacity=".065"/>
      <path d="{GLYPHS[glyph]}" transform="translate(-26 -38) scale(2.15 1.6)"
            stroke="#d5fff5" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>
    </g>"""


def illustration(glyph: str, motion: bool) -> str:
    return f"""<g mask="url(#field)" fill="none" aria-hidden="true">
    <rect x="410" y="2" width="448" height="176" fill="url(#mesh)"/>
    <g stroke="{ICE}" opacity=".35">
      <path d="M462 36 526 4M476 143 425 116M674 154l58 29M753 143l72 36M785 120l77 39"/>
      <ellipse cx="694" cy="88" rx="103" ry="63" stroke-dasharray="2 5"/>
    </g>
    {rail(MAIN, ICE, motion)}
    {rail(BRANCH, GOLD, motion)}
    {pin(512, 133, ICE)}
    {pin(525, 68, GOLD)}
    {pin(800, 61, ICE)}
    {lens(glyph)}
  </g>"""


def render_card(merge: Merge, *, static: bool = False) -> str:
    title = f"{merge.project} · Merged PR #{merge.number}"
    frame = open_svg(860, 180, title, "" if static else MOTION, DEFS)
    return f"""{frame}<desc>{escape(merge.description)}</desc>
  {chassis_rect(860, 180, rx=14)}
  {illustration(merge.glyph, not static)}
  <g transform="translate(30 23)" fill="none" stroke="{MINT}" stroke-width="1.8">
    <circle cx="4" cy="3" r="2.5"/><circle cx="4" cy="15" r="2.5"/>
    <circle cx="16" cy="12" r="2.5"/><path d="M4 5.5v7M4 5C4 10 9 12 13 12"/>
  </g>
  <g font-family="{MONO}" font-size="14">
    <text x="59" y="37" fill="{MINT}" font-weight="650" letter-spacing="1.2">MERGED</text>
    <path d="M133 25v14" stroke="{P("rule_hi")}"/>
    <text x="150" y="37" fill="{P("muted")}">{escape(REPOSITORIES[merge.project])}</text>
  </g>
  <g font-family="{SANS}">
    <text x="29" y="85" font-weight="720" font-size="42" fill="{P("ink")}"
          letter-spacing="-1.6">{escape(merge.project)}<tspan dx="17" font-family="{MONO}"
          font-size="24" font-weight="500" fill="{ICE}" letter-spacing="-.6">#{merge.number}</tspan></text>
    <g font-size="20.5" fill="{P("muted")}">
      <text x="31" y="121">{escape(merge.lines[0])}</text>
      <text x="31" y="147">{escape(merge.lines[1])}</text>
    </g>
  </g>
{close_svg()}"""


def main() -> None:
    output = Path(__file__).resolve().parent.parent / "assets"
    output.mkdir(exist_ok=True)
    static = os.getenv("STATIC") == "1"
    for record in MERGES:
        path = output / f"card-{record.slug}.svg"
        path.write_text(render_card(record, static=static), encoding="utf-8")
    print(f"wrote {len(MERGES)} open source contribution cards to assets/")


if __name__ == "__main__":
    main()
