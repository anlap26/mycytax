# -*- coding: utf-8 -*-
"""Net pay by gross amount: same maths as calc.js, 3 languages, sitemap, keywords."""
import re
import unittest

import build


class SalaryPageTests(unittest.TestCase):
    def test_matches_the_worked_example_of_the_calculator(self):
        c = build.salary_calc(3000, 12)
        self.assertAlmostEqual(c["net"], 29902.40, places=2)
        self.assertAlmostEqual(c["tax"], 1975.60, places=2)

    def test_two_thousand_pays_no_income_tax(self):
        self.assertEqual(build.salary_calc(2000, 12)["tax"], 0)

    def test_pages_have_text_keywords_hreflang_and_sitemap_entry(self):
        sm = build.sitemap()
        for lang in build.LANGS:
            for amount in build.SALARY_AMOUNTS:
                html = build.salary_amount_page(lang, amount)
                main = re.search(r"<main.*?</main>", html, re.S).group(0)
                self.assertGreater(len(re.sub(r"<[^>]+>", " ", main).split()), 500, (lang, amount))
                self.assertIn('name="keywords"', html)
                self.assertIn('"@type": "FAQPage"', html)
                self.assertIn('hreflang="x-default"', html)
                url = build.absu(build.loc(lang, f"/calculators/net-salary/{amount}/")) + "</loc>"
                if build.INDEX_SALARY_AMOUNT_PAGES:
                    self.assertIn(url, sm)
                else:
                    self.assertNotIn(url, sm)
                    self.assertIn('content="noindex,follow"', html)


if __name__ == "__main__":
    unittest.main()
