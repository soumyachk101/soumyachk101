"""Fetch public LeetCode stats for soumya-chk101. No auth needed.

Queries LeetCode's public GraphQL endpoint for solved counts, ranking,
badges, and submissionCalendar (computing streak & active days directly since
userCalendar now requires session auth), writing data/leetcode.json:

    python scripts/fetch_leetcode.py
"""

from datetime import datetime, timezone
import json
import os
import re
import sys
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


def load_previous_calendar() -> dict:
    if os.path.exists(OUT):
        try:
            with open(OUT, encoding="utf-8") as f:
                prev = json.load(f)
            cal = prev.get("calendar") or {}
            if cal:
                return {
                    "max_streak": cal.get("max_streak", 0),
                    "active_days": cal.get("active_days", 0),
                    "active_years": cal.get("active_years", []),
                }
        except Exception:
            pass
    return {"max_streak": 0, "active_days": 0, "active_years": []}


def parse_submission_calendar(raw_cal) -> dict | None:
    if not raw_cal:
        return None
    try:
        mapping = json.loads(raw_cal) if isinstance(raw_cal, str) else raw_cal
        if not isinstance(mapping, dict):
            return None
        active_dates = sorted(
            {
                datetime.fromtimestamp(int(ts), tz=timezone.utc).date()
                for ts, cnt in mapping.items()
                if int(cnt) > 0
            }
        )
        if not active_dates:
            return None
        max_streak = 0
        run = 0
        prev = None
        for d in active_dates:
            run = (run + 1) if (prev is not None and (d - prev).days == 1) else 1
            if run > max_streak:
                max_streak = run
            prev = d
        return {
            "max_streak": max_streak,
            "active_days": len(active_dates),
            "active_years": sorted({d.year for d in active_dates}),
        }
    except Exception as exc:
        print(f"warning: failed to parse submissionCalendar ({exc})")
        return None


def fetch_user_calendar() -> dict | None:
    try:
        payload = post_graphql(CALENDAR_QUERY, {"user": USERNAME}, timeout=15)
        matched = (payload.get("data") or {}).get("matchedUser")
        if matched and matched.get("userCalendar"):
            cal = matched["userCalendar"]
            return {
                "max_streak": cal.get("streak", 0),
                "active_days": cal.get("totalActiveDays", 0),
                "active_years": cal.get("activeYears", []),
            }
    except Exception:
        pass
    return None


def main() -> None:
    payload = post_graphql(CORE_QUERY, {"user": USERNAME}, timeout=30)
    data = payload.get("data", {})
    matched = data.get("matchedUser")
    if not matched:
        sys.exit(f"LeetCode user {USERNAME} not found in response")

    totals = {q["difficulty"]: q["count"] for q in data.get("allQuestionsCount", [])}
    solved = {
        s["difficulty"]: s["count"]
        for s in matched["submitStatsGlobal"]["acSubmissionNum"]
    }
    contest = data.get("userContestRanking") or {}
    badges = matched.get("badges") or []

    prev_cal = load_previous_calendar()
    sub_cal = parse_submission_calendar(matched.get("submissionCalendar"))
    gql_cal = fetch_user_calendar()

    if gql_cal:
        calendar = gql_cal
    elif sub_cal:
        calendar = {
            "max_streak": max(sub_cal["max_streak"], prev_cal.get("max_streak", 0)),
            "active_days": sub_cal["active_days"],
            "active_years": sorted(set(sub_cal["active_years"]) | set(prev_cal.get("active_years", []))),
        }
    else:
        calendar = prev_cal

    for b in badges:
        m = re.search(r"(\d+)\s+Days\s+Badge", b.get("displayName", ""))
        if m and calendar.get("active_days", 0) < int(m.group(1)):
            calendar["active_days"] = int(m.group(1))

    out = {
        "username": USERNAME,
        "ranking": matched["profile"]["ranking"],
        "solved": {
            "All": solved.get("All", 0),
            "Easy": solved.get("Easy", 0),
            "Medium": solved.get("Medium", 0),
            "Hard": solved.get("Hard", 0),
        },
        "totals": {
            "All": totals.get("All", 3400),
            "Easy": totals.get("Easy", 850),
            "Medium": totals.get("Medium", 1750),
            "Hard": totals.get("Hard", 800),
        },
        "contest": {
            "rating": round(contest.get("rating") or 0),
            "top_percent": contest.get("topPercentage"),
            "attended": contest.get("attendedContestsCount") or 0,
            "badge": (contest.get("badge") or {}).get("name") or "",
        },
        "badges": badges,
        "calendar": calendar,
    }
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(
        f"wrote {OUT}: {out['solved']['All']} solved (E:{out['solved']['Easy']} "
        f"M:{out['solved']['Medium']} H:{out['solved']['Hard']}), rank #{out['ranking']:,}, "
        f"streak {out['calendar']['max_streak']}, active {out['calendar']['active_days']}"
    )


if __name__ == "__main__":
    main()
