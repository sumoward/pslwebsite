import re
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from urllib.parse import unquote, urlsplit

from scripts.build import build


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.links = []
        self.tags = []
        self.targets = set()
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.tags.append(tag)
        for name, value in attrs:
            if value and name in {"href", "src", "background", "action"}:
                self.links.append(value)
            elif value and name in {"id", "name"}:
                self.targets.add(value)


class BuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.output = Path(temp.name) / "site"
        build(cls.output)

    def test_publish_only_web_assets(self):
        for excluded in (
            "contact.php", "stats", "Principal2008", "sitemap.xml",
            "sitemap_gen_1.5.tar.gz", "images/side-menu-challenges.html",
        ):
            with self.subTest(excluded=excluded):
                self.assertFalse((self.output / excluded).exists())
        with self.assertRaises(FileExistsError):
            build(self.output)

    def test_legacy_entry_paths_show_modern_pages(self):
        for old, new in (("index.htm", "index.html"), ("downloadzone.htm", "downloads.htm")):
            with self.subTest(old=old):
                self.assertEqual((self.output / old).read_bytes(), (self.output / new).read_bytes())

        for name in ("index.html", "downloads.htm"):
            with self.subTest(name=name):
                page = Page((self.output / name).read_text(encoding="utf-8"))
                self.assertEqual(page.tags.count("h1"), 1)
                self.assertNotIn("script", page.tags)
                self.assertNotIn("form", page.tags)
                self.assertIn("main", page.targets)
        downloads = Page((self.output / "downloads.htm").read_text(encoding="utf-8"))
        pdfs = [link for link in downloads.links if link.lower().endswith(".pdf")]
        self.assertEqual(len(pdfs), 4)
        for pdf in pdfs:
            self.assertTrue((self.output / unquote(pdf)).read_bytes().startswith(b"%PDF-"))

    def test_local_references_in_published_pages_resolve(self):
        for path in (*self.output.glob("*.htm"), self.output / "index.html"):
            source = path.read_bytes().decode("latin-1")
            page = Page(source)
            actions = re.findall(r"location='([\w-]+\.htm)'", source)
            for link in (*page.links, *actions):
                url = urlsplit(link)
                if url.scheme or url.netloc or not url.path:
                    continue
                with self.subTest(page=path.name, link=link):
                    self.assertTrue((self.output / unquote(url.path).lstrip("/")).is_file())

    def test_legacy_pages_have_no_retired_analytics(self):
        for path in self.output.glob("*.htm"):
            with self.subTest(page=path.name):
                source = path.read_bytes()
                self.assertFalse(b"google-analytics.com" in source or b"_gat." in source)

    def test_interfacing_menu_uses_the_interfacing_page(self):
        page = (self.output / "technologies.htm").read_bytes()
        self.assertIn(b'"Interfacing&nbsp;Tools","location=\'interfacingtools.htm\'"', page)

    def test_top_five_sidebar_links_to_the_overview_section(self):
        overview = Page((self.output / "yourchallenges.htm").read_text(encoding="latin-1"))
        self.assertIn("top-five", overview.targets)
        for name in ("accuracylevels.htm", "yourchallenges.htm"):
            with self.subTest(page=name):
                source = (self.output / name).read_bytes()
                self.assertRegex(
                    source,
                    rb'href="yourchallenges\.htm#top-five"[^>]+side-menu-challenges1_02\.gif',
                )
