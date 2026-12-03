# -*- coding: utf-8 -*-
"""Tax residency certificate guide, its links, and the central Trezor value."""
import json
import re
import unittest

import build

SLUG = "for-foreigners/tax-residency-certificate"
SLUG_PATH = "/guides/for-foreigners/tax-residency-certificate/"
LD = re.compile(r'<script type="application/ld\+json">(.*?)</script>')


def ld(html):
    return [json.loads(raw.replace("<\\/", "</")) for raw in LD.findall(html)]


class CertificateGuideTests(unittest.TestCase):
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
            "en": "tax residency certificate",
            "ru": "сертификат налогового резидента",
            "el": "πιστοποιητικό φορολογικής κατοικίας",
        }
        for lang in build.LANGS:
            meta, md = build.load_md(lang, SLUG)
            self.assertLessEqual(len(meta["title"] + " | MyCyTax"), 60, lang)
            self.assertTrue(meta["title"].lower().startswith(
                {"en": "cyprus", "ru": "сертификат", "el": "πιστοποιητικό"}[lang]), lang)
            self.assertTrue(140 <= len(meta["description"]) <= 160, (lang, len(meta["description"])))
            paragraphs = [p for p in md.split("\n\n") if p.strip() and not p.startswith(("Last", "Проверено", "Ελέγχθηκε"))]
            self.assertIn(keyword[lang], paragraphs[0].lower(), lang)
            html = self.page(lang)
            self.assertEqual(html.count("<h1>"), 1)
            self.assertIn(f"<title>{build.e(meta['title'])} | MyCyTax</title>", html)
            self.assertIn('class="answer"', html)
            self.assertIn(build.e(build.GUIDES[SLUG]["text"][lang]["answer"]), html)
            self.assertGreaterEqual(html.count("<h2>"), 6)

    def test_json_ld_canonical_and_hreflang(self):
        for lang in build.LANGS:
            html = self.page(lang)
            objs = ld(html)
            kinds = [o.get("@type") for o in objs]
            for kind in ("Article", "FAQPage", "BreadcrumbList", "HowTo"):
                self.assertIn(kind, kinds, (lang, kind))
            faq = next(o for o in objs if o.get("@type") == "FAQPage")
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
                    "mycytax.com" in href or "t.me/" in href or "cynews24" in href
                    or "affil.trezor.io" in href or "TREZOR" in href,
                    (lang, href),
                )
            self.assertNotIn("gov.cy/", article)
            self.assertNotIn("**", article)
            self.assertNotIn("PwC", article)

    def test_sitemap_lists_all_three_languages(self):
        xml = build.sitemap()
        for pre in ("", "/ru", "/el"):
            self.assertIn(f"<loc>https://mycytax.com{pre}{SLUG_PATH}</loc>", xml)

    def test_at_least_three_existing_guides_link_to_it(self):
        sources = [s for s in build.GUIDE_ORDER if s != SLUG]
        for lang in build.LANGS:
            prefix = "" if lang == "en" else "/" + lang
            linking = [s for s in sources if f"({prefix}{SLUG_PATH})" in build.GUIDES[s]["text"][lang]["md"]]
            self.assertGreaterEqual(len(linking), 3, lang)
            for s in linking:
                self.assertIn(f'href="{prefix}{SLUG_PATH}"', build.guide_page(lang, s, []))

    def test_links_to_calculators_and_hubs_resolve(self):
        for lang in build.LANGS:
            html = self.page(lang)
            prefix = "" if lang == "en" else "/" + lang
            for path in ("/calculators/non-dom/", "/calculators/compare-countries/",
                         "/guides/tax-residency/", "/guides/for-foreigners/tax-treaties/",
                         "/guides/resident-handbook/tic/", "/guides/for-foreigners/crypto/"):
                self.assertIn(f'href="{prefix}{path}"', html, (lang, path))
            for target in re.findall(r'href="(/[^"#?]*)"', html):
                bare = build.bare_path(target)
                if bare.startswith("/guides/") and bare != "/guides/":
                    self.assertIn(bare[len("/guides/"):].strip("/"), build.GUIDES, target)
                if bare.startswith("/calculators/") and bare != "/calculators/":
                    self.assertIn(bare.split("/")[2], build.CALCS, target)


class TrezorCentralValueTests(unittest.TestCase):
    PLACEHOLDER = {"trezor": build.TREZOR_PLACEHOLDER}

    def test_placeholder_is_accepted_and_hides_the_slot(self):
        self.assertTrue(build._affiliate_url_ok("#TREZOR_AFFILIATE_URL"))
        html = build.affiliate_offer("trezor", "See Trezor", "note", data=self.PLACEHOLDER)
        self.assertIn("<!-- TREZOR_AFFILIATE_SLOT -->", html)
        self.assertIn('data-affiliate="trezor"', html)
        self.assertIn('href="#TREZOR_AFFILIATE_URL"', html)
        self.assertIn(" hidden>", html)
        self.assertIn('rel="nofollow sponsored noopener"', html)

    def test_real_url_shows_the_slot(self):
        data = build.load_affiliates()
        self.assertTrue(data["trezor"].startswith("https://"))
        html = build.affiliate_offer("trezor", "See Trezor", "note", data=data)
        self.assertNotIn(" hidden", html)

    def test_config_has_one_central_value(self):
        with open(build.AFFILIATES_PATH, encoding="utf8") as handle:
            text = handle.read()
        self.assertEqual(len(re.findall(r"window\.TREZOR_AFFILIATE_URL\s*=", text)), 1)
        self.assertNotIn('"trezor":', text)
        self.assertEqual(build.load_affiliates()["trezor"], build.AFFILIATES["trezor"])

    def test_all_trezor_slots_are_marked_disclosed_and_sponsored(self):
        pages = ["for-foreigners/crypto", "store-savings-and-crypto", SLUG]
        for lang in build.LANGS:
            for slug in pages:
                html = build.guide_page(lang, slug, [])
                self.assertIn("<!-- TREZOR_AFFILIATE_SLOT -->", html, (lang, slug))
                self.assertIn('data-affiliate-slot="trezor"', html, (lang, slug))
                self.assertIn('class="aff-disclosure"', html, (lang, slug))
                for tag in re.findall(r'<a [^>]*data-affiliate="trezor"[^>]*>', html):
                    self.assertRegex(tag, r'rel="[^"]*sponsored[^"]*"')
                    self.assertRegex(tag, r'rel="[^"]*nofollow[^"]*"')

    def test_runtime_script_unhides_only_for_https(self):
        script = build.affiliate_runtime()
        self.assertIn("#TREZOR_AFFILIATE_URL", script)
        self.assertIn("data-affiliate-slot", script)
        self.assertIn('slot.hidden=url.indexOf("https://")!==0', script)
        self.assertIn(".aff-offer[hidden]{display:none}", build.css())


SLUG = SLUG

if __name__ == "__main__":
    unittest.main()
