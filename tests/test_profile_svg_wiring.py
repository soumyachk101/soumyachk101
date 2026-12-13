"""Check the artwork before the hourly job commits a refresh.

[INPUT]: README.md, language snapshot dates, standalone SVGs and the set of public card URLs.
[OUTPUT]: Offline contract tests for default images, separate live links and SVG paint references.
[POS]: The profile workflow runs this suite after generation. The tests never request live data.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import json
import re
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HOST = "soumya-leetcode.vercel.app"
LC = {"user": ["soumya-chk101"]}
GH = {"gh_user": ["soumyachk101"]}
LIVE = {
    "/card.svg": LC,
    "/badges.svg": LC,
    "/streak.svg": LC,
    "/github-heatmap.svg": GH,
    "/github-streak.svg": GH,
    "/info-card.svg": GH,
    "/highlights.svg": LC | GH,
}
PANELS = {
    "hero-sc.svg", "info-card.svg", "hackathons-card.svg", "highlights-card.svg",
    "languages-card.svg", "footer-card.svg", "contrib-heatmap.svg", "streak-card.svg",
    "leetcode-card.svg", "leetcode-badges.svg", "leetcode-streak.svg",
}
SVG = "{http://www.w3.org/2000/svg}"


class ReadmeImages(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.svg = []
        self.links = []
        self.pinned = set()
        self.collapsed = False
        self.variant = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and attrs.get("data-language-snapshot"):
            self.pinned.add(attrs["data-language-snapshot"])
        if tag == "details":
            self.collapsed = "open" not in attrs
        elif tag == "a" and ".svg" in attrs.get("href", ""):
            self.links.append((urlsplit(attrs["href"]), self.collapsed))
        elif tag == "source":
            self.variant = attrs
        elif tag == "img" and ".svg" in attrs.get("src", ""):
            self.svg.append((attrs, self.variant, self.collapsed))

    def handle_endtag(self, tag):
        if tag == "picture":
            self.variant = None
        elif tag == "details":
            self.collapsed = False


class ProfileSVGWiringTests(unittest.TestCase):
    def setUp(self):
        self.readme = ReadmeImages()
        self.readme.feed((ROOT / "README.md").read_text(encoding="utf-8"))

    def test_live_routes_open_separately_for_the_expected_accounts(self):
        saw = {}
        for url, collapsed in self.readme.links:
            if url.netloc:
                self.assertTrue(collapsed, url.path)
                self.assertEqual((url.scheme, url.netloc), ("https", HOST))
                self.assertNotIn(url.path, saw)
                saw[url.path] = parse_qs(url.query)
        self.assertEqual(saw, LIVE)

    def test_default_artwork_is_local_in_both_motion_modes(self):
        visible = set()
        for img, source, collapsed in self.readme.svg:
            self.assertTrue(img["alt"].strip())
            url = urlsplit(img["src"])
            self.assertFalse(url.netloc or url.scheme, img["src"])
            path = (ROOT / url.path).resolve()
            self.assertTrue(path.is_relative_to(ROOT))
            root = ET.parse(path).getroot()
            self.assertEqual(root.tag, SVG + "svg")
            if not collapsed:
                visible.add(path.relative_to(ROOT).as_posix())
            if root.get("id") == "still" or source:
                self.assertEqual(root.get("id"), "still")
                self.assertIsNotNone(source, img["src"])
                self.assertEqual(source["media"], "(prefers-reduced-motion: reduce)")
                self.assertEqual(source["srcset"], img["src"] + "#still")
        self.assertFalse(PANELS - visible, PANELS - visible)

    def test_demo_snapshots_keep_their_source_and_date_on_the_card(self):
        data = json.loads((ROOT / "data/languages.json").read_text())
        pinned = data.get("pinned", {})
        self.assertEqual(self.readme.pinned, set(pinned))
        art = (ROOT / "languages-card.svg").read_text()
        for repo, date in pinned.items():
            self.assertIn(repo, data["repositories"])
            self.assertIn(f"{repo.split('/')[-1]} snapshot {date}", art)

    def test_all_artwork_is_self_contained(self):
        for folder in (ROOT, ROOT / "assets", ROOT / "badges"):
            for file in folder.glob("*.svg"):
                with self.subTest(file=file.name):
                    markup = file.read_text(encoding="utf-8")
                    root = ET.fromstring(markup)
                    self.assertEqual(root.tag, SVG + "svg")
                    self.assertTrue(root.findtext(SVG + "title"))
                    self.assertEqual(root.get("viewBox"), f'0 0 {root.get("width")} {root.get("height")}')
                    ids = [node.attrib["id"] for node in root.iter() if "id" in node.attrib]
                    self.assertEqual(len(ids), len(set(ids)))
                    refs = set(re.findall(r"url\(#([^)]+)\)", markup))
                    for node in root.iter():
                        href = node.get("href")
                        if href and href.startswith("#"):
                            refs.add(href[1:])
                        elif href:
                            self.assertTrue(href.startswith("data:image/png;base64,"))
                    self.assertFalse(refs - set(ids), refs - set(ids))
                    if "@keyframes" in markup:
                        self.assertEqual(root.get("id"), "still")
                        self.assertIn("prefers-reduced-motion", markup)
                        self.assertIn(":target", markup)
                        self.assertNotIn("infinite", markup)


if __name__ == "__main__":
    unittest.main()
