"""Fetch the public GitHub contribution calendar.

[INPUT]: GitHub's public calendar supplies dated cells and contribution counts.
[OUTPUT]: A complete response replaces data/contributions.json with daily records and their summaries.
[POS]: The profile workflow fetches this snapshot before generating the GitHub artwork.
[PROTOCOL]: Update this header on change, then check AGENTS.md

    python scripts/fetch_contributions.py
"""

import json
import re
from datetime import date, timedelta
from pathlib import Path
from tempfile import TemporaryDirectory

import requests
from bs4 import BeautifulSoup

USERNAME = "soumyachk101"
URL = f"https://github.com/users/{USERNAME}/contributions"
OUT = Path(__file__).resolve().parent.parent / "data" / "contributions.json"


def parse_count(text: str) -> int:
    m = re.match(r"(\d+(?:,\d{3})*|No)\s+contributions?\b", text.strip())
    if not m:
        raise ValueError("GitHub calendar tooltip has no contribution count")
    return 0 if m.group(1) == "No" else int(m.group(1).replace(",", ""))


def contribution_snapshot(html: str) -> dict:
    soup = BeautifulSoup(html, "html.parser")
    cells = soup.select("td.ContributionCalendar-day[data-date]")
    if not cells:
        raise ValueError("GitHub calendar has no dated contribution cells")

    tips = {t["for"]: t.get_text(" ", strip=True) for t in soup.select("tool-tip[for]")}

    days = sorted(
        [
            {
                "date": td["data-date"],
                "level": int(td["data-level"]),
                "count": parse_count(tips[td["id"]]),
            }
            for td in cells
        ],
        key=lambda d: d["date"],
    )

    total = sum(d["count"] for d in days)
    best = max(days, key=lambda d: d["count"])

    longest = run = current = 0
    prev = None
    for d in days:
        day = date.fromisoformat(d["date"])
        if prev is not None and day - prev != timedelta(days=1):
            raise ValueError("GitHub calendar has missing or duplicate dates")
        if not 0 <= d["level"] <= 4:
            raise ValueError("GitHub calendar has an invalid contribution level")
        # The last calendar day can still receive its first contribution.
        current = run + 1 if d["count"] else run
        run = current if d["count"] else 0
        longest = max(longest, run)
        prev = day

    return {
        "username": USERNAME,
        "fetched": days[-1]["date"],
        "total": total,
        "best_day": best,
        "longest_streak": longest,
        "current_streak": current,
        "days": days,
    }


def main() -> None:
    resp = requests.get(URL, headers={"User-Agent": "profile-art-refresh/1.0"}, timeout=30)
    resp.raise_for_status()
    snapshot = contribution_snapshot(resp.text)
    with TemporaryDirectory(dir=OUT.parent) as directory:
        temporary = Path(directory) / OUT.name
        temporary.write_text(json.dumps(snapshot, indent=1), encoding="utf-8")
        temporary.replace(OUT)
    print(f"wrote {OUT}: {snapshot['total']} contributions through {snapshot['fetched']}")


if __name__ == "__main__":
    main()
