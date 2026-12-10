"""Collect the profile's public LeetCode snapshot.

[INPUT]: LeetCode GraphQL supplies account statistics, badges and calendar records.
[OUTPUT]: build_snapshot normalizes the responses. main replaces data/leetcode.json.
[POS]: The profile workflow fetches this snapshot before generating the profile cards.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

from datetime import datetime, timezone
import json
import math
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
import urllib.request

try:
    import requests
except ImportError:
    requests = None

USERNAME = "soumya-chk101"
OUT = "data/leetcode.json"

CORE_QUERY = """
query ($user: String!) {
  allQuestionsCount { difficulty count }
  matchedUser(username: $user) {
    username
    profile { ranking }
    submitStatsGlobal { acSubmissionNum { difficulty count } }
    badges { name displayName icon creationDate }
    submissionCalendar
  }
  userContestRanking(username: $user) {
    rating
    topPercentage
    attendedContestsCount
    badge { name }
  }
}
"""

CALENDAR_QUERY = """
query ($user: String!) {
  matchedUser(username: $user) {
    userCalendar { streak totalActiveDays activeYears }
  }
}
"""

HEADERS = {
    "Content-Type": "application/json",
    "Referer": "https://leetcode.com",
    "User-Agent": "profile-art-refresh/1.0",
}


def post_graphql(query: str, variables: dict, timeout: int = 20) -> dict:
    payload = {"query": query, "variables": variables}
    if requests is not None:
        resp = requests.post(
            "https://leetcode.com/graphql",
            json=payload,
            headers=HEADERS,
            timeout=timeout,
        )
        resp.raise_for_status()
        return resp.json()
    req = urllib.request.Request(
        "https://leetcode.com/graphql",
        data=json.dumps(payload).encode("utf-8"),
        headers=HEADERS,
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def count(value: object) -> int:
    if type(value) is not int or value < 0:
        raise ValueError("Expected a nonnegative LeetCode count")
    return value


def difficulty_counts(rows: list) -> dict:
    levels = ("Easy", "Medium", "Hard")
    counts = {}
    for row in rows:
        level = row["difficulty"]
        if level in levels:
            if level in counts:
                raise ValueError(f"Duplicate {level} count")
            counts[level] = count(row["count"])
    if counts.keys() != set(levels):
        raise ValueError("Incomplete LeetCode difficulty counts")
    return {"All": sum(counts.values()), **counts}


def parse_submission_calendar(raw_calendar) -> dict:
    records = json.loads(raw_calendar) if isinstance(raw_calendar, str) else raw_calendar
    if not isinstance(records, dict):
        raise ValueError("LeetCode submission calendar unavailable")
    active = set()
    for timestamp, submissions in records.items():
        if not isinstance(timestamp, str) or not timestamp.isascii() or not timestamp.isdecimal():
            raise ValueError("Invalid LeetCode calendar timestamp")
        day = datetime.fromtimestamp(int(timestamp), tz=timezone.utc).date()
        if count(submissions) > 0:
            active.add(day)
    previous = None
    longest = run = 0
    for day in sorted(active):
        run = run + 1 if previous and (day - previous).days == 1 else 1
        longest = max(run, longest)
        previous = day
    return {
        "max_streak": longest,
        "active_days": len(active),
        "active_years": sorted({day.year for day in active}),
    }


def user_calendar(payload: dict | None) -> dict | None:
    if not payload or payload.get("errors"):
        return None
    try:
        record = payload["data"]["matchedUser"]["userCalendar"]
        streak = count(record["streak"])
        days = count(record["totalActiveDays"])
        years = record["activeYears"]
        if streak > days or not isinstance(years, list):
            return None
        return {"max_streak": streak, "active_days": days,
                "active_years": sorted({count(year) for year in years})}
    except (KeyError, TypeError, ValueError):
        return None


def contest_stats(record: dict | None) -> dict:
    if record is None:
        return {"rating": None, "top_percent": None, "attended": None, "badge": ""}
    rating, percent = record["rating"], record["topPercentage"]
    for value in (rating, percent):
        if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
            raise ValueError("Invalid LeetCode contest score")
    attended = record["attendedContestsCount"]
    badge = record["badge"]
    return {
        "rating": round(rating) if rating is not None else None,
        "top_percent": percent,
        "attended": count(attended) if attended is not None else None,
        "badge": badge["name"] if badge else "",
    }


def build_snapshot(payload: dict, calendar_payload: dict | None, fetched: str) -> dict:
    calendar = user_calendar(calendar_payload)
    errors = payload.get("errors") or []
    if errors and (calendar is None or any(
        error.get("path") != ["matchedUser", "submissionCalendar"] for error in errors
    )):
        raise ValueError("Incomplete LeetCode GraphQL response")
    data = payload["data"]
    matched = data["matchedUser"]
    if not matched or matched["username"].casefold() != USERNAME.casefold():
        raise ValueError(f"LeetCode account {USERNAME} unavailable")
    if calendar is None:
        calendar = parse_submission_calendar(matched.get("submissionCalendar"))
    badges = matched["badges"]
    if not isinstance(badges, list) or any(
        not isinstance(badge, dict) or not (badge.get("displayName") or badge.get("name"))
        for badge in badges
    ):
        raise ValueError("Incomplete LeetCode badges")
    return {
        "username": matched["username"],
        "fetched": fetched,
        "ranking": count(matched["profile"]["ranking"]),
        "solved": difficulty_counts(matched["submitStatsGlobal"]["acSubmissionNum"]),
        "totals": difficulty_counts(data["allQuestionsCount"]),
        "contest": contest_stats(data["userContestRanking"]),
        "badges": badges,
        "calendar": calendar,
    }


def main() -> None:
    payload = post_graphql(CORE_QUERY, {"user": USERNAME}, timeout=30)
    try:
        calendar_payload = post_graphql(CALENDAR_QUERY, {"user": USERNAME}, timeout=15)
    except (OSError, ValueError):
        calendar_payload = None
    snapshot = build_snapshot(payload, calendar_payload, datetime.now(timezone.utc).isoformat())
    output = Path(OUT)
    stream = NamedTemporaryFile("w", dir=output.parent, encoding="utf-8", delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            json.dump(snapshot, stream, indent=1)
        os.replace(temporary, output)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"Wrote {output}: {snapshot['solved']['All']} solved, rank #{snapshot['ranking']:,}")


if __name__ == "__main__":
    main()
