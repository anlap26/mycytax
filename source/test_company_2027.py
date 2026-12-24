# -*- coding: utf-8 -*-
"""Company versus self-employed calculator for 2026 and 2027, and the Cyprus-date default year."""
import json
import os
import re
import shutil
import subprocess
import unittest
from datetime import datetime, timedelta, timezone
from decimal import Decimal

import build
import company_contrib as cc

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(HERE, "static", "calc.js")
NODE = shutil.which("node")
UTC = timezone.utc


class Year2027ModelTests(unittest.TestCase):
    def test_category_minima_match_the_2027_sis_table(self):
        official = {
            "1a": "514.62", "1b": "1040.94", "2a": "514.62", "2b": "1040.94", "3": "1040.94",
            "4a": "502.93", "4b": "1005.86", "5": "631.58", "6": "350.88", "7": "502.93",
            "8": "502.93", "9": "502.93", "10": "502.93", "11": "479.54", "12": "385.97",
            "13": "350.88", "14": "479.54", "15": "514.62", "16": "514.62",
        }
        self.assertEqual(set(cc.CATEGORIES_2027), set(cc.CAT_WEEKLY))
        for key, value in official.items():
            self.assertEqual(cc.CATEGORIES_2027[key], Decimal(value), key)
        self.assertEqual(cc.YEARS[2027]["cap"], Decimal("1404"))
        self.assertEqual(cc.YEARS[2026]["cap"], Decimal("1325"))

    def test_2026_examples_unchanged(self):
        for year in (None, 2026):
            kw = {} if year is None else {"year": year}
            a = cc.compare(100000, **kw)
            self.assertEqual(a["weekly"], Decimal("485.67"))
            self.assertEqual(a["se_total"], Decimal("28751.27"))
            self.assertEqual(a["co_total"], Decimal("17252.50"))
            b = cc.compare(40000, **kw)
            self.assertEqual(b["se_total"], Decimal("8470.50"))
            self.assertEqual(b["co_total"], Decimal("6901.00"))

    def test_2027_examples_category_16_non_dom(self):
        a = cc.compare(100000, year=2027)
        self.assertEqual(a["weekly"], Decimal("514.62"))
        self.assertEqual(a["annual_insurable"], Decimal("26760.24"))
        self.assertEqual(a["si"], Decimal("4442.20"))
        self.assertEqual(a["hrda"], Decimal("133.80"))
        self.assertEqual(a["gesy_se"], Decimal("4000.00"))
        self.assertEqual(a["deduction"], Decimal("8442.20"))
        self.assertEqual(a["tax"], Decimal("20345.23"))
        self.assertEqual(a["se_total"], Decimal("28921.23"))
        self.assertEqual(a["co_total"], Decimal("17252.50"))
        b = cc.compare(40000, year=2027)
        self.assertEqual(b["si"], Decimal("4442.20"))
        self.assertEqual(b["gesy_se"], Decimal("1600.00"))
        self.assertEqual(b["deduction"], Decimal("6042.20"))
        self.assertEqual(b["tax"], Decimal("2489.45"))
        self.assertEqual(b["se_total"], Decimal("8665.45"))
        self.assertEqual(b["co_total"], Decimal("6901.00"))

    def test_2027_weekly_cap_and_lower_actual(self):
        self.assertEqual(cc.weekly_insurable("16", typed_weekly="2000", year=2027), Decimal("1404"))
        self.assertEqual(cc.weekly_insurable("16", typed_weekly="1404", year=2027), Decimal("1404"))
        self.assertEqual(cc.weekly_insurable("16", typed_weekly="1400", year=2026), Decimal("1325"))
        self.assertEqual(cc.weekly_insurable("16", typed_weekly="500", year=2027), Decimal("514.62"))
        self.assertEqual(cc.weekly_insurable("16", typed_weekly="500", accept_lower=True, year=2027), Decimal("500"))

    def test_domiciled_2027_dividend_keeps_five_percent(self):
        d = cc.compare(100000, domiciled=True, year=2027)
        self.assertEqual(d["sdc"], Decimal("4250.00"))
        self.assertEqual(d["co_total"], Decimal("21502.50"))

    def test_default_year_switches_on_4_january_cyprus_time(self):
        # Cyprus is UTC+2 in January: 4 January 2027 00:00 Cyprus = 3 January 22:00 UTC.
        self.assertEqual(cc.default_year(datetime(2026, 12, 24, 18, 0, tzinfo=UTC)), 2026)
        self.assertEqual(cc.default_year(datetime(2027, 1, 3, 21, 59, 59, tzinfo=UTC)), 2026)
        self.assertEqual(cc.default_year(datetime(2027, 1, 3, 22, 0, tzinfo=UTC)), 2027)
        self.assertEqual(cc.default_year(datetime(2027, 1, 4, 6, 0, tzinfo=UTC)), 2027)
        # A device clock in another zone does not matter: 3 Jan 23:30 in New York is 4 Jan in Cyprus.
        ny = timezone(timedelta(hours=-5))
        self.assertEqual(cc.default_year(datetime(2027, 1, 3, 23, 30, tzinfo=ny)), 2027)  # 4 Jan 06:30 Cyprus
        self.assertEqual(cc.default_year(datetime(2027, 1, 3, 16, 0, tzinfo=ny)), 2026)  # 3 Jan 23:00 Cyprus


class PageTextTests(unittest.TestCase):
    def test_pages_name_both_years_and_the_kept_2026_figures(self):
        expect = {
            "en": ["2026 and 2027", "€514.62", "€1,404", "€28,921.23", "€8,665.45", "no official 2027 change"],
            "ru": ["2026 и 2027", "€514,62", "€1 404", "€28 921,23", "€8 665,45", "официальных изменений"],
            "el": ["2026 και το 2027", "€514,62", "€1.404", "€28.921,23", "€8.665,45", "επίσημη αλλαγή"],
        }
        for lang, words in expect.items():
            html = build.calc_page(lang, "company-or-self-employed")
            for w in words:
                self.assertIn(w, html, (lang, w))
            self.assertIn("mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/2AC68F77F22186C5C2258EC3003C2048", html)
            self.assertIn("mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/F7D97A01F67785E1C2258EC3003C3B7C", html)
        with open(JS, encoding="utf8") as fh:
            js = fh.read()
        self.assertIn('id="seCat"', js)
        self.assertIn("seyear", js)
        self.assertIn("1404", js)


@unittest.skipUnless(NODE, "node is not installed")
class BrowserScriptTests(unittest.TestCase):
    def js_default_years(self, stamps):
        with open(JS, encoding="utf8") as fh:
            src = fh.read()
        m = re.search(r"function cyprusDefaultYear\(now\) \{.*?\n  \}", src, re.S)
        self.assertIsNotNone(m)
        code = m.group(0) + "\nconst s=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(s.map(x=>cyprusDefaultYear(Date.parse(x)))));"
        res = subprocess.run([NODE, "-e", code], input=json.dumps(stamps), capture_output=True, text=True, timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_js_default_year_by_cyprus_date(self):
        out = self.js_default_years([
            "2026-12-24T18:30:00Z",
            "2027-01-03T21:59:59Z",  # 3 Jan 23:59:59 Cyprus
            "2027-01-03T22:00:00Z",  # 4 Jan 00:00:00 Cyprus
            "2027-01-04T05:00:00Z",
            "2028-02-01T10:00:00Z",
        ])
        self.assertEqual(out, ["2026", "2026", "2027", "2027", "2027"])

    def test_js_has_2027_minima(self):
        with open(JS, encoding="utf8") as fh:
            src = fh.read()
        m = re.search(r"var SE_MIN_2027 = (\{.*?\});", src)
        self.assertIsNotNone(m)
        data = json.loads(m.group(1).replace("'", '"'))
        for key, weekly in cc.CATEGORIES_2027.items():
            self.assertEqual(Decimal(str(data[key])), weekly, key)
        self.assertIn('SE_CAP = {"2026": 1325, "2027": 1404}', src)


if __name__ == "__main__":
    unittest.main()
