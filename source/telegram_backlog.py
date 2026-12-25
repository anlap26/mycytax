# -*- coding: utf-8 -*-
"""Repeat old MyCyTax guides in Telegram, 3 guides a day, silently.

On 25 Dec 2026 Kelli asked to repeat the old guides in Telegram. The queue is
source/content/telegram-backlog.json: real guides only (no index or section
pages), live and indexable in both languages, with the guides most useful
around New Year and January first.

@mycytax gets the Russian version (/ru/guides/<slug>/) and @mycytaxen the
English one (/guides/<slug>/), the same guide in both channels in the same
run. Posts use the same text, link and preview as the normal Telegram posts
(telegram_post.build_post) and are sent with disable_notification=true.

There is no first pass at one an hour: from the start the guides go out 3 a
day, one in each Cyprus-time slot 10:00-14:00, 14:00-18:00 and from 18:00,
with no end date. Each slot takes the guide that was shown longest ago. A
guide is never repeated within REPEAT_GAP (14 days), and a guide that the
normal one-time poster (telegram_post.py, state telegram-posted.json) sent as
new counts as shown at that time, so it is not repeated within 14 days
either. A guide past its valid_until, or whose live page is missing,
redirected or noindex, is skipped.

State lives in source/content/telegram-backlog-posted.json, separate from
telegram-posted.json, which is only read and never changed here. Before a
channel is sent, that channel is recorded as "sending" and saved to main;
afterwards it becomes "sent". A channel recorded as sending or sent is never
sent again, so a failure after sending to one channel cannot duplicate it.

TELEGRAM_BOT_TOKEN is the repository secret. It is never printed.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request
from zoneinfo import ZoneInfo

import telegram_post as tg

ROOT = tg.ROOT
DEFAULT_QUEUE = os.path.join(ROOT, "source", "content", "telegram-backlog.json")
DEFAULT_STATE = os.path.join(ROOT, "source", "content", "telegram-backlog-posted.json")
NORMAL_STATE = os.path.join(ROOT, "source", "content", "telegram-posted.json")
LANGS = ("ru", "en")
REPEAT_SLOTS = (10, 14, 18)  # Cyprus-time hours where the three daily slots start
REPEAT_GAP = datetime.timedelta(days=14)
MIN_GAP = datetime.timedelta(minutes=50)
STATE_REL = os.path.join("source", "content", "telegram-backlog-posted.json")
COMMIT_MESSAGE = "Telegram: отмечены повторно отправленные старые справочники [skip ci]"
NOTE = (
    "Old MyCyTax guides repeated in Telegram by telegram_backlog.py: @mycytax Russian, "
    "@mycytaxen English. Per guide and language: 'sending' is written before the channel "
    "is sent, 'sent' after. Either means do not send again."
)
DONE = {"sending", "sent", "skipped"}
USER_AGENT = "mycytax-telegram-backlog"


def load_queue(path: str) -> tuple[list[dict], dict]:
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    queue = data.get("queue") if isinstance(data, dict) else None
    excluded = data.get("excluded") if isinstance(data, dict) else None
    if not isinstance(queue, list) or not isinstance(excluded, dict):
        raise SystemExit(f"{path}: expected an object with a queue list and an excluded map")
    seen = set()
    for entry in queue:
        slug = entry.get("slug") if isinstance(entry, dict) else None
        if not slug or slug in seen or slug in excluded:
            raise SystemExit(f"{path}: bad, duplicate or excluded queue slug {slug!r}")
        seen.add(slug)
    return queue, excluded


def empty_state() -> dict:
    return {"note": NOTE, "repeat": []}


def load_state(path: str) -> dict:
    if not os.path.exists(path):
        return empty_state()
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not isinstance(data.get("repeat", []), list):
        raise SystemExit(f"{path}: expected an object with a repeat list")
    data.setdefault("note", NOTE)
    data.setdefault("repeat", [])
    return data


def save_state(path: str, state: dict) -> None:
    temporary = path + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        handle.write(json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    os.replace(temporary, path)


def load_normal_state(path: str = NORMAL_STATE) -> dict:
    """The normal poster's state, read only. Missing file means nothing recorded."""
    if not os.path.exists(path):
        return {"posted": {}}
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    return data if isinstance(data, dict) and isinstance(data.get("posted"), dict) else {"posted": {}}


def parse_time(value) -> datetime.datetime | None:
    try:
        moment = datetime.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    return moment if moment.tzinfo else moment.replace(tzinfo=datetime.timezone.utc)


def languages(guide, root: str = ROOT) -> list[str]:
    langs = []
    if guide.title and tg.russian_page_exists(root, guide.slug):
        langs.append("ru")
    if guide.en_ready:
        langs.append("en")
    return langs


def silent(payload: dict) -> dict:
    post = dict(payload)
    post["disable_notification"] = True
    return post


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def page_get(url: str, timeout: float = 20) -> tuple[int, bytes, str]:
    """GET without following redirects: (status, body, X-Robots-Tag)."""
    request = urllib.request.Request(url, headers={
        "User-Agent": USER_AGENT,
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "Accept": "*/*",
    })
    try:
        with _OPENER.open(request, timeout=timeout) as response:
            return response.status, response.read(), response.headers.get("X-Robots-Tag", "") or ""
    except urllib.error.HTTPError as exc:
        body = exc.read() if exc.fp else b""
        robots = exc.headers.get("X-Robots-Tag", "") if exc.headers else ""
        return exc.code, body, robots or ""
    except Exception as exc:
        return 0, str(exc).encode("utf-8", errors="replace"), ""


def page_problem(lang: str, guide, base: str, page_get, root: str = ROOT) -> str:
    russian = lang == "ru"
    url = tg.page_url(base, guide.slug, russian=russian)
    status, body, robots = page_get(url)
    if 300 <= status < 400:
        return f"redirect (HTTP {status})"
    if status != 200:
        return f"HTTP {status}"
    if "noindex" in (robots or "").lower():
        return "noindex (X-Robots-Tag)"
    title = guide.title if russian else guide.en_title
    if not tg.is_page_ready(body, guide.slug, title, russian=russian, base=base):
        return "not the indexable guide page (noindex, other canonical or other title)"
    return ""


def slot_key(local: datetime.datetime) -> str | None:
    """The slot that is open at this Cyprus time, or None before 10:00."""
    start = None
    for hour in REPEAT_SLOTS:
        if local.hour >= hour:
            start = hour
    return None if start is None else f"{local.date().isoformat()}T{start:02d}"


def repeat_entries(state: dict) -> list[dict]:
    entries = state.setdefault("repeat", [])
    if not isinstance(entries, list):
        raise SystemExit("telegram backlog state: repeat must be a list")
    return entries


def last_shown(state: dict, normal: dict, slug: str) -> datetime.datetime | None:
    """When the guide was last sent to any channel: a repeat here, or the normal
    one-time post of a new guide (status 'sent'), or the date it was seeded as
    already handled (status 'seeded'), which orders the old guides."""
    latest = None
    items = []
    for entry in repeat_entries(state):
        if entry.get("slug") == slug:
            items.extend(v for k, v in entry.items() if k in LANGS and isinstance(v, dict))
    normal_entry = (normal.get("posted") or {}).get(slug)
    if isinstance(normal_entry, dict):
        items.extend(v for v in normal_entry.values() if isinstance(v, dict) and v.get("status") in {"sent", "seeded"})
    for item in items:
        if isinstance(item, dict) and item.get("status") in {"sending", "sent", "seeded"}:
            moment = parse_time(item.get("at"))
            if moment and (latest is None or moment > latest):
                latest = moment
    return latest


def last_attempt(state: dict) -> datetime.datetime | None:
    latest = None
    for entry in repeat_entries(state):
        for lang in LANGS:
            item = entry.get(lang)
            if isinstance(item, dict) and item.get("status") in {"sending", "sent"}:
                moment = parse_time(item.get("at"))
                if moment and (latest is None or moment > latest):
                    latest = moment
    return latest


def repeat_lang_done(entry: dict, lang: str) -> bool:
    item = entry.get(lang)
    return isinstance(item, dict) and item.get("status") in DONE | {"failed"}


def cyprus_today(now: datetime.datetime | None = None) -> datetime.date:
    now = now or tg.utcnow()
    return now.astimezone(ZoneInfo("Asia/Nicosia")).date()


def run(
    queue, excluded, guides, state, normal, *,
    now: datetime.datetime,
    today: datetime.date,
    token: str,
    dry_run: bool,
    base: str,
    page_get,
    send,
    log,
    save,
    reload_state=None,
    post_now: bool = False,
    channels: dict | None = None,
    root: str = ROOT,
) -> int:
    channels = channels or tg.resolve_channels()
    log("TELEGRAM_BOT_TOKEN is " + ("configured" if token else "not set") + " (value not printed).")
    local = now.astimezone(ZoneInfo("Asia/Nicosia"))
    entries = repeat_entries(state)

    def build(guide, lang):
        return silent(tg.build_post(guide, lang, base, root, channels))

    if dry_run:
        slot = slot_key(local)
        log(f"DRY RUN: open slot now: {slot or 'none (before 10:00 Cyprus time)'}")
        order = ranked(queue, excluded, guides, state, normal, root)
        shown_count = 0
        for index, slug, shown in order:
            entry = next(e for e in queue if e["slug"] == slug)
            until = entry.get("valid_until")
            flags = []
            if until and today > datetime.date.fromisoformat(until):
                flags.append(f"expired {until}")
            if shown is not None and now - shown < REPEAT_GAP:
                flags.append("shown less than 14 days ago")
            for lang in languages(guides[slug], root):
                post = build(guides[slug], lang)
                log(f"DRY RUN slug={slug} lang={lang} channel={post['chat_id']} url={post['url']} "
                    f"silent={post['disable_notification']} last_shown={tg.stamp(shown) if shown else '-'}"
                    + (f" ({', '.join(flags)})" if flags else ""))
            shown_count += 1
            if shown_count >= 5:
                break
        log("DRY RUN: nothing was sent and the state file was not changed.")
        return 0

    if not token:
        log("::notice title=Telegram::TELEGRAM_BOT_TOKEN is not set, so nothing was posted. The state file was not changed.")
        return 0

    # Finish a guide whose other channel is still open (for example the run
    # stopped after one channel), without starting a new slot.
    current = None
    if entries:
        last = entries[-1]
        guide = guides.get(last.get("slug"))
        if guide is not None and any(
            lang in last and not repeat_lang_done(last, lang) for lang in languages(guide, root)
        ):
            current = last
    if current is None:
        if post_now:
            if entries:
                log("Telegram backlog: the manual first post was already made; nothing is posted this run.")
                return 0
            slot = "manual-" + tg.stamp(now)
        else:
            slot = slot_key(local)
            if slot is None:
                log("Telegram backlog: before 10:00 Cyprus time; nothing is posted this run.")
                return 0
            if any(entry.get("slot") == slot for entry in entries):
                log(f"Telegram backlog: slot {slot} already had its guide; nothing is posted this run.")
                return 0
        last = last_attempt(state)
        if last is not None and now - last < MIN_GAP:
            log("Telegram backlog: the previous guide went out less than 50 min ago; waiting.")
            return 0
        if reload_state is not None:
            try:
                reload_state()
            except Exception as exc:
                log(f"Could not refresh Telegram backlog state: {tg.redact(str(exc), token)}")
            entries = repeat_entries(state)
            if (post_now and entries) or any(entry.get("slot") == slot for entry in entries):
                log("Telegram backlog: another run handled this slot meanwhile; nothing is posted this run.")
                return 0
            normal = load_normal_state()
        chosen = None
        for index, slug, shown in ranked(queue, excluded, guides, state, normal, root):
            entry = next(e for e in queue if e["slug"] == slug)
            until = entry.get("valid_until")
            if until and today > datetime.date.fromisoformat(until):
                log(f"skip slug={slug}: dated guide, useful only until {until}")
                continue
            if shown is not None and now - shown < REPEAT_GAP:
                continue
            guide = guides[slug]
            todo = languages(guide, root)
            problems = {lang: page_problem(lang, guide, base, page_get, root) for lang in todo}
            good = [lang for lang in todo if not problems[lang]]
            if len(good) < len(todo) or not good:
                log(f"::warning title=Telegram::{slug} skipped: " + "; ".join(f"{l}: {problems[l]}" for l in todo if problems[l]))
            if len(good) < 2:
                # Queue rule: live and indexable in both languages.
                continue
            chosen = (slug, guide, good)
            break
        if chosen is None:
            log("Telegram backlog: no guide is eligible now (14-day gap, dated or not live); nothing is posted.")
            return 0
        slug, guide, good = chosen
        current = {"slug": slug, "slot": slot, "at": tg.stamp(now)}
        for lang in good:
            current[lang] = {"status": "pending"}
        entries.append(current)

    slug = current["slug"]
    guide = guides.get(slug)
    if guide is None:
        log(f"::warning title=Telegram::{slug} is no longer in the guides; left as is.")
        return 0
    sent = failed = 0
    for lang in LANGS:
        item = current.get(lang)
        if not isinstance(item, dict) or item.get("status") != "pending":
            continue
        # Record the attempt before sending, so it is never sent twice.
        current[lang] = {"at": tg.stamp(now), "status": "sending"}
        try:
            save()
        except SystemExit as exc:
            log(f"::error title=Telegram::could not save the Telegram backlog state before sending: {tg.redact(str(exc), token)}")
            return 1
        post = build(guide, lang)
        ok, info = send(post)
        info = tg.redact(info, token)
        if not ok:
            failed += 1
            current[lang] = {"at": tg.stamp(now), "status": "failed" if definite_failure(info) else "sending"}
            log(f"::error title=Telegram::{slug} [{lang}] to {post['chat_id']} failed: {info}")
        else:
            sent += 1
            current[lang] = {"at": tg.stamp(now), "status": "sent", "message_id": str(info or "")}
            log(f"sent repeat slug={slug} lang={lang} https://t.me/{post['chat_id'].lstrip('@')}/{info or '-'}")
        try:
            save()
        except SystemExit as exc:
            log(f"::warning title=Telegram::state not saved yet: {tg.redact(str(exc), token)}")
    log(f"Telegram backlog: guide {slug} (slot {current.get('slot')}): sent {sent}, failed {failed}.")
    return 1 if failed else 0


def definite_failure(info: str) -> bool:
    text = (info or "").lower()
    return any(word in text for word in (
        "chat not found", "bot is not a member", "not enough rights", "bot was kicked",
        "unauthorized", "chat_id is empty", "have no rights",
    ))


def repeated(state: dict, slug: str) -> bool:
    """True when this backlog already sent (or tried to send) the guide."""
    for entry in repeat_entries(state):
        if entry.get("slug") != slug:
            continue
        if any(isinstance(entry.get(lang), dict) and entry[lang].get("status") in {"sending", "sent"} for lang in LANGS):
            return True
    return False


def ranked(queue, excluded, guides, state, normal, root: str = ROOT):
    """Guides not yet repeated by this backlog first, in queue order (New Year and
    January first); then the repeated guides, the one shown longest ago first."""
    epoch = datetime.datetime.min.replace(tzinfo=datetime.timezone.utc)
    items = []
    for index, entry in enumerate(queue):
        slug = entry["slug"]
        if slug in excluded or guides.get(slug) is None:
            continue
        if len(languages(guides[slug], root)) < 2:
            continue
        shown = last_shown(state, normal, slug)
        items.append((index, slug, shown))
    items.sort(key=lambda item: (1, item[2] or epoch, item[0]) if repeated(state, item[1]) else (0, epoch, item[0]))
    return items


def _git(args, check=True):
    result = subprocess.run(args, cwd=ROOT, text=True, capture_output=True)
    if check and result.returncode != 0:
        raise SystemExit(f"git {' '.join(args[1:])} failed: {(result.stderr or result.stdout).strip()}")
    return result


def merge_repeat(local: dict, other: dict) -> bool:
    """Union of repeat entries, matched by slot and slug; per channel, a final status wins over sending/pending."""
    changed = False
    mine = repeat_entries(local)
    for entry in other.get("repeat") or []:
        if not isinstance(entry, dict):
            continue
        match = next((m for m in mine if m.get("slot") == entry.get("slot") and m.get("slug") == entry.get("slug")), None)
        if match is None:
            mine.append(json.loads(json.dumps(entry)))
            changed = True
            continue
        for lang in LANGS:
            theirs = entry.get(lang)
            ours = match.get(lang)
            if isinstance(theirs, dict) and (not isinstance(ours, dict) or (
                ours.get("status") in {"sending", "pending"} and theirs.get("status") not in {"sending", "pending"}
            )):
                match[lang] = theirs
                changed = True
    return changed


def merge_into(path: str, other: dict) -> None:
    local = load_state(path)
    if merge_repeat(local, other):
        save_state(path, local)


def sync_from_remote(path: str, log=print) -> None:
    fetched = _git(["git", "fetch", "-q", "origin", "main"], check=False)
    if fetched.returncode != 0:
        log("Could not fetch origin/main; using the checked-out state.")
        return
    shown = _git(["git", "show", f"origin/main:{STATE_REL}"], check=False)
    if shown.returncode != 0:
        return
    try:
        remote = json.loads(shown.stdout or "{}")
    except json.JSONDecodeError:
        return
    merge_into(path, remote)


def commit_and_push(path: str, sleep=time.sleep) -> None:
    """Commit only the backlog state file and push to main, rebasing and retrying."""
    _git(["git", "config", "user.name", "mycytax-telegram[bot]"])
    _git(["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"])
    for attempt in range(1, 7):
        _git(["git", "add", "--", STATE_REL])
        diff = _git(["git", "diff", "--cached", "--quiet", "--", STATE_REL], check=False)
        if diff.returncode == 1:
            _git(["git", "commit", "-q", "-m", COMMIT_MESSAGE, "--", STATE_REL])
        push = _git(["git", "push", "-q", "origin", "HEAD:main"], check=False)
        if push.returncode == 0:
            return
        print(f"Push failed ({attempt}/6); rebasing onto origin/main.", flush=True)
        _git(["git", "fetch", "-q", "origin", "main"], check=False)
        pull = _git(["git", "pull", "--rebase", "-q", "origin", "main"], check=False)
        if pull.returncode != 0:
            conflicts = (_git(["git", "diff", "--name-only", "--diff-filter=U"], check=False).stdout or "").split()
            if conflicts and all(name == STATE_REL for name in conflicts):
                merged = empty_state()
                for stage in ("2", "3"):
                    shown = _git(["git", "show", f":{stage}:{STATE_REL}"], check=False)
                    try:
                        merge_repeat(merged, json.loads(shown.stdout or "{}"))
                    except json.JSONDecodeError:
                        pass
                current = load_state(path)
                save_state(path, merged)
                merge_into(path, current)
                _git(["git", "add", "--", STATE_REL])
                _git(["git", "-c", "core.editor=true", "rebase", "--continue"], check=False)
            else:
                _git(["git", "rebase", "--abort"], check=False)
        sleep(min(5 * attempt, 20))
    raise SystemExit("could not push the Telegram backlog state")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Repeat one old MyCyTax guide in Telegram.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--post-now", action="store_true", help="manual first post outside the slots, only if nothing was repeated yet")
    parser.add_argument("--queue", default=DEFAULT_QUEUE)
    parser.add_argument("--state", default=DEFAULT_STATE)
    parser.add_argument("--base", default=os.environ.get("BASE", tg.DEFAULT_BASE))
    args = parser.parse_args(argv)
    dry_run = args.dry_run or tg.env_flag("DRY_RUN")
    post_now = args.post_now or tg.env_flag("POST_NOW")
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    queue, excluded = load_queue(args.queue)
    guides = {guide.slug: guide for guide in tg.load_guides(tg.DEFAULT_GUIDES)}
    push = tg.env_flag("PUSH_STATE") and not dry_run and bool(token)
    if push:
        sync_from_remote(args.state)
    state = load_state(args.state)
    normal = load_normal_state()

    def save():
        save_state(args.state, state)
        if push:
            commit_and_push(args.state)

    def reload_state():
        sync_from_remote(args.state, log=lambda m: None)
        fresh = load_state(args.state)
        merge_repeat(state, fresh)

    now = tg.utcnow()
    return run(
        queue, excluded, guides, state, normal,
        now=now,
        today=cyprus_today(now),
        token=token,
        dry_run=dry_run,
        base=args.base.rstrip("/"),
        page_get=page_get,
        send=lambda payload: tg.send_telegram(token, silent(payload), post=tg.http_post, sleep=time.sleep),
        log=lambda message: print(tg.redact(message, token), flush=True),
        save=save,
        reload_state=reload_state if push else None,
        post_now=post_now,
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit as exc:
        if isinstance(exc.code, int):
            raise
        print(exc.code or exc, file=sys.stderr)
        sys.exit(1)
