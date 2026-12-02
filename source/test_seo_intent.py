# -*- coding: utf-8 -*-
"""Query titles, one H1, direct answers, and JSON-LD that parses."""
import json
import re
import unittest

import build
import seo_blocks


def blocks(html):
    out = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html):
        out.append(json.loads(raw.replace("<\\/", "</")))
    return out


class IntentTests(unittest.TestCase):
    def test_every_calculator_has_one_h1_answer_and_valid_faq(self):
        for lang in build.LANGS:
            for slug in build.CALC_ORDER:
                html = build.calc_page(lang, slug)
                self.assertEqual(html.count("<h1>"), 1, slug)
                self.assertIn('class="answer"', html)
                self.assertIn(seo_blocks.HEADINGS[lang]["answer"], html)
                self.assertIn(seo_blocks.HEADINGS[lang]["example"], html)
                title = seo_blocks.CALC_BLOCKS[slug][lang]["title"]
                self.assertIn(f"<title>{build.e(title)} | MyCyTax</title>", html)
                self.assertIn(f'rel="canonical" href="https://mycytax.com{build.loc(lang, "/calculators/"+slug+"/")}"', html)
                faq = next(obj for obj in blocks(html) if obj.get("@type") == "FAQPage")
                visible = re.findall(r"<summary>(.*?)</summary>", html)
                self.assertEqual([q["name"] for q in faq["mainEntity"]], visible)
                kinds = []
                for obj in blocks(html):
                    kind = obj.get("@type")
                    kinds.extend(kind if isinstance(kind, list) else [kind])
                self.assertIn("WebApplication", kinds)
                self.assertIn("SoftwareApplication", kinds)
                self.assertIn("BreadcrumbList", kinds)
                self.assertIn('class="crumbs"', html)
                self.assertNotIn("?", html.split('rel="canonical"')[1].split(">", 1)[0])

    def test_crypto_guide_keeps_one_h1_and_points_at_a_calculator(self):
        html = build.guide_page("en", "taxes-overview", [])
        self.assertEqual(html.count("<h1>"), 1)
        self.assertIn('class="answer"', html)
        self.assertIn("/calculators/transfer-fees/", html)
        self.assertIn('hreflang="ru"', html)

    def test_trezor_slot_is_marked_and_disclosed(self):
        html = build.guide_page("en", "for-foreigners/crypto", [])
        self.assertIn("<!-- TREZOR_AFFILIATE_SLOT -->", html)
        self.assertIn("Trezor Safe 7", html)
        self.assertIn('class="aff-disclosure"', html)
        savings = build.guide_page("ru", "store-savings-and-crypto", [])
        self.assertIn("<!-- TREZOR_AFFILIATE_SLOT -->", savings)


if __name__ == "__main__":
    unittest.main()
