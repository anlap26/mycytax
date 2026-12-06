# -*- coding: utf-8 -*-
"""Deeper text for the core calculators: who it is for, extra worked examples, common
mistakes, what to check next, extra FAQ and official source links. Written in deep_en,
deep_ru and deep_el; numbers are written in English format and localised here."""
import re
import html

import deep_en
import deep_ru
import deep_el

HEAD = {
 "en": {"who": "Who this applies to", "ex": "More worked examples", "mistakes": "Common mistakes",
        "next": "Before you rely on the number", "src": "Official sources"},
 "ru": {"who": "Кому подходит этот расчёт", "ex": "Ещё примеры расчёта", "mistakes": "Частые ошибки",
        "next": "Что сделать, прежде чем опираться на цифру", "src": "Официальные источники"},
 "el": {"who": "Σε ποιον απευθύνεται", "ex": "Περισσότερα παραδείγματα", "mistakes": "Συχνά λάθη",
        "next": "Πριν στηριχτείτε στο ποσό", "src": "Επίσημες πηγές"},
}

_NUM = re.compile(r"\d{1,3}(?:,\d{3})+(?:\.\d+)?|\d+\.\d+")

def localize(lang, text):
    """English-format numbers to the page language: 1,319.59 -> 1 319,59 (ru) or 1.319,59 (el)."""
    if lang == "en":
        return text
    def conv(m):
        s = m.group(0)
        thousands, decimal = ("\u00a0", ",") if lang == "ru" else (".", ",")
        s = s.replace(",", "\x00").replace(".", decimal).replace("\x00", thousands)
        return s
    return _NUM.sub(conv, text)

def _loc_obj(lang, obj):
    if isinstance(obj, str):
        return localize(lang, obj)
    if isinstance(obj, (list, tuple)):
        return type(obj)(_loc_obj(lang, x) for x in obj)
    if isinstance(obj, dict):
        return {k: _loc_obj(lang, v) for k, v in obj.items()}
    return obj

_RAW = {"en": deep_en.DEEP, "ru": deep_ru.DEEP_RU, "el": deep_el.DEEP_EL}

def link_label(lang, key):
    if lang == "en":
        return deep_en.LINKS[key][0]
    return (deep_ru.LINKS_RU if lang == "ru" else deep_el.LINKS_EL)[key]

def has_deep(slug):
    return slug in deep_en.DEEP

def get(lang, slug):
    raw = _RAW[lang].get(slug)
    return _loc_obj(lang, raw) if raw else None

def faq_pairs(lang, slug):
    d = get(lang, slug)
    return [tuple(x) for x in d["faq"]] if d else []

def render(lang, slug, esc):
    """HTML of the deeper block. esc is the page's HTML escaper."""
    d = get(lang, slug)
    if not d:
        return ""
    h = HEAD[lang]
    out = [f'<section class="body deep"><h2>{esc(h["who"])}</h2><p>{esc(d["who"])}</p>']
    out.append(f'<h2>{esc(h["ex"])}</h2>')
    for title, text in d["ex"]:
        out.append(f"<h3>{esc(title)}</h3><p>{esc(text)}</p>")
    out.append(f'<h2>{esc(h["mistakes"])}</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in d["mistakes"]) + "</ul>")
    out.append(f'<h2>{esc(h["next"])}</h2><ul>' + "".join(f"<li>{esc(x)}</li>" for x in d["next"]) + "</ul>")
    links = "".join(
        f'<li><a href="{esc(deep_en.LINKS[k][1])}" rel="noopener nofollow" target="_blank">{esc(link_label(lang, k))}</a></li>'
        for k in d["src"])
    extra = f'<p>{esc(d["src_text"])}</p>' if d.get("src_text") else ""
    out.append(f'<h2>{esc(h["src"])}</h2><ul>{links}</ul>{extra}</section>')
    return "".join(out)
