# -*- coding: utf-8 -*-
"""Net salary calculator for 2026 and 2027: employee Social Insurance ceiling, worked examples,
the Cyprus-date default year, and the page texts that state the ceiling."""
import json
import os
import re
import shutil
import subprocess
import unittest
from decimal import Decimal as D, ROUND_HALF_UP

import build

HERE = os.path.dirname(os.path.abspath(__file__))
JS = os.path.join(HERE, "static", "calc.js")
NODE = shutil.which("node")


def r2(x):
    return x.quantize(D("0.01"), ROUND_HALF_UP)


def tax(t):
    left, out = t, D(0)
    for size, rate in ((22000, 0), (10000, D("0.20")), (10000, D("0.25")), (30000, D("0.30"))):
        take = min(left, D(size))
        out += take * rate
        left -= take
    return out + max(left, D(0)) * D("0.35")


def salary(monthly, pays, cap):
    """Reference in Decimal, rounded to cents at each displayed line."""
    g = D(monthly) * pays
    si = r2(min(g, D(cap)) * D("0.088"))
    gesy = r2(min(g, D(180000)) * D("0.0265"))
    ded = min(si + gesy, g / 5)
    taxable = max(D(0), g - ded)
    it = r2(tax(taxable))
    net = g - si - gesy - it
    emp = g + r2(min(g, D(cap)) * D("0.105")) + r2(min(g, D(180000)) * D("0.029")) + r2(g * D("0.02"))
    return {"si": si, "tax": it, "net": net, "net_m": r2(net / 12), "employer": emp}


CAP = {2026: 68904, 2027: 73008}

# monthly, pays, year -> (Social Insurance, income tax, net a year, net a month /12)
EXPECTED = {
    (1500, 12, 2026): ("1584.00", "0.00", "15939.00", "1328.25"),
    (1500, 12, 2027): ("1584.00", "0.00", "15939.00", "1328.25"),
    (3000, 12, 2026): ("3168.00", "1975.60", "29902.40", "2491.87"),
    (3000, 12, 2027): ("3168.00", "1975.60", "29902.40", "2491.87"),
    (7000, 12, 2026): ("6063.55", "14798.66", "60911.79", "5075.98"),
    (7000, 12, 2027): ("6424.70", "14672.26", "60677.04", "5056.42"),
    (7000, 13, 2026): ("6063.55", "17183.73", "65341.22", "5445.10"),
    (7000, 13, 2027): ("6424.70", "17057.33", "65106.47", "5425.54"),
}


class SalaryReferenceTests(unittest.TestCase):
    def test_reference_examples(self):
        for (m, pays, year), (si, it, net, net_m) in EXPECTED.items():
            c = salary(m, pays, CAP[year])
            self.assertEqual((c["si"], c["tax"], c["net"], c["net_m"]),
                             (D(si), D(it), D(net), D(net_m)), (m, pays, year))

    def test_2027_annual_ceiling_is_twelve_monthly_ceilings(self):
        # SIS notice for 2027: monthly ceiling EUR 6,084 from 1/1/2027, weekly EUR 1,404 from 4/1/2027.
        self.assertEqual(6084 * 12, CAP[2027])
        self.assertEqual(5742 * 12, CAP[2026])

    def test_amount_pages_stay_below_both_ceilings(self):
        for g in build.SALARY_AMOUNTS:
            self.assertLessEqual(g * 13, CAP[2026])
            self.assertEqual(build.salary_calc(g, 12)["net"], float(salary(g, 12, CAP[2027])["net"]))


@unittest.skipUnless(NODE, "node is not installed")
class SalaryScriptTests(unittest.TestCase):
    def run_node(self, code, payload):
        res = subprocess.run([NODE, "-e", code], input=json.dumps(payload), capture_output=True, text=True, timeout=60)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_js_caps_and_date_switch(self):
        with open(JS, encoding="utf8") as fh:
            src = fh.read()
        self.assertIn('var SAL_CAP = {"2026": 68904, "2027": 73008};', src)
        self.assertNotIn("Math.min(grossY, 68904)", src)
        m = re.search(r"function cyprusDefaultYear\(now\) \{.*?\n  \}", src, re.S)
        self.assertIsNotNone(m)
        code = m.group(0) + "\nconst s=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(s.map(x=>cyprusDefaultYear(Date.parse(x)))));"
        out = self.run_node(code, ["2026-12-24T18:45:00Z", "2027-01-03T21:59:59Z", "2027-01-03T22:00:00Z", "2027-01-04T08:00:00Z"])
        self.assertEqual(out, ["2026", "2026", "2027", "2027"])

    def test_js_salary_form_has_year_selector_in_all_languages(self):
        with open(JS, encoding="utf8") as fh:
            src = fh.read()
        self.assertIn("return salYearSelect() + field(\"gross\"", src)
        self.assertEqual(src.count("salYearLine:"), 3)
        self.assertEqual(src.count("salaryNote: \"{year}:"), 3)


class SalaryPageTextTests(unittest.TestCase):
    def test_salary_pages_state_both_ceilings(self):
        for lang, prefix in (("en", ""), ("ru", "ru/"), ("el", "el/")):
            path = os.path.join(HERE, "..", prefix + "calculators/net-salary/index.html")
            with open(path, encoding="utf8") as fh:
                html = fh.read()
            self.assertRegex(html, r"73[ ,. \u00a0]?008")
            self.assertIn("mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/D7B0BE3B680EA8A9C2258EC2004075C5", html)
            self.assertNotIn("had not been announced", html)
            self.assertNotIn("ещё не объявлен", html)
            self.assertNotIn("δεν είχε ανακοινωθεί", html)

    def test_no_page_states_the_2026_ceiling_without_2027(self):
        root = os.path.join(HERE, "..")
        stale = []
        for dirpath, _dirs, files in os.walk(root):
            if "/.git" in dirpath or "/source" in dirpath or "/outreach" in dirpath:
                continue
            for name in files:
                if not name.endswith(".html"):
                    continue
                p = os.path.join(dirpath, name)
                with open(p, encoding="utf8") as fh:
                    html = fh.read()
                if re.search(r"68[ ,. \u00a0]?904", html) and not re.search(r"73[ ,. \u00a0]?008", html):
                    stale.append(os.path.relpath(p, root))
        self.assertEqual(stale, [])


if __name__ == "__main__":
    unittest.main()
