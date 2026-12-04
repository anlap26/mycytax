# -*- coding: utf-8 -*-
"""Inheritance-tax guide: SEO, no citations, and inbound links."""
import json
import re
import unittest

import build

SLUG = "inheritance-tax"
SLUG_PATH = "/guides/inheritance-tax/"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>')


def ld(html):
    return [json.loads(raw.replace("<\\/", "</")) for raw in LD.findall(html)]


class InheritanceTaxGuideTests(unittest.TestCase):
    def page(self, lang):
        return build.guide_page(lang, SLUG, [])

    def test_guide_exists_in_three_languages_and_is_indexable(self):
        self.assertIn(SLUG, build.GUIDES)
        self.assertEqual(build.GUIDES[SLUG]["missing"], set())
        for lang in build.LANGS:
            html = self.page(lang)
            self.assertIn("index,follow", html)
            self.assertNotIn("noindex", html)

    def test_title_description_and_keyword_first_paragraph(self):
        keyword = {
            "en": "inheritance tax",
            "ru": "налог на наследство",
            "el": "φόρο κληρονομιάς",
        }
        for lang in build.LANGS:
            meta, md = build.load_md(lang, SLUG)
            self.assertLessEqual(len(meta["title"] + " | MyCyTax"), 60, lang)
            self.assertTrue(140 <= len(meta["description"]) <= 160, (lang, len(meta["description"])))
            paragraphs = [
                p for p in md.split("\n\n")
                if p.strip() and not p.startswith(("Last", "Проверено", "Ελέγχθηκε"))
            ]
            self.assertIn(keyword[lang].lower(), paragraphs[0].lower(), lang)
            html = self.page(lang)
            self.assertEqual(html.count("<h1>"), 1)
            self.assertIn(f"<title>{build.e(meta['title'])} | MyCyTax</title>", html)
            self.assertIn('class="answer"', html)
            self.assertIn(build.e(build.GUIDES[SLUG]["text"][lang]["answer"]), html)
            self.assertGreaterEqual(html.count("<h2>"), 6)
            self.assertGreaterEqual(len(re.findall(r"\w+", md, flags=re.UNICODE)), 800)

    def test_json_ld_canonical_and_hreflang(self):
        for lang in build.LANGS:
            html = self.page(lang)
            kinds = [o.get("@type") for o in ld(html)]
            for kind in ("Article", "FAQPage", "BreadcrumbList", "HowTo"):
                self.assertIn(kind, kinds, (lang, kind))
            faq = next(o for o in ld(html) if o.get("@type") == "FAQPage")
            visible = re.findall(r"<summary>(.*?)</summary>", html)
            self.assertEqual([q["name"] for q in faq["mainEntity"]], visible)
            prefix = "" if lang == "en" else "/" + lang
            self.assertIn(f'rel="canonical" href="https://mycytax.com{prefix}{SLUG_PATH}"', html)
            for other, pre in (("en", ""), ("ru", "/ru"), ("el", "/el")):
                self.assertIn(f'hreflang="{other}" href="https://mycytax.com{pre}{SLUG_PATH}"', html)
            self.assertIn('hreflang="x-default"', html)

    def test_no_sources_or_outbound_citations(self):
        for lang in build.LANGS:
            html = self.page(lang)
            self.assertNotIn('class="src"', html)
            article = html.split("<article>", 1)[1].split("</article>", 1)[0]
            for href in re.findall(r'href="(https?://[^"]+)"', article):
                self.assertTrue(
                    "mycytax.com" in href or "t.me/" in href or "cynews24" in href,
                    (lang, href),
                )
            self.assertNotIn("gov.cy/", article)
            self.assertNotIn("PwC", article)
            self.assertNotIn("**", article)

    def test_sitemap_lists_all_three_languages(self):
        xml = build.sitemap()
        for pre in ("", "/ru", "/el"):
            self.assertIn(f"<loc>https://mycytax.com{pre}{SLUG_PATH}</loc>", xml)

    def test_at_least_three_existing_guides_link_to_it(self):
        sources = [s for s in build.GUIDE_ORDER if s != SLUG]
        for lang in build.LANGS:
            prefix = "" if lang == "en" else "/" + lang
            linking = [
                s for s in sources
                if f"({prefix}{SLUG_PATH})" in build.GUIDES[s]["text"][lang]["md"]
            ]
            self.assertGreaterEqual(len(linking), 3, (lang, linking))
            for s in linking:
                self.assertIn(f'href="{prefix}{SLUG_PATH}"', build.guide_page(lang, s, []))

    def test_links_to_calculators_and_hubs_resolve(self):
        for lang in build.LANGS:
            html = self.page(lang)
            prefix = "" if lang == "en" else "/" + lang
            for path in (
                "/calculators/capital-gains/",
                "/calculators/transfer-fees/",
                "/guides/selling-and-taxes/",
                "/guides/title-deeds/",
                "/guides/resident-handbook/tic/",
                "/guides/buying-as-a-foreigner/",
            ):
                self.assertIn(f'href="{prefix}{path}"', html, (lang, path))
            for target in re.findall(r'href="(/[^"#?]*)"', html):
                bare = build.bare_path(target)
                if bare.startswith("/guides/") and bare != "/guides/":
                    self.assertIn(bare[len("/guides/"):].strip("/"), build.GUIDES, target)
                if bare.startswith("/calculators/") and bare != "/calculators/":
                    self.assertIn(bare.split("/")[2], build.CALCS, target)


if __name__ == "__main__":
    unittest.main()
