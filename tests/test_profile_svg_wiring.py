"""Check the artwork before the hourly job commits a refresh.

[INPUT]: README.md, standalone SVGs and the set of public card URLs.
[OUTPUT]: Offline checks for GitHub section targets, hosted pictures, local fallback SVGs, mobile and still sources, classic links and embedded artwork.
[POS]: The profile workflow runs this suite after generation. The tests never request live data.
[PROTOCOL]: Update this header on change, then check AGENTS.md
"""

import base64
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
CLASSIC = {
    "/card.svg": LC,
    "/badges.svg": LC,
    "/streak.svg": LC,
    "/github-heatmap.svg": GH,
    "/github-streak.svg": GH,
    "/info-card.svg": GH,
    "/highlights.svg": LC | GH,
}
MOBILE = "(max-width: 600px)"
REDUCED = "(prefers-reduced-motion: reduce)"
PROJECTS = {
    f"assets/card-{slug}.svg": f"./assets/mobile-{slug}.svg"
    for slug in ("ensembyte", "veylqorix", "vercode", "credow", "drishtinet")
}
PANELS = {"info-card.svg", "hackathons-card.svg", "highlights-card.svg", "footer-card.svg"}
HOSTED = {
    "hero-sc.svg", "languages-card.svg", "contrib-heatmap.svg", "streak-card.svg",
    "leetcode-card.svg", "leetcode-badges.svg", "leetcode-streak.svg",
}
SVG = "{http://www.w3.org/2000/svg}"


class ReadmeImages(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.svg = []
        self.links = []
        self.fragments = []
        self.targets = []
        self.collapsed = False
        self.sources = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a" and "id" in attrs:
            self.targets.append(attrs["id"])
        if tag == "a" and attrs.get("href", "").startswith("#"):
            self.fragments.append(attrs["href"][1:])
        if tag == "details":
            self.collapsed = "open" not in attrs
        elif tag == "a" and ".svg" in attrs.get("href", ""):
            self.links.append((urlsplit(attrs["href"]), self.collapsed))
        elif tag == "source":
            self.sources.append((attrs.get("media"), attrs.get("srcset")))
        elif tag == "img" and ".svg" in attrs.get("src", ""):
            self.svg.append((attrs, self.sources.copy(), self.collapsed))

    def handle_endtag(self, tag):
        if tag == "picture":
            self.sources = []
        elif tag == "details":
            self.collapsed = False


class ProfileSVGWiringTests(unittest.TestCase):
    def setUp(self):
        self.readme = ReadmeImages()
        self.readme.feed((ROOT / "README.md").read_text(encoding="utf-8"))

    def test_navigation_matches_github_section_ids(self):
        self.assertIn("user-content-languages", self.readme.fragments)
        for target in self.readme.fragments:
            with self.subTest(target=target):
                self.assertTrue(target.startswith("user-content-"))
                self.assertEqual(self.readme.targets.count(target), 1)

    def test_classic_routes_open_separately_for_the_expected_accounts(self):
        saw = {}
        for url, collapsed in self.readme.links:
            if url.netloc:
                self.assertTrue(collapsed, url.path)
                self.assertEqual((url.scheme, url.netloc), ("https", HOST))
                self.assertNotIn(url.path, saw)
                saw[url.path] = parse_qs(url.query)
        self.assertEqual(saw, CLASSIC)

    def local_svg(self, src):
        url = urlsplit(src)
        self.assertFalse(url.netloc or url.scheme, src)
        path = (ROOT / url.path).resolve()
        self.assertTrue(path.is_relative_to(ROOT))
        root = ET.parse(path).getroot()
        self.assertEqual(root.tag, SVG + "svg")
        return path.relative_to(ROOT).as_posix(), root

    def test_hosted_pictures_and_local_fallbacks(self):
        seen = set()
        for img, sources, collapsed in self.readme.svg:
            src = img["src"]
            if not urlsplit(src).netloc:
                continue
            with self.subTest(src=src):
                filename = urlsplit(src).path.rsplit("/", 1)[-1]
                self.assertIn(filename, HOSTED)
                self.assertNotIn(filename, seen)
                self.assertFalse(collapsed)
                self.assertEqual(src, f"https://{HOST}/portfolio/{filename}")
                expected = []
                if filename == "languages-card.svg":
                    mobile = f"https://{HOST}/portfolio/languages-mobile.svg"
                    expected = [(f"{MOBILE} and {REDUCED}", mobile + "?static=1"), (MOBILE, mobile)]
                    _, mobile_root = self.local_svg("languages-mobile.svg")
                    self.assertEqual(mobile_root.get("width"), "470")
                    self.assertEqual(mobile_root.get("id"), "still")
                self.assertEqual(sources, [*expected, (REDUCED, src + "?static=1")])
                self.assertTrue(img["alt"].strip())
                self.assertEqual(img["width"], "860")
                _, fallback = self.local_svg(filename)
                self.assertEqual(fallback.get("width"), "860")
                self.assertEqual(fallback.get("id"), "still")
                seen.add(filename)
        self.assertEqual(seen, HOSTED)

    def test_local_artwork_in_both_motion_modes(self):
        visible = set()
        for img, sources, collapsed in self.readme.svg:
            if urlsplit(img["src"]).netloc:
                continue
            with self.subTest(src=img["src"]):
                self.assertTrue(img["alt"].strip())
                filename, root = self.local_svg(img["src"])
                self.assertNotIn(filename, HOSTED)
                if not collapsed:
                    visible.add(filename)
                expected = []
                if filename in PROJECTS:
                    self.assertEqual(img["width"], "860")
                    self.assertEqual(root.get("width"), "860")
                    mobile = PROJECTS[filename]
                    _, mobile_root = self.local_svg(mobile)
                    self.assertEqual(mobile_root.get("width"), "470")
                    self.assertEqual(mobile_root.get("id"), "still")
                    # The browser selects the first matching source.
                    expected.append((f"{MOBILE} and {REDUCED}", mobile + "#still"))
                    expected.append((MOBILE, mobile))
                if sources or expected or filename in PANELS or root.get("id") == "still":
                    self.assertEqual(root.get("id"), "still")
                    expected.append((REDUCED, img["src"] + "#still"))
                self.assertEqual(sources, expected)
        missing = PANELS.union(PROJECTS) - visible
        self.assertFalse(missing, missing)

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
                            mime, payload = href.split(",", 1)
                            self.assertEqual(node.tag, SVG + "image")
                            self.assertIn(mime, {"data:image/png;base64", "data:image/jpeg;base64", "data:image/webp;base64"})
                            data = base64.b64decode(payload, validate=True)
                            if mime == "data:image/webp;base64":
                                self.assertEqual(data[:4], b"RIFF")
                                self.assertEqual(data[8:12], b"WEBP")
                            elif mime == "data:image/jpeg;base64":
                                self.assertTrue(data.startswith(b"\xff\xd8\xff"))
                                self.assertTrue(data.endswith(b"\xff\xd9"))
                            else:
                                self.assertTrue(data.startswith(b"\x89PNG\r\n\x1a\n"))
                    self.assertFalse(refs - set(ids), refs - set(ids))
                    if "@keyframes" in markup:
                        self.assertEqual(root.get("id"), "still")
                        self.assertIn("prefers-reduced-motion", markup)
                        self.assertIn(":target", markup)
                        self.assertNotIn("infinite", markup)


if __name__ == "__main__":
    unittest.main()
