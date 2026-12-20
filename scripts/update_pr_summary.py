"""Refresh the open source count from the featured PR and archive links.

[INPUT]: README.md lists merged pull requests as GitHub anchors under the user-content-merged-prs anchor.
[OUTPUT]: update_summary rewrites only the archive summary. main saves changed text.
[POS]: The profile workflow runs this before committing its refreshed artwork.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import re
from html.parser import HTMLParser
from pathlib import Path

README = Path(__file__).resolve().parents[1] / "README.md"
PULL = re.compile(
    r"https://github\.com/([a-z0-9][a-z0-9-]*/[a-z0-9_.-]+)/pull/([1-9][0-9]*)/?(?:[?#].*)?",
    re.ASCII | re.IGNORECASE,
)


class PullLinks(HTMLParser):
    """GitHub repository names are case-insensitive. PR numbers are local to a repository."""

    def __init__(self):
        super().__init__()
        self.pulls: set[tuple[str, str]] = set()

    def handle_starttag(self, tag, attrs):
        if tag == "a" and (match := PULL.fullmatch(dict(attrs).get("href") or "")):
            self.pulls.add((match[1].lower(), match[2]))


def update_summary(readme: str) -> str:
    start = readme.index('<a id="user-content-merged-prs">')
    end = readme.index("</details>", start)
    links = PullLinks()
    links.feed(readme[start:end])
    links.close()
    count = len(links.pulls)
    projects = len({repo for repo, _ in links.pulls})
    if not count:
        raise ValueError("No GitHub pull requests found in the open source section")
    label = "pull request" if count == 1 else "pull requests"
    group = "project" if projects == 1 else "projects"
    summary = f"<strong>{count} merged {label}</strong> across {projects} {group}"
    left = readme.index("<summary>", start, end) + len("<summary>")
    right = readme.index("</summary>", left, end)
    return readme[:left] + summary + readme[right:]


def main() -> None:
    original = README.read_bytes().decode("utf-8")
    updated = update_summary(original)
    if original != updated:
        README.write_bytes(updated.encode("utf-8"))


if __name__ == "__main__":
    main()
