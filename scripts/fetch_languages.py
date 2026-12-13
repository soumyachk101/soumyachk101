"""Fetch GitHub Linguist byte counts for the profile's selected projects.

[INPUT]: Reads README repository cards and GitHub language bytes. Contribution cards link to PRs and stay outside the totals.
[OUTPUT]: Writes data/languages.json after every selected repository supplies its counts.
[POS]: Supplies the profile language card's percentages and their source records.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import os
import re
from datetime import UTC, datetime
from pathlib import Path
from tempfile import NamedTemporaryFile

import requests
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "languages.json"
GROUPS = {
    "Rust": ("Rust",),
    "TypeScript": ("TypeScript",),
    "Swift": ("Swift",),
    "Python": ("Python",),
    "Go / C++": ("Go", "C++"),
}


def selected_repositories(readme: str) -> list[str]:
    soup = BeautifulSoup(readme, "html.parser")
    repositories = []
    for card in soup.select('img[src^="./assets/card-"], img[src^="assets/card-"]'):
        link = card.find_parent("a", href=True)
        url = link["href"] if link else ""
        if re.fullmatch(r"https://github\.com/[\w.-]+/[\w.-]+/pull/\d+/?", url):
            continue
        repo = re.fullmatch(r"https://github\.com/([\w.-]+/[\w.-]+)/?", url)
        if not repo:
            raise ValueError(f"Missing GitHub repository for {card['src']}")
        repositories.append(repo[1])
    if not repositories:
        raise ValueError("README has no selected project cards")
    return list(dict.fromkeys(repositories))


def summarize(repositories: dict[str, dict[str, int]]) -> dict:
    if not repositories:
        raise ValueError("No repository records")
    for name, record in repositories.items():
        if not isinstance(record, dict) or any(
            type(count) is not int or count < 0 for count in record.values()
        ):
            raise ValueError(f"Invalid GitHub language counts for {name}")
    groups = {
        group: sum(record.get(lang, 0) for record in repositories.values() for lang in langs)
        for group, langs in GROUPS.items()
    }
    core_bytes = sum(groups.values())
    percentages = dict.fromkeys(GROUPS, 0)
    if core_bytes:
        # Assign the remaining grid cells by fractional share so all 100 cells are accounted for.
        remainders = {}
        for group, count in groups.items():
            percentages[group], remainders[group] = divmod(100 * count, core_bytes)
        remaining = 100 - sum(percentages.values())
        for group in sorted(GROUPS, key=remainders.get, reverse=True)[:remaining]:
            percentages[group] += 1
    return {
        "repositories": repositories,
        "total_bytes": sum(sum(record.values()) for record in repositories.values()),
        "core_bytes": core_bytes,
        "group_bytes": groups,
        "percentages": percentages,
    }


def main() -> None:
    names = selected_repositories((ROOT / "README.md").read_text(encoding="utf-8"))
    records = {}
    with requests.Session() as session:
        session.headers.update({"Accept": "application/vnd.github+json"})
        if token := os.environ.get("GITHUB_TOKEN"):
            session.headers["Authorization"] = f"Bearer {token}"
        for name in names:
            response = session.get(f"https://api.github.com/repos/{name}/languages", timeout=20)
            response.raise_for_status()
            records[name] = response.json()
    snapshot = summarize(records)
    snapshot["fetched"] = datetime.now(UTC).isoformat(timespec="seconds")
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=OUT.parent, delete=False) as f:
        temp = Path(f.name)
        try:
            json.dump(snapshot, f, indent=2)
            f.write("\n")
            f.close()
            temp.replace(OUT)
        finally:
            temp.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
