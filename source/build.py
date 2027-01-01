# -*- coding: utf-8 -*-
"""MyCyTax static generator. English, Russian and Greek.

    BASE=https://mycytax.com python3 source/build.py

The custom domain is mycytax.com. BASE is the origin with no trailing slash.
The path inside BASE becomes the link prefix. No trailing slash.
"""
import datetime, html, io, json, os, re, shutil, struct, subprocess, urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlparse
import seo_blocks

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
BASE = os.environ.get("BASE", "https://mycytax.com").rstrip("/")
OUT = os.environ.get("OUT", ROOT)
PREFIX = urlparse(BASE).path.rstrip("/")
TODAY = "2026-11-13"
SITE = "MyCyTax"
ADSENSE = '<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-1547877294743851" crossorigin="anonymous"></script>'
ADS_TXT = "google.com, pub-1547877294743851, DIRECT, f08c47fec0942fa0\n"
EMAIL = "info@mycytax.com"
# Every lead, contact and listing form posts here. The public contact address stays EMAIL.
LEADS_EMAIL = "2877novosti@gmail.com"
PUBLISHER = "Anna"
CYNEWS = "https://cynews24.net/"
CYNEWS_SITEMAP = "https://cynews24.net/news-sitemap.xml"
CYNEWS_TIMEOUT = 5
_CYNEWS_NS = {
    "sm": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "news": "http://www.google.com/schemas/sitemap-news/0.9",
}
# None for a language means the build-time fetch failed or returned nothing.
# The page then links to that language's CyNews24 home instead of headlines.
CYNEWS_HEADLINES = {lang: None for lang in ("en", "ru", "el")}
_MISSING = object()
TG_RU = "https://t.me/mycytax"
TG_EN = "https://t.me/mycytaxen"
IG = "https://www.instagram.com/mycytax/"
LANGS = ["en", "ru", "el"]
OG_LOCALE = {"en": "en_GB", "ru": "ru_RU", "el": "el_GR"}
# Empty strings stay empty. The meta tag and the gtag snippet are omitted until a real value is set.
# indexnow_key is the public IndexNow key: the build writes /<key>.txt containing the key.
def _load_site_config():
    path = os.path.join(HERE, "site.json")
    with open(path, encoding="utf8") as f:
        data = json.load(f)
    if not isinstance(data, dict):
        raise SystemExit(f"{path}: expected an object")
    def pick(key):
        value = data.get(key, "")
        if value is None:
            return ""
        return str(value).strip()
    key = pick("indexnow_key").lower()
    if not re.fullmatch(r"[0-9a-f]{32}", key):
        raise SystemExit(f"{path}: indexnow_key must be 32 hex characters")
    ga = pick("ga4_measurement_id")
    if ga and not re.fullmatch(r"G-[A-Z0-9]+", ga):
        raise SystemExit(f"{path}: ga4_measurement_id must be empty or look like G-XXXX")
    return {"bing_msvalidate": pick("bing_msvalidate"), "ga4_measurement_id": ga, "indexnow_key": key}

SITE_CONFIG = _load_site_config()
BING_MSVALIDATE = SITE_CONFIG["bing_msvalidate"]
GA4_ID = SITE_CONFIG["ga4_measurement_id"]
INDEXNOW_KEY = SITE_CONFIG["indexnow_key"]
# Editable copy lives in source/content/ (one JSON file per guide or page) and is
# loaded below. Calculator logic and the chrome around it stay in this file.
CONTENT = os.path.join(HERE, "content")
GUIDE_DIR = os.path.join(CONTENT, "guides")
PAGE_DIR = os.path.join(CONTENT, "pages")
PAGE_ORDER = ("about", "privacy", "cookies", "terms", "affiliate-disclosure", "editorial-policy")

UI = {
 "en": dict(
    name=SITE, tagline="Cyprus property and tax calculators",
    calcs="Calculators", guides="Guides", foreigners="For foreigners", services="Services", about="About", contact="Contact",
    privacy="Privacy", cookies="Cookies", terms="Terms",
    affiliates="Affiliate links",
    consult="Tax paperwork",
    aff_note="Some buttons on this page are partner links. If you use one and buy, the publisher may earn a commission. Prices on the provider site can change. Nothing here is a recommendation for your own money.",
    home="Home", lang="Language", disclaimer="Not legal or tax advice",
    sources="Sources", faq="Questions", related="Related",
    projects="Our projects",
    project_cynews="CyNews24 — Cyprus news",
    news_h="Latest Cyprus news",
    lead="Need help buying or selling? Contact us",
    read="Read the guide", open="Open calculator",
    ad="Advertisement",
    tg="Follow us on Telegram",
    tg_other="Russian channel",
    tg_short="Telegram",
    ig="MyCyTax on Instagram",
    ig_short="Instagram",
    feed="MyCyTax guides",
    cookie_settings="Cookie settings",
    cookie_accept="Accept",
    cookie_reject="Reject",
    cookie_banner="Cookies stay off until you accept. Before that, Google may count visits anonymously, without cookies.",
    real_estate="Real Estate",
    real_estate_desc="Property guides and tax calculators, and any home or project that is listed for sale.",
    home_h="Cyprus property and tax calculators",
    home_desc="Transfer fees, VAT, capital gains, rental income and a mortgage payment, plus practical guides.",
    home_intro="Work out the Land Registry fee, VAT, stamp duty, capital gains tax, rental tax and a mortgage payment. Every rate on MyCyTax is tied to a source. The publisher is Anna, in Cyprus.",
    list_calcs="Cyprus property calculators, plus non-dom, company or self-employed, purchase costs and a comparison with other countries. Every rate is tied to a source.",
    list_guides="Practical guides to buying, selling, tax residency, non-dom status, moving to Cyprus, companies, treaties, crypto, title deeds, renting, a mortgage, savings, brokers, a VPN, and customs duty and VAT on parcels from outside the EU.",
    contact_t="Contact", contact_d="Write to MyCyTax about buying or selling. The form goes to 2877novosti@gmail.com.",
    contact_i="The publisher is Anna. Email info@mycytax.com, or use the form. The first message through the form asks FormSubmit to send a confirmation email to 2877novosti@gmail.com. Until that link is opened, the form will not deliver. We reply within 24 hours.",
    thanks_t="Thank you", thanks_d="Your message has been sent.",
    thanks_i="Thank you. If this address is already confirmed with FormSubmit, we will reply within 24 hours. If this was the first message, Anna still needs to open the confirmation email before it is delivered."),
 "ru": dict(
    name=SITE, tagline="Калькуляторы недвижимости и налогов Кипра",
    calcs="Калькуляторы", guides="Справочники", foreigners="Иностранцам", services="Услуги", about="О сайте", contact="Контакты",
    privacy="Конфиденциальность", cookies="Файлы cookie", terms="Условия",
    affiliates="Партнёрские ссылки",
    consult="Налоги и документы",
    aff_note="Некоторые кнопки на этой странице — партнёрские ссылки. Если вы по ним оформите услугу, издатель может получить комиссию. Цена провайдера меняется. Это не рекомендация для ваших денег.",
    home="Главная", lang="Язык", disclaimer="Это не юридическая и не налоговая консультация",
    sources="Источники", faq="Вопросы", related="Ещё по теме",
    projects="Наши проекты",
    project_cynews="CyNews24 — новости Кипра",
    news_h="Свежие новости Кипра",
    lead="Нужна помощь с покупкой или продажей? Напишите нам",
    read="Читать справочник", open="Открыть калькулятор",
    ad="Реклама",
    tg="Подписывайтесь на наш Telegram-канал",
    tg_other="Английский канал",
    tg_short="Telegram",
    ig="MyCyTax в Instagram",
    ig_short="Instagram",
    feed="Справочники MyCyTax",
    cookie_settings="Настройки cookie",
    cookie_accept="Принять",
    cookie_reject="Отклонить",
    cookie_banner="Cookie выключены, пока вы не согласитесь. До этого Google может анонимно считать визиты без cookie.",
    real_estate="Недвижимость",
    real_estate_desc="Справочники по недвижимости и налоговые калькуляторы, а также объявления о продаже, если они опубликованы.",
    home_h="Калькуляторы недвижимости и налогов Кипра",
    home_desc="Сборы кадастра, НДС, прирост капитала, аренда и ипотечный платёж, плюс практические справочники.",
    home_intro="Посчитайте сбор Земельного кадастра, НДС, гербовый сбор, налог на прирост капитала, налог с аренды и ипотечный платёж. Каждая ставка на MyCyTax привязана к источнику. Издатель — Анна, Кипр.",
    list_calcs="Калькуляторы по недвижимости Кипра, а также non-dom, компания или самозанятость, расходы на покупку и сравнение с другими странами. Каждая ставка привязана к источнику.",
    list_guides="Практические справочники о покупке, продаже, налоговом резидентстве, статусе non-dom, переезде, компаниях, соглашениях, криптовалюте, титулах, аренде, ипотеке, сбережениях, брокерах, VPN, а также о пошлине и НДС на посылки из-за пределов ЕС.",
    contact_t="Контакты", contact_d="Напишите MyCyTax о покупке или продаже. Форма уходит на 2877novosti@gmail.com.",
    contact_i="Издатель — Анна. Пишите на info@mycytax.com или через форму. Первое сообщение через форму FormSubmit подтверждает письмом на 2877novosti@gmail.com. Пока ссылка не открыта, форма не доставляет заявки. Ответим в течение 24 часов.",
    thanks_t="Спасибо", thanks_d="Сообщение отправлено.",
    thanks_i="Спасибо. Если адрес уже подтверждён в FormSubmit, ответим в течение 24 часов. Если это первое сообщение, Анне ещё нужно открыть письмо подтверждения, прежде чем оно будет доставлено."),
 "el": dict(
    name=SITE, tagline="Υπολογιστές ακινήτων και φόρων Κύπρου",
    calcs="Υπολογιστές", guides="Οδηγοί", foreigners="Για αλλοδαπούς", services="Υπηρεσίες", about="Σχετικά", contact="Επικοινωνία",
    privacy="Απόρρητο", cookies="Cookies", terms="Όροι",
    affiliates="Σύνδεσμοι συνεργατών",
    consult="Φόροι και έγγραφα",
    aff_note="Ορισμένα κουμπιά σε αυτή τη σελίδα είναι σύνδεσμοι συνεργατών. Αν αγοράσετε μέσω αυτών, η εκδότρια μπορεί να λάβει προμήθεια. Η τιμή του παρόχου αλλάζει. Δεν είναι σύσταση για τα δικά σας χρήματα.",
    home="Αρχική", lang="Γλώσσα", disclaimer="Δεν είναι νομική ή φορολογική συμβουλή",
    sources="Πηγές", faq="Ερωτήσεις", related="Σχετικά",
    projects="Τα έργα μας",
    project_cynews="CyNews24 — ειδήσεις Κύπρου",
    news_h="Τελευταία νέα Κύπρου",
    lead="Χρειάζεστε βοήθεια για αγορά ή πώληση; Επικοινωνήστε",
    read="Διαβάστε τον οδηγό", open="Άνοιγμα υπολογιστή",
    ad="Διαφήμιση",
    tg="Ακολουθήστε μας στο Telegram",
    tg_other="Ρωσικό κανάλι",
    tg_short="Telegram",
    ig="Το MyCyTax στο Instagram",
    ig_short="Instagram",
    feed="Οδηγοί MyCyTax",
    cookie_settings="Ρυθμίσεις cookies",
    cookie_accept="Αποδοχή",
    cookie_reject="Απόρριψη",
    cookie_banner="Τα cookies μένουν ανενεργά μέχρι να αποδεχτείτε. Έως τότε η Google μπορεί να μετρά επισκέψεις ανώνυμα, χωρίς cookies.",
    real_estate="Ακίνητα",
    real_estate_desc="Οδηγοί για ακίνητα και φορολογικοί υπολογιστές, και όσες κατοικίες ή έργα έχουν δημοσιευτεί προς πώληση.",
    home_h="Υπολογιστές ακινήτων και φόρων Κύπρου",
    home_desc="Τέλη μεταβίβασης, ΦΠΑ, κεφαλαιουχικά κέρδη, ενοίκιο και δόση δανείου, μαζί με πρακτικούς οδηγούς.",
    home_intro="Υπολογίστε το τέλος του Κτηματολογίου, τον ΦΠΑ, το χαρτόσημο, τον φόρο κεφαλαιουχικών κερδών, τον φόρο ενοικίου και τη δόση στεγαστικού. Κάθε συντελεστής στο MyCyTax δένεται με πηγή. Εκδότρια είναι η Άννα, στην Κύπρο.",
    list_calcs="Υπολογιστές ακινήτων Κύπρου, και ακόμη non-dom, εταιρεία ή αυτοαπασχόληση, κόστος αγοράς και σύγκριση με άλλες χώρες. Κάθε συντελεστής δένεται με πηγή.",
    list_guides="Πρακτικοί οδηγοί για αγορά, πώληση, φορολογική κατοικία, καθεστώς non-dom, μετεγκατάσταση, εταιρείες, συμβάσεις, κρυπτοστοιχεία, τίτλους, ενοικίαση, στεγαστικό, αποταμιεύσεις, χρηματιστές, VPN, καθώς και δασμό και ΦΠΑ στα δέματα από χώρες εκτός ΕΕ.",
    contact_t="Επικοινωνία", contact_d="Γράψτε στο MyCyTax για αγορά ή πώληση. Η φόρμα πηγαίνει στο 2877novosti@gmail.com.",
    contact_i="Εκδότρια είναι η Άννα. Στείλτε email στο info@mycytax.com ή χρησιμοποιήστε τη φόρμα. Το πρώτο μήνυμα μέσω της φόρμας το επιβεβαιώνει το FormSubmit με email στο 2877novosti@gmail.com. Μέχρι να ανοίξει ο σύνδεσμος, η φόρμα δεν παραδίδει αιτήματα. Απαντάμε μέσα σε 24 ώρες.",
    thanks_t="Ευχαριστούμε", thanks_d="Το μήνυμά σας στάλθηκε.",
    thanks_i="Ευχαριστούμε. Αν η διεύθυνση έχει ήδη επιβεβαιωθεί στο FormSubmit, θα απαντήσουμε μέσα σε 24 ώρες. Αν αυτό ήταν το πρώτο μήνυμα, η Άννα πρέπει ακόμη να ανοίξει το email επιβεβαίωσης πριν παραδοθεί."),
}

DISCLAIMER = {
 "en": "Figures on this site are taken from the official and primary sources linked on each page and describe the position as published for 2026. They are general information, not legal, tax or investment advice, and not a quote from the Land Registry or the Tax Department. Rules, reliefs and local fees change, and a transaction can fall outside the ordinary case. Check the linked source, and take advice on your own facts, before you rely on a result.",
 "ru": "Цифры на сайте взяты из официальных и первичных источников, на которые есть ссылки на каждой странице, и описывают правила в том виде, в каком они опубликованы на 2026 год. Это общая информация, а не юридическая, налоговая или инвестиционная консультация и не расчёт Земельного кадастра или Налогового департамента. Правила, льготы и местные сборы меняются, а сделка может не попадать в обычный случай. Прежде чем опираться на результат, сверьтесь с источником по ссылке и получите консультацию по своим фактам.",
 "el": "Τα ποσά σε αυτόν τον ιστότοπο προέρχονται από τις επίσημες και πρωτογενείς πηγές που συνδέονται σε κάθε σελίδα και περιγράφουν όσα έχουν δημοσιευτεί για το 2026. Είναι γενική πληροφόρηση, όχι νομική, φορολογική ή επενδυτική συμβουλή, ούτε βεβαίωση του Κτηματολογίου ή του Τμήματος Φορολογίας. Οι κανόνες, οι απαλλαγές και τα τοπικά τέλη αλλάζουν, και μια συναλλαγή μπορεί να ξεφεύγει από τη συνηθισμένη περίπτωση. Ελέγξτε τη συνδεδεμένη πηγή και ζητήστε συμβουλή για τα δικά σας γεγονότα πριν βασιστείτε σε αποτέλεσμα.",
}

CALC_ORDER = ["net-salary", "transfer-fees", "stamp-duty", "vat", "capital-gains", "rental-yield", "mortgage", "non-dom", "tax-residency", "citizenship-eligibility", "schengen-90-180", "company-or-self-employed", "purchase-costs", "compare-countries"]
CALCS = {
 "transfer-fees": {
    "en": ("Property transfer fees", "Land Registry transfer fees on a Cyprus purchase, including the 50% reduction when VAT is not charged and the exemption when it is."),
    "ru": ("Сборы за переоформление", "Сборы Земельного кадастра при покупке на Кипре, включая снижение на 50%, если НДС не взимается, и освобождение, если взимается."),
    "el": ("Τέλη μεταβίβασης ακινήτου", "Τέλη Κτηματολογίου σε αγορά στην Κύπρο, με μείωση 50% όταν δεν επιβάλλεται ΦΠΑ και απαλλαγή όταν επιβάλλεται."),
 },
 "stamp-duty": {
    "en": ("Stamp duty on a purchase contract", "Cyprus stamp duty is €0 on contracts signed from 1 January 2026 (Law 239(I)/2025). Check a 2025 contract on the old scale, capped at €20,000."),
    "ru": ("Гербовый сбор с договора купли", "Гербовый сбор на Кипре — €0 для договоров с 1 января 2026 года (закон 239(I)/2025). Проверьте договор 2025 года по старой шкале, максимум €20 000."),
    "el": ("Χαρτόσημο συμβολαίου αγοράς", "Το χαρτόσημο είναι €0 σε συμβόλαιο που υπογράφεται από την 1η Ιανουαρίου 2026. Η παλιά κλίμακα ισχύει αν ένα μέρος υπέγραψε έως τις 31 Δεκεμβρίου 2025."),
 },
 "vat": {
    "en": ("VAT on a new property", "Standard VAT is 19%. The 5% rate covers only part of a qualifying primary residence, within the area and value limits."),
    "ru": ("НДС на новое жильё", "Обычная ставка НДС — 19%. Ставка 5% покрывает лишь часть основного жилья, в пределах площади и стоимости."),
    "el": ("ΦΠΑ σε νέα κατοικία", "Ο κανονικός ΦΠΑ είναι 19%. Ο συντελεστής 5% καλύπτει μόνο μέρος κύριας κατοικίας που πληροί τα όρια εμβαδού και αξίας."),
 },
 "capital-gains": {
    "en": ("Capital gains tax", "Free Cyprus capital gains tax calculator: 20% of the indexed gain on a property sale, with the 2026 lifetime exemptions of €30,000, €50,000 or €150,000."),
    "ru": ("Налог на прирост капитала", "Бесплатный калькулятор налога на прирост капитала на Кипре: 20% с прироста при продаже недвижимости, вычеты 2026 года €30 000, €50 000 или €150 000."),
    "el": ("Φόρος κεφαλαιουχικών κερδών", "Φόρος 20% στο κέρδος μετά την τιμαριθμική αναπροσαρμογή, με τις ισόβιες απαλλαγές του νόμου όπως ισχύουν για το 2026."),
 },
 "rental-yield": {
    "en": ("Rental yield and income tax", "Gross yield, the 20% statutory deduction, 2026 income-tax bands and GHS. Defence contribution on rent is nil in 2026."),
    "ru": ("Доходность аренды и подоходный налог", "Валовая доходность, уставные 20%, шкалы подоходного налога 2026 года и ГЕСИ. Сбор на оборону с аренды в 2026 году не взимается."),
    "el": ("Απόδοση ενοικίου και φόρος εισοδήματος", "Μικτή απόδοση, η νόμιμη έκπτωση 20%, οι κλίμακες φόρου εισοδήματος του 2026 και η ΓεΣΥ. Η έκτακτη εισφορά για την άμυνα στο ενοίκιο είναι μηδέν το 2026."),
 },
 "mortgage": {
    "en": ("Mortgage payment", "Monthly payment on a euro loan at a fixed rate. The rate is the one your bank offers. This page does not publish a market rate."),
    "ru": ("Платёж по ипотеке", "Ежемесячный платёж по кредиту в евро при фиксированной ставке. Ставку даёт банк. Рыночную ставку эта страница не публикует."),
    "el": ("Υπολογισμός δόσης στεγαστικού δανείου", "Δωρεάν υπολογιστής δόσης στεγαστικού δανείου: μηνιαία δόση, σύνολο και τόκοι με το επιτόκιο της τράπεζάς σας. Πίνακας δόσεων 2026."),
 },
 "non-dom": {
    "en": ("Non-dom and ordinary tax", "The 2026 income-tax bands are the same either way. The difference is Special Defence Contribution on dividends and interest."),
    "ru": ("Non-dom и обычный налог", "Шкалы подоходного налога 2026 года одинаковы. Разница — специальный взнос на оборону с дивидендов и процентов."),
    "el": ("Non-dom και συνήθης φόρος", "Οι κλίμακες φόρου εισοδήματος του 2026 είναι οι ίδιες. Η διαφορά είναι η έκτακτη εισφορά για την άμυνα σε μερίσματα και τόκους."),
 },
 "company-or-self-employed": {
    "en": ("Company or self-employed", "Corporate tax at 15% and defence contribution on a dividend, plus GESY on that dividend, set beside income tax, Social Insurance, the HRDA levy and GESY on the same profit, for 2026 and 2027."),
    "ru": ("Компания или самозанятость", "Корпоративный налог 15% и взнос на оборону с дивиденда плюс ГЕСИ с этого дивиденда рядом с подоходным налогом, соцстрахованием, сбором HRDA и ГЕСИ с той же прибыли, за 2026 и 2027 годы."),
    "el": ("Εταιρεία ή αυτοαπασχόληση", "Εταιρικός φόρος 15% και έκτακτη εισφορά σε μέρισμα, μαζί με ΓεΣΥ στο μέρισμα, δίπλα στον φόρο εισοδήματος, τις κοινωνικές ασφαλίσεις, το τέλος ΑνΑΔ και το ΓεΣΥ στο ίδιο κέρδος, για το 2026 και το 2027."),
 },
 "purchase-costs": {
    "en": ("Purchase costs", "Transfer fees or VAT, plus stamp duty, on one Cyprus purchase. Lawyer’s fees and agent’s commission are not included."),
    "ru": ("Расходы на покупку", "Сборы за переход или НДС, плюс гербовый сбор, по одной покупке на Кипре. Гонорар юриста и комиссия агента не включены."),
    "el": ("Κόστος αγοράς", "Τέλη μεταβίβασης ή ΦΠΑ, μαζί με χαρτόσημο, σε μία αγορά στην Κύπρο. Αμοιβή δικηγόρου και προμήθεια μεσίτη δεν περιλαμβάνονται."),
 },
 "compare-countries": {
    "en": ("Cyprus and other countries", "One income figure under the Cyprus 2026 bands, the Portugal 2026 scale and UAE personal tax at nil, plus headline company rates."),
    "ru": ("Кипр и другие страны", "Одна сумма дохода по шкалам Кипра 2026 года, шкале Португалии 2026 года и нулевому подоходному налогу ОАЭ, плюс ставки налога на прибыль."),
    "el": ("Κύπρος και άλλες χώρες", "Ένα ποσό εισοδήματος με τις κλίμακες Κύπρου 2026, την κλίμακα Πορτογαλίας 2026 και μηδενικό φόρο εισοδήματος ΗΑΕ, μαζί με εταιρικούς συντελεστές."),
 },
}

# Widget id used by assets/calc.js. Every calculator in CALC_ORDER needs one.
CALC_IDS = {
 "transfer-fees": "transfer",
 "stamp-duty": "stamp",
 "vat": "vat",
 "capital-gains": "cgt",
 "rental-yield": "rental",
 "mortgage": "mortgage",
 "non-dom": "nondom",
 "company-or-self-employed": "company",
 "purchase-costs": "purchase",
 "compare-countries": "compare",
}

import calc_extra
import deep_calc
import home_hub
import faq_data
CALCS.update(calc_extra.CALCS_NEW)
CALC_IDS.update(calc_extra.CALC_IDS_NEW)

# Copy for /embed/ and the box under each calculator. The English powered-by
# line and the English snippet anchor are the backlink text publishers paste.
EMBED = {
 "en": dict(
    footer="Embed calculators",
    h="Free Cyprus tax calculators for your website",
    lede="Paste a calculator into your page. The frame loads from MyCyTax and stays up to date. The link under the frame is a normal link to the full calculator.",
    desc="Embed a free Cyprus tax calculator on your site. Transfer fees, VAT, stamp duty, capital gains, rent, mortgage and more, each with a link to MyCyTax.",
    box_h="Embed this calculator",
    box_p="Copy this code. The link sits outside the frame, so a reader on your site can open the full calculator.",
    copy="Copy code",
    copied="Copied",
    sizes="Width and height",
    narrow="Narrow",
    medium="Medium",
    wide="Full width",
    powered="Powered by MyCyTax — Cyprus tax calculators",
    anchor="Calculator by MyCyTax",
    preview="Preview embed",
 ),
 "ru": dict(
    footer="Калькуляторы для сайта",
    h="Бесплатные калькуляторы налогов Кипра для вашего сайта",
    lede="Вставьте калькулятор на свою страницу. Рамка открывается с MyCyTax и обновляется вместе с сайтом. Ссылка под рамкой — обычная ссылка на полный калькулятор.",
    desc="Встройте бесплатный калькулятор налогов Кипра на свой сайт. Сборы, НДС, гербовый сбор, прирост капитала, аренда, ипотека и другие, со ссылкой на MyCyTax.",
    box_h="Встроить этот калькулятор",
    box_p="Скопируйте этот код. Ссылка стоит снаружи рамки, чтобы читатель с вашего сайта открыл полный калькулятор.",
    copy="Скопировать код",
    copied="Скопировано",
    sizes="Ширина и высота",
    narrow="Узкий",
    medium="Средний",
    wide="На всю ширину",
    powered="На платформе MyCyTax — калькуляторы налогов Кипра",
    anchor="Калькулятор от MyCyTax",
    preview="Открыть встраиваемую страницу",
 ),
 "el": dict(
    footer="Υπολογιστές για ιστότοπο",
    h="Δωρεάν φορολογικοί υπολογιστές Κύπρου για τον ιστότοπό σας",
    lede="Επικολλήστε έναν υπολογιστή στη σελίδα σας. Το πλαίσιο φορτώνει από το MyCyTax και μένει ενημερωμένο. Ο σύνδεσμος κάτω από το πλαίσιο είναι κανονικός σύνδεσμος προς τον πλήρη υπολογιστή.",
    desc="Ενσωματώστε έναν δωρεάν φορολογικό υπολογιστή Κύπρου στον ιστότοπό σας. Τέλη, ΦΠΑ, χαρτόσημο, κεφαλαιουχικά κέρδη, ενοίκιο, δόση και άλλα, με σύνδεσμο στο MyCyTax.",
    box_h="Ενσωματώστε αυτόν τον υπολογιστή",
    box_p="Αντιγράψτε αυτόν τον κώδικα. Ο σύνδεσμος είναι έξω από το πλαίσιο, ώστε ο αναγνώστης στον ιστότοπό σας να ανοίξει τον πλήρη υπολογιστή.",
    copy="Αντιγραφή κώδικα",
    copied="Αντιγράφηκε",
    sizes="Πλάτος και ύψος",
    narrow="Στενό",
    medium="Μεσαίο",
    wide="Πλήρες πλάτος",
    powered="Με την υποστήριξη του MyCyTax — φορολογικοί υπολογιστές Κύπρου",
    anchor="Υπολογιστής από τη MyCyTax",
    preview="Προεπισκόπηση ενσωμάτωσης",
 ),
}
# Default snippet is the middle preset. Narrow and full width are the other two.
EMBED_PRESETS = (("400", "1100", "narrow"), ("680", "1280", "medium"), ("100%", "1480", "wide"))

def e(s):
    return html.escape(s if s is not None else "", quote=True)

def loc(lang, path):
    """English lives at the root. Russian and Greek live under /ru and /el."""
    if not path.startswith("/"):
        path = "/" + path
    if lang == "en":
        return path
    if path == "/":
        return f"/{lang}/"
    return f"/{lang}{path}"

def href(path):
    if not path.startswith("/"):
        path = "/" + path
    return f"{PREFIX}{path}" if PREFIX else path

def absu(path):
    return BASE + path

# Russian is required. English and Greek are optional: a missing translation falls
# back to the Russian text, and that language version is marked noindex.
_TR = dict(zip("абвгдеёзийклмнопрстуфхыэ", "abvgdeezijklmnoprstufhye")) | {"ж":"zh","ц":"ts","ч":"ch","ш":"sh","щ":"sch","ю":"yu","я":"ya","ъ":"","ь":""}

def _clean(v):
    if v is None:
        return ""
    if isinstance(v, str):
        return v.replace("\r\n", "\n").replace("\r", "\n").strip()
    return v

def _seq(v):
    if isinstance(v, bool) or v is None or v == "":
        return None
    try:
        return int(v)
    except (TypeError, ValueError):
        return None

def slugify(v):
    """Latin page address. Used when a new guide leaves the address field empty."""
    v = "".join(_TR.get(ch, ch) for ch in str(v).lower())
    return re.sub(r"-+", "-", re.sub(r"[^a-z0-9]+", "-", v)).strip("-")[:70].strip("-")

# A published address may be one segment or a hub plus one child, so a handbook
# can live at /guides/resident-handbook/tic/ without a second generator.
GUIDE_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*(?:/[a-z0-9]+(?:-[a-z0-9]+)*)?$")

def guide_address(raw, stem, title):
    """Keep a valid slug, including one slash. Otherwise derive one."""
    raw = _clean(raw)
    if raw and GUIDE_SLUG_RE.fullmatch(raw):
        return raw
    return slugify(raw or stem) or slugify(title)

def _guide_ok(block):
    return bool(_clean(block.get("title")) and _clean(block.get("description")) and _clean(block.get("body")))

def guide_markdown(block):
    """Rebuild the markdown the existing parser expects, from CMS fields."""
    parts = [_clean(block.get("body"))]
    faqs = []
    for item in block.get("faq") or []:
        if not isinstance(item, dict):
            continue
        q = _clean(item.get("q"))
        a = _clean(item.get("a"))
        if q or a:
            faqs.append((q, a))
    if faqs:
        chunk = ["## FAQ"]
        for q, a in faqs:
            chunk.append(f"### {q}")
            if a:
                chunk.append(a)
        parts.append("\n\n".join(chunk))
    src_lines = []
    for item in block.get("sources") or []:
        if not isinstance(item, dict):
            continue
        url = _clean(item.get("url"))
        name = _clean(item.get("name")) or url
        if url:
            src_lines.append(f"- [{name}]({url})")
    if src_lines:
        parts.append("## Sources\n\n" + "\n".join(src_lines))
    return "\n\n".join(p for p in parts if p)

def load_guides():
    if not os.path.isdir(GUIDE_DIR):
        raise SystemExit(f"missing {GUIDE_DIR}")
    out = []
    for fn in sorted(os.listdir(GUIDE_DIR)):
        if not fn.endswith(".json"):
            continue
        path = os.path.join(GUIDE_DIR, fn)
        with open(path, encoding="utf8") as f:
            d = json.load(f)
        stem = os.path.splitext(fn)[0]
        ru = d.get("ru") if isinstance(d.get("ru"), dict) else {}
        # Page address: the slug field, else the file name, else the Russian title.
        slug = guide_address(d.get("slug"), stem, ru.get("title", ""))
        if not slug:
            raise SystemExit(f"{path}: cannot make a page address (slug)")
        if not _guide_ok(ru):
            raise SystemExit(f"{path}: Russian title, description and text are required")
        g = {"slug": slug, "seq": _seq(d.get("seq")), "missing": set(), "text": {},
             "image": d.get("image") if isinstance(d.get("image"), dict) else None}
        for lang in LANGS:
            src = d.get(lang) if isinstance(d.get(lang), dict) else {}
            if lang != "ru" and not _guide_ok(src):
                g["missing"].add(lang)
                src = ru
            steps = []
            for item in src.get("howto") or []:
                if not isinstance(item, dict):
                    continue
                name = _clean(item.get("name"))
                text = _clean(item.get("text"))
                if name and text:
                    steps.append({"name": name, "text": text})
            g["text"][lang] = {
                "title": _clean(src.get("title")),
                "description": _clean(src.get("description")),
                "answer": _clean(src.get("answer")),
                "md": guide_markdown(src),
                "howto": steps,
            }
        out.append(g)
    slugs = [g["slug"] for g in out]
    dup = sorted({s for s in slugs if slugs.count(s) > 1})
    if dup:
        raise SystemExit(f"Duplicate guide slugs: {dup}")
    # Guides migrated from the old files keep their original order (seq). New ones follow.
    out.sort(key=lambda g: (g["seq"] is None, g["seq"] if g["seq"] is not None else 0, g["slug"]))
    return out

GUIDES = {g["slug"]: g for g in load_guides()}
GUIDE_ORDER = [g["slug"] for g in sorted(GUIDES.values(), key=lambda g: (g["seq"] is None, g["seq"] if g["seq"] is not None else 0, g["slug"]))]

# Country comparison pages whose text says that the other country's 2026 figures were not
# found on an official page. They stay online for readers who have the link, but they are
# noindex, out of the sitemap, out of the lists and out of the "related" blocks until the
# other country's rates are filled in from an official source. Remove a slug from this set
# once its page has real figures.
THIN_GUIDES = {
    "for-foreigners/cyprus-vs-israel",
    "for-foreigners/cyprus-vs-russia",
    "for-foreigners/cyprus-vs-south-africa",
}
# Net pay by gross amount: pages that differ from one another mainly by the figures in the
# table. Kept for readers, but noindex and out of the sitemap while AdSense reviews the
# site. Set to True to index them again.
INDEX_SALARY_AMOUNT_PAGES = False
GUIDE_ORDER_VISIBLE = [x for x in GUIDE_ORDER if x not in THIN_GUIDES]

def load_md(lang, slug):
    t = GUIDES[slug]["text"][lang]
    return {"title": t["title"], "description": t["description"]}, t["md"]

def _paras(v):
    """Paragraphs from a list, or from text with a blank line between paragraphs."""
    if isinstance(v, list):
        out = []
        for item in v:
            if isinstance(item, dict):
                item = item.get("text") or item.get("paragraph") or ""
            s = _clean(item)
            if s:
                out.append(s)
        return out
    text = _clean(v)
    return [" ".join(x.strip() for x in p.split("\n")).strip() for p in re.split(r"\n\s*\n", text) if p.strip()]

def _page_fields(block):
    if not isinstance(block, dict):
        return "", "", []
    title = _clean(block.get("title"))
    desc = _clean(block.get("description"))
    raw = block.get("body") if block.get("body") is not None else block.get("paragraphs")
    return title, desc, _paras(raw)

def load_pages():
    pages = {}
    for slug in PAGE_ORDER:
        path = os.path.join(PAGE_DIR, slug + ".json")
        if not os.path.isfile(path):
            raise SystemExit(f"missing {path}")
        with open(path, encoding="utf8") as f:
            d = json.load(f)
        ru = d.get("ru") if isinstance(d.get("ru"), dict) else {}
        title, desc, paras = _page_fields(ru)
        if not (title and desc and paras):
            raise SystemExit(f"{path}: Russian title, description and text are required")
        page = {"missing": set(), "text": {}}
        for lang in LANGS:
            src = d.get(lang) if isinstance(d.get(lang), dict) else {}
            t, ds, ps = _page_fields(src)
            if lang != "ru" and not (t and ds and ps):
                page["missing"].add(lang)
                t, ds, ps = title, desc, paras
            page["text"][lang] = (t, ds, ps)
        pages[slug] = page
    return pages

PAGES = load_pages()
PARTNERS_PATH = os.path.join(HERE, "partners.json")
PARTNER_HEADING = {
    "en": "Useful services",
    "ru": "Полезные сервисы",
    "el": "Χρήσιμες υπηρεσίες",
}
PARTNER_DISCLOSURE = {
    "en": "Some links may be partner links; this does not change the price for you.",
    "ru": "Некоторые ссылки могут быть партнёрскими; для вас цена от этого не меняется.",
    "el": "Ορισμένοι σύνδεσμοι μπορεί να είναι σύνδεσμοι συνεργατών· αυτό δεν αλλάζει την τιμή για εσάς.",
}

def _https(url):
    url = _clean(url)
    if url.startswith("https://") and not any(ch.isspace() for ch in url):
        return url
    return ""

def load_partners(path=None):
    path = path or PARTNERS_PATH
    if not os.path.isfile(path):
        raise SystemExit(f"missing {path}")
    with open(path, encoding="utf8") as f:
        data = json.load(f)
    if not isinstance(data, dict) or not isinstance(data.get("partners"), list):
        raise SystemExit(f"{path}: expected an object with a partners list")
    return data

def partner_href(partner):
    """Use affiliate_url when it is a non-empty https link. Otherwise use url.

    A non-empty affiliate_url that is not https is ignored, so a bad paste
    cannot replace the public homepage and is never written into the page.
    """
    if not isinstance(partner, dict):
        return ""
    affiliate = _clean(partner.get("affiliate_url"))
    if affiliate:
        safe = _https(affiliate)
        if safe:
            return safe
    return _https(partner.get("url"))

def _partner_text(data, key, lang, fallback):
    block = data.get(key) if isinstance(data, dict) and isinstance(data.get(key), dict) else {}
    return _clean(block.get(lang)) or _clean(block.get("en")) or fallback.get(lang, "")

def _partner_description(partner, lang):
    desc = partner.get("description") if isinstance(partner.get("description"), dict) else {}
    return _clean(desc.get(lang)) or _clean(desc.get("en")) or _clean(desc.get("ru"))

PARTNERS = load_partners()

# Partner buttons on the new guides and under calculators. One file holds every URL.
# Placeholders (#AFFILIATE_…) stay until the owner pastes an https link.
AFFILIATES_PATH = os.path.join(HERE, "static", "affiliates.js")
AFFILIATE_KEYS = (
    "nordvpn", "surfshark", "proton", "ledger", "trezor", "binance", "bybit",
    "interactivebrokers", "genki", "semrush", "amazon", "temu",
)
_AFFILIATE_PLACEHOLDER = re.compile(r"^#(?:AFFILIATE_[A-Z0-9]+|TREZOR_AFFILIATE_URL)$")
# The one central Trezor value. Placeholder until the partner URL is pasted into
# window.TREZOR_AFFILIATE_URL in source/static/affiliates.js. Every Trezor
# slot stays hidden while the value is the placeholder.
TREZOR_PLACEHOLDER = "#TREZOR_AFFILIATE_URL"
AFF_REL = "nofollow sponsored noopener"

def _affiliate_url_ok(url):
    if not isinstance(url, str) or any(ch.isspace() for ch in url):
        return False
    if _AFFILIATE_PLACEHOLDER.fullmatch(url):
        return True
    return url.startswith("https://")

def load_affiliates(path=None):
    path = path or AFFILIATES_PATH
    if not os.path.isfile(path):
        raise SystemExit(f"missing {path}")
    with open(path, encoding="utf8") as f:
        text = f.read()
    m = re.search(r"MYCYTAX_AFFILIATES\s*=\s*(\{.*?\})\s*;", text, re.S)
    if not m:
        raise SystemExit(f"{path}: expected window.MYCYTAX_AFFILIATES = {{...}};")
    try:
        data = json.loads(m.group(1))
    except json.JSONDecodeError as exc:
        raise SystemExit(f"{path}: {exc}")
    if not isinstance(data, dict):
        raise SystemExit(f"{path}: expected an object of partner links")
    tz = re.search(r'window\.TREZOR_AFFILIATE_URL\s*=\s*"([^"]*)"\s*;', text)
    if not tz:
        raise SystemExit(f'{path}: expected window.TREZOR_AFFILIATE_URL = "...";')
    if "trezor" in data:
        raise SystemExit(f"{path}: set the Trezor link only in window.TREZOR_AFFILIATE_URL")
    data["trezor"] = tz.group(1)
    missing = [key for key in AFFILIATE_KEYS if key not in data]
    if missing:
        raise SystemExit(f"{path}: missing keys: {', '.join(missing)}")
    for key, url in data.items():
        if not re.fullmatch(r"[a-z0-9]+", str(key)) or not _affiliate_url_ok(url):
            raise SystemExit(
                f"{path}: {key} must be an https:// link or a #AFFILIATE_ placeholder"
            )
    return data

AFFILIATES = load_affiliates()

def affiliate_href(key, data=None):
    data = AFFILIATES if data is None else data
    url = data.get(key) if isinstance(data, dict) else ""
    return url if _affiliate_url_ok(url) else ""

def amazon_search_url(query, data=None):
    """Amazon.de search URL. The tag is read from the amazon entry. No product codes."""
    from urllib.parse import parse_qs, quote, urlparse
    query = _clean(query)
    base = affiliate_href("amazon", data)
    if not query or not base:
        return ""
    parsed = urlparse(base)
    tags = parse_qs(parsed.query).get("tag") or []
    tag = tags[0] if tags else ""
    if not tag or parsed.scheme != "https" or not parsed.netloc:
        return ""
    origin = f"{parsed.scheme}://{parsed.netloc}"
    return origin + "/s?k=" + quote(query, safe="") + "&tag=" + quote(tag, safe="")

def amazon_links(items):
    """One box of Amazon search buttons. items are (label, query) pairs."""
    buttons = []
    for label, query in items:
        label = _clean(label)
        url = amazon_search_url(query)
        if not label or not url:
            continue
        buttons.append(
            f'<a class="aff-btn" data-amazon-search="{e(query)}" href="{e(url)}" '
            f'rel="sponsored nofollow noopener" target="_blank">{e(label)}</a>'
        )
    if not buttons:
        return ""
    return '<aside class="aff-offer aff-amazon">' + "".join(buttons) + "</aside>\n"

def trezor_slot_attrs(url):
    """Marks a Trezor block so the page script can show it once the URL is real.
    It is hidden while the central value is still the placeholder."""
    hidden = "" if isinstance(url, str) and url.startswith("https://") else " hidden"
    return f' data-affiliate-slot="trezor"{hidden}'

def affiliate_offer(key, label, note="", data=None):
    """Highlighted partner button. Empty when the key has no safe URL."""
    url = affiliate_href(key, data)
    label = _clean(label)
    if not url or not label:
        return ""
    note = _clean(note)
    note_html = f"<p>{inline(note)}</p>" if note else ""
    slot = "<!-- TREZOR_AFFILIATE_SLOT -->" if key == "trezor" else ""
    attrs = trezor_slot_attrs(url) if key == "trezor" else ""
    return (
        f'{slot}<aside class="aff-offer"{attrs}>{note_html}'
        f'<a class="aff-btn" data-affiliate="{e(key)}" href="{e(url)}" '
        f'rel="{AFF_REL}" target="_blank">{e(label)}</a></aside>\n'
    )

def affiliate_disclosure(lang):
    u = UI[lang]
    return (
        f'<p class="aff-disclosure">{e(u["aff_note"])} '
        f'<a href="{href(loc(lang, "/affiliate-disclosure/"))}">{e(u["affiliates"])}</a>.</p>\n'
    )

TREZOR_BOX = {
 "en": (
    "Keep your crypto safe: Trezor Safe 7 hardware wallet",
    "A hardware wallet keeps the keys on the device rather than on an exchange. The coin can still fall in price. This does not change the tax on a disposal, and it is not advice to buy a coin.",
    "Trezor Safe 7",
 ),
 "ru": (
    "Храните криптовалюту безопасно: аппаратный кошелёк Trezor Safe 7",
    "Аппаратный кошелёк держит ключи на устройстве, а не на бирже. Монета всё равно может подешеветь. Это не меняет налог на распоряжение и не является советом купить монету.",
    "Trezor Safe 7",
 ),
 "el": (
    "Κρατήστε τα κρυπτοστοιχεία σας ασφαλή: hardware πορτοφόλι Trezor Safe 7",
    "Ένα hardware πορτοφόλι κρατά τα κλειδιά στη συσκευή, όχι σε ανταλλακτήριο. Το νόμισμα μπορεί και πάλι να χάσει τιμή. Αυτό δεν αλλάζει τον φόρο σε μια διάθεση και δεν είναι συμβουλή να αγοράσετε νόμισμα.",
    "Trezor Safe 7",
 ),
}

def trezor_box(lang):
    """Recommendation on the crypto-tax pages. The URL stays in affiliates.js."""
    url = affiliate_href("trezor")
    text = TREZOR_BOX.get(lang) or TREZOR_BOX["en"]
    if not url:
        return ""
    title, note, button = text
    u = UI[lang]
    return (
        f'<!-- TREZOR_AFFILIATE_SLOT -->'
        f'<aside class="aff-offer"{trezor_slot_attrs(url)}>'
        f"<h2>{e(title)}</h2><p>{e(note)}</p>"
        f'<a class="aff-btn" data-affiliate="trezor" href="{e(url)}" '
        f'rel="sponsored nofollow noopener" target="_blank">{e(button)}</a>'
        f'<p class="aff-disclosure">{e(u["aff_note"])} '
        f'<a href="{href(loc(lang, "/affiliate-disclosure/"))}">{e(u["affiliates"])}</a>.</p>'
        f"</aside>\n"
    )

def affiliate_runtime():
    """Re-read the one config file in the browser, so a replaced link wins."""
    return (
        f'<script src="{href("/assets/js/affiliates.js")}"></script>'
        "<script>(function(){"
        "var map=window.MYCYTAX_AFFILIATES||{};"
        'document.querySelectorAll("[data-affiliate]").forEach(function(a){'
        'var url=map[a.getAttribute("data-affiliate")];'
        'if(typeof url!=="string")return;'
        'if(url.indexOf("https://")===0||url.indexOf("#AFFILIATE_")===0||url==="#TREZOR_AFFILIATE_URL"){a.href=url;}'
        'var slot=a.closest("[data-affiliate-slot]");'
        'if(slot){slot.hidden=url.indexOf("https://")!==0;}'
        "});"
        'if(typeof window.MYCYTAX_AMAZON_SEARCH==="function"){'
        'document.querySelectorAll("[data-amazon-search]").forEach(function(a){'
        'a.href=window.MYCYTAX_AMAZON_SEARCH(a.getAttribute("data-amazon-search"));'
        "});}"
        "})();</script>\n"
    )

def partners_block(lang, kind, slug, data=None):
    """Small partner box. Empty when no partner lists this guide or calculator."""
    data = PARTNERS if data is None else data
    if not isinstance(data, dict):
        return ""
    page = f"{kind}/{slug}"
    items = []
    for partner in data.get("partners") or []:
        if not isinstance(partner, dict):
            continue
        pages = partner.get("applies_to") or []
        if page not in pages:
            continue
        url = partner_href(partner)
        name = _clean(partner.get("name"))
        if not url or not name:
            continue
        desc = _partner_description(partner, lang)
        blurb = f"<p>{e(desc)}</p>" if desc else ""
        items.append(
            f'<li><a href="{e(url)}" rel="sponsored noopener" target="_blank">{e(name)}</a>{blurb}</li>'
        )
    if not items:
        return ""
    heading = _partner_text(data, "heading", lang, PARTNER_HEADING)
    note = _partner_text(data, "disclosure", lang, PARTNER_DISCLOSURE)
    return (
        f'<aside class="partners"><h2>{e(heading)}</h2><ul>{"".join(items)}</ul>'
        f'<p class="partner-note">{e(note)}</p></aside>\n'
    )

def inline(text):
    text = e(text)
    def _link(m):
        label, url = m.group(1), m.group(2)
        # EasyStaff partner link (27 Dec 2026): marked as sponsored.
        if url.startswith("https://easystaff.io/?ref="):
            return f'<a href="{url}" rel="sponsored noopener noreferrer" target="_blank">{label}</a>'
        return f'<a href="{url}">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|/[^\s)]+)\)",
                  _link, text)
    return text

def parse(md):
    """Return html body, faq pairs, source html, and plain word count of the article."""
    faq, sources = [], []
    mode = "body"
    blocks, buf = [], []
    words = []
    table = None
    def flush():
        if buf:
            blocks.append(("p", " ".join(buf).strip()))
            buf.clear()
    def flush_table():
        nonlocal table
        if table:
            blocks.append(("table", table))
            table = None
    for line in md.splitlines():
        s = line.strip()
        if s == "## FAQ":
            flush(); flush_table(); mode = "faq"; continue
        if s == "## Sources":
            flush(); flush_table(); mode = "sources"; continue
        if mode == "sources":
            m = re.match(r"-\s*\[([^\]]+)\]\((https?://[^)]+)\)", s)
            if m:
                sources.append((m.group(1), m.group(2)))
            continue
        if mode == "faq":
            if s.startswith("### "):
                faq.append([s[4:].strip(), []])
            elif s and faq:
                faq[-1][1].append(s)
            continue
        offer = re.fullmatch(r"!!([a-z0-9]+)\|([^|]+?)(?:\|(.*))?$", s)
        if offer:
            flush(); flush_table()
            label = offer.group(2).strip()
            note = (offer.group(3) or "").strip()
            blocks.append(("offer", (offer.group(1), label, note)))
            words.append(label)
            if note:
                words.append(note)
            continue
        if s.startswith("|"):
            flush()
            cells = [c.strip() for c in s.strip().strip("|").split("|")]
            if cells and all(re.fullmatch(r":?-{3,}:?", c or "-") for c in cells):
                continue
            if table is None:
                table = []
            table.append(cells)
            words.append(" ".join(cells))
            continue
        flush_table()
        if not s:
            flush(); continue
        if s.startswith("## "):
            flush(); blocks.append(("h2", s[3:].strip())); continue
        if s.startswith("- "):
            flush(); blocks.append(("li", s[2:].strip())); words.append(s[2:].strip()); continue
        numbered = re.match(r"\d+\.\s+(.*)", s)
        if numbered:
            flush(); blocks.append(("oli", numbered.group(1).strip())); words.append(numbered.group(1).strip()); continue
        buf.append(s)
        words.append(s)
    flush()
    flush_table()
    for q, a in faq:
        words.append(q)
        words.extend(a)
    html_parts = []
    list_tag = None
    def close_list():
        nonlocal list_tag
        if list_tag:
            html_parts.append(f"</{list_tag}>")
            list_tag = None
    i = 0
    nblocks = len(blocks)
    while i < nblocks:
        kind, text = blocks[i]
        if kind == "offer" and text[0] == "amazon":
            close_list()
            group = []
            while i < nblocks and blocks[i][0] == "offer" and blocks[i][1][0] == "amazon":
                _key, label, query = blocks[i][1]
                group.append((label, query or label))
                i += 1
            html_parts.append(amazon_links(group))
            continue
        if kind == "offer":
            close_list()
            html_parts.append(affiliate_offer(text[0], text[1], text[2]))
            i += 1
            continue
        if kind in ("li", "oli"):
            tag = "ul" if kind == "li" else "ol"
            if list_tag != tag:
                close_list()
                html_parts.append(f"<{tag}>")
                list_tag = tag
            html_parts.append(f"<li>{inline(text)}</li>")
            i += 1
            continue
        close_list()
        if kind == "h2":
            html_parts.append(f"<h2>{inline(text)}</h2>")
            words.append(text)
        elif kind == "table":
            rows = text
            head = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            body_rows = []
            for row in rows[1:]:
                body_rows.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
            html_parts.append(
                f'<div class="table-wrap"><table class="compare"><thead><tr>{head}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'
            )
        else:
            html_parts.append(f"<p>{inline(text)}</p>")
        i += 1
    close_list()
    body = "\n".join(html_parts)
    faqs = [(q, " ".join(a)) for q, a in faq]
    src = "".join(f'<li><a href="{e(u)}">{e(n)}</a></li>' for n, u in sources)
    count = len(re.findall(r"\w+", " ".join(words), flags=re.UNICODE))
    return body, faqs, src, count

def css():
    return r'''
:root{--ink:#1c2420;--muted:#5c675f;--line:#e2d9cc;--paper:#f7f3ec;--card:#fffdf9;--pine:#1e3d34;--pine2:#2f6f5e;--copper:#8c4a2f;--sand:#efe6d6}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;color:var(--ink);background:var(--paper);font:17px/1.6 "Segoe UI",system-ui,-apple-system,sans-serif}
a{color:var(--pine2);text-decoration-thickness:1px;text-underline-offset:2px}
a:hover{color:var(--copper)}
img{max-width:100%;height:auto}
.skip{position:absolute;left:-999px;top:0}.skip:focus{left:8px;background:#fff;padding:8px;z-index:9}
.wrap{width:min(1080px,calc(100% - 32px));margin:0 auto}
header.top{background:var(--pine);color:#f4efe6}
header.top a{color:#f4efe6;text-decoration:none}
.bar{display:flex;align-items:center;justify-content:space-between;gap:16px;padding:16px 0}
.logo{font-family:Georgia,"Iowan Old Style",Palatino,serif;font-weight:700;font-size:22px;letter-spacing:-.3px;line-height:1.1}
.logo small{display:block;font-family:"Segoe UI",system-ui,sans-serif;font-weight:500;font-size:12px;letter-spacing:.04em;opacity:.8;margin-top:3px}
nav.main{display:flex;gap:16px;align-items:center;flex-wrap:wrap}
nav.main a{font-size:15px;font-weight:650}
nav.main a[aria-current="page"]{box-shadow:inset 0 -2px 0 #e7c7a4}
.langs a{border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:2px 8px;font-size:13px}
.langs a[aria-current="true"]{background:#f4efe6;color:var(--pine)}
.hero{padding:42px 0 20px}
.hero h1{font-family:Georgia,"Iowan Old Style",Palatino,serif;font-size:clamp(32px,5vw,52px);line-height:1.08;letter-spacing:-.03em;margin:0 0 12px;font-weight:700}
.lede{font-size:19px;color:#2d3832;max-width:68ch}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px 16px 14px;display:flex;flex-direction:column;gap:8px;box-shadow:0 1px 0 rgba(30,61,52,.04)}
.card h2,.card h3{font-family:Georgia,Palatino,serif;font-size:22px;line-height:1.2;margin:0}
.card p{margin:0;color:#314038;font-size:15.5px}
.card .more{margin-top:auto;font-weight:700;font-size:14px}
h2.sec{font-family:Georgia,Palatino,serif;font-size:30px;margin:34px 0 12px}
.page{padding:26px 0 10px}
.page h1{font-family:Georgia,Palatino,serif;font-size:clamp(30px,4vw,44px);line-height:1.12;margin:0 0 8px;letter-spacing:-.02em}
.meta{color:var(--muted);font-size:14px;margin:0 0 16px}
article .body h2{font-family:Georgia,Palatino,serif;font-size:26px;margin:28px 0 8px}
article .body p{margin:0 0 14px;max-width:72ch}
article .body ul,article .body ol{margin:0 0 14px;padding-left:1.2em;max-width:72ch}
article .body li{margin:4px 0}
.table-wrap{overflow-x:auto;max-width:72ch;margin:0 0 16px}
/* Comparison tables on the Europe company guides: on a narrow screen each row becomes a
   small card with the column name above each value, so nothing scrolls sideways. */
@media(max-width:640px){
.table-wrap.stack{overflow-x:visible}
.table-wrap.stack table.compare,.table-wrap.stack tbody,.table-wrap.stack tr,.table-wrap.stack td{display:block;width:100%;box-sizing:border-box}
.table-wrap.stack thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.table-wrap.stack tr{border:1px solid var(--line);border-radius:12px;margin:0 0 12px;padding:6px 10px;background:var(--card)}
.table-wrap.stack td{border-bottom:1px dashed var(--line);padding:6px 0}
.table-wrap.stack td:last-child{border-bottom:0}
.table-wrap.stack td:first-child{font-weight:700}
.table-wrap.stack td[data-label]::before{content:attr(data-label);display:block;font-size:13px;font-weight:700;color:var(--muted);margin-bottom:2px}
}

.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
table.compare caption{caption-side:bottom;text-align:left;color:var(--muted);font-size:14px;padding-top:6px}
table.compare td{font-variant-numeric:tabular-nums}
table.compare{width:100%;border-collapse:collapse;font-size:15px}
table.compare th,table.compare td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line);white-space:normal}
table.compare th{font-weight:700}
.banner{background:#fff6ea;border:1px solid #ecd7bc;border-radius:12px;padding:12px 14px;color:#5a3b22;font-size:14.5px;margin:12px 0 18px}
.answer{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--pine2);border-radius:12px;padding:12px 14px;margin:0 0 16px;max-width:72ch}
.answer h2{font-family:Georgia,Palatino,serif;font-size:18px;line-height:1.3;margin:0 0 6px}
.answer p{margin:0}
.crumbs{font-size:14px;color:var(--muted);margin:0 0 12px}
.crumbs a+a::before,.crumbs a+span::before{content:" / ";color:var(--muted)}
.related{margin:22px 0;max-width:72ch}
.related h2{font-family:Georgia,Palatino,serif;font-size:22px;margin:0 0 8px}
.faq-toc ul{list-style:none;margin:12px 0 0;padding:0;display:flex;flex-wrap:wrap;gap:6px 18px}
.faq-item{margin:0 0 22px}
.faq-item h3{font-size:18px;margin:0 0 6px}
.faq-item p{margin:0 0 6px}
.faq-more{font-size:15px;color:var(--muted)}
.faq-sources li{margin:4px 0}
.related-pages{margin:28px 0;max-width:72ch}
.related-pages h2{font-family:Georgia,Palatino,serif;font-size:22px;margin:0 0 12px}
.related-pages ul{list-style:none;margin:0;padding:0;display:grid;gap:10px}
@media(min-width:640px){.related-pages ul{grid-template-columns:1fr 1fr}}
.related-pages li a{display:block;border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:inherit;background:var(--card)}
.related-pages li a:hover{border-color:var(--pine2)}
.related-pages .rel-title{font-weight:700;color:var(--pine)}
.related-pages .rel-desc{display:block;margin-top:4px;color:var(--muted);font-size:14.5px;line-height:1.4}
.src{background:var(--card);border-left:4px solid var(--pine2);padding:12px 14px;margin:22px 0;border-radius:0 12px 12px 0}
.src h2{margin:0 0 6px;font-size:15px;letter-spacing:.04em;text-transform:uppercase}
.src ul{margin:0;padding-left:18px}
.faq details{border-top:1px solid var(--line);padding:10px 0}
.faq summary{cursor:pointer;font-weight:700}
.calcform{display:grid;gap:12px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px;max-width:720px}
.fld{display:grid;gap:4px;font-weight:650}
.fld input{font:inherit;padding:10px 12px;border:1px solid #d5cbbd;border-radius:10px;background:#fff;width:100%}
.chk{display:flex;gap:8px;align-items:flex-start;font-size:15.5px}
.chk input{width:18px;height:18px;margin-top:3px;flex:none}
fieldset.choices{border:1px solid var(--line);border-radius:12px;margin:0;padding:8px 12px}
button.go,button.send{background:var(--pine);color:#fff;border:0;border-radius:999px;padding:12px 18px;font:inherit;font-weight:700;cursor:pointer;justify-self:start}
button.go:hover,button.send:hover{background:var(--copper)}
table.out{width:100%;border-collapse:collapse;margin-top:8px}
table.out th{text-align:left;font-weight:600;padding:8px 8px 8px 0;vertical-align:top}
table.out td{text-align:right;font-variant-numeric:tabular-nums;padding:8px 0;white-space:nowrap}
table.out td.note{white-space:normal;text-align:left;font-weight:400}
table.out tr{border-bottom:1px solid var(--line)}
/* Company or self-employed results on phones: the long "Year used" value may wrap, and below 480 px the columns get fixed shares so both fit, and the closing note spans the full width. Scoped to this calculator only. */
@media(max-width:480px){#calc[data-calc="company"] table.out{table-layout:fixed}#calc[data-calc="company"] table.out th:first-child{width:56%}#calc[data-calc="company"] table.out td{white-space:normal}
#calc[data-calc="company"] table.out th:empty{display:none}#calc[data-calc="company"] table.out td.note{display:block}}
.result{margin-top:16px;background:#fff;border-radius:16px;padding:8px 16px 16px;border:1px solid var(--line);max-width:720px}
.fine{color:var(--muted);font-size:13px}
.adslot{border:1px dashed #c9bfb0;border-radius:12px;min-height:90px;margin:16px 0;display:flex;align-items:center;justify-content:center;color:#8a8174;font-size:12px;letter-spacing:.08em;text-transform:uppercase;background:transparent}
.adslot:empty{display:none}
form.lead{display:grid;gap:12px;max-width:720px}
.choices{border:1px solid var(--line);border-radius:10px;padding:10px 12px;display:flex;flex-wrap:wrap;gap:8px 16px}
.choices legend{font-weight:700;padding:0 6px}
.cta{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--copper);border-radius:16px;padding:18px 18px 16px;margin:22px 0;max-width:720px}
.cta h2{font-family:Georgia,Palatino,serif;font-size:26px;line-height:1.2;margin:0 0 8px}
.cta p{margin:0 0 14px}
.cta-btns{display:flex;flex-wrap:wrap;gap:10px}
a.go{display:inline-flex;align-items:center;justify-content:center;text-align:center;text-decoration:none;line-height:1.3}
.cta-btns a{flex:1 1 240px}
.consult-cta{border-top-color:var(--pine2)}
.consult-cta h2{font-size:22px}
.fld select{font:inherit;padding:10px 12px;border:1px solid #d5cbbd;border-radius:10px;background:#fff;width:100%}
a.go.alt{background:#fff;color:var(--pine);border:2px solid var(--pine)}
a.go.alt:hover{background:var(--pine);color:#fff}
p.consult{margin:14px 0 0;font-weight:700}
@media(max-width:600px){.cta-btns{flex-direction:column}.cta-btns a{flex-basis:auto}}
@media print {
  header.top, footer, .cookie-banner, .skip, .no-print, .adslot { display:none !important }
  body { background:#fff; color:#000 }
  a { color:inherit; text-decoration:none }
  .print-doc { padding-top:0 }
  .print-doc h1 { font-size:22pt }
}
a.tg-nav{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:999px;background:#229ED9;color:#fff;flex:none}
a.tg-nav:hover{background:#1b86b8;color:#fff}
.tg-mark{width:18px;height:18px;display:block;flex:none}
footer a.tg-foot{display:inline-flex;align-items:center;gap:6px}
footer a.tg-foot .tg-mark{width:16px;height:16px}
a.ig-nav{display:inline-flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:999px;background:#c13584;color:#fff;flex:none}
a.ig-nav:hover{background:#a02b6e;color:#fff}
.ig-mark{width:18px;height:18px;display:block;flex:none}
footer a.ig-foot{display:inline-flex;align-items:center;gap:6px}
footer a.ig-foot .ig-mark{width:16px;height:16px}
.cookie-banner{position:fixed;z-index:20;left:0;right:0;bottom:0;background:var(--card);color:var(--ink);border-top:2px solid var(--copper);box-shadow:0 -2px 8px rgba(30,61,52,.12);padding:6px 14px;display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center;justify-content:center;font-size:12.5px;line-height:1.35}
.cookie-banner[hidden]{display:none}
.cookie-banner p{margin:0;flex:0 1 auto;font-size:12.5px}
.cookie-banner a{text-decoration:underline}
.cookie-actions{display:flex;gap:6px;flex:none}
.cookie-banner button{font:inherit;font-weight:700;border-radius:999px;padding:3px 12px;cursor:pointer}
.cookie-banner button.accept{background:var(--pine);color:#fff;border:1px solid var(--pine)}
.cookie-banner button.reject{background:#fff;color:var(--pine);border:1px solid var(--pine)}
.cookie-banner button.accept:hover{background:var(--copper);border-color:var(--copper)}
.cookie-banner button.reject:hover{background:var(--pine);color:#fff}
.guide-fig{margin:0 0 18px}
.guide-fig img{width:100%;border-radius:16px;display:block}
.guide-fig figcaption{color:var(--muted);font-size:13px;margin-top:6px}
.prop-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.prop-card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}
.prop-card img{width:100%;height:180px;object-fit:cover;display:block;background:var(--sand)}
.prop-card .pad{padding:14px 14px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.prop-card h2{font-family:Georgia,Palatino,serif;font-size:22px;line-height:1.2;margin:0}
.prop-card p{margin:0;color:#314038;font-size:15px}
.prop-meta{color:var(--muted);font-size:14px}
.badge{display:inline-block;border-radius:999px;padding:2px 8px;font-size:12px;font-weight:700;background:var(--sand);color:var(--pine)}
.badge.sold{background:#f3e4e4;color:#6d2e2e}
.empty{background:var(--card);border:1px dashed #c9bfb0;border-radius:16px;padding:16px;color:var(--muted)}
.listing-facts{display:flex;flex-wrap:wrap;gap:8px 16px;margin:8px 0 16px;color:#314038}
.gallery{display:grid;gap:10px;margin:0 0 16px}
.gallery img{width:100%;border-radius:16px}
a.request{display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:100%;max-width:720px;text-align:center;text-decoration:none;background:var(--pine);color:#fff;border-radius:999px;padding:12px 18px;font-weight:700;line-height:1.3}
a.request:hover,a.request:focus-visible{background:var(--copper);color:#fff}
.listing-request{margin:0 0 16px}
.listing-lead{scroll-margin-top:16px}
.prop-card .more{margin-top:auto}
.prop-card a.request{max-width:none;margin-top:4px}
.fld textarea{font:inherit;padding:10px 12px;border:1px solid #d5cbbd;border-radius:10px;background:#fff;width:100%;min-height:140px}
form.listing-form button.send{width:100%}
@media(min-width:601px){form.listing-form button.send{width:auto}}
.tg-cta{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--pine2);border-radius:16px;padding:18px 18px 16px;margin:22px 0;max-width:720px}
.tg-cta h2{font-family:Georgia,Palatino,serif;font-size:26px;line-height:1.2;margin:0 0 12px}
.tg-cta h2 a{display:inline-flex;align-items:center;gap:10px;color:var(--ink);text-decoration:none}
.tg-cta h2 a:hover{color:var(--copper)}
.tg-cta h2 .tg-mark{width:28px;height:28px;color:#229ED9}
.tg-cta .cta-btns a{gap:8px}
.tg-cta a.go{background:var(--pine);color:#fff;border:0;border-radius:999px;padding:12px 18px;font-weight:700}
.tg-cta a.go:hover{background:var(--copper);color:#fff}
.tg-cta a.go.alt{background:#fff;color:var(--pine);border:2px solid var(--pine);font-weight:650}
.tg-cta a.go.alt:hover{background:var(--pine);color:#fff}
.hp{position:absolute;left:-9999px}
footer{margin-top:48px;background:var(--pine);color:#e7e1d6;padding:28px 0;font-size:14.5px}
footer a{color:#fff}
footer .cols{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
footer p{max-width:78ch}
footer p.projects{margin:14px 0 0}
.cy-news{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 16px 12px;margin:22px 0;max-width:720px}
.cy-news h2{font-family:Georgia,Palatino,serif;font-size:22px;line-height:1.25;margin:0 0 8px}
.cy-news p{margin:0}
.cy-news ul{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.cy-news li{margin:0}
.cy-news a{font-weight:650}
.partners{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px 16px 12px;margin:22px 0;max-width:720px}
.partners h2{font-family:Georgia,Palatino,serif;font-size:22px;line-height:1.25;margin:0 0 10px}
.partners ul{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.partners li{margin:0}
.partners a{font-weight:650;overflow-wrap:anywhere}
.partners p{margin:2px 0 0;color:#314038;font-size:15.5px}
.partners .partner-note{margin:12px 0 0;color:var(--muted);font-size:13px;line-height:1.45}
.aff-offer{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--copper);border-radius:12px;padding:12px 14px;margin:14px 0;max-width:720px}
.aff-offer[hidden]{display:none}
.aff-offer h2{font-family:Georgia,Palatino,serif;font-size:20px;line-height:1.25;margin:0 0 6px}
.aff-offer p{margin:0 0 10px;font-size:15.5px;max-width:68ch}
.aff-btn{display:inline-flex;align-items:center;justify-content:center;text-align:center;background:var(--pine);color:#fff;text-decoration:none;border-radius:999px;padding:10px 16px;font-weight:700;line-height:1.3}
.aff-btn:hover,.aff-btn:focus-visible{background:var(--copper);color:#fff}
.aff-offer .aff-more{margin:10px 0 0;font-size:15px}
.aff-amazon{display:flex;flex-direction:column;align-items:flex-start;gap:10px}
.aff-amazon .aff-btn{margin:0}
.aff-disclosure{color:var(--muted);font-size:13px;line-height:1.45;margin:12px 0 16px;max-width:72ch}
.aff-offer .aff-disclosure{margin:10px 0 0}
@media(max-width:600px){.aff-btn{display:flex;width:100%;box-sizing:border-box}.aff-offer{padding:12px}}
@media(max-width:800px){.grid,.prop-grid{grid-template-columns:1fr}.bar{align-items:flex-start;flex-direction:column}.partners{padding:14px 14px 12px}}
main.bio{width:min(440px,calc(100% - 32px));margin:0 auto;padding:36px 0 12px}
.bio-brand{text-align:center;margin:0 0 22px}
.bio-brand .logo{display:inline-block;color:var(--pine);font-size:clamp(36px,9vw,48px);text-decoration:none}
.bio-brand .logo:hover{color:var(--copper)}
.bio-tag{margin:10px 0 0;color:#2d3832;font-size:17px;line-height:1.35;text-wrap:balance}
.bio-links{display:grid;gap:12px}
.bio-links a{display:flex;align-items:center;justify-content:center;box-sizing:border-box;width:100%;min-height:56px;padding:14px 16px;border:2px solid #e7c7a4;border-radius:14px;background:var(--pine);color:#f7f3ec;font-size:17px;font-weight:700;line-height:1.25;text-align:center;text-decoration:none}
.bio-links a:hover,.bio-links a:focus-visible{background:var(--pine2);color:#fff}
.bio-links a.bio-contact{background:#e7c7a4;color:var(--pine)}
.bio-links a.bio-contact:hover,.bio-links a.bio-contact:focus-visible{background:#f4efe6;color:var(--pine)}
.embed-list{display:grid;gap:22px;margin-top:8px}
.embed-list h2{font-family:Georgia,Palatino,serif;font-size:26px;line-height:1.2;margin:0 0 6px}
.embed-list .embed-links{margin:0 0 8px;font-weight:700}
.embed-box{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--pine2);border-radius:16px;padding:16px 16px 14px;margin:22px 0;max-width:720px}
.embed-list .embed-box{max-width:760px}
.embed-box h2{font-family:Georgia,Palatino,serif;font-size:22px;line-height:1.25;margin:0 0 8px}
.embed-box > p{margin:0 0 12px;max-width:68ch}
.embed-sizes{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.embed-sizes button{font:inherit;font-weight:650;font-size:14.5px;background:#fff;color:var(--pine);border:2px solid var(--pine);border-radius:999px;padding:6px 12px;cursor:pointer}
.embed-sizes button[aria-pressed="true"]{background:var(--pine);color:#fff}
.embed-sizes button:hover,.embed-sizes button:focus-visible{background:var(--copper);color:#fff;border-color:var(--copper)}
.embed-box textarea{display:block;box-sizing:border-box;font:13px/1.45 ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;width:100%;min-height:8.5em;padding:10px 12px;border:1px solid #d5cbbd;border-radius:10px;background:#fff;color:var(--ink);resize:vertical}
.embed-box .embed-copy{margin-top:10px}
.embed-box .embed-copy[data-copied="1"]{background:var(--pine2)}
body.embed{background:var(--paper)}
body.embed .embed-main{width:min(720px,calc(100% - 20px));margin:0 auto;padding:12px 0 18px}
body.embed h1{font-family:Georgia,Palatino,serif;font-size:clamp(22px,4vw,30px);line-height:1.15;margin:0 0 12px}
body.embed .calcform,body.embed .result{max-width:none}
.embed-credit{margin:16px 0 0;padding-top:12px;border-top:1px solid var(--line);font-size:15px;font-weight:700}
.embed-credit a{color:var(--pine)}
body.embed .fine{margin:6px 0 0}
@media(max-width:600px){.embed-sizes{flex-direction:column}.embed-sizes button{width:100%}}
'''

def bing_meta():
    """Bing Webmaster meta. Omitted while source/site.json leaves bing_msvalidate empty."""
    if not BING_MSVALIDATE:
        return ""
    return f'<meta name="msvalidate.01" content="{e(BING_MSVALIDATE)}" />'

def consent_bootstrap():  # Consent Mode v2 advanced: tag loads at once, cookieless pings before consent
    """Consent Mode v2 default, then a stored Accept. Must run before AdSense and gtag.js."""
    return (
        "<script>"
        "window.dataLayer=window.dataLayer||[];"
        "function gtag(){dataLayer.push(arguments);}"
        "gtag('consent','default',{"
        "ad_storage:'denied',"
        "analytics_storage:'denied',"
        "ad_user_data:'denied',"
        "ad_personalization:'denied',"
        "wait_for_update:500"
        "});"
        "gtag('set','ads_data_redaction',true);"
        "gtag('set','url_passthrough',false);"
        "(function(){try{if(localStorage.getItem('mycytax-consent')==='granted'){"
        "gtag('consent','update',{"
        "ad_storage:'granted',"
        "analytics_storage:'granted',"
        "ad_user_data:'granted',"
        "ad_personalization:'granted'"
        "});}}catch(e){}})();"
        "</script>"
    )

def ga4_snippet():
    """Load gtag only when a GA4 measurement id is configured. Consent default is already set."""
    if not GA4_ID:
        return ""
    return (
        f'<script async src="https://www.googletagmanager.com/gtag/js?id={e(GA4_ID)}"></script>'
        f'<script>gtag("js",new Date());gtag("config","{e(GA4_ID)}");</script>'
    )

def robots_content(value):
    """Merge max-image-preview:large into a robots meta. Keep index,follow.

    A noindex value is left unchanged. An indexable value gains the directive
    when it is missing, so a future page that only says index,follow still
    allows a large Discover preview.
    """
    parts = []
    for part in (value or "").split(","):
        part = part.strip()
        if part and part not in parts:
            parts.append(part)
    if "noindex" not in parts and "max-image-preview:large" not in parts:
        parts.append("max-image-preview:large")
    return ",".join(parts)

def head(lang, title, desc, path, alt_path, jsonld=None, extra="", robots="index,follow,max-image-preview:large", share=None, keywords=None):
    u = UI[lang]
    alts = []
    for l in LANGS:
        alts.append(f'<link rel="alternate" hreflang="{l}" href="{absu(alt_path(l))}">')
    alts.append(f'<link rel="alternate" hreflang="x-default" href="{absu(alt_path("en"))}">')
    ld = ""
    if jsonld:
        import json
        for obj in jsonld:
            ld += '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    if share:
        image = share["url"]
        image_w = int(share["width"])
        image_h = int(share["height"])
        image_alt = share.get("alt") or u["tagline"]
    else:
        image = absu("/assets/og.png")
        image_w, image_h = 1200, 630
        image_alt = u["tagline"]
    social = (
        f'<meta property="og:site_name" content="{e(u["name"])}">'
        f'<meta property="og:title" content="{e(title)}">'
        f'<meta property="og:description" content="{e(desc)}">'
        f'<meta property="og:url" content="{absu(path)}">'
        f'<meta property="og:locale" content="{OG_LOCALE[lang]}">'
        + "".join(
            f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">'
            for l in LANGS if l != lang
        )
        + f'<meta property="og:type" content="website">'
        f'<meta property="og:image" content="{e(image)}">'
        f'<meta property="og:image:width" content="{image_w}">'
        f'<meta property="og:image:height" content="{image_h}">'
        f'<meta property="og:image:alt" content="{e(image_alt)}">'
        f'<meta name="twitter:card" content="summary_large_image">'
        f'<meta name="twitter:title" content="{e(title)}">'
        f'<meta name="twitter:description" content="{e(desc)}">'
        f'<meta name="twitter:image" content="{e(image)}">'
    )
    feed = (
        f'<link rel="alternate" type="application/atom+xml" title="{e(u["feed"])}" '
        f'href="{absu(loc(lang, "/feed.xml"))}">'
    )
    verify = bing_meta()
    verify_line = f"\n{verify}" if verify else ""
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="yandex-verification" content="8dc437c1055c8e9b" />
<meta name="yandex-verification" content="40f08ac58c1aa98e" />
<meta name="impact-site-verification" value="04c75eec-b177-4aab-a06b-a7dc4db45d6b">
<meta name="impact-site-verification" value="91556748-8f38-47b9-874f-f6a1bf0cbe4e">{verify_line}
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{f'<meta name="keywords" content="{e(keywords)}">' if keywords else ""}
<link rel="canonical" href="{absu(path)}">
{chr(10).join(alts)}
<meta name="robots" content="{e(robots_content(robots))}">
<meta name="google-adsense-account" content="ca-pub-1547877294743851">
{social}
{feed}
<meta name="theme-color" content="#1e3d34">
<link rel="icon" href="{href("/favicon.ico")}" sizes="16x16 32x32 48x48">
<link rel="icon" href="{href("/favicon-48x48.png")}" type="image/png" sizes="48x48">
<link rel="icon" href="{href("/icon-192.png")}" type="image/png" sizes="192x192">
<link rel="apple-touch-icon" href="{href("/apple-touch-icon.png")}" sizes="180x180">
<link rel="stylesheet" href="{href("/assets/style.css")}">{ld}{extra}{consent_bootstrap()}{ga4_snippet()}{ADSENSE}</head>'''

def header(lang, path_for):
    u = UI[lang]
    def item(key, path):
        here = path_for(lang)
        current = here == path or (path.rstrip("/") != "" and here.startswith(path))
        cur = ' aria-current="page"' if current else ""
        return f'<a href="{href(path)}"{cur}>{u[key]}</a>'
    langs = " ".join(
        f'<a href="{href(path_for(l))}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l==lang else ""}>{l.upper()}</a>'
        for l in LANGS)
    return f'''<a class="skip" href="#main">{u["home"]}</a><header class="top"><div class="wrap bar">
<a class="logo" href="{href(loc(lang, "/"))}">{e(u["name"])}<small>{e(u["tagline"])}</small></a>
<nav class="main" aria-label="{e(u["lang"])}">{item("calcs", loc(lang, "/calculators/"))}{item("guides", loc(lang, "/guides/"))}{item("foreigners", loc(lang, "/guides/for-foreigners/"))}{item("services", loc(lang, "/services/"))}{item("real_estate", loc(lang, "/real-estate/"))}{item("about", loc(lang, "/about/"))}{item("contact", loc(lang, "/contact/"))}
{tg_icon_link(lang)}{ig_icon_link(lang)}<span class="langs">{langs}</span></nav></div></header>'''

def footer(lang):
    u = UI[lang]
    links = [
        (loc(lang, "/guides/for-foreigners/"), u["foreigners"]),
        (loc(lang, "/faq/"), faq_data.PAGE[lang][2]),
        (loc(lang, "/embed/"), EMBED[lang]["footer"]),
        (loc(lang, "/about/"), u["about"]), (loc(lang, "/contact/"), u["contact"]),
        (loc(lang, "/privacy/"), u["privacy"]), (loc(lang, "/cookies/"), u["cookies"]),
        (loc(lang, "/terms/"), u["terms"]),
        (loc(lang, "/editorial-policy/"), PAGES["editorial-policy"]["text"][lang][0]),
        (loc(lang, "/property-consultation/"), u["consult"]),
        (loc(lang, "/consultation/"), WORK_CONSULT[lang]["title"]),
        (loc(lang, "/affiliate-disclosure/"), u["affiliates"]),
    ]
    nav = "".join(f'<a href="{href(path)}">{e(name)}</a>' for path, name in links)
    settings = (
        f'<a class="cookie-settings" href="{href(loc(lang, "/cookies/"))}" data-cookie-settings>'
        f'{e(u["cookie_settings"])}</a>'
    )
    return f'''<footer><div class="wrap"><nav class="cols">{nav}{tg_footer_link(lang)}{ig_footer_link(lang)}{settings}</nav>
{projects_line(lang)}
<p>{e(DISCLAIMER[lang])}</p><p>© 2026 {SITE}. {e(PUBLISHER)}, Cyprus. <a href="mailto:{EMAIL}">{EMAIL}</a></p></div></footer>
{cookie_banner(lang)}</body></html>'''

def cookie_banner(lang):
    """Accept / Reject banner. The choice is localStorage, and it updates Consent Mode."""
    u = UI[lang]
    return (
        f'<div id="cookie-banner" class="cookie-banner" hidden role="region" aria-label="Cookies"><p>{e(u["cookie_banner"])} '
        f'<a href="{href(loc(lang, "/cookies/"))}">{e(u["cookies"])}</a> · '
        f'<a href="{href(loc(lang, "/privacy/"))}">{e(u["privacy"])}</a></p>'
        f'<div class="cookie-actions">'
        f'<button type="button" class="accept" data-cookie="granted">{e(u["cookie_accept"])}</button>'
        f'<button type="button" class="reject" data-cookie="denied">{e(u["cookie_reject"])}</button>'
        f'</div></div>'
        '<script>(function(){'
        'var KEY="mycytax-consent";'
        'var banner=document.getElementById("cookie-banner");'
        'function pad(){if(banner)document.body.style.paddingBottom=banner.hidden?"":banner.offsetHeight+"px";}'
        'function show(){if(banner){banner.hidden=false;pad();}}'
        'function hide(){if(banner){banner.hidden=true;pad();}}'
        'window.addEventListener("resize",pad);'
        'function apply(value){'
        'var state=value==="granted"?"granted":"denied";'
        'try{localStorage.setItem(KEY,state);}catch(e){}'
        'if(typeof gtag==="function"){gtag("consent","update",{'
        'ad_storage:state,analytics_storage:state,ad_user_data:state,ad_personalization:state'
        '});}'
        'hide();}'
        'document.querySelectorAll("[data-cookie]").forEach(function(btn){'
        'btn.addEventListener("click",function(){apply(btn.getAttribute("data-cookie"));});'
        '});'
        'document.querySelectorAll("[data-cookie-settings]").forEach(function(el){'
        'el.addEventListener("click",function(ev){ev.preventDefault();show();});'
        '});'
        'var saved=null;try{saved=localStorage.getItem(KEY);}catch(e){}'
        'if(saved!=="granted"&&saved!=="denied")show();'
        '})();</script>'
    )

def cynews_home(lang):
    """Language home on CyNews24. English is /en/, not the site root."""
    code = lang if lang in LANGS else "en"
    return f"{CYNEWS}{code}/"

def projects_line(lang):
    """Footer cross-link. Dofollow, same tab."""
    u = UI[lang]
    return (f'<p class="projects">{e(u["projects"])}: '
            f'<a href="{e(cynews_home(lang))}">{e(u["project_cynews"])}</a></p>')

def _cynews_stamp(value):
    text = (value or "").strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        moment = datetime.datetime.fromisoformat(text)
    except ValueError:
        return 0.0
    if moment.tzinfo is None:
        moment = moment.replace(tzinfo=datetime.timezone.utc)
    return moment.timestamp()

def _cynews_article_lang(url):
    parsed = urlparse(url or "")
    if parsed.scheme != "https" or parsed.netloc != "cynews24.net":
        return None
    parts = [part for part in parsed.path.split("/") if part]
    if len(parts) < 2 or parts[0] not in LANGS:
        return None
    return parts[0]

def parse_news_sitemap(raw):
    """Return article dicts from a Google news sitemap. Empty when nothing matches."""
    if raw is None:
        return []
    if isinstance(raw, str):
        raw = raw.encode("utf-8")
    text = raw.strip()
    if not text:
        return []
    root = ET.fromstring(text)
    found = []
    for order, node in enumerate(root.findall("sm:url", _CYNEWS_NS)):
        loc = (node.findtext("sm:loc", default="", namespaces=_CYNEWS_NS) or "").strip()
        path_lang = _cynews_article_lang(loc)
        if path_lang is None:
            continue
        title = (node.findtext("news:news/news:title", default="", namespaces=_CYNEWS_NS) or "").strip()
        title = " ".join(title.split())
        if not title:
            continue
        declared = (node.findtext(
            "news:news/news:publication/news:language", default="", namespaces=_CYNEWS_NS,
        ) or "").strip().lower()
        if declared and declared != path_lang:
            continue
        when = node.findtext("news:news/news:publication_date", default="", namespaces=_CYNEWS_NS)
        found.append({
            "lang": path_lang,
            "title": title,
            "url": loc,
            "stamp": _cynews_stamp(when),
            "order": order,
        })
    return found

def _http_get(url, timeout):
    request = urllib.request.Request(
        url,
        headers={"User-Agent": "mycytax-build", "Accept": "application/xml,text/xml,*/*"},
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read(2_000_000)

def load_latest_news(fetch=None, timeout=CYNEWS_TIMEOUT):
    """Five newest headlines per language, or None when the fetch cannot be used.

    `fetch` is `fn(url, timeout) -> bytes`. Any error, timeout or empty sitemap
    returns None so the caller can render a static link and the build continues.
    """
    getter = fetch or _http_get
    try:
        raw = getter(CYNEWS_SITEMAP, timeout)
        items = parse_news_sitemap(raw)
    except Exception as exc:
        print(f"cynews: fetch failed ({type(exc).__name__}); linking to CyNews24 without headlines")
        return None
    if not items:
        print("cynews: sitemap had no headlines; linking to CyNews24 without headlines")
        return None
    grouped = {}
    for lang in LANGS:
        rows = [item for item in items if item["lang"] == lang]
        rows.sort(key=lambda item: (-item["stamp"], item["order"]))
        grouped[lang] = rows[:5]
    return grouped

def refresh_cynews(fetch=None):
    """Fill CYNEWS_HEADLINES once per build. A failed fetch leaves every language empty."""
    loaded = load_latest_news(fetch=fetch)
    for lang in LANGS:
        rows = (loaded or {}).get(lang) or []
        CYNEWS_HEADLINES[lang] = rows or None
    if loaded:
        print("cynews", {lang: len(CYNEWS_HEADLINES[lang] or []) for lang in LANGS})
    return loaded

def news_block(lang, headlines=_MISSING):
    """Small headline list. With no headlines, one dofollow link to the language home."""
    rows = CYNEWS_HEADLINES.get(lang) if headlines is _MISSING else headlines
    u = UI[lang]
    heading = e(u["news_h"])
    if not rows:
        return (f'<aside class="cy-news"><h2>{heading}</h2>'
                f'<p><a href="{e(cynews_home(lang))}">{e(u["project_cynews"])}</a></p></aside>')
    items = "".join(
        f'<li><a href="{e(row["url"])}">{e(row["title"])}</a></li>' for row in rows[:5]
    )
    return f'<aside class="cy-news"><h2>{heading}</h2><ul>{items}</ul></aside>'

def ad(label):
    return f'<div class="adslot" data-ad="{e(label)}" aria-label="{e(UI["en"]["ad"])}"><!-- AdSense slot "{e(label)}": leave empty until a unit is approved. --></div>'

def org():
    return {"@type":"Organization","name":SITE,"url":absu("/"),"logo":absu("/icon-512.png"),"email":EMAIL,
            "address":{"@type":"PostalAddress","addressCountry":"CY"},
            "founder":{"@type":"Person","name":PUBLISHER},
            "sameAs":[CYNEWS, TG_RU, TG_EN, IG]}

# Official Telegram mark (paper plane), drawn with currentColor so it follows the link.
TG_ICON = (
    '<svg class="tg-mark" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M11.944 0A12 12 0 0 0 0 12a12 12 0 0 0 12 12 12 12 0 0 0 12-12A12 12 0 0 0 12 0a12 12 0 0 0-.056 0zm4.962 7.224c.1-.002.321.023.465.14a.506.506 0 0 1 .171.325c.016.093.036.306.02.472-.18 1.898-.962 6.502-1.36 8.627-.168.9-.499 1.201-.82 1.23-.696.065-1.225-.46-1.9-.902-1.056-.693-1.653-1.124-2.678-1.8-1.185-.78-.417-1.21.258-1.91.177-.184 3.247-2.977 3.307-3.23.007-.032.014-.15-.056-.212s-.174-.041-.249-.024c-.106.024-1.793 1.14-5.061 3.345-.48.33-.913.49-1.302.48-.428-.008-1.252-.241-1.865-.44-.752-.245-1.349-.374-1.297-.789.027-.216.325-.437.893-.663 3.498-1.524 5.83-2.529 6.998-3.014 3.332-1.386 4.025-1.627 4.476-1.635z"/>'
    "</svg>"
)

def tg_primary(lang):
    """Russian pages use @mycytax. English and Greek pages use @mycytaxen."""
    return TG_RU if lang == "ru" else TG_EN

def tg_secondary(lang):
    return TG_EN if lang == "ru" else TG_RU

def tg_handle(url):
    return "@mycytaxen" if url == TG_EN else "@mycytax"

def tg_icon_link(lang):
    u = UI[lang]
    return (f'<a class="tg-nav" href="{e(tg_primary(lang))}" rel="noopener" target="_blank" '
            f'aria-label="{e(u["tg"])}">{TG_ICON}</a>')

def tg_footer_link(lang):
    u = UI[lang]
    return (f'<a class="tg-foot" href="{e(tg_primary(lang))}" rel="noopener" target="_blank" '
            f'aria-label="{e(u["tg"])}">{TG_ICON}<span>{e(u["tg_short"])}</span></a>')

IG_ICON = (
    '<svg class="ig-mark" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
    '<path fill="currentColor" d="M12 2.2c3.2 0 3.6 0 4.9.1 3.2.1 4.8 1.7 4.9 4.9.1 1.2.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 3.2-1.7 4.8-4.9 4.9-1.3.1-1.7.1-4.9.1s-3.6 0-4.9-.1c-3.2-.1-4.8-1.7-4.9-4.9C2.1 15.6 2 15.2 2 12s.1-3.6.2-4.8c.1-3.2 1.7-4.8 4.9-4.9C8.4 2.2 8.8 2.2 12 2.2zM12 0C8.7 0 8.3 0 7 .1 2.7.3.3 2.7.1 7 0 8.3 0 8.7 0 12s0 3.7.1 4.9c.2 4.4 2.6 6.8 7 7 1.3.1 1.7.1 4.9.1s3.7 0 4.9-.1c4.4-.2 6.8-2.6 7-7 .1-1.2.1-1.6.1-4.9s0-3.7-.1-4.9C23.7 2.7 21.3.3 17 .1 15.7 0 15.3 0 12 0zm0 5.8a6.2 6.2 0 1 0 .1 12.4A6.2 6.2 0 0 0 12 5.8zm0 10.2a4 4 0 1 1 0-8 4 4 0 0 1 0 8zm6.4-11.8a1.4 1.4 0 1 0 0 2.8 1.4 1.4 0 0 0 0-2.8z"/>'
    "</svg>"
)

def ig_icon_link(lang):
    u = UI[lang]
    return (f'<a class="ig-nav" href="{e(IG)}" rel="noopener" target="_blank" '
            f'aria-label="{e(u["ig"])}">{IG_ICON}</a>')

def ig_footer_link(lang):
    u = UI[lang]
    return (f'<a class="ig-foot" href="{e(IG)}" rel="noopener" target="_blank" '
            f'aria-label="{e(u["ig"])}">{IG_ICON}<span>{e(u["ig_short"])}</span></a>')

def telegram_card(lang):
    """Subscribe block. The page-language channel is the heading and the first button."""
    u = UI[lang]
    primary, other = tg_primary(lang), tg_secondary(lang)
    other_label = f'{u["tg_other"]} · {tg_handle(other)}'
    return (
        f'<aside class="tg-cta"><h2><a href="{e(primary)}" rel="noopener" target="_blank">'
        f'{TG_ICON}<span>{e(u["tg"])}</span></a></h2><div class="cta-btns">'
        f'<a class="go" href="{e(primary)}" rel="noopener" target="_blank">{TG_ICON}<span>{e(tg_handle(primary))}</span></a>'
        f'<a class="go alt" href="{e(other)}" rel="noopener" target="_blank">{TG_ICON}<span>{e(other_label)}</span></a>'
        f"</div></aside>"
    )

def service_nodes():
    """Accounting practice markup for the home and services pages. No street address."""
    same = [CYNEWS, TG_RU, TG_EN, IG]
    area = {"@type": "Country", "name": "Cyprus"}
    org_id = absu("/") + "#organization"
    organization = {
        "@type": "Organization",
        "@id": org_id,
        "name": SITE,
        "url": absu("/"),
        "logo": absu("/icon-512.png"),
        "email": LEADS_EMAIL,
        "areaServed": area,
        "sameAs": same,
    }
    service = {
        "@type": ["ProfessionalService", "AccountingService"],
        "@id": absu("/") + "#service",
        "name": SITE,
        "url": absu("/"),
        "email": LEADS_EMAIL,
        "areaServed": area,
        "sameAs": same,
        "provider": {"@id": org_id},
    }
    return [
        {"@context": "https://schema.org", **organization},
        {"@context": "https://schema.org", **service},
    ]

def _crumb_title(title):
    if title and " | " in title:
        return title.split(" | ", 1)[0]
    return title or ""

def _crumb_name(lang, parts, current_title):
    u = UI[lang]
    known = {
        "about": u["about"], "contact": u["contact"], "privacy": u["privacy"],
        "cookies": u["cookies"], "terms": u["terms"],
        "affiliate-disclosure": u["affiliates"], "property-consultation": u["consult"],
        "consultation": WORK_CONSULT[lang]["title"],
        "editorial-policy": PAGES["editorial-policy"]["text"][lang][0],
        "services": u["services"], "calculators": u["calcs"], "guides": u["guides"],
        "real-estate": u["real_estate"], "buying-checklist": CHECKLIST[lang]["gate_h"],
        "embed": EMBED[lang]["footer"],
        "faq": faq_data.PAGE[lang][2],
    }
    if len(parts) == 1 and parts[0] in known:
        return known[parts[0]]
    if parts[0] == "calculators" and len(parts) == 2 and parts[1] in CALCS:
        return CALCS[parts[1]][lang][0]
    if parts[0] == "guides" and len(parts) >= 2:
        slug = "/".join(parts[1:])
        if slug in GUIDES:
            return load_md(lang, slug)[0]["title"]
    if parts[0] == "real-estate" and len(parts) == 2:
        for item in published_listings():
            if item["id"] == parts[1]:
                return item["title"][lang]
    if parts == ["buying-checklist", "2026"]:
        return CHECKLIST[lang]["h"]
    if parts == ["contact", "thanks"]:
        return u["thanks_t"]
    if parts == ["property-consultation", "thanks"]:
        return CONSULT[lang]["thanks_t"]
    if parts == ["consultation", "thanks"]:
        return WORK_CONSULT[lang]["thanks_t"]
    return _crumb_title(current_title) or parts[-1]

def breadcrumbs(lang, path, current_title):
    """One BreadcrumbList for the page. New pages get this from page_shell."""
    bare = bare_path(path).split("?")[0]
    parts = [part for part in bare.strip("/").split("/") if part]
    items = [{
        "@type": "ListItem",
        "position": 1,
        "name": UI[lang]["home"],
        "item": absu(loc(lang, "/")),
    }]
    acc = ""
    for index, _part in enumerate(parts):
        acc += "/" + parts[index]
        items.append({
            "@type": "ListItem",
            "position": index + 2,
            "name": _crumb_name(lang, parts[:index + 1], current_title if index == len(parts) - 1 else ""),
            "item": absu(loc(lang, acc + "/")),
        })
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}

def with_breadcrumbs(lang, path, title, jsonld):
    blocks = list(jsonld or [])
    blocks.append(breadcrumbs(lang, path, title))
    return blocks

def page_shell(lang, title, desc, path, alt, body, jsonld=None, active_path=None, robots="index,follow,max-image-preview:large", share=None, keywords=None):
    def path_for(l, alt=alt):
        return alt(l)
    runtime = affiliate_runtime() if ('data-affiliate="' in (body or "") or 'data-amazon-search="' in (body or "")) else ""
    return head(lang, title, desc, path, alt, with_breadcrumbs(lang, path, title, jsonld), robots=robots, share=share, keywords=keywords) + header(lang, path_for) + body + runtime + footer(lang)

LEAD = {
 "en": dict(h="Local help with your Cyprus property",
            p="Licensed local real estate help in Limassol and across Cyprus. We reply within 24 hours.",
            buy="Get a free property purchase consultation",
            sell="Sell or rent out your property in Cyprus",
            type="Request type", buyv="Buy consultation", sellv="Sell", rentv="Rent out",
            buyl="Buy consultation", selll="Sell", rentl="Rent out",
            prop="Property type", area="Area or city", budget="Budget or expected price (EUR)",
            phone="Phone or WhatsApp", msg="Message",
            props=[("Apartment","Apartment"),("House","House"),("Land","Land"),("Commercial","Commercial"),("Not sure","Not sure")],
            consent="I agree that MyCyTax may use these details only to reply to this request.",
            send="Send request", honey="Leave blank", name="Name", email="Email"),
 "ru": dict(h="Местная помощь с недвижимостью на Кипре",
            p="Лицензированная помощь с недвижимостью в Лимассоле и по всему Кипру. Ответим в течение 24 часов.",
            buy="Получить бесплатную консультацию по покупке",
            sell="Продать или сдать недвижимость на Кипре",
            type="Тип запроса", buyv="Buy consultation", sellv="Sell", rentv="Rent out",
            buyl="Консультация по покупке", selll="Продажа", rentl="Сдача в аренду",
            prop="Тип объекта", area="Район или город", budget="Бюджет или ожидаемая цена (EUR)",
            phone="Телефон или WhatsApp", msg="Сообщение",
            props=[("Apartment","Квартира"),("House","Дом"),("Land","Участок"),("Commercial","Коммерция"),("Not sure","Пока не знаю")],
            consent="Я согласен, что MyCyTax использует эти сведения только чтобы ответить на этот запрос.",
            send="Отправить запрос", honey="Оставьте пустым", name="Имя", email="Эл. почта"),
 "el": dict(h="Τοπική βοήθεια για το ακίνητό σας στην Κύπρο",
            p="Αδειοδοτημένη τοπική βοήθεια για ακίνητα στη Λεμεσό και σε όλη την Κύπρο. Απαντάμε μέσα σε 24 ώρες.",
            buy="Δωρεάν συμβουλή για αγορά ακινήτου",
            sell="Πουλήστε ή ενοικιάστε το ακίνητό σας στην Κύπρο",
            type="Τύπος αιτήματος", buyv="Buy consultation", sellv="Sell", rentv="Rent out",
            buyl="Συμβουλή αγοράς", selll="Πώληση", rentl="Ενοικίαση",
            prop="Τύπος ακινήτου", area="Περιοχή ή πόλη", budget="Προϋπολογισμός ή αναμενόμενη τιμή (EUR)",
            phone="Τηλέφωνο ή WhatsApp", msg="Μήνυμα",
            props=[("Apartment","Διαμέρισμα"),("House","Οικία"),("Land","Οικόπεδο"),("Commercial","Επαγγελματικό"),("Not sure","Δεν είμαι σίγουρος")],
            consent="Συμφωνώ ότι το MyCyTax θα χρησιμοποιήσει αυτά τα στοιχεία μόνο για να απαντήσει σε αυτό το αίτημα.",
            send="Αποστολή αιτήματος", honey="Αφήστε κενό", name="Όνομα", email="Email"),
}
CONSULT = {
 "en": dict(
    h="Selling or buying property in Cyprus? Get help with taxes and paperwork",
    p="Tell us what you are doing and where the property is. This is not a tax assessment.",
    go="Get help",
    d="A short form about a sale, a purchase, capital gains, rental income, or a developer’s trading-criteria form.",
    interest="What you need",
    area="Area or city",
    msg="Message",
    consent="I agree that these details are used only to reply to this request.",
    send="Send",
    thanks_t="Thank you",
    thanks_d="Your consultation request has been sent.",
    thanks_i="Thank you. If this address is already confirmed with FormSubmit, we will reply about the taxes and paperwork.",
    options=[
        ("30-minute property tax consultation", "30-minute property tax consultation"),
        ("Capital gains tax return", "Capital gains tax return"),
        ("Rental income tax filing", "Rental income tax filing"),
        ("Buying property checklist", "Buying property checklist"),
        ("Selling property", "Selling property"),
        ("Buying", "Buying"),
        ("Capital gains tax", "Capital gains tax"),
        ("Trading-criteria form for developers", "Trading-criteria form for developers"),
        ("Rental income tax", "Rental income tax"),
        ("Other", "Other"),
    ],
 ),
 "ru": dict(
    h="Продаёте или покупаете недвижимость на Кипре? Поможем с налогами и документами",
    p="Напишите, что вы делаете и где объект. Это не расчёт налога.",
    go="Получить помощь",
    d="Короткая форма о продаже, покупке, приросте капитала, аренде или форме критериев трейдинга для застройщика.",
    interest="Что нужно",
    area="Район или город",
    msg="Сообщение",
    consent="Я согласен, что эти сведения используются только чтобы ответить на этот запрос.",
    send="Отправить",
    thanks_t="Спасибо",
    thanks_d="Запрос на консультацию отправлен.",
    thanks_i="Спасибо. Если адрес уже подтверждён в FormSubmit, ответим по налогам и документам.",
    options=[
        ("30-minute property tax consultation", "Консультация по налогам на недвижимость, 30 минут"),
        ("Capital gains tax return", "Декларация по налогу на прирост капитала"),
        ("Rental income tax filing", "Подача налога на доход от аренды"),
        ("Buying property checklist", "Перечень налогов и сборов при покупке"),
        ("Selling property", "Продажа недвижимости"),
        ("Buying", "Покупка"),
        ("Capital gains tax", "Налог на прирост капитала"),
        ("Trading-criteria form for developers", "Форма критериев трейдинга для застройщиков"),
        ("Rental income tax", "Налог на доход от аренды"),
        ("Other", "Другое"),
    ],
 ),
 "el": dict(
    h="Πουλάτε ή αγοράζετε ακίνητο στην Κύπρο; Βοήθεια με φόρους και έγγραφα",
    p="Γράψτε τι κάνετε και πού είναι το ακίνητο. Δεν είναι φορολογικός υπολογισμός.",
    go="Ζητήστε βοήθεια",
    d="Σύντομη φόρμα για πώληση, αγορά, κεφαλαιουχικά κέρδη, ενοίκιο ή το έντυπο κριτηρίων εμπορίας για αναπτύκτη.",
    interest="Τι χρειάζεστε",
    area="Περιοχή ή πόλη",
    msg="Μήνυμα",
    consent="Συμφωνώ ότι αυτά τα στοιχεία χρησιμοποιούνται μόνο για απάντηση σε αυτό το αίτημα.",
    send="Αποστολή",
    thanks_t="Ευχαριστούμε",
    thanks_d="Το αίτημα συμβουλής στάλθηκε.",
    thanks_i="Ευχαριστούμε. Αν η διεύθυνση έχει ήδη επιβεβαιωθεί στο FormSubmit, θα απαντήσουμε για τους φόρους και τα έγγραφα.",
    options=[
        ("30-minute property tax consultation", "Συμβουλή για φόρους ακινήτου, 30 λεπτά"),
        ("Capital gains tax return", "Δήλωση φόρου κεφαλαιουχικών κερδών"),
        ("Rental income tax filing", "Υποβολή φόρου εισοδήματος από ενοίκια"),
        ("Buying property checklist", "Λίστα φόρων και τελών αγοράς"),
        ("Selling property", "Πώληση ακινήτου"),
        ("Buying", "Αγορά"),
        ("Capital gains tax", "Φόρος κεφαλαιουχικών κερδών"),
        ("Trading-criteria form for developers", "Έντυπο κριτηρίων εμπορίας για αναπτύκτες"),
        ("Rental income tax", "Φόρος εισοδήματος από ενοίκια"),
        ("Other", "Άλλο"),
    ],
 ),
}
def consult_href(lang, interest=""):
    from urllib.parse import quote
    path = href(loc(lang, "/property-consultation/"))
    return path + "?interest=" + quote(interest) if interest else path
def consult_card(lang, interest=""):
    """Compact invitation. The form itself is on the consultation page."""
    a = CONSULT[lang]
    return (f'<aside class="cta consult-cta"><h2>{e(a["h"])}</h2><p>{e(a["p"])}</p>'
            f'<div class="cta-btns"><a class="go" href="{consult_href(lang, interest)}">{e(a["go"])}</a></div></aside>')
def consult_form(lang, next_path):
    a = CONSULT[lang]
    base = LEAD[lang]
    options = "".join(f'<option value="{e(value)}">{e(label)}</option>' for value, label in a["options"])
    privacy = href(loc(lang, "/privacy/"))
    return f'''<form class="lead" id="consultform" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="mycytax lead">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{e(absu(next_path))}">
<p class="hp"><label>{e(base["honey"])}<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<label class="fld"><span>{e(base["name"])}</span><input name="name" required autocomplete="name"></label>
<label class="fld"><span>{e(base["email"])}</span><input type="email" name="email" required autocomplete="email"></label>
<label class="fld"><span>{e(base["phone"])}</span><input name="phone" required autocomplete="tel"></label>
<label class="fld"><span>{e(a["interest"])}</span><select name="interest" required>{options}</select></label>
<label class="fld"><span>{e(a["area"])}</span><input name="area" required></label>
<label class="fld"><span>{e(a["msg"])}</span><textarea name="message" required></textarea></label>
<label class="chk"><input type="checkbox" name="consent" value="yes" required><span>{e(a["consent"])} <a href="{privacy}">{e(UI[lang]["privacy"])}</a>.</span></label>
<button class="send" type="submit">{e(a["send"])}</button></form>
<script>
(function(){{
  var q=new URLSearchParams(location.search).get("interest")||"";
  var sel=document.querySelector("#consultform select[name=interest]");
  if(!sel||!q) return;
  Array.prototype.forEach.call(sel.options, function(opt){{ if(opt.value===q) sel.value=q; }});
}})();
</script>'''
def consult_what_block(lang):
    """What each kind of help covers: the same service descriptions as the Services page."""
    head = {"en": "What each kind of help covers", "ru": "Что входит в каждый вид помощи", "el": "Τι καλύπτει κάθε είδος βοήθειας"}[lang]
    items = "".join(f"<h3>{e(copy[lang][0])}</h3><p>{e(copy[lang][1])}</p>" for _value, copy in SERVICE_LIST)
    return f'<section class="body"><h2>{e(head)}</h2>{items}</section>'

def consultation_page(lang):
    u = UI[lang]
    a = CONSULT[lang]
    path = loc(lang, "/property-consultation/")
    def alt(l):
        return loc(l, "/property-consultation/")
    body = (f'<main id="main" class="wrap page"><h1>{e(a["h"])}</h1><p class="lede">{e(a["d"])}</p>'
            f'<p class="banner">{e(DISCLAIMER[lang])}</p>'
            f'{consult_form(lang, loc(lang, "/property-consultation/thanks/"))}'
            f'{consult_what_block(lang)}{site_related_block(lang)}</main>')
    return page_shell(lang, f'{u["consult"]} | {SITE}', a["d"], path, alt, body)
def consultation_thanks(lang):
    a = CONSULT[lang]
    path = loc(lang, "/property-consultation/thanks/")
    def alt(l):
        return loc(l, "/property-consultation/thanks/")
    body = f'<main id="main" class="wrap page"><h1>{e(a["thanks_t"])}</h1><p>{e(a["thanks_i"])}</p></main>'
    return page_shell(lang, f'{a["thanks_t"]} | {SITE}', a["thanks_d"], path, alt, body, robots="noindex,follow")

# Self-employed, company and relocation requests. Same FormSubmit path as the property form.
WORK_CONSULT = {
 "en": dict(
    h="Self-employed, company or relocation in Cyprus? Send a short request",
    p="Say whether this is self-employment, a company, or a move. This is not a tax assessment.",
    go="Send a request",
    d="A short form for self-employed people, companies and relocation.",
    title="Work and relocation",
    interest="What you need",
    choose="Choose a service",
    country="Country of the company (optional)",
    country_none="Not specified",
    countries=[("Cyprus", "Cyprus"), ("Netherlands", "Netherlands"), ("Estonia", "Estonia"), ("Other country", "Other country")],
    area="Area or city",
    msg="Describe your situation in your own words",
    consent="I agree that these details are used to reply to this request.",
    partner="I agree that these details may be shared with a partner who can help with this request.",
    send="Send",
    thanks_t="Thank you",
    thanks_d="Your request has been sent.",
    thanks_i="Thank you. If this address is already confirmed with FormSubmit, we will reply about self-employment, a company or relocation.",
    options=[
        ("Register as self-employed", "Register as self-employed"),
        ("Open a company", "Open a company"),
        ("Bookkeeping and accounting", "Bookkeeping and accounting"),
        ("Tax return", "Tax return"),
        ("Tax advice (residency, non-dom)", "Tax advice (residency, non-dom)"),
        ("VAT", "VAT"),
        ("Relocation and residence permit", "Relocation and residence permit"),
        ("Other", "Other"),
    ],
 ),
 "ru": dict(
    h="Самозанятость, компания или переезд на Кипр? Короткий запрос",
    p="Напишите, идёт ли речь о самозанятости, компании или переезде. Это не расчёт налога.",
    go="Отправить запрос",
    d="Короткая форма для самозанятых, компаний и переезда.",
    title="Работа и переезд",
    interest="Что нужно",
    choose="Выберите услугу",
    country="Страна компании (необязательно)",
    country_none="Не указана",
    countries=[("Cyprus", "Кипр"), ("Netherlands", "Нидерланды"), ("Estonia", "Эстония"), ("Other country", "Другая страна")],
    area="Район или город",
    msg="Опишите свою ситуацию своими словами",
    consent="Я согласен, что эти сведения используются, чтобы ответить на этот запрос.",
    partner="Я согласен, что эти сведения могут быть переданы партнёру, который может помочь с этим запросом.",
    send="Отправить",
    thanks_t="Спасибо",
    thanks_d="Запрос отправлен.",
    thanks_i="Спасибо. Если адрес уже подтверждён в FormSubmit, ответим по самозанятости, компании или переезду.",
    options=[
        ("Register as self-employed", "Регистрация самозанятым"),
        ("Open a company", "Открытие компании"),
        ("Bookkeeping and accounting", "Бухгалтерия и отчётность"),
        ("Tax return", "Налоговая декларация"),
        ("Tax advice (residency, non-dom)", "Налоговая консультация (резидентство, non-dom)"),
        ("VAT", "НДС (VAT)"),
        ("Relocation and residence permit", "Переезд и ВНЖ"),
        ("Other", "Другое"),
    ],
 ),
 "el": dict(
    h="Αυτοεργοδότηση, εταιρεία ή μετεγκατάσταση στην Κύπρο; Στείλτε σύντομο αίτημα",
    p="Γράψτε αν πρόκειται για αυτοεργοδότηση, εταιρεία ή μετακίνηση. Δεν είναι φορολογικός υπολογισμός.",
    go="Στείλτε αίτημα",
    d="Σύντομη φόρμα για αυτοτελώς εργαζομένους, εταιρείες και μετεγκατάσταση.",
    title="Εργασία και μετεγκατάσταση",
    interest="Τι χρειάζεστε",
    choose="Επιλέξτε υπηρεσία",
    country="Χώρα της εταιρείας (προαιρετικό)",
    country_none="Δεν αναφέρεται",
    countries=[("Cyprus", "Κύπρος"), ("Netherlands", "Ολλανδία"), ("Estonia", "Εσθονία"), ("Other country", "Άλλη χώρα")],
    area="Περιοχή ή πόλη",
    msg="Περιγράψτε την περίπτωσή σας με δικά σας λόγια",
    consent="Συμφωνώ ότι αυτά τα στοιχεία χρησιμοποιούνται για απάντηση σε αυτό το αίτημα.",
    partner="Συμφωνώ ότι αυτά τα στοιχεία μπορούν να κοινοποιηθούν σε συνεργάτη που μπορεί να βοηθήσει με αυτό το αίτημα.",
    send="Αποστολή",
    thanks_t="Ευχαριστούμε",
    thanks_d="Το αίτημα στάλθηκε.",
    thanks_i="Ευχαριστούμε. Αν η διεύθυνση έχει ήδη επιβεβαιωθεί στο FormSubmit, θα απαντήσουμε για αυτοεργοδότηση, εταιρεία ή μετεγκατάσταση.",
    options=[
        ("Register as self-employed", "Εγγραφή ως αυτοεργοδοτούμενος"),
        ("Open a company", "Σύσταση εταιρείας"),
        ("Bookkeeping and accounting", "Λογιστική και τήρηση βιβλίων"),
        ("Tax return", "Φορολογική δήλωση"),
        ("Tax advice (residency, non-dom)", "Φορολογική συμβουλή (φορολογική κατοικία, non-dom)"),
        ("VAT", "ΦΠΑ"),
        ("Relocation and residence permit", "Μετεγκατάσταση και άδεια διαμονής"),
        ("Other", "Άλλο"),
    ],
 ),
}
WORK_CONSULT_CALCS = {
    "company-or-self-employed": "Company",
    "net-salary": "Self-employed",
    "non-dom": "Company",
    "tax-residency": "Relocation",
    "compare-countries": "Relocation",
}
def work_consult_href(lang, interest=""):
    from urllib.parse import quote
    path = href(loc(lang, "/consultation/"))
    return path + "?interest=" + quote(interest) if interest else path
def work_consult_card(lang, interest=""):
    a = WORK_CONSULT[lang]
    return (f'<aside class="cta consult-cta"><h2>{e(a["h"])}</h2><p>{e(a["p"])}</p>'
            f'<div class="cta-btns"><a class="go" href="{work_consult_href(lang, interest)}">{e(a["go"])}</a></div></aside>')
def work_consult_form(lang, next_path):
    a = WORK_CONSULT[lang]
    base = LEAD[lang]
    options = f'<option value="" selected>{e(a["choose"])}</option>' + "".join(f'<option value="{e(value)}">{e(label)}</option>' for value, label in a["options"])
    privacy = href(loc(lang, "/privacy/"))
    return f'''<form class="lead" id="workconsultform" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="mycytax work lead">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{e(absu(next_path))}">
<p class="hp"><label>{e(base["honey"])}<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<label class="fld"><span>{e(base["name"])}</span><input name="name" required autocomplete="name"></label>
<label class="fld"><span>{e(base["email"])}</span><input type="email" name="email" required autocomplete="email"></label>
<label class="fld"><span>{e(base["phone"])}</span><input name="phone" required autocomplete="tel"></label>
<label class="fld"><span>{e(a["interest"])}</span><select name="interest" required>{options}</select></label>
<label class="fld"><span>{e(a["area"])}</span><input name="area" required></label>
<label class="fld"><span>{e(a["country"])}</span><select name="company_country"><option value="">{e(a["country_none"])}</option>{"".join(f'<option value="{e(v)}">{e(l)}</option>' for v, l in a["countries"])}</select></label>
<label class="fld"><span>{e(a["msg"])}</span><textarea name="message" required></textarea></label>
<label class="chk"><input type="checkbox" name="consent" value="yes" required><span>{e(a["consent"])} <a href="{privacy}">{e(UI[lang]["privacy"])}</a>.</span></label>
<label class="chk"><input type="checkbox" name="partner_share" value="yes"><span>{e(a["partner"])}</span></label>
<button class="send" type="submit">{e(a["send"])}</button></form>
<script>
(function(){{
  var q=new URLSearchParams(location.search).get("interest")||"";
  var sel=document.querySelector("#workconsultform select[name=interest]");
  if(!sel||!q) return;
  // Older links from calculators and guides use the previous option values.
  var old={{"Self-employed":"Register as self-employed","Company":"Open a company","Relocation":"Relocation and residence permit","Other":"Other"}};
  if(old[q]) q=old[q];
  Array.prototype.forEach.call(sel.options, function(opt){{ if(opt.value===q) sel.value=q; }});
}})();
</script>'''
def work_consultation_page(lang):
    a = WORK_CONSULT[lang]
    path = loc(lang, "/consultation/")
    def alt(l):
        return loc(l, "/consultation/")
    body = (f'<main id="main" class="wrap page"><h1>{e(a["h"])}</h1><p class="lede">{e(a["d"])}</p>'
            f'<p class="banner">{e(DISCLAIMER[lang])}</p>'
            f'{work_consult_form(lang, loc(lang, "/consultation/thanks/"))}'
            f'{site_related_block(lang)}</main>')
    return page_shell(lang, f'{a["title"]} | {SITE}', a["d"], path, alt, body)
def work_consultation_thanks(lang):
    a = WORK_CONSULT[lang]
    path = loc(lang, "/consultation/thanks/")
    def alt(l):
        return loc(l, "/consultation/thanks/")
    body = f'<main id="main" class="wrap page"><h1>{e(a["thanks_t"])}</h1><p>{e(a["thanks_i"])}</p></main>'
    return page_shell(lang, f'{a["thanks_t"]} | {SITE}', a["thanks_d"], path, alt, body, robots="noindex,follow")

# Paid work. No prices: each button opens the consultation form with that service selected.
SERVICE_LIST = (
    ("30-minute property tax consultation", {
        "en": ("30-minute Cyprus property tax consultation",
               "Half an hour on the taxes that apply to a purchase, a sale or a letting you already have in mind. You receive a quote before any time is booked."),
        "ru": ("Консультация по налогам на недвижимость Кипра, 30 минут",
               "Полчаса о налогах на покупку, продажу или аренду, которая у вас уже на примете. Стоимость называют до того, как время будет назначено."),
        "el": ("Συμβουλή 30 λεπτών για φόρους ακινήτου στην Κύπρο",
               "Μισή ώρα για τους φόρους μιας αγοράς, πώλησης ή ενοικίασης που ήδη έχετε στο μυαλό σας. Η τιμή δίνεται πριν κλειστεί χρόνος."),
    }),
    ("Capital gains tax return", {
        "en": ("Capital gains tax return on a property sale",
               "Help preparing the computation on a disposal of immovable property in Cyprus: indexation from the Tax Department table, disposal costs, and any lifetime exemption. The Department still makes the assessment."),
        "ru": ("Декларация по налогу на прирост капитала при продаже",
               "Помощь с расчётом при отчуждении недвижимости на Кипре: индексация по таблице Налогового департамента, расходы на продажу и возможный пожизненный вычет. Оценку всё равно делает департамент."),
        "el": ("Δήλωση φόρου κεφαλαιουχικών κερδών σε πώληση ακινήτου",
               "Βοήθεια στον υπολογισμό διάθεσης ακίνητης ιδιοκτησίας στην Κύπρο: τιμαριθμική αναπροσαρμογή από τον πίνακα του Τμήματος Φορολογίας, έξοδα διάθεσης και τυχόν ισόβια απαλλαγή. Τη βεβαίωση την κάνει το Τμήμα."),
    }),
    ("Trading-criteria form for developers", {
        "en": ("Trading-criteria form for a developer",
               "Preparation of the trading-criteria form where a developer’s sale may be trading income rather than a capital gain. You supply the facts. This is not the Tax Department’s decision."),
        "ru": ("Форма критериев трейдинга для застройщика",
               "Подготовка формы критериев трейдинга, когда продажа застройщика может быть торговым доходом, а не приростом капитала. Факты даёте вы. Это не решение Налогового департамента."),
        "el": ("Έντυπο κριτηρίων εμπορίας για αναπτύκτη",
               "Ετοιμασία του εντύπου κριτηρίων εμπορίας, όπου μια πώληση αναπτύκτη μπορεί να είναι εμπορικό εισόδημα και όχι κεφαλαιουχικό κέρδος. Τα γεγονότα τα δίνετε εσείς. Δεν είναι απόφαση του Τμήματος Φορολογίας."),
    }),
    ("Rental income tax filing", {
        "en": ("Rental income tax filing",
               "Help with the income-tax side of a year’s rent: the statutory 20% deduction, the 2026 bands, and GHS at 2.65% of gross rent. Special Defence Contribution on rent is nil for 2026 on the published rule. A quote comes before the work."),
        "ru": ("Подача налога на доход от аренды",
               "Помощь с подоходным налогом на аренду за год: уставные 20%, шкалы 2026 года и ГЕСИ 2,65% валовой аренды. Сбор на оборону с аренды в 2026 году по опубликованному правилу равен нулю. Стоимость называют до начала работы."),
        "el": ("Υποβολή φόρου εισοδήματος από ενοίκια",
               "Βοήθεια με τον φόρο εισοδήματος ενός έτους ενοικίου: η νόμιμη έκπτωση 20%, οι κλίμακες του 2026 και η ΓεΣΥ στο 2,65% του ακαθάριστου ενοικίου. Η έκτακτη εισφορά για την άμυνα στο ενοίκιο είναι μηδέν για το 2026 κατά τον δημοσιευμένο κανόνα. Η τιμή δίνεται πριν από τη δουλειά."),
    }),
)
QUOTE = {"en": "Request a quote", "ru": "Запросить стоимость", "el": "Ζητήστε προσφορά"}
CHECKLIST = {
 "en": dict(
    h="Buying property in Cyprus: taxes and fees checklist 2026",
    lede="The published taxes on a purchase, and the ones that appear later if you let or sell. Not a fee for this site, and not an assessment of your contract.",
    print="Print or save as PDF",
    fork_h="Transfer fees or VAT, not usually both",
    fork="Gov.cy states that transfer fees are not charged when the transfer is a transaction subject to VAT, if you produce the VAT Department certificate. Where VAT is not charged, the legislation provides a 50% exemption from transfer fees. The 50% is refused where the seller acquired the property in a forced sale under Parts VI and VIA of the Transfer and Mortgage Law 9/1965. The Department of Lands and Surveys scale, before that 50%, is 3% from €0.01 to €85,000, 5% from €85,001 to €170,000, and 8% above €170,000. The bands are slices. On an accepted value of €200,000 with one buyer and no VAT, the full scale is €9,200 and half is €4,600. A contract not deposited within six months can increase the transfer fee by 10% when title is transferred, according to the Department’s leaflet.",
    vat_h="VAT at 19%, or 5% on part of a primary home",
    vat="The standard rate is 19% of the price before VAT. The 5% rate is for a primary and permanent residence, on the first 130 square metres and up to €350,000, and only if the whole buildable area is not over 190 square metres and the whole value is not over €475,000. Between those inner and outer limits only the qualifying portion is at 5%. Over either outer limit the reduced rate is not available. A holiday home, or a flat you will let from the start, is budgeted at 19%. The window for the transitional reduced-rate application ran to 15 June 2026. This checklist does not treat that route as still open.",
    stamp_h="Stamp duty",
    stamp="Law 239(I)/2025 repealed the stamp duty laws from 1 January 2026. A contract drawn up and signed by at least one party on or after that date is not stamped: the duty is €0. A contract that a party signed on or before 31 December 2025 is still on the old scale, capped at €20,000 on one document. The Ministry of Interior checklist has not always been rewritten for the repeal. Say so when you file.",
    cgt_h="If you later sell: capital gains tax at 20%",
    cgt="Capital gains tax is 20% of the gain on disposal of immovable property in Cyprus. The Tax Department reduces the gain for inflation using the official retail price index. This checklist does not store that index: take the ratio from the Department’s table. For an individual, the consolidated Capital Gains Tax Law states a lifetime exemption of €30,000, €50,000 where a farmer sells agricultural land, and €150,000 on a qualifying main residence used by the owner for at least five years (ten years if it is not the first such disposal) on land of up to 1.5 decares. A person does not get both the general exemption and the residence exemption. Companies do not get these lifetime exemptions.",
    rent_h="If you let",
    rent="A 20% deduction from gross rent is the statutory income-tax deduction. From 1 January 2026 the bands for an individual are nil on the first €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000 and 35% above that. Special Defence Contribution on rent is nil for the 2026 tax year, including for domiciled residents. GHS on rental income is 2.65% of the gross rent. An annual ceiling can apply and is not reproduced here.",
    other_h="Costs that are not a tax rate",
    other="Legal fees, the Land Registry search, the fee to deposit the contract, utility deposits and municipal charges are not on a single published percentage. Ask for them in writing. Do not add a national annual property tax: that state tax is not charged for tax years from 2017.",
    gate_h="Get the checklist",
    gate_p="Send your name and email. The checklist then opens in this browser, and you can print it or save it as a PDF. The details are used only to send you the page.",
    send="Send and open the checklist",
 ),
 "ru": dict(
    h="Покупка недвижимости на Кипре: перечень налогов и сборов 2026",
    lede="Опубликованные налоги при покупке и те, что возникают позже, если сдавать или продавать. Это не гонорар сайта и не расчёт по вашему договору.",
    print="Печать или сохранить как PDF",
    fork_h="Сбор за переход или НДС, обычно не оба",
    fork="На Gov.cy указано, что сбор за переход не берут, если переход относится к сделке с НДС и вы приносите справку Департамента НДС. Если НДС нет, закон даёт освобождение на 50% сбора. Эти 50% не дают, если продавец приобрёл объект на принудительной продаже по частям VI и VIA закона 9/1965. Шкала Департамента земель до этих 50%: 3% с €0,01 до €85 000, 5% с €85 001 до €170 000 и 8% сверх €170 000. Диапазоны — это слои. При принятой стоимости €200 000, одном покупателе и без НДС полная шкала — €9 200, половина — €4 600. Договор, не сданный в течение шести месяцев, по буклету департамента может увеличить сбор на 10% при переоформлении.",
    vat_h="НДС 19% или 5% с части основного жилья",
    vat="Обычная ставка — 19% цены без НДС. Ставка 5% — для основного и постоянного жилья, на первые 130 квадратных метров и до €350 000, и только если вся площадь застройки не выше 190 квадратных метров, а вся стоимость не выше €475 000. Между пределами 5% только на подходящую долю. За любым внешним пределом сниженной ставки нет. Жильё для отпуска или квартира, которую сразу сдают, закладывается по 19%. Окно заявления на сниженную ставку по переходному пути закрылось 15 июня 2026 года. Этот перечень не считает тот путь открытым.",
    stamp_h="Гербовый сбор",
    stamp="Закон 239(I)/2025 отменил гербовый сбор с 1 января 2026 года. Договор, составленный и подписанный хотя бы одной стороной в эту дату или позже, не штампуют: сбор €0. Договор, который сторона подписала не позднее 31 декабря 2025 года, всё ещё на старой шкале, не больше €20 000 с одного документа. Перечень Министерства внутренних дел не всегда переписан под отмену. Скажите об этом при подаче.",
    cgt_h="Если потом продадите: налог на прирост капитала 20%",
    cgt="Налог на прирост капитала — 20% с прироста при отчуждении недвижимости на Кипре. Налоговый департамент уменьшает прирост на инфляцию по официальному индексу розничных цен. Этот перечень индекс не хранит: коэффициент берите из таблицы департамента. Для физического лица сводка закона указывает пожизненный вычет €30 000, €50 000, если фермер продаёт сельхозземлю, и €150 000 по основному жилью, которым владелец пользовался не меньше пяти лет (десять лет, если это не первое такое отчуждение), на участке до 1,5 декара. Общий вычет и вычет за жильё вместе не даются. Компании этих пожизненных вычетов не имеют.",
    rent_h="Если будете сдавать",
    rent="Вычет 20% из валовой аренды — уставный вычет для подоходного налога. С 1 января 2026 года шкалы для физического лица: ноль на первые €22 000, 20% до €32 000, 25% до €42 000, 30% до €72 000 и 35% сверх этого. Специальный сбор на оборону с аренды в налоговом 2026 году равен нулю, в том числе для домицилированных резидентов. Взнос ГЕСИ с аренды — 2,65% валовой аренды. Годовой потолок возможен и здесь не воспроизводится.",
    other_h="Расходы, у которых нет налоговой ставки",
    other="Гонорар юриста, поиск в кадастре, пошлина за сдачу договора, залоги коммунальных компаний и муниципальные сборы не сводятся к одному опубликованному проценту. Просите их письменно. Не прибавляйте ежегодный государственный налог на недвижимость: за налоговые годы с 2017-го он не взимается.",
    gate_h="Получить перечень",
    gate_p="Отправьте имя и эл. почту. Перечень откроется в этом браузере, и его можно напечатать или сохранить как PDF. Сведения нужны только чтобы открыть страницу.",
    send="Отправить и открыть перечень",
 ),
 "el": dict(
    h="Αγορά ακινήτου στην Κύπρο: λίστα φόρων και τελών 2026",
    lede="Οι δημοσιευμένοι φόροι σε μια αγορά, και όσοι εμφανίζονται αργότερα αν ενοικιάσετε ή πουλήσετε. Δεν είναι αμοιβή αυτού του ιστοτόπου, ούτε βεβαίωση του συμβολαίου σας.",
    print="Εκτύπωση ή αποθήκευση PDF",
    fork_h="Τέλη μεταβίβασης ή ΦΠΑ, συνήθως όχι και τα δύο",
    fork="Το Gov.cy αναφέρει ότι τα τέλη μεταβίβασης δεν επιβάλλονται όταν η μεταβίβαση αφορά συναλλαγή που υπόκειται σε ΦΠΑ, αν προσκομίσετε το πιστοποιητικό του Τμήματος ΦΠΑ. Όπου δεν επιβάλλεται ΦΠΑ, η νομοθεσία παρέχει απαλλαγή 50% των τελών. Η απαλλαγή 50% δεν δίνεται αν ο πωλητής απέκτησε το ακίνητο σε αναγκαστική πώληση κατά τα Μέρη VI και VIA του Νόμου 9/1965. Η κλίμακα του Κτηματολογίου, πριν από το 50%, είναι 3% από €0,01 έως €85.000, 5% από €85.001 έως €170.000 και 8% πάνω από €170.000. Τα κλιμάκια είναι στρώσεις. Σε αποδεκτή αξία €200.000, με έναν αγοραστή και χωρίς ΦΠΑ, η πλήρης κλίμακα είναι €9.200 και το μισό €4.600. Συμβόλαιο που δεν κατατέθηκε μέσα σε έξι μήνες μπορεί, κατά το φυλλάδιο του Τμήματος, να αυξήσει το τέλος κατά 10% στη μεταβίβαση.",
    vat_h="ΦΠΑ 19% ή 5% σε μέρος κύριας κατοικίας",
    vat="Ο κανονικός συντελεστής είναι 19% της τιμής πριν τον ΦΠΑ. Το 5% είναι για κύρια και μόνιμη κατοικία, στα πρώτα 130 τετραγωνικά μέτρα και έως €350.000, και μόνο αν το συνολικό δομήσιμο δεν υπερβαίνει τα 190 τετραγωνικά μέτρα και η συνολική αξία τα €475.000. Ανάμεσα στα όρια το 5% πιάνει μόνο το επιλέξιμο μέρος. Πάνω από οποιοδήποτε εξωτερικό όριο ο μειωμένος συντελεστής δεν είναι διαθέσιμος. Κατοικία διακοπών, ή διαμέρισμα που θα ενοικιαστεί από την αρχή, υπολογίζεται με 19%. Το παράθυρο για τη μεταβατική αίτηση μειωμένου συντελεστή έτρεξε έως τις 15 Ιουνίου 2026. Αυτή η λίστα δεν θεωρεί την οδό ακόμη ανοιχτή.",
    stamp_h="Χαρτόσημο",
    stamp="Ο Νόμος 239(I)/2025 κατάργησε το χαρτόσημο από την 1η Ιανουαρίου 2026. Συμβόλαιο που καταρτίστηκε και υπογράφηκε από τουλάχιστον ένα μέρος κατά ή μετά την ημερομηνία αυτή δεν χαρτοσημαίνεται: το τέλος είναι €0. Συμβόλαιο που υπέγραψε ένα μέρος έως τις 31 Δεκεμβρίου 2025 παραμένει στην παλιά κλίμακα, με ανώτατο €20.000 σε ένα έγγραφο. Ο κατάλογος του Υπουργείου Εσωτερικών δεν έχει πάντα ξαναγραφεί για την κατάργηση. Πείτε το κατά την κατάθεση.",
    cgt_h="Αν πουλήσετε αργότερα: φόρος κεφαλαιουχικών κερδών 20%",
    cgt="Ο φόρος κεφαλαιουχικών κερδών είναι 20% στο κέρδος από διάθεση ακίνητης ιδιοκτησίας στην Κύπρο. Το Τμήμα Φορολογίας μειώνει το κέρδος για τον πληθωρισμό με τον επίσημο δείκτη τιμών λιανικής. Αυτή η λίστα δεν αποθηκεύει τον δείκτη: πάρτε τον λόγο από τον πίνακα του Τμήματος. Για φυσικό πρόσωπο, ο κωδικοποιημένος νόμος αναφέρει ισόβια απαλλαγή €30.000, €50.000 όταν γεωργός πωλεί γεωργική γη, και €150.000 για κύρια κατοικία που χρησιμοποιήθηκε τουλάχιστον πέντε έτη (δέκα αν δεν είναι η πρώτη τέτοια διάθεση) σε γη έως 1,5 δεκάρια. Δεν δικαιούται κανείς και τη γενική απαλλαγή και την απαλλαγή κατοικίας. Οι εταιρείες δεν έχουν αυτές τις ισόβιες απαλλαγές.",
    rent_h="Αν ενοικιάσετε",
    rent="Η έκπτωση 20% από το ακαθάριστο ενοίκιο είναι η νόμιμη έκπτωση φόρου εισοδήματος. Από την 1η Ιανουαρίου 2026 οι κλίμακες για φυσικό πρόσωπο είναι μηδέν στα πρώτα €22.000, 20% έως €32.000, 25% έως €42.000, 30% έως €72.000 και 35% πάνω από αυτό. Η έκτακτη εισφορά για την άμυνα στο ενοίκιο είναι μηδέν για το φορολογικό έτος 2026, και για κατοίκους με κατοικία. Η εισφορά ΓεΣΥ στο ενοίκιο είναι 2,65% του ακαθάριστου ενοικίου. Ετήσιο ανώτατο μπορεί να ισχύει και δεν αναπαράγεται εδώ.",
    other_h="Έξοδα που δεν είναι φορολογικός συντελεστής",
    other="Η αμοιβή δικηγόρου, η έρευνα στο Κτηματολόγιο, το τέλος κατάθεσης συμβολαίου, οι εγγυήσεις υπηρεσιών και τα δημοτικά τέλη δεν ανάγονται σε ένα δημοσιευμένο ποσοστό. Ζητήστε τα γραπτώς. Μην προσθέτετε ετήσιο κρατικό φόρο ακίνητης ιδιοκτησίας: δεν επιβάλλεται για φορολογικά έτη από το 2017.",
    gate_h="Πάρτε τη λίστα",
    gate_p="Στείλτε όνομα και email. Η λίστα ανοίγει σε αυτόν τον browser και μπορείτε να την εκτυπώσετε ή να την αποθηκεύσετε ως PDF. Τα στοιχεία χρησιμοποιούνται μόνο για να ανοίξει η σελίδα.",
    send="Αποστολή και άνοιγμα της λίστας",
 ),
}

def services_page(lang):
    u = UI[lang]
    intro = {
        "en": "Paid help with Cyprus property tax. Each item is quoted before any work starts. This page does not publish a fee.",
        "ru": "Платная помощь с налогами на недвижимость Кипра. По каждой услуге стоимость называют до начала работы. Эта страница цену не публикует.",
        "el": "Αμειβόμενη βοήθεια με φόρους ακινήτου στην Κύπρο. Κάθε υπηρεσία κοστολογείται πριν αρχίσει η δουλειά. Αυτή η σελίδα δεν δημοσιεύει τιμή.",
    }[lang]
    cards = []
    for value, copy in SERVICE_LIST:
        title, text = copy[lang]
        cards.append(
            f'<article class="card"><h2>{e(title)}</h2><p>{e(text)}</p>'
            f'<a class="more" href="{consult_href(lang, value)}">{e(QUOTE[lang])}</a></article>'
        )
    free_h = {"en": "Free checklist", "ru": "Бесплатный перечень", "el": "Δωρεάν λίστα"}[lang]
    free_p = CHECKLIST[lang]["h"]
    path = loc(lang, "/services/")
    def alt(l):
        return loc(l, "/services/")
    body = (f'<main id="main" class="wrap page"><h1>{e(u["services"])}</h1><p class="lede">{e(intro)}</p>'
            f'<div class="grid">{"".join(cards)}</div>'
            f'<h2 class="sec">{e(free_h)}</h2><p>{e(free_p)}</p>'
            f'<p><a class="go" href="{href(loc(lang, "/buying-checklist/"))}">{e(CHECKLIST[lang]["gate_h"])}</a></p>'
            f'{site_related_block(lang, with_desc=False)}</main>')
    return page_shell(lang, f'{u["services"]} | {SITE}', intro, path, alt, body, service_nodes())

def checklist_gate(lang):
    base = LEAD[lang]
    c = CHECKLIST[lang]
    a = CONSULT[lang]
    privacy = href(loc(lang, "/privacy/"))
    nxt = loc(lang, "/buying-checklist/2026/")
    return f'''<form class="lead" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="mycytax lead">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{e(absu(nxt))}">
<input type="hidden" name="interest" value="Buying property checklist">
<p class="hp"><label>{e(base["honey"])}<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<label class="fld"><span>{e(base["name"])}</span><input name="name" required autocomplete="name"></label>
<label class="fld"><span>{e(base["email"])}</span><input type="email" name="email" required autocomplete="email"></label>
<label class="chk"><input type="checkbox" name="consent" value="yes" required><span>{e(a["consent"])} <a href="{privacy}">{e(UI[lang]["privacy"])}</a>.</span></label>
<button class="send" type="submit">{e(c["send"])}</button></form>'''

def checklist_gate_page(lang):
    c = CHECKLIST[lang]
    path = loc(lang, "/buying-checklist/")
    def alt(l):
        return loc(l, "/buying-checklist/")
    body = (f'<main id="main" class="wrap page"><h1>{e(c["gate_h"])}</h1>'
            f'<p class="lede">{e(c["h"])}</p><p>{e(c["gate_p"])}</p>'
            f'{checklist_gate(lang)}</main>')
    return page_shell(lang, f'{c["h"]} | {SITE}', c["gate_p"], path, alt, body, robots="noindex,follow")

def _checklist_links(lang):
    labels = {
        "en": ("Transfer fees", "VAT", "Stamp duty", "Capital gains", "Rental income", "Total cost of buying"),
        "ru": ("Сборы за переход", "НДС", "Гербовый сбор", "Прирост капитала", "Аренда", "Полная стоимость покупки"),
        "el": ("Τέλη μεταβίβασης", "ΦΠΑ", "Χαρτόσημο", "Κεφαλαιουχικά κέρδη", "Ενοίκιο", "Συνολικό κόστος αγοράς"),
    }[lang]
    slugs = (
        ("/calculators/transfer-fees/", labels[0]),
        ("/calculators/vat/", labels[1]),
        ("/calculators/stamp-duty/", labels[2]),
        ("/calculators/capital-gains/", labels[3]),
        ("/calculators/rental-yield/", labels[4]),
        ("/guides/total-cost/", labels[5]),
    )
    return " ".join(f'<a href="{href(loc(lang, path))}">{e(label)}</a>' for path, label in slugs)

def checklist_page(lang):
    c = CHECKLIST[lang]
    u = UI[lang]
    path = loc(lang, "/buying-checklist/2026/")
    def alt(l):
        return loc(l, "/buying-checklist/2026/")
    sources = (
        ("Calculation of transfer fees, Gov.cy", "https://www.gov.cy/en/service/calculation-of-real-estates-transfer-fees/"),
        ("Sale and exchange fees, Department of Lands and Surveys", "https://portal.dls.moi.gov.cy/en/application_forms/polisi-antallagi/"),
        ("VAT 5% tool, Gov.cy", "https://www.gov.cy/mof-tfa/en/documents/vat-5-calculation-tool-for-the-purchase-building-of-a-house/"),
        ("Repeal of stamp duty, KPMG note on the Tax Department announcement", "https://kpmg.com/us/en/taxnewsflash/news/2026/01/tnf-cyprus-repeal-of-stamp-duty-laws.html"),
        ("Capital Gains Tax Law section 5, CyLaw", "https://cylaw.org/nomoi/enop/ind/1980_1_52/section-sca7e654bc-d0c0-9dd6-06d7-c735c009387b.html"),
        ("Rental income, Tax Department", "https://www.mof.gov.cy/mof/TAX/taxdep.nsf/All/04BF7957A056E21DC225873D0038367D"),
        ("Tax residency and defence contribution on rent, Gov.cy", "https://www.gov.cy/mof-tax/en/documents/tax-residency-domicility/"),
        ("Tax Facts and Figures 2026, PwC Cyprus", "https://www.pwc.com.cy/en/publications/assets/tff-eng-2026.pdf"),
    )
    src = "".join(f'<li><a href="{e(url)}">{e(name)}</a></li>' for name, url in sources)
    body = f'''<main id="main" class="wrap page print-doc">
<p class="no-print"><button type="button" class="go" onclick="window.print()">{e(c["print"])}</button></p>
<h1>{e(c["h"])}</h1><p class="lede">{e(c["lede"])}</p>
<p class="banner">{e(DISCLAIMER[lang])}</p>
<div class="body">
<h2 id="step-1">{e(c["fork_h"])}</h2><p>{e(c["fork"])}</p>
<h2 id="step-2">{e(c["vat_h"])}</h2><p>{e(c["vat"])}</p>
<h2 id="step-3">{e(c["stamp_h"])}</h2><p>{e(c["stamp"])}</p>
<h2 id="step-4">{e(c["cgt_h"])}</h2><p>{e(c["cgt"])}</p>
<h2 id="step-5">{e(c["rent_h"])}</h2><p>{e(c["rent"])}</p>
<h2 id="step-6">{e(c["other_h"])}</h2><p>{e(c["other"])}</p>
<p>{_checklist_links(lang)}</p>
</div>
<section class="src"><h2>{e(u["sources"])}</h2><ul>{src}</ul></section>
</main>'''
    steps = []
    for position, key_h, key_t in (
        (1, "fork_h", "fork"), (2, "vat_h", "vat"), (3, "stamp_h", "stamp"),
        (4, "cgt_h", "cgt"), (5, "rent_h", "rent"), (6, "other_h", "other"),
    ):
        steps.append({
            "@type": "HowToStep",
            "position": position,
            "name": c[key_h],
            "text": c[key_t],
            "url": absu(path) + "#step-" + str(position),
        })
    howto = {"@context":"https://schema.org","@type":"HowTo","name":c["h"],"description":c["lede"],
             "inLanguage":lang,"step":steps}
    return page_shell(lang, f'{c["h"]} | {SITE}', c["lede"], path, alt, body, [howto], robots="noindex,follow")

def contact_href(lang, kind):
    return href(loc(lang, "/contact/")) + "?type=" + kind
def lead_card(lang):
    a = LEAD[lang]
    return (f'<aside class="cta"><h2>{e(a["h"])}</h2><p>{e(a["p"])}</p><div class="cta-btns">'
            f'<a class="go" href="{contact_href(lang,"buy")}">{e(a["buy"])}</a>'
            f'<a class="go alt" href="{contact_href(lang,"sell")}">{e(a["sell"])}</a></div></aside>')
def form(lang, next_path):
    a = LEAD[lang]
    types = [("buy", a["buyv"], a["buyl"]), ("sell", a["sellv"], a["selll"]), ("rent", a["rentv"], a["rentl"])]
    radios = "".join(
        f'<label class="chk"><input type="radio" name="request_choice" data-rtype="{k}" value="{e(v)}"><span>{e(lab)}</span></label>'
        for k, v, lab in types)
    props = "".join(f'<option value="{e(v)}">{e(lab)}</option>' for v, lab in a["props"])
    return f'''<form class="lead" id="leadform" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
<input type="hidden" name="_subject" id="leadsubject" value="MyCyTax lead: Buy consultation">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="true">
<input type="hidden" name="_next" value="{e(absu(next_path))}">
<input type="hidden" name="request type" id="requesttype" value="Buy consultation">
<p class="hp"><label>{e(a["honey"])}<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<fieldset class="choices"><legend>{e(a["type"])}</legend>{radios}</fieldset>
<label class="fld"><span>{e(a["name"])}</span><input name="name" required autocomplete="name"></label>
<label class="fld"><span>{e(a["email"])}</span><input type="email" name="email" required autocomplete="email"></label>
<label class="fld"><span>{e(a["phone"])}</span><input name="phone" required autocomplete="tel"></label>
<label class="fld"><span>{e(a["prop"])}</span><select name="property type">{props}</select></label>
<label class="fld"><span>{e(a["area"])}</span><input name="area or city" required></label>
<label class="fld"><span>{e(a["budget"])}</span><input name="budget or expected price" inputmode="decimal"></label>
<label class="fld"><span>{e(a["msg"])}</span><textarea name="message" required style="min-height:140px;font:inherit;padding:10px;border:1px solid #d5cbbd;border-radius:10px"></textarea></label>
<label class="chk"><input type="checkbox" name="consent" value="yes" required><span>{e(a["consent"])}</span></label>
<button class="send" type="submit">{e(a["send"])}</button></form>
<script>
(function(){{
  var map={{buy:"Buy consultation",sell:"Sell",rent:"Rent out"}};
  var q=new URLSearchParams(location.search).get("type")||"buy";
  if(!map[q]) q="buy";
  function setType(key){{
    var label=map[key]||map.buy;
    document.getElementById("requesttype").value=label;
    document.getElementById("leadsubject").value="MyCyTax lead: "+label;
    document.querySelectorAll("[data-rtype]").forEach(function(el){{el.checked=el.getAttribute("data-rtype")===(map[key]?key:"buy");}});
  }}
  setType(q);
  document.querySelectorAll("[data-rtype]").forEach(function(el){{
    el.addEventListener("change", function(){{ if(el.checked) setType(el.getAttribute("data-rtype")); }});
  }});
}})();
</script>'''

def home_hub_html(lang):
    """Explanatory hub: where to start by situation, key figures and how they are checked."""
    H = {k: (deep_calc.localize(lang, v) if isinstance(v, str) else v) for k, v in home_hub.HUB[lang].items()}
    parts = [f'<section class="body hub"><h2 class="sec">{e(H["h"])}</h2><p>{e(H["intro"])}</p>']
    for key, calcs, guides in home_hub.PATHS:
        title, text = (deep_calc.localize(lang, x) for x in H["paths"][key])
        cl = "".join(f'<li><a href="{href(loc(lang, "/calculators/"+c+"/"))}">{e(CALCS[c][lang][0])}</a></li>' for c in calcs)
        gl = "".join(f'<li><a href="{href(loc(lang, "/guides/"+g+"/"))}">{e(load_md(lang, g)[0]["title"])}</a></li>'
                     for g in guides if g in GUIDES and g not in THIN_GUIDES and lang not in GUIDES[g]["missing"])
        parts.append(f'<h3>{e(title)}</h3><p>{e(text)}</p><p class="rel-title">{e(H["paths_h_calcs"])}</p><ul>{cl}</ul>'
                     + (f'<p class="rel-title">{e(H["paths_h_guides"])}</p><ul>{gl}</ul>' if gl else ""))
    facts = "".join(f"<li>{e(deep_calc.localize(lang, f))}</li>" for f in H["facts"])
    parts.append(f'<h2 class="sec">{e(H["facts_h"])}</h2><ul>{facts}</ul>'
                 f'<h2 class="sec">{e(H["how_h"])}</h2><p>{e(deep_calc.localize(lang, H["how"]))}</p></section>')
    return "".join(parts)

def home(lang):
    u = UI[lang]
    def alt(l):
        return loc(l, "/")
    title, desc, intro = u["home_h"], u["home_desc"], u["home_intro"]
    cards = []
    for slug in CALC_ORDER:
        t, d = CALCS[slug][lang]
        cards.append(f'<article class="card"><h2>{e(t)}</h2><p>{e(d)}</p><a class="more" href="{href(loc(lang, "/calculators/"+slug+"/"))}">{e(u["open"])}</a></article>')
    guides = []
    for slug in GUIDE_ORDER_VISIBLE:
        meta, _ = load_md(lang, slug)
        guides.append(f'<article class="card"><h3>{e(meta["title"])}</h3><p>{e(meta["description"])}</p><a class="more" href="{href(loc(lang, "/guides/"+slug+"/"))}">{e(u["read"])}</a></article>')
    ld = [{"@context":"https://schema.org","@type":"WebSite","name":SITE,"url":absu(alt(lang)),"inLanguage":lang,
           "publisher":{"@id":absu("/") + "#organization"}}] + service_nodes()
    body = f'''<main id="main"><div class="wrap hero"><h1>{e(title)}</h1><p class="lede">{e(intro)}</p>
<p class="banner">{e(DISCLAIMER[lang])}</p>
<p><a href="{href(loc(lang, "/guides/for-foreigners/"))}">{e(u["foreigners"])}</a></p>{ad("home-top")}</div>
<div class="wrap">{home_hub_html(lang)}<h2 class="sec">{e(u["calcs"])}</h2><div class="grid">{"".join(cards)}</div>
<h2 class="sec">{e(u["guides"])}</h2><div class="grid">{"".join(guides)}</div>
{site_related_block(lang)}{lead_card(lang)}{ad("home-bottom")}
{news_block(lang)}</div></main>'''
    return page_shell(lang, f"{title} | {SITE}", desc, alt(lang), alt, body, ld)

def listing(lang, kind):
    u = UI[lang]
    if kind == "calculators":
        title, desc, items = u["calcs"], u["list_calcs"], CALC_ORDER
        def card(slug):
            t, d = CALCS[slug][lang]
            return f'<article class="card"><h2>{e(t)}</h2><p>{e(d)}</p><a class="more" href="{href(loc(lang, "/calculators/"+slug+"/"))}">{e(u["open"])}</a></article>'
        path = loc(lang, "/calculators/")
    else:
        title, desc, items = u["guides"], u["list_guides"], GUIDE_ORDER_VISIBLE
        def card(slug):
            meta, _ = load_md(lang, slug)
            return f'<article class="card"><h2>{e(meta["title"])}</h2><p>{e(meta["description"])}</p><a class="more" href="{href(loc(lang, "/guides/"+slug+"/"))}">{e(u["read"])}</a></article>'
        path = loc(lang, "/guides/")
    def alt(l, kind=kind):
        return loc(l, "/calculators/" if kind == "calculators" else "/guides/")
    body = f'<main id="main" class="wrap page"><h1>{e(title)}</h1><p class="lede">{e(desc)}</p><div class="grid">{"".join(card(s) for s in items)}</div></main>'
    return page_shell(lang, f"{title} | {SITE}", desc, path if path.endswith("/") else path+"/", alt, body)

# One unobtrusive offer under a calculator that names a partner. The button URL comes from affiliates.js.
# guide is an internal article, not a partner.
CALC_OFFERS = {
 "capital-gains": {
    "key": "ledger",
    "guide": "store-savings-and-crypto",
    "en": {
        "h": "Where anything you still hold should sit",
        "p": "The result is the tax on one sale, not a plan for the rest. Cash from a property sale usually belongs in a bank while you decide. If part of what you already hold is crypto, a hardware wallet such as a Ledger keeps the keys offline instead of on an exchange. Crypto prices can fall sharply. This is not a suggestion to turn the proceeds into crypto.",
        "btn": "See Ledger",
        "more": "How to store savings and crypto",
    },
    "ru": {
        "h": "Где держать то, что у вас остаётся",
        "p": "Результат — налог с одной продажи, а не план для остального. Деньги от продажи недвижимости обычно лежат в банке, пока вы решаете. Если часть того, что у вас уже есть, — это криптовалюта, аппаратный кошелёк вроде Ledger держит ключи офлайн, а не на бирже. Цены на криптовалюту могут сильно упасть. Это не предложение перевести выручку в криптовалюту.",
        "btn": "Открыть Ledger",
        "more": "Как хранить сбережения и криптовалюту",
    },
    "el": {
        "h": "Πού να κάθεται ό,τι σας μένει",
        "p": "Το αποτέλεσμα είναι ο φόρος μίας πώλησης, όχι σχέδιο για τα υπόλοιπα. Μετρητά από πώληση ακινήτου συνήθως ανήκουν σε τράπεζα όσο αποφασίζετε. Αν μέρος όσων ήδη κρατάτε είναι κρυπτοστοιχείο, ένα hardware πορτοφόλι όπως το Ledger κρατά τα κλειδιά εκτός σύνδεσης, όχι σε ανταλλακτήριο. Οι τιμές μπορούν να πέσουν απότομα. Δεν είναι πρόταση να μετατρέψετε το προϊόν σε κρυπτοστοιχείο.",
        "btn": "Δείτε το Ledger",
        "more": "Πώς να φυλάξετε αποταμιεύσεις και κρυπτοστοιχεία",
    },
 },
 "rental-yield": {
    "key": "interactivebrokers",
    "guide": "international-brokers",
    "en": {
        "h": "Rent you do not spend",
        "p": "The yield after tax is an illustration of one year, not a forecast. Money left after tax can stay in the bank that receives the rent. Some owners move a surplus they can leave untouched to a broker such as Interactive Brokers. A broker account can fall in value. Tax on the rent is separate from any later gain or loss. This is not advice to invest the rent.",
        "btn": "See Interactive Brokers",
        "more": "How to think about a broker account",
    },
    "ru": {
        "h": "Аренда, которую вы не тратите",
        "p": "Доходность после налога — иллюстрация одного года, не прогноз. Деньги после налога могут остаться в банке, куда приходит аренда. Кто-то переводит остаток, который можно не трогать, брокеру вроде Interactive Brokers. Брокерский счёт может подешеветь. Налог с аренды отдельно от последующей прибыли или убытка. Это не совет вкладывать аренду.",
        "btn": "Открыть Interactive Brokers",
        "more": "Как думать о брокерском счёте",
    },
    "el": {
        "h": "Ενοίκιο που δεν ξοδεύετε",
        "p": "Η απόδοση μετά τον φόρο είναι εικόνα μίας χρονιάς, όχι πρόβλεψη. Τα χρήματα μετά τον φόρο μπορούν να μείνουν στην τράπεζα που εισπράττει το ενοίκιο. Κάποιοι μεταφέρουν πλεόνασμα που μπορούν να αφήσουν άθικτο σε χρηματιστή όπως η Interactive Brokers. Ένας λογαριασμός χρηματιστή μπορεί να χάσει αξία. Ο φόρος του ενοικίου είναι χωριστά από οποιοδήποτε μεταγενέστερο κέρδος ή ζημία. Δεν είναι συμβουλή να επενδύσετε το ενοίκιο.",
        "btn": "Δείτε την Interactive Brokers",
        "more": "Πώς να σκέφτεστε έναν λογαριασμό χρηματιστή",
    },
 },
}

def calc_offer(lang, slug):
    """Small box under a calculator. Empty when this calculator has no offer."""
    spec = CALC_OFFERS.get(slug)
    if not isinstance(spec, dict):
        return ""
    text = spec.get(lang) if isinstance(spec.get(lang), dict) else None
    url = affiliate_href(spec.get("key"))
    if not text or not url or not text.get("h") or not text.get("p") or not text.get("btn"):
        return ""
    guide = spec.get("guide") or ""
    more = ""
    if guide and text.get("more"):
        more = (
            f'<p class="aff-more"><a href="{href(loc(lang, "/guides/" + guide + "/"))}">'
            f'{e(text["more"])}</a></p>'
        )
    u = UI[lang]
    return (
        f'<aside class="aff-offer aff-calc" data-affiliate-widget="{e(spec["key"])}">'
        f'<h2>{e(text["h"])}</h2><p>{e(text["p"])}</p>'
        f'<a class="aff-btn" data-affiliate="{e(spec["key"])}" href="{e(url)}" '
        f'rel="{AFF_REL}" target="_blank">{e(text["btn"])}</a>'
        f"{more}"
        f'<p class="aff-disclosure">{e(u["aff_note"])} '
        f'<a href="{href(loc(lang, "/affiliate-disclosure/"))}">{e(u["affiliates"])}</a>.</p>'
        f"</aside>\n"
    )

COMPARE_COUNTRY_LINKS = (
    ("United Kingdom", "Великобритания", "Ηνωμένο Βασίλειο", "uk"),
    ("Germany", "Германия", "Γερμανία", "germany"),
    ("Russia", "Россия", "Ρωσία", "russia"),
    ("Ukraine", "Украина", "Ουκρανία", "ukraine"),
    ("Israel", "Израиль", "Ισραήλ", "israel"),
    ("France", "Франция", "Γαλλία", "france"),
    ("Italy", "Италия", "Ιταλία", "italy"),
    ("Netherlands", "Нидерланды", "Ολλανδία", "netherlands"),
    ("Poland", "Польша", "Πολωνία", "poland"),
    ("Sweden", "Швеция", "Σουηδία", "sweden"),
    ("Ireland", "Ирландия", "Ιρλανδία", "ireland"),
    ("United States", "США", "Ηνωμένες Πολιτείες", "united-states"),
    ("India", "Индия", "Ινδία", "india"),
    ("South Africa", "Южная Африка", "Νότια Αφρική", "south-africa"),
    ("Malta", "Мальта", "Μάλτα", "malta"),
    ("Portugal", "Португалия", "Πορτογαλία", "portugal"),
    ("Greece", "Греция", "Ελλάδα", "greece"),
    ("United Arab Emirates", "ОАЭ", "Ηνωμένα Αραβικά Εμιράτα", "uae"),
)

def compare_country_links(lang):
    idx = {"en": 0, "ru": 1, "el": 2}[lang]
    heads = {
        "en": "One page per country",
        "ru": "Отдельная страница по стране",
        "el": "Μία σελίδα ανά χώρα",
    }
    items = "".join(
        f'<li><a href="{href(loc(lang, "/guides/for-foreigners/cyprus-vs-" + slug + "/"))}">{e(row[idx])}</a></li>'
        for row in COMPARE_COUNTRY_LINKS
        for slug in (row[3],)
        if "for-foreigners/cyprus-vs-" + slug not in THIN_GUIDES
    )
    return f"<h2>{e(heads[lang])}</h2><ul>{items}</ul>"

def embed_paths(lang, slug):
    """(embed path, full calculator path) for one language."""
    return loc(lang, f"/embed/{slug}/"), loc(lang, f"/calculators/{slug}/")

def embed_snippet(lang, slug, width, height):
    """Iframe plus the backlink that sits outside it. The anchor is dofollow."""
    embed, full = embed_paths(lang, slug)
    title = CALCS[slug][lang][0]
    return (
        f'<iframe src="{absu(embed)}" width="{width}" height="{height}" '
        f'style="border:0;max-width:100%" title="{e(title)}"></iframe>'
        f'<p><a href="{absu(full)}">{e(EMBED[lang]["anchor"])}</a></p>'
    )

def embed_box(lang, slug):
    """Presets and a copyable snippet. Used under the calculator and on /embed/."""
    copy = EMBED[lang]
    embed, full = embed_paths(lang, slug)
    title = CALCS[slug][lang][0]
    width, height, _key = EMBED_PRESETS[1]
    buttons = []
    for preset_w, preset_h, key in EMBED_PRESETS:
        pressed = "true" if key == "medium" else "false"
        label = f"{copy[key]} {preset_w}×{preset_h}"
        buttons.append(
            f'<button type="button" data-width="{e(preset_w)}" data-height="{e(preset_h)}" '
            f'aria-pressed="{pressed}">{e(label)}</button>'
        )
    return (
        f'<section class="embed-box" data-embed data-src="{e(absu(embed))}" '
        f'data-href="{e(absu(full))}" data-title="{e(title)}" data-anchor="{e(copy["anchor"])}">'
        f'<h2>{e(copy["box_h"])}</h2><p>{e(copy["box_p"])}</p>'
        f'<div class="embed-sizes" role="group" aria-label="{e(copy["sizes"])}">{"".join(buttons)}</div>'
        f'<textarea readonly rows="4" spellcheck="false" aria-label="{e(EMBED[lang]["copy"])}" data-embed-code>{e(embed_snippet(lang, slug, width, height))}</textarea>'
        f'<button type="button" class="go embed-copy" data-embed-copy data-label="{e(copy["copy"])}" '
        f'data-done="{e(copy["copied"])}">{e(copy["copy"])}</button></section>'
    )

def embed_script():
    """Rewrite the snippet when a size is chosen, and copy it."""
    return (
        "<script>(function(){"
        "function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\"/g,'&quot;');}"
        "function snippet(box,w,h){"
        "return '<iframe src=\"'+esc(box.getAttribute('data-src'))+'\" width=\"'+esc(w)+'\" height=\"'+esc(h)+'\" style=\"border:0;max-width:100%\" title=\"'+esc(box.getAttribute('data-title'))+'\"></iframe><p><a href=\"'+esc(box.getAttribute('data-href'))+'\">'+esc(box.getAttribute('data-anchor'))+'</a></p>';"
        "}"
        "document.querySelectorAll('[data-embed]').forEach(function(box){"
        "var code=box.querySelector('[data-embed-code]');"
        "function apply(btn){"
        "box.querySelectorAll('[data-width]').forEach(function(b){b.setAttribute('aria-pressed',b===btn?'true':'false');});"
        "code.value=snippet(box,btn.getAttribute('data-width'),btn.getAttribute('data-height'));"
        "}"
        "box.querySelectorAll('[data-width]').forEach(function(btn){btn.addEventListener('click',function(){apply(btn);});});"
        "var copy=box.querySelector('[data-embed-copy]');"
        "if(!copy)return;"
        "copy.addEventListener('click',function(){"
        "var text=code.value;"
        "function done(){copy.setAttribute('data-copied','1');copy.textContent=copy.getAttribute('data-done');"
        "window.setTimeout(function(){copy.removeAttribute('data-copied');copy.textContent=copy.getAttribute('data-label');},2000);}"
        "if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done,function(){code.focus();code.select();try{document.execCommand('copy');}catch(err){}done();});}"
        "else{code.focus();code.select();try{document.execCommand('copy');}catch(err){}done();}"
        "});"
        "});"
        "})();</script>"
    )

def embed_page(lang, slug):
    """Calculator only, for an iframe. No site chrome, no ads, not indexed.

    Framing is allowed here and nowhere else: a CSP meta on this document, and
    a matching path in /_headers for hosts that apply that file. GitHub Pages
    does not send custom headers, and it does not send X-Frame-Options, so the
    frame works. The powered-by link has no rel, so it is dofollow.
    """
    if slug not in CALC_IDS:
        raise SystemExit(f"no calculator id for embed: {slug}")
    title, _desc = CALCS[slug][lang]
    embed, full = embed_paths(lang, slug)
    block = (seo_blocks.CALC_BLOCKS.get(slug) or {}).get(lang)
    kw = (block or {}).get("keywords") or title
    app_ld = {"@context": "https://schema.org", "@type": ["WebApplication", "SoftwareApplication"],
              "name": title, "applicationCategory": APP_CATEGORY.get(slug, "FinanceApplication"), "operatingSystem": "Web",
              "url": absu(full), "description": _desc, "inLanguage": lang, "keywords": kw,
              "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
              "isAccessibleForFree": True, "publisher": org()}
    # GA4 loads with consent denied by default (cookieless pings); the embed flag separates
    # use inside other sites' iframes from use on mycytax.com in reports.
    ga = ga4_snippet()
    if ga:
        ga = ga.replace(f'gtag("config","{e(GA4_ID)}");', f'gtag("config","{e(GA4_ID)}",{{embedded:"yes"}});')
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8">'
        f'<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<meta name="robots" content="noindex,follow">'
        f'<meta name="keywords" content="{e(kw)}">'
        f'{consent_bootstrap()}{ga}'
        f'<script type="application/ld+json">{json.dumps(app_ld, ensure_ascii=False)}</script>'
        f'<meta http-equiv="Content-Security-Policy" content="frame-ancestors *;">'
        f"<title>{e(title)}</title>"
        f'<link rel="canonical" href="{absu(embed)}">'
        f'<link rel="stylesheet" href="{href("/assets/style.css")}"></head>'
        f'<body class="embed"><main id="main" class="embed-main">'
        f"<h1>{e(title)}</h1>"
        f'<div id="calc" data-calc="{e(CALC_IDS[slug])}"></div>'
        f'<p class="embed-credit"><a href="{absu(full)}" target="_top">{e(EMBED[lang]["powered"])}</a></p>'
        f'<p class="fine">{e(UI[lang]["disclaimer"])}</p>'
        f"</main>"
        f'<script src="{href("/assets/calc.js")}" defer></script></body></html>'
    )

def embed_landing(lang):
    """Indexable list of every embeddable calculator, with the same snippet."""
    copy = EMBED[lang]
    path = loc(lang, "/embed/")
    def alt(l):
        return loc(l, "/embed/")
    blocks = []
    for slug in CALC_ORDER:
        title, desc = CALCS[slug][lang]
        embed, full = embed_paths(lang, slug)
        blocks.append(
            f"<section><h2>{e(title)}</h2><p>{e(desc)}</p>"
            f'<p class="embed-links"><a href="{href(full)}">{e(UI[lang]["open"])}</a>'
            f' · <a href="{href(embed)}">{e(copy["preview"])}</a></p>'
            f"{embed_box(lang, slug)}</section>"
        )
    ld = [{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": copy["h"],
        "description": copy["desc"],
        "url": absu(path),
        "inLanguage": lang,
        "isPartOf": {"@type": "WebSite", "name": SITE, "url": absu(loc(lang, "/"))},
    }]
    body = (
        f'<main id="main" class="wrap page"><h1>{e(copy["h"])}</h1>'
        f'<p class="lede">{e(copy["lede"])}</p>'
        f'<div class="embed-list">{"".join(blocks)}</div>'
        f"{embed_script()}</main>"
    )
    return page_shell(lang, f'{copy["h"]} | {SITE}', copy["desc"], path, alt, body, ld)

def embed_headers():
    """Framing rules for hosts that read a Netlify or Cloudflare _headers file.

    GitHub Pages ignores this file. The rules still name the only paths that
    may be framed: each calculator embed, in each language, and not the
    landing page or the rest of the site.
    """
    lines = [
        "# Only the lightweight calculator embeds may be framed by other sites.",
        "# GitHub Pages ignores this file. Netlify and Cloudflare Pages apply it.",
        "# frame-ancestors in a meta tag is ignored by browsers, so the allow",
        "# also lives here. On an embed path it replaces the site-wide rule.",
        "/*",
        "  X-Frame-Options: SAMEORIGIN",
        "  Content-Security-Policy: frame-ancestors 'self'",
        "",
    ]
    for lang in LANGS:
        for slug in CALC_ORDER:
            for suffix in ("", "/", "/index.html"):
                lines.append(loc(lang, f"/embed/{slug}{suffix}"))
                lines.append("  X-Frame-Options: ALLOWALL")
                lines.append("  Content-Security-Policy: frame-ancestors *")
                lines.append("  X-Robots-Tag: noindex, follow")
                lines.append("")
    return "\n".join(lines)

def crumb_nav(lang, path, title):
    """Visible trail that matches the BreadcrumbList on the same page."""
    items = breadcrumbs(lang, path, title)["itemListElement"]
    parts = []
    last = len(items) - 1
    for index, item in enumerate(items):
        name = item.get("name") or ""
        if index == last:
            parts.append(f'<span aria-current="page">{e(name)}</span>')
        else:
            parts.append(f'<a href="{e(item.get("item") or "")}">{e(name)}</a>')
    return f'<nav class="crumbs" aria-label="Breadcrumb">{"".join(parts)}</nav>'

def _link_list(lang, pairs):
    return "".join(
        f'<li><a href="{href(loc(lang, path))}">{e(label)}</a></li>'
        for label, path in pairs
        if label and path
    )


RELATED_H = {"en": "Related guides", "ru": "Читайте также", "el": "Διαβάστε επίσης"}
_REL_STOP = {
    "the","a","an","and","or","of","to","in","on","for","with","from","by","at","is","are",
    "was","were","be","this","that","it","as","its","your","you","our","new","how","what",
    "why","when","where","who","can","will","may","not","into","over","after","before",
    "about","than","then","also","more","most","some","any","all","out","up","if","but",
    "cyprus","кипр","кипра","кипре","кипру","κύπρος","κύπρο","tax","taxes","calculator",
    "guide","guides","налог","налоги","калькулятор","гайд","φόρος","φόροι","οδηγός",
    "и","в","на","по","с","для","или","как","что","это","от","из","за","к","о","об",
    "και","το","η","ο","να","σε","με","από","για","τα","τις","τον","την","του","της",
}
_REL_CATALOG = None

def _rel_tokens(*parts):
    text = " ".join(str(x) for x in parts if x)
    text = re.sub(r"[-_/]+", " ", text.lower())
    words = re.findall(r"[a-zа-яёά-ω]{3,}", text, re.I)
    return {w.casefold() for w in words if w.casefold() not in _REL_STOP}

def related_catalog():
    """Guides and calculators in all languages. Rebuilt each process; safe to call often."""
    global _REL_CATALOG
    if _REL_CATALOG is not None:
        return _REL_CATALOG
    items = []
    for slug, g in GUIDES.items():
        if slug in THIN_GUIDES:
            continue
        titles, descs, missing = {}, {}, set(g.get("missing") or ())
        for lang in ("en", "ru", "el"):
            if lang in missing:
                continue
            meta, _ = load_md(lang, slug)
            titles[lang] = meta["title"]
            descs[lang] = meta.get("description") or ""
        items.append({"kind": "guide", "slug": slug, "section": slug.split("/")[0],
                      "titles": titles, "descs": descs, "missing": missing,
                      "path": f"/guides/{slug}/"})
    for slug, c in CALCS.items():
        items.append({"kind": "calc", "slug": slug, "section": "calculators",
                      "titles": {lang: c[lang][0] for lang in ("en", "ru", "el")},
                      "descs": {lang: c[lang][1] for lang in ("en", "ru", "el")},
                      "missing": set(), "path": f"/calculators/{slug}/"})
    _REL_CATALOG = items
    return items

def _rel_score(cur, other, lang):
    score = 0
    if cur and other["section"] == cur["section"]:
        score += 80
    if cur and other["kind"] == cur["kind"] == "guide":
        score += 60
    if cur and other["kind"] == cur["kind"] == "calc":
        score += 50
    if cur:
        score += 8 * len(_rel_tokens(cur["slug"], cur["titles"].get(lang, ""), cur["descs"].get(lang, ""))
                         & _rel_tokens(other["slug"], other["titles"].get(lang, ""), other["descs"].get(lang, "")))
    return score

def pick_related_pages(lang, kind, slug, exclude_paths=None, n=6):
    cur_path = loc(lang, f"/guides/{slug}/" if kind == "guide" else f"/calculators/{slug}/")
    exclude = set(exclude_paths or [])
    exclude.add(cur_path)
    items = [x for x in related_catalog() if lang not in x["missing"] and loc(lang, x["path"]) not in exclude]
    cur = next((x for x in related_catalog() if x["kind"] == kind and x["slug"] == slug), None)
    scored = sorted(items, key=lambda x: _rel_score(cur, x, lang), reverse=True)
    picked = []
    if kind == "guide":
        for x in scored:
            if x["kind"] == "guide":
                picked.append(x)
            if len(picked) >= n:
                break
        for x in scored:
            if len(picked) >= n:
                break
            if x not in picked:
                picked.append(x)
    else:
        calcs, guides = [], []
        for x in scored:
            if x["kind"] == "guide":
                if len(guides) < 2:
                    guides.append(x)
            elif len(calcs) < 4:
                calcs.append(x)
            if len(calcs) >= 4 and len(guides) >= 2:
                break
        picked = calcs + guides
        for x in scored:
            if len(picked) >= 4:
                break
            if x not in picked:
                picked.append(x)
    return picked[:n]

def related_pages_ld(lang, items):
    if not items:
        return None
    return {"@context": "https://schema.org", "@type": "ItemList", "name": RELATED_H[lang],
            "itemListElement": [
                {"@type": "ListItem", "position": i, "name": x["titles"][lang],
                 "url": absu(loc(lang, x["path"]))}
                for i, x in enumerate(items, 1)]}

def related_pages_block(lang, items):
    if not items:
        return ""
    lis = []
    for x in items:
        path = href(loc(lang, x["path"]))
        title = e(x["titles"][lang])
        desc = e(x["descs"][lang][:160]) if x["descs"].get(lang) else ""
        desc_html = f'<span class="rel-desc">{desc}</span>' if desc else ""
        lis.append(f'<li><a href="{path}"><span class="rel-title">{title}</span>{desc_html}</a></li>')
    return (f'<!-- related:start --><section class="related related-pages" aria-labelledby="related-h">'
            f'<h2 id="related-h">{e(RELATED_H[lang])}</h2><ul>{"".join(lis)}</ul>'
            f'</section><!-- related:end -->')

def related_pages_html(lang, kind, slug, exclude_paths=None):
    return related_pages_block(lang, pick_related_pages(lang, kind, slug, exclude_paths=exclude_paths))

def site_related_block(lang, with_desc=True):
    """«Читайте также» for trust, contact and service pages: the main calculators and guides."""
    want = [("calc", "net-salary"), ("calc", "transfer-fees"), ("calc", "capital-gains"), ("calc", "tax-residency"),
            ("guide", "taxes-overview"), ("guide", "buying-as-a-foreigner"), ("guide", "total-cost"), ("guide", "residence-permit")]
    cat = {(x["kind"], x["slug"]): x for x in related_catalog()}
    items = [cat[k] for k in want if k in cat and lang not in cat[k]["missing"]]
    if not with_desc:
        items = [dict(x, descs={}) for x in items]
    return related_pages_block(lang, items)

def related_calculations(lang, slug):
    """Links from a calculator to the next calculation and the guide that owns the rule."""
    spec = seo_blocks.CALC_RELATED.get(slug) or {}
    h = seo_blocks.HEADINGS[lang]
    calcs = []
    for other in spec.get("calcs") or []:
        if other in CALCS and other != slug:
            calcs.append((CALCS[other][lang][0], f"/calculators/{other}/"))
    guides = []
    for guide in spec.get("guides") or []:
        if guide in GUIDES:
            guides.append((load_md(lang, guide)[0]["title"], f"/guides/{guide}/"))
    blocks = ""
    if calcs:
        blocks += f'<h2>{e(h["related_c"])}</h2><ul>{_link_list(lang, calcs)}</ul>'
    if guides:
        blocks += f'<h2>{e(h["related_g"])}</h2><ul>{_link_list(lang, guides)}</ul>'
    if slug == "net-salary":
        h2 = SALARY_T[lang]["by_amount"]
        blocks += f'<h2>{e(h2)}</h2><ul>{_link_list(lang, [(SALARY_T[lang]["name"].format(g=f"{m:,}".replace(",", " " if lang == "ru" else ("." if lang == "el" else ","))), f"/calculators/net-salary/{m}/") for m in SALARY_AMOUNTS])}</ul>'
    if not blocks:
        return ""
    return f'<section class="related">{blocks}</section>'

def related_from_guide(lang, slug):
    """Guides point at the calculator that owns the how-to, not at a second article."""
    slugs = seo_blocks.GUIDE_RELATED.get(slug) or []
    pairs = [(CALCS[other][lang][0], f"/calculators/{other}/") for other in slugs if other in CALCS]
    if not pairs:
        return ""
    h = seo_blocks.HEADINGS[lang]["related_c"]
    return f'<section class="related"><h2>{e(h)}</h2><ul>{_link_list(lang, pairs)}</ul></section>'

def calc_intent(lang, slug):
    """Direct answer, steps, worked example and limits. Empty if a calculator has no block."""
    block = (seo_blocks.CALC_BLOCKS.get(slug) or {}).get(lang)
    if not block:
        return "", "", None
    h = seo_blocks.HEADINGS[lang]
    steps = "".join(f"<li>{e(step)}</li>" for step in block["steps"])
    limits = "".join(f"<li>{e(item)}</li>" for item in block["limits"])
    html_block = (
        f'<aside class="answer"><h2>{e(h["answer"])}</h2><p>{e(block["answer"])}</p></aside>'
    )
    after = (
        f'<section class="body"><h2>{e(h["steps"])}</h2><ol>{steps}</ol>'
        f'<h2>{e(h["example"])}</h2><p>{e(block["example"])}</p>'
        f'<h2>{e(h["limits"])}</h2><ul>{limits}</ul></section>'
    )
    table = block.get("table")
    if table:
        head_cells = "".join(f"<th scope=\"col\">{e(c)}</th>" for c in table["header"])
        body_rows = "".join(
            "<tr>" + "".join((f"<th scope=\"row\">{e(c)}</th>" if i == 0 else f"<td>{e(c)}</td>") for i, c in enumerate(row)) + "</tr>"
            for row in table["rows"])
        after += (f'<section class="body"><h2>{e(table["heading"])}</h2>'
                  f'<div class="tablewrap"><table class="compare"><caption>{e(table["caption"])}</caption>'
                  f'<thead><tr>{head_cells}</tr></thead><tbody>{body_rows}</tbody></table></div></section>')
    return html_block, after, block

APP_CATEGORY = {"schengen-90-180": "TravelApplication"}
NO_PROPERTY_CARDS = {"schengen-90-180", "company-or-self-employed", "net-salary", "non-dom", "tax-residency", "compare-countries"}

def calc_page(lang, slug):
    u = UI[lang]
    t, d = CALCS[slug][lang]
    path = loc(lang, f"/calculators/{slug}/")
    def alt(l, slug=slug):
        return loc(l, f"/calculators/{slug}/")
    notes = {
     "transfer-fees": {
        "en": "The scale is Chapter 17 of the Department of Lands and Surveys (Fees and Charges) Law, Cap. 219: 3% to €85,000, 5% from €85,001 to €170,000 and 8% above that, on the contract price or the market value if the Director does not accept the price. Gov.cy states a total exemption where the transfer is a transaction subject to VAT, and a 50% exemption where it is not. The DLS sale notes add two limits: the 50% reduction is not given where the seller acquired the property in a forced sale under Parts VI and VIA of the Transfer and Mortgage Law 9/1965, and a contract not deposited within six months can increase the fee by 10% when title is transferred. Fees are shown per equal share because the scale is applied to the value each buyer takes. Unequal shares should be entered as separate calculations.",
        "ru": "Шкала — глава 17 Закона о сборах и пошлинах Департамента земель и землеустройства, гл. 219: 3% до €85 000, 5% с €85 001 до €170 000 и 8% сверх этого, с цены договора или с рыночной стоимости, если директор её не принимает. На Gov.cy указано полное освобождение, если переход связан со сделкой, облагаемой НДС, и освобождение на 50%, если не связан. В примечаниях DLS к продаже есть два ограничения: скидка 50% не даётся, если продавец приобрёл объект на принудительной продаже по частям VI и VIA закона 9/1965 о переходе и ипотеке, а договор, не сданный в течение шести месяцев, может увеличить сбор на 10% при переоформлении. Сбор показан на равную долю, потому что шкала применяется к стоимости, которую получает каждый покупатель. Неравные доли считайте отдельными расчётами.",
        "el": "Η κλίμακα είναι το Κεφάλαιο 17 του περί Τελών και Δικαιωμάτων Νόμου του Τμήματος Κτηματολογίου, Κεφ. 219: 3% έως €85.000, 5% από €85.001 έως €170.000 και 8% πάνω από αυτό, στην τιμή του συμβολαίου ή στην αγοραία αξία αν ο Διευθυντής δεν δέχεται την τιμή. Το Gov.cy αναφέρει πλήρη απαλλαγή όταν η μεταβίβαση αφορά συναλλαγή που υπόκειται σε ΦΠΑ, και απαλλαγή 50% όταν δεν υπόκειται. Οι σημειώσεις του Κτηματολογίου προσθέτουν δύο όρια: η μείωση 50% δεν δίνεται αν ο πωλητής απέκτησε το ακίνητο σε αναγκαστική πώληση κατά τα Μέρη VI και VIA του Νόμου 9/1965, και συμβόλαιο που δεν κατατέθηκε μέσα σε έξι μήνες μπορεί να αυξήσει το τέλος κατά 10% κατά τη μεταβίβαση. Τα τέλη φαίνονται ανά ίσο μερίδιο, γιατί η κλίμακα εφαρμόζεται στην αξία που παίρνει κάθε αγοραστής. Άνισα μερίδια υπολογίζονται χωριστά.",
     },
     "stamp-duty": {
        "en": "Law 239(I)/2025 repealed the Stamp Duty Laws from 1 January 2026. The Tax Department's announcement, as reported by KPMG, is that a document drawn up and signed by at least one party on or after that date is not subject to stamp duty, while a document signed by at least one party on or before 31 December 2025 still is. The old scale for a fixed-sum contract was nil up to €5,000, €1.50 per €1,000 or part from €5,001 to €170,000, and €2 per €1,000 or part above €170,000, capped at €20,000. This calculator rounds each band up to the next €1,000, which is what “or part thereof” requires.",
        "ru": "Закон 239(I)/2025 отменил законы о гербовом сборе с 1 января 2026 года. По объявлению Налогового департамента, как его передаёт KPMG, документ, составленный и подписанный хотя бы одной стороной в эту дату или позже, гербовым сбором не облагается, а документ, подписанный хотя бы одной стороной не позднее 31 декабря 2025 года, облагается. Старая шкала для договора с твёрдой суммой: ноль до €5 000, €1,50 за €1 000 или часть с €5 001 до €170 000 и €2 за €1 000 или часть сверх €170 000, не более €20 000. Калькулятор округляет каждый диапазон до следующих €1 000 вверх — так и работает формулировка «или часть».",
        "el": "Ο Νόμος 239(I)/2025 κατάργησε τους περί Χαρτοσήμων Νόμους από την 1η Ιανουαρίου 2026. Σύμφωνα με την ανακοίνωση του Τμήματος Φορολογίας, όπως τη μεταφέρει η KPMG, έγγραφο που καταρτίστηκε και υπογράφηκε από τουλάχιστον ένα μέρος κατά ή μετά την ημερομηνία αυτή δεν υπόκειται σε χαρτόσημο, ενώ έγγραφο που υπέγραψε τουλάχιστον ένα μέρος έως τις 31 Δεκεμβρίου 2025 εξακολουθεί. Η παλιά κλίμακα για συμβόλαιο με σταθερό ποσό ήταν μηδέν έως €5.000, €1,50 ανά €1.000 ή μέρος από €5.001 έως €170.000 και €2 ανά €1.000 ή μέρος πάνω από €170.000, με ανώτατο €20.000. Ο υπολογιστής στρογγυλοποιεί κάθε κλιμάκιο στην επόμενη χιλιάδα, όπως απαιτεί το «ή μέρος».",
     },
     "vat": {
        "en": "The standard rate is 19%. From the amending law in force since 2023, the 5% rate applies to a house or apartment used as the buyer's primary and permanent residence: the first 130 m² and up to €350,000 of value, provided the total buildable area does not exceed 190 m² and the total value does not exceed €475,000. Between those inner and outer limits the 5% applies only to the qualifying portion, in proportion. Over 190 m² or over €475,000, the reduced rate is not available. Persons with disabilities may claim 5% on the first 190 m² irrespective of the total area; this calculator still applies the €350,000 / €475,000 value limits and says so. The Tax Department publishes its own tool. Use that tool before you file. A transitional route for some projects with a planning application by 31 October 2023 required the reduced-rate application by 15 June 2026. That date has passed. If you think the old 200 m² route still applies to a filed case, ask the Tax Department. This calculator does not apply it.",
        "ru": "Обычная ставка — 19%. По поправке, действующей с 2023 года, ставка 5% применяется к дому или квартире, которые служат покупателю основным и постоянным жильём: первые 130 м² и стоимость до €350 000, если общая площадь застройки не выше 190 м², а вся стоимость не выше €475 000. Между внутренним и внешним пределом 5% применяется только к подходящей доле, пропорционально. Свыше 190 м² или €475 000 сниженная ставка недоступна. Лица с инвалидностью могут заявить 5% на первые 190 м² независимо от общей площади; этот калькулятор всё равно применяет пределы €350 000 и €475 000 и так об этом и пишет. У Налогового департамента есть собственный инструмент. Перед подачей используйте его. Переходный путь для части проектов с заявлением на планировочное разрешение до 31 октября 2023 года требовал заявления на сниженную ставку до 15 июня 2026 года. Эта дата прошла. Если вам кажется, что старый порог 200 м² ещё действует по уже поданному делу, спросите Налоговый департамент. Этот калькулятор его не применяет.",
        "el": "Ο κανονικός συντελεστής είναι 19%. Με την τροποποίηση που ισχύει από το 2023, το 5% εφαρμόζεται σε οικία ή διαμέρισμα που χρησιμοποιείται ως κύρια και μόνιμη κατοικία του αγοραστή: τα πρώτα 130 τ.μ. και αξία έως €350.000, εφόσον το συνολικό εμβαδόν δομήσιμου δεν υπερβαίνει τα 190 τ.μ. και η συνολική αξία τα €475.000. Ανάμεσα στο εσωτερικό και το εξωτερικό όριο το 5% πιάνει μόνο το επιλέξιμο μέρος, αναλογικά. Πάνω από 190 τ.μ. ή €475.000 ο μειωμένος συντελεστής δεν είναι διαθέσιμος. Άτομα με αναπηρία μπορούν να ζητήσουν 5% στα πρώτα 190 τ.μ. ανεξάρτητα από το συνολικό εμβαδόν. Αυτός ο υπολογιστής εξακολουθεί να εφαρμόζει τα όρια αξίας €350.000 και €475.000 και το λέει. Το Τμήμα Φορολογίας δημοσιεύει δικό του εργαλείο. Χρησιμοποιήστε το πριν την αίτηση. Μεταβατική οδός για ορισμένα έργα με αίτηση πολεοδομικής άδειας έως τις 31 Οκτωβρίου 2023 απαιτούσε αίτηση μειωμένου συντελεστή έως τις 15 Ιουνίου 2026. Η ημερομηνία πέρασε. Αν νομίζετε ότι η παλιά οδός των 200 τ.μ. ισχύει ακόμη για κατατεθειμένη υπόθεση, ρωτήστε το Τμήμα Φορολογίας. Αυτός ο υπολογιστής δεν την εφαρμόζει.",
     },
     "capital-gains": {
        "en": "Capital gains tax is 20% of the gain on disposal of immovable property in Cyprus, and on some share disposals. The Tax Department says the gain is reduced for inflation using the official retail price index. This page does not store that index. Enter the ratio from the Department's inflation table (indexed cost ÷ original cost). Disposal costs are not indexed. For an individual, the Capital Gains Tax Law as consolidated on CyLaw now states a lifetime exemption of €30,000, €50,000 where a farmer sells agricultural land, and €150,000 on a qualifying main residence used by the owner for at least five years (ten years if it is not the first such disposal) on land of up to 1.5 decares. A person does not get both the general exemption and the residence exemption. Anything already used comes off the amount. Companies do not get these lifetime exemptions. Gifts, inheritances and several reorganisations are outside the tax on conditions set out by the Tax Department. This calculator taxes one sale and does not decide whether the sale qualifies.",
        "ru": "Налог на прирост капитала — 20% с прироста при отчуждении недвижимости на Кипре и при некоторых продажах акций. Налоговый департамент уменьшает прирост на инфляцию по официальному индексу розничных цен. Эта страница индекс не хранит. Введите коэффициент из таблицы инфляции департамента (проиндексированная стоимость ÷ исходная). Расходы на продажу не индексируются. Для физического лица закон о налоге на прирост капитала в сводке на CyLaw теперь указывает пожизненный вычет €30 000, €50 000, если фермер продаёт сельхозземлю, и €150 000 по основному жилью, которым владелец пользовался не меньше пяти лет (десять лет, если это не первое такое отчуждение), на участке до 1,5 декара. Общий вычет и вычет за жильё вместе не даются. Уже использованное вычитается. Компании этих пожизненных вычетов не имеют. Дарение, наследование и ряд реорганизаций вне налога на условиях, которые описал Налоговый департамент. Калькулятор считает одну продажу и не решает, подпадает ли она под льготу.",
        "el": "Ο φόρος κεφαλαιουχικών κερδών είναι 20% στο κέρδος από διάθεση ακίνητης ιδιοκτησίας στην Κύπρο και σε ορισμένες διαθέσεις μετοχών. Το Τμήμα Φορολογίας μειώνει το κέρδος για τον πληθωρισμό με τον επίσημο δείκτη τιμών λιανικής. Αυτή η σελίδα δεν αποθηκεύει τον δείκτη. Εισάγετε τον λόγο από τον πίνακα πληθωρισμού του Τμήματος (τιμαριθμική αξία διά αρχική). Τα έξοδα διάθεσης δεν τιμαριθμοποιούνται. Για φυσικό πρόσωπο, ο νόμος όπως είναι κωδικοποιημένος στο CyLaw αναφέρει ισόβια απαλλαγή €30.000, €50.000 όταν γεωργός πωλεί γεωργική γη, και €150.000 για κύρια κατοικία που χρησιμοποιήθηκε από τον ιδιοκτήτη τουλάχιστον πέντε έτη (δέκα αν δεν είναι η πρώτη τέτοια διάθεση) σε γη έως 1,5 δεκάρια. Δεν δικαιούται κανείς και τη γενική απαλλαγή και την απαλλαγή κατοικίας. Ό,τι έχει ήδη χρησιμοποιηθεί αφαιρείται. Οι εταιρείες δεν έχουν αυτές τις ισόβιες απαλλαγές. Δωρεές, κληρονομιές και ορισμένες αναδιοργανώσεις είναι εκτός φόρου υπό όρους που εκθέτει το Τμήμα. Ο υπολογιστής φορολογεί μία πώληση και δεν κρίνει αν η πώληση πληροί τις προϋποθέσεις.",
     },
     "rental-yield": {
        "en": "A 20% deduction from gross rent is the statutory income-tax deduction for rental income, as set out in PwC's Tax Facts & Figures 2026, which tracks the Income Tax Law. Interest on a loan used to buy the building, and wear and tear if it is not already exhausted, can be extra. Do not put the 20% in the extra box. From 1 January 2026 the income-tax bands for an individual are nil on the first €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000 and 35% above that. The Tax Department's older individuals page still shows the pre-2026 bands; the 2026 reform pages are the ones used here. Special Defence Contribution on rent was abolished from the 2026 tax year for domiciled residents as well. It is shown as zero. GHS on rental income is 2.65% of the gross rent on the Tax Department's rental page. An annual ceiling can apply under the GHS law and is not modelled, because this page does not reproduce a 2026 ceiling from that law. Short-stay income can be treated as business income on conditions in a 2023 Tax Department circular. That route is not modelled.",
        "ru": "Вычет 20% из валовой аренды — уставный вычет для подоходного налога с аренды, как он изложен в PwC Tax Facts & Figures 2026, который следует закону о подоходном налоге. Проценты по кредиту на покупку здания и амортизация, если она ещё не исчерпана, могут быть дополнительными. Не вписывайте эти 20% в поле дополнительных расходов. С 1 января 2026 года шкалы подоходного налога для физического лица: ноль на первые €22 000, 20% до €32 000, 25% до €42 000, 30% до €72 000 и 35% сверх этого. На старой странице Налогового департамента для физических лиц всё ещё видны шкалы до 2026 года; здесь использованы страницы реформы 2026 года. Специальный сбор на оборону с аренды с налогового 2026 года отменён и для домицилированных резидентов. Он показан нулём. Взнос ГЕСИ с аренды — 2,65% валовой аренды по странице Налогового департамента об аренде. Годовой потолок по закону о ГЕСИ возможен и здесь не смоделирован, потому что эта страница не воспроизводит потолок 2026 года из того закона. Доход от краткосрочной сдачи при условиях циркуляра 2023 года может считаться предпринимательским. Этот путь не смоделирован.",
        "el": "Η έκπτωση 20% από το ακαθάριστο ενοίκιο είναι η νόμιμη έκπτωση φόρου εισοδήματος για εισόδημα από ενοίκια, όπως εκτίθεται στο Tax Facts & Figures 2026 της PwC, που ακολουθεί τον περί Φορολογίας του Εισοδήματος Νόμο. Τόκοι δανείου για την αγορά του κτιρίου και φθορά, αν δεν έχει ήδη εξαντληθεί, μπορούν να είναι επιπλέον. Μην βάλετε το 20% στο πεδίο των επιπλέον εξόδων. Από την 1η Ιανουαρίου 2026 οι κλίμακες για φυσικό πρόσωπο είναι μηδέν στα πρώτα €22.000, 20% έως €32.000, 25% έως €42.000, 30% έως €72.000 και 35% πάνω από αυτό. Η παλαιότερη σελίδα του Τμήματος Φορολογίας για φυσικά πρόσωπα δείχνει ακόμη τις κλίμακες προ του 2026. Εδώ χρησιμοποιούνται οι σελίδες της μεταρρύθμισης του 2026. Η έκτακτη εισφορά για την άμυνα στο ενοίκιο καταργήθηκε από το φορολογικό έτος 2026 και για κατοίκους με κατοικία. Φαίνεται μηδέν. Η εισφορά ΓεΣΥ στο ενοίκιο είναι 2,65% του ακαθάριστου ενοικίου στη σελίδα του Τμήματος. Ετήσιο ανώτατο μπορεί να ισχύει κατά τον νόμο ΓεΣΥ και δεν μοντελοποιείται εδώ, γιατί η σελίδα δεν αναπαράγει ανώτατο του 2026 από εκείνον τον νόμο. Εισόδημα βραχυχρόνιας μίσθωσης μπορεί να αντιμετωπιστεί ως επιχειρηματικό υπό όρους εγκυκλίου του 2023. Αυτή η οδός δεν μοντελοποιείται.",
     },
     "mortgage": {
        "en": "The monthly payment is the standard annuity: the loan, the monthly interest rate and the number of months. It assumes the rate never changes and that you pay no bank fee, no life-policy premium and no early-repayment charge. Cyprus banks publish their own rates. This page deliberately does not state one.",
        "ru": "Ежемесячный платёж — обычный аннуитет: сумма кредита, месячная ставка и число месяцев. Расчёт предполагает, что ставка не меняется и что нет комиссии банка, страховой премии и штрафа за досрочное погашение. Ставки публикуют сами кипрские банки. Эта страница намеренно не называет ни одной.",
        "el": "Η μηνιαία δόση είναι η συνήθης τοκοχρεολυτική: το δάνειο, το μηνιαίο επιτόκιο και ο αριθμός των μηνών. Υποθέτει ότι το επιτόκιο δεν αλλάζει και ότι δεν πληρώνετε έξοδο τράπεζας, ασφάλιστρο ζωής ή ποινή πρόωρης εξόφλησης. Οι κυπριακές τράπεζες δημοσιεύουν τα δικά τους επιτόκια. Αυτή η σελίδα σκόπιμα δεν αναφέρει κανένα.",
     },
     "non-dom": {
        "en": "Income tax from the 2026 tax year, as published by Business in Cyprus, a government site, is nil on the first €22,000, 20% from €22,001 to €32,000, 25% to €42,000, 30% to €72,000 and 35% above that. Non-dom status does not change those bands. The Tax Department’s defence-contribution page, read on 26 November 2026, charges a domiciled resident 5% on dividends from 2026, and 17% on dividends received from a Cyprus company by 31 December 2031 out of profits up to the 2025 tax year. The same page charges individuals 17% on interest, and 3% where total income is under €12,000. A person who is not domiciled is outside the contribution on dividends and interest, on the Department’s residency page. Rent is not in this calculator: the contribution on rent was abolished for 2026. Social insurance and GHS are not included.",
        "ru": "Подоходный налог с налогового 2026 года, как его публикует Business in Cyprus, государственный сайт: ноль на первые €22 000, 20% с €22 001 до €32 000, 25% до €42 000, 30% до €72 000 и 35% сверх этого. Статус non-dom эти шкалы не меняет. Страница Налогового департамента о взносе на оборону, прочитанная 26 ноября 2026 года, берёт с домицилированного резидента 5% с дивидендов с 2026 года и 17% с дивидендов кипрской компании, полученных до 31 декабря 2031 года из прибыли по налоговый 2025 год. Та же страница берёт с физических лиц 17% с процентов и 3%, если весь доход ниже €12 000. Лицо без домициля вне взноса по дивидендам и процентам, как сказано на странице департамента о резидентстве. Аренда здесь не считается: взнос с аренды на 2026 год отменён. Социальное страхование и ГЕСИ не включены.",
        "el": "Ο φόρος εισοδήματος από το φορολογικό έτος 2026, όπως τον δημοσιεύει το Business in Cyprus, κυβερνητικός ιστότοπος, είναι μηδέν στα πρώτα €22.000, 20% από €22.001 έως €32.000, 25% έως €42.000, 30% έως €72.000 και 35% πάνω από αυτό. Το καθεστώς non-dom δεν αλλάζει αυτές τις κλίμακες. Η σελίδα του Τμήματος Φορολογίας για την έκτακτη εισφορά, όπως διαβάστηκε στις 26 Νοεμβρίου 2026, επιβάλλει σε κάτοικο με κατοικία 5% στα μερίσματα από το 2026, και 17% σε μερίσματα που εισπράττονται από κυπριακή εταιρεία έως τις 31 Δεκεμβρίου 2031 από κέρδη έως το φορολογικό έτος 2025. Η ίδια σελίδα επιβάλλει σε φυσικά πρόσωπα 17% στους τόκους, και 3% όταν το συνολικό εισόδημα είναι κάτω από €12.000. Πρόσωπο χωρίς κατοικία βρίσκεται έξω από την εισφορά σε μερίσματα και τόκους, στη σελίδα κατοικίας του Τμήματος. Το ενοίκιο δεν είναι σε αυτόν τον υπολογιστή: η εισφορά στο ενοίκιο καταργήθηκε για το 2026. Κοινωνικές ασφαλίσεις και ΓεΣΥ δεν περιλαμβάνονται.",
     },
     "company-or-self-employed": {
        "en": "The company line uses the 15% corporate rate in the Tax Department’s 2026 reform note on Law 244(I)/2025, then defence contribution on the whole after-tax profit if it is paid out as a dividend. A non-domiciled shareholder is at nil on that dividend. A domiciled shareholder is at 5% where the dividend is out of 2026 profits, as the Tax Department’s defence-contribution page states. The 17% grandfathering for older profits is not applied here. GESY on that dividend is 2.65% as an income earner, up to €180,000, on the Health Insurance Organisation financing page. Dividends are not Social Insurance earnings, so Social Insurance on the dividend is nil. A salary drawn from the company is not modelled. The self-employed line puts the same profit through the 2026 income-tax bands. Social Insurance is 16.6% of weekly insurable earnings for the contribution year 5 January 2026 to 3 January 2027 (EURES Cyprus; Social Insurance Services Table II). The default weekly amount is the category minimum in the Services’ 2026 Table I, from €331.14 to €982.38, and the weekly ceiling is €1,325. From 5 January 2026 the same table charges self-employed persons 0.5% to the Human Resource Development Authority. GESY for a self-employed person is 4% (Health Insurance Organisation; Tax Department GHS guidance). Social Insurance Services collect 4% on the weekly insurable amount, and GESY also applies to profit above that amount, up to €180,000. Before income tax, the self-employed profit is reduced by the Social Insurance contributions and the GESY contributions, together up to one fifth of the profit. Article 14 of the Income Tax Law allows this deduction, the Tax Department’s 2026 declaration for claiming deductions (TD59) lists Social Insurance and GESY contributions within that one-fifth limit, and the Department’s 2025 guide to the individual return fills in the Social Insurance Fund automatically for self-employed people and allows the GESY contribution as a deduction. The 0.5% HRDA levy is not deducted here, because those pages do not say a self-employed person can deduct it. Expenses and the employment exemptions are not included. The result is not a choice of structure. The calculator also covers 2027. For the 2027 contribution year, 4 January 2027 to 2 January 2028, the Social Insurance Services’ <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/2AC68F77F22186C5C2258EC3003C2048?OpenDocument\" rel=\"noopener\">Table I for 2027</a> sets the category minimums from €350.88 to €1,040.94 a week (category 16 €514.62) and the weekly ceiling at €1,404. The <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/F7D97A01F67785E1C2258EC3003C3B7C?OpenDocument\" rel=\"noopener\">Table II for 2027</a> keeps Social Insurance at 16.6%, and its notes keep GESY at 4% and the 0.5% Human Resource Development Authority levy, which has applied from 5 January 2026. The Tax Department’s <a href=\"https://www.gov.cy/mof-tax/documents/forologiki-metarrythmisi-2026/\" rel=\"noopener\">2026 tax reform page</a> gives the new income-tax bands from the 2026 tax year, the 15% corporate tax and the 5% defence contribution on dividends from 2026. When this page was checked on 24 December 2026, no official 2027 change to those tax figures or to the GESY rates had been published, so the calculator uses the 2026 figures for 2027.",
        "ru": "Строка компании берёт ставку 15% из пояснения Налогового департамента к реформе 2026 года и закону 244(I)/2025, затем взнос на оборону со всей прибыли после налога, если она выплачена дивидендом. Акционер без домициля платит с этого дивиденда ноль. Акционер с домицилем платит 5%, если дивиденд из прибыли 2026 года, как сказано на странице департамента о взносе на оборону. Ставка 17% для более ранней прибыли здесь не применяется. ГЕСИ с этого дивиденда — 2,65% как с дохода, до €180 000, по странице финансирования Организации медицинского страхования. Дивиденд не является заработком для социального страхования, поэтому соцстрахование с дивиденда равно нулю. Зарплата из компании не моделируется. Строка самозанятого проводит ту же прибыль по шкалам подоходного налога 2026 года. Социальное страхование — 16,6% недельных страхуемых доходов за год взносов с 5 января 2026 по 3 января 2027 (EURES Cyprus; таблица II Служб социального страхования). По умолчанию берётся минимум категории из таблицы I Служб на 2026 год, от €331,14 до €982,38, потолок — €1 325 в неделю. С 5 января 2026 года та же таблица берёт с самозанятых 0,5% в Фонд развития человеческих ресурсов. ГЕСИ самозанятого — 4% (Организация медицинского страхования; разъяснение Налогового департамента о ГЕСИ). Службы собирают 4% с недельной страхуемой суммы, и ГЕСИ также берётся с прибыли сверх этой суммы, до €180 000. Перед подоходным налогом прибыль самозанятого уменьшается на взносы в социальное страхование и взносы ГЕСИ, вместе не больше одной пятой прибыли. Такой вычет разрешает статья 14 закона о подоходном налоге, декларация Налогового департамента для вычетов на 2026 год (TD59) включает взносы в соцстрахование и ГЕСИ в этот предел одной пятой, а руководство департамента по декларации за 2025 год автоматически заполняет Фонд социального страхования для самозанятых и даёт вычет взноса ГЕСИ. Сбор HRDA 0,5% здесь не вычитается, потому что на этих страницах не сказано, что самозанятый может его вычесть. Расходы и льготы по найму не включены. Результат — не выбор структуры. Калькулятор считает и 2027 год. На год взносов 2027, с 4 января 2027 по 2 января 2028, <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/2AC68F77F22186C5C2258EC3003C2048?OpenDocument\" rel=\"noopener\">таблица I Служб социального страхования на 2027 год</a> устанавливает минимумы категорий от €350,88 до €1 040,94 в неделю (категория 16 — €514,62) и потолок €1 404 в неделю. <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/F7D97A01F67785E1C2258EC3003C3B7C?OpenDocument\" rel=\"noopener\">Таблица II на 2027 год</a> сохраняет социальное страхование 16,6%, а её примечания сохраняют ГЕСИ 4% и сбор 0,5% в Фонд развития человеческих ресурсов, который действует с 5 января 2026 года. <a href=\"https://www.gov.cy/mof-tax/documents/forologiki-metarrythmisi-2026/\" rel=\"noopener\">Страница Налогового департамента о налоговой реформе 2026 года</a> даёт новые шкалы подоходного налога с налогового года 2026, корпоративный налог 15% и взнос на оборону 5% с дивидендов с 2026 года. На 24 декабря 2026 года, когда проверялась страница, официальных изменений этих налоговых значений и ставок ГЕСИ на 2027 год опубликовано не было, поэтому для 2027 года калькулятор использует значения 2026 года.",
        "el": "Η γραμμή της εταιρείας χρησιμοποιεί τον συντελεστή 15% στο σημείωμα του Τμήματος Φορολογίας για τη μεταρρύθμιση του 2026 και τον Νόμο 244(I)/2025, και έπειτα έκτακτη εισφορά σε όλο το κέρδος μετά τον φόρο αν πληρωθεί ως μέρισμα. Μέτοχος χωρίς κατοικία είναι στο μηδέν σε αυτό το μέρισμα. Μέτοχος με κατοικία είναι στο 5% όταν το μέρισμα προέρχεται από κέρδη του 2026, όπως λέει η σελίδα του Τμήματος για την έκτακτη εισφορά. Ο μεταβατικός συντελεστής 17% για παλαιότερα κέρδη δεν εφαρμόζεται εδώ. Το ΓεΣΥ σε αυτό το μέρισμα είναι 2,65% ως εισόδημα, έως €180.000, στη σελίδα χρηματοδότησης του Οργανισμού Ασφάλισης Υγείας. Το μέρισμα δεν είναι αποδοχές Κοινωνικών Ασφαλίσεων, άρα οι Κοινωνικές Ασφαλίσεις στο μέρισμα είναι μηδέν. Μισθός από την εταιρεία δεν μοντελοποιείται. Η γραμμή του αυτοτελώς εργαζομένου περνά το ίδιο κέρδος από τις κλίμακες φόρου εισοδήματος του 2026. Οι Κοινωνικές Ασφαλίσεις είναι 16,6% των εβδομαδιαίων ασφαλιστέων αποδοχών για το έτος εισφορών 5 Ιανουαρίου 2026 έως 3 Ιανουαρίου 2027 (EURES Cyprus· Πίνακας II των Υπηρεσιών Κοινωνικών Ασφαλίσεων). Προεπιλογή είναι το ελάχιστο της κατηγορίας στον Πίνακα I των Υπηρεσιών για το 2026, από €331,14 έως €982,38, και το εβδομαδιαίο ανώτατο είναι €1.325. Από τις 5 Ιανουαρίου 2026 ο ίδιος πίνακας επιβάλλει στους αυτοτελώς εργαζομένους 0,5% στην Αρχή Ανάπτυξης Ανθρώπινου Δυναμικού. Το ΓεΣΥ αυτοτελώς εργαζομένου είναι 4% (Οργανισμός Ασφάλισης Υγείας· οδηγία του Τμήματος Φορολογίας για το ΓεΣΥ). Οι Υπηρεσίες εισπράττουν 4% στο εβδομαδιαίο ασφαλιστέο ποσό, και το ΓεΣΥ ισχύει και στο κέρδος πάνω από αυτό το ποσό, έως €180.000. Πριν από τον φόρο εισοδήματος, το κέρδος του αυτοτελώς εργαζομένου μειώνεται με τις εισφορές Κοινωνικών Ασφαλίσεων και τις εισφορές ΓεΣΥ, μαζί έως το ένα πέμπτο του κέρδους. Την έκπτωση αυτή επιτρέπει το άρθρο 14 του περί Φορολογίας του Εισοδήματος Νόμου, η δήλωση του Τμήματος Φορολογίας για διεκδίκηση εκπτώσεων για το 2026 (TD59) περιλαμβάνει τις εισφορές Κοινωνικών Ασφαλίσεων και ΓεΣΥ σε αυτό το όριο του ενός πέμπτου, και ο οδηγός του Τμήματος για τη δήλωση του 2025 συμπληρώνει αυτόματα το Ταμείο Κοινωνικών Ασφαλίσεων για τους αυτοτελώς εργαζομένους και δίνει έκπτωση για την εισφορά ΓεΣΥ. Το τέλος ΑνΑΔ 0,5% δεν εκπίπτει εδώ, γιατί αυτές οι σελίδες δεν αναφέρουν ότι ο αυτοτελώς εργαζόμενος μπορεί να το εκπέσει. Έξοδα και απαλλαγές μισθωτών δεν περιλαμβάνονται. Το αποτέλεσμα δεν είναι επιλογή δομής. Ο υπολογιστής καλύπτει και το 2027. Για το έτος εισφορών 2027, από 4 Ιανουαρίου 2027 έως 2 Ιανουαρίου 2028, ο <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/2AC68F77F22186C5C2258EC3003C2048?OpenDocument\" rel=\"noopener\">Πίνακας I των Υπηρεσιών Κοινωνικών Ασφαλίσεων για το 2027</a> ορίζει τα ελάχιστα κατηγοριών από €350,88 έως €1.040,94 την εβδομάδα (κατηγορία 16 €514,62) και το εβδομαδιαίο ανώτατο στα €1.404. Ο <a href=\"https://www.mlsi.gov.cy/mlsi/sid/sidv2.nsf/All/F7D97A01F67785E1C2258EC3003C3B7C?OpenDocument\" rel=\"noopener\">Πίνακας II για το 2027</a> διατηρεί τις Κοινωνικές Ασφαλίσεις στο 16,6%, και οι σημειώσεις του διατηρούν το ΓεΣΥ στο 4% και το τέλος 0,5% στην Αρχή Ανάπτυξης Ανθρώπινου Δυναμικού, που ισχύει από τις 5 Ιανουαρίου 2026. Η <a href=\"https://www.gov.cy/mof-tax/documents/forologiki-metarrythmisi-2026/\" rel=\"noopener\">σελίδα του Τμήματος Φορολογίας για τη φορολογική μεταρρύθμιση του 2026</a> δίνει τις νέες κλίμακες φόρου εισοδήματος από το φορολογικό έτος 2026, τον εταιρικό φόρο 15% και την έκτακτη εισφορά 5% στα μερίσματα από το 2026. Στις 24 Δεκεμβρίου 2026, όταν ελέγχθηκε η σελίδα, δεν είχε δημοσιευθεί επίσημη αλλαγή για το 2027 σε αυτά τα φορολογικά ποσά ή στους συντελεστές ΓεΣΥ, γι' αυτό για το 2027 ο υπολογιστής χρησιμοποιεί τα ποσά του 2026.",
     },
     "purchase-costs": {
        "en": "On a resale, transfer fees follow the Department of Lands and Surveys scale, 3% to €85,000, 5% to €170,000 and 8% above, then the 50% reduction unless the seller took the property in a forced sale under Parts VI and VIA of Law 9/1965. A contract not deposited within six months can add 10%, on the Department’s leaflet. Gov.cy says transfer fees are not charged when the transfer is a VAT transaction, so the new-build choice sets them to zero and charges VAT instead: 19%, or 5% on the qualifying portion of a primary residence within the area and value limits used on the VAT calculator. Stamp duty is €0 when at least one party signs on or after 1 January 2026, under Law 239(I)/2025. The old capped scale is used only if a party signed by 31 December 2025. Legal fees, the agent and local charges are not in the total.",
        "ru": "При вторичной продаже сборы за переход идут по шкале Департамента земель и землеустройства: 3% до €85 000, 5% до €170 000 и 8% сверх, затем снижение на 50%, если только продавец не получил объект на принудительной продаже по частям VI и VIA закона 9/1965. Договор, не сданный за шесть месяцев, может прибавить 10%, по буклету департамента. Gov.cy говорит, что сборы за переход не взимаются, когда переход — сделка с НДС, поэтому выбор новостройки обнуляет их и берёт НДС: 19% или 5% с подходящей доли основного жилья в пределах площади и стоимости, как в калькуляторе НДС. Гербовый сбор — €0, если хотя бы одна сторона подписывает 1 января 2026 года или позже, по закону 239(I)/2025. Старая шкала с потолком используется, только если сторона подписала не позднее 31 декабря 2025 года. Гонорар юриста, агент и местные сборы в итог не входят.",
        "el": "Σε μεταπώληση, τα τέλη μεταβίβασης ακολουθούν την κλίμακα του Τμήματος Κτηματολογίου, 3% έως €85.000, 5% έως €170.000 και 8% πάνω από αυτό, και έπειτα τη μείωση 50%, εκτός αν ο πωλητής απέκτησε το ακίνητο σε αναγκαστική πώληση κατά τα Μέρη VI και VIA του Νόμου 9/1965. Συμβόλαιο που δεν κατατέθηκε μέσα σε έξι μήνες μπορεί να προσθέσει 10%, κατά το φυλλάδιο του Τμήματος. Το Gov.cy λέει ότι τέλη μεταβίβασης δεν επιβάλλονται όταν η μεταβίβαση είναι συναλλαγή με ΦΠΑ, οπότε η επιλογή νέας οικοδομής τα μηδενίζει και επιβάλλει ΦΠΑ: 19%, ή 5% στο επιλέξιμο μέρος κύριας κατοικίας μέσα στα όρια εμβαδού και αξίας του υπολογιστή ΦΠΑ. Το χαρτόσημο είναι €0 όταν τουλάχιστον ένα μέρος υπογράφει την 1η Ιανουαρίου 2026 ή αργότερα, κατά τον Νόμο 239(I)/2025. Η παλιά κλίμακα με ανώτατο χρησιμοποιείται μόνο αν ένα μέρος υπέγραψε έως τις 31 Δεκεμβρίου 2025. Αμοιβή δικηγόρου, μεσίτης και τοπικά τέλη δεν είναι στο σύνολο.",
     },
     "compare-countries": {
        "en": "Cyprus personal tax uses the 2026 bands on Business in Cyprus. Portugal uses the 2026 marginal rates in Decreto-Lei n.º 212/2026, on rendimento coletável, with no deductions. The UAE personal line is nil, as the official government portal states that the UAE does not levy income tax on individuals (page dated 28 October 2026). A rate you type is your figure, not a rate this site has checked. Company rates are headlines only: Cyprus 15% from the Tax Department’s 2026 table; Malta 35% on the Malta Tax and Customs Administration corporate page, last updated 8 October 2025, with no shareholder refund applied; Portugal 19% for 2026 on the mainland under Lei n.º 64/2025 and the Portal das Finanças 2026 rate card; Greece 22% for legal persons from tax year 2021 onwards, on the Ministry of Economy and Finance income-tax guide; UAE 9%, and the 0% band up to AED 375,000 is applied only to the euro amount you type, because this page does not publish an exchange rate. Malta’s 2026 personal bands and the child-dependent middle bands of the Greek 2026 employment scale are not calculated. Social insurance is not included.",
        "ru": "Подоходный налог Кипра берёт шкалы 2026 года с Business in Cyprus. Португалия берёт предельные ставки 2026 года из Decreto-Lei n.º 212/2026, с rendimento coletável, без вычетов. Строка ОАЭ для физического лица — ноль: официальный портал правительства пишет, что ОАЭ не взимают подоходный налог с физических лиц (страница от 28 октября 2026 года). Ставка, которую вы вводите, — ваша цифра, а не ставка, которую этот сайт проверил. Ставки компаний — только заголовки: Кипр 15% из таблицы Налогового департамента на 2026 год; Мальта 35% на странице Malta Tax and Customs Administration, обновлённой 8 октября 2025 года, без возврата акционеру; Португалия 19% на 2026 год на материке по Lei n.º 64/2025 и карточке ставок Portal das Finanças на 2026 год; Греция 22% для юридических лиц с налогового 2021 года, по справочнику Министерства национальной экономики и финансов; ОАЭ 9%, а нулевая полоса до 375 000 дирхамов применяется только к сумме в евро, которую вы вводите, потому что курс эта страница не публикует. Личные шкалы Мальты на 2026 год и средние диапазоны греческой шкалы 2026 года, которые зависят от детей, не считаются. Социальное страхование не включено.",
        "el": "Ο φόρος φυσικού προσώπου στην Κύπρο χρησιμοποιεί τις κλίμακες 2026 του Business in Cyprus. Η Πορτογαλία χρησιμοποιεί τους οριακούς συντελεστές 2026 του Decreto-Lei n.º 212/2026, επί rendimento coletável, χωρίς εκπτώσεις. Η γραμμή ΗΑΕ για φυσικό πρόσωπο είναι μηδέν: η επίσημη κυβερνητική πύλη γράφει ότι τα ΗΑΕ δεν επιβάλλουν φόρο εισοδήματος σε φυσικά πρόσωπα (σελίδα με ημερομηνία 28 Οκτωβρίου 2026). Συντελεστής που πληκτρολογείτε είναι δικός σας αριθμός, όχι συντελεστής που έλεγξε αυτός ο ιστότοπος. Οι εταιρικοί συντελεστές είναι μόνο οι γενικοί: Κύπρος 15% από τον πίνακα του Τμήματος Φορολογίας για το 2026· Μάλτα 35% στη σελίδα της Malta Tax and Customs Administration, τελευταία ενημέρωση 8 Οκτωβρίου 2025, χωρίς επιστροφή στον μέτοχο· Πορτογαλία 19% για το 2026 στην ηπειρωτική χώρα κατά τον Lei n.º 64/2025 και τον πίνακα του Portal das Finanças για το 2026· Ελλάδα 22% για νομικά πρόσωπα από το φορολογικό έτος 2021, στον οδηγό του Υπουργείου Εθνικής Οικονομίας και Οικονομικών· ΗΑΕ 9%, και η μηδενική ζώνη έως 375.000 ντιρχάμ εφαρμόζεται μόνο στο ποσό σε ευρώ που πληκτρολογείτε, γιατί αυτή η σελίδα δεν δημοσιεύει ισοτιμία. Οι προσωπικές κλίμακες της Μάλτας για το 2026 και τα μεσαία κλιμάκια της ελληνικής κλίμακας 2026 που εξαρτώνται από τέκνα δεν υπολογίζονται. Οι κοινωνικές ασφαλίσεις δεν περιλαμβάνονται.",
     },
    }
    notes.update(calc_extra.NOTES_NEW)
    note = notes[slug][lang]
    offer = calc_offer(lang, slug)
    answer_html, after_html, block = calc_intent(lang, slug)
    faqs = block["faq"] if block else [(t, d)]
    faqs = list(faqs) + deep_calc.faq_pairs(lang, slug)
    deep_html = deep_calc.render(lang, slug, e)
    page_title = block["title"] if block else t
    ld = [{"@context":"https://schema.org","@type":["WebApplication","SoftwareApplication"],"name":t,
           "applicationCategory":APP_CATEGORY.get(slug, "FinanceApplication"),"operatingSystem":"Web","url":absu(path),
           "description":d,"inLanguage":lang,"offers":{"@type":"Offer","price":"0","priceCurrency":"EUR"},
           "isAccessibleForFree":True,"publisher":org(),
           **({"keywords": block["keywords"]} if block and block.get("keywords") else {})},
          {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
              {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faqs]}]
    rel_items = pick_related_pages(lang, "calc", slug)
    rel_list = related_pages_ld(lang, rel_items)
    if rel_list:
        ld.append(rel_list)
    faq_html = f'<section class="faq"><h2>{e(seo_blocks.HEADINGS[lang]["questions"])}</h2>' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</section>"
    body = f'''<main id="main" class="wrap page">{crumb_nav(lang, path, page_title)}
<h1>{e(t)}</h1><p class="lede">{e(d)}</p>{answer_html}<p class="banner">{e(DISCLAIMER[lang])}</p>{ad("calc-top")}
<div id="calc" data-consult="{work_consult_href(lang, WORK_CONSULT_CALCS[slug]) if slug in WORK_CONSULT_CALCS else contact_href(lang,"buy")}" data-consult-label="{"work" if slug in WORK_CONSULT_CALCS else "property"}" data-calc="{e(CALC_IDS[slug])}"></div>
{after_html}
{deep_html}
{embed_box(lang, slug)}
{embed_script()}
{offer}
{"" if slug in NO_PROPERTY_CARDS else lead_card(lang)}
{work_consult_card(lang, WORK_CONSULT_CALCS[slug]) if slug in WORK_CONSULT_CALCS else ("" if slug in NO_PROPERTY_CARDS else consult_card(lang, {"capital-gains":"Capital gains tax","rental-yield":"Rental income tax"}.get(slug, "")))}
<div class="body"><h2>{e(u["sources"])}</h2><p>{note}</p>{compare_country_links(lang) if slug == "compare-countries" else ""}</div>
{related_calculations(lang, slug)}
{related_pages_html(lang, "calc", slug)}
{faq_html}{ad("calc-bottom")}
{partners_block(lang, "calculators", slug)}{telegram_card(lang)}</main>
<script src="{href("/assets/calc.js")}" defer></script>'''
    return page_shell(lang, f"{page_title} | {SITE}", d, path, alt, body, ld,
                      keywords=(block or {}).get("keywords") or f"{t}, {SITE}")

# Google Discover wants a lead image at least 1200px wide. 16:9 is the preferred frame.
DISCOVER_MIN_W = 1200
DISCOVER_CARD_W = 1200
DISCOVER_CARD_H = 675
CARD_FONT = os.path.join(HERE, "static", "fonts", "DejaVuSans-Bold.ttf")
_JPEG_SOF = {
    0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF,
}

def _image_size(path):
    """Pixel size of a PNG, JPEG or WebP, or None when the file is not one of those."""
    with open(path, "rb") as f:
        head = f.read(32)
        if head.startswith(b"\x89PNG\r\n\x1a\n") and len(head) >= 24:
            return struct.unpack(">II", head[16:24])
        if head[:4] == b"RIFF" and head[8:12] == b"WEBP":
            f.seek(0)
            return _webp_size(f.read(40))
        if head[:2] != b"\xff\xd8":
            return None
        f.seek(2)
        return _jpeg_size(f)

def _jpeg_size(f):
    while True:
        byte = f.read(1)
        if not byte:
            return None
        if byte != b"\xff":
            continue
        marker = f.read(1)
        while marker == b"\xff":
            marker = f.read(1)
            if not marker:
                return None
        code = marker[0]
        if code in (0xD8, 0xD9):
            return None
        if code in (0x00, 0x01) or 0xD0 <= code <= 0xD7:
            continue
        ln = f.read(2)
        if len(ln) < 2:
            return None
        seglen = struct.unpack(">H", ln)[0]
        if seglen < 2:
            return None
        if code in _JPEG_SOF:
            rest = f.read(seglen - 2)
            if len(rest) < 5:
                return None
            height, width = struct.unpack(">HH", rest[1:5])
            return width, height
        f.seek(seglen - 2, 1)

def _webp_size(data):
    if len(data) < 30:
        return None
    kind = data[12:16]
    if kind == b"VP8X":
        width = 1 + int.from_bytes(data[24:27], "little")
        height = 1 + int.from_bytes(data[27:30], "little")
        return width, height
    if kind == b"VP8 " and len(data) >= 30:
        width, height = struct.unpack("<HH", data[26:30])
        return width & 0x3FFF, height & 0x3FFF
    if kind == b"VP8L" and len(data) >= 25:
        bits = int.from_bytes(data[21:25], "little")
        return (bits & 0x3FFF) + 1, ((bits >> 14) & 0x3FFF) + 1
    return None

def guide_card_path(lang, slug):
    safe = slug.replace("/", "--")
    return f"/assets/guides/cards/{lang}/{safe}.png"

def guide_lead(lang, slug, title):
    """Large lead image for a guide: the guide's own photo, or a 1200x675 title card."""
    img = GUIDES[slug].get("image") or {}
    src = _clean(img.get("src"))
    if src and "/" not in src and not src.startswith("."):
        path = os.path.join(HERE, "static", "guides", src)
        size = _image_size(path) if os.path.isfile(path) else None
        if size and size[0] >= DISCOVER_MIN_W:
            altmap = img.get("alt") if isinstance(img.get("alt"), dict) else {}
            alt = _clean(altmap.get(lang)) or _clean(altmap.get("en")) or title
            rel = "/assets/guides/" + src
            return {
                "kind": "photo", "path": rel, "url": absu(rel),
                "width": size[0], "height": size[1], "alt": alt,
            }
    rel = guide_card_path(lang, slug)
    return {
        "kind": "card", "path": rel, "url": absu(rel),
        "width": DISCOVER_CARD_W, "height": DISCOVER_CARD_H, "alt": title,
    }

def _wrap_lines(draw, text, font, max_width):
    words = [w for w in text.split() if w]
    if not words:
        return [""]
    lines, cur = [], words[0]
    for word in words[1:]:
        trial = cur + " " + word
        if draw.textlength(trial, font=font) <= max_width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines

def render_title_card(title):
    """Branded 1200x675 PNG. Site colours and the page title. No photograph."""
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        raise SystemExit("Pillow is required to draw guide title cards. Install it with: pip install pillow")
    if not os.path.isfile(CARD_FONT):
        raise SystemExit(f"missing {CARD_FONT}")
    width, height = DISCOVER_CARD_W, DISCOVER_CARD_H
    pine = (30, 61, 52)
    copper = (140, 74, 47)
    sand = (231, 199, 164)
    paper = (247, 243, 236)
    img = Image.new("RGB", (width, height), pine)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, width, 8), fill=copper)
    draw.rectangle((0, height - 12, width, height), fill=sand)
    brand = ImageFont.truetype(CARD_FONT, 32)
    draw.text((80, 52), SITE, font=brand, fill=sand)
    brand_w = int(draw.textlength(SITE, font=brand))
    draw.rectangle((80, 104, 80 + brand_w, 108), fill=copper)
    text = " ".join((title or SITE).split())
    max_w = width - 160
    chosen = None
    for size in range(64, 27, -2):
        font = ImageFont.truetype(CARD_FONT, size)
        lines = _wrap_lines(draw, text, font, max_w)
        ascent, descent = font.getmetrics()
        line_h = ascent + descent + max(6, size // 6)
        block = line_h * len(lines)
        too_wide = any(draw.textlength(line, font=font) > max_w for line in lines)
        if not too_wide and len(lines) <= 6 and 140 + block <= height - 40:
            chosen = (font, lines, line_h)
            break
    if chosen is None:
        font = ImageFont.truetype(CARD_FONT, 28)
        lines = _wrap_lines(draw, text, font, max_w)
        ascent, descent = font.getmetrics()
        line_h = ascent + descent + 6
        chosen = (font, lines, line_h)
    font, lines, line_h = chosen
    y = 140
    for line in lines:
        draw.text((80, y), line, font=font, fill=paper)
        y += line_h
    buf = io.BytesIO()
    img.save(buf, format="PNG", optimize=False)
    return buf.getvalue()

def write_guide_cards():
    """Draw a title card for every guide language that has no 1200px-wide photo."""
    for slug in GUIDE_ORDER:
        for lang in LANGS:
            title = GUIDES[slug]["text"][lang]["title"]
            lead = guide_lead(lang, slug, title)
            if lead["kind"] != "card":
                continue
            dest = os.path.join(OUT, lead["path"].lstrip("/"))
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with open(dest, "wb") as f:
                f.write(render_title_card(title))

def guide_lead_figure(lang, slug, lead):
    """The large image at the top of a guide. A small extra photo stays below the card."""
    if lead["kind"] == "photo":
        return guide_figure(lang, slug)
    card = (
        f'<figure class="guide-fig"><img src="{href(lead["path"])}" alt="{e(lead["alt"])}" '
        f'width="{lead["width"]}" height="{lead["height"]}" fetchpriority="high"></figure>'
    )
    extra = guide_figure(lang, slug)
    return card + extra

def guide_figure(lang, slug):
    """Optional photograph stored beside the guide. Empty when the guide has none."""
    img = GUIDES[slug].get("image") or {}
    src = _clean(img.get("src"))
    if not src or "/" in src or src.startswith("."):
        return ""
    altmap = img.get("alt") if isinstance(img.get("alt"), dict) else {}
    credmap = img.get("credit") if isinstance(img.get("credit"), dict) else {}
    alt = _clean(altmap.get(lang)) or _clean(altmap.get("en"))
    credit = _clean(credmap.get(lang)) or _clean(credmap.get("en"))
    url = _https(img.get("credit_url"))
    cap = f'<a href="{e(url)}" rel="noopener">{e(credit or url)}</a>' if url else e(credit)
    wh = ""
    if img.get("width") and img.get("height"):
        wh = f' width="{int(img["width"])}" height="{int(img["height"])}"'
    return (f'<figure class="guide-fig"><img src="{href("/assets/guides/" + src)}" alt="{e(alt)}"{wh} loading="lazy">'
            f"<figcaption>{cap}</figcaption></figure>")

# Search keywords for guides that carry a keywords meta tag and Article keywords.
GUIDE_KEYWORDS = {
    "immovable-property-tax": {
        "en": "immovable property tax Cyprus, Cyprus property tax, property tax Cyprus 2026, Cyprus immovable property tax calculator, annual property tax Cyprus abolished, municipal property fee Cyprus, sewerage charges Cyprus, Law 86(I)/2016",
        "ru": "налог на недвижимость Кипр, налог на имущество Кипр 2026, immovable property tax Кипр, калькулятор налога на недвижимость Кипр, отмена налога на недвижимость 2017, муниципальный сбор Кипр, канализационный сбор Кипр",
    },
    "stamp-duty": {
        "en": "stamp duty Cyprus, Cyprus stamp duty 2026, maximum stamp duty Cyprus, stamp duty law Cyprus, Law 239(I)/2025, stamp duty abolished Cyprus, stamp duty rates Cyprus, stamp duty property contract Cyprus",
        "ru": "гербовый сбор Кипр, гербовый сбор Кипр 2026, stamp duty Кипр, отмена гербового сбора, закон 239(I)/2025, максимальный гербовый сбор, гербовый сбор договор купли-продажи Кипр",
    },
    "ip-box": {
        "en": "Cyprus IP box, Cyprus IP box 2026, royalty tax Cyprus, Cyprus royalties withholding tax, IP box 3%, nexus fraction Cyprus, qualifying intangible assets Cyprus, software royalties Cyprus",
        "ru": "налог на роялти Кипр, кипр налог на роялти, IP box Кипр, IP box 3%, удержание налога с роялти Кипр, интеллектуальная собственность Кипр налог, коэффициент nexus, роялти за программы Кипр",
    },
    "for-foreigners/cyprus-citizenship-naturalisation": {
        "en": "Cyprus citizenship by naturalisation, Cyprus citizenship requirements, form M127, Cyprus citizenship exam, Greek B1 Cyprus, 7 years residence Cyprus citizenship, 90 days absence Cyprus citizenship, Cyprus citizenship fees",
        "ru": "гражданство Кипра по натурализации, требования гражданства Кипра, форма M127, экзамен на гражданство Кипра, греческий B1 Кипр, 7 лет проживания гражданство Кипра, 90 дней отсутствия, сборы за гражданство Кипра",
        "el": "πολιτογράφηση Κύπρος, προϋποθέσεις κυπριακής υπηκοότητας, έντυπο M127, εξέταση πολιτογράφησης Κύπρος, ελληνικά B1, 7 έτη διαμονής, 90 ημέρες απουσίας, τέλη πολιτογράφησης",
    },
    "import-parcels-customs-vat": {
        "en": "Cyprus customs duty parcels 2026, EU €3 parcel duty, €150 duty exemption ended, Union handling fee €2, import VAT Cyprus 19%, IOSS Cyprus, Cyprus Post THALISUPP, presentation to customs fee, Temu Shein customs Cyprus, gift exemption €45",
        "ru": "таможенная пошлина Кипр посылки 2026, пошлина €3 ЕС, отмена освобождения €150, единый сбор за оформление €2, ввозной НДС Кипр 19%, IOSS Кипр, Кипрская почта THALISUPP, сбор за предъявление таможне, пошлина Temu Shein Кипр, подарок до €45",
        "el": "τελωνειακός δασμός Κύπρος δέματα 2026, δασμός €3 ΕΕ, κατάργηση απαλλαγής €150, ενωσιακό τέλος διεκπεραίωσης €2, ΦΠΑ εισαγωγής Κύπρος 19%, IOSS Κύπρος, Ταχυδρομικές Υπηρεσίες THALISUPP, τέλος παρουσίασης στο τελωνείο, τελωνείο Temu Shein Κύπρος, δώρο έως €45",
    },
}

# Guides about companies in Cyprus, the Netherlands and Estonia. Their comparison tables
# stack on phones, and their call to action is the work and relocation form.
STACK_TABLE_GUIDES = {
    "for-foreigners/company-cyprus-netherlands-estonia",
    "for-foreigners/open-bv-netherlands-non-resident",
    "for-foreigners/open-nv-netherlands",
}
WORK_GUIDES = set(STACK_TABLE_GUIDES)

COMPANY_COUNTRY_CARD = {
    "en": ("Company in Cyprus, the Netherlands or Estonia? Send a short request",
           "Say which country the company is in or would be in, and what you need. This is not a tax assessment."),
    "ru": ("Компания на Кипре, в Нидерландах или в Эстонии? Короткий запрос",
           "Напишите, в какой стране компания есть или планируется и что вам нужно. Это не расчёт налога."),
    "el": ("Εταιρεία στην Κύπρο, στην Ολλανδία ή στην Εσθονία; Στείλτε σύντομο αίτημα",
           "Γράψτε σε ποια χώρα είναι ή θα είναι η εταιρεία και τι χρειάζεστε. Δεν είναι φορολογικός υπολογισμός."),
}

def company_country_card(lang):
    h, p = COMPANY_COUNTRY_CARD[lang]
    return (f'<aside class="cta consult-cta"><h2>{e(h)}</h2><p>{e(p)}</p>'
            f'<div class="cta-btns"><a class="go" href="{work_consult_href(lang, "Company")}">{e(WORK_CONSULT[lang]["go"])}</a></div></aside>')

def stack_tables(body_html):
    """Mark guide tables so they stack on narrow screens, labelling each cell with its column."""
    def fix(m):
        table = m.group(0)
        heads = [re.sub(r"<[^>]+>", "", h).strip() for h in re.findall(r"<th>(.*?)</th>", table, flags=re.S)]
        def row(rm):
            cells = re.findall(r"<td>(.*?)</td>", rm.group(0), flags=re.S)
            out = []
            for i, c in enumerate(cells):
                label = heads[i] if i < len(heads) else ""
                attr = f' data-label="{e(label)}"' if i > 0 and label else ""
                out.append(f"<td{attr}>{c}</td>")
            return "<tr>" + "".join(out) + "</tr>"
        table = re.sub(r"<tr><td>.*?</tr>", row, table, flags=re.S)
        return table.replace('<div class="table-wrap">', '<div class="table-wrap stack">', 1)
    return re.sub(r'<div class="table-wrap"><table class="compare">.*?</table></div>', fix, body_html, flags=re.S)

def guide_page(lang, slug, words_out):
    u = UI[lang]
    meta, md = load_md(lang, slug)
    body_html, faqs, src, count = parse(md)
    if slug in STACK_TABLE_GUIDES:
        body_html = stack_tables(body_html)
    words_out.append((lang, slug, count))
    path = loc(lang, f"/guides/{slug}/")
    def alt(l, slug=slug):
        return loc(l, f"/guides/{slug}/")
    faq_html = ""
    if faqs:
        faq_html = f'<section class="faq"><h2>{e(u["faq"])}</h2>' + "".join(
            f"<details><summary>{inline(q)}</summary><p>{inline(a)}</p></details>" for q, a in faqs) + "</section>"
    ld = [
        {"@context":"https://schema.org","@type":"Article","headline":meta["title"],"description":meta["description"],
         "inLanguage":lang,"datePublished":guide_published(slug),"dateModified":guide_modified(slug),"mainEntityOfPage":absu(path),
         "author":{"@type":"Organization","name":SITE,"url":absu("/"),"sameAs":[TG_RU, TG_EN]},
         "publisher":{"@type":"Organization","name":SITE,"url":absu("/"),"sameAs":[TG_RU, TG_EN]}},
    ]
    if faqs:
        ld.append({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
            {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faqs]})
    rel_items = pick_related_pages(lang, "guide", slug)
    rel_list = related_pages_ld(lang, rel_items)
    if rel_list:
        ld.append(rel_list)
    steps = GUIDES[slug]["text"][lang].get("howto") or []
    if steps:
        ld.append({"@context":"https://schema.org","@type":"HowTo","name":meta["title"],
                   "description":meta["description"],"inLanguage":lang,
                   "step":[{"@type":"HowToStep","position":i,"name":step["name"],"text":step["text"],
                            "url":absu(path)} for i, step in enumerate(steps, 1)]})
    crumb = f'<a href="{href(loc(lang, "/guides/"))}">{e(u["guides"])}</a>'
    if "/" in slug:
        parent = slug.split("/", 1)[0]
        if parent in GUIDES:
            parent_meta, _ = load_md(lang, parent)
            crumb += f' · <a href="{href(loc(lang, "/guides/"+parent+"/"))}">{e(parent_meta["title"])}</a>'
    lead = guide_lead(lang, slug, meta["title"])
    figure = guide_lead_figure(lang, slug, lead)
    ld[0]["image"] = {
        "@type": "ImageObject",
        "url": lead["url"],
        "width": lead["width"],
        "height": lead["height"],
    }
    wallet = trezor_box(lang) if slug == "for-foreigners/crypto" else ""
    disclosure = "" if wallet else (
        affiliate_disclosure(lang) if ('data-affiliate="' in body_html or 'data-amazon-search="' in body_html) else ""
    )
    # An optional longer "answer" field feeds the 30-second box; the meta description stays short.
    answer_text = GUIDES[slug]["text"][lang].get("answer") or meta["description"]
    quick = (
        f'<aside class="answer"><h2>{e(seo_blocks.HEADINGS[lang]["answer"])}</h2>'
        f'<p>{e(answer_text)}</p></aside>'
    )
    sources_html = (
        f'<section class="src"><h2>{e(u["sources"])}</h2><ul>{src}</ul></section>' if src else ""
    )
    body = f'''<main id="main" class="wrap page">{crumb_nav(lang, path, meta["title"])}<p class="meta">{crumb}</p>
<article><h1>{e(meta["title"])}</h1>{quick}<p class="lede">{e(meta["description"])}</p>
{figure}
<p class="banner">{e(DISCLAIMER[lang])}</p>{ad("guide-top")}
<div class="body">{body_html}</div>
{wallet}
{disclosure}
{related_from_guide(lang, slug)}
{faq_html}
{sources_html}
{related_pages_html(lang, "guide", slug)}
{company_country_card(lang) if slug in WORK_GUIDES else lead_card(lang)}
{"" if slug in WORK_GUIDES else consult_card(lang)}
{ad("guide-bottom")}
{partners_block(lang, "guides", slug)}{telegram_card(lang)}
{news_block(lang)}</article></main>'''
    robots = "noindex,follow" if (lang in GUIDES[slug]["missing"] or slug in THIN_GUIDES) else "index,follow,max-image-preview:large"
    kw = GUIDE_KEYWORDS.get(slug, {}).get(lang)
    if kw:
        ld[0]["keywords"] = kw
    return page_shell(lang, f'{meta["title"]} | {SITE}', meta["description"], path, alt, body, ld, robots=robots, share=lead, keywords=kw)

def linkify(escaped):
    """Turn plain https:// addresses in already escaped text into links."""
    return re.sub(r'(https://[A-Za-z0-9./_-]+[A-Za-z0-9/_-])', r'<a href="\1" rel="noopener nofollow" target="_blank">\1</a>', escaped)

def static_page(lang, slug):
    title, desc, paras = PAGES[slug]["text"][lang]
    path = loc(lang, f"/{slug}/")
    def alt(l, slug=slug):
        return loc(l, f"/{slug}/")
    body_html = "".join(
        f"<h2>{e(p[3:].strip())}</h2>" if p.startswith("## ") else f"<p>{linkify(e(p))}</p>" for p in paras
    )
    body = f'<main id="main" class="wrap page"><h1>{e(title)}</h1><p class="lede">{e(desc)}</p><div class="body">{body_html}</div>'
    if slug in ("about", "editorial-policy"):
        body += f'<p><a href="{href(loc(lang, "/contact/"))}">{e(UI[lang]["contact"])}</a></p>'
    body += site_related_block(lang) + "</main>"
    robots = "noindex,follow" if lang in PAGES[slug]["missing"] else "index,follow,max-image-preview:large"
    if slug == "editorial-policy":
        kw = EDITORIAL_KW[lang]
        ld = [{
            "@context": "https://schema.org", "@type": "WebPage", "name": title,
            "description": desc, "url": absu(path), "inLanguage": lang, "keywords": kw,
            "isPartOf": {"@type": "WebSite", "name": SITE, "url": absu("/")},
            "publisher": {"@type": "Organization", "name": SITE, "url": absu("/"),
                          "email": "info@mycytax.com"},
            "about": {"@type": "Thing", "name": title},
        }]
        return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body, ld, robots=robots, keywords=kw)
    return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body, robots=robots)

EDITORIAL_KW = {
    "en": "MyCyTax editorial policy, Cyprus tax calculator sources, corrections, editorial team",
    "ru": "редакционная политика MyCyTax, источники налоговых ставок Кипра, исправления, редакция",
    "el": "συντακτική πολιτική MyCyTax, πηγές φορολογικών συντελεστών Κύπρου, διορθώσεις",
}

def contact(lang):
    u = UI[lang]
    path = loc(lang, "/contact/")
    def alt(l):
        return loc(l, "/contact/")
    title, desc, intro = u["contact_t"], u["contact_d"], u["contact_i"]
    body = f'<main id="main" class="wrap page"><h1>{e(title)}</h1><p class="lede">{e(desc)}</p><p>{e(intro)}</p><p class="banner">{e(DISCLAIMER[lang])}</p>{form(lang, loc(lang, "/contact/thanks/"))}{site_related_block(lang)}</main>'
    return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body)

# Instagram link-in-bio. Not linked from the site nav. One page per language.
# Generated here because main() deletes directories it does not rewrite.
LINKS_UTM = "utm_source=instagram&utm_medium=social&utm_content=links"
LINKS_TAGLINE = {
    "en": "Free Cyprus property tax calculators & guides",
    "ru": "Бесплатные калькуляторы и справочники по налогам Кипра",
    "el": "Δωρεάν υπολογιστές και οδηγοί για φόρους ακινήτων στην Κύπρο",
}
LINKS_DESC = {
    "en": (
        "Free Cyprus property tax calculators and guides: transfer fees, stamp duty, "
        "VAT, capital gains, rental income, tax residency, non-dom status and a residence permit."
    ),
    "ru": (
        "Бесплатные калькуляторы и справочники по налогам Кипра: сборы кадастра, гербовый сбор, "
        "НДС, прирост капитала, аренда, налоговое резидентство, non-dom и ВНЖ."
    ),
    "el": (
        "Δωρεάν υπολογιστές και οδηγοί για φόρους ακινήτων στην Κύπρο: τέλη μεταβίβασης, χαρτόσημο, "
        "ΦΠΑ, κεφαλαιουχικά κέρδη, ενοίκιο, φορολογική κατοικία, non-dom και άδεια διαμονής."
    ),
}
LINKS_ITEMS = [
    ("Transfer fees calculator", "/calculators/transfer-fees/"),
    ("Stamp duty", "/calculators/stamp-duty/"),
    ("VAT on new property 5% or 19%", "/calculators/vat/"),
    ("Capital gains tax", "/calculators/capital-gains/"),
    ("Rental income tax & yield", "/calculators/rental-yield/"),
    ("Tax residency 60/183-day guide", "/guides/tax-residency/"),
    ("Non-dom guide", "/guides/non-dom/"),
    ("Residence permit via property", "/guides/residence-permit/"),
    ("All calculators", "/"),
]
LINKS_LABELS = {
    "ru": [
        "Калькулятор сборов за переоформление",
        "Гербовый сбор",
        "НДС на новое жильё: 5% или 19%",
        "Налог на прирост капитала",
        "Налог на аренду и доходность",
        "Налоговое резидентство: 60 и 183 дня",
        "Справочник по non-dom",
        "ВНЖ через покупку недвижимости",
        "Все калькуляторы",
    ],
    "el": [
        "Υπολογιστής τελών μεταβίβασης",
        "Χαρτόσημο",
        "ΦΠΑ σε νέα κατοικία: 5% ή 19%",
        "Φόρος κεφαλαιουχικών κερδών",
        "Φόρος ενοικίου και απόδοση",
        "Φορολογική κατοικία: 60 και 183 ημέρες",
        "Οδηγός non-dom",
        "Άδεια διαμονής μέσω ακινήτου",
        "Όλοι οι υπολογιστές",
    ],
}

def links_labels(lang):
    if lang == "en":
        return [label for label, _dest in LINKS_ITEMS]
    return LINKS_LABELS[lang]

def links_dest(lang, path):
    """Same path in the page language. A query on the path is kept."""
    base, _, query = path.partition("?")
    localized = loc(lang, base)
    return localized + (("?" + query) if query else "")

def links_url(path):
    """Add the Instagram campaign query. Keep a query the path already has."""
    base, _, query = path.partition("?")
    params = LINKS_UTM if not query else query + "&" + LINKS_UTM
    return href(base) + "?" + params

def links_page(lang="en"):
    tagline = LINKS_TAGLINE[lang]
    title = f"{tagline} | {SITE}"
    desc = LINKS_DESC[lang]
    path = loc(lang, "/links/")
    def alt(l):
        return loc(l, "/links/")
    labels = links_labels(lang)
    if len(labels) != len(LINKS_ITEMS):
        raise SystemExit(f"links labels for {lang} do not match LINKS_ITEMS")
    items = [(label, links_dest(lang, dest)) for label, (_en, dest) in zip(labels, LINKS_ITEMS)]
    items.append((LEAD[lang]["buy"], links_dest(lang, "/contact/?type=buy")))
    anchors = []
    for index, (label, dest) in enumerate(items):
        kind = ' class="bio-contact"' if index == len(items) - 1 else ""
        # The UTM tags are for Instagram attribution only. nofollow keeps crawlers off the
        # tagged copies; every target also carries a canonical without the query.
        anchors.append(f'<a{kind} href="{e(links_url(dest))}" rel="nofollow">{e(label)}</a>')
    ld = {
        "@context": "https://schema.org", "@type": "WebPage",
        "name": title, "description": desc, "url": absu(path), "inLanguage": lang,
        "isPartOf": {"@type": "WebSite", "name": SITE, "url": absu("/")},
    }
    body = f'''<a class="skip" href="#main">{e(UI[lang]["home"])}</a><main id="main" class="bio"><div class="bio-brand">
<a class="logo" href="{href(loc(lang, "/"))}">{e(SITE)}</a>
<p class="bio-tag">{e(tagline)}</p></div>
<nav class="bio-links" aria-label="{e(SITE)}">{"".join(anchors)}</nav></main>'''
    return head(lang, title, desc, path, alt, with_breadcrumbs(lang, path, title, [ld]), robots="noindex,follow") + body + footer(lang)

def thanks(lang):
    u = UI[lang]
    path = loc(lang, "/contact/thanks/")
    def alt(l):
        return loc(l, "/contact/thanks/")
    title, desc, text = u["thanks_t"], u["thanks_d"], u["thanks_i"]
    body = f'<main id="main" class="wrap page"><h1>{e(title)}</h1><p>{e(text)}</p></main>'
    return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body, robots="noindex,follow")

def w(rel, content):
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf8") as f:
        f.write(content)

_GIT_DAYS = {}

def git_days(path):
    """(first commit day, last commit day) for a repo path, or (None, None)."""
    if path in _GIT_DAYS:
        return _GIT_DAYS[path]
    try:
        proc = subprocess.run(
            ["git", "-C", ROOT, "log", "--follow", "--format=%cs", "--", path],
            capture_output=True, text=True, timeout=20, check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        _GIT_DAYS[path] = (None, None)
        return _GIT_DAYS[path]
    days = [
        line.strip() for line in (proc.stdout or "").splitlines()
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", line.strip())
    ]
    _GIT_DAYS[path] = (days[-1], days[0]) if days else (None, None)
    return _GIT_DAYS[path]

def guide_published(slug):
    first, last = git_days(f"source/content/guides/{slug}.json")
    return first or last or TODAY

def guide_modified(slug):
    first, last = git_days(f"source/content/guides/{slug}.json")
    return last or first or TODAY

def bare_path(path):
    """Drop the /ru or /el prefix so a translation shares its source with English."""
    if not path.startswith("/"):
        path = "/" + path
    for lang in ("ru", "el"):
        if path == f"/{lang}" or path == f"/{lang}/":
            return "/"
        prefix = f"/{lang}/"
        if path.startswith(prefix):
            return "/" + path[len(prefix):]
    return path

def sources_for(path):
    """Files whose last commit is the page's modification date."""
    bare = bare_path(path).split("?")[0]
    if bare.endswith("feed.xml"):
        return [f"source/content/guides/{slug}.json" for slug in GUIDE_ORDER]
    parts = [part for part in bare.strip("/").split("/") if part]
    if not parts:
        return ["source/build.py"]
    if len(parts) == 1 and parts[0] in PAGE_ORDER:
        return [f"source/content/pages/{parts[0]}.json"]
    if parts[0] == "guides" and len(parts) >= 2:
        slug = "/".join(parts[1:])
        return [f"source/content/guides/{slug.replace('/', '--')}.json"]
    if parts[0] == "real-estate":
        return ["source/build.py", "data/properties.json"]
    if parts[0] == "calculators" and len(parts) == 2:
        return ["source/build.py", "source/static/calc.js", "source/calc_extra.py"]
    if parts == ["faq"]:
        return ["source/build.py", "source/faq_data.py"]
    return ["source/build.py"]

def page_lastmod(path):
    """Git last-commit day of the page source, or the build day when git has none."""
    found = []
    for src in sources_for(path):
        _first, last = git_days(src)
        if last:
            found.append(last)
    if found:
        return max(found)
    return datetime.date.today().isoformat()

def noindexed_version(path):
    """True when this language version is a noindex fallback to the Russian text."""
    bare = bare_path(path).split("?")[0]
    lang = next((l for l in LANGS if l != "en" and path.startswith(f"/{l}/")), "en")
    parts = [part for part in bare.strip("/").split("/") if part]
    # Thin or near-duplicate pages that are noindex in every language.
    if parts[:1] in (["links"], ["buying-checklist"]) and len(parts) == 1:
        return True
    if len(parts) == 2 and parts[0] == "real-estate":
        return True
    if len(parts) == 3 and parts[:2] == ["calculators", "net-salary"] and not INDEX_SALARY_AMOUNT_PAGES:
        return True
    if len(parts) == 1 and parts[0] in PAGES:
        return lang in PAGES[parts[0]]["missing"]
    if len(parts) >= 2 and parts[0] == "guides":
        slug = "/".join(parts[1:])
        g = GUIDES.get(slug) or GUIDES.get(slug.replace("/", "--"))
        if slug in THIN_GUIDES:
            return True
        return bool(g) and lang in g["missing"]
    return False

def lastmod_store():
    import lastmod_state
    path = os.environ.get("LASTMOD_STATE", os.path.join(HERE, "lastmod-state.json"))
    return lastmod_state.LastmodStore(path, datetime.date.today().isoformat())

def sitemap_lastmod(store, path):
    """Pages generated from build.py alone change their git date on every code commit.
    For those, keep the day the page text last changed (content hash store), seeded
    with the git date. Pages with their own content file keep the git date."""
    git_day = page_lastmod(path)
    if "source/build.py" not in sources_for(path):
        return git_day
    rel = path.lstrip("/")
    html_file = os.path.join(OUT, rel, "index.html") if path.endswith("/") else os.path.join(OUT, rel)
    return store.date(path, html_file, first_seen=git_day)

PROPERTIES_PATH = os.path.join(ROOT, "data", "properties.json")
LISTING_TYPES = ("project", "apartment", "villa", "house", "land", "commercial")
LISTING_STATUSES = ("available", "sold", "under-construction")
REAL_ESTATE_GUIDES = (
    "taxes-overview", "buying-as-a-foreigner", "total-cost", "off-plan", "title-deeds",
    "selling-and-taxes", "renting-out", "residence-permit", "mortgage-comparison",
    "relocation/cost-and-tax", "resident-handbook/utilities", "water-tariff-proposal",
)
PROPERTY_LABELS = {
 "en": {
    "listings": "Listings", "guides": "Guides", "calcs": "Calculators",
    "empty": "No properties are listed at the moment.",
    "calc_h": "Calculators for this price",
    "type": {"project": "Project", "apartment": "Apartment", "villa": "Villa", "house": "House", "land": "Land", "commercial": "Commercial"},
    "status": {"available": "Available", "sold": "Sold", "under-construction": "Under construction"},
 },
 "ru": {
    "listings": "Объявления", "guides": "Справочники", "calcs": "Калькуляторы",
    "empty": "Сейчас нет опубликованных объявлений.",
    "calc_h": "Калькуляторы с этой ценой",
    "type": {"project": "Проект", "apartment": "Квартира", "villa": "Вилла", "house": "Дом", "land": "Участок", "commercial": "Коммерция"},
    "status": {"available": "Свободно", "sold": "Продано", "under-construction": "Строится"},
 },
 "el": {
    "listings": "Αγγελίες", "guides": "Οδηγοί", "calcs": "Υπολογιστές",
    "empty": "Δεν υπάρχουν δημοσιευμένες αγγελίες αυτή τη στιγμή.",
    "calc_h": "Υπολογιστές με αυτή την τιμή",
    "type": {"project": "Έργο", "apartment": "Διαμέρισμα", "villa": "Βίλα", "house": "Οικία", "land": "Οικόπεδο", "commercial": "Επαγγελματικό"},
    "status": {"available": "Διαθέσιμο", "sold": "Πωλήθηκε", "under-construction": "Υπό κατασκευή"},
 },
}

def _listing_number(value, ident, field):
    if value is None or value == "":
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise SystemExit(f"data/properties.json: {ident}: {field} must be a number or null")
    if value < 0:
        raise SystemExit(f"data/properties.json: {ident}: {field} cannot be negative")
    return value

def load_properties(path=None):
    path = path or PROPERTIES_PATH
    if not os.path.isfile(path):
        raise SystemExit(f"missing {path}")
    with open(path, encoding="utf8") as f:
        data = json.load(f)
    rows = data.get("listings") if isinstance(data, dict) else None
    if not isinstance(rows, list):
        raise SystemExit(f"{path}: expected an object with a listings list")
    out, seen = [], set()
    for index, raw in enumerate(rows, 1):
        if not isinstance(raw, dict):
            raise SystemExit(f"{path}: listing {index} is not an object")
        ident = _clean(raw.get("id"))
        where = f"{path}: {ident or index}"
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", ident or ""):
            raise SystemExit(f"{where}: id must be lower-case letters, digits and hyphens")
        if ident in seen:
            raise SystemExit(f"{where}: duplicate id")
        seen.add(ident)
        if not isinstance(raw.get("published"), bool):
            raise SystemExit(f"{where}: published must be true or false")
        if not isinstance(raw.get("price_from"), bool):
            raise SystemExit(f"{where}: price_from must be true or false")
        title = raw.get("title") if isinstance(raw.get("title"), dict) else {}
        desc = raw.get("description") if isinstance(raw.get("description"), dict) else {}
        for lang in LANGS:
            if not _clean(title.get(lang)) or not _clean(desc.get(lang)):
                raise SystemExit(f"{where}: {lang} title and description are required")
        kind, status = _clean(raw.get("type")), _clean(raw.get("status"))
        if kind not in LISTING_TYPES:
            raise SystemExit(f"{where}: type must be one of {', '.join(LISTING_TYPES)}")
        if status not in LISTING_STATUSES:
            raise SystemExit(f"{where}: status must be one of {', '.join(LISTING_STATUSES)}")
        price = _listing_number(raw.get("price_eur"), ident, "price_eur")
        area = _listing_number(raw.get("area_m2"), ident, "area_m2")
        beds = raw.get("bedrooms")
        if beds is not None and beds != "":
            if isinstance(beds, bool) or not isinstance(beds, int):
                raise SystemExit(f"{where}: bedrooms must be a whole number or null")
            if beds < 0:
                raise SystemExit(f"{where}: bedrooms cannot be negative")
        else:
            beds = None
        photos = raw.get("photos") if raw.get("photos") is not None else []
        if not isinstance(photos, list):
            raise SystemExit(f"{where}: photos must be a list")
        prefix = f"images/properties/{ident}/"
        clean_photos = []
        for photo in photos:
            photo = _clean(photo)
            if not photo.startswith(prefix) or ".." in photo:
                raise SystemExit(f"{where}: each photo must start with {prefix}")
            if raw["published"] and not os.path.isfile(os.path.join(ROOT, photo)):
                raise SystemExit(f"{where}: missing {photo}")
            clean_photos.append(photo)
        out.append({
            "id": ident, "published": raw["published"], "title": {l: _clean(title[l]) for l in LANGS},
            "description": {l: _clean(desc[l]) for l in LANGS}, "type": kind, "status": status,
            "city": _clean(raw.get("city")), "area": _clean(raw.get("area")),
            "price_eur": price, "price_from": raw["price_from"], "bedrooms": beds, "area_m2": area,
            "photos": clean_photos,
        })
    return out

PROPERTIES = load_properties()

def published_listings(rows=None):
    rows = PROPERTIES if rows is None else rows
    return [row for row in rows if row["published"]]

def euro_text(lang, amount, price_from=False):
    number = int(amount) if float(amount).is_integer() else amount
    if isinstance(number, int):
        grouped = f"{number:,}"
        if lang == "ru":
            grouped = grouped.replace(",", " ")
        elif lang == "el":
            grouped = grouped.replace(",", ".")
        text = "€" + grouped
    else:
        text = f"€{number}"
    if price_from:
        return {"en": "From ", "ru": "От ", "el": "Από "}[lang] + text
    return text

# Same wording CyNews24 puts on a price that the source states as excluding VAT.
_VAT_NOTE = {"en": "+ VAT", "ru": "без НДС", "el": "πλέον ΦΠΑ"}
_PRICE_ON_REQUEST = {
    "en": "Price on request",
    "ru": "Цена по запросу",
    "el": "Τιμή κατόπιν αιτήματος",
}
_AREA_UNIT = {"en": "m²", "ru": "м²", "el": "τ.μ."}

def price_vat_note(lang, description):
    """VAT status for the catalogue price, only when this language's text says the price excludes VAT."""
    text = description or ""
    if lang == "en" and re.search(
        r"\+\s*VAT|\bplus VAT\b|\bexcluding VAT\b|\bexcludes VAT\b|\bexclude VAT\b", text, re.I,
    ):
        return _VAT_NOTE["en"]
    if lang == "ru":
        if "без НДС" in text:
            return _VAT_NOTE["ru"]
        if re.search(r"\+\s*НДС", text):
            return "+ НДС"
    if lang == "el" and ("πλέον ΦΠΑ" in text or "χωρίς ΦΠΑ" in text):
        return _VAT_NOTE["el"]
    return ""

def beds_text(lang, count):
    if lang == "en":
        return "1 bedroom" if count == 1 else f"{count} bedrooms"
    if lang == "el":
        return "1 υπνοδωμάτιο" if count == 1 else f"{count} υπνοδωμάτια"
    if count % 10 == 1 and count % 100 != 11:
        word = "спальня"
    elif count % 10 in (2, 3, 4) and count % 100 not in (12, 13, 14):
        word = "спальни"
    else:
        word = "спален"
    return f"{count} {word}"

def area_text(lang, value):
    number = int(value) if float(value).is_integer() else value
    return f"{number} {_AREA_UNIT[lang]}"

def listing_place(item):
    return ", ".join(part for part in (item["area"], item["city"]) if part)

def listing_facts(lang, item):
    labels = PROPERTY_LABELS[lang]
    bits = [labels["type"][item["type"]]]
    place = listing_place(item)
    if place:
        bits.append(place)
    if item["price_eur"] is not None:
        price = euro_text(lang, item["price_eur"], item["price_from"])
        note = price_vat_note(lang, (item.get("description") or {}).get(lang, ""))
        if note:
            price = f"{price} {note}"
        bits.append(price)
    else:
        bits.append(_PRICE_ON_REQUEST[lang])
    if item["bedrooms"] is not None:
        bits.append(beds_text(lang, item["bedrooms"]))
    if item["area_m2"] is not None:
        bits.append(area_text(lang, item["area_m2"]))
    bits.append(labels["status"][item["status"]])
    return bits

def listing_calc_links(lang, item):
    """Open the four purchase calculators on this price, when a price is set."""
    price = item["price_eur"]
    if price is None:
        return ""
    number = int(price) if float(price).is_integer() else price
    area = item["area_m2"]
    area_q = ""
    if area is not None:
        area_q = "&area=" + (str(int(area)) if float(area).is_integer() else str(area))
    specs = (
        ("transfer-fees", f"value={number}"),
        ("vat", f"price={number}{area_q}"),
        ("stamp-duty", f"value={number}"),
        ("mortgage", f"principal={number}"),
    )
    items = []
    for slug, query in specs:
        name = CALCS[slug][lang][0]
        url = href(loc(lang, f"/calculators/{slug}/")) + "?" + query
        items.append(f'<li><a href="{e(url)}">{e(name)}</a></li>')
    heading = PROPERTY_LABELS[lang]["calc_h"]
    return f'<section class="src"><h2>{e(heading)}</h2><ul>{"".join(items)}</ul></section>'

LISTING_LEAD = {
 "en": dict(
    request="Request info",
    p="Send your name and a phone or WhatsApp number. We reply within 24 hours.",
    email="Email (optional)",
    interest="I'm interested in {title}",
    thanks_d="Your request about this listing has been sent.",
 ),
 "ru": dict(
    request="Оставить заявку",
    p="Оставьте имя и телефон или WhatsApp. Ответим в течение 24 часов.",
    email="Эл. почта (необязательно)",
    interest="Меня интересует {title}",
    thanks_d="Заявка по этому объявлению отправлена.",
 ),
 "el": dict(
    request="Ζητήστε πληροφορίες",
    p="Στείλτε το όνομά σας και ένα τηλέφωνο ή WhatsApp. Απαντάμε μέσα σε 24 ώρες.",
    email="Email (προαιρετικό)",
    interest="Ενδιαφέρομαι για {title}",
    thanks_d="Το αίτημά σας για αυτή την αγγελία στάλθηκε.",
 ),
}

def listing_interest(lang, title):
    return LISTING_LEAD[lang]["interest"].replace("{title}", title)

def listing_request_link(lang, href_target):
    label = LISTING_LEAD[lang]["request"]
    return f'<a class="request" href="{e(href_target)}">{e(label)}</a>'

def listing_form(lang, item, path):
    """Same FormSubmit address as the other lead forms. No script: the button is an anchor."""
    a = LEAD[lang]
    lead = LISTING_LEAD[lang]
    title = item["title"][lang]
    interest = listing_interest(lang, title)
    thanks = absu(loc(lang, "/real-estate/thanks/"))
    subject = e("MyCyTax lead: " + title)
    return f'''<section class="cta listing-lead" id="listing-lead"><h2>{e(lead["request"])}</h2><p>{e(lead["p"])}</p>
<form class="lead listing-form" action="https://formsubmit.co/{LEADS_EMAIL}" method="POST">
<input type="hidden" name="_subject" value="{subject}">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_captcha" value="false">
<input type="hidden" name="_next" value="{e(thanks)}">
<input type="hidden" name="listing" value="{e(title)}">
<input type="hidden" name="page url" value="{e(absu(path))}">
<p class="hp"><label>{e(a["honey"])}<input name="_honey" tabindex="-1" autocomplete="off"></label></p>
<label class="fld"><span>{e(a["name"])}</span><input name="name" required autocomplete="name"></label>
<label class="fld"><span>{e(a["phone"])}</span><input name="phone" required autocomplete="tel" inputmode="tel"></label>
<label class="fld"><span>{e(lead["email"])}</span><input type="email" name="email" autocomplete="email"></label>
<label class="fld"><span>{e(a["msg"])}</span><textarea name="message">{e(interest)}</textarea></label>
<label class="chk"><input type="checkbox" name="consent" value="yes" required><span>{e(a["consent"])}</span></label>
<button class="send" type="submit">{e(a["send"])}</button></form></section>'''

def listing_thanks(lang):
    u = UI[lang]
    lead = LISTING_LEAD[lang]
    path = loc(lang, "/real-estate/thanks/")
    def alt(l):
        return loc(l, "/real-estate/thanks/")
    title = u["thanks_t"]
    body = f'''<main id="main" class="wrap page"><h1>{e(title)}</h1><p>{e(lead["thanks_d"])}</p><p>{e(u["thanks_i"])}</p>
<p><a href="{href(loc(lang, "/real-estate/"))}">{e(u["real_estate"])}</a></p></main>'''
    return page_shell(lang, f"{title} | {SITE}", lead["thanks_d"], path, alt, body, robots="noindex,follow")

def listings_block(lang, rows=None):
    labels = PROPERTY_LABELS[lang]
    rows = published_listings() if rows is None else [row for row in rows if row["published"]]
    if not rows:
        return f'<h2 class="sec">{e(labels["listings"])}</h2><p class="empty">{e(labels["empty"])}</p>'
    cards = []
    for item in rows:
        photo = ""
        if item["photos"] and os.path.isfile(os.path.join(ROOT, item["photos"][0])):
            photo = f'<img src="{href("/" + item["photos"][0])}" alt="{e(item["title"][lang])}">'
        meta = " · ".join(e(bit) for bit in listing_facts(lang, item))
        url = href(loc(lang, f"/real-estate/{item['id']}/"))
        cards.append(
            f'<article class="prop-card">{photo}<div class="pad"><h2>{e(item["title"][lang])}</h2>'
            f'<p class="prop-meta">{meta}</p>'
            f'{listing_request_link(lang, url + "#listing-lead")}'
            f'<p>{e(item["description"][lang])}</p>'
            f'<a class="more" href="{url}">{e(UI[lang]["read"])}</a></div></article>'
        )
    return f'<h2 class="sec">{e(labels["listings"])}</h2><div class="prop-grid">{"".join(cards)}</div>'

# Public notes, not inventory. No developer site, no developer photograph.
OTHER_PROJECT_COPY = {
 "en": dict(
    h="Notes on other new projects",
    note="These are not MyCyTax listings and not links to the developer. A price below is the figure on the developer page, and it can change.",
    cta="Get independent advice",
 ),
 "ru": dict(
    h="Заметки о других новых проектах",
    note="Это не объявления MyCyTax и не ссылки на застройщика. Цена ниже — цифра со страницы застройщика, и она может измениться.",
    cta="Независимая консультация",
 ),
 "el": dict(
    h="Σημειώσεις για άλλα νέα έργα",
    note="Δεν είναι αγγελίες του MyCyTax και δεν είναι σύνδεσμοι προς τον κατασκευαστή. Η τιμή από κάτω είναι το ποσό στη σελίδα του κατασκευαστή και μπορεί να αλλάξει.",
    cta="Ανεξάρτητη συμβουλή",
 ),
}
OTHER_PROJECTS = (
 dict(name=":eden coast",
      place={"en": "Geroskipou, Paphos", "ru": "Героскипу, Пафос", "el": "Γεροσκήπου, Πάφος"},
      price={"en": "From €940,000 on the developer page", "ru": "От €940 000 на странице застройщика", "el": "Από €940.000 στη σελίδα του κατασκευαστή"},
      line={"en": "A BBF project. The developer summary lists 16 homes.",
            "ru": "Проект BBF. В сводке застройщика 16 объектов.",
            "el": "Έργο της BBF. Η σύνοψη του κατασκευαστή αναφέρει 16 κατοικίες."}),
 dict(name=":dream tower",
      place={"en": "Agios Tychonas, Limassol", "ru": "Агиос Тихонас, Лимассол", "el": "Άγιος Τύχωνας, Λεμεσός"},
      price={"en": "From €890,000 on the developer page", "ru": "От €890 000 на странице застройщика", "el": "Από €890.000 στη σελίδα του κατασκευαστή"},
      line={"en": "A 27-storey tower in the BBF sales portfolio.",
            "ru": "Башня в 27 этажей в портфеле продаж BBF.",
            "el": "Πύργος 27 ορόφων στο χαρτοφυλάκιο πωλήσεων της BBF."}),
 dict(name="KEAN",
      place={"en": "Limassol", "ru": "Лиμαссол", "el": "Λεμεσός"},
      price={"en": "Price on request", "ru": "Цена по запросу", "el": "Τιμή κατόπιν αιτήματος"},
      line={"en": "A BBF project in Limassol. No sale price is stated here.",
            "ru": "Проект BBF в Лимассоле. Продажная цена здесь не указана.",
            "el": "Έργο της BBF στη Λεμεσό. Εδώ δεν αναφέρεται τιμή πώλησης."}),
)

def other_projects_block(lang):
    copy = OTHER_PROJECT_COPY[lang]
    advice = contact_href(lang, "buy")
    cards = []
    for item in OTHER_PROJECTS:
        cards.append(
            f'<article class="prop-card"><div class="pad"><h2>{e(item["name"])}</h2>'
            f'<p class="prop-meta">{e(item["place"][lang])}</p>'
            f'<p>{e(item["price"][lang])}</p>'
            f'<p>{e(item["line"][lang])}</p>'
            f'<a class="request" href="{e(advice)}">{e(copy["cta"])}</a></div></article>'
        )
    return (
        f'<h2 class="sec">{e(copy["h"])}</h2><p>{e(copy["note"])}</p>'
        f'<div class="prop-grid">{"".join(cards)}</div>'
    )

def real_estate_page(lang):
    u = UI[lang]
    labels = PROPERTY_LABELS[lang]
    missing = [slug for slug in REAL_ESTATE_GUIDES if slug not in GUIDES]
    if missing:
        raise SystemExit("real estate section lists unknown guides: " + ", ".join(missing))
    guides = []
    for slug in REAL_ESTATE_GUIDES:
        meta, _ = load_md(lang, slug)
        guides.append(
            f'<article class="card"><h2>{e(meta["title"])}</h2><p>{e(meta["description"])}</p>'
            f'<a class="more" href="{href(loc(lang, "/guides/"+slug+"/"))}">{e(u["read"])}</a></article>'
        )
    calcs = []
    for slug in CALC_ORDER:
        title, desc = CALCS[slug][lang]
        calcs.append(
            f'<article class="card"><h2>{e(title)}</h2><p>{e(desc)}</p>'
            f'<a class="more" href="{href(loc(lang, "/calculators/"+slug+"/"))}">{e(u["open"])}</a></article>'
        )
    path = loc(lang, "/real-estate/")
    def alt(l):
        return loc(l, "/real-estate/")
    body = f'''<main id="main" class="wrap page"><h1>{e(u["real_estate"])}</h1><p class="lede">{e(u["real_estate_desc"])}</p>
{listings_block(lang)}
{other_projects_block(lang)}
<h2 class="sec">{e(labels["guides"])}</h2><div class="grid">{"".join(guides)}</div>
<h2 class="sec">{e(labels["calcs"])}</h2><div class="grid">{"".join(calcs)}</div>
{lead_card(lang)}</main>'''
    return page_shell(lang, f'{u["real_estate"]} | {SITE}', u["real_estate_desc"], path, alt, body)

def listing_detail(lang, item):
    u = UI[lang]
    labels = PROPERTY_LABELS[lang]
    path = loc(lang, f"/real-estate/{item['id']}/")
    def alt(l, item=item):
        return loc(l, f"/real-estate/{item['id']}/")
    gallery = "".join(
        f'<img src="{href("/" + photo)}" alt="{e(item["title"][lang])}">' for photo in item["photos"]
        if os.path.isfile(os.path.join(ROOT, photo))
    )
    gallery = f'<div class="gallery">{gallery}</div>' if gallery else ""
    facts = "".join(f"<span>{e(bit)}</span>" for bit in listing_facts(lang, item))
    badge = labels["status"][item["status"]]
    body = f'''<main id="main" class="wrap page"><p class="meta"><a href="{href(loc(lang, "/real-estate/"))}">{e(u["real_estate"])}</a></p>
<article><h1>{e(item["title"][lang])}</h1>
<p class="listing-request">{listing_request_link(lang, "#listing-lead")}</p>
<p class="meta"><span class="badge{" sold" if item["status"]=="sold" else ""}">{e(badge)}</span></p>
{gallery}
<p class="listing-facts">{facts}</p>
<div class="body"><p>{e(item["description"][lang])}</p></div>
{listing_calc_links(lang, item)}
{listing_form(lang, item, path)}
{lead_card(lang)}
<p><a href="{href(loc(lang, "/contact/"))}">{e(u["contact"])}</a></p>
</article></main>'''
    # The listing text is already on the Real Estate page, so the detail page is a thin copy
    # with a form: noindex, and the Real Estate page stays indexable.
    return page_shell(lang, f'{item["title"][lang]} | {SITE}', item["description"][lang], path, alt, body, robots="noindex,follow")

def sitemap():
    paths = ["/"]
    for slug in ("about", "contact", "privacy", "cookies", "terms", "affiliate-disclosure", "editorial-policy", "property-consultation", "consultation", "services", "buying-checklist", "calculators", "guides", "faq", "embed"):
        paths.append(f"/{slug}/")
    for slug in CALC_ORDER:
        paths.append(f"/calculators/{slug}/")
    for amount in SALARY_AMOUNTS:
        paths.append(f"/calculators/net-salary/{amount}/")
    for slug in GUIDE_ORDER_VISIBLE:
        paths.append(f"/guides/{slug}/")
    urls = [loc(lang, p) for lang in LANGS for p in paths]
    for lang in LANGS:
        urls.append(loc(lang, "/real-estate/"))
        for item in published_listings():
            urls.append(loc(lang, f"/real-estate/{item['id']}/"))
        urls.append(loc(lang, "/links/"))
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">',
    ]
    store = lastmod_store()
    for u in urls:
        # Atom and any other XML feed stay on the site, but they are not pages.
        if u.endswith(".xml"):
            continue
        bare = bare_path(u)
        # A language version that falls back to the Russian text is noindex: keep it
        # out of the sitemap and out of the hreflang set (GSC flags it as a warning).
        if noindexed_version(u):
            continue
        alternates = "".join(
            f'<xhtml:link rel="alternate" hreflang="{lang}" href="{e(absu(loc(lang, bare)))}"/>'
            for lang in LANGS if not noindexed_version(loc(lang, bare))
        )
        alternates += f'<xhtml:link rel="alternate" hreflang="x-default" href="{e(absu(loc("en", bare)))}"/>'
        # loc and lastmod stay adjacent: the SEO test matches that string.
        lines.append(f"<url><loc>{e(absu(u))}</loc><lastmod>{sitemap_lastmod(store, u)}</lastmod>{alternates}</url>")
    lines.append("</urlset>")
    store.save()
    return "\n".join(lines) + "\n"

def atom_feed(lang):
    """One Atom feed of the guides that have their own text in this language."""
    u = UI[lang]
    path = loc(lang, "/feed.xml")
    updated = page_lastmod(path)
    entries = []
    for slug in GUIDE_ORDER_VISIBLE:
        if lang in GUIDES[slug]["missing"]:
            continue
        meta = GUIDES[slug]["text"][lang]
        gpath = loc(lang, f"/guides/{slug}/")
        when = page_lastmod(gpath)
        entries.append(
            "<entry>"
            f"<title>{e(meta['title'])}</title>"
            f'<link href="{e(absu(gpath))}"/>'
            f"<id>{e(absu(gpath))}</id>"
            f"<updated>{when}T00:00:00Z</updated>"
            f"<summary>{e(meta['description'])}</summary>"
            "</entry>"
        )
    body = "\n".join(entries)
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<feed xmlns="http://www.w3.org/2005/Atom">\n'
        f"<title>{e(u['feed'])}</title>\n"
        f'<link href="{e(absu(path))}" rel="self"/>\n'
        f'<link href="{e(absu(loc(lang, "/guides/")))}"/>\n'
        f"<updated>{updated}T00:00:00Z</updated>\n"
        f"<id>{e(absu(path))}</id>\n"
        f"<author><name>{e(SITE)}</name></author>\n"
        f"{body}\n"
        "</feed>\n"
    )

# ---- Net pay by gross amount: one page per amount and language (2026 rules, same maths as calc.js) ----
SALARY_AMOUNTS = (1500, 2000, 2500, 3000, 3500, 4000, 5000)
SALARY_COMPARE = (1500, 2000, 2500, 3000, 3500, 4000, 5000, 6000)
# first published: 2 000, 2 500, 3 000, 4 000 on 5 Dec 2026; 1 500, 3 500, 5 000 on 6 Dec 2026
SALARY_PUBLISHED = {1500: "2026-12-06", 3500: "2026-12-06", 5000: "2026-12-06"}

def salary_calc(monthly, pays=12):
    gross = monthly * pays
    si = min(gross, 68904) * 0.088
    gesy = min(gross, 180000) * 0.0265
    ded = min(si + gesy, gross / 5)
    taxable = max(0, gross - ded)
    left, tax = taxable, 0.0
    for size, rate in ((22000, 0), (10000, 0.20), (10000, 0.25), (30000, 0.30)):
        take = min(left, size)
        tax += take * rate
        left -= take
    tax += max(left, 0) * 0.35
    net = gross - si - gesy - tax
    employer = gross + min(gross, 68904) * (0.088 + 0.012 + 0.005) + min(gross, 180000) * 0.029 + gross * 0.02
    marginal = 0 if taxable <= 22000 else 20 if taxable <= 32000 else 25 if taxable <= 42000 else 30 if taxable <= 72000 else 35
    return {"gross": gross, "si": si, "gesy": gesy, "ded": ded, "taxable": taxable, "tax": tax, "net": net,
            "net_m": net / pays, "net_12": net / 12, "share": (gross - net) / gross * 100, "employer": employer, "marginal": marginal}

def _eur(lang, v, decimals=0):
    s = f"{v:,.{decimals}f}"
    if lang == "en":
        return "€" + s
    if lang == "ru":
        return s.replace(",", "\u00a0").replace(".", ",") + "\u00a0€"
    return "€" + s.replace(",", "X").replace(".", ",").replace("X", ".")

def _pct(lang, v, decimals=1):
    s = f"{v:.{decimals}f}"
    return (s if lang == "en" else s.replace(".", ",")) + "%"

SALARY_T = {
 "en": {
  "name": "Net pay on €{g} gross a month in Cyprus (2026)",
  "title": "€{g} gross salary in Cyprus: net pay 2026, 12 or 13 salaries",
  "desc": "What €{g} gross a month leaves in Cyprus in 2026: Social Insurance, GeSY, income tax, net pay for 12 and 13 salaries and the employer's cost.",
  "kw": "€{g} gross to net Cyprus, {g} euro salary after tax Cyprus, net salary Cyprus 2026, Cyprus take-home pay {g}, Cyprus income tax 2026, salary calculator Cyprus",
  "answer_h": "In 30 seconds",
  "answer": "A gross salary of €{g} a month paid over 12 salaries leaves about {net_m} net a month in Cyprus in 2026 ({net_y} a year). Deductions are Social Insurance {si}, GeSY {gesy} and income tax {tax} a year, together {share} of gross. {taxline}",
  "tax0": "Income tax is nil because taxable income of {taxable} is below the €22,000 zero band.",
  "taxN": "The marginal rate on the last euros is {marg}%, because taxable income of {taxable} falls in that band.",
  "t12": "12 salaries a year", "t13": "13 salaries a year (13th salary)",
  "rows": ["Gross pay a year", "Social Insurance 8.8%", "GeSY 2.65%", "Contributions deducted from taxable income", "Taxable income", "Income tax", "Net pay a year", "Net pay a month (12 months)", "Net pay per salary", "Deductions as share of gross"],
  "how_h": "How the figure is built",
  "how": ["Gross pay a year is €{g} times the number of salaries.", "Social Insurance is 8.8% of pay up to €68,904 a year in 2026 and up to €73,008 a year in 2027, and GeSY is 2.65% of pay up to €180,000.", "Both contributions are deducted from taxable income, together up to one fifth of that income.", "Tax is 0% to €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000 and 35% above (Law 244(I)/2025, from tax year 2026).", "Net pay is gross pay minus Social Insurance, GeSY and income tax."],
  "emp_h": "What the employer pays on top",
  "emp": "On €{g} a month the employer's yearly cost is about {employer} for 12 salaries. It adds Social Insurance 8.8%, GeSY 2.9%, the Social Cohesion Fund 2%, the Redundancy Fund 1.2% and the Human Resource Development levy 0.5%. The holiday fund is not included.",
  "not_h": "What is not included",
  "not": ["Family deductions introduced in 2026 for children, rent and mortgage interest depend on household income and are not calculated.", "The employer's holiday fund, a provident fund and life insurance premiums are not counted.", "The 50% exemption under Article 8(23A) is not applied. It needs employment income above €55,000.", "The calculation on this page uses the 2026 figures. The Social Insurance ceiling is €68,904 a year in 2026 and €73,008 a year in 2027 (€6,084 a month from 1 January 2027). The salaries on this page are below both ceilings, so the 2027 result is the same. For a salary above the ceiling, choose the year in the net salary calculator."],
  "cmp_h": "Net pay on nearby salaries",
  "cmp_cols": ["Gross a month", "Net a month", "Income tax a year", "Deductions"],
  "cmp_cap": "Net pay on 12 salaries, 2026 rules, rounded to the euro",
  "faq_q": ["How much is €{g} gross after tax in Cyprus?", "Is €{g} a month a good salary in Cyprus?", "How much does a 13th salary change the result?", "Does the same calculation apply in 2027?"],
  "faq_a": ["With 12 salaries the net pay is about {net_m} a month. With 13 salaries it is about {net13_m} per salary and {net13_12} on a 12-month average.", "That depends on rent and family size, which this page does not know. It shows the take-home pay so you can compare it with your own costs. The site's cost-of-living guides cover typical expenses.", "The extra salary is taxed on the same bands, so the tax grows faster than gross. Net pay a year rises from {net_y} to {net13_y}, which is {diff} more.", "The tax bands apply from tax year 2026 onwards unless the law is amended. The Social Insurance ceiling is €5,742 a month, €68,904 a year in 2026, and €6,084 a month, €73,008 a year in 2027."],
  "calc_h": "Try your own figure", "calc_a": "Open the net salary calculator with €{g} filled in",
  "by_amount": "Net pay by gross amount",
 },
 "ru": {
  "name": "Зарплата €{g} брутто на Кипре: сколько на руки (2026)",
  "title": "€{g} брутто на Кипре: зарплата на руки в 2026, 12 или 13 окладов",
  "desc": "Сколько остаётся от €{g} брутто в месяц на Кипре в 2026 году: соцстрахование, ГЕСИ, подоходный налог, чистая зарплата за 12 и 13 окладов и расходы работодателя.",
  "kw": "€{g} брутто на руки Кипр, зарплата {g} евро на Кипре после налогов, чистая зарплата Кипр 2026, {g} евро на руки Кипр, подоходный налог Кипр 2026, калькулятор зарплаты Кипр",
  "answer_h": "Коротко",
  "answer": "При зарплате €{g} брутто в месяц и 12 окладах на руки на Кипре в 2026 году остаётся около {net_m} в месяц ({net_y} в год). Удержания: соцстрахование {si}, ГЕСИ {gesy} и подоходный налог {tax} в год, всего {share} от брутто. {taxline}",
  "tax0": "Подоходный налог равен нулю: налогооблагаемый доход {taxable} не превышает нулевую ступень €22 000.",
  "taxN": "Предельная ставка на последние евро — {marg}%, потому что налогооблагаемый доход {taxable} попадает в эту ступень.",
  "t12": "12 окладов в год", "t13": "13 окладов в год (13-я зарплата)",
  "rows": ["Брутто в год", "Соцстрахование 8,8%", "ГЕСИ 2,65%", "Взносы, вычитаемые из налогооблагаемой базы", "Налогооблагаемый доход", "Подоходный налог", "На руки в год", "На руки в месяц (12 месяцев)", "На руки за один оклад", "Удержания, доля от брутто"],
  "how_h": "Как получается сумма",
  "how": ["Брутто в год — это €{g} умножить на число окладов.", "Соцстрахование — 8,8% с дохода до €68 904 в год в 2026 году и до €73 008 в год в 2027 году, ГЕСИ — 2,65% с дохода до €180 000.", "Оба взноса вычитаются из налогооблагаемой базы, вместе не больше одной пятой этой базы.", "Налог: 0% до €22 000, 20% до €32 000, 25% до €42 000, 30% до €72 000 и 35% сверх (закон 244(I)/2025, с 2026 налогового года).", "На руки — это брутто минус соцстрахование, ГЕСИ и подоходный налог."],
  "emp_h": "Сколько платит работодатель сверху",
  "emp": "При €{g} в месяц годовые расходы работодателя — около {employer} за 12 окладов. Сверху идут соцстрахование 8,8%, ГЕСИ 2,9%, Фонд социальной сплочённости 2%, Фонд сокращений 1,2% и сбор на развитие кадров 0,5%. Фонд отпусков не учтён.",
  "not_h": "Что не учтено",
  "not": ["Семейные вычеты, введённые в 2026 году на детей, аренду и проценты по ипотеке, зависят от дохода семьи и здесь не считаются.", "Фонд отпусков работодателя, провидент-фонд и страховки жизни не учтены.", "Освобождение 50% по статье 8(23A) не применено. Для него нужен доход от работы свыше €55 000.", "Расчёт на этой странице по данным 2026 года. Потолок соцстрахования — €68 904 в год в 2026 году и €73 008 в год в 2027 году (€6 084 в месяц с 1 января 2027 года). Зарплаты на этой странице ниже обоих потолков, поэтому результат 2027 года тот же. Для зарплаты выше потолка выберите год в калькуляторе чистой зарплаты."],
  "cmp_h": "Зарплата на руки при близких суммах",
  "cmp_cols": ["Брутто в месяц", "На руки в месяц", "Подоходный налог в год", "Удержания"],
  "cmp_cap": "На руки при 12 окладах, правила 2026 года, округлено до евро",
  "faq_q": ["Сколько будет €{g} брутто после налогов на Кипре?", "Хорошая ли зарплата €{g} в месяц на Кипре?", "Насколько меняет результат 13-я зарплата?", "Действует ли тот же расчёт в 2027 году?"],
  "faq_a": ["При 12 окладах на руки выходит около {net_m} в месяц. При 13 окладах — около {net13_m} за оклад и {net13_12} в среднем за 12 месяцев.", "Это зависит от аренды и состава семьи, которых эта страница не знает. Здесь показано, сколько приходит на руки, чтобы сравнить с вашими расходами.", "Дополнительный оклад облагается по тем же ступеням, поэтому налог растёт быстрее брутто. Доход на руки за год вырастает с {net_y} до {net13_y}, то есть на {diff}.", "Ступени налога действуют с 2026 налогового года и далее, если закон не изменят. Потолок соцстрахования — €5 742 в месяц, €68 904 в год в 2026 году и €6 084 в месяц, €73 008 в год в 2027 году."],
  "calc_h": "Посчитайте свою сумму", "calc_a": "Открыть калькулятор чистой зарплаты с суммой €{g}",
  "by_amount": "Зарплата на руки по суммам",
 },
 "el": {
  "name": "Μικτός μισθός €{g} στην Κύπρο: καθαρά (2026)",
  "title": "Μικτός μισθός €{g} στην Κύπρο: καθαρός μισθός 2026, 12 ή 13 μισθοί",
  "desc": "Τι μένει από €{g} μικτά τον μήνα στην Κύπρο το 2026: Κοινωνικές Ασφαλίσεις, ΓεΣΥ, φόρος εισοδήματος, καθαρά για 12 και 13 μισθούς και κόστος εργοδότη.",
  "kw": "€{g} μικτά καθαρά Κύπρος, μισθός {g} ευρώ μετά φόρων Κύπρος, καθαρός μισθός Κύπρος 2026, φόρος εισοδήματος Κύπρος 2026, υπολογισμός καθαρού μισθού Κύπρος",
  "answer_h": "Σε 30 δευτερόλεπτα",
  "answer": "Με μικτό μισθό €{g} τον μήνα και 12 μισθούς, τα καθαρά στην Κύπρο το 2026 είναι περίπου {net_m} τον μήνα ({net_y} τον χρόνο). Οι κρατήσεις είναι Κοινωνικές Ασφαλίσεις {si}, ΓεΣΥ {gesy} και φόρος εισοδήματος {tax} τον χρόνο, συνολικά {share} των μικτών. {taxline}",
  "tax0": "Ο φόρος εισοδήματος είναι μηδέν, γιατί το φορολογητέο εισόδημα {taxable} είναι κάτω από το αφορολόγητο όριο των €22.000.",
  "taxN": "Ο οριακός συντελεστής στα τελευταία ευρώ είναι {marg}%, γιατί το φορολογητέο εισόδημα {taxable} ανήκει σε αυτή την κλίμακα.",
  "t12": "12 μισθοί τον χρόνο", "t13": "13 μισθοί τον χρόνο (13ος μισθός)",
  "rows": ["Μικτά τον χρόνο", "Κοινωνικές Ασφαλίσεις 8,8%", "ΓεΣΥ 2,65%", "Εισφορές που αφαιρούνται από το φορολογητέο", "Φορολογητέο εισόδημα", "Φόρος εισοδήματος", "Καθαρά τον χρόνο", "Καθαρά τον μήνα (12 μήνες)", "Καθαρά ανά μισθό", "Κρατήσεις ως ποσοστό των μικτών"],
  "how_h": "Πώς προκύπτει το ποσό",
  "how": ["Τα μικτά τον χρόνο είναι €{g} επί τον αριθμό των μισθών.", "Οι Κοινωνικές Ασφαλίσεις είναι 8,8% έως €68.904 τον χρόνο το 2026 και έως €73.008 τον χρόνο το 2027, και το ΓεΣΥ 2,65% έως €180.000.", "Και οι δύο εισφορές αφαιρούνται από το φορολογητέο, μαζί έως το ένα πέμπτο του εισοδήματος.", "Ο φόρος είναι 0% έως €22.000, 20% έως €32.000, 25% έως €42.000, 30% έως €72.000 και 35% πάνω (Νόμος 244(I)/2025, από το φορολογικό έτος 2026).", "Τα καθαρά είναι τα μικτά μείον Κοινωνικές Ασφαλίσεις, ΓεΣΥ και φόρο εισοδήματος."],
  "emp_h": "Τι πληρώνει επιπλέον ο εργοδότης",
  "emp": "Με €{g} τον μήνα, το ετήσιο κόστος του εργοδότη είναι περίπου {employer} για 12 μισθούς. Προστίθενται Κοινωνικές Ασφαλίσεις 8,8%, ΓεΣΥ 2,9%, Ταμείο Κοινωνικής Συνοχής 2%, Ταμείο Πλεονάζοντος Προσωπικού 1,2% και εισφορά Ανάπτυξης Ανθρώπινου Δυναμικού 0,5%. Το Ταμείο Αδειών δεν περιλαμβάνεται.",
  "not_h": "Τι δεν περιλαμβάνεται",
  "not": ["Οι οικογενειακές εκπτώσεις του 2026 για παιδιά, ενοίκιο και τόκους στεγαστικού εξαρτώνται από το εισόδημα του νοικοκυριού και δεν υπολογίζονται.", "Το Ταμείο Αδειών του εργοδότη, το ταμείο προνοίας και τα ασφάλιστρα ζωής δεν υπολογίζονται.", "Η απαλλαγή 50% του άρθρου 8(23A) δεν εφαρμόζεται. Απαιτεί εισόδημα από εργασία πάνω από €55.000.", "Ο υπολογισμός σε αυτή τη σελίδα χρησιμοποιεί τα ποσά του 2026. Το όριο των Κοινωνικών Ασφαλίσεων είναι €68.904 τον χρόνο το 2026 και €73.008 τον χρόνο το 2027 (€6.084 τον μήνα από την 1η Ιανουαρίου 2027). Οι μισθοί αυτής της σελίδας είναι κάτω από τα δύο όρια, άρα το αποτέλεσμα του 2027 είναι το ίδιο. Για μισθό πάνω από το όριο, διαλέξτε το έτος στον υπολογιστή καθαρού μισθού."],
  "cmp_h": "Καθαρά σε κοντινούς μισθούς",
  "cmp_cols": ["Μικτά τον μήνα", "Καθαρά τον μήνα", "Φόρος εισοδήματος τον χρόνο", "Κρατήσεις"],
  "cmp_cap": "Καθαρά με 12 μισθούς, κανόνες 2026, στρογγυλοποιημένα στο ευρώ",
  "faq_q": ["Πόσο είναι τα €{g} μικτά μετά τους φόρους στην Κύπρο;", "Είναι καλός μισθός τα €{g} τον μήνα στην Κύπρο;", "Πόσο αλλάζει το αποτέλεσμα με 13ο μισθό;", "Ισχύει ο ίδιος υπολογισμός και το 2027;"],
  "faq_a": ["Με 12 μισθούς τα καθαρά είναι περίπου {net_m} τον μήνα. Με 13 μισθούς είναι περίπου {net13_m} ανά μισθό και {net13_12} κατά μέσο όρο σε 12 μήνες.", "Εξαρτάται από το ενοίκιο και το μέγεθος της οικογένειας, που αυτή η σελίδα δεν γνωρίζει. Δείχνει τα καθαρά ώστε να τα συγκρίνετε με τα δικά σας έξοδα.", "Ο επιπλέον μισθός φορολογείται στις ίδιες κλίμακες, άρα ο φόρος αυξάνεται πιο γρήγορα από τα μικτά. Τα καθαρά τον χρόνο ανεβαίνουν από {net_y} σε {net13_y}, δηλαδή κατά {diff}.", "Οι φορολογικές κλίμακες ισχύουν από το φορολογικό έτος 2026 και μετά, εκτός αν αλλάξει ο νόμος. Το όριο των Κοινωνικών Ασφαλίσεων είναι €5.742 τον μήνα, €68.904 τον χρόνο το 2026 και €6.084 τον μήνα, €73.008 τον χρόνο το 2027."],
  "calc_h": "Δοκιμάστε το δικό σας ποσό", "calc_a": "Άνοιγμα του υπολογιστή καθαρού μισθού με €{g}",
  "by_amount": "Καθαρά ανά μικτό ποσό",
 },
}

def salary_amount_page(lang, g):
    T = SALARY_T[lang]
    c12, c13 = salary_calc(g, 12), salary_calc(g, 13)
    f = lambda v: _eur(lang, v)
    ctx = {"g": f"{g:,}".replace(",", " " if lang == "ru" else ("." if lang == "el" else ",")),
           "net_m": f(c12["net_12"]), "net_y": f(c12["net"]), "si": f(c12["si"]), "gesy": f(c12["gesy"]), "tax": f(c12["tax"]),
           "share": _pct(lang, c12["share"]), "taxable": f(c12["taxable"]), "marg": c12["marginal"],
           "employer": f(c12["employer"]), "net13_m": f(c13["net_m"]), "net13_12": f(c13["net_12"]),
           "net13_y": f(c13["net"]), "diff": f(c13["net"] - c12["net"])}
    ctx["taxline"] = T["tax0" if c12["tax"] == 0 else "taxN"].format(**ctx)
    path = loc(lang, f"/calculators/net-salary/{g}/")
    def alt(l, g=g):
        return loc(l, f"/calculators/net-salary/{g}/")
    title, desc, name = T["title"].format(**ctx), T["desc"].format(**ctx), T["name"].format(**ctx)
    def col(c):
        vals = [c["gross"], c["si"], c["gesy"], c["ded"], c["taxable"], c["tax"], c["net"], c["net_12"], c["net_m"]]
        return [f(v) for v in vals] + [_pct(lang, c["share"])]
    a, b = col(c12), col(c13)
    rows = "".join(f'<tr><th scope="row">{e(T["rows"][i])}</th><td>{e(a[i])}</td><td>{e(b[i])}</td></tr>' for i in range(len(a)))
    table = (f'<div class="tablewrap"><table class="compare"><caption>{e(name)}</caption><thead><tr><th scope="col"></th>'
             f'<th scope="col">{e(T["t12"])}</th><th scope="col">{e(T["t13"])}</th></tr></thead><tbody>{rows}</tbody></table></div>')
    cmp_rows = ""
    for m in SALARY_COMPARE:
        c = salary_calc(m, 12)
        label = f(m)
        if m in SALARY_AMOUNTS and m != g:
            label = f'<a href="{href(loc(lang, f"/calculators/net-salary/{m}/"))}">{e(label)}</a>'
        elif m == g:
            label = f"<strong>{e(label)}</strong>"
        else:
            label = e(label)
        cmp_rows += f'<tr><th scope="row">{label}</th><td>{e(f(c["net_12"]))}</td><td>{e(f(c["tax"]))}</td><td>{e(_pct(lang, c["share"]))}</td></tr>'
    cmp_head = "".join(f'<th scope="col">{e(x)}</th>' for x in T["cmp_cols"])
    cmp_table = (f'<div class="tablewrap"><table class="compare"><caption>{e(T["cmp_cap"])}</caption><thead><tr>{cmp_head}</tr></thead>'
                 f'<tbody>{cmp_rows}</tbody></table></div>')
    faqs = [(T["faq_q"][i].format(**ctx), T["faq_a"][i].format(**ctx)) for i in range(4)]
    faq_html = f'<section class="faq"><h2>{e(seo_blocks.HEADINGS[lang]["questions"])}</h2>' + "".join(
        f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs) + "</section>"
    calc_path = loc(lang, "/calculators/net-salary/")
    guides = [("tax-residency", "/guides/tax-residency/"), ("taxes-overview", "/guides/taxes-overview/"), ("non-dom", "/guides/non-dom/")]
    glinks = _link_list(lang, [(load_md(lang, s)[0]["title"], p) for s, p in guides if s in GUIDES])
    others = _link_list(lang, [(_eur(lang, m), f"/calculators/net-salary/{m}/") for m in SALARY_AMOUNTS if m != g])
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "inLanguage": lang,
           "keywords": T["kw"].format(**ctx), "datePublished": SALARY_PUBLISHED.get(g, "2026-12-05"), "dateModified": SALARY_PUBLISHED.get(g, "2026-12-05"),
           "mainEntityOfPage": absu(path), "author": org(), "publisher": org(),
           "about": {"@type": "Thing", "name": name}},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
              {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}]
    body = f'''<main id="main" class="wrap page">{crumb_nav(lang, path, title)}
<h1>{e(name)}</h1><p class="lede">{e(desc)}</p>
<aside class="answer"><h2>{e(T["answer_h"])}</h2><p>{e(T["answer"].format(**ctx))}</p></aside>
<p class="banner">{e(DISCLAIMER[lang])}</p>{ad("calc-top")}
<section class="body">{table}
<h2>{e(T["how_h"])}</h2><ol>{"".join(f"<li>{e(x.format(**ctx))}</li>" for x in T["how"])}</ol>
<h2>{e(T["emp_h"])}</h2><p>{e(T["emp"].format(**ctx))}</p>
<h2>{e(T["cmp_h"])}</h2>{cmp_table}
<h2>{e(T["not_h"])}</h2><ul>{"".join(f"<li>{e(x)}</li>" for x in T["not"])}</ul>
<h2>{e(T["calc_h"])}</h2><p><a href="{href(calc_path)}?gross={g}">{e(T["calc_a"].format(**ctx))}</a></p></section>
{lead_card(lang)}
<section class="related"><h2>{e(T["by_amount"])}</h2><ul>{others}</ul><h2>{e(seo_blocks.HEADINGS[lang]["related_g"])}</h2><ul>{glinks}</ul></section>
{related_pages_html(lang, "calc", "net-salary")}
{faq_html}{ad("calc-bottom")}{telegram_card(lang)}</main>'''
    return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body, ld, keywords=T["kw"].format(**ctx),
                      robots="index,follow,max-image-preview:large" if INDEX_SALARY_AMOUNT_PAGES else "noindex,follow")

def faq_link(lang, kind, ref):
    """(label, path) for a FAQ answer's link, or None when the target is not published in this language."""
    u = UI[lang]
    if kind == "calc":
        return CALCS[ref][lang][0], f"/calculators/{ref}/"
    if kind == "guide":
        if lang in GUIDES[ref]["missing"]:
            return None
        return load_md(lang, ref)[0]["title"], f"/guides/{ref}/"
    labels = {"/calculators/": u["calcs"], "/privacy/": u["privacy"], "/embed/": EMBED[lang]["footer"]}
    return labels[ref], ref

def faq_page(lang):
    """One page of real questions. Each answer links to the calculator or guide that holds the source."""
    title, desc, short = faq_data.PAGE[lang]
    path = loc(lang, "/faq/")
    def alt(l):
        return loc(l, "/faq/")
    topics = faq_data.TOPICS
    flat, sections, toc = [], [], []
    n = 0
    for tid, tnames in topics:
        items_html = []
        for item_topic, links, texts in faq_data.ITEMS:
            if item_topic != tid:
                continue
            n += 1
            q, a = texts[lang]
            flat.append((q, a))
            pairs = [x for x in (faq_link(lang, k, r) for k, r in links) if x]
            more = ""
            if pairs:
                anchors = " · ".join(f'<a href="{href(loc(lang, p))}">{e(t)}</a>' for t, p in pairs)
                more = f'<p class="faq-more">{e(faq_data.LINK_LEAD[lang])} {anchors}</p>'
            items_html.append(f'<div class="faq-item" id="q{n}"><h3>{e(q)}</h3><p>{e(a)}</p>{more}</div>')
        sections.append(f'<section class="body faq-topic" id="{tid}"><h2>{e(tnames[lang])}</h2>{"".join(items_html)}</section>')
        toc.append(f'<li><a href="#{tid}">{e(tnames[lang])}</a></li>')
    sources = "".join(f'<li><a href="{e(url)}" rel="noopener">{e(name)}</a></li>' for name, url in faq_data.SOURCES)
    # Related: the calculators and guides the answers point at, in the order they first appear.
    seen, picked = set(), []
    catalog = {(x["kind"], x["slug"]): x for x in related_catalog()}
    for _t, links, _x in faq_data.ITEMS:
        for kind, ref in links:
            key = ("calc" if kind == "calc" else "guide", ref)
            if kind in ("calc", "guide") and key in catalog and key not in seen and lang not in catalog[key]["missing"]:
                seen.add(key)
                picked.append(catalog[key])
    picked = picked[:8]
    ld = [{"@context": "https://schema.org", "@type": "FAQPage", "name": title, "description": desc, "inLanguage": lang,
           "url": absu(path), "dateModified": page_lastmod(path), "publisher": org(),
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in flat]}]
    rel_ld = related_pages_ld(lang, picked)
    if rel_ld:
        ld.append(rel_ld)
    body = f"""<main id="main" class="wrap page">{crumb_nav(lang, path, title)}
<h1>{e(title)}</h1><p class="lede">{e(desc)}</p>
<nav class="faq-toc" aria-label="{e(short)}"><ul>{"".join(toc)}</ul></nav>
<p class="banner">{e(DISCLAIMER[lang])}</p>
{"".join(sections)}
<section class="body faq-sources"><h2>{e(faq_data.SOURCES_H[lang])}</h2><ul>{sources}</ul></section>
{related_pages_block(lang, picked)}{telegram_card(lang)}</main>"""
    return page_shell(lang, f"{title} | {SITE}", desc, path, alt, body, ld, keywords=faq_data.KEYWORDS[lang])

def main():
    # Headlines are fetched once. A timeout or any other failure leaves the
    # static CyNews24 link in place and does not stop the build.
    refresh_cynews()
    for slug, guide in GUIDES.items():
        src = _clean((guide.get("image") or {}).get("src"))
        if src and not os.path.isfile(os.path.join(HERE, "static", "guides", src)):
            raise SystemExit(f"missing guide image for {slug}: {src}")
    # admin/ is the CMS and is not generated. A rebuild must not delete it.
    keep = {"source", ".git", "admin", "data", "docs", "images"}
    for name in os.listdir(OUT):
        if name in keep or name.startswith("."):
            continue
        path = os.path.join(OUT, name)
        if name == "README.md":
            continue
        if os.path.isdir(path):
            shutil.rmtree(path)
        elif name not in ("README.md",):
            if name.endswith((".html", ".xml", ".txt", ".css", ".js")) or name == "CNAME":
                os.remove(path)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    shutil.copy(os.path.join(HERE, "static", "calc.js"), os.path.join(OUT, "assets", "calc.js"))
    js_dir = os.path.join(OUT, "assets", "js")
    os.makedirs(js_dir, exist_ok=True)
    shutil.copy(AFFILIATES_PATH, os.path.join(js_dir, "affiliates.js"))
    icons_dir = os.path.join(HERE, "static", "icons")
    for fn in os.listdir(icons_dir):
        shutil.copy(os.path.join(icons_dir, fn), os.path.join(OUT, fn))
    og_src = os.path.join(HERE, "static", "og.png")
    if not os.path.isfile(og_src):
        raise SystemExit(f"missing {og_src}")
    shutil.copy(og_src, os.path.join(OUT, "assets", "og.png"))
    guide_img = os.path.join(HERE, "static", "guides")
    if os.path.isdir(guide_img):
        dest = os.path.join(OUT, "assets", "guides")
        os.makedirs(dest, exist_ok=True)
        for name in os.listdir(guide_img):
            if name.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                shutil.copy(os.path.join(guide_img, name), os.path.join(dest, name))
    write_guide_cards()
    w("/assets/style.css", css())
    words = []
    for lang in LANGS:
        w(loc(lang, "/") + "index.html", home(lang))
        w(loc(lang, "/calculators/") + "index.html", listing(lang, "calculators"))
        w(loc(lang, "/guides/") + "index.html", listing(lang, "guides"))
        for slug in CALC_ORDER:
            w(loc(lang, f"/calculators/{slug}/") + "index.html", calc_page(lang, slug))
        for amount in SALARY_AMOUNTS:
            w(loc(lang, f"/calculators/net-salary/{amount}/") + "index.html", salary_amount_page(lang, amount))
        w(loc(lang, "/embed/") + "index.html", embed_landing(lang))
        w(loc(lang, "/faq/") + "index.html", faq_page(lang))
        for slug in CALC_ORDER:
            w(loc(lang, f"/embed/{slug}/") + "index.html", embed_page(lang, slug))
        for slug in GUIDE_ORDER:
            w(loc(lang, f"/guides/{slug}/") + "index.html", guide_page(lang, slug, words))
        for slug in PAGE_ORDER:
            w(loc(lang, f"/{slug}/") + "index.html", static_page(lang, slug))
        w(loc(lang, "/contact/") + "index.html", contact(lang))
        w(loc(lang, "/contact/thanks/") + "index.html", thanks(lang))
        w(loc(lang, "/property-consultation/") + "index.html", consultation_page(lang))
        w(loc(lang, "/property-consultation/thanks/") + "index.html", consultation_thanks(lang))
        w(loc(lang, "/consultation/") + "index.html", work_consultation_page(lang))
        w(loc(lang, "/consultation/thanks/") + "index.html", work_consultation_thanks(lang))
        w(loc(lang, "/services/") + "index.html", services_page(lang))
        w(loc(lang, "/buying-checklist/") + "index.html", checklist_gate_page(lang))
        w(loc(lang, "/buying-checklist/2026/") + "index.html", checklist_page(lang))
        w(loc(lang, "/real-estate/") + "index.html", real_estate_page(lang))
        w(loc(lang, "/real-estate/thanks/") + "index.html", listing_thanks(lang))
        for item in published_listings():
            w(loc(lang, f"/real-estate/{item['id']}/") + "index.html", listing_detail(lang, item))
        w(loc(lang, "/links/") + "index.html", links_page(lang))
        w(loc(lang, "/feed.xml"), atom_feed(lang))
    w("/sitemap.xml", sitemap())
    w("/_headers", embed_headers())
    w(f"/{INDEXNOW_KEY}.txt", INDEXNOW_KEY + "\n")
    w("/robots.txt", (
        "User-agent: Mediapartners-Google\n"
        "Allow: /\n"
        "\n"
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /feed.xml\n"
        "Disallow: /ru/feed.xml\n"
        "Disallow: /el/feed.xml\n"
        "Disallow: /embed/\n"
        "Disallow: /ru/embed/\n"
        "Disallow: /el/embed/\n"
        # 17 Dec 2026: removed "Disallow: /*?" so Google can read canonicals on utm URLs
        "\n"
        f"Sitemap: {BASE}/sitemap.xml\n"
    ))
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    # GitHub Pages custom domain. Rewritten on every build so a rebuild cannot drop it.
    w("/CNAME", "mycytax.com\n")
    # Google Search Console verification. Rewritten on every build so a rebuild cannot drop it.
    w("/google62249645dc64d12b.html", "google-site-verification: google62249645dc64d12b.html\n")
    w("/ads.txt", ADS_TXT)
    short = [x for x in words if x[2] < 800]
    print("built", BASE)
    print("untranslated", {
        "guides": {l: [s for s in GUIDE_ORDER if l in GUIDES[s]["missing"]] for l in ("en", "el")},
        "pages": {l: [s for s in PAGE_ORDER if l in PAGES[s]["missing"]] for l in ("en", "el")},
    })
    for lang, slug, n in words:
        flag = " SHORT" if n < 800 or n > 1600 else ""
        print(f"  {lang} {slug} {n}{flag}")
    if short:
        # A short new guide must still publish. The old generator stopped the build;
        # that would leave the owner's CMS save on main without updating the site.
        print("warning: guides under 800 words:", ", ".join(f"{a}/{b}={c}" for a, b, c in short))

if __name__ == "__main__":
    main()
