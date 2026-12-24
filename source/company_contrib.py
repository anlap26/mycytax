# -*- coding: utf-8 -*-
"""2026 company versus self-employed figures, including Social Insurance and GESY.

Rates and weekly amounts are the official 2026 figures cited on the calculator page.
Income tax on the self-employed profit is charged after deducting Social Insurance
and GESY, capped together at one fifth of the profit (Income Tax Law art. 14;
Tax Department TD59_2026 and the 2025 individual-return guide). The HRDA levy is
not deducted, because the official pages checked do not say it is deductible.
"""
from decimal import Decimal, ROUND_HALF_UP

WEEKS = 52
SI_RATE = Decimal("0.166")
HRDA_RATE = Decimal("0.005")
GESY_SE = Decimal("0.04")
GESY_DIV = Decimal("0.0265")
WEEKLY_CAP = Decimal("1325")
GESY_CAP = Decimal("180000")
CIT = Decimal("0.15")
SDC_DOM = Decimal("0.05")

# Official SIS Table I, contribution year 5.1.2026–3.1.2027.
# Weekly minimum = basic €220.76 × coefficient, as printed on the 2026 table.
CATEGORIES = (
    ("1a", Decimal("485.67"), {
        "en": "1a. Medical doctors, pharmacists, health professionals, up to 10 years",
        "ru": "1a. Врачи, фармацевты, медработники, до 10 лет",
        "el": "1α. Ιατροί, φαρμακοποιοί, επαγγελματίες υγείας, έως 10 έτη",
    }),
    ("1b", Decimal("982.38"), {
        "en": "1b. The same health professions, more than 10 years",
        "ru": "1b. Те же медицинские профессии, больше 10 лет",
        "el": "1β. Τα ίδια επαγγέλματα υγείας, πάνω από 10 έτη",
    }),
    ("2a", Decimal("485.67"), {
        "en": "2a. Accountants, economists, lawyers and other professionals, up to 10 years",
        "ru": "2a. Бухгалтеры, экономисты, юристы и другие специалисты, до 10 лет",
        "el": "2α. Λογιστές, οικονομολόγοι, δικηγόροι και άλλοι επαγγελματίες, έως 10 έτη",
    }),
    ("2b", Decimal("982.38"), {
        "en": "2b. The same professions, more than 10 years",
        "ru": "2b. Те же профессии, больше 10 лет",
        "el": "2β. Τα ίδια επαγγέλματα, πάνω από 10 έτη",
    }),
    ("3", Decimal("982.38"), {
        "en": "3. Directors (entrepreneurs), estate agents, wholesalers",
        "ru": "3. Директора (предприниматели), агенты недвижимости, оптовики",
        "el": "3. Διευθυντές (επιχειρηματίες), κτηματομεσίτες, χονδρέμποροι",
    }),
    ("4a", Decimal("474.63"), {
        "en": "4a. Teaching professionals, up to 10 years",
        "ru": "4a. Преподаватели, до 10 лет",
        "el": "4α. Εκπαιδευτικοί, έως 10 έτη",
    }),
    ("4b", Decimal("949.27"), {
        "en": "4b. Teaching professionals, more than 10 years",
        "ru": "4b. Преподаватели, больше 10 лет",
        "el": "4β. Εκπαιδευτικοί, πάνω από 10 έτη",
    }),
    ("5", Decimal("596.05"), {
        "en": "5. Builders and construction trades",
        "ru": "5. Строители и строительные профессии",
        "el": "5. Κτίστες και οικοδομικά επαγγέλματα",
    }),
    ("6", Decimal("331.14"), {
        "en": "6. Farmers, livestock, fishermen and related",
        "ru": "6. Фермеры, животноводы, рыбаки и близкие занятия",
        "el": "6. Γεωργοί, κτηνοτρόφοι, αλιείς και συναφή",
    }),
    ("7", Decimal("474.63"), {
        "en": "7. Drivers, excavator operators and related",
        "ru": "7. Водители, экскаваторщики и близкие занятия",
        "el": "7. Οδηγοί, χειριστές εκσκαφέων και συναφή",
    }),
    ("8", Decimal("474.63"), {
        "en": "8. Technicians and machine operators outside construction",
        "ru": "8. Техники и операторы машин вне строительства",
        "el": "8. Τεχνικοί και χειριστές μηχανών εκτός οικοδομής",
    }),
    ("9", Decimal("474.63"), {
        "en": "9. Clerks, typists, cashiers, secretaries",
        "ru": "9. Клерки, машинистки, кассиры, секретари",
        "el": "9. Γραφείς, δακτυλογράφοι, ταμίες, γραμματείς",
    }),
    ("10", Decimal("474.63"), {
        "en": "10. Workers not classified elsewhere",
        "ru": "10. Рабочие, не отнесённые к другим категориям",
        "el": "10. Εργάτες που δεν κατατάσσονται αλλού",
    }),
    ("11", Decimal("452.56"), {
        "en": "11. Shop owners, hairdressers, beauticians",
        "ru": "11. Владельцы магазинов, парикмахеры, косметологи",
        "el": "11. Καταστηματάρχες, κομμωτές, αισθητικοί",
    }),
    ("12", Decimal("364.25"), {
        "en": "12. Butchers, bakers, pastry-cooks and related food trades",
        "ru": "12. Мясники, пекари, кондитеры и близкие пищевые профессии",
        "el": "12. Κρεοπώλες, αρτοποιοί, ζαχαροπλάστες και συναφή",
    }),
    ("13", Decimal("331.14"), {
        "en": "13. Street vendors, salespersons and the other trades listed in category 13",
        "ru": "13. Уличные торговцы, продавцы и другие занятия категории 13",
        "el": "13. Πλανόδιοι, πωλητές και τα λοιπά επαγγέλματα της κατηγορίας 13",
    }),
    ("14", Decimal("452.56"), {
        "en": "14. Cleaners, messengers, porters, cleaning-shop owners",
        "ru": "14. Уборщики, курьеры, носильщики, владельцы химчисток",
        "el": "14. Καθαριστές, αγγελιαφόροι, αχθοφόροι, ιδιοκτήτες καθαριστηρίων",
    }),
    ("15", Decimal("485.67"), {
        "en": "15. Draughtspersons, computer operators, agents, musicians and related",
        "ru": "15. Чертёжники, операторы компьютеров, агенты, музыканты и близкие занятия",
        "el": "15. Σχεδιαστές, χειριστές υπολογιστών, πράκτορες, μουσικοί και συναφή",
    }),
    ("16", Decimal("485.67"), {
        "en": "16. Persons not classified in any other occupational category",
        "ru": "16. Лица, не отнесённые ни к одной другой категории",
        "el": "16. Πρόσωπα που δεν κατατάσσονται σε άλλη επαγγελματική κατηγορία",
    }),
)

CAT_WEEKLY = {key: weekly for key, weekly, _labels in CATEGORIES}


def money(value):
    return Decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def income_tax(income):
    left = Decimal(income)
    if left <= 0:
        return Decimal("0.00")
    tax = Decimal("0")
    for width, rate in ((22000, "0"), (10000, "0.20"), (10000, "0.25"), (30000, "0.30")):
        take = min(left, Decimal(width))
        tax += take * Decimal(rate)
        left -= take
        if left <= 0:
            return money(tax)
    tax += left * Decimal("0.35")
    return money(tax)


def weekly_insurable(category, typed_weekly=None, accept_lower=False):
    minimum = CAT_WEEKLY[category]
    if typed_weekly is None or Decimal(typed_weekly) <= 0:
        weekly = minimum
    else:
        weekly = Decimal(typed_weekly)
        if weekly < minimum and not accept_lower:
            weekly = minimum
    if weekly > WEEKLY_CAP:
        weekly = WEEKLY_CAP
    return weekly


def compare(profit, category="16", domiciled=False, typed_weekly=None, accept_lower=False):
    profit = Decimal(str(profit))
    weekly = weekly_insurable(category, typed_weekly, accept_lower)
    annual_ins = weekly * WEEKS
    si = money(annual_ins * SI_RATE)
    hrda = money(annual_ins * HRDA_RATE)
    gesy_base = min(GESY_CAP, max(profit, annual_ins))
    gesy_se = money(gesy_base * GESY_SE)
    deduction = money(min(si + gesy_se, profit / 5)) if profit > 0 else Decimal("0.00")
    taxable = money(max(Decimal("0"), profit - deduction))
    tax = income_tax(taxable)
    se_total = money(tax + si + hrda + gesy_se)
    cit = money(profit * CIT)
    dividend = money(profit - cit)
    sdc = money(dividend * SDC_DOM) if domiciled else Decimal("0.00")
    gesy_div = money(min(dividend, GESY_CAP) * GESY_DIV)
    co_total = money(cit + sdc + gesy_div)
    return {
        "weekly": weekly,
        "annual_insurable": money(annual_ins),
        "si": si,
        "hrda": hrda,
        "gesy_se": gesy_se,
        "deduction": deduction,
        "taxable": taxable,
        "tax": tax,
        "se_total": se_total,
        "cit": cit,
        "dividend": dividend,
        "sdc": sdc,
        "gesy_div": gesy_div,
        "co_total": co_total,
    }
