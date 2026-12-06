# -*- coding: utf-8 -*-
"""Schengen 90/180 calculator: the day arithmetic in calc.js against a brute-force reference,
and the pages that carry it."""
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
JS = os.path.join(HERE, "static", "calc.js")
NODE = shutil.which("node")


def window_count(days, d):
    return sum(1 for x in range(d - 179, d + 1) if x in days)


def ref_max_stay(prior, start):
    """Longest continuous stay from `start`, checked day by day against the 90/180 rule."""
    days = {x for x in prior if x < start}
    k = 0
    for j in range(90):
        days.add(start + j)
        if window_count(days, start + j) > 90:
            break
        k = j + 1
    return k


def ref_next_start(prior, frm, need):
    for e in range(frm, frm + 400):
        if ref_max_stay(prior, e) >= need:
            return e
    return None


@unittest.skipUnless(NODE, "node is not installed")
class SchengenMathTests(unittest.TestCase):
    def run_js(self, cases):
        code = (
            "const S=require(%s);const cases=JSON.parse(require('fs').readFileSync(0,'utf8'));"
            "const out=cases.map(c=>{const set=S.build(c.stays,c.check);"
            "const m=S.maxStay(set,c.start);const o=S.overstay(set);"
            "return {used:S.used(set,c.check),max:m.days,last:m.last,next:S.nextStart(set,c.from,c.need),"
            "over:o?[o.first,o.max]:null};});console.log(JSON.stringify(out));"
        ) % json.dumps(JS)
        res = subprocess.run([NODE, "-e", code], input=json.dumps(cases), capture_output=True, text=True, timeout=120)
        self.assertEqual(res.returncode, 0, res.stderr)
        return json.loads(res.stdout)

    def test_known_examples(self):
        base = 20000
        stays = [[base, base + 29], [base + 61, base + 90]]
        check = base + 96
        out = self.run_js([{"stays": stays, "check": check, "start": check + 1, "from": check + 1, "need": 90}])[0]
        self.assertEqual(out["used"], 60)
        self.assertEqual(out["max"], 30)
        self.assertEqual(out["last"], check + 30)

    def test_one_full_stay_then_reentry_next_day_after_first_day_drops_out(self):
        base = 20000
        stays = [[base, base + 89]]
        out = self.run_js([{"stays": stays, "check": base + 89, "start": base + 90, "from": base + 90, "need": 1}])[0]
        self.assertEqual(out["used"], 90)
        self.assertEqual(out["max"], 0)
        self.assertEqual(out["next"], base + 180)

    def test_open_stay_counts_to_the_check_date(self):
        base = 20000
        out = self.run_js([{"stays": [[base, None]], "check": base + 9, "start": base + 10, "from": base + 10, "need": 1}])[0]
        self.assertEqual(out["used"], 10)
        self.assertEqual(out["max"], 80)

    def test_overstay_is_found(self):
        base = 20000
        out = self.run_js([{"stays": [[base, base + 99]], "check": base + 99, "start": base + 100, "from": base + 100, "need": 1}])[0]
        self.assertEqual(out["over"][0], base + 90)
        self.assertEqual(out["over"][1], 100)

    def test_random_against_reference(self):
        rnd = random.Random(2026)
        cases, refs = [], []
        for _ in range(60):
            stays, cur = [], 20000
            for _ in range(rnd.randint(0, 5)):
                cur += rnd.randint(1, 70)
                length = rnd.randint(1, 45)
                stays.append([cur, cur + length - 1])
                cur += length
            check = cur + rnd.randint(-20, 120)
            start = check + rnd.randint(0, 30)
            days = {d for a, b in stays for d in range(a, b + 1)}
            cases.append({"stays": stays, "check": check, "start": start, "from": start, "need": rnd.choice([1, 30, 90])})
            refs.append((days, check, start))
        got = self.run_js(cases)
        for case, (days, check, start), out in zip(cases, refs, got):
            self.assertEqual(out["used"], window_count(days, check), case)
            self.assertEqual(out["max"], ref_max_stay(days, start), case)
            self.assertEqual(out["next"], ref_next_start(days, case["from"], case["need"]), case)


class SchengenPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.out = tempfile.mkdtemp(prefix="mycytax-schengen-")
        env = dict(os.environ, OUT=cls.out, BASE="https://mycytax.com")
        subprocess.run([sys.executable, os.path.join(HERE, "build.py")], env=env, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=600)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.out, ignore_errors=True)

    def read(self, rel):
        with open(os.path.join(self.out, rel, "index.html"), encoding="utf8") as f:
            return f.read()

    def ld(self, html):
        return [json.loads(x) for x in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)]

    def flat_types(self, html):
        types = set()
        for block in self.ld(html):
            for item in (block if isinstance(block, list) else [block]):
                t = item.get("@type")
                types.update(t if isinstance(t, list) else [t])
        return types

    def test_calculator_pages(self):
        for lang, prefix, related in (("en", "", "Related guides"), ("ru", "ru/", "Читайте также"), ("el", "el/", "Διαβάστε επίσης")):
            html = self.read(prefix + "calculators/schengen-90-180")
            types = self.flat_types(html)
            self.assertIn("WebApplication", types)
            self.assertIn("FAQPage", types)
            self.assertIn('name="keywords"', html)
            self.assertIn(related, html)
            self.assertIn('data-calc="schengen"', html)
            self.assertIn("EES", html)
            self.assertIn("ETIAS", html)
            self.assertIn("10 April 2026" if lang == "en" else ("10 апреля 2026" if lang == "ru" else "10 Απριλίου 2026"), html)

    def test_hub_and_sitemap(self):
        for prefix in ("", "ru/", "el/"):
            self.assertIn(f"/{prefix}calculators/schengen-90-180/", self.read(prefix + "calculators"))
        with open(os.path.join(self.out, "sitemap.xml"), encoding="utf8") as f:
            sm = f.read()
        for prefix in ("", "ru/", "el/"):
            self.assertIn(f"https://mycytax.com/{prefix}calculators/schengen-90-180/", sm)
            self.assertIn(f"https://mycytax.com/{prefix}faq/", sm)

    def test_faq_pages(self):
        for lang, prefix, related in (("en", "", "Related guides"), ("ru", "ru/", "Читайте также"), ("el", "el/", "Διαβάστε επίσης")):
            html = self.read(prefix + "faq")
            self.assertIn("FAQPage", self.flat_types(html))
            self.assertIn(related, html)
            self.assertIn('name="keywords"', html)
            self.assertIn(f"/{prefix}calculators/schengen-90-180/", html)
            self.assertIn(f"/{prefix}calculators/tax-residency/", html)
            self.assertNotIn("2025 tax year rules", html)


if __name__ == "__main__":
    unittest.main()
