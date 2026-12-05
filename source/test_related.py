# -*- coding: utf-8 -*-
"""End-of-page related block on guides and calculators."""
import re
import unittest

import build

LANGS = ("en", "ru", "el")
HEADING = build.RELATED_H


class RelatedPagesTests(unittest.TestCase):
    def _block(self, html):
        m = re.search(r"<!-- related:start -->(.*?)<!-- related:end -->", html, re.S)
        self.assertIsNotNone(m)
        return m.group(1)

    def test_guide_has_four_to_six_same_language_links(self):
        slug = next(iter(build.GUIDES))
        for lang in LANGS:
            if lang in (build.GUIDES[slug].get("missing") or ()):
                continue
            html = build.guide_page(lang, slug, [])
            block = self._block(html)
            self.assertIn(HEADING[lang], block)
            hrefs = re.findall(r'<li><a href="([^"]+)"', block)
            self.assertTrue(4 <= len(hrefs) <= 6, (lang, slug, hrefs))
            self_path = build.href(build.loc(lang, f"/guides/{slug}/"))
            self.assertNotIn(self_path, hrefs)
            prefix = build.href(build.loc(lang, "/"))
            for h in hrefs:
                self.assertTrue(h.startswith(prefix) or h.startswith("/"), h)

    def test_calculator_includes_guides(self):
        slug = next(iter(build.CALCS))
        html = build.calc_page("en", slug)
        block = self._block(html)
        hrefs = re.findall(r'<li><a href="([^"]+)"', block)
        self.assertTrue(4 <= len(hrefs) <= 6, hrefs)
        self.assertTrue(any("/guides/" in h for h in hrefs))
        self.assertNotIn("/calculators/%s/" % slug, " ".join(hrefs))
        self.assertIn('"@type": "ItemList"', html)
