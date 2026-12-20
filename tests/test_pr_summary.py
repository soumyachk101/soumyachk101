"""Check the profile PR summary without requesting GitHub data.

[INPUT]: README fixtures start the linked cards and archive at user-content-merged-prs.
[OUTPUT]: Offline checks for distinct PR and repository totals and exact README preservation.
[POS]: The profile workflow runs these on pull requests even when the displayed count is stale.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import unittest
from pathlib import Path

from scripts.update_pr_summary import update_summary

ROOT = Path(__file__).resolve().parents[1]


def fixture(archive):
    return f"""<a href="https://github.com/example/unrelated/pull/17">outside</a>
<div><a id="user-content-merged-prs"></a></div>
<p><a href="https://github.com/example/repo/pull/9"><picture><img src="pr.svg"></picture></a></p>
<details>
  <summary>stale count</summary>
  {archive}
</details>
<details><summary>Certificates</summary></details>
"""


class PullSummaryTests(unittest.TestCase):
    def test_unique_pairs_include_the_featured_card(self):
        source = fixture("""
          <a href="https://github.com/Example/Repo/pull/9/?a=1#discussion">duplicate</a>
          <a href="https://github.com/example/repo/pull/10">same repo</a>
          <a href="https://github.com/other/repo/pull/9">same number</a>
        """)
        expected = source.replace("stale count", "<strong>3 merged pull requests</strong> across 2 projects")
        self.assertEqual(update_summary(source), expected)
        self.assertEqual(update_summary(expected), expected)

    def test_ignore_malformed_and_unrelated_links(self):
        source = fixture("""
          <a href="https://github.com.evil.org/a/b/pull/1">wrong host</a>
          <a href="https://github.com/a/b/issues/2">issue</a>
          <a href="https://github.com/a/b/pull/3x">not a number</a>
          <a href="https://github.com/a/b/pull/0">zero</a>
          <a href>empty link</a>
          <!-- <a href="https://github.com/a/b/pull/4">removed</a> -->
        """)
        self.assertIn("<strong>1 merged pull request</strong> across 1 project", update_summary(source))

    def test_preserve_prior_count_when_no_pull_links_are_readable(self):
        with self.assertRaises(ValueError):
            update_summary(fixture("").replace("/pull/9", "/issues/9"))

    def test_current_readme_can_refresh_without_manual_count_edits(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        refreshed = update_summary(readme)
        self.assertEqual(update_summary(refreshed), refreshed)
