"""Check public calendar parsing before the hourly snapshot is replaced.

[INPUT]: Offline HTML fixtures with a headline and independently dated contribution cells.
[OUTPUT]: Regression tests for profile totals, daily metrics and invalid records.
[POS]: Exercises scripts.fetch_contributions and scripts.render_heatmap_svg without network requests or file writes.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import sys
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

from scripts.fetch_contributions import contribution_snapshot

CALENDAR = """
<h2 id="js-contribution-activity-description">
  1,234
  contributions in the last year
</h2>
<table><tr>
  <td class="ContributionCalendar-day" id="a" data-date="2026-12-19" data-level="2"></td>
  <td class="ContributionCalendar-day" id="b" data-date="2026-12-20" data-level="0"></td>
</tr></table>
<tool-tip for="a">8 contributions on December 19th.</tool-tip>
<tool-tip for="b">No contributions on December 20th.</tool-tip>
"""


class GitHubTotalTests(unittest.TestCase):
    def test_headline_and_daily_statistics_have_independent_sources(self):
        data = contribution_snapshot(CALENDAR)
        self.assertEqual(data["total"], 1234)
        self.assertEqual([day["count"] for day in data["days"]], [8, 0])
        self.assertEqual(data["best_day"], data["days"][0])
        self.assertEqual((data["current_streak"], data["longest_streak"]), (1, 1))

    def test_heatmap_separates_the_yearly_total_from_the_daily_mean(self):
        scripts = Path(__file__).resolve().parents[1] / "scripts"
        with patch.object(sys, "path", [str(scripts), *sys.path]):
            from render_heatmap_svg import build_svg

        data = contribution_snapshot(CALENDAR)
        for static in (True, False):
            root = ET.fromstring(build_svg(data, static=static))
            labels = [item.text for item in root.findall(".//{*}text")]
            self.assertEqual(labels[labels.index("GitHub total") - 1], "1,234")
            self.assertEqual(labels[labels.index("Daily mean") - 1], "4.0")
            description = root.findtext("{*}desc")
            self.assertIn("1,234 contributions in the last year", description)
            self.assertIn("calendar shows 8 contributions", description)

    def test_missing_or_malformed_header_cannot_replace_a_good_snapshot(self):
        for html in (CALENDAR[CALENDAR.index("<table>"):], CALENDAR.replace("1,234", "invalid")):
            with self.assertRaises(ValueError):
                contribution_snapshot(html)

    def test_bad_daily_records_are_still_rejected(self):
        with self.assertRaises(ValueError):
            contribution_snapshot(CALENDAR.replace("2026-12-19", "2026-12-17"))
