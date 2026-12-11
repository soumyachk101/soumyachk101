"""Offline contract check for the README SVG embeds."""

from html.parser import HTMLParser
from pathlib import Path
import unittest
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
HOST = "soumya-leetcode.vercel.app"
LC = {"user": ["soumya-chk101"]}
GH = {"gh_user": ["soumyachk101"]}
LIVE = {
    "/visitor.svg": GH,
    "/card.svg": LC,
    "/badges.svg": LC,
    "/streak.svg": LC,
    "/github-heatmap.svg": GH,
    "/github-streak.svg": GH,
    "/info-card.svg": GH,
    "/highlights.svg": LC | GH,
}


class ReadmeImages(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.svg = []
        self.pictures = []
        self.current = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "picture":
            self.current = {}
        elif tag == "img" and ".svg" in attrs.get("src", ""):
            self.svg.append(attrs)
            if self.current is not None:
                self.current["img"] = attrs["src"]
        elif tag == "source" and self.current is not None:
            self.current["source"] = attrs

    def handle_endtag(self, tag):
        if tag == "picture" and self.current and "img" in self.current:
            self.pictures.append(self.current)
            self.current = None


class ProfileSVGWiringTests(unittest.TestCase):
    def setUp(self):
        self.readme = ReadmeImages()
        self.readme.feed((ROOT / "README.md").read_text())

    def test_live_embeds_use_the_expected_account_and_routes(self):
        saw = {}
        for img in self.readme.svg:
            url = urlsplit(img["src"])
            if url.netloc:
                self.assertTrue(img["alt"])
                self.assertEqual((url.scheme, url.netloc), ("https", HOST))
                self.assertNotIn(url.path, saw)
                saw[url.path] = parse_qs(url.query)
        self.assertEqual(saw, LIVE)

    def test_local_cards_have_svg_roots_and_still_targets_exist(self):
        for img in self.readme.svg:
            self.assertTrue(img["alt"].strip())
            url = urlsplit(img["src"])
            if url.netloc:
                continue
            p = (ROOT / url.path).resolve()
            self.assertTrue(p.is_relative_to(ROOT))
            root = ET.parse(p).getroot()
            self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
        for picture in self.readme.pictures:
            source = picture["source"]
            self.assertEqual(source.get("media"), "(prefers-reduced-motion: reduce)")
            url = urlsplit(source["srcset"])
            displayed = urlsplit(picture["img"])
            self.assertEqual(url.path, displayed.path)
            if url.netloc:
                self.assertEqual((url.scheme, url.netloc), ("https", HOST))
                self.assertEqual(parse_qs(url.query), LIVE[url.path] | {"static": ["1"]})
            else:
                self.assertEqual(url.fragment, "still")
                root = ET.parse(ROOT / url.path).getroot()
                self.assertTrue(any(el.get("id") == "still" for el in root.iter()), url.path)


if __name__ == "__main__":
    unittest.main()
