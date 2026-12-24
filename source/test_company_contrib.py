# -*- coding: utf-8 -*-
"""Company versus self-employed contributions at the official 2026 rates."""
import unittest
from decimal import Decimal

import build
import company_contrib as cc


class CompanyContribTests(unittest.TestCase):
    def test_category_minima_match_the_2026_sis_table(self):
        self.assertEqual(cc.CAT_WEEKLY["16"], Decimal("485.67"))
        self.assertEqual(cc.CAT_WEEKLY["3"], Decimal("982.38"))
        self.assertEqual(cc.CAT_WEEKLY["6"], Decimal("331.14"))
        self.assertEqual(cc.WEEKLY_CAP, Decimal("1325"))

    def test_two_example_incomes_category_16_non_dom(self):
        a = cc.compare(100000)
        self.assertEqual(a["si"], Decimal("4192.30"))
        self.assertEqual(a["hrda"], Decimal("126.27"))
        self.assertEqual(a["gesy_se"], Decimal("4000.00"))
        self.assertEqual(a["deduction"], Decimal("8192.30"))
        self.assertEqual(a["taxable"], Decimal("91807.70"))
        self.assertEqual(a["tax"], Decimal("20432.70"))
        self.assertEqual(a["se_total"], Decimal("28751.27"))
        self.assertEqual(a["cit"], Decimal("15000.00"))
        self.assertEqual(a["gesy_div"], Decimal("2252.50"))
        self.assertEqual(a["co_total"], Decimal("17252.50"))
        b = cc.compare(40000)
        self.assertEqual(b["deduction"], Decimal("5792.30"))
        self.assertEqual(b["tax"], Decimal("2551.93"))
        self.assertEqual(b["gesy_se"], Decimal("1600.00"))
        self.assertEqual(b["se_total"], Decimal("8470.50"))
        self.assertEqual(b["gesy_div"], Decimal("901.00"))
        self.assertEqual(b["co_total"], Decimal("6901.00"))

    def test_deduction_is_capped_at_one_fifth(self):
        low = cc.compare(10000)
        self.assertEqual(low["deduction"], Decimal("2000.00"))
        self.assertEqual(low["taxable"], Decimal("8000.00"))
        self.assertEqual(low["tax"], Decimal("0.00"))
        zero = cc.compare(0)
        self.assertEqual(zero["deduction"], Decimal("0.00"))

    def test_domiciled_dividend_adds_five_percent(self):
        d = cc.compare(100000, domiciled=True)
        self.assertEqual(d["sdc"], Decimal("4250.00"))
        self.assertEqual(d["co_total"], Decimal("21502.50"))

    def test_weekly_cap_and_lower_actual(self):
        high = cc.weekly_insurable("16", typed_weekly="2000")
        self.assertEqual(high, Decimal("1325"))
        kept = cc.weekly_insurable("16", typed_weekly="400", accept_lower=False)
        self.assertEqual(kept, Decimal("485.67"))
        low = cc.weekly_insurable("16", typed_weekly="400", accept_lower=True)
        self.assertEqual(low, Decimal("400"))

    def test_calculator_page_no_longer_says_social_insurance_is_excluded(self):
        for lang in build.LANGS:
            html = build.calc_page(lang, "company-or-self-employed")
            self.assertNotIn("Social insurance is not included", html)
            self.assertNotIn("Социальное страхование не включено", html)
            self.assertIn("/consultation/", html)
            self.assertIn("16.6%", html) if lang == "en" else None
            self.assertIn("485.67", html) if lang == "en" else self.assertTrue("485.67" in html or "485,67" in html)


class WorkConsultTests(unittest.TestCase):
    def test_form_posts_like_the_property_form_and_asks_partner_consent(self):
        for lang in build.LANGS:
            page = build.work_consultation_page(lang)
            self.assertIn(f'action="https://formsubmit.co/{build.LEADS_EMAIL}"', page)
            self.assertIn('name="_captcha" value="true"', page)
            self.assertIn("/consultation/thanks/", page)
            self.assertIn('name="consent"', page)
            self.assertIn('name="partner_share"', page)
            self.assertIn(build.WORK_CONSULT[lang]["partner"], page)
            for value, _label in build.WORK_CONSULT[lang]["options"]:
                self.assertIn(f'value="{value}"', page)
            thanks = build.work_consultation_thanks(lang)
            self.assertIn("noindex,follow", thanks)
            self.assertNotIn("formsubmit.co", thanks)
        xml = build.sitemap()
        self.assertIn("https://mycytax.com/consultation/", xml)
        self.assertIn("https://mycytax.com/ru/consultation/", xml)
        self.assertIn("https://mycytax.com/el/consultation/", xml)
        self.assertNotIn("/consultation/thanks/", xml)
        self.assertIn("/consultation/?interest=Company", build.calc_page("en", "company-or-self-employed"))
        self.assertIn("/consultation/?interest=Relocation", build.calc_page("en", "tax-residency"))
        self.assertIn("/consultation/?interest=Self-employed", build.calc_page("en", "net-salary"))


if __name__ == "__main__":
    unittest.main()
