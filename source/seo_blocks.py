# -*- coding: utf-8 -*-
"""Search-intent copy for calculators. Numbers are the 2026 figures already used in build.py notes."""

# Cluster: each calculator owns the "how to calculate" query.
# The matching guide owns the rule, the deadline and the exceptions.
# Country pages own "Cyprus vs X". Do not add a second page for the same query.

CALC_RELATED = {
    "transfer-fees": {
        "calcs": ["purchase-costs", "vat", "stamp-duty", "capital-gains"],
        "guides": ["buying-as-a-foreigner", "taxes-overview", "for-foreigners/buying-property"],
    },
    "stamp-duty": {
        "calcs": ["purchase-costs", "transfer-fees", "vat"],
        "guides": ["buying-as-a-foreigner", "off-plan", "taxes-overview"],
    },
    "vat": {
        "calcs": ["purchase-costs", "transfer-fees", "stamp-duty"],
        "guides": ["buying-as-a-foreigner", "off-plan", "for-foreigners/buying-property"],
    },
    "capital-gains": {
        "calcs": ["transfer-fees", "rental-yield", "purchase-costs"],
        "guides": ["selling-and-taxes", "taxes-overview", "inheritance-tax"],
    },
    "rental-yield": {
        "calcs": ["non-dom", "mortgage", "capital-gains"],
        "guides": ["renting-out", "taxes-overview", "resident-handbook/income-tax-return"],
    },
    "mortgage": {
        "calcs": ["purchase-costs", "rental-yield", "transfer-fees"],
        "guides": ["mortgage-comparison", "total-cost", "buying-as-a-foreigner"],
    },
    "non-dom": {
        "calcs": ["company-or-self-employed", "rental-yield", "compare-countries"],
        "guides": ["non-dom", "tax-residency", "for-foreigners/relocating"],
    },
    "company-or-self-employed": {
        "calcs": ["non-dom", "compare-countries", "rental-yield"],
        "guides": ["for-foreigners/companies", "non-dom", "taxes-overview"],
    },
    "purchase-costs": {
        "calcs": ["transfer-fees", "vat", "stamp-duty", "capital-gains"],
        "guides": ["total-cost", "buying-as-a-foreigner", "for-foreigners/buying-property"],
    },
    "compare-countries": {
        "calcs": ["non-dom", "company-or-self-employed", "rental-yield"],
        "guides": ["for-foreigners/compare", "for-foreigners/cyprus-vs-portugal", "for-foreigners/cyprus-vs-uae"],
    },
}

# Guides that should point at a calculator cluster, not at a duplicate article.
GUIDE_RELATED = {
    "buying-as-a-foreigner": ["purchase-costs", "transfer-fees", "vat", "stamp-duty"],
    "taxes-overview": ["transfer-fees", "vat", "rental-yield", "capital-gains"],
    "selling-and-taxes": ["capital-gains", "transfer-fees"],
    "renting-out": ["rental-yield", "non-dom"],
    "non-dom": ["non-dom", "company-or-self-employed"],
    "tax-residency": ["non-dom", "compare-countries"],
    "total-cost": ["purchase-costs", "mortgage", "vat"],
    "off-plan": ["vat", "stamp-duty", "purchase-costs"],
    "mortgage-comparison": ["mortgage", "purchase-costs"],
    "for-foreigners": ["compare-countries", "non-dom", "purchase-costs"],
    "for-foreigners/buying-property": ["purchase-costs", "vat", "transfer-fees"],
    "for-foreigners/companies": ["company-or-self-employed", "non-dom"],
    "for-foreigners/crypto": ["non-dom", "capital-gains"],
    "for-foreigners/relocating": ["non-dom", "compare-countries"],
    "for-foreigners/compare": ["compare-countries", "non-dom"],
    "for-foreigners/digital-nomad": ["non-dom", "company-or-self-employed"],
    "for-foreigners/tax-treaties": ["non-dom", "compare-countries"],
    "for-foreigners/tax-residency-certificate": ["non-dom", "compare-countries"],
    "store-savings-and-crypto": ["non-dom", "capital-gains"],
    "inheritance-tax": ["capital-gains", "transfer-fees"],
    "immovable-property-tax": ["purchase-costs", "rental-yield", "capital-gains"],
    "stamp-duty": ["stamp-duty", "purchase-costs", "transfer-fees", "vat"],
    "ip-box": ["company-or-self-employed", "non-dom"],
}

HEADINGS = {
    "en": {
        "answer": "In 30 seconds",
        "steps": "How the calculation works",
        "example": "A worked example",
        "limits": "What this does not include",
        "related_c": "Related calculations",
        "related_g": "What to check next",
        "questions": "Popular tax questions",
    },
    "ru": {
        "answer": "За 30 секунд",
        "steps": "Как считается",
        "example": "Пример на цифрах 2026 года",
        "limits": "Чего этот расчёт не включает",
        "related_c": "Смежные расчёты",
        "related_g": "Что проверить дальше",
        "questions": "Частые налоговые вопросы",
    },
    "el": {
        "answer": "Σε 30 δευτερόλεπτα",
        "steps": "Πώς γίνεται ο υπολογισμός",
        "example": "Παράδειγμα με νούμερα του 2026",
        "limits": "Τι δεν περιλαμβάνει αυτός ο υπολογισμός",
        "related_c": "Σχετικοί υπολογισμοί",
        "related_g": "Τι να ελέγξετε μετά",
        "questions": "Συχνές φορολογικές ερωτήσεις",
    },
}

# Titles are the query. The H1 stays the short name in CALCS.
CALC_BLOCKS = {
 "transfer-fees": {
  "en": {
    "title": "Cyprus property transfer fees calculator",
    "answer": "On a resale with no VAT, Land Registry transfer fees are 3% up to €85,000, 5% to €170,000 and 8% above, then usually cut by 50%. If the transfer is a VAT transaction, the fee is €0.",
    "steps": [
        "Enter the accepted value. The Director can substitute market value if the contract price is not accepted.",
        "Say whether VAT is charged. VAT on the transfer removes the Land Registry fee.",
        "Tick a forced sale or a late deposit only if that exception applies. The 50% cut is refused on a forced sale under Parts VI and VIA of Law 9/1965. A contract not deposited within six months can add 10%.",
        "Enter equal buyers. The scale runs on each share, not on the whole price once.",
    ],
    "example": "A €200,000 resale, no VAT, one buyer, no forced sale and a contract deposited in time: €2,550 on the first €85,000, €4,250 on the next €85,000 and €2,400 on the remaining €30,000. The scale is €9,200. After the 50% reduction the fee is €4,600.",
    "limits": [
        "Lawyer’s fees, the agent and municipality charges are not in the fee.",
        "Unequal shares need a separate run for each share.",
        "The result is not a Land Registry assessment.",
    ],
    "faq": [
        ("How are Cyprus transfer fees calculated?", "On the scale 3%, 5% and 8%, then 50% off when VAT is not charged, or €0 when the transfer is a VAT transaction."),
        ("What is included in the transfer fee?", "Only the Land Registry fee on the value. It does not include VAT, stamp duty, legal fees or the agent."),
        ("What does the fee depend on?", "The accepted value, whether VAT is charged, a forced-sale exception, a late deposit of the contract, and how the price is split between buyers."),
    ],
  },
  "ru": {
    "title": "Калькулятор сборов за переоформление недвижимости на Кипре",
    "answer": "На вторичной продаже без НДС сбор Земельного кадастра — 3% до €85 000, 5% до €170 000 и 8% сверх, затем обычно минус 50%. Если переход облагается НДС, сбор равен €0.",
    "steps": [
        "Введите принятую стоимость. Директор может подставить рыночную стоимость, если цену договора не принимает.",
        "Укажите, взимается ли НДС. НДС на переходе снимает сбор кадастра.",
        "Отметьте принудительную продажу или опоздание со сдачей договора, только если это ваш случай. Скидка 50% не даётся при принудительной продаже по частям VI и VIA закона 9/1965. Договор, не сданный за шесть месяцев, может прибавить 10%.",
        "Укажите равных покупателей. Шкала идёт по доле каждого, а не один раз со всей цены.",
    ],
    "example": "Вторичка €200 000, без НДС, один покупатель, без принудительной продажи и со сданным вовремя договором: €2 550 с первых €85 000, €4 250 со следующих €85 000 и €2 400 с оставшихся €30 000. Шкала — €9 200. После снижения на 50% сбор — €4 600.",
    "limits": [
        "Гонорар юриста, агент и муниципальные сборы в этот сбор не входят.",
        "Неравные доли считайте отдельно по каждой.",
        "Результат — не расчёт Земельного кадастра.",
    ],
    "faq": [
        ("Как считаются сборы за переоформление на Кипре?", "По шкале 3%, 5% и 8%, затем минус 50%, если НДС не взимается, или €0, если переход — сделка с НДС."),
        ("Что входит в сбор за переход?", "Только сбор Земельного кадастра со стоимости. НДС, гербовый сбор, юрист и агент сюда не входят."),
        ("От чего зависит сбор?", "От принятой стоимости, НДС, исключения для принудительной продажи, поздней сдачи договора и того, как цена делится между покупателями."),
    ],
  },
  "el": {
    "title": "Υπολογιστής τελών μεταβίβασης ακινήτου στην Κύπρο",
    "answer": "Σε μεταπώληση χωρίς ΦΠΑ, τα τέλη Κτηματολογίου είναι 3% έως €85.000, 5% έως €170.000 και 8% πάνω από αυτό, και συνήθως μειώνονται κατά 50%. Αν η μεταβίβαση έχει ΦΠΑ, το τέλος είναι €0.",
    "steps": [
        "Εισάγετε την αποδεκτή αξία. Ο Διευθυντής μπορεί να βάλει αγοραία αξία αν δεν δέχεται την τιμή του συμβολαίου.",
        "Πείτε αν επιβάλλεται ΦΠΑ. ΦΠΑ στη μεταβίβαση μηδενίζει το τέλος Κτηματολογίου.",
        "Σημειώστε αναγκαστική πώληση ή καθυστερημένη κατάθεση μόνο αν ισχύει. Η μείωση 50% δεν δίνεται σε αναγκαστική πώληση κατά τα Μέρη VI και VIA του Νόμου 9/1965. Συμβόλαιο που δεν κατατέθηκε σε έξι μήνες μπορεί να προσθέσει 10%.",
        "Εισάγετε ίσους αγοραστές. Η κλίμακα τρέχει στο μερίδιο του καθενός, όχι μία φορά σε όλη την τιμή.",
    ],
    "example": "Μεταπώληση €200.000, χωρίς ΦΠΑ, ένας αγοραστής, χωρίς αναγκαστική πώληση και με εμπρόθεσμη κατάθεση: €2.550 στα πρώτα €85.000, €4.250 στα επόμενα €85.000 και €2.400 στα υπόλοιπα €30.000. Η κλίμακα είναι €9.200. Μετά τη μείωση 50% το τέλος είναι €4.600.",
    "limits": [
        "Αμοιβή δικηγόρου, μεσίτης και δημοτικά τέλη δεν είναι μέσα στο τέλος.",
        "Άνισα μερίδια θέλουν χωριστό υπολογισμό.",
        "Το αποτέλεσμα δεν είναι βεβαίωση του Κτηματολογίου.",
    ],
    "faq": [
        ("Πώς υπολογίζονται τα τέλη μεταβίβασης στην Κύπρο;", "Με την κλίμακα 3%, 5% και 8%, έπειτα μείωση 50% όταν δεν υπάρχει ΦΠΑ, ή €0 όταν η μεταβίβαση είναι συναλλαγή με ΦΠΑ."),
        ("Τι περιλαμβάνει το τέλος μεταβίβασης;", "Μόνο το τέλος Κτηματολογίου επί της αξίας. Δεν περιλαμβάνει ΦΠΑ, χαρτόσημο, δικηγόρο ή μεσίτη."),
        ("Από τι εξαρτάται το τέλος;", "Από την αποδεκτή αξία, το αν υπάρχει ΦΠΑ, εξαίρεση αναγκαστικής πώλησης, καθυστερημένη κατάθεση και το πώς μοιράζεται η τιμή."),
    ],
  },
 },
 "stamp-duty": {
  "en": {
    "title": "Cyprus stamp duty calculator 2026: €0 now, old rates and €20,000 cap",
    "answer": "Stamp duty is €0 on a contract signed by at least one party on or after 1 January 2026. A contract a party signed by 31 December 2025 still uses the old scale, capped at €20,000.",
    "steps": [
        "Enter the contract sum.",
        "Choose the signing date that the law actually uses: on or after 1 January 2026, or on or before 31 December 2025.",
        "Read €0 for a 2026 signature. The old bands apply only to the earlier date.",
    ],
    "example": "A €300,000 contract that a party signs on 1 January 2026 or later: stamp duty €0. The same sum, if a party signed by 31 December 2025, is on the old scale of €1.50 and €2 per €1,000 or part, and cannot exceed €20,000.",
    "limits": [
        "Law 239(I)/2025 is the repeal. This page does not charge duty on a 2026 document.",
        "It does not decide whether a particular document is a fixed-sum contract.",
    ],
    "faq": [
        ("Is stamp duty zero in Cyprus in 2026?", "Yes, when at least one party signs on or after 1 January 2026. A signature on or before 31 December 2025 keeps the old scale."),
        ("What is included?", "Only stamp duty on the sum you enter. Transfer fees and VAT are separate calculators."),
        ("What does it depend on?", "The date a party signed, and, for an old contract, the fixed sum."),
    ],
  },
  "ru": {
    "title": "Калькулятор гербового сбора на Кипре 2026: €0, старые ставки и максимум",
    "answer": "Гербовый сбор равен €0, если хотя бы одна сторона подписывает договор 1 января 2026 года или позже. Договор, который сторона подписала не позднее 31 декабря 2025 года, всё ещё идёт по старой шкале, не выше €20 000.",
    "steps": [
        "Введите сумму договора.",
        "Выберите дату, которую берёт закон: 1 января 2026 или позже, либо не позднее 31 декабря 2025.",
        "Для подписи 2026 года читайте €0. Старые диапазоны — только для прежней даты.",
    ],
    "example": "Договор на €300 000, который сторона подписывает 1 января 2026 или позже: гербовый сбор €0. Та же сумма, если сторона подписала не позднее 31 декабря 2025, идёт по старой шкале €1,50 и €2 за €1 000 или часть и не может превысить €20 000.",
    "limits": [
        "Отмена — закон 239(I)/2025. Со документа 2026 года сбор здесь не берётся.",
        "Страница не решает, является ли конкретный документ договором с твёрдой суммой.",
    ],
    "faq": [
        ("Гербовый сбор на Кипре в 2026 году равен нулю?", "Да, если хотя бы одна сторона подписывает 1 января 2026 или позже. Подпись не позднее 31 декабря 2025 оставляет старую шкалу."),
        ("Что входит в расчёт?", "Только гербовый сбор с введённой суммы. Сборы за переход и НДС — отдельные калькуляторы."),
        ("От чего он зависит?", "От даты подписи и, для старого договора, от твёрдой суммы."),
    ],
  },
  "el": {
    "title": "Υπολογιστής χαρτοσήμου συμβολαίου αγοράς στην Κύπρο",
    "answer": "Το χαρτόσημο είναι €0 όταν τουλάχιστον ένα μέρος υπογράφει την 1η Ιανουαρίου 2026 ή αργότερα. Συμβόλαιο που υπέγραψε μέρος έως τις 31 Δεκεμβρίου 2025 μένει στην παλιά κλίμακα, με ανώτατο €20.000.",
    "steps": [
        "Εισάγετε το ποσό του συμβολαίου.",
        "Διαλέξτε την ημερομηνία που χρησιμοποιεί ο νόμος: 1η Ιανουαρίου 2026 ή αργότερα, ή έως τις 31 Δεκεμβρίου 2025.",
        "Για υπογραφή του 2026 διαβάστε €0. Οι παλιές ζώνες ισχύουν μόνο για την παλαιότερη ημερομηνία.",
    ],
    "example": "Συμβόλαιο €300.000 που ένα μέρος υπογράφει την 1η Ιανουαρίου 2026 ή αργότερα: χαρτόσημο €0. Το ίδιο ποσό, αν ένα μέρος υπέγραψε έως τις 31 Δεκεμβρίου 2025, πάει στην παλιά κλίμακα €1,50 και €2 ανά €1.000 ή μέρος και δεν μπορεί να ξεπεράσει τις €20.000.",
    "limits": [
        "Η κατάργηση είναι ο Νόμος 239(I)/2025. Έγγραφο του 2026 δεν χρεώνεται εδώ.",
        "Η σελίδα δεν κρίνει αν ένα έγγραφο είναι συμβόλαιο σταθερού ποσού.",
    ],
    "faq": [
        ("Είναι μηδέν το χαρτόσημο στην Κύπρο το 2026;", "Ναι, όταν τουλάχιστον ένα μέρος υπογράφει την 1η Ιανουαρίου 2026 ή αργότερα. Υπογραφή έως τις 31 Δεκεμβρίου 2025 κρατά την παλιά κλίμακα."),
        ("Τι περιλαμβάνεται;", "Μόνο το χαρτόσημο στο ποσό που εισάγετε. Τέλη μεταβίβασης και ΦΠΑ είναι άλλοι υπολογιστές."),
        ("Από τι εξαρτάται;", "Από την ημερομηνία υπογραφής και, για παλιό συμβόλαιο, από το σταθερό ποσό."),
    ],
  },
 },
 "vat": {
  "en": {
    "title": "Cyprus VAT calculator for a new property, 5% or 19%",
    "answer": "Standard VAT on a new property is 19%. The 5% rate covers only the qualifying part of a primary residence: the first 130 m² and up to €350,000, and only if the whole area is at most 190 m² and the whole value is at most €475,000.",
    "steps": [
        "Enter the price before VAT and the buildable area.",
        "Claim 5% only if the home will be your primary and permanent residence.",
        "A disability claim uses 190 m² for the reduced portion. This calculator still applies the €350,000 and €475,000 value limits.",
        "Over 190 m² or over €475,000, the reduced rate is not available. VAT is then 19% of the whole price.",
    ],
    "example": "A €300,000 apartment of 120 m², claimed as a primary residence and inside both limits: the qualifying portion is the whole price, so VAT is 5%, €15,000. The same price with no residence claim is 19%, €57,000.",
    "limits": [
        "The Tax Department’s own tool is the one to use before you file.",
        "The old 200 m² route is not applied. The transitional application date of 15 June 2026 has passed.",
        "Transfer fees are a different calculator. They are €0 when this VAT is actually charged on the transfer.",
    ],
    "faq": [
        ("How do I calculate VAT on a new Cyprus property?", "19% of the price, unless the primary-residence limits let 5% cover a qualifying portion."),
        ("What is included in the 5% rate?", "Only the portion inside 130 m² and €350,000, and only when total area is at most 190 m² and total value at most €475,000."),
        ("What does the rate depend on?", "Price, buildable area, a primary-residence claim, and whether a disability rule changes the area cap."),
    ],
  },
  "ru": {
    "title": "Калькулятор НДС на новое жильё на Кипре: 5% или 19%",
    "answer": "Обычный НДС на новое жильё — 19%. Ставка 5% покрывает только подходящую часть основного жилья: первые 130 м² и до €350 000, и только если вся площадь не выше 190 м², а вся стоимость не выше €475 000.",
    "steps": [
        "Введите цену без НДС и площадь застройки.",
        "Заявляйте 5%, только если жильё будет основным и постоянным.",
        "Заявление по инвалидности берёт 190 м² для сниженной доли. Пределы €350 000 и €475 000 этот калькулятор всё равно применяет.",
        "Свыше 190 м² или €475 000 сниженной ставки нет. НДС тогда — 19% со всей цены.",
    ],
    "example": "Квартира €300 000 и 120 м², заявленная как основное жильё и внутри обоих пределов: подходящая доля — вся цена, НДС 5%, €15 000. Та же цена без заявления об основном жилье — 19%, €57 000.",
    "limits": [
        "Перед подачей нужен собственный инструмент Налогового департамента.",
        "Старый порог 200 м² здесь не применяется. Переходная дата 15 июня 2026 года прошла.",
        "Сборы за переход — другой калькулятор. Они равны €0, когда этот НДС действительно взят с перехода.",
    ],
    "faq": [
        ("Как посчитать НДС на новое жильё на Кипре?", "19% цены, если пределы основного жилья не дают 5% на подходящую долю."),
        ("Что входит в ставку 5%?", "Только доля внутри 130 м² и €350 000, и только когда вся площадь не выше 190 м², а вся стоимость не выше €475 000."),
        ("От чего зависит ставка?", "От цены, площади, заявления об основном жилье и от того, меняет ли правило об инвалидности потолок площади."),
    ],
  },
  "el": {
    "title": "Υπολογιστής ΦΠΑ νέας κατοικίας στην Κύπρο, 5% ή 19%",
    "answer": "Ο κανονικός ΦΠΑ σε νέα κατοικία είναι 19%. Το 5% καλύπτει μόνο το επιλέξιμο μέρος κύριας κατοικίας: τα πρώτα 130 τ.μ. και έως €350.000, και μόνο αν το συνολικό εμβαδόν είναι έως 190 τ.μ. και η συνολική αξία έως €475.000.",
    "steps": [
        "Εισάγετε την τιμή πριν τον ΦΠΑ και το δομήσιμο εμβαδόν.",
        "Ζητήστε 5% μόνο αν η κατοικία θα είναι κύρια και μόνιμη.",
        "Αίτηση αναπηρίας χρησιμοποιεί 190 τ.μ. για το μειωμένο μέρος. Τα όρια €350.000 και €475.000 εφαρμόζονται και πάλι.",
        "Πάνω από 190 τ.μ. ή €475.000 ο μειωμένος συντελεστής δεν υπάρχει. Ο ΦΠΑ είναι τότε 19% σε όλη την τιμή.",
    ],
    "example": "Διαμέρισμα €300.000 και 120 τ.μ., ως κύρια κατοικία και μέσα και στα δύο όρια: το επιλέξιμο μέρος είναι όλη η τιμή, άρα ΦΠΑ 5%, €15.000. Η ίδια τιμή χωρίς αίτηση κύριας κατοικίας είναι 19%, €57.000.",
    "limits": [
        "Πριν την αίτηση χρησιμοποιήστε το εργαλείο του Τμήματος Φορολογίας.",
        "Η παλιά οδός των 200 τ.μ. δεν εφαρμόζεται. Η μεταβατική ημερομηνία 15 Ιουνίου 2026 πέρασε.",
        "Τα τέλη μεταβίβασης είναι άλλος υπολογιστής. Είναι €0 όταν αυτός ο ΦΠΑ πράγματι επιβάλλεται στη μεταβίβαση.",
    ],
    "faq": [
        ("Πώς υπολογίζω ΦΠΑ σε νέα κατοικία στην Κύπρο;", "19% της τιμής, εκτός αν τα όρια κύριας κατοικίας δίνουν 5% σε επιλέξιμο μέρος."),
        ("Τι περιλαμβάνει ο συντελεστής 5%;", "Μόνο το μέρος μέσα σε 130 τ.μ. και €350.000, και μόνο όταν το συνολικό εμβαδόν είναι έως 190 τ.μ. και η αξία έως €475.000."),
        ("Από τι εξαρτάται ο συντελεστής;", "Από την τιμή, το εμβαδόν, την αίτηση κύριας κατοικίας και το αν κανόνας αναπηρίας αλλάζει το όριο εμβαδού."),
    ],
  },
 },
 "capital-gains": {
  "en": {
    "title": "Cyprus capital gains tax calculator 2026: 20% and lifetime exemptions",
    "answer": "Capital gains tax is 20% of the gain after the official inflation ratio and disposal costs. An individual can use one lifetime exemption: €30,000 generally, €50,000 for a farmer’s agricultural land, or €150,000 for a qualifying main residence. The general exemption and the residence exemption are not added together.",
    "steps": [
        "Enter the sale proceeds and the cost before indexation.",
        "Enter the indexation ratio from the Tax Department’s inflation table. This page does not store the index. 1 means no uplift.",
        "Enter disposal costs. They are not indexed.",
        "Choose one lifetime exemption and enter any amount already used.",
    ],
    "example": "Sale €300,000, cost €180,000, ratio 1, no disposal costs, general exemption unused: the gain is €120,000, €30,000 is exempt, the taxable gain is €90,000 and the tax at 20% is €18,000.",
    "limits": [
        "Companies do not get the lifetime exemptions.",
        "The page does not decide whether a gift, an inheritance or the residence tests are met.",
        "Crypto and shares that are not a Cyprus property disposal are not this tax.",
    ],
    "faq": [
        ("How is Cyprus capital gains tax calculated?", "20% of sale proceeds minus indexed cost minus disposal costs, after one lifetime exemption."),
        ("What is included in the gain?", "The proceeds, the indexed acquisition and improvement cost, and disposal costs that are not indexed."),
        ("What does the tax depend on?", "The ratio from the official inflation table, which exemption is still unused, and whether the seller is an individual."),
    ],
  },
  "ru": {
    "title": "Калькулятор налога на прирост капитала на Кипре 2026: 20% и вычеты",
    "answer": "Налог на прирост капитала — 20% прироста после официального коэффициента инфляции и расходов на продажу. Физическое лицо может взять один пожизненный вычет: €30 000 в общем случае, €50 000 для сельхозземли фермера или €150 000 для подходящего основного жилья. Общий вычет и вычет за жильё не складываются.",
    "steps": [
        "Введите выручку и стоимость до индексации.",
        "Введите коэффициент из таблицы инфляции Налогового департамента. Эта страница индекс не хранит. 1 значит без надбавки.",
        "Введите расходы на продажу. Они не индексируются.",
        "Выберите один пожизненный вычет и укажите уже использованную сумму.",
    ],
    "example": "Продажа €300 000, стоимость €180 000, коэффициент 1, без расходов на продажу, общий вычет не использован: прирост €120 000, вычет €30 000, облагаемый прирост €90 000, налог 20% — €18 000.",
    "limits": [
        "Компании пожизненных вычетов не получают.",
        "Страница не решает, выполнены ли дарение, наследование или условия жилья.",
        "Криптовалюта и акции, которые не являются продажей кипрской недвижимости, — не этот налог.",
    ],
    "faq": [
        ("Как считается налог на прирост капитала на Кипре?", "20% от выручки минус проиндексированная стоимость минус расходы на продажу, после одного пожизненного вычета."),
        ("Что входит в прирост?", "Выручка, проиндексированная стоимость приобретения и улучшений и неиндексируемые расходы на продажу."),
        ("От чего зависит налог?", "От коэффициента официальной таблицы инфляции, от того, какой вычет ещё не использован, и от того, продавец — физическое лицо или нет."),
    ],
  },
  "el": {
    "title": "Υπολογιστής φόρου κεφαλαιουχικών κερδών στην Κύπρο",
    "answer": "Ο φόρος κεφαλαιουχικών κερδών είναι 20% του κέρδους μετά τον επίσημο λόγο πληθωρισμού και τα έξοδα διάθεσης. Φυσικό πρόσωπο μπορεί να χρησιμοποιήσει μία ισόβια απαλλαγή: €30.000 γενικά, €50.000 για γεωργική γη γεωργού, ή €150.000 για κύρια κατοικία που πληροί τους όρους. Η γενική απαλλαγή και η απαλλαγή κατοικίας δεν προστίθενται.",
    "steps": [
        "Εισάγετε τα έσοδα και το κόστος πριν την τιμαριθμική αναπροσαρμογή.",
        "Εισάγετε τον λόγο από τον πίνακα πληθωρισμού του Τμήματος Φορολογίας. Η σελίδα δεν αποθηκεύει τον δείκτη. Το 1 σημαίνει χωρίς προσαύξηση.",
        "Εισάγετε έξοδα διάθεσης. Δεν τιμαριθμοποιούνται.",
        "Διαλέξτε μία ισόβια απαλλαγή και εισάγετε ό,τι έχει ήδη χρησιμοποιηθεί.",
    ],
    "example": "Πώληση €300.000, κόστος €180.000, λόγος 1, χωρίς έξοδα διάθεσης, γενική απαλλαγή αχρησιμοποίητη: το κέρδος είναι €120.000, απαλλάσσονται €30.000, το φορολογητέο κέρδος είναι €90.000 και ο φόρος 20% είναι €18.000.",
    "limits": [
        "Οι εταιρείες δεν έχουν τις ισόβιες απαλλαγές.",
        "Η σελίδα δεν κρίνει αν πληρούνται δωρεά, κληρονομιά ή οι όροι κατοικίας.",
        "Κρυπτοστοιχεία και μετοχές που δεν είναι διάθεση κυπριακού ακινήτου δεν είναι αυτός ο φόρος.",
    ],
    "faq": [
        ("Πώς υπολογίζεται ο φόρος κεφαλαιουχικών κερδών στην Κύπρο;", "20% των εσόδων μείον τιμαριθμικό κόστος μείον έξοδα διάθεσης, μετά από μία ισόβια απαλλαγή."),
        ("Τι περιλαμβάνεται στο κέρδος;", "Τα έσοδα, το τιμαριθμικό κόστος απόκτησης και βελτιώσεων, και έξοδα διάθεσης που δεν τιμαριθμοποιούνται."),
        ("Από τι εξαρτάται ο φόρος;", "Από τον λόγο του επίσημου πίνακα πληθωρισμού, από το ποια απαλλαγή μένει αχρησιμοποίητη, και από το αν ο πωλητής είναι φυσικό πρόσωπο."),
    ],
  },
 },
 "rental-yield": {
  "en": {
    "title": "Cyprus rental income tax and yield calculator",
    "answer": "Gross rent is reduced by a statutory 20% for income tax. The 2026 bands then apply: nil to €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000 and 35% above. Special Defence Contribution on rent is €0 in 2026. GHS is 2.65% of gross rent, with no annual ceiling modelled here.",
    "steps": [
        "Enter the price paid, if you want a yield, and the annual gross rent.",
        "Enter other taxable income. The rent is taxed on top of it, not in a fresh set of bands.",
        "Enter extra deductible costs of this letting. Do not type the 20% again.",
    ],
    "example": "Gross rent €12,000 and no other income: the 20% deduction is €2,400, so €9,600 goes into income tax. That sits inside the nil band, so income tax on the rent is €0. GHS at 2.65% is €318. Defence contribution is €0.",
    "limits": [
        "An annual GHS ceiling can apply and is not modelled.",
        "Short-stay income can be business income under a 2023 circular. That route is not used here.",
        "Loan interest can be an extra deduction. It is not assumed.",
    ],
    "faq": [
        ("How is rental income tax calculated in Cyprus?", "Income tax on gross rent minus 20% and any further deductible costs, through the 2026 bands, plus GHS at 2.65% of gross rent."),
        ("Is defence contribution included in 2026?", "It is included as zero. The charge on rent was abolished for the 2026 tax year."),
        ("What does the tax depend on?", "Gross rent, other taxable income, extra deductible costs, and whether the letting is actually a long let rather than a short-stay business."),
    ],
  },
  "ru": {
    "title": "Калькулятор налога на аренду и доходности на Кипре",
    "answer": "Из валовой аренды для подоходного налога вычитают уставные 20%. Дальше шкалы 2026 года: ноль до €22 000, 20% до €32 000, 25% до €42 000, 30% до €72 000 и 35% сверх. Сбор на оборону с аренды в 2026 году — €0. ГЕСИ — 2,65% валовой аренды, годовой потолок здесь не смоделирован.",
    "steps": [
        "Введите уплаченную цену, если нужна доходность, и годовую валовую аренду.",
        "Введите другой налогооблагаемый доход. Аренда облагается сверху него, а не с новой шкалы.",
        "Введите дополнительные вычитаемые расходы этой сдачи. Не вписывайте 20% ещё раз.",
    ],
    "example": "Валовая аренда €12 000 и другого дохода нет: вычет 20% — €2 400, в подоходный налог идёт €9 600. Это внутри нулевой полосы, поэтому подоходный налог с аренды — €0. ГЕСИ 2,65% — €318. Сбор на оборону — €0.",
    "limits": [
        "Годовой потолок ГЕСИ возможен и здесь не смоделирован.",
        "Краткосрочная сдача может быть предпринимательским доходом по циркуляру 2023 года. Этот путь не используется.",
        "Проценты по кредиту могут быть дополнительным вычетом. Они не предполагаются.",
    ],
    "faq": [
        ("Как считается налог с аренды на Кипре?", "Подоходный налог с валовой аренды минус 20% и иные вычитаемые расходы, по шкалам 2026 года, плюс ГЕСИ 2,65% с валовой аренды."),
        ("Входит ли сбор на оборону в 2026 году?", "Он входит как ноль. Сбор с аренды отменён на налоговый 2026 год."),
        ("От чего зависит налог?", "От валовой аренды, другого дохода, дополнительных расходов и от того, это долгая сдача, а не короткий бизнес."),
    ],
  },
  "el": {
    "title": "Υπολογιστής φόρου ενοικίου και απόδοσης στην Κύπρο",
    "answer": "Από το ακαθάριστο ενοίκιο αφαιρείται νόμιμο 20% για τον φόρο εισοδήματος. Έπειτα οι κλίμακες 2026: μηδέν έως €22.000, 20% έως €32.000, 25% έως €42.000, 30% έως €72.000 και 35% πάνω από αυτό. Η έκτακτη εισφορά στο ενοίκιο είναι €0 το 2026. Η ΓεΣΥ είναι 2,65% του ακαθάριστου ενοικίου, χωρίς ετήσιο ανώτατο σε αυτό το μοντέλο.",
    "steps": [
        "Εισάγετε την τιμή αγοράς, αν θέλετε απόδοση, και το ετήσιο ακαθάριστο ενοίκιο.",
        "Εισάγετε άλλο φορολογητέο εισόδημα. Το ενοίκιο φορολογείται από πάνω του, όχι σε καινούργιες κλίμακες.",
        "Εισάγετε επιπλέον εκπιπτόμενα έξοδα. Μην ξαναγράψετε το 20%.",
    ],
    "example": "Ακαθάριστο ενοίκιο €12.000 και κανένα άλλο εισόδημα: η έκπτωση 20% είναι €2.400, άρα €9.600 μπαίνουν στον φόρο εισοδήματος. Αυτό είναι μέσα στη μηδενική ζώνη, οπότε ο φόρος εισοδήματος στο ενοίκιο είναι €0. Η ΓεΣΥ 2,65% είναι €318. Η εισφορά άμυνας είναι €0.",
    "limits": [
        "Ετήσιο ανώτατο ΓεΣΥ μπορεί να ισχύει και δεν μοντελοποιείται.",
        "Βραχυχρόνια μίσθωση μπορεί να είναι επιχειρηματικό εισόδημα κατά εγκύκλιο του 2023. Αυτή η οδός δεν χρησιμοποιείται.",
        "Τόκοι δανείου μπορούν να είναι επιπλέον έκπτωση. Δεν υποτίθενται.",
    ],
    "faq": [
        ("Πώς υπολογίζεται ο φόρος ενοικίου στην Κύπρο;", "Φόρος εισοδήματος στο ακαθάριστο ενοίκιο μείον 20% και άλλα εκπιπτόμενα έξοδα, με τις κλίμακες 2026, συν ΓεΣΥ 2,65% στο ακαθάριστο."),
        ("Περιλαμβάνεται η εισφορά άμυνας το 2026;", "Περιλαμβάνεται ως μηδέν. Η επιβάρυνση στο ενοίκιο καταργήθηκε για το φορολογικό έτος 2026."),
        ("Από τι εξαρτάται ο φόρος;", "Από το ακαθάριστο ενοίκιο, το άλλο εισόδημα, τα επιπλέον έξοδα, και το αν η μίσθωση είναι μακρά και όχι βραχυχρόνια επιχείρηση."),
    ],
  },
 },
 "mortgage": {
  "en": {
    "title": "Cyprus mortgage payment calculator",
    "answer": "The monthly payment is the annuity on the amount, the annual rate and the term you type. This page does not publish a Cyprus bank rate. The rate is the one your bank offers.",
    "steps": [
        "Enter the loan, not the purchase price, unless they are the same.",
        "Enter the annual interest rate from the bank’s offer.",
        "Enter the term in years. The formula uses that many months at a fixed rate.",
    ],
    "example": "€200,000 at 4% for 20 years is a fixed monthly payment of about €1,211.96, before any bank fee. Total paid is about €290,870, of which about €90,870 is interest. Your bank’s rate will not be 4% unless the offer says so.",
    "limits": [
        "Fees, a life policy and an early-repayment charge are not included.",
        "A rate that changes is not modelled.",
        "This is not a mortgage offer.",
    ],
    "faq": [
        ("How is a Cyprus mortgage payment calculated?", "Standard annuity: loan, monthly interest and number of months, at a fixed rate."),
        ("What is included?", "Principal and interest only. Bank fees are not in the payment."),
        ("What does the payment depend on?", "The loan amount, the rate the bank actually offers, and the term."),
    ],
  },
  "ru": {
    "title": "Калькулятор платежа по ипотеке на Кипре",
    "answer": "Ежемесячный платёж — аннуитет от суммы, годовой ставки и срока, которые вы вводите. Рыночную ставку кипрского банка эта страница не публикует. Ставка — та, что предлагает ваш банк.",
    "steps": [
        "Введите сумму кредита, а не цену покупки, если они различаются.",
        "Введите годовую ставку из предложения банка.",
        "Введите срок в годах. Формула берёт столько месяцев при фиксированной ставке.",
    ],
    "example": "€200 000 под 4% на 20 лет — фиксированный ежемесячный платёж около €1 211,96, без комиссии банка. Всего около €290 870, из них около €90 870 — проценты. Ставка вашего банка не будет 4%, если предложение этого не говорит.",
    "limits": [
        "Комиссии, страхование жизни и штраф за досрочное погашение не включены.",
        "Меняющаяся ставка не смоделирована.",
        "Это не ипотечное предложение.",
    ],
    "faq": [
        ("Как считается ипотечный платёж на Кипре?", "Обычный аннуитет: кредит, месячная ставка и число месяцев, при фиксированной ставке."),
        ("Что входит в платёж?", "Только тело и проценты. Комиссии банка в платёж не входят."),
        ("От чего зависит платёж?", "От суммы кредита, ставки, которую действительно даёт банк, и от срока."),
    ],
  },
  "el": {
    "title": "Υπολογιστής δόσης στεγαστικού στην Κύπρο",
    "answer": "Η μηνιαία δόση είναι η τοκοχρεολυτική δόση στο ποσό, το ετήσιο επιτόκιο και τη διάρκεια που εισάγετε. Αυτή η σελίδα δεν δημοσιεύει επιτόκιο κυπριακής τράπεζας. Το επιτόκιο είναι αυτό που προσφέρει η τράπεζά σας.",
    "steps": [
        "Εισάγετε το δάνειο, όχι την τιμή αγοράς, αν διαφέρουν.",
        "Εισάγετε το ετήσιο επιτόκιο από την προσφορά της τράπεζας.",
        "Εισάγετε τη διάρκεια σε έτη. Ο τύπος χρησιμοποιεί τόσους μήνες με σταθερό επιτόκιο.",
    ],
    "example": "€200.000 με 4% για 20 έτη είναι σταθερή μηνιαία δόση περίπου €1.211,96, πριν από έξοδο τράπεζας. Το σύνολο είναι περίπου €290.870, από τα οποία περίπου €90.870 είναι τόκοι. Το επιτόκιο της τράπεζάς σας δεν είναι 4% αν η προσφορά δεν το λέει.",
    "limits": [
        "Έξοδα, ασφάλεια ζωής και ποινή πρόωρης εξόφλησης δεν περιλαμβάνονται.",
        "Επιτόκιο που αλλάζει δεν μοντελοποιείται.",
        "Αυτό δεν είναι προσφορά δανείου.",
    ],
    "faq": [
        ("Πώς υπολογίζεται η δόση στεγαστικού στην Κύπρο;", "Συνήθης τοκοχρεολύσιο: δάνειο, μηνιαίο επιτόκιο και αριθμός μηνών, με σταθερό επιτόκιο."),
        ("Τι περιλαμβάνει η δόση;", "Μόνο κεφάλαιο και τόκους. Έξοδα τράπεζας δεν είναι στη δόση."),
        ("Από τι εξαρτάται η δόση;", "Από το ποσό, το επιτόκιο που πράγματι δίνει η τράπεζα, και τη διάρκεια."),
    ],
  },
 },
 "non-dom": {
  "en": {
    "title": "Cyprus non-dom tax calculator for dividends and interest",
    "answer": "The 2026 income-tax bands are the same for a non-dom and a domiciled resident: nil to €22,000, then 20%, 25%, 30% and 35% above €72,000. The difference is Special Defence Contribution. A non-dom pays nil on dividends and interest. A domiciled resident pays 5% on dividends from 2026 profits, or 17% on dividends a Cyprus company pays by 31 December 2031 out of profits up to 2025, and 17% on interest (3% if total income is under €12,000).",
    "steps": [
        "Enter dividends and interest separately. Rent is not in this calculator.",
        "Choose non-dom or domiciled. Non-dom does not change the income-tax bands.",
        "For a domiciled dividend, say whether it is out of 2026 profits or the grandfathered pool.",
    ],
    "example": "A €20,000 dividend and no other income. Non-dom: income tax €0, defence contribution €0. Domiciled, 2026 profits: defence contribution €1,000 at 5%. Domiciled, profits up to 2025 received by 31 December 2031 from a Cyprus company: €3,400 at 17%.",
    "limits": [
        "Social insurance and GHS are not included.",
        "The page does not decide whether you are domiciled. That is the 17-out-of-20 rule and the domicile of origin, on the non-dom guide.",
        "Rent’s defence contribution is abolished for 2026 and is on the rental calculator as zero.",
    ],
    "faq": [
        ("How is non-dom tax calculated in Cyprus?", "The same income-tax bands as everyone else. Defence contribution on dividends and interest is nil if you are not domiciled."),
        ("What is included?", "Dividends and interest only. Salary, rent and social insurance are not in this run."),
        ("What does it depend on?", "Domicile, which year’s profits the dividend comes from, and whether total income is under €12,000 for the 3% interest rate."),
    ],
  },
  "ru": {
    "title": "Калькулятор налога non-dom на Кипре: дивиденды и проценты",
    "answer": "Шкалы подоходного налога 2026 года одинаковы для non-dom и для резидента с домицилем: ноль до €22 000, затем 20%, 25%, 30% и 35% сверх €72 000. Разница — специальный взнос на оборону. Non-dom платит ноль с дивидендов и процентов. Резидент с домицилем платит 5% с дивидендов из прибыли 2026 года или 17% с дивидендов кипрской компании до 31 декабря 2031 года из прибыли по 2025 год, и 17% с процентов (3%, если весь доход ниже €12 000).",
    "steps": [
        "Введите дивиденды и проценты отдельно. Аренда в этот калькулятор не входит.",
        "Выберите non-dom или домициль. Non-dom шкалы подоходного налога не меняет.",
        "Для дивиденда при домициле укажите, из прибыли 2026 года он или из дедушкиного пула.",
    ],
    "example": "Дивиденд €20 000 и другого дохода нет. Non-dom: подоходный налог €0, взнос на оборону €0. Домициль, прибыль 2026 года: взнос €1 000 по 5%. Домициль, прибыль по 2025 год, полученная от кипрской компании до 31 декабря 2031 года: €3 400 по 17%.",
    "limits": [
        "Социальное страхование и ГЕСИ не включены.",
        "Страница не решает, есть ли у вас домициль. Это правило 17 из 20 и домициль происхождения, в справочнике non-dom.",
        "Взнос на оборону с аренды на 2026 год отменён и в калькуляторе аренды показан нулём.",
    ],
    "faq": [
        ("Как считается налог non-dom на Кипре?", "Те же шкалы подоходного налога, что у всех. Взнос на оборону с дивидендов и процентов равен нулю, если домициля нет."),
        ("Что входит?", "Только дивиденды и проценты. Зарплата, аренда и социальное страхование в этот расчёт не входят."),
        ("От чего это зависит?", "От домициля, из прибыли какого года дивиденд, и от того, весь ли доход ниже €12 000 для ставки 3% по процентам."),
    ],
  },
  "el": {
    "title": "Υπολογιστής φόρου non-dom στην Κύπρο για μερίσματα και τόκους",
    "answer": "Οι κλίμακες φόρου εισοδήματος του 2026 είναι οι ίδιες για non-dom και για κάτοικο με domicile: μηδέν έως €22.000, έπειτα 20%, 25%, 30% και 35% πάνω από €72.000. Η διαφορά είναι η έκτακτη εισφορά για την άμυνα. Non-dom πληρώνει μηδέν σε μερίσματα και τόκους. Κάτοικος με domicile πληρώνει 5% σε μερίσματα από κέρδη 2026, ή 17% σε μερίσματα κυπριακής εταιρείας έως τις 31 Δεκεμβρίου 2031 από κέρδη έως το 2025, και 17% σε τόκους (3% αν το συνολικό εισόδημα είναι κάτω από €12.000).",
    "steps": [
        "Εισάγετε μερίσματα και τόκους χωριστά. Το ενοίκιο δεν είναι σε αυτόν τον υπολογιστή.",
        "Διαλέξτε non-dom ή domicile. Το non-dom δεν αλλάζει τις κλίμακες φόρου εισοδήματος.",
        "Για μέρισμα με domicile, πείτε αν είναι από κέρδη 2026 ή από το μεταβατικό απόθεμα.",
    ],
    "example": "Μέρισμα €20.000 και κανένα άλλο εισόδημα. Non-dom: φόρος εισοδήματος €0, εισφορά άμυνας €0. Domicile, κέρδη 2026: εισφορά €1.000 με 5%. Domicile, κέρδη έως το 2025 που εισπράττονται από κυπριακή εταιρεία έως τις 31 Δεκεμβρίου 2031: €3.400 με 17%.",
    "limits": [
        "Κοινωνικές ασφαλίσεις και ΓεΣΥ δεν περιλαμβάνονται.",
        "Η σελίδα δεν κρίνει αν έχετε domicile. Αυτός είναι ο κανόνας 17 από 20 και το domicile καταγωγής, στον οδηγό non-dom.",
        "Η εισφορά άμυνας στο ενοίκιο καταργήθηκε για το 2026 και στον υπολογιστή ενοικίου είναι μηδέν.",
    ],
    "faq": [
        ("Πώς υπολογίζεται ο φόρος non-dom στην Κύπρο;", "Με τις ίδιες κλίμακες φόρου εισοδήματος. Η εισφορά άμυνας σε μερίσματα και τόκους είναι μηδέν αν δεν έχετε domicile."),
        ("Τι περιλαμβάνεται;", "Μόνο μερίσματα και τόκοι. Μισθός, ενοίκιο και κοινωνικές ασφαλίσεις δεν είναι σε αυτόν τον υπολογισμό."),
        ("Από τι εξαρτάται;", "Από το domicile, από κέρδη ποιας χρονιάς είναι το μέρισμα, και από το αν το συνολικό εισόδημα είναι κάτω από €12.000 για τον συντελεστή τόκου 3%."),
    ],
  },
 },
 "company-or-self-employed": {
  "en": {
    "title": "Cyprus company tax versus self-employed calculator",
    "answer": "The calculator covers 2026 and 2027; the year is chosen in the form, and by the Cyprus date it starts on 2026 until 3 January 2027 and on 2027 from 4 January 2027. A company is taxed at 15% in 2026 and 2027. If the whole after-tax profit is paid as a dividend, a non-dom shareholder pays no defence contribution and a domiciled shareholder pays 5% on profits from 2026 onwards, and GESY on the dividend is 2.65%. The same profit in your own name goes through the personal bands, plus self-employed Social Insurance at 16.6% of the weekly insurable earnings for the chosen year (2026 contribution year 5 January 2026 to 3 January 2027, or 2027 contribution year 4 January 2027 to 2 January 2028), the 0.5% HRDA levy and GESY at 4%.",
    "steps": [
        "Enter one profit figure. The page runs both structures on that figure.",
        "Check the year. It follows the Cyprus date, and you can switch between 2026 and 2027.",
        "Choose the shareholder’s domicile for the dividend line only.",
        "Choose the self-employed occupational category. Leave weekly earnings blank to use the category minimum for the chosen year (2026 or 2027), unless Social Insurance Services accepted a different amount.",
        "Do not treat the lower line as advice to incorporate.",
    ],
    "example": "Profit €100,000, category 16, weekly minimum €485.67, non-domiciled shareholder. Company tax is €15,000, leaving a dividend of €85,000. Defence contribution is €0. GESY on the dividend is 2.65%, €2,252.50. The company route totals €17,252.50. Self-employed Social Insurance is 16.6% of €485.67 × 52, €4,192.30. The HRDA levy is 0.5%, €126.27. GESY at 4% of the profit is €4,000. Social Insurance and GESY, €8,192.30 together, are deducted before income tax, so income tax is charged on €91,807.70 and is €20,432.70. The self-employed route totals €28,751.27. A second figure, profit €40,000 on the same category, deducts €5,792.30 and gives income tax of €2,551.93, a company total of €6,901.00 and a self-employed total of €8,470.50. These two examples are for 2026. For 2027, with the category 16 weekly minimum of €514.62, the same profit of €100,000 gives self-employed Social Insurance of €4,442.20, an HRDA levy of €133.80 and GESY of €4,000. Social Insurance and GESY, €8,442.20 together, are deducted before income tax, so income tax is €20,345.23 and the self-employed route totals €28,921.23. The company route stays at €17,252.50. At €40,000 in 2027 the deduction is €6,042.20, income tax is €2,489.45, the self-employed route totals €8,665.45 and the company route stays at €6,901.00.",
    "limits": [
        "A salary drawn from the company, employer contributions, expenses and the 50% employment exemption are not included.",
        "Income tax on the self-employed profit is reduced by Social Insurance and GESY, together up to one fifth of the profit. The 0.5% HRDA levy is not deducted.",
        "The 17% grandfathering for older profits is not applied.",
        "For 2027 the Social Insurance Services tables give new weekly amounts: the category minimums run from €350.88 to €1,040.94 (category 16 €514.62) and the weekly ceiling is €1,404. The 2026 amounts were €331.14 to €982.38 and €1,325.",
        "The 2027 tables keep Social Insurance at 16.6%, GESY at 4% and the 0.5% HRDA levy. No official 2027 change to the income-tax bands, the 15% corporate tax, the 5% defence contribution on dividends or the GESY rates was published when this page was checked on 24 December 2026, so the calculator uses the 2026 figures for 2027.",
        "The result is not a choice of structure.",
    ],
    "faq": [
        ("How do I compare a Cyprus company with self-employment?", "15% on the company profit, then defence contribution and 2.65% GESY on a full distribution, beside income tax, 16.6% Social Insurance, the 0.5% HRDA levy and 4% GESY on the same profit."),
        ("What is included?", "Corporate tax, defence contribution and GESY on the dividend on one side. Income tax, Social Insurance, the HRDA levy and GESY on the other."),
        ("What does the comparison depend on?", "The profit, whether the shareholder is domiciled, the self-employed occupational category, and whether Social Insurance Services accepted weekly earnings other than the category minimum."),
    ],
  },
  "ru": {
    "title": "Калькулятор: компания или самозанятость на Кипре",
    "answer": "Калькулятор считает 2026 и 2027 годы: год выбирается в форме, а по дате на Кипре до 3 января 2027 года стоит 2026 год, с 4 января 2027 года — 2027 год. Компания в 2026 и 2027 годах облагается по 15%. Если вся прибыль после налога выплачена дивидендом, акционер без домициля не платит взнос на оборону, акционер с домицилем платит 5% с прибыли начиная с 2026 года, а ГЕСИ с дивиденда — 2,65%. Та же прибыль на ваше имя идёт по личным шкалам плюс соцстрахование самозанятого 16,6% с недельных страхуемых доходов выбранного года (год взносов 2026 — с 5 января 2026 по 3 января 2027, год взносов 2027 — с 4 января 2027 по 2 января 2028), сбор HRDA 0,5% и ГЕСИ 4%.",
    "steps": [
        "Введите одну сумму прибыли. Страница проводит по ней обе структуры.",
        "Проверьте год. Он ставится по дате на Кипре, и можно переключить 2026 и 2027.",
        "Выберите домициль акционера только для строки дивиденда.",
        "Выберите профессиональную категорию самозанятого. Оставьте недельный доход пустым, чтобы взять минимум категории выбранного года (2026 или 2027), если Службы не приняли другую сумму.",
        "Не читайте меньшую строку как совет учреждать компанию.",
    ],
    "example": "Прибыль €100 000, категория 16, недельный минимум €485,67, акционер без домициля. Налог компании €15 000, дивиденд €85 000. Взнос на оборону €0. ГЕСИ с дивиденда 2,65% — €2 252,50. Путь компании — €17 252,50. Соцстрахование самозанятого — 16,6% с €485,67 × 52, €4 192,30. Сбор HRDA 0,5% — €126,27. ГЕСИ 4% с прибыли — €4 000. Соцстрахование и ГЕСИ, вместе €8 192,30, вычитаются до подоходного налога, поэтому налог считается с €91 807,70 и равен €20 432,70. Путь самозанятого — €28 751,27. Вторая сумма, прибыль €40 000 в той же категории, с вычетом €5 792,30 даёт подоходный налог €2 551,93, путь компании €6 901,00 и путь самозанятого €8 470,50. Эти два примера — для 2026 года. Для 2027 года при недельном минимуме категории 16 €514,62 та же прибыль €100 000 даёт соцстрахование самозанятого €4 442,20, сбор HRDA €133,80 и ГЕСИ €4 000. Соцстрахование и ГЕСИ, вместе €8 442,20, вычитаются до подоходного налога, поэтому налог равен €20 345,23, а путь самозанятого — €28 921,23. Путь компании остаётся €17 252,50. При €40 000 в 2027 году вычет €6 042,20, подоходный налог €2 489,45, путь самозанятого €8 665,45, путь компании остаётся €6 901,00.",
    "limits": [
        "Зарплата из компании, взносы работодателя, расходы и изъятие 50% по найму не включены.",
        "Подоходный налог с прибыли самозанятого уменьшается на соцстрахование и ГЕСИ, вместе не больше одной пятой прибыли. Сбор HRDA 0,5% не вычитается.",
        "Ставка 17% для старой прибыли не применяется.",
        "На 2027 год таблицы Служб социального страхования дают новые недельные суммы: минимумы категорий от €350,88 до €1 040,94 (категория 16 — €514,62), потолок €1 404 в неделю. В 2026 году было от €331,14 до €982,38 и €1 325.",
        "Таблицы 2027 года сохраняют соцстрахование 16,6%, ГЕСИ 4% и сбор HRDA 0,5%. На 24 декабря 2026 года, когда проверялась страница, официальных изменений на 2027 год в шкалах подоходного налога, корпоративном налоге 15%, взносе на оборону 5% с дивидендов и ставках ГЕСИ опубликовано не было, поэтому для 2027 года калькулятор использует значения 2026 года.",
        "Результат — не выбор структуры.",
    ],
    "faq": [
        ("Как сравнить кипрскую компанию и самозанятость?", "15% с прибыли компании, затем взнос на оборону и ГЕСИ 2,65% с полного распределения, рядом с подоходным налогом, соцстрахованием 16,6%, сбором HRDA 0,5% и ГЕСИ 4% с той же прибыли."),
        ("Что входит?", "Корпоративный налог, взнос на оборону и ГЕСИ с дивиденда с одной стороны. Подоходный налог, соцстрахование, сбор HRDA и ГЕСИ с другой."),
        ("От чего зависит сравнение?", "От прибыли, домициля акционера, профессиональной категории самозанятого и от того, приняли ли Службы недельный доход, отличный от минимума категории."),
    ],
  },
  "el": {
    "title": "Υπολογιστής εταιρείας ή αυτοαπασχόλησης στην Κύπρο",
    "answer": "Ο υπολογιστής καλύπτει το 2026 και το 2027· το έτος επιλέγεται στη φόρμα και, με βάση την ημερομηνία στην Κύπρο, ξεκινά στο 2026 έως τις 3 Ιανουαρίου 2027 και στο 2027 από τις 4 Ιανουαρίου 2027. Εταιρεία φορολογείται με 15% το 2026 και το 2027. Αν όλο το κέρδος μετά τον φόρο πληρωθεί ως μέρισμα, μέτοχος non-dom δεν πληρώνει εισφορά άμυνας και μέτοχος με domicile πληρώνει 5% στα κέρδη από το 2026 και μετά, και το ΓεΣΥ στο μέρισμα είναι 2,65%. Το ίδιο κέρδος στο όνομά σας περνά από τις προσωπικές κλίμακες, μαζί με Κοινωνικές Ασφαλίσεις αυτοτελώς εργαζομένου 16,6% στις εβδομαδιαίες ασφαλιστέες αποδοχές του επιλεγμένου έτους (έτος εισφορών 2026 από 5 Ιανουαρίου 2026 έως 3 Ιανουαρίου 2027, ή έτος εισφορών 2027 από 4 Ιανουαρίου 2027 έως 2 Ιανουαρίου 2028), τέλος ΑνΑΔ 0,5% και ΓεΣΥ 4%.",
    "steps": [
        "Εισάγετε ένα κέρδος. Η σελίδα τρέχει και τις δύο δομές σε αυτό.",
        "Ελέγξτε το έτος. Ορίζεται από την ημερομηνία στην Κύπρο και μπορείτε να αλλάξετε μεταξύ 2026 και 2027.",
        "Διαλέξτε το domicile του μετόχου μόνο για τη γραμμή μερίσματος.",
        "Διαλέξτε την επαγγελματική κατηγορία αυτοτελώς εργαζομένου. Αφήστε τις εβδομαδιαίες αποδοχές κενές για το ελάχιστο της κατηγορίας του επιλεγμένου έτους (2026 ή 2027), εκτός αν οι Υπηρεσίες δέχθηκαν άλλο ποσό.",
        "Μην διαβάσετε τη μικρότερη γραμμή ως συμβουλή να συστήσετε εταιρεία.",
    ],
    "example": "Κέρδος €100.000, κατηγορία 16, εβδομαδιαίο ελάχιστο €485,67, μέτοχος χωρίς κατοικία. Εταιρικός φόρος €15.000, μέρισμα €85.000. Εισφορά άμυνας €0. ΓεΣΥ στο μέρισμα 2,65% είναι €2.252,50. Η οδός εταιρείας είναι €17.252,50. Κοινωνικές Ασφαλίσεις αυτοτελώς εργαζομένου είναι 16,6% στα €485,67 × 52, €4.192,30. Το τέλος ΑνΑΔ 0,5% είναι €126,27. ΓεΣΥ 4% στο κέρδος είναι €4.000. Οι Κοινωνικές Ασφαλίσεις και το ΓεΣΥ, μαζί €8.192,30, εκπίπτουν πριν από τον φόρο εισοδήματος, οπότε ο φόρος υπολογίζεται στα €91.807,70 και είναι €20.432,70. Η οδός αυτοτελώς εργαζομένου είναι €28.751,27. Δεύτερο ποσό, κέρδος €40.000 στην ίδια κατηγορία, με έκπτωση €5.792,30 δίνει φόρο εισοδήματος €2.551,93, οδό εταιρείας €6.901,00 και οδό αυτοτελώς εργαζομένου €8.470,50. Αυτά τα δύο παραδείγματα αφορούν το 2026. Για το 2027, με εβδομαδιαίο ελάχιστο κατηγορίας 16 €514,62, το ίδιο κέρδος €100.000 δίνει Κοινωνικές Ασφαλίσεις αυτοτελώς εργαζομένου €4.442,20, τέλος ΑνΑΔ €133,80 και ΓεΣΥ €4.000. Οι Κοινωνικές Ασφαλίσεις και το ΓεΣΥ, μαζί €8.442,20, εκπίπτουν πριν από τον φόρο εισοδήματος, οπότε ο φόρος είναι €20.345,23 και η οδός αυτοτελώς εργαζομένου €28.921,23. Η οδός εταιρείας μένει €17.252,50. Στα €40.000 το 2027 η έκπτωση είναι €6.042,20, ο φόρος εισοδήματος €2.489,45, η οδός αυτοτελώς εργαζομένου €8.665,45 και η οδός εταιρείας μένει €6.901,00.",
    "limits": [
        "Μισθός από την εταιρεία, εισφορές εργοδότη, έξοδα και η απαλλαγή 50% δεν περιλαμβάνονται.",
        "Ο φόρος εισοδήματος στο κέρδος του αυτοτελώς εργαζομένου μειώνεται με τις Κοινωνικές Ασφαλίσεις και το ΓεΣΥ, μαζί έως το ένα πέμπτο του κέρδους. Το τέλος ΑνΑΔ 0,5% δεν εκπίπτει.",
        "Ο μεταβατικός συντελεστής 17% για παλαιότερα κέρδη δεν εφαρμόζεται.",
        "Για το 2027 οι πίνακες των Υπηρεσιών Κοινωνικών Ασφαλίσεων δίνουν νέα εβδομαδιαία ποσά: τα ελάχιστα κατηγοριών από €350,88 έως €1.040,94 (κατηγορία 16 €514,62) και το εβδομαδιαίο ανώτατο €1.404. Το 2026 ήταν από €331,14 έως €982,38 και €1.325.",
        "Οι πίνακες του 2027 διατηρούν τις Κοινωνικές Ασφαλίσεις στο 16,6%, το ΓεΣΥ στο 4% και το τέλος ΑνΑΔ στο 0,5%. Στις 24 Δεκεμβρίου 2026, όταν ελέγχθηκε η σελίδα, δεν είχε δημοσιευθεί επίσημη αλλαγή για το 2027 στις κλίμακες φόρου εισοδήματος, στον εταιρικό φόρο 15%, στην έκτακτη εισφορά 5% στα μερίσματα ή στους συντελεστές ΓεΣΥ, γι' αυτό για το 2027 ο υπολογιστής χρησιμοποιεί τα ποσά του 2026.",
        "Το αποτέλεσμα δεν είναι επιλογή δομής.",
    ],
    "faq": [
        ("Πώς συγκρίνω κυπριακή εταιρεία με αυτοαπασχόληση;", "15% στο εταιρικό κέρδος, έπειτα εισφορά άμυνας και ΓεΣΥ 2,65% σε πλήρη διανομή, δίπλα στον φόρο εισοδήματος, Κοινωνικές Ασφαλίσεις 16,6%, τέλος ΑνΑΔ 0,5% και ΓεΣΥ 4% στο ίδιο κέρδος."),
        ("Τι περιλαμβάνεται;", "Εταιρικός φόρος, εισφορά άμυνας και ΓεΣΥ στο μέρισμα από τη μία. Φόρος εισοδήματος, Κοινωνικές Ασφαλίσεις, τέλος ΑνΑΔ και ΓεΣΥ από την άλλη."),
        ("Από τι εξαρτάται η σύγκριση;", "Από το κέρδος, το domicile του μετόχου, την επαγγελματική κατηγορία και το αν οι Υπηρεσίες δέχθηκαν εβδομαδιαίες αποδοχές διαφορετικές από το ελάχιστο της κατηγορίας."),
    ],
  },
 },
 "purchase-costs": {
  "en": {
    "title": "Cyprus property purchase costs calculator",
    "answer": "A resale is transfer fees at 3%, 5% and 8%, usually at 50%, plus stamp duty of €0 if a party signs on or after 1 January 2026. A new build that is a VAT transaction replaces the transfer fee with VAT at 19%, or 5% on the qualifying part of a primary residence.",
    "steps": [
        "Enter the price and choose resale or new build.",
        "On a new build, the area decides whether any 5% VAT is available.",
        "Say if a party signed the contract by 31 December 2025. That is the only case with old stamp duty.",
    ],
    "example": "Resale €200,000, signed in 2026, no VAT and no exceptions: transfer fee €4,600 after the 50% reduction, stamp duty €0, total of those two €4,600. A new build of the same price, outside the 5% limits, is VAT at 19%, €38,000, and transfer fees €0.",
    "limits": [
        "Lawyer, agent and local charges are not in the total.",
        "The two purchase taxes are not both charged on the same VAT transfer.",
        "Capital gains tax is a tax on a later sale, not on this purchase.",
    ],
    "faq": [
        ("How do I calculate the cost of buying property in Cyprus?", "Transfer fees or VAT, plus stamp duty. Not both transfer fees and VAT on a transfer that is a VAT transaction."),
        ("What is included?", "Transfer fees or VAT, and stamp duty. Legal fees and the agent are not."),
        ("What does the total depend on?", "Resale or new build, the price, the area if you claim 5% VAT, and the date the contract was signed."),
    ],
  },
  "ru": {
    "title": "Калькулятор расходов на покупку недвижимости на Кипре",
    "answer": "Вторичка — это сборы за переход по 3%, 5% и 8%, обычно с 50%, плюс гербовый сбор €0, если сторона подписывает 1 января 2026 или позже. Новостройка, которая является сделкой с НДС, заменяет сбор за переход на НДС 19% или 5% с подходящей части основного жилья.",
    "steps": [
        "Введите цену и выберите вторичку или новостройку.",
        "На новостройке площадь решает, доступны ли вообще 5% НДС.",
        "Укажите, подписала ли сторона договор не позднее 31 декабря 2025. Только тогда есть старый гербовый сбор.",
    ],
    "example": "Вторичка €200 000, подпись в 2026 году, без НДС и без исключений: сбор за переход €4 600 после снижения на 50%, гербовый сбор €0, вместе €4 600. Новостройка той же цены вне пределов 5% — НДС 19%, €38 000, и сборы за переход €0.",
    "limits": [
        "Юрист, агент и местные сборы в итог не входят.",
        "Оба налога покупки не берутся вместе с перехода, который является сделкой с НДС.",
        "Налог на прирост капитала — налог поздней продажи, а не этой покупки.",
    ],
    "faq": [
        ("Как посчитать расходы на покупку недвижимости на Кипре?", "Сборы за переход или НДС, плюс гербовый сбор. Не и сборы, и НДС на переходе, который является сделкой с НДС."),
        ("Что входит?", "Сборы за переход или НДС, и гербовый сбор. Гонорар юриста и агент не входят."),
        ("От чего зависит итог?", "От вторички или новостройки, цены, площади, если заявляете 5% НДС, и от даты подписи договора."),
    ],
  },
  "el": {
    "title": "Υπολογιστής κόστους αγοράς ακινήτου στην Κύπρο",
    "answer": "Μεταπώληση είναι τέλη μεταβίβασης 3%, 5% και 8%, συνήθως με 50%, συν χαρτόσημο €0 αν ένα μέρος υπογράφει την 1η Ιανουαρίου 2026 ή αργότερα. Νέα οικοδομή που είναι συναλλαγή ΦΠΑ αντικαθιστά το τέλος μεταβίβασης με ΦΠΑ 19%, ή 5% στο επιλέξιμο μέρος κύριας κατοικίας.",
    "steps": [
        "Εισάγετε την τιμή και διαλέξτε μεταπώληση ή νέα οικοδομή.",
        "Σε νέα οικοδομή το εμβαδόν αποφασίζει αν υπάρχει καθόλου ΦΠΑ 5%.",
        "Πείτε αν ένα μέρος υπέγραψε έως τις 31 Δεκεμβρίου 2025. Μόνο τότε υπάρχει παλιό χαρτόσημο.",
    ],
    "example": "Μεταπώληση €200.000, υπογραφή το 2026, χωρίς ΦΠΑ και χωρίς εξαιρέσεις: τέλος μεταβίβασης €4.600 μετά τη μείωση 50%, χαρτόσημο €0, μαζί €4.600. Νέα οικοδομή της ίδιας τιμής έξω από τα όρια 5% είναι ΦΠΑ 19%, €38.000, και τέλη μεταβίβασης €0.",
    "limits": [
        "Δικηγόρος, μεσίτης και τοπικά τέλη δεν είναι στο σύνολο.",
        "Οι δύο φόροι αγοράς δεν επιβάλλονται και οι δύο σε μεταβίβαση που είναι συναλλαγή ΦΠΑ.",
        "Ο φόρος κεφαλαιουχικών κερδών είναι φόρος μεταγενέστερης πώλησης, όχι αυτής της αγοράς.",
    ],
    "faq": [
        ("Πώς υπολογίζω το κόστος αγοράς ακινήτου στην Κύπρο;", "Τέλη μεταβίβασης ή ΦΠΑ, συν χαρτόσημο. Όχι και τέλη και ΦΠΑ σε μεταβίβαση που είναι συναλλαγή ΦΠΑ."),
        ("Τι περιλαμβάνεται;", "Τέλη μεταβίβασης ή ΦΠΑ, και χαρτόσημο. Αμοιβή δικηγόρου και μεσίτης όχι."),
        ("Από τι εξαρτάται το σύνολο;", "Από μεταπώληση ή νέα οικοδομή, την τιμή, το εμβαδόν αν ζητάτε ΦΠΑ 5%, και την ημερομηνία υπογραφής."),
    ],
  },
 },
 "compare-countries": {
  "en": {
    "title": "Cyprus tax compared with Portugal, the UAE and other countries",
    "answer": "One income figure is run through the Cyprus 2026 bands, the Portugal 2026 marginal scale with no deductions, and UAE personal tax at nil. Company headlines beside it are Cyprus 15%, Malta 35% with no shareholder refund, Portugal 19%, Greece 22% and UAE 9%.",
    "steps": [
        "Enter the income. Deductions you have not typed are not applied.",
        "Read the personal lines first. A typed rate is your figure, not a rate this site has checked.",
        "Read the company lines as headlines only. Malta’s refund and the UAE 0% band up to AED 375,000 are not a full computation in euro, because this page does not publish an exchange rate.",
    ],
    "example": "On €60,000 with no deductions, Cyprus income tax on the 2026 bands is €9,900. That is not Portugal’s tax and not a UAE tax. UAE personal income tax on the official portal is nil. The country guides, not this box, carry the treaty and the conditions.",
    "limits": [
        "Social insurance is not included in any country.",
        "Malta’s 2026 personal bands and the child-dependent Greek employment bands are not calculated.",
        "A headline is not a bill. The longer comparison lives on the country guide, so this calculator does not repeat it.",
    ],
    "faq": [
        ("How do I compare Cyprus tax with another country?", "Put one income figure through the Cyprus 2026 bands and the other published scale. Then open the country guide for the treaty."),
        ("What is included?", "Personal tax on the figure you type, and headline company rates. Social insurance and reliefs you did not enter are not."),
        ("What does the comparison depend on?", "The income, the published scale, and facts this page refuses to guess, such as an exchange rate or a Malta refund."),
    ],
  },
  "ru": {
    "title": "Сравнение налога Кипра с Португалией, ОАЭ и другими странами",
    "answer": "Одна сумма дохода проходит шкалы Кипра 2026 года, предельную шкалу Португалии 2026 года без вычетов и нулевой подоходный налог ОАЭ для физического лица. Рядом заголовки компаний: Кипр 15%, Мальта 35% без возврата акционеру, Португалия 19%, Греция 22% и ОАЭ 9%.",
    "steps": [
        "Введите доход. Вычеты, которые вы не ввели, не применяются.",
        "Сначала читайте строки физического лица. Введённая ставка — ваша цифра, а не ставка, которую сайт проверил.",
        "Строки компаний — только заголовки. Возврат на Мальте и нулевая полоса ОАЭ до 375 000 дирхамов не пересчитываются в евро целиком, потому что курс страница не публикует.",
    ],
    "example": "На €60 000 без вычетов подоходный налог Кипра по шкалам 2026 года — €9 900. Это не налог Португалии и не налог ОАЭ. Подоходный налог физического лица в ОАЭ на официальном портале — ноль. Соглашение и условия — в справочниках по странам, а не в этом блоке.",
    "limits": [
        "Социальное страхование не включено ни по одной стране.",
        "Личные шкалы Мальты 2026 года и греческие диапазоны, которые зависят от детей, не считаются.",
        "Заголовок — не счёт. Длинное сравнение живёт в справочнике страны, и калькулятор его не повторяет.",
    ],
    "faq": [
        ("Как сравнить налог Кипра с другой страной?", "Проведите одну сумму по шкалам Кипра 2026 года и по другой опубликованной шкале. Затем откройте справочник страны для соглашения."),
        ("Что входит?", "Личный налог с введённой суммы и заголовочные ставки компаний. Социальное страхование и льготы, которые вы не ввели, не входят."),
        ("От чего зависит сравнение?", "От дохода, от опубликованной шкалы и от фактов, которые страница не угадывает, например курса или мальтийского возврата."),
    ],
  },
  "el": {
    "title": "Σύγκριση φόρου Κύπρου με Πορτογαλία, ΗΑΕ και άλλες χώρες",
    "answer": "Ένα ποσό εισοδήματος περνά από τις κλίμακες Κύπρου 2026, την οριακή κλίμακα Πορτογαλίας 2026 χωρίς εκπτώσεις, και μηδενικό φόρο εισοδήματος φυσικού προσώπου στα ΗΑΕ. Δίπλα οι εταιρικοί τίτλοι: Κύπρος 15%, Μάλτα 35% χωρίς επιστροφή μετόχου, Πορτογαλία 19%, Ελλάδα 22% και ΗΑΕ 9%.",
    "steps": [
        "Εισάγετε το εισόδημα. Εκπτώσεις που δεν πληκτρολογήσατε δεν εφαρμόζονται.",
        "Διαβάστε πρώτα τις γραμμές φυσικού προσώπου. Συντελεστής που πληκτρολογείτε είναι δικός σας, όχι συντελεστής που έλεγξε ο ιστότοπος.",
        "Οι εταιρικές γραμμές είναι μόνο τίτλοι. Η επιστροφή της Μάλτας και η μηδενική ζώνη ΗΑΕ έως 375.000 ντιρχάμ δεν είναι πλήρης υπολογισμός σε ευρώ, γιατί η σελίδα δεν δημοσιεύει ισοτιμία.",
    ],
    "example": "Σε €60.000 χωρίς εκπτώσεις, ο φόρος εισοδήματος Κύπρου στις κλίμακες 2026 είναι €9.900. Αυτό δεν είναι φόρος Πορτογαλίας ούτε φόρος ΗΑΕ. Ο φόρος φυσικού προσώπου στα ΗΑΕ στην επίσημη πύλη είναι μηδέν. Η σύμβαση και οι όροι είναι στους οδηγούς χωρών, όχι σε αυτό το πλαίσιο.",
    "limits": [
        "Οι κοινωνικές ασφαλίσεις δεν περιλαμβάνονται σε καμία χώρα.",
        "Οι προσωπικές κλίμακες Μάλτας 2026 και τα ελληνικά κλιμάκια που εξαρτώνται από τέκνα δεν υπολογίζονται.",
        "Ο τίτλος δεν είναι λογαριασμός. Η μεγάλη σύγκριση ζει στον οδηγό χώρας, και ο υπολογιστής δεν την επαναλαμβάνει.",
    ],
    "faq": [
        ("Πώς συγκρίνω τον φόρο Κύπρου με άλλη χώρα;", "Περάστε ένα ποσό από τις κλίμακες Κύπρου 2026 και από την άλλη δημοσιευμένη κλίμακα. Έπειτα ανοίξτε τον οδηγό χώρας για τη σύμβαση."),
        ("Τι περιλαμβάνεται;", "Προσωπικός φόρος στο ποσό που εισάγετε, και εταιρικοί τίτλοι. Κοινωνικές ασφαλίσεις και ελαφρύνσεις που δεν εισαγάγατε όχι."),
        ("Από τι εξαρτάται η σύγκριση;", "Από το εισόδημα, τη δημοσιευμένη κλίμακα, και γεγονότα που η σελίδα αρνείται να μαντέψει, όπως ισοτιμία ή επιστροφή Μάλτας."),
    ],
  },
 },
}

# Net salary and tax residency calculators (added December 2026).
import calc_extra as _extra
CALC_BLOCKS.update(_extra.BLOCKS_NEW)
CALC_RELATED.update(_extra.RELATED_NEW)
GUIDE_RELATED["tax-residency"] = ["tax-residency", "non-dom", "compare-countries"]
GUIDE_RELATED["taxes-overview"] = ["net-salary", "transfer-fees", "vat", "rental-yield", "capital-gains"]
GUIDE_RELATED["for-foreigners/relocating"] = ["net-salary", "tax-residency", "non-dom", "compare-countries"]
GUIDE_RELATED["for-foreigners/tax-residency-certificate"] = ["tax-residency", "non-dom", "compare-countries"]
GUIDE_RELATED["resident-handbook/income-tax-return"] = ["net-salary", "tax-residency"]


# ---------------------------------------------------------------------------
# Greek mortgage boost (Dec 2026). Search Console shows the Greek calculator at
# positions 2-28 for «στεγαστικό δάνειο υπολογισμός δόσης», «υπολογισμός δανείου
# κατοικίας», «υπολογισμός δόσης στεγαστικού δανείου». One URL owns all of them;
# the variants are answered on this page, not on extra pages.
# ---------------------------------------------------------------------------
def _annuity(principal, rate_pct, years):
    r = rate_pct / 100 / 12
    n = years * 12
    if r == 0:
        return principal / n
    return principal * r / (1 - (1 + r) ** -n)


def _eur_el(x):
    s = f"{x:,.0f}".replace(",", ".")
    return f"€{s}"


def _eur_en(x):
    return f"€{x:,.0f}"


def _eur_ru(x):
    return "€" + f"{x:,.0f}".replace(",", " ")


_MORTGAGE_AMOUNTS = (100_000, 150_000, 200_000, 250_000, 300_000)
_MORTGAGE_CASES = ((3.0, 25), (4.0, 25), (5.0, 25), (4.0, 30))


def mortgage_table(lang):
    fmt = {"el": _eur_el, "en": _eur_en, "ru": _eur_ru}[lang]
    pct = (lambda r: f"{r:.0f}%".replace(".", ","))
    years = {"el": "έτη", "en": "years", "ru": "лет"}[lang]
    first = {"el": "Ποσό δανείου", "en": "Loan amount", "ru": "Сумма кредита"}[lang]
    header = [first] + [f"{pct(r)}, {y} {years}" for r, y in _MORTGAGE_CASES]
    rows = [[fmt(a)] + [fmt(_annuity(a, r, y)) for r, y in _MORTGAGE_CASES] for a in _MORTGAGE_AMOUNTS]
    caption = {
        "el": "Μηνιαία δόση (κεφάλαιο και τόκοι) με σταθερό επιτόκιο. Τα επιτόκια είναι παραδείγματα, όχι προσφορές τραπεζών.",
        "en": "Monthly payment (principal and interest) at a fixed rate. The rates are examples, not bank offers.",
        "ru": "Ежемесячный платёж (тело и проценты) при фиксированной ставке. Ставки — примеры, а не предложения банков.",
    }[lang]
    heading = {
        "el": "Πίνακας δόσεων στεγαστικού δανείου",
        "en": "Mortgage payment table",
        "ru": "Таблица платежей по ипотеке",
    }[lang]
    return {"heading": heading, "caption": caption, "header": header, "rows": rows}


CALC_BLOCKS["mortgage"]["el"].update({
    "title": "Υπολογισμός δόσης στεγαστικού δανείου στην Κύπρο",
    "answer": "Βάλτε το ποσό του δανείου, το ετήσιο επιτόκιο της τράπεζας και τη διάρκεια σε έτη: ο υπολογιστής δείχνει αμέσως τη μηνιαία δόση, το σύνολο που θα πληρώσετε και πόσα από αυτά είναι τόκοι. Λειτουργεί για κάθε δάνειο κατοικίας με σταθερή δόση, είτε στην Κύπρο είτε στην Ελλάδα. Η σελίδα δεν δημοσιεύει επιτόκια τραπεζών: βάζετε το επιτόκιο της δικής σας προσφοράς.",
    "steps": [
        "Ποσό: γράψτε το ποσό του δανείου, όχι την τιμή του σπιτιού. Αν η τράπεζα χρηματοδοτεί το 70% ή το 80% της αξίας, βάλτε αυτό το ποσό.",
        "Επιτόκιο: γράψτε το ετήσιο ονομαστικό επιτόκιο από την προσφορά (π.χ. 4,1). Για κυμαινόμενο επιτόκιο, ο υπολογισμός δείχνει τη δόση με το σημερινό επιτόκιο.",
        "Διάρκεια: γράψτε τα έτη (συνήθως 20 έως 35). Ο υπολογιστής χρησιμοποιεί μηνιαίες δόσεις, δηλαδή έτη × 12.",
        "Συγκρίνετε: αλλάξτε μόνο ένα στοιχείο κάθε φορά, για να δείτε πόσο αλλάζει η δόση με 5 έτη περισσότερα ή με μισή μονάδα χαμηλότερο επιτόκιο.",
    ],
    "example": "Στεγαστικό €200.000 με 4% για 25 έτη: μηνιαία δόση περίπου €1.056 και συνολικά περίπου €316.700, από τα οποία περίπου €116.700 είναι τόκοι. Με 30 έτη η δόση πέφτει σε περίπου €955, αλλά οι τόκοι ανεβαίνουν σε περίπου €143.700. Με 3% για 25 έτη η δόση είναι περίπου €948.",
    "limits": [
        "Έξοδα φακέλου, εκτίμησης, ασφάλιστρα ζωής και πυρός δεν περιλαμβάνονται στη δόση.",
        "Το κυμαινόμενο επιτόκιο (Euribor ή βασικό επιτόκιο τράπεζας συν περιθώριο) αλλάζει τη δόση στο μέλλον· ο υπολογισμός δείχνει τη σημερινή.",
        "Ποινή πρόωρης εξόφλησης και περίοδος χάριτος δεν μοντελοποιούνται.",
        "Δεν είναι προσφορά δανείου. Η τελική δόση είναι αυτή που γράφει η σύμβαση της τράπεζας.",
    ],
    "faq": [
        ("Πώς υπολογίζω τη δόση του στεγαστικού δανείου;", "Με τον τύπο τοκοχρεολυτικής δόσης: δόση = Π × i / (1 − (1 + i)^−n), όπου Π το ποσό, i το μηνιαίο επιτόκιο (ετήσιο / 12) και n ο αριθμός μηνών. Ο υπολογιστής κάνει αυτόν τον λογαριασμό για εσάς."),
        ("Πόση είναι η δόση για στεγαστικό €150.000;", "Με 4% για 25 έτη περίπου €792 τον μήνα, με 3% περίπου €711 και με 5% περίπου €877. Δείτε τον πίνακα δόσεων στη σελίδα για άλλα ποσά."),
        ("Ποιο επιτόκιο να βάλω;", "Το ετήσιο επιτόκιο που γράφει η προσφορά της τράπεζας. Αν έχετε δύο προσφορές, υπολογίστε και τις δύο και συγκρίνετε δόση και συνολικούς τόκους."),
        ("Περιλαμβάνει η δόση ασφάλιστρα και έξοδα;", "Όχι. Η δόση είναι μόνο κεφάλαιο και τόκοι. Ασφάλεια ζωής, ασφάλεια ακινήτου και έξοδα φακέλου προστίθενται χωριστά."),
        ("Ισχύει ο υπολογισμός για δάνεια στην Ελλάδα, π.χ. «Σπίτι μου»;", "Ο τύπος της δόσης είναι ο ίδιος για κάθε δάνειο με σταθερή μηνιαία δόση. Για προγράμματα με επιδοτούμενο ή άτοκο μέρος, υπολογίστε χωριστά κάθε μέρος με το δικό του επιτόκιο και ελέγξτε τους όρους με την τράπεζα."),
        ("Τι συμφέρει: 25 ή 30 έτη;", "Τα 30 έτη δίνουν μικρότερη δόση αλλά περισσότερους τόκους συνολικά. Για €200.000 με 4%, η διαφορά είναι περίπου €100 λιγότερα τον μήνα αλλά περίπου €27.000 περισσότεροι τόκοι."),
        ("Πόσο δάνειο μπορώ να πάρω με τον μισθό μου;", "Οι τράπεζες συνήθως εξετάζουν το ποσοστό του καθαρού εισοδήματος που πηγαίνει σε δόσεις. Υπολογίστε πρώτα τον καθαρό μισθό στον υπολογιστή καθαρού μισθού και μετά δοκιμάστε δόσεις εδώ."),
    ],
    "table": mortgage_table("el"),
    "keywords": "υπολογισμός δόσης στεγαστικού δανείου, στεγαστικό δάνειο υπολογισμός δόσης, υπολογισμός δανείου κατοικίας, υπολογιστής στεγαστικού, δόση δανείου Κύπρος, στεγαστικά δάνεια Κύπρος 2026",
})
CALC_BLOCKS["mortgage"]["en"]["table"] = mortgage_table("en")
CALC_BLOCKS["mortgage"]["ru"]["table"] = mortgage_table("ru")

# More routes into the mortgage calculator from the purchase-cost cluster.
for _k in ("purchase-costs", "transfer-fees"):
    if "mortgage" not in CALC_RELATED[_k]["calcs"]:
        CALC_RELATED[_k]["calcs"].append("mortgage")

GUIDE_RELATED["for-foreigners/cyprus-citizenship-naturalisation"] = ["citizenship-eligibility", "tax-residency", "non-dom", "compare-countries"]
GUIDE_RELATED["for-foreigners/relocating"] = ["net-salary", "tax-residency", "citizenship-eligibility", "non-dom"]

# Schengen 90/180 calculator: routes in from the residence guides (added December 2026).
for _g in ("relocation/residence-options", "resident-handbook/residence-registration", "for-foreigners/digital-nomad", "relocation/first-90-days"):
    _cur = GUIDE_RELATED.setdefault(_g, [])
    if "schengen-90-180" not in _cur:
        _cur.append("schengen-90-180")
