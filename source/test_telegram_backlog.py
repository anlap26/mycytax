# -*- coding: utf-8 -*-
"""Unit tests for the MyCyTax Telegram old-guide repeat. No network and no posts."""
from __future__ import annotations

import datetime
import html
import json
import os
import unittest
from zoneinfo import ZoneInfo

import telegram_backlog as tb
import telegram_post as tg

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
QUEUE = os.path.join(HERE, "content", "telegram-backlog.json")
TZ = ZoneInfo("Asia/Nicosia")
UTC = datetime.timezone.utc


def page(title: str, lang: str, slug: str, *, noindex: bool = False) -> bytes:
    robots = "noindex,follow" if noindex else "index,follow"
    path = f"/ru/guides/{slug}/" if lang == "ru" else f"/guides/{slug}/"
    escaped = html.escape(title, quote=True)
    return (
        f'<!doctype html><html lang="{lang}"><head><title>{escaped} | MyCyTax</title>'
        f'<meta name="robots" content="{robots}">'
        f'<link rel="canonical" href="https://mycytax.com{path}">'
        f"</head><body><h1>{escaped}</h1></body></html>"
    ).encode("utf-8")


def guide(slug: str, *, en: bool = True) -> tg.Guide:
    return tg.Guide(slug, f"Справочник {slug}", "Описание.", f"Guide {slug}" if en else "", "Description." if en else "", en)


def cyprus(day: int, hour: int, minute: int = 4, month: int = 12) -> datetime.datetime:
    return datetime.datetime(2026, month, day, hour, minute, tzinfo=TZ)


class Harness:
    def __init__(self, guides, *, pages=None, send=None, queue_extra=None, excluded=None, normal=None, both_langs=True):
        self.guides = {g.slug: g for g in guides}
        self.queue = [{"slug": g.slug, **(queue_extra or {}).get(g.slug, {})} for g in guides]
        self.excluded = excluded or {}
        self.state = tb.empty_state()
        self.normal = normal or {"posted": {}}
        self.pages = pages or {}
        self.sent = []
        self.saved_before_send = []
        self.logs = []
        self._send = send
        self.save_fails = False
        self.both = both_langs

    def page_get(self, url):
        path = url.split("mycytax.com", 1)[1]
        lang = "ru" if path.startswith("/ru/") else "en"
        slug = path.split("/guides/", 1)[1].strip("/")
        g = self.guides[slug]
        title = g.title if lang == "ru" else g.en_title
        return self.pages.get((slug, lang), (200, page(title or "x", lang, slug), ""))

    def send(self, payload):
        self.saved_before_send.append(json.loads(json.dumps(self.state)))
        if self._send:
            result = self._send(payload)
            if result[0]:
                self.sent.append(payload)
            return result
        self.sent.append(payload)
        return True, str(100 + len(self.sent))

    def save(self):
        if self.save_fails:
            raise SystemExit("push failed")

    def run(self, now, *, dry_run=False, token="token", post_now=False):
        original = tb.languages
        original_ru = tg.russian_page_exists
        if self.both:
            tb.languages = lambda guide, root=None: ["ru", "en"] if guide.en_ready else ["ru"]
            tg.russian_page_exists = lambda root, slug: True
        try:
            return tb.run(
                self.queue, self.excluded, self.guides, self.state, self.normal,
                now=now, today=now.astimezone(TZ).date(), token=token, dry_run=dry_run,
                base="https://mycytax.com", page_get=self.page_get, send=self.send,
                log=self.logs.append, save=self.save, post_now=post_now,
                channels={"ru": "@mycytax", "en": "@mycytaxen"},
            )
        finally:
            tb.languages = original
            tg.russian_page_exists = original_ru


def slugs(sent):
    out = []
    for p in sent:
        if p["lang"] == "ru":
            out.append(p["url"].split("/guides/", 1)[1].strip("/"))
    return out


class SlotTests(unittest.TestCase):
    def test_nothing_before_10_unless_manual_first_post(self):
        h = Harness([guide("a"), guide("b")])
        h.run(cyprus(25, 9))
        self.assertEqual(h.sent, [])
        h.run(cyprus(25, 9), post_now=True)
        self.assertEqual([p["chat_id"] for p in h.sent], ["@mycytax", "@mycytaxen"])
        self.assertTrue(all(p["disable_notification"] is True for p in h.sent))
        self.assertIn("/ru/guides/a/", h.sent[0]["url"])
        self.assertIn("https://mycytax.com/guides/a/", h.sent[1]["url"])
        # A second manual post sends nothing.
        h.run(cyprus(25, 9, 30), post_now=True)
        self.assertEqual(len(h.sent), 2)
        # The 10:00 slot still posts the next guide, the 14:00 and 18:00 slots too.
        h.run(cyprus(25, 10))
        h.run(cyprus(25, 14))
        h.run(cyprus(25, 18))
        # Only two guides, both shown today, so the 14-day gap leaves the later slots empty.
        self.assertEqual(slugs(h.sent), ["a", "b"])

    def test_three_slots_a_day_one_guide_each_in_queue_order(self):
        h = Harness([guide(x) for x in "abcdefg"])
        for hour in (10, 11, 13, 14, 15, 18, 22):
            h.run(cyprus(26, hour))
        self.assertEqual(slugs(h.sent), ["a", "b", "c"])
        h.run(cyprus(27, 10))
        self.assertEqual(slugs(h.sent), ["a", "b", "c", "d"])

    def test_post_format_matches_normal_posts_and_is_silent(self):
        g = guide("a")
        h = Harness([g])
        h.run(cyprus(26, 10))
        expected = tg.build_post(g, "en", "https://mycytax.com", tb.ROOT, {"ru": "@mycytax", "en": "@mycytaxen"})
        got = dict(h.sent[1])
        self.assertTrue(got.pop("disable_notification"))
        self.assertEqual(got, expected)

    def test_attempt_saved_before_sending_and_failed_save_sends_nothing(self):
        h = Harness([guide("a")])
        h.run(cyprus(26, 10))
        self.assertEqual(h.saved_before_send[0]["repeat"][0]["ru"]["status"], "sending")
        h2 = Harness([guide("a")])
        h2.save_fails = True
        self.assertEqual(h2.run(cyprus(26, 10)), 1)
        self.assertEqual(h2.sent, [])

    def test_dry_run_sends_nothing(self):
        h = Harness([guide("a")])
        h.run(cyprus(26, 10), dry_run=True)
        self.assertEqual(h.sent, [])
        self.assertEqual(h.state["repeat"], [])


class GapTests(unittest.TestCase):
    def test_same_guide_not_within_14_days_then_longest_ago_first(self):
        guides = [guide(f"g{i:02d}") for i in range(45)]
        h = Harness(guides)
        posts = []
        day = datetime.datetime(2026, 12, 26, tzinfo=TZ)
        for d in range(80):
            for hour in (10, 14, 18, 19):
                now = day + datetime.timedelta(days=d, hours=hour, minutes=4)
                before = len(h.sent)
                h.run(now)
                if len(h.sent) > before:
                    posts.append((now, slugs(h.sent[before:])[0]))
        # 3 a day.
        per_day = {}
        for now, slug in posts:
            per_day[now.date()] = per_day.get(now.date(), 0) + 1
        self.assertTrue(all(v == 3 for v in per_day.values()), per_day)
        # First cycle follows the queue order.
        self.assertEqual([s for _, s in posts[:45]], [g.slug for g in guides])
        seen = {}
        gaps = []
        for now, slug in posts:
            if slug in seen:
                gap = now - seen[slug]
                self.assertGreaterEqual(gap, datetime.timedelta(days=14), slug)
                gaps.append(gap)
            seen[slug] = now
        self.assertTrue(gaps)
        # 45 guides at 3 a day: a guide comes back after about 15 days.
        self.assertLess(min(gaps), datetime.timedelta(days=16))

    def test_guide_just_posted_as_new_waits_14_days(self):
        normal = {"posted": {
            "new": {"ru": {"at": "2026-12-24T19:49:43Z", "status": "sent"}, "en": {"at": "2026-12-24T19:49:43Z", "status": "sent"}},
            "old": {"ru": {"at": "2026-11-13T00:00:00Z", "status": "seeded"}, "en": {"at": "2026-11-13T00:00:00Z", "status": "seeded"}},
        }}
        h = Harness([guide("new"), guide("old")], normal=normal)
        h.run(cyprus(26, 10))
        self.assertEqual(slugs(h.sent), ["old"])
        # 14 days after 24 Dec 21:49 Cyprus is 7 Jan 21:49; before that "new" is not repeated.
        h2 = Harness([guide("new")], normal=normal)
        h2.run(datetime.datetime(2027, 1, 7, 18, 4, tzinfo=TZ))
        self.assertEqual(h2.sent, [])
        h2.run(datetime.datetime(2027, 1, 7, 22, 4, tzinfo=TZ))
        self.assertEqual(slugs(h2.sent), ["new"])

    def test_dated_excluded_and_broken_guides_are_skipped(self):
        pages = {("gone", "en"): (404, b"", ""),
                 ("hidden", "ru"): (200, page("Справочник hidden", "ru", "hidden", noindex=True), ""),
                 ("moved", "ru"): (301, b"", "")}
        h = Harness([guide("dated"), guide("gone"), guide("hidden"), guide("moved"), guide("section"), guide("good")],
                    pages=pages, excluded={"section": "section page"},
                    queue_extra={"dated": {"valid_until": "2026-12-20"}})
        h.run(cyprus(26, 10))
        self.assertEqual(slugs(h.sent), ["good"])

    def test_failure_after_one_channel_is_not_duplicated(self):
        def send(payload):
            if payload["chat_id"] == "@mycytaxen":
                return False, "Bad Gateway"
            return True, "5"
        h = Harness([guide("a"), guide("b")], send=send)
        self.assertEqual(h.run(cyprus(26, 10)), 1)
        entry = h.state["repeat"][-1]
        self.assertEqual(entry["ru"]["status"], "sent")
        self.assertEqual(entry["en"]["status"], "sending")
        h._send = None
        h.run(cyprus(26, 11))
        self.assertEqual(len(h.sent), 1)
        h.run(cyprus(26, 14))
        self.assertEqual(slugs(h.sent), ["a", "b"])


class RepositoryTests(unittest.TestCase):
    def test_queue_is_real_guides_only(self):
        queue, excluded = tb.load_queue(QUEUE)
        guides = {g.slug: g for g in tg.load_guides(tg.DEFAULT_GUIDES)}
        self.assertEqual({e["slug"] for e in queue} | set(excluded), set(guides))
        for slug in ("for-foreigners", "relocation", "resident-handbook", "water-tariff-proposal"):
            self.assertIn(slug, excluded)
        for entry in queue:
            self.assertIn(entry["slug"], guides)
            self.assertTrue(guides[entry["slug"]].en_ready, entry["slug"])
            if "valid_until" in entry:
                datetime.date.fromisoformat(entry["valid_until"])
        self.assertGreaterEqual(len(queue), 50)

    def test_workflow_and_build_exclusion(self):
        with open(os.path.join(ROOT, ".github", "workflows", "build.yml"), encoding="utf-8") as handle:
            self.assertEqual(handle.read().count("!source/content/telegram-backlog-posted.json"), 2)
        with open(os.path.join(ROOT, ".github", "workflows", "telegram-backlog.yml"), encoding="utf-8") as handle:
            workflow = handle.read()
        self.assertIn("group: telegram-post", workflow)
        self.assertIn("secrets.TELEGRAM_BOT_TOKEN", workflow)
        with open(os.path.join(ROOT, ".github", "workflows", "telegram.yml"), encoding="utf-8") as handle:
            self.assertIn("group: telegram-post", handle.read())


if __name__ == "__main__":
    unittest.main()
