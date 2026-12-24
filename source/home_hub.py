# -*- coding: utf-8 -*-
"""Explanatory hub text for the home page. Numbers are the 2026 figures already sourced on the
calculator pages. deep_calc.localize() converts English number format for ru and el."""

PATHS = [
 ("buy", ["purchase-costs", "transfer-fees", "vat", "stamp-duty", "mortgage"], ["buying-as-a-foreigner", "total-cost", "off-plan"]),
 ("sell", ["capital-gains", "rental-yield"], ["selling-and-taxes", "renting-out"]),
 ("work", ["net-salary", "tax-residency", "non-dom", "company-or-self-employed"], ["tax-residency", "non-dom", "resident-handbook"]),
 ("move", ["compare-countries", "citizenship-eligibility", "schengen-90-180"], ["for-foreigners", "relocation"]),
]

HUB = {
"en": {
 "h": "Where to start",
 "intro": "MyCyTax is a set of free calculators and practical guides on Cyprus taxes, property and relocation. Each calculator runs in your browser, shows how the figure is worked out, gives a worked example with 2026 numbers and names the official source. Pick the situation that is closest to yours.",
 "paths": {
  "buy": ("Buying a home in Cyprus", "A resale pays Land Registry transfer fees on a 3%, 5% and 8% scale, usually halved. A new build pays VAT instead, 19% or 5% on the qualifying part of a primary residence, and no transfer fee. Stamp duty is €0 on contracts signed from 1 January 2026. Start with the purchase-costs calculator, then check the mortgage payment."),
  "sell": ("Selling or renting out a property", "Capital gains tax is 20% of the gain after indexation, with one lifetime exemption of €30,000, €50,000 or €150,000. Rent is taxed on top of your other income after a 20% deduction, plus GHS at 2.65%. The two calculators show what is left after tax."),
  "work": ("Working and living in Cyprus", "Net pay depends on Social Insurance at 8.8% up to €68,904 a year in 2026 and €73,008 in 2027, GeSY at 2.65% and the 2026 bands from 0% to 35%. Tax residency is decided by the 183-day rule or the 60-day rule, and non-dom status changes the defence contribution on dividends and interest, not the income-tax bands."),
  "move": ("Moving to Cyprus or comparing countries", "Compare one income under the Cyprus, Portugal and UAE rules, check whether you qualify for citizenship, and count Schengen days. The guides for foreigners cover residence, companies, crypto, tax treaties and the digital nomad visa."),
 },
 "paths_h_calcs": "Calculators for this situation",
 "paths_h_guides": "Guides for this situation",
 "facts_h": "Key 2026 figures at a glance",
 "facts": [
  "Income tax: 0% to €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000, 35% above.",
  "Social Insurance: 8.8% for the employee and for the employer, on earnings up to €5,742 a month, €68,904 a year in 2026, and up to €6,084 a month, €73,008 a year in 2027.",
  "GeSY: 2.65% for the employee and 2.90% for the employer, on income up to €180,000 a year.",
  "Land Registry transfer fees on a resale: 3% to €85,000, 5% to €170,000, 8% above, usually reduced by 50%.",
  "VAT on a new home: 19%, or 5% on part of a primary residence within the area and value limits.",
  "Stamp duty: €0 on a contract at least one party signs on or after 1 January 2026.",
  "Capital gains tax: 20%, with lifetime exemptions of €30,000, €50,000 or €150,000.",
  "Defence contribution on rent: abolished for 2026. On dividends, 5% for a domiciled resident from 2026 profits.",
 ],
 "how_h": "How the figures are checked",
 "how": "Rates come from the Tax Department, the Social Insurance Services, the Department of Lands and Surveys, the Ministry of Interior, Gov.cy and the statutes on CyLaw. Every page ends with its sources and the date it was last checked, and the editorial policy explains how mistakes are corrected. The results are general information, not tax or legal advice.",
},
"ru": {
 "h": "С чего начать",
 "intro": "MyCyTax — набор бесплатных калькуляторов и практических справочников о налогах, недвижимости и переезде на Кипр. Каждый калькулятор работает в браузере, показывает, как получается цифра, даёт пример на цифрах 2026 года и называет официальный источник. Выберите ситуацию, которая ближе всего к вашей.",
 "paths": {
  "buy": ("Покупка жилья на Кипре", "При вторичной покупке платят сборы Земельного кадастра по шкале 3%, 5% и 8%, обычно вдвое меньше. При новостройке вместо них платят НДС, 19% или 5% на подходящую часть основного жилья, а сбора за переоформление нет. Гербовый сбор — €0 для договоров, подписанных с 1 января 2026 года. Начните с калькулятора расходов на покупку, затем проверьте платёж по ипотеке."),
  "sell": ("Продажа или сдача недвижимости", "Налог на прирост капитала — 20% с прироста после индексации, с одним пожизненным вычетом €30,000, €50,000 или €150,000. Аренда облагается сверх остального дохода после вычета 20%, плюс GHS 2.65%. Два калькулятора показывают, что остаётся после налога."),
  "work": ("Работа и жизнь на Кипре", "Чистая зарплата зависит от социального страхования 8.8% до €68,904 в год в 2026 году и €73,008 в 2027 году, GeSY 2.65% и шкалы 2026 года от 0% до 35%. Налоговое резидентство определяют правило 183 дней или правило 60 дней, а статус non-dom меняет взнос на оборону с дивидендов и процентов, но не шкалу подоходного налога."),
  "move": ("Переезд на Кипр и сравнение стран", "Сравните один доход по правилам Кипра, Португалии и ОАЭ, проверьте, подходите ли вы под гражданство, и посчитайте дни Шенгена. Справочники для иностранцев охватывают ВНЖ, компании, криптовалюту, соглашения об избежании двойного налогообложения и визу цифрового кочевника."),
 },
 "paths_h_calcs": "Калькуляторы для этой ситуации",
 "paths_h_guides": "Справочники для этой ситуации",
 "facts_h": "Главные цифры 2026 года",
 "facts": [
  "Подоходный налог: 0% до €22,000, 20% до €32,000, 25% до €42,000, 30% до €72,000, 35% выше.",
  "Социальное страхование: 8.8% с работника и с работодателя, с дохода до €5,742 в месяц, €68,904 в год в 2026 году и до €6,084 в месяц, €73,008 в год в 2027 году.",
  "GeSY: 2.65% с работника и 2.90% с работодателя, с дохода до €180,000 в год.",
  "Сборы Земельного кадастра при вторичной покупке: 3% до €85,000, 5% до €170,000, 8% выше, обычно со скидкой 50%.",
  "НДС на новое жильё: 19% или 5% на часть основного жилья в пределах площади и стоимости.",
  "Гербовый сбор: €0 по договору, который хотя бы одна сторона подписала с 1 января 2026 года.",
  "Налог на прирост капитала: 20%, пожизненные вычеты €30,000, €50,000 или €150,000.",
  "Взнос на оборону с аренды: отменён на 2026 год. С дивидендов — 5% для резидента с домицилием с прибыли 2026 года.",
 ],
 "how_h": "Как проверяются цифры",
 "how": "Ставки берутся из Налогового департамента, Службы социального страхования, Департамента земель и землеустройства, Министерства внутренних дел, Gov.cy и законов на CyLaw. В конце каждой страницы — источники и дата последней проверки, а редакционная политика объясняет, как исправляются ошибки. Результаты — общая информация, а не налоговая или юридическая консультация.",
},
"el": {
 "h": "Από πού να ξεκινήσετε",
 "intro": "Το MyCyTax είναι ένα σύνολο δωρεάν υπολογιστών και πρακτικών οδηγών για φόρους, ακίνητα και μετεγκατάσταση στην Κύπρο. Κάθε υπολογιστής τρέχει στον φυλλομετρητή σας, δείχνει πώς προκύπτει το ποσό, δίνει παράδειγμα με νούμερα του 2026 και αναφέρει την επίσημη πηγή. Διαλέξτε την περίπτωση που μοιάζει περισσότερο με τη δική σας.",
 "paths": {
  "buy": ("Αγορά σπιτιού στην Κύπρο", "Η μεταπώληση πληρώνει τέλη μεταβίβασης Κτηματολογίου με κλίμακα 3%, 5% και 8%, συνήθως μειωμένα στο μισό. Η καινούργια κατοικία πληρώνει αντί γι' αυτά ΦΠΑ, 19% ή 5% στο επιλέξιμο μέρος κύριας κατοικίας, και όχι τέλος μεταβίβασης. Το χαρτόσημο είναι €0 σε συμβόλαια που υπογράφονται από την 1η Ιανουαρίου 2026. Ξεκινήστε με τον υπολογιστή κόστους αγοράς και έπειτα δείτε τη δόση στεγαστικού."),
  "sell": ("Πώληση ή ενοικίαση ακινήτου", "Ο φόρος κεφαλαιουχικών κερδών είναι 20% του κέρδους μετά την αναπροσαρμογή, με μία ισόβια απαλλαγή €30,000, €50,000 ή €150,000. Το ενοίκιο φορολογείται πάνω από το άλλο εισόδημα μετά από έκπτωση 20%, συν ΓεΣΥ 2.65%. Οι δύο υπολογιστές δείχνουν τι μένει μετά τον φόρο."),
  "work": ("Εργασία και διαμονή στην Κύπρο", "Ο καθαρός μισθός εξαρτάται από τις κοινωνικές ασφαλίσεις 8.8% έως €68,904 τον χρόνο το 2026 και €73,008 το 2027, το ΓεΣΥ 2.65% και τις κλίμακες του 2026 από 0% έως 35%. Η φορολογική κατοικία κρίνεται με τον κανόνα των 183 ημερών ή των 60 ημερών, και το καθεστώς non-dom αλλάζει την εισφορά για την άμυνα σε μερίσματα και τόκους, όχι τις κλίμακες φόρου εισοδήματος."),
  "move": ("Μετεγκατάσταση στην Κύπρο ή σύγκριση χωρών", "Συγκρίνετε ένα εισόδημα με τους κανόνες Κύπρου, Πορτογαλίας και ΗΑΕ, ελέγξτε αν δικαιούστε υπηκοότητα και μετρήστε ημέρες Σένγκεν. Οι οδηγοί για αλλοδαπούς καλύπτουν διαμονή, εταιρείες, κρυπτονομίσματα, συμβάσεις αποφυγής διπλής φορολογίας και τη βίζα ψηφιακού νομάδα."),
 },
 "paths_h_calcs": "Υπολογιστές για αυτή την περίπτωση",
 "paths_h_guides": "Οδηγοί για αυτή την περίπτωση",
 "facts_h": "Βασικά νούμερα του 2026",
 "facts": [
  "Φόρος εισοδήματος: 0% έως €22,000, 20% έως €32,000, 25% έως €42,000, 30% έως €72,000, 35% πάνω από αυτό.",
  "Κοινωνικές ασφαλίσεις: 8.8% για τον εργαζόμενο και για τον εργοδότη, σε αποδοχές έως €5,742 τον μήνα, €68,904 τον χρόνο το 2026 και έως €6,084 τον μήνα, €73,008 τον χρόνο το 2027.",
  "ΓεΣΥ: 2.65% για τον εργαζόμενο και 2.90% για τον εργοδότη, σε εισόδημα έως €180,000 τον χρόνο.",
  "Τέλη μεταβίβασης Κτηματολογίου σε μεταπώληση: 3% έως €85,000, 5% έως €170,000, 8% πάνω από αυτό, συνήθως με μείωση 50%.",
  "ΦΠΑ σε νέα κατοικία: 19%, ή 5% σε μέρος κύριας κατοικίας μέσα στα όρια εμβαδού και αξίας.",
  "Χαρτόσημο: €0 σε συμβόλαιο που υπογράφει τουλάχιστον ένα μέρος από την 1η Ιανουαρίου 2026.",
  "Φόρος κεφαλαιουχικών κερδών: 20%, με ισόβιες απαλλαγές €30,000, €50,000 ή €150,000.",
  "Εισφορά για την άμυνα στο ενοίκιο: καταργήθηκε για το 2026. Στα μερίσματα, 5% για κάτοικο με domicile από κέρδη του 2026.",
 ],
 "how_h": "Πώς ελέγχονται τα νούμερα",
 "how": "Οι συντελεστές προέρχονται από το Τμήμα Φορολογίας, τις Υπηρεσίες Κοινωνικών Ασφαλίσεων, το Τμήμα Κτηματολογίου και Χωρομετρίας, το Υπουργείο Εσωτερικών, το Gov.cy και τους νόμους στο CyLaw. Κάθε σελίδα τελειώνει με τις πηγές και την ημερομηνία του τελευταίου ελέγχου, και η συντακτική πολιτική εξηγεί πώς διορθώνονται τα λάθη. Τα αποτελέσματα είναι γενικές πληροφορίες, όχι φορολογική ή νομική συμβουλή.",
},
}
