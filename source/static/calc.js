/* Schengen 90/180 core. Days are whole UTC day numbers (Date.UTC / 86400000).
   A stay is [entryDay, exitDay]; exitDay null means "still inside on the check date".
   Entry and exit days both count as full days (Schengen Borders Code art. 6(1); Commission short-stay calculator). */
(function (root) {
  "use strict";
  var LIMIT = 90, WINDOW = 180;
  function build(stays, checkDay) {
    var set = {};
    for (var i = 0; i < stays.length; i++) {
      var a = stays[i][0], b = stays[i][1] === null || stays[i][1] === undefined ? checkDay : stays[i][1];
      if (a === null || isNaN(a) || isNaN(b) || b < a) continue;
      for (var d = a; d <= b; d++) set[d] = true;
    }
    return set;
  }
  function used(set, day) {
    var n = 0;
    for (var d = day - WINDOW + 1; d <= day; d++) if (set[d]) n++;
    return n;
  }
  function sortedDays(set) {
    return Object.keys(set).map(Number).sort(function (x, y) { return x - y; });
  }
  // First stretch of days on which the window holds more than 90 days, or null.
  function overstay(set) {
    var days = sortedDays(set), first = null, last = null, max = 0;
    for (var i = 0; i < days.length; i++) {
      var n = used(set, days[i]);
      if (n > LIMIT) {
        if (first === null) first = days[i];
        last = days[i];
        if (n > max) max = n;
      } else if (first !== null) break;
    }
    return first === null ? null : { first: first, last: last, max: max };
  }
  // Longest continuous stay that starts on `start`, given the days before `start`.
  function maxStay(set, start) {
    var k = 0;
    for (var j = 0; j < LIMIT; j++) {
      var d = start + j, n = 0;
      for (var x = d - WINDOW + 1; x < start; x++) if (set[x]) n++;
      if (n + j + 1 > LIMIT) break;
      k = j + 1;
    }
    return { days: k, last: k ? start + k - 1 : null };
  }
  // Earliest day >= from on which a stay of at least `need` days is possible.
  function nextStart(set, from, need) {
    for (var e = from; e < from + 400; e++) if (maxStay(set, e).days >= need) return e;
    return null;
  }
  var api = { LIMIT: LIMIT, WINDOW: WINDOW, build: build, used: used, overstay: overstay, maxStay: maxStay, nextStart: nextStart, sortedDays: sortedDays };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  root.MyCyTaxSchengen = api;
})(typeof window !== "undefined" ? window : this);

(function () {
  "use strict";
  var root = typeof document === "undefined" ? null : document.getElementById("calc");
  if (!root) return;
  var kind = root.getAttribute("data-calc");
  var htmlLang = document.documentElement.lang;
  var lang = htmlLang === "ru" || htmlLang === "el" ? htmlLang : "en";
  var T = {
    en: {
      value: "Accepted value (EUR)",
      price: "Price before VAT (EUR)",
      vatYes: "VAT is charged on this purchase",
      vatNo: "VAT is not charged (typical resale)",
      forced: "Seller acquired the property in a forced sale (Parts VI / VIA, Law 9/1965). The 50% reduction does not apply.",
      late: "The contract was not deposited at the Land Registry within six months (DLS leaflet: transfer fees increased by 10%).",
      buyers: "Equal buyers (fees are worked out on each share)",
      yearNew: "At least one party will sign on or after 1 January 2026",
      yearOld: "At least one party signed on or before 31 December 2025",
      area: "Buildable area (m²)",
      home: "Claiming the 5% rate as a primary and permanent residence",
      disability: "Eligible person with a disability (5% on the first 190 m²; the 190 m² ceiling on total area does not apply). Value limits are still applied. Confirm eligibility with the Tax Department.",
      sale: "Sale proceeds (EUR)",
      cost: "Acquisition and improvement cost, before indexation (EUR)",
      ratio: "Official indexation ratio (1 = no uplift). Take the ratio from the Tax Department inflation table. Do not guess it.",
      sellCosts: "Disposal costs not indexed (legal fees, agent, and so on) (EUR)",
      exNone: "No lifetime exemption (company, or allowance already used)",
      exGen: "General individual exemption, €30,000",
      exAgri: "Agricultural land sold by a farmer, €50,000",
      exHome: "Main residence exemption, €150,000",
      used: "Exemption already used in earlier disposals (EUR)",
      rent: "Annual gross rent (EUR)",
      otherInc: "Other taxable income this year, before this rent (EUR)",
      extra: "Other deductible costs of this letting, excluding the 20% statutory deduction (EUR)",
      purchase: "Price paid for the property (EUR)",
      principal: "Loan amount (EUR)",
      rate: "Annual interest rate (%)",
      years: "Term (years)",
      calc: "Calculate",
      result: "Result",
      note: "This is an illustration, not an assessment.",
      perBuyer: "Per buyer",
      fullScale: "Scale before any reduction",
      after: "After the rule selected above",
      band: "Band",
      duty: "Stamp duty",
      zero: "Stamp duty on this document is €0.",
      vat5: "Amount taxed at 5%",
      vat19: "Amount taxed at 19%",
      vatTotal: "VAT",
      ineligible: "On these figures the 5% rate is not available. VAT is 19% of the whole price.",
      notClaimed: "Without a primary-residence claim, VAT is 19% of the whole price.",
      gain: "Gain after indexation and disposal costs",
      exempt: "Exemption applied to this sale",
      taxable: "Taxable gain",
      cgt: "Capital gains tax at 20%",
      grossYield: "Gross yield",
      deduction: "20% statutory deduction",
      rentalProfit: "Rental amount put into the income-tax computation",
      incomeTax: "Income tax caused by that rental amount",
      ghs: "GHS at 2.65% of gross rent (no annual ceiling is applied here)",
      sdc: "Special Defence Contribution on this rent in 2026",
      netYield: "Yield after that income tax and GHS",
      monthly: "Monthly payment",
      totalPay: "Total paid over the term",
      interest: "Of which interest",
      schedule: "The payment assumes a fixed rate and a fully amortising loan, with no fees.",
      salary: "Other taxable income, apart from these dividends and this interest (EUR)",
      dividend: "Dividends (EUR)",
      interestAmt: "Interest (EUR)",
      profitNew: "Dividends are out of 2026 profits (domiciled rate 5%)",
      profitOld: "Dividends are from a Cyprus company, out of profits up to 2025, received by 31 December 2031 (domiciled rate 17%)",
      lowInc: "Total income is under €12,000, so domiciled interest is at 3% rather than 17%",
      nondomCol: "Not domiciled",
      domCol: "Domiciled",
      itax: "Income tax on the other income",
      sdcDiv: "Defence contribution on the dividends",
      sdcInt: "Defence contribution on the interest",
      totalTax: "Income tax plus those two contributions",
      sameBands: "The income-tax bands do not change with domicile.",
      profit: "Profit before this comparison (EUR)",
      shNon: "The shareholder is not domiciled",
      shDom: "The shareholder is domiciled, and the dividend is out of profits from 2026 onwards",
      seYear: "Year",
      seYear2026: "2026 (contribution year 5 January 2026 to 3 January 2027)",
      seYear2027: "2027 (contribution year 4 January 2027 to 2 January 2028)",
      seCat: "Self-employed occupational category (Social Insurance Services, {year})",
      seYearLine: "Year used",
      y2027: " For 2027 the Social Insurance Services tables give new weekly amounts (category 16 minimum €514.62, ceiling €1,404) and keep 16.6%, GESY 4% and the 0.5% HRDA levy. No official 2027 change to the income-tax bands, the 15% corporate tax, the 5% defence contribution on dividends or the GESY rates was published when this page was checked, so the 2026 figures are used for 2027.",
      seWeekly: "Weekly insurable earnings accepted by Social Insurance Services (EUR). Leave blank to use the category minimum.",
      seLower: "Social Insurance Services accepted actual earnings below the category minimum",
      cit: "Corporate tax at 15%",
      afterCit: "Paid out as a dividend after that corporate tax",
      coGesy: "GESY on the dividend at 2.65% (income earner)",
      coSi: "Social Insurance on the dividend",
      coTotal: "Company route: tax, defence contribution and GESY",
      seIns: "Self-employed weekly insurable earnings used",
      seSi: "Self-employed Social Insurance at 16.6%",
      seHrda: "Self-employed Human Resource Development levy at 0.5%",
      seGesy: "Self-employed GESY at 4%",
      seDed: "Social Insurance and GESY deducted before income tax (up to 1/5 of the profit)",
      seTax: "Self-employed income tax after that deduction",
      seTotal: "Self-employed route: income tax, Social Insurance, HRDA and GESY",
      notSi: "{year}: the company line assumes the whole after-tax profit is paid as a dividend and that no salary is drawn. A salary would add employee and employer contributions. Income tax on the self-employed profit is reduced by Social Insurance and GESY, together up to one fifth of the profit, as the Income Tax Law allows. The 0.5% HRDA levy is not deducted, because the official pages checked do not say a self-employed person can deduct it. Expenses are not included.{y2027}",
      resale: "Resale: no VAT, transfer fees apply",
      newbuild: "New build: VAT is charged, so transfer fees are nil",
      vatPart: "VAT",
      transferPart: "Transfer fees",
      stampPart: "Stamp duty",
      purchaseTotal: "Those three together",
      notFees: "Lawyer, agent and local charges are not included.",
      incomeCmp: "Taxable income, or Portuguese rendimento coletável (EUR)",
      profitCmp: "Company profit (EUR)",
      uaeBand: "Euro amount of the UAE 0% band (AED 375,000). Use 0 to charge 9% on the whole profit.",
      otherRate: "A flat rate you supply for another country (%). Use 0 to skip it.",
      cyPerson: "Cyprus income tax",
      ptPerson: "Portugal income tax, mainland 2026 scale",
      uaePerson: "UAE personal income tax",
      otherPerson: "Tax at the rate you typed",
      cyCo: "Cyprus corporate tax at 15%",
      mtCo: "Malta corporate tax at 35%, no refund",
      ptCo: "Portugal corporate tax at 19%, mainland",
      grCo: "Greece corporate tax at 22%",
      uaeCo: "UAE corporate tax",
      compareNote: "Malta’s 2026 personal bands and the Greek personal scale are not calculated. Social insurance is not included.",
      consult: "Want an exact calculation for your property? Get a free consultation",
      consultWork: "Need help with self-employment, a company or relocation? Send a request"
    },
    el: {
      value: "Αποδεκτή αξία (EUR)",
      price: "Τιμή πριν τον ΦΠΑ (EUR)",
      vatYes: "Επιβάλλεται ΦΠΑ σε αυτή την αγορά",
      vatNo: "Δεν επιβάλλεται ΦΠΑ (συνήθης μεταπώληση)",
      forced: "Ο πωλητής απέκτησε το ακίνητο σε αναγκαστική πώληση (Μέρη VI / VIA, Νόμος 9/1965). Η μείωση 50% δεν εφαρμόζεται.",
      late: "Το συμβόλαιο δεν κατατέθηκε στο Κτηματολόγιο μέσα σε έξι μήνες (φυλλάδιο Κτηματολογίου: τα τέλη αυξάνονται κατά 10%).",
      buyers: "Ίσοι αγοραστές (τα τέλη υπολογίζονται στο μερίδιο του καθενός)",
      yearNew: "Τουλάχιστον ένα μέρος θα υπογράψει την 1η Ιανουαρίου 2026 ή αργότερα",
      yearOld: "Τουλάχιστον ένα μέρος υπέγραψε έως τις 31 Δεκεμβρίου 2025",
      area: "Δομήσιμο εμβαδόν (τ.μ.)",
      home: "Αίτηση συντελεστή 5% ως κύρια και μόνιμη κατοικία",
      disability: "Δικαιούχο άτομο με αναπηρία (5% στα πρώτα 190 τ.μ.· το όριο συνολικού εμβαδού 190 τ.μ. δεν ισχύει). Τα όρια αξίας εφαρμόζονται ακόμη. Επιβεβαιώστε το δικαίωμα στο Τμήμα Φορολογίας.",
      sale: "Έσοδα πώλησης (EUR)",
      cost: "Κόστος απόκτησης και βελτιώσεων, πριν την τιμαριθμική αναπροσαρμογή (EUR)",
      ratio: "Επίσημος λόγος τιμαριθμικής αναπροσαρμογής (1 = χωρίς προσαύξηση). Πάρτε τον από τον πίνακα πληθωρισμού του Τμήματος Φορολογίας. Μην τον μαντέψετε.",
      sellCosts: "Έξοδα διάθεσης χωρίς τιμαριθμική αναπροσαρμογή (δικηγόρος, μεσίτης κ.λπ.) (EUR)",
      exNone: "Χωρίς ισόβια απαλλαγή (εταιρεία, ή η απαλλαγή έχει ήδη χρησιμοποιηθεί)",
      exGen: "Γενική απαλλαγή φυσικού προσώπου, €30.000",
      exAgri: "Γεωργική γη που πωλεί γεωργός, €50.000",
      exHome: "Απαλλαγή κύριας κατοικίας, €150.000",
      used: "Απαλλαγή που έχει ήδη χρησιμοποιηθεί σε προηγούμενες διαθέσεις (EUR)",
      rent: "Ετήσιο ακαθάριστο ενοίκιο (EUR)",
      otherInc: "Άλλο φορολογητέο εισόδημα φέτος, πριν από αυτό το ενοίκιο (EUR)",
      extra: "Άλλα εκπιπτόμενα έξοδα αυτής της μίσθωσης, χωρίς τη νόμιμη έκπτωση 20% (EUR)",
      purchase: "Τιμή που πληρώθηκε για το ακίνητο (EUR)",
      principal: "Ποσό δανείου (EUR)",
      rate: "Ετήσιο επιτόκιο (%)",
      years: "Διάρκεια (έτη)",
      calc: "Υπολογισμός",
      result: "Αποτέλεσμα",
      note: "Αυτό είναι παράδειγμα, όχι βεβαίωση αρχής.",
      perBuyer: "Ανά αγοραστή",
      fullScale: "Κλίμακα πριν από μείωση",
      after: "Μετά τον κανόνα που επιλέξατε",
      band: "Κλιμάκιο",
      duty: "Χαρτόσημο",
      zero: "Το χαρτόσημο αυτού του εγγράφου είναι €0.",
      vat5: "Ποσό με 5%",
      vat19: "Ποσό με 19%",
      vatTotal: "ΦΠΑ",
      ineligible: "Με αυτά τα νούμερα ο συντελεστής 5% δεν είναι διαθέσιμος. Ο ΦΠΑ είναι 19% σε όλη την τιμή.",
      notClaimed: "Χωρίς αίτηση κύριας κατοικίας, ο ΦΠΑ είναι 19% σε όλη την τιμή.",
      gain: "Κέρδος μετά την τιμαριθμική αναπροσαρμογή και τα έξοδα διάθεσης",
      exempt: "Απαλλαγή που εφαρμόστηκε σε αυτή την πώληση",
      taxable: "Φορολογητέο κέρδος",
      cgt: "Φόρος κεφαλαιουχικών κερδών 20%",
      grossYield: "Μικτή απόδοση",
      deduction: "Νόμιμη έκπτωση 20%",
      rentalProfit: "Ποσό ενοικίου που μπαίνει στον υπολογισμό φόρου εισοδήματος",
      incomeTax: "Φόρος εισοδήματος που προκαλεί αυτό το ποσό",
      ghs: "ΓεΣΥ 2,65% επί του ακαθάριστου ενοικίου (δεν εφαρμόζεται ετήσιο ανώτατο εδώ)",
      sdc: "Έκτακτη εισφορά για την άμυνα σε αυτό το ενοίκιο το 2026",
      netYield: "Απόδοση μετά από αυτόν τον φόρο εισοδήματος και τη ΓεΣΥ",
      monthly: "Μηνιαία δόση",
      totalPay: "Σύνολο στη διάρκεια",
      interest: "Από αυτά, τόκοι",
      schedule: "Η δόση υποθέτει σταθερό επιτόκιο και πλήρη χρεολυσία, χωρίς έξοδα.",
      salary: "Άλλο φορολογητέο εισόδημα, εκτός από αυτά τα μερίσματα και αυτούς τους τόκους (EUR)",
      dividend: "Μερίσματα (EUR)",
      interestAmt: "Τόκοι (EUR)",
      profitNew: "Τα μερίσματα είναι από κέρδη του 2026 (συντελεστής με κατοικία 5%)",
      profitOld: "Τα μερίσματα είναι από κυπριακή εταιρεία, από κέρδη έως το 2025, εισπραχθέντα έως τις 31 Δεκεμβρίου 2031 (συντελεστής με κατοικία 17%)",
      lowInc: "Το συνολικό εισόδημα είναι κάτω από €12.000, οπότε οι τόκοι με κατοικία είναι στο 3% και όχι στο 17%",
      nondomCol: "Χωρίς κατοικία",
      domCol: "Με κατοικία",
      itax: "Φόρος εισοδήματος στο άλλο εισόδημα",
      sdcDiv: "Έκτακτη εισφορά στα μερίσματα",
      sdcInt: "Έκτακτη εισφορά στους τόκους",
      totalTax: "Φόρος εισοδήματος συν τις δύο εισφορές",
      sameBands: "Οι κλίμακες φόρου εισοδήματος δεν αλλάζουν με την κατοικία.",
      profit: "Κέρδος πριν από αυτή τη σύγκριση (EUR)",
      shNon: "Ο μέτοχος δεν έχει κατοικία",
      shDom: "Ο μέτοχος έχει κατοικία, και το μέρισμα είναι από κέρδη του 2026 ή μεταγενέστερα",
      seYear: "Έτος",
      seYear2026: "2026 (έτος εισφορών 5 Ιανουαρίου 2026 έως 3 Ιανουαρίου 2027)",
      seYear2027: "2027 (έτος εισφορών 4 Ιανουαρίου 2027 έως 2 Ιανουαρίου 2028)",
      seCat: "Επαγγελματική κατηγορία αυτοτελώς εργαζομένου (Υπηρεσίες Κοινωνικών Ασφαλίσεων, {year})",
      seYearLine: "Έτος που χρησιμοποιήθηκε",
      y2027: " Για το 2027 οι πίνακες των Υπηρεσιών Κοινωνικών Ασφαλίσεων δίνουν νέα εβδομαδιαία ποσά (ελάχιστο κατηγορίας 16 €514,62, ανώτατο €1.404) και διατηρούν 16,6%, ΓεΣΥ 4% και τέλος ΑνΑΔ 0,5%. Όταν ελέγχθηκε η σελίδα, δεν είχε δημοσιευθεί επίσημη αλλαγή για το 2027 στις κλίμακες φόρου εισοδήματος, στον εταιρικό φόρο 15%, στην έκτακτη εισφορά 5% στα μερίσματα ή στους συντελεστές ΓεΣΥ, γι' αυτό για το 2027 χρησιμοποιούνται τα ποσά του 2026.",
      seWeekly: "Εβδομαδιαίες ασφαλιστέες αποδοχές που δέχθηκαν οι Υπηρεσίες Κοινωνικών Ασφαλίσεων (EUR). Αφήστε κενό για το ελάχιστο της κατηγορίας.",
      seLower: "Οι Υπηρεσίες Κοινωνικών Ασφαλίσεων δέχθηκαν πραγματικές αποδοχές κάτω από το ελάχιστο της κατηγορίας",
      cit: "Εταιρικός φόρος 15%",
      afterCit: "Πληρώνεται ως μέρισμα μετά από αυτόν τον εταιρικό φόρο",
      coGesy: "ΓεΣΥ στο μέρισμα 2,65% (εισοδηματίας)",
      coSi: "Κοινωνικές ασφαλίσεις στο μέρισμα",
      coTotal: "Οδός εταιρείας: φόρος, εισφορά άμυνας και ΓεΣΥ",
      seIns: "Εβδομαδιαίες ασφαλιστέες αποδοχές αυτοτελώς εργαζομένου που χρησιμοποιήθηκαν",
      seSi: "Κοινωνικές ασφαλίσεις αυτοτελώς εργαζομένου 16,6%",
      seHrda: "Τέλος Αρχής Ανάπτυξης Ανθρώπινου Δυναμικού αυτοτελώς εργαζομένου 0,5%",
      seGesy: "ΓεΣΥ αυτοτελώς εργαζομένου 4%",
      seDed: "Κοινωνικές Ασφαλίσεις και ΓεΣΥ που εκπίπτουν πριν από τον φόρο εισοδήματος (έως 1/5 του κέρδους)",
      seTax: "Φόρος εισοδήματος αυτοτελώς εργαζομένου μετά από αυτή την έκπτωση",
      seTotal: "Οδός αυτοτελώς εργαζομένου: φόρος εισοδήματος, κοινωνικές ασφαλίσεις, ΑνΑΔ και ΓεΣΥ",
      notSi: "{year}: η γραμμή της εταιρείας υποθέτει ότι όλο το κέρδος μετά τον φόρο πληρώνεται ως μέρισμα και ότι δεν λαμβάνεται μισθός. Μισθός θα πρόσθετε εισφορές εργοδοτουμένου και εργοδότη. Ο φόρος εισοδήματος στο κέρδος του αυτοτελώς εργαζομένου μειώνεται με τις Κοινωνικές Ασφαλίσεις και το ΓεΣΥ, μαζί έως το ένα πέμπτο του κέρδους, όπως επιτρέπει ο περί Φορολογίας του Εισοδήματος Νόμος. Το τέλος ΑνΑΔ 0,5% δεν εκπίπτει, γιατί οι επίσημες σελίδες που ελέγχθηκαν δεν αναφέρουν ότι ο αυτοτελώς εργαζόμενος μπορεί να το εκπέσει. Έξοδα δεν περιλαμβάνονται.{y2027}",
      resale: "Μεταπώληση: χωρίς ΦΠΑ, ισχύουν τέλη μεταβίβασης",
      newbuild: "Νέα οικοδομή: επιβάλλεται ΦΠΑ, οπότε τα τέλη μεταβίβασης είναι μηδέν",
      vatPart: "ΦΠΑ",
      transferPart: "Τέλη μεταβίβασης",
      stampPart: "Χαρτόσημο",
      purchaseTotal: "Τα τρία μαζί",
      notFees: "Δικηγόρος, μεσίτης και τοπικά τέλη δεν περιλαμβάνονται.",
      incomeCmp: "Φορολογητέο εισόδημα, ή πορτογαλικό rendimento coletável (EUR)",
      profitCmp: "Κέρδος εταιρείας (EUR)",
      uaeBand: "Ποσό σε ευρώ της μηδενικής ζώνης ΗΑΕ (375.000 ντιρχάμ). Βάλτε 0 για 9% σε όλο το κέρδος.",
      otherRate: "Ενιαίος συντελεστής που δίνετε εσείς για άλλη χώρα (%). Βάλτε 0 για να παραλειφθεί.",
      cyPerson: "Φόρος εισοδήματος Κύπρου",
      ptPerson: "Φόρος εισοδήματος Πορτογαλίας, κλίμακα ηπειρωτικής χώρας 2026",
      uaePerson: "Φόρος εισοδήματος φυσικού προσώπου ΗΑΕ",
      otherPerson: "Φόρος με τον συντελεστή που πληκτρολογήσατε",
      cyCo: "Εταιρικός φόρος Κύπρου 15%",
      mtCo: "Εταιρικός φόρος Μάλτας 35%, χωρίς επιστροφή",
      ptCo: "Εταιρικός φόρος Πορτογαλίας 19%, ηπειρωτική χώρα",
      grCo: "Εταιρικός φόρος Ελλάδας 22%",
      uaeCo: "Εταιρικός φόρος ΗΑΕ",
      compareNote: "Οι προσωπικές κλίμακες της Μάλτας για το 2026 και η προσωπική κλίμακα της Ελλάδας δεν υπολογίζονται. Οι κοινωνικές ασφαλίσεις δεν περιλαμβάνονται.",
      consult: "Θέλετε ακριβή υπολογισμό για το ακίνητό σας; Ζητήστε δωρεάν συμβουλή",
      consultWork: "Χρειάζεστε βοήθεια για αυτοεργοδότηση, εταιρεία ή μετεγκατάσταση; Στείλτε αίτημα"
    },
    ru: {
      value: "Принятая стоимость (EUR)",
      price: "Цена без НДС (EUR)",
      vatYes: "С этой покупки взимается НДС",
      vatNo: "НДС не взимается (обычная вторичная продажа)",
      forced: "Продавец приобрёл объект на принудительной продаже (части VI / VIA закона 9/1965). Скидка 50% не применяется.",
      late: "Договор не сдан в Земельный кадастр в течение шести месяцев (по буклету DLS сбор увеличивается на 10%).",
      buyers: "Покупателей с равными долями (сбор считается с доли каждого)",
      yearNew: "Хотя бы одна сторона подпишет 1 января 2026 или позже",
      yearOld: "Хотя бы одна сторона подписала не позднее 31 декабря 2025",
      area: "Площадь застройки (м²)",
      home: "Заявляется ставка 5% для основного и постоянного жилья",
      disability: "Заявитель с инвалидностью (5% на первые 190 м²; потолок общей площади 190 м² не применяется). Пределы стоимости всё равно учитываются. Право нужно подтвердить в Налоговом департаменте.",
      sale: "Выручка от продажи (EUR)",
      cost: "Стоимость приобретения и улучшений до индексации (EUR)",
      ratio: "Официальный коэффициент индексации (1 = без надбавки). Возьмите его из таблицы инфляции Налогового департамента. Не подставляйте наугад.",
      sellCosts: "Расходы на продажу без индексации (юрист, агент и т. п.) (EUR)",
      exNone: "Без пожизненного вычета (компания или вычет уже использован)",
      exGen: "Общий вычет для физического лица, €30 000",
      exAgri: "Сельхозземля, проданная фермером, €50 000",
      exHome: "Вычет для основного жилья, €150 000",
      used: "Вычет, уже использованный по прошлым сделкам (EUR)",
      rent: "Годовая валовая аренда (EUR)",
      otherInc: "Другой налогооблагаемый доход за год, без этой аренды (EUR)",
      extra: "Другие вычитаемые расходы по этой сдаче, без уставных 20% (EUR)",
      purchase: "Цена, уплаченная за объект (EUR)",
      principal: "Сумма кредита (EUR)",
      rate: "Годовая ставка (%)",
      years: "Срок (лет)",
      calc: "Рассчитать",
      result: "Результат",
      note: "Это иллюстрация, а не расчёт ведомства.",
      perBuyer: "На покупателя",
      fullScale: "Шкала до снижения",
      after: "После выбранного правила",
      band: "Диапазон",
      duty: "Гербовый сбор",
      zero: "Гербовый сбор по этому документу — €0.",
      vat5: "Сумма по ставке 5%",
      vat19: "Сумма по ставке 19%",
      vatTotal: "НДС",
      ineligible: "При таких цифрах ставка 5% недоступна. НДС — 19% со всей цены.",
      notClaimed: "Без заявления об основном жилье НДС — 19% со всей цены.",
      gain: "Прирост после индексации и расходов на продажу",
      exempt: "Вычет, применённый к этой продаже",
      taxable: "Облагаемый прирост",
      cgt: "Налог на прирост капитала по ставке 20%",
      grossYield: "Валовая доходность",
      deduction: "Уставный вычет 20%",
      rentalProfit: "Арендная сумма, включённая в подоходный налог",
      incomeTax: "Подоходный налог, вызванный этой суммой",
      ghs: "ГЕСИ 2,65% с валовой аренды (годовой потолок здесь не применяется)",
      sdc: "Сбор на оборону с этой аренды в 2026 году",
      netYield: "Доходность после этого подоходного налога и ГЕСИ",
      monthly: "Ежемесячный платёж",
      totalPay: "Всего за срок",
      interest: "Из них проценты",
      schedule: "Платёж рассчитан при фиксированной ставке и полном погашении, без комиссий банка.",
      salary: "Другой налогооблагаемый доход, кроме этих дивидендов и этих процентов (EUR)",
      dividend: "Дивиденды (EUR)",
      interestAmt: "Проценты (EUR)",
      profitNew: "Дивиденды из прибыли 2026 года (ставка для лица с домицилем 5%)",
      profitOld: "Дивиденды кипрской компании из прибыли по 2025 год, полученные до 31 декабря 2031 года (ставка для лица с домицилем 17%)",
      lowInc: "Весь доход ниже €12 000, поэтому проценты лица с домицилем — по 3%, а не по 17%",
      nondomCol: "Без домициля",
      domCol: "С домицилем",
      itax: "Подоходный налог с другого дохода",
      sdcDiv: "Взнос на оборону с дивидендов",
      sdcInt: "Взнос на оборону с процентов",
      totalTax: "Подоходный налог плюс эти два взноса",
      sameBands: "Шкалы подоходного налога от домициля не меняются.",
      profit: "Прибыль до этого сравнения (EUR)",
      shNon: "У акционера нет домициля",
      shDom: "У акционера есть домициль, и дивиденд из прибыли 2026 года или позже",
      seYear: "Год",
      seYear2026: "2026 (год взносов с 5 января 2026 по 3 января 2027)",
      seYear2027: "2027 (год взносов с 4 января 2027 по 2 января 2028)",
      seCat: "Профессиональная категория самозанятого (Службы социального страхования, {year})",
      seYearLine: "Использованный год",
      y2027: " На 2027 год таблицы Служб социального страхования дают новые недельные суммы (минимум категории 16 — €514,62, потолок — €1 404) и сохраняют 16,6%, ГЕСИ 4% и сбор HRDA 0,5%. На момент проверки страницы официальных изменений на 2027 год в шкалах подоходного налога, корпоративном налоге 15%, взносе на оборону 5% с дивидендов и ставках ГЕСИ опубликовано не было, поэтому для 2027 года используются значения 2026 года.",
      seWeekly: "Недельный страхуемый доход, принятый Службами социального страхования (EUR). Оставьте пустым, чтобы взять минимум категории.",
      seLower: "Службы социального страхования приняли фактический доход ниже минимума категории",
      cit: "Корпоративный налог 15%",
      afterCit: "Выплачивается дивидендом после этого корпоративного налога",
      coGesy: "ГЕСИ с дивиденда 2,65% (лицо с доходом)",
      coSi: "Социальное страхование с дивиденда",
      coTotal: "Путь компании: налог, взнос на оборону и ГЕСИ",
      seIns: "Использованный недельный страхуемый доход самозанятого",
      seSi: "Социальное страхование самозанятого 16,6%",
      seHrda: "Сбор Управления развития человеческих ресурсов самозанятого 0,5%",
      seGesy: "ГЕСИ самозанятого 4%",
      seDed: "Соцстрахование и ГЕСИ, вычитаемые до подоходного налога (не больше 1/5 прибыли)",
      seTax: "Подоходный налог самозанятого после этого вычета",
      seTotal: "Путь самозанятого: подоходный налог, соцстрахование, HRDA и ГЕСИ",
      notSi: "{year}: строка компании предполагает, что вся прибыль после налога выплачена дивидендом и зарплата не снимается. Зарплата добавила бы взносы работника и работодателя. Подоходный налог с прибыли самозанятого уменьшается на соцстрахование и ГЕСИ, вместе не больше одной пятой прибыли, как разрешает закон о подоходном налоге. Сбор HRDA 0,5% не вычитается, потому что на проверенных официальных страницах не сказано, что самозанятый может его вычесть. Расходы не включены.{y2027}",
      resale: "Вторичная продажа: без НДС, сборы за переход есть",
      newbuild: "Новостройка: НДС взимается, поэтому сборы за переход равны нулю",
      vatPart: "НДС",
      transferPart: "Сборы за переход",
      stampPart: "Гербовый сбор",
      purchaseTotal: "Эти три вместе",
      notFees: "Юрист, агент и местные сборы не включены.",
      incomeCmp: "Налогооблагаемый доход или португальский rendimento coletável (EUR)",
      profitCmp: "Прибыль компании (EUR)",
      uaeBand: "Сумма в евро нулевой полосы ОАЭ (375 000 дирхамов). Поставьте 0, чтобы взять 9% со всей прибыли.",
      otherRate: "Плоская ставка, которую вы задаёте для другой страны (%). Поставьте 0, чтобы пропустить.",
      cyPerson: "Подоходный налог Кипра",
      ptPerson: "Подоходный налог Португалии, шкала материка 2026 года",
      uaePerson: "Подоходный налог физического лица в ОАЭ",
      otherPerson: "Налог по ставке, которую вы ввели",
      cyCo: "Корпоративный налог Кипра 15%",
      mtCo: "Корпоративный налог Мальты 35%, без возврата",
      ptCo: "Корпоративный налог Португалии 19%, материк",
      grCo: "Корпоративный налог Греции 22%",
      uaeCo: "Корпоративный налог ОАЭ",
      compareNote: "Личные шкалы Мальты на 2026 год и личная шкала Греции не считаются. Социальное страхование не включено.",
      consult: "Нужен точный расчёт по вашему объекту? Получите бесплатную консультацию",
      consultWork: "Нужна помощь с самозанятостью, компанией или переездом? Отправьте запрос"
    }
  }[lang];
  var TX = {
    en: {
      gross: "Gross monthly salary (EUR)", pays: "Salaries per year", pay12: "12 salaries", pay13: "13 salaries (13th salary)",
      ex50: "50% exemption, Article 8(23A): employment income above €55,000 and first employment in Cyprus after being non-resident",
      grossYear: "Gross pay a year", siEe: "Social Insurance 8.8% ({year} cap {cap})", salYearLine: "Year used", gesyEe: "GeSY 2.65%", deduct: "Contributions deducted (max 1/5)",
      exempt50: "50% exemption", taxable: "Taxable income", itaxY: "Income tax a year", netY: "Net pay a year", netM: "Net pay a month (÷ 12)",
      netPer: "Net pay per salary", effRate: "Total deductions, share of gross", employer: "Employer's cost a year (SI 8.8%, GeSY 2.9%, cohesion 2%, redundancy 1.2%, HRDA 0.5%)",
      salaryNote: "{year}: income-tax bands from Law 244(I)/2025, which apply from tax year 2026. The Social Insurance ceiling is €68,904 a year in 2026 and €73,008 a year in 2027 (12 × the official monthly ceiling of €6,084). GeSY keeps its own cap of €180,000 a year. No official 2027 change to the income-tax bands or the GeSY rates and cap was published when this page was checked on 24 December 2026, so the 2026 figures are used for 2027. Family deductions and the holiday fund are not included.",
      year: "Tax year", trips: "Trips abroad (left Cyprus → came back)", left: "Left Cyprus", back: "Came back",
      addTrip: "Add a trip", remove: "Remove", emptyHint: "Leave “Left Cyprus” empty if you were abroad on 1 January, and “Came back” empty if you are still abroad on 31 December.",
      c60a: "(a) I did not stay in any other single country for more than 183 days in total this year",
      c60b: "(b) I am not tax resident in any other country this year",
      c60d: "(d) I work, run a business, or am a director of a Cyprus tax resident company, and this did not end before 31 December",
      c60e: "(e) I keep a permanent home in Cyprus (owned or rented)",
      daysIn: "Days in Cyprus", daysOut: "Days outside Cyprus", daysYear: "Days in the year",
      r183: "183-day rule (more than 183 days)", r60: "60-day rule (at least 60 days + conditions)", met: "Met", notMet: "Not met",
      verdictYes183: "Likely Cyprus tax resident under the 183-day rule.", verdictYes60: "Likely Cyprus tax resident under the 60-day rule.",
      verdictNo: "Neither rule is met on these dates and answers.", need: "Days still needed for 184", saved: "Your trips are saved in this browser only."
    },
    ru: {
      gross: "Зарплата брутто в месяц (EUR)", pays: "Зарплат в году", pay12: "12 зарплат", pay13: "13 зарплат (13-я зарплата)",
      ex50: "Освобождение 50%, статья 8(23A): доход от работы свыше €55 000 и первая работа на Кипре после периода нерезидентства",
      grossYear: "Брутто за год", siEe: "Соцстрахование 8,8% (потолок {year} года {cap})", salYearLine: "Год расчёта", gesyEe: "ГЕСИ 2,65%", deduct: "Вычет взносов (не больше 1/5)",
      exempt50: "Освобождение 50%", taxable: "Налогооблагаемый доход", itaxY: "Подоходный налог за год", netY: "На руки за год", netM: "На руки в месяц (÷ 12)",
      netPer: "На руки с одной зарплаты", effRate: "Все удержания, доля от брутто", employer: "Расходы работодателя за год (соцстрах 8,8%, ГЕСИ 2,9%, фонд сплочённости 2%, фонд сокращений 1,2%, HRDA 0,5%)",
      salaryNote: "{year}: шкала подоходного налога по закону 244(I)/2025, действующая с 2026 налогового года. Потолок соцстрахования — €68 904 в год в 2026 году и €73 008 в год в 2027 году (12 × официальный месячный потолок €6 084). У ГЕСИ свой потолок — €180 000 в год. На 24 декабря 2026 года, когда проверялась страница, официальных изменений на 2027 год в шкале подоходного налога и в ставках и потолке ГЕСИ опубликовано не было, поэтому для 2027 года используются значения 2026 года. Семейные вычеты и фонд отпусков не учтены.",
      year: "Налоговый год", trips: "Поездки за границу (выезд с Кипра → возвращение)", left: "Выезд с Кипра", back: "Возвращение",
      addTrip: "Добавить поездку", remove: "Удалить", emptyHint: "Оставьте «Выезд» пустым, если 1 января вы были за границей, и «Возвращение» пустым, если 31 декабря вы ещё за границей.",
      c60a: "(a) Я не находился(ась) ни в одной другой стране больше 183 дней в сумме за этот год",
      c60b: "(b) Я не налоговый резидент другой страны в этом году",
      c60d: "(d) Я работаю, веду бизнес или директор кипрской компании-резидента, и это не прекратилось до 31 декабря",
      c60e: "(e) У меня есть постоянное жильё на Кипре (своё или арендованное)",
      daysIn: "Дней на Кипре", daysOut: "Дней вне Кипра", daysYear: "Дней в году",
      r183: "Правило 183 дней (больше 183 дней)", r60: "Правило 60 дней (не меньше 60 дней + условия)", met: "Выполнено", notMet: "Не выполнено",
      verdictYes183: "Скорее всего, вы налоговый резидент Кипра по правилу 183 дней.", verdictYes60: "Скорее всего, вы налоговый резидент Кипра по правилу 60 дней.",
      verdictNo: "По этим датам и ответам ни одно правило не выполнено.", need: "Сколько дней не хватает до 184", saved: "Поездки сохраняются только в этом браузере."
    },
    el: {
      gross: "Μικτός μηνιαίος μισθός (EUR)", pays: "Μισθοί τον χρόνο", pay12: "12 μισθοί", pay13: "13 μισθοί (13ος μισθός)",
      ex50: "Απαλλαγή 50%, άρθρο 8(23A): εισόδημα από εργασία πάνω από €55.000 και πρώτη εργασία στην Κύπρο μετά από περίοδο μη κατοικίας",
      grossYear: "Μικτά τον χρόνο", siEe: "Κοινωνικές Ασφαλίσεις 8,8% (όριο {year} {cap})", salYearLine: "Έτος υπολογισμού", gesyEe: "ΓεΣΥ 2,65%", deduct: "Έκπτωση εισφορών (έως 1/5)",
      exempt50: "Απαλλαγή 50%", taxable: "Φορολογητέο εισόδημα", itaxY: "Φόρος εισοδήματος τον χρόνο", netY: "Καθαρά τον χρόνο", netM: "Καθαρά τον μήνα (÷ 12)",
      netPer: "Καθαρά ανά μισθό", effRate: "Συνολικές κρατήσεις, ποσοστό του μικτού", employer: "Κόστος εργοδότη τον χρόνο (ΚΑ 8,8%, ΓεΣΥ 2,9%, Συνοχή 2%, Πλεονάζον 1,2%, ΑνΑΔ 0,5%)",
      salaryNote: "{year}: κλίμακα φόρου εισοδήματος από τον Νόμο 244(I)/2025, που ισχύει από το φορολογικό έτος 2026. Το όριο Κοινωνικών Ασφαλίσεων είναι €68.904 τον χρόνο το 2026 και €73.008 τον χρόνο το 2027 (12 × το επίσημο μηνιαίο όριο των €6.084). Το ΓεΣΥ έχει δικό του όριο €180.000 τον χρόνο. Στις 24 Δεκεμβρίου 2026, όταν ελέγχθηκε η σελίδα, δεν είχε δημοσιευθεί επίσημη αλλαγή για το 2027 στην κλίμακα φόρου εισοδήματος ή στους συντελεστές και το όριο του ΓεΣΥ, γι' αυτό για το 2027 χρησιμοποιούνται τα ποσά του 2026. Οι οικογενειακές εκπτώσεις και το Ταμείο Αδειών δεν περιλαμβάνονται.",
      year: "Φορολογικό έτος", trips: "Ταξίδια στο εξωτερικό (αναχώρηση → επιστροφή)", left: "Αναχώρηση από Κύπρο", back: "Επιστροφή",
      addTrip: "Προσθήκη ταξιδιού", remove: "Αφαίρεση", emptyHint: "Αφήστε κενή την «Αναχώρηση» αν την 1η Ιανουαρίου ήσασταν στο εξωτερικό, και την «Επιστροφή» αν στις 31 Δεκεμβρίου είστε ακόμη έξω.",
      c60a: "(α) Δεν έμεινα σε κανένα άλλο κράτος πάνω από 183 ημέρες συνολικά φέτος",
      c60b: "(β) Δεν είμαι φορολογικός κάτοικος άλλου κράτους φέτος",
      c60d: "(δ) Εργάζομαι, ασκώ επιχείρηση ή είμαι διευθυντής εταιρείας κατοίκου Κύπρου, και αυτό δεν τερματίστηκε πριν τις 31 Δεκεμβρίου",
      c60e: "(ε) Διατηρώ μόνιμη κατοικία στην Κύπρο (ιδιόκτητη ή ενοικιαζόμενη)",
      daysIn: "Ημέρες στην Κύπρο", daysOut: "Ημέρες εκτός Κύπρου", daysYear: "Ημέρες του έτους",
      r183: "Κανόνας 183 ημερών (πάνω από 183)", r60: "Κανόνας 60 ημερών (τουλάχιστον 60 + όροι)", met: "Πληρείται", notMet: "Δεν πληρείται",
      verdictYes183: "Πιθανότατα φορολογικός κάτοικος Κύπρου με τον κανόνα των 183 ημερών.", verdictYes60: "Πιθανότατα φορολογικός κάτοικος Κύπρου με τον κανόνα των 60 ημερών.",
      verdictNo: "Με αυτές τις ημερομηνίες και απαντήσεις δεν πληρείται κανένας κανόνας.", need: "Ημέρες που λείπουν για τις 184", saved: "Τα ταξίδια αποθηκεύονται μόνο σε αυτόν τον browser."
    }
  }[lang];
  for (var tk in TX) { if (Object.prototype.hasOwnProperty.call(TX, tk)) T[tk] = TX[tk]; }

  var NT = {
    en: {
      natNote: "A planning estimate from the Ministry of the Interior rules, not a decision on your application.", natRoute: "Route", natStd: "Standard: 7 years of legal residence", natHs3: "Highly qualified employee with Greek B1: 3 years", natHs4: "Highly qualified employee with Greek A2: 4 years",
      natStart: "Legal residence in Cyprus started on", natGap: "Months without legal residence since then", natApp: "Planned application date", natAbs: "Days outside Cyprus in the 12 months before the application",
      natLang: "Greek certificate", natB1: "B1, or a Greek-taught diploma (exempt)", natA2: "A2", natNoLang: "Not yet",
      natExam: "I hold the Cyprus political and social reality exam certificate with at least 60%", natHome: "I can show suitable accommodation and stable, regular income",
      natEarliest: "Earliest application date on residence alone", natEarly: "Legal residence before the 12-month window", natNeed: "Required", natAbsLine: "Days outside Cyprus in the 12 months (limit 90)",
      natLangLine: "Greek language", natExamLine: "Exam certificate (60%)", natHomeLine: "Accommodation and income", natMet: "Met", natNotMet: "Not met",
      natYears: "y", natMonths: "m", natMissing: "Enter the date your legal residence started.",
      natYes: "On these answers the residence, absence, language, exam and means conditions are met for the planned date. Good character, intention to reside and the documents are decided by the authority.",
      natNo: "On these answers at least one condition is not met for the planned date. The earliest date on residence alone is shown above."
    },
    ru: {
      natNote: "Ориентировочный расчёт по правилам Министерства внутренних дел, а не решение по вашему заявлению.", natRoute: "Путь", natStd: "Обычный: 7 лет законного проживания", natHs3: "Высококвалифицированный сотрудник с греческим B1: 3 года", natHs4: "Высококвалифицированный сотрудник с греческим A2: 4 года",
      natStart: "Законное проживание на Кипре началось", natGap: "Месяцев без законного проживания с тех пор", natApp: "Планируемая дата подачи", natAbs: "Дней вне Кипра за 12 месяцев до подачи",
      natLang: "Сертификат по греческому", natB1: "B1 или диплом с обучением на греческом (освобождение)", natA2: "A2", natNoLang: "Пока нет",
      natExam: "У меня есть сертификат экзамена по реалиям Кипра не ниже 60%", natHome: "Могу подтвердить подходящее жильё и стабильный регулярный доход",
      natEarliest: "Самая ранняя дата подачи только по сроку проживания", natEarly: "Законное проживание до 12-месячного окна", natNeed: "Требуется", natAbsLine: "Дней вне Кипра за 12 месяцев (лимит 90)",
      natLangLine: "Греческий язык", natExamLine: "Сертификат экзамена (60%)", natHomeLine: "Жильё и доход", natMet: "Выполнено", natNotMet: "Не выполнено",
      natYears: "г.", natMonths: "мес.", natMissing: "Введите дату начала законного проживания.",
      natYes: "По этим ответам условия по проживанию, отсутствиям, языку, экзамену и средствам выполнены на планируемую дату. Репутацию, намерение проживать и документы оценивает ведомство.",
      natNo: "По этим ответам хотя бы одно условие не выполнено на планируемую дату. Самая ранняя дата только по сроку проживания показана выше."
    },
    el: {
      natNote: "Ενδεικτικός υπολογισμός με βάση τους κανόνες του Υπουργείου Εσωτερικών, όχι απόφαση για την αίτησή σας.", natRoute: "Διαδρομή", natStd: "Κανονική: 7 έτη νόμιμης διαμονής", natHs3: "Υψηλά ειδικευμένος εργαζόμενος με ελληνικά B1: 3 έτη", natHs4: "Υψηλά ειδικευμένος εργαζόμενος με ελληνικά A2: 4 έτη",
      natStart: "Η νόμιμη διαμονή στην Κύπρο ξεκίνησε στις", natGap: "Μήνες χωρίς νόμιμη διαμονή από τότε", natApp: "Προγραμματισμένη ημερομηνία αίτησης", natAbs: "Ημέρες εκτός Κύπρου στους 12 μήνες πριν την αίτηση",
      natLang: "Πιστοποιητικό ελληνικών", natB1: "B1 ή τίτλος με ελληνική γλώσσα διδασκαλίας (εξαίρεση)", natA2: "A2", natNoLang: "Όχι ακόμη",
      natExam: "Έχω πιστοποιητικό εξέτασης κυπριακής πραγματικότητας με τουλάχιστον 60%", natHome: "Μπορώ να αποδείξω κατάλληλη στέγαση και σταθερό, τακτικό εισόδημα",
      natEarliest: "Πρώτη ημερομηνία αίτησης με βάση μόνο τη διαμονή", natEarly: "Νόμιμη διαμονή πριν από το παράθυρο των 12 μηνών", natNeed: "Απαιτείται", natAbsLine: "Ημέρες εκτός Κύπρου στους 12 μήνες (όριο 90)",
      natLangLine: "Ελληνική γλώσσα", natExamLine: "Πιστοποιητικό εξέτασης (60%)", natHomeLine: "Στέγαση και εισόδημα", natMet: "Πληρείται", natNotMet: "Δεν πληρείται",
      natYears: "έτ.", natMonths: "μήν.", natMissing: "Συμπληρώστε την ημερομηνία έναρξης της νόμιμης διαμονής.",
      natYes: "Με αυτές τις απαντήσεις πληρούνται οι προϋποθέσεις διαμονής, απουσιών, γλώσσας, εξέτασης και πόρων για την προγραμματισμένη ημερομηνία. Τον χαρακτήρα, την πρόθεση διαμονής και τα έγγραφα κρίνει η αρχή.",
      natNo: "Με αυτές τις απαντήσεις δεν πληρούται τουλάχιστον μία προϋπόθεση για την προγραμματισμένη ημερομηνία. Η πρώτη ημερομηνία με βάση μόνο τη διαμονή φαίνεται παραπάνω."
    }
  }[lang];
  for (var nk in NT) { if (Object.prototype.hasOwnProperty.call(NT, nk)) T[nk] = NT[nk]; }


  var SG_T = {
    en: {
      sgCheck: "Check date (days are counted up to and including this day)",
      sgPlan: "Planned entry date (optional)",
      sgStays: "Stays in the Schengen area (entry → exit)",
      sgIn: "Entry", sgOut: "Exit", sgAdd: "Add a stay", sgRemove: "Remove",
      sgHint: "Enter every stay in a Schengen country, past or already booked. The entry day and the exit day both count. Leave “Exit” empty if you are still inside on the check date. Do not enter days in Cyprus or Ireland.",
      sgWindow: "180-day window", sgUsed: "Days used in the window", sgLeft: "Days left", sgFree: "within the limit",
      sgOver: "Over the limit: more than 90 days in 180 from {a} to {b} (up to {n} days)",
      sgInside: "You are inside the Schengen area on the check date.",
      sgLatest: "Latest exit date if you stay on from the check date",
      sgMustLeave: "You have no days left: leave on the check date at the latest",
      sgNow: "Entry on the check date", sgPlanned: "Planned entry", sgAllowed: "Days you can stay from that entry", sgLatestPlan: "Latest exit date for that stay",
      sgNoStay: "No stay is possible on that day", sgEarliest: "Earliest entry date with at least one day left",
      sgFull: "Next date a full 90-day stay is possible (counting only the stays listed)",
      sgNoNext: "not within the next 400 days",
      sgBadRow: "A stay with an exit date before its entry date was skipped.",
      sgNeedDate: "Enter a valid check date.",
      sgSaved: "Your stays are saved in this browser only.",
      sgNote: "A planning aid based on the 90/180-day rule, not an official ruling: border officers decide. Cyprus is in the EU but not yet in Schengen, so days in Cyprus are not counted and do not reset the window. EES has recorded entries and exits electronically since 10 April 2026; ETIAS has not started yet."
    },
    ru: {
      sgCheck: "Дата проверки (дни считаются по этот день включительно)",
      sgPlan: "Планируемая дата въезда (необязательно)",
      sgStays: "Пребывания в Шенгене (въезд → выезд)",
      sgIn: "Въезд", sgOut: "Выезд", sgAdd: "Добавить пребывание", sgRemove: "Удалить",
      sgHint: "Внесите каждое пребывание в стране Шенгена, прошедшее или уже забронированное. День въезда и день выезда считаются оба. Оставьте «Выезд» пустым, если на дату проверки вы ещё в Шенгене. Дни на Кипре и в Ирландии не вносите.",
      sgWindow: "Окно 180 дней", sgUsed: "Использовано дней в окне", sgLeft: "Осталось дней", sgFree: "в пределах лимита",
      sgOver: "Лимит превышен: больше 90 дней из 180 с {a} по {b} (до {n} дней)",
      sgInside: "На дату проверки вы находитесь в Шенгене.",
      sgLatest: "Последний день выезда, если остаётесь с даты проверки",
      sgMustLeave: "Дней не осталось: выехать нужно не позже даты проверки",
      sgNow: "Въезд в день проверки", sgPlanned: "Планируемый въезд", sgAllowed: "Сколько дней можно пробыть с этого въезда", sgLatestPlan: "Последний день выезда для этой поездки",
      sgNoStay: "В этот день въехать на срок нельзя", sgEarliest: "Ближайшая дата въезда, когда есть хотя бы один день",
      sgFull: "Когда снова возможно полное пребывание 90 дней (по внесённым пребываниям)",
      sgNoNext: "не в ближайшие 400 дней",
      sgBadRow: "Пребывание, где выезд раньше въезда, пропущено.",
      sgNeedDate: "Введите корректную дату проверки.",
      sgSaved: "Пребывания сохраняются только в этом браузере.",
      sgNote: "Расчёт для планирования по правилу 90/180, а не официальное решение: решают пограничники. Кипр в ЕС, но ещё не в Шенгене, поэтому дни на Кипре не считаются и окно не обнуляют. С 10 апреля 2026 въезды и выезды записывает система EES, ETIAS пока не запущен."
    },
    el: {
      sgCheck: "Ημερομηνία ελέγχου (οι ημέρες μετρούν έως και αυτή την ημέρα)",
      sgPlan: "Προγραμματισμένη ημερομηνία εισόδου (προαιρετικά)",
      sgStays: "Διαμονές στον χώρο Σένγκεν (είσοδος → έξοδος)",
      sgIn: "Είσοδος", sgOut: "Έξοδος", sgAdd: "Προσθήκη διαμονής", sgRemove: "Αφαίρεση",
      sgHint: "Καταχωρίστε κάθε διαμονή σε χώρα Σένγκεν, παρελθούσα ή ήδη κλεισμένη. Μετρούν και η ημέρα εισόδου και η ημέρα εξόδου. Αφήστε την «Έξοδο» κενή αν είστε ακόμη μέσα την ημερομηνία ελέγχου. Μην καταχωρίζετε ημέρες σε Κύπρο ή Ιρλανδία.",
      sgWindow: "Παράθυρο 180 ημερών", sgUsed: "Ημέρες που χρησιμοποιήθηκαν", sgLeft: "Ημέρες που απομένουν", sgFree: "εντός ορίου",
      sgOver: "Υπέρβαση: πάνω από 90 ημέρες στις 180 από {a} έως {b} (έως {n} ημέρες)",
      sgInside: "Την ημερομηνία ελέγχου βρίσκεστε στον χώρο Σένγκεν.",
      sgLatest: "Τελευταία ημερομηνία εξόδου αν μείνετε από την ημερομηνία ελέγχου",
      sgMustLeave: "Δεν απομένουν ημέρες: πρέπει να φύγετε το αργότερο την ημερομηνία ελέγχου",
      sgNow: "Είσοδος την ημερομηνία ελέγχου", sgPlanned: "Προγραμματισμένη είσοδος", sgAllowed: "Ημέρες παραμονής από αυτή την είσοδο", sgLatestPlan: "Τελευταία ημερομηνία εξόδου για αυτή τη διαμονή",
      sgNoStay: "Δεν επιτρέπεται διαμονή αυτή την ημέρα", sgEarliest: "Πρώτη ημερομηνία εισόδου με τουλάχιστον μία διαθέσιμη ημέρα",
      sgFull: "Επόμενη ημερομηνία πλήρους διαμονής 90 ημερών (με βάση μόνο τις διαμονές που καταχωρίσατε)",
      sgNoNext: "όχι μέσα στις επόμενες 400 ημέρες",
      sgBadRow: "Παραλείφθηκε διαμονή με έξοδο πριν από την είσοδο.",
      sgNeedDate: "Εισαγάγετε έγκυρη ημερομηνία ελέγχου.",
      sgSaved: "Οι διαμονές σας αποθηκεύονται μόνο σε αυτόν τον browser.",
      sgNote: "Βοήθημα σχεδιασμού με βάση τον κανόνα 90/180, όχι επίσημη απόφαση: αποφασίζουν οι συνοριοφύλακες. Η Κύπρος ανήκει στην ΕΕ αλλά όχι ακόμη στο Σένγκεν, γι' αυτό οι ημέρες στην Κύπρο δεν μετρούν και δεν μηδενίζουν το παράθυρο. Το EES καταγράφει ηλεκτρονικά εισόδους και εξόδους από τις 10 Απριλίου 2026· το ETIAS δεν έχει ξεκινήσει ακόμη."
    }
  }[lang];
  for (var sk in SG_T) { if (Object.prototype.hasOwnProperty.call(SG_T, sk)) T[sk] = SG_T[sk]; }

  function money(n) {
    if (!isFinite(n)) return "—";
    var neg = n < 0;
    n = Math.abs(n);
    var s = n.toFixed(2);
    var parts = s.split(".");
    var sep = lang === "en" ? "," : (lang === "el" ? "." : " ");
    var dec = lang === "en" ? "." : ",";
    parts[0] = parts[0].replace(/\B(?=(\d{3})+(?!\d))/g, sep);
    var body = parts[0] + dec + parts[1];
    return (neg ? "−" : "") + "€" + body;
  }
  function num(id) {
    var el = document.getElementById(id);
    var v = parseFloat(String(el.value).replace(/\s/g, "").replace(",", "."));
    return isFinite(v) ? v : 0;
  }
  function qnum(names) {
    var params = new URLSearchParams(location.search);
    for (var i = 0; i < names.length; i++) {
      var raw = params.get(names[i]);
      if (raw == null || String(raw).trim() === "") continue;
      var v = parseFloat(String(raw).replace(/\s/g, "").replace(",", "."));
      if (isFinite(v) && v >= 0) return String(v);
    }
    return null;
  }
  function field(id, label, value, step) {
    return '<label class="fld" for="' + id + '"><span>' + label + '</span><input id="' + id + '" inputmode="decimal" step="' + (step || "0.01") + '" value="' + value + '"></label>';
  }
  function check(id, label, on) {
    return '<label class="chk"><input type="checkbox" id="' + id + '"' + (on ? " checked" : "") + '><span>' + label + "</span></label>";
  }
  function radio(name, id, label, on) {
    return '<label class="chk"><input type="radio" name="' + name + '" id="' + id + '"' + (on ? " checked" : "") + '><span>' + label + "</span></label>";
  }
  var SE_CATS = [
    ["1a", 485.67, {en:"1a. Medical doctors, pharmacists, health professionals, up to 10 years", ru:"1a. Врачи, фармацевты, медработники, до 10 лет", el:"1α. Ιατροί, φαρμακοποιοί, επαγγελματίες υγείας, έως 10 έτη"}],
    ["1b", 982.38, {en:"1b. The same health professions, more than 10 years", ru:"1b. Те же медицинские профессии, больше 10 лет", el:"1β. Τα ίδια επαγγέλματα υγείας, πάνω από 10 έτη"}],
    ["2a", 485.67, {en:"2a. Accountants, economists, lawyers and other professionals, up to 10 years", ru:"2a. Бухгалтеры, экономисты, юристы и другие специалисты, до 10 лет", el:"2α. Λογιστές, οικονομολόγοι, δικηγόροι και άλλοι επαγγελματίες, έως 10 έτη"}],
    ["2b", 982.38, {en:"2b. The same professions, more than 10 years", ru:"2b. Те же профессии, больше 10 лет", el:"2β. Τα ίδια επαγγέλματα, πάνω από 10 έτη"}],
    ["3", 982.38, {en:"3. Directors (entrepreneurs), estate agents, wholesalers", ru:"3. Директора (предприниматели), агенты недвижимости, оптовики", el:"3. Διευθυντές (επιχειρηματίες), κτηματομεσίτες, χονδρέμποροι"}],
    ["4a", 474.63, {en:"4a. Teaching professionals, up to 10 years", ru:"4a. Преподаватели, до 10 лет", el:"4α. Εκπαιδευτικοί, έως 10 έτη"}],
    ["4b", 949.27, {en:"4b. Teaching professionals, more than 10 years", ru:"4b. Преподаватели, больше 10 лет", el:"4β. Εκπαιδευτικοί, πάνω από 10 έτη"}],
    ["5", 596.05, {en:"5. Builders and construction trades", ru:"5. Строители и строительные профессии", el:"5. Κτίστες και οικοδομικά επαγγέλματα"}],
    ["6", 331.14, {en:"6. Farmers, livestock, fishermen and related", ru:"6. Фермеры, животноводы, рыбаки и близкие занятия", el:"6. Γεωργοί, κτηνοτρόφοι, αλιείς και συναφή"}],
    ["7", 474.63, {en:"7. Drivers, excavator operators and related", ru:"7. Водители, экскаваторщики и близкие занятия", el:"7. Οδηγοί, χειριστές εκσκαφέων και συναφή"}],
    ["8", 474.63, {en:"8. Technicians and machine operators outside construction", ru:"8. Техники и операторы машин вне строительства", el:"8. Τεχνικοί και χειριστές μηχανών εκτός οικοδομής"}],
    ["9", 474.63, {en:"9. Clerks, typists, cashiers, secretaries", ru:"9. Клерки, машинистки, кассиры, секретари", el:"9. Γραφείς, δακτυλογράφοι, ταμίες, γραμματείς"}],
    ["10", 474.63, {en:"10. Workers not classified elsewhere", ru:"10. Рабочие, не отнесённые к другим категориям", el:"10. Εργάτες που δεν κατατάσσονται αλλού"}],
    ["11", 452.56, {en:"11. Shop owners, hairdressers, beauticians", ru:"11. Владельцы магазинов, парикмахеры, косметологи", el:"11. Καταστηματάρχες, κομμωτές, αισθητικοί"}],
    ["12", 364.25, {en:"12. Butchers, bakers, pastry-cooks and related food trades", ru:"12. Мясники, пекари, кондитеры и близкие пищевые профессии", el:"12. Κρεοπώλες, αρτοποιοί, ζαχαροπλάστες και συναφή"}],
    ["13", 331.14, {en:"13. Street vendors, salespersons and the other trades listed in category 13", ru:"13. Уличные торговцы, продавцы и другие занятия категории 13", el:"13. Πλανόδιοι, πωλητές και τα λοιπά επαγγέλματα της κατηγορίας 13"}],
    ["14", 452.56, {en:"14. Cleaners, messengers, porters, cleaning-shop owners", ru:"14. Уборщики, курьеры, носильщики, владельцы химчисток", el:"14. Καθαριστές, αγγελιαφόροι, αχθοφόροι, ιδιοκτήτες καθαριστηρίων"}],
    ["15", 485.67, {en:"15. Draughtspersons, computer operators, agents, musicians and related", ru:"15. Чертёжники, операторы компьютеров, агенты, музыканты и близкие занятия", el:"15. Σχεδιαστές, χειριστές υπολογιστών, πράκτορες, μουσικοί και συναφή"}],
    ["16", 485.67, {en:"16. Persons not classified in any other occupational category", ru:"16. Лица, не отнесённые ни к одной другой категории", el:"16. Πρόσωπα που δεν κατατάσσονται σε άλλη επαγγελματική κατηγορία"}]
  ];
  // Social Insurance Services Table I: 2027 contribution year 4.1.2027-2.1.2028.
  var SE_MIN_2027 = {"1a": 514.62, "1b": 1040.94, "2a": 514.62, "2b": 1040.94, "3": 1040.94, "4a": 502.93, "4b": 1005.86, "5": 631.58, "6": 350.88, "7": 502.93, "8": 502.93, "9": 502.93, "10": 502.93, "11": 479.54, "12": 385.97, "13": 350.88, "14": 479.54, "15": 514.62, "16": 514.62};
  var SE_CAP = {"2026": 1325, "2027": 1404};
  // Default year by the Cyprus date: 2026 until 3 January 2027, 2027 from 4 January 2027.
  // Cyprus is UTC+2 in January, so the switch is 22:00 UTC on 3 January 2027.
  function cyprusDefaultYear(now) {
    var d = new Date((now === undefined ? Date.now() : now) + 2 * 3600000);
    var key = d.getUTCFullYear() * 10000 + (d.getUTCMonth() + 1) * 100 + d.getUTCDate();
    return key >= 20270104 ? "2027" : "2026";
  }
  function seYear() {
    var el = document.getElementById("yr2027");
    if (!el) return "2026";
    return el.checked ? "2027" : "2026";
  }
  // Employee Social Insurance ceiling a year: 2026 €68,904 (12 × €5,742); 2027 €73,008 (12 × €6,084,
  // the monthly ceiling in the Social Insurance Services notice to employers for 2027).
  var SAL_CAP = {"2026": 68904, "2027": 73008};
  function salYear() {
    var el = document.getElementById("salyr2027");
    if (!el) return "2026";
    return el.checked ? "2027" : "2026";
  }
  function salYearSelect() {
    var y = cyprusDefaultYear();
    return '<fieldset class="choices salyear"><legend>' + T.seYear + '</legend>' +
      radio("salyear", "salyr2026", T.seYear2026, y === "2026") + radio("salyear", "salyr2027", T.seYear2027, y === "2027") +
      '</fieldset>';
  }
  function seSelect() {
    var y = cyprusDefaultYear();
    return '<fieldset class="choices seyear"><legend>' + T.seYear + '</legend>' +
      radio("seyear", "yr2026", T.seYear2026, y === "2026") + radio("seyear", "yr2027", T.seYear2027, y === "2027") +
      '</fieldset>' +
      '<label class="fld" for="seCat"><span id="seCatLabel">' + T.seCat.replace("{year}", y) + '</span><select id="seCat">' +
      SE_CATS.map(function (c) {
        return '<option value="' + c[0] + '"' + (c[0] === "16" ? " selected" : "") + ">" + c[2][lang] + " — €" + seWeeklyMin(c[0], y).toFixed(2) + "</option>";
      }).join("") + "</select></label>";
  }
  function seWeeklyMin(key, year) {
    if (year === "2027") return SE_MIN_2027[key] || 514.62;
    for (var i = 0; i < SE_CATS.length; i++) if (SE_CATS[i][0] === key) return SE_CATS[i][1];
    return 485.67;
  }
  function seRefreshCategories() {
    var sel = document.getElementById("seCat");
    if (!sel) return;
    var y = seYear();
    for (var i = 0; i < sel.options.length; i++) {
      var key = sel.options[i].value;
      for (var j = 0; j < SE_CATS.length; j++) if (SE_CATS[j][0] === key) sel.options[i].text = SE_CATS[j][2][lang] + " — €" + seWeeklyMin(key, y).toFixed(2);
    }
    var lab = document.getElementById("seCatLabel");
    if (lab) lab.textContent = T.seCat.replace("{year}", y);
  }
  function rows(list) {
    return '<table class="out"><tbody>' + list.map(function (r) {
      var note = !r[0];
      return "<tr><th>" + r[0] + "</th><td" + (note ? ' class="note"' : "") + ">" + r[1] + "</td></tr>";
    }).join("") + "</tbody></table>";
  }
  function transferScale(v) {
    var a = Math.min(v, 85000);
    var b = Math.min(Math.max(v - 85000, 0), 85000);
    var c = Math.max(v - 170000, 0);
    return [
      { label: "€0.01 – €85,000 × 3%", amount: a * 0.03 },
      { label: "€85,001 – €170,000 × 5%", amount: b * 0.05 },
      { label: "€170,001+ × 8%", amount: c * 0.08 }
    ];
  }
  function incomeTax(income) {
    if (income <= 0) return 0;
    var bands = [[22000, 0], [10000, 0.20], [10000, 0.25], [30000, 0.30]];
    var left = income, tax = 0;
    for (var i = 0; i < bands.length; i++) {
      var take = Math.min(left, bands[i][0]);
      tax += take * bands[i][1];
      left -= take;
      if (left <= 0) return tax;
    }
    return tax + left * 0.35;
  }
  function stampOld(v) {
    if (v <= 5000) return 0;
    var duty = 0;
    var mid = Math.min(v, 170000) - 5000;
    if (mid > 0) duty += Math.ceil(mid / 1000) * 1.5;
    if (v > 170000) duty += Math.ceil((v - 170000) / 1000) * 2;
    return Math.min(duty, 20000);
  }
  function sliceTax(income, cuts) {
    if (income <= 0) return 0;
    var prev = 0, tax = 0;
    for (var i = 0; i < cuts.length; i++) {
      var cap = Math.min(income, cuts[i][0]);
      if (cap > prev) tax += (cap - prev) * cuts[i][1];
      prev = cuts[i][0];
      if (income <= cuts[i][0]) break;
    }
    return tax;
  }
  var PORTUGAL = [[8342, 0.122], [12587, 0.152], [17838, 0.207], [23089, 0.236], [29397, 0.306], [43090, 0.346], [46566, 0.431], [86634, 0.446], [Infinity, 0.48]];
  function vatOn(price, area, home, disability) {
    var capM = disability ? 190 : 130;
    var maxM = disability ? Infinity : 190;
    var eligible = home && area > 0 && area <= maxM && price <= 475000;
    if (!eligible) return price * 0.19;
    var portion = price * (Math.min(capM, area) / area) * (Math.min(350000, price) / price);
    return portion * 0.05 + Math.max(0, price - portion) * 0.19;
  }



  var STAY_KEY = "mycytax-schengen-stays";
  var DAYMS = 86400000;
  function dayNum(iso) {
    if (!iso) return null;
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso);
    if (!m) return null;
    return Math.round(Date.UTC(+m[1], +m[2] - 1, +m[3]) / DAYMS);
  }
  function dayIso(n) { return isoDate(new Date(n * DAYMS)); }
  function fmtDay(n) {
    var loc = lang === "ru" ? "ru-RU" : (lang === "el" ? "el-GR" : "en-GB");
    try { return new Date(n * DAYMS).toLocaleDateString(loc, { timeZone: "UTC", day: "numeric", month: "long", year: "numeric" }); }
    catch (err) { return dayIso(n); }
  }
  function stayRow(a, b) {
    return '<div class="trip stay" style="display:flex;gap:8px;flex-wrap:wrap;align-items:end;margin:6px 0">' +
      '<label class="fld"><span>' + T.sgIn + '</span><input type="date" class="sa" value="' + (a || "") + '"></label>' +
      '<label class="fld"><span>' + T.sgOut + '</span><input type="date" class="sb" value="' + (b || "") + '"></label>' +
      '<button type="button" class="rm">' + T.sgRemove + "</button></div>";
  }
  function readStays() {
    var els = document.querySelectorAll("#stays .stay"), res = [];
    for (var i = 0; i < els.length; i++) {
      var a = els[i].querySelector(".sa").value, b = els[i].querySelector(".sb").value;
      if (a || b) res.push([a, b]);
    }
    return res;
  }
  function saveStays(list) { try { localStorage.setItem(STAY_KEY, JSON.stringify(list)); } catch (err) {} }
  function loadStays() { try { var v = JSON.parse(localStorage.getItem(STAY_KEY) || "[]"); return Array.isArray(v) ? v : []; } catch (err) { return []; } }
  function setupStays() {
    var box = document.getElementById("stays");
    if (!box) return;
    var saved = loadStays().filter(function (t) { return t && (t[0] || t[1]); });
    if (!saved.length) saved = [["", ""]];
    box.innerHTML = saved.map(function (t) { return stayRow(t[0], t[1]); }).join("");
    document.getElementById("addstay").addEventListener("click", function () { box.insertAdjacentHTML("beforeend", stayRow("", "")); });
    box.addEventListener("click", function (ev) { if (ev.target.className === "rm") { ev.target.parentNode.parentNode.removeChild(ev.target.parentNode); run(); } });
    document.getElementById("calcform").addEventListener("change", function () { run(); });
  }

  var TRIP_KEY = "mycytax-residency-trips";
  function tripRow(a, b) {
    return '<div class="trip" style="display:flex;gap:8px;flex-wrap:wrap;align-items:end;margin:6px 0">' +
      '<label class="fld"><span>' + T.left + '</span><input type="date" class="tl" value="' + (a || "") + '"></label>' +
      '<label class="fld"><span>' + T.back + '</span><input type="date" class="tb" value="' + (b || "") + '"></label>' +
      '<button type="button" class="rm">' + T.remove + "</button></div>";
  }
  function readTrips() {
    var rowsEl = document.querySelectorAll("#trips .trip"), res = [];
    for (var i = 0; i < rowsEl.length; i++) {
      var a = rowsEl[i].querySelector(".tl").value, b = rowsEl[i].querySelector(".tb").value;
      if (a || b) res.push([a, b]);
    }
    return res;
  }
  function saveTrips(list) { try { localStorage.setItem(TRIP_KEY, JSON.stringify(list)); } catch (err) {} }
  function loadTrips() { try { return JSON.parse(localStorage.getItem(TRIP_KEY) || "[]"); } catch (err) { return []; } }
  function setupTrips() {
    var box = document.getElementById("trips");
    if (!box) return;
    var saved = loadTrips();
    if (!saved.length) saved = [["", ""]];
    box.innerHTML = saved.map(function (t) { return tripRow(t[0], t[1]); }).join("");
    document.getElementById("addtrip").addEventListener("click", function () { box.insertAdjacentHTML("beforeend", tripRow("", "")); });
    box.addEventListener("click", function (ev) { if (ev.target.className === "rm") { ev.target.parentNode.parentNode.removeChild(ev.target.parentNode); run(); } });
    box.addEventListener("change", function () { run(); });
  }
  function isoDate(d) { return d.getUTCFullYear() + "-" + ("0" + (d.getUTCMonth() + 1)).slice(-2) + "-" + ("0" + d.getUTCDate()).slice(-2); }
  function dateField(id, label, value) {
    return '<label class="fld" for="' + id + '"><span>' + label + '</span><input type="date" id="' + id + '" value="' + value + '"></label>';
  }
  function addMonths(d, n) {
    var y = d.getUTCFullYear(), m = d.getUTCMonth() + n, day = d.getUTCDate();
    var last = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
    return new Date(Date.UTC(y, m, Math.min(day, last)));
  }
  function monthsBetween(a, b) {
    var n = (b.getUTCFullYear() - a.getUTCFullYear()) * 12 + (b.getUTCMonth() - a.getUTCMonth());
    if (b.getUTCDate() < a.getUTCDate()) n--;
    return n;
  }
  function ym(n) { n = Math.max(0, n); return Math.floor(n / 12) + " " + T.natYears + " " + (n % 12) + " " + T.natMonths; }
  var forms = {
    nat: function () {
      var now = new Date(), today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
      return '<label class="fld" for="route"><span>' + T.natRoute + '</span><select id="route"><option value="84">' + T.natStd + '</option><option value="36">' + T.natHs3 + '</option><option value="48">' + T.natHs4 + "</option></select></label>" +
        dateField("rstart", T.natStart, isoDate(addMonths(today, -96))) +
        field("rgap", T.natGap, "0", "1") +
        dateField("rapp", T.natApp, isoDate(today)) +
        field("rabs", T.natAbs, "30", "1") +
        '<label class="fld" for="rlang"><span>' + T.natLang + '</span><select id="rlang"><option value="b1">' + T.natB1 + '</option><option value="a2">' + T.natA2 + '</option><option value="no">' + T.natNoLang + "</option></select></label>" +
        check("rexam", T.natExam, false) + check("rhome", T.natHome, true);
    },
    schengen: function () {
      var now = new Date(), today = new Date(Date.UTC(now.getFullYear(), now.getMonth(), now.getDate()));
      return dateField("sdate", T.sgCheck, isoDate(today)) +
        dateField("splan", T.sgPlan, "") +
        '<fieldset class="choices"><legend>' + T.sgStays + '</legend><div id="stays"></div><button type="button" class="go" id="addstay">' + T.sgAdd + '</button><p class="fine">' + T.sgHint + "</p></fieldset>";
    },
    salary: function () {
      return salYearSelect() + field("gross", T.gross, qnum(["gross", "salary"]) || "3000") +
        '<label class="fld" for="pays"><span>' + T.pays + '</span><select id="pays"><option value="12">' + T.pay12 + '</option><option value="13">' + T.pay13 + "</option></select></label>" +
        check("ex50", T.ex50, false);
    },
    residency: function () {
      var y = new Date().getFullYear();
      var opts = "";
      for (var yy = y + 1; yy >= y - 3; yy--) opts += '<option value="' + yy + '"' + (yy === y ? " selected" : "") + ">" + yy + "</option>";
      return '<label class="fld" for="ryear"><span>' + T.year + '</span><select id="ryear">' + opts + "</select></label>" +
        '<fieldset class="choices"><legend>' + T.trips + '</legend><div id="trips"></div><button type="button" class="go" id="addtrip">' + T.addTrip + '</button><p class="fine">' + T.emptyHint + "</p></fieldset>" +
        check("c60a", T.c60a, false) + check("c60b", T.c60b, false) + check("c60d", T.c60d, false) + check("c60e", T.c60e, false);
    },
    transfer: function () {
      return field("value", T.value, qnum(["value", "price"]) || "200000") +
        radio("vat", "vatNo", T.vatNo, true) + radio("vat", "vatYes", T.vatYes, false) +
        check("forced", T.forced, false) + check("late", T.late, false) +
        field("buyers", T.buyers, "1", "1");
    },
    stamp: function () {
      return field("value", T.value, qnum(["value", "price"]) || "300000") +
        radio("when", "yearNew", T.yearNew, true) + radio("when", "yearOld", T.yearOld, false);
    },
    vat: function () {
      return field("price", T.price, qnum(["price"]) || "300000") + field("area", T.area, qnum(["area"]) || "120", "0.1") +
        check("home", T.home, true) + check("disability", T.disability, false);
    },
    cgt: function () {
      return field("sale", T.sale, "300000") + field("cost", T.cost, "180000") +
        field("ratio", T.ratio, "1", "0.0001") + field("sellCosts", T.sellCosts, "0") +
        '<fieldset class="choices"><legend>' + T.exempt + "</legend>" +
        radio("ex", "exGen", T.exGen, true) + radio("ex", "exHome", T.exHome, false) +
        radio("ex", "exAgri", T.exAgri, false) + radio("ex", "exNone", T.exNone, false) +
        "</fieldset>" + field("used", T.used, "0");
    },
    rental: function () {
      return field("purchase", T.purchase, "250000") + field("rent", T.rent, "12000") +
        field("otherInc", T.otherInc, "0") + field("extra", T.extra, "0");
    },
    mortgage: function () {
      return field("principal", T.principal, qnum(["principal", "price"]) || "200000") + field("rate", T.rate, "4", "0.01") +
        field("years", T.years, "20", "1");
    },
    nondom: function () {
      return field("salary", T.salary, "40000") + field("dividend", T.dividend, "20000") + field("interestAmt", T.interestAmt, "0") +
        radio("profits", "profitNew", T.profitNew, true) + radio("profits", "profitOld", T.profitOld, false) +
        check("lowInc", T.lowInc, false);
    },
    company: function () {
      return field("profit", T.profit, "80000") +
        radio("shareholder", "shNon", T.shNon, true) + radio("shareholder", "shDom", T.shDom, false) +
        seSelect() + field("seWeekly", T.seWeekly, "") + check("seLower", T.seLower, false);
    },
    purchase: function () {
      return field("price", T.price, qnum(["price", "value"]) || "300000") + field("area", T.area, qnum(["area"]) || "120", "0.1") +
        radio("kindp", "resale", T.resale, true) + radio("kindp", "newbuild", T.newbuild, false) +
        check("home", T.home, true) + check("disability", T.disability, false) +
        field("buyers", T.buyers, "1", "1") + check("forced", T.forced, false) + check("late", T.late, false) +
        radio("when", "yearNew", T.yearNew, true) + radio("when", "yearOld", T.yearOld, false);
    },
    compare: function () {
      return field("incomeCmp", T.incomeCmp, "60000") + field("profitCmp", T.profitCmp, "80000") +
        field("uaeBand", T.uaeBand, "0") + field("otherRate", T.otherRate, "0", "0.01");
    }
  };

  function run() {
    var box = document.getElementById("result");
    var list = [];
    if (kind === "transfer") {
      var buyers = Math.max(1, Math.round(num("buyers")));
      var share = Math.max(0, num("value")) / buyers;
      var bands = transferScale(share);
      var full = bands.reduce(function (s, b) { return s + b.amount; }, 0);
      var vatCharged = document.getElementById("vatYes").checked;
      var forced = document.getElementById("forced").checked;
      var fee = vatCharged ? 0 : (forced ? full : full * 0.5);
      if (document.getElementById("late").checked) fee *= 1.1;
      bands.forEach(function (b) { list.push([b.label, money(b.amount)]); });
      list.push([T.fullScale + " (" + T.perBuyer + ")", money(full)]);
      list.push([T.after + " (" + T.perBuyer + ")", money(fee)]);
      list.push([T.after + " × " + buyers, money(fee * buyers)]);
    } else if (kind === "stamp") {
      if (document.getElementById("yearNew").checked) {
        list.push([T.duty, money(0)]);
        list.push(["", T.zero]);
      } else {
        list.push([T.duty, money(stampOld(Math.max(0, num("value"))))]);
      }
    } else if (kind === "vat") {
      var price = Math.max(0, num("price"));
      var area = Math.max(0, num("area"));
      var home = document.getElementById("home").checked;
      var disability = document.getElementById("disability").checked;
      var capM = disability ? 190 : 130;
      var maxM = disability ? Infinity : 190;
      var eligible = home && area > 0 && area <= maxM && price <= 475000;
      var at5 = 0, at19 = price, why = "";
      if (!home) why = T.notClaimed;
      else if (!eligible) why = T.ineligible;
      else {
        var portion = price * (Math.min(capM, area) / area) * (Math.min(350000, price) / price);
        at5 = portion;
        at19 = Math.max(0, price - portion);
        why = "";
      }
      if (!eligible) { at5 = 0; at19 = price; }
      list.push([T.vat5, money(at5)]);
      list.push([T.vat19, money(at19)]);
      list.push([T.vatTotal, money(at5 * 0.05 + at19 * 0.19)]);
      if (why) list.push(["", why]);
    } else if (kind === "cgt") {
      var indexed = Math.max(0, num("cost")) * Math.max(0, num("ratio"));
      var gain = num("sale") - indexed - Math.max(0, num("sellCosts"));
      var cap = document.getElementById("exHome").checked ? 150000 :
        document.getElementById("exAgri").checked ? 50000 :
        document.getElementById("exGen").checked ? 30000 : 0;
      var allowance = Math.max(0, cap - Math.max(0, num("used")));
      var applied = Math.min(Math.max(gain, 0), allowance);
      var taxable = Math.max(0, gain - applied);
      list.push([T.gain, money(gain)]);
      list.push([T.exempt, money(applied)]);
      list.push([T.taxable, money(taxable)]);
      list.push([T.cgt, money(taxable * 0.2)]);
    } else if (kind === "rental") {
      var gross = Math.max(0, num("rent"));
      var ded = gross * 0.2;
      var profit = Math.max(0, gross - ded - Math.max(0, num("extra")));
      var other = Math.max(0, num("otherInc"));
      var tax = incomeTax(other + profit) - incomeTax(other);
      var ghs = gross * 0.0265;
      var pricePaid = Math.max(0, num("purchase"));
      list.push([T.deduction, money(ded)]);
      list.push([T.rentalProfit, money(profit)]);
      list.push([T.incomeTax, money(tax)]);
      list.push([T.ghs, money(ghs)]);
      list.push([T.sdc, money(0)]);
      if (pricePaid > 0) {
        list.push([T.grossYield, (gross / pricePaid * 100).toFixed(2) + "%"]);
        list.push([T.netYield, ((gross - tax - ghs) / pricePaid * 100).toFixed(2) + "%"]);
      }
    } else if (kind === "mortgage") {
      var P = Math.max(0, num("principal"));
      var annual = Math.max(0, num("rate")) / 100;
      var years = Math.max(0, num("years"));
      var n = Math.round(years * 12);
      var pay = 0;
      if (n > 0) {
        var r = annual / 12;
        pay = r === 0 ? P / n : P * r * Math.pow(1 + r, n) / (Math.pow(1 + r, n) - 1);
      }
      list.push([T.monthly, money(pay)]);
      list.push([T.totalPay, money(pay * n)]);
      list.push([T.interest, money(pay * n - P)]);
      list.push(["", T.schedule]);
    } else if (kind === "nondom") {
      var other = Math.max(0, num("salary"));
      var div = Math.max(0, num("dividend"));
      var intr = Math.max(0, num("interestAmt"));
      var tax = incomeTax(other);
      var divRate = document.getElementById("profitOld").checked ? 0.17 : 0.05;
      var intRate = document.getElementById("lowInc").checked ? 0.03 : 0.17;
      list.push([T.itax + " — " + T.nondomCol, money(tax)]);
      list.push([T.itax + " — " + T.domCol, money(tax)]);
      list.push([T.sdcDiv + " — " + T.nondomCol, money(0)]);
      list.push([T.sdcDiv + " — " + T.domCol, money(div * divRate)]);
      list.push([T.sdcInt + " — " + T.nondomCol, money(0)]);
      list.push([T.sdcInt + " — " + T.domCol, money(intr * intRate)]);
      list.push([T.totalTax + " — " + T.nondomCol, money(tax)]);
      list.push([T.totalTax + " — " + T.domCol, money(tax + div * divRate + intr * intRate)]);
      list.push(["", T.sameBands]);
    } else if (kind === "company") {
      var profit = Math.max(0, num("profit"));
      var cit = profit * 0.15;
      var left = Math.max(0, profit - cit);
      var sdc = document.getElementById("shDom").checked ? left * 0.05 : 0;
      var gesyDiv = Math.min(left, 180000) * 0.0265;
      var cat = document.getElementById("seCat").value;
      var year = seYear();
      var minW = seWeeklyMin(cat, year);
      var typedW = num("seWeekly");
      var weekly = typedW > 0 ? typedW : minW;
      if (typedW > 0 && typedW < minW && !document.getElementById("seLower").checked) weekly = minW;
      if (weekly > SE_CAP[year]) weekly = SE_CAP[year];
      var annualIns = weekly * 52;
      var siSe = Math.round(annualIns * 0.166 * 100) / 100;
      var hrdaSe = Math.round(annualIns * 0.005 * 100) / 100;
      var gesySe = Math.round(Math.min(180000, Math.max(profit, annualIns)) * 0.04 * 100) / 100;
      var seDed = Math.round(Math.min(siSe + gesySe, profit / 5) * 100) / 100;
      var seTax = Math.round(incomeTax(Math.max(0, profit - seDed)) * 100 + 1e-6) / 100;
      var gesyDivRounded = Math.round(gesyDiv * 100) / 100;
      gesyDiv = gesyDivRounded;
      list.push([T.cit, money(cit)]);
      list.push([T.afterCit, money(left)]);
      list.push([T.sdcDiv, money(sdc)]);
      list.push([T.coGesy, money(gesyDiv)]);
      list.push([T.coSi, money(0)]);
      list.push([T.coTotal, "<strong>" + money(cit + sdc + gesyDiv) + "</strong>"]);
      list.push([T.seYearLine, year === "2027" ? T.seYear2027 : T.seYear2026]);
      list.push([T.seIns, money(weekly)]);
      list.push([T.seSi, money(siSe)]);
      list.push([T.seHrda, money(hrdaSe)]);
      list.push([T.seGesy, money(gesySe)]);
      list.push([T.seDed, money(seDed)]);
      list.push([T.seTax, money(seTax)]);
      list.push([T.seTotal, "<strong>" + money(Math.round((seTax + siSe + hrdaSe + gesySe) * 100 + 1e-6) / 100) + "</strong>"]);
      var noteYear = kind === "company" ? seYear() : "";
      list.push(["", T.notSi.replace("{year}", noteYear).replace("{y2027}", noteYear === "2027" ? (T.y2027 || "") : "")]);
    } else if (kind === "purchase") {
      var priceP = Math.max(0, num("price"));
      var buyersP = Math.max(1, Math.round(num("buyers")));
      var shareP = priceP / buyersP;
      var fullP = transferScale(shareP).reduce(function (s, b) { return s + b.amount; }, 0);
      var transferP = 0;
      var vatP = 0;
      if (document.getElementById("newbuild").checked) {
        vatP = vatOn(priceP, Math.max(0, num("area")), document.getElementById("home").checked, document.getElementById("disability").checked);
      } else {
        transferP = document.getElementById("forced").checked ? fullP : fullP * 0.5;
        if (document.getElementById("late").checked) transferP *= 1.1;
        transferP *= buyersP;
      }
      var stampP = document.getElementById("yearNew").checked ? 0 : stampOld(priceP);
      list.push([T.vatPart, money(vatP)]);
      list.push([T.transferPart, money(transferP)]);
      list.push([T.stampPart, money(stampP)]);
      list.push([T.purchaseTotal, money(vatP + transferP + stampP)]);
      list.push(["", T.notFees]);
    } else if (kind === "compare") {
      var inc = Math.max(0, num("incomeCmp"));
      var prof = Math.max(0, num("profitCmp"));
      var band = Math.max(0, num("uaeBand"));
      var typed = Math.max(0, num("otherRate")) / 100;
      var uaeCorp = band <= 0 ? prof * 0.09 : Math.max(0, prof - band) * 0.09;
      list.push([T.cyPerson, money(incomeTax(inc))]);
      list.push([T.ptPerson, money(sliceTax(inc, PORTUGAL))]);
      list.push([T.uaePerson, money(0)]);
      if (typed > 0) list.push([T.otherPerson, money(inc * typed)]);
      list.push([T.cyCo, money(prof * 0.15)]);
      list.push([T.mtCo, money(prof * 0.35)]);
      list.push([T.ptCo, money(prof * 0.19)]);
      list.push([T.grCo, money(prof * 0.22)]);
      list.push([T.uaeCo, money(uaeCorp)]);
      list.push(["", T.compareNote]);
    } else if (kind === "salary") {
      var paysN = parseInt(document.getElementById("pays").value, 10) || 12;
      var grossY = Math.max(0, num("gross")) * paysN;
      var salY = salYear();
      var salCap = SAL_CAP[salY];
      var siY = Math.min(grossY, salCap) * 0.088;
      var gesyY = Math.min(grossY, 180000) * 0.0265;
      var base = grossY;
      var ex = 0;
      if (document.getElementById("ex50").checked && grossY > 55000) { ex = grossY * 0.5; base = grossY - ex; }
      var ded = Math.min(siY + gesyY, base / 5);
      var taxableS = Math.max(0, base - ded);
      var itY = incomeTax(taxableS);
      var netYv = grossY - siY - gesyY - itY;
      var emp = Math.min(grossY, salCap) * (0.088 + 0.012 + 0.005) + Math.min(grossY, 180000) * 0.029 + grossY * 0.02;
      list.push([T.grossYear, money(grossY)]);
      list.push([T.salYearLine, salY]);
      list.push([T.siEe.replace("{year}", salY).replace("{cap}", money(salCap).replace(/[.,]00$/, "")), money(siY)]);
      list.push([T.gesyEe, money(gesyY)]);
      if (ex > 0) list.push([T.exempt50, money(ex)]);
      list.push([T.deduct, money(ded)]);
      list.push([T.taxable, money(taxableS)]);
      list.push([T.itaxY, money(itY)]);
      list.push([T.netY, "<strong>" + money(netYv) + "</strong>"]);
      list.push([T.netM, "<strong>" + money(netYv / 12) + "</strong>"]);
      if (paysN !== 12) list.push([T.netPer, money(netYv / paysN)]);
      list.push([T.effRate, grossY > 0 ? ((grossY - netYv) / grossY * 100).toFixed(1).replace(".", lang === "en" ? "." : ",") + "%" : "—"]);
      list.push([T.employer, money(grossY + emp)]);
      list.push(["", T.salaryNote.replace("{year}", salY)]);
    } else if (kind === "residency") {
      var yr = parseInt(document.getElementById("ryear").value, 10);
      var start = Date.UTC(yr, 0, 1), DAY = 86400000;
      var nDays = Math.round((Date.UTC(yr + 1, 0, 1) - start) / DAY);
      var out = new Array(nDays), arrival = new Array(nDays), sameOut = new Array(nDays);
      var tr = readTrips();
      saveTrips(tr);
      tr.forEach(function (t) {
        var d = t[0] ? Math.round((Date.parse(t[0]) - start) / DAY) : -1;
        var r = t[1] ? Math.round((Date.parse(t[1]) - start) / DAY) : nDays;
        if (isNaN(d) || isNaN(r) || r < d) return;
        if (d === r) { if (d >= 0 && d < nDays) sameOut[d] = true; return; }
        for (var k = Math.max(d, 0); k < Math.min(r, nDays); k++) out[k] = true;
        if (r >= 0 && r < nDays) arrival[r] = true;
      });
      var outside = 0;
      for (var k2 = 0; k2 < nDays; k2++) {
        var o = out[k2] && !arrival[k2];
        if (sameOut[k2]) o = true;
        if (o) outside++;
      }
      var inside = nDays - outside;
      var ok183 = inside > 183;
      var conds = ["c60a", "c60b", "c60d", "c60e"].every(function (id) { return document.getElementById(id).checked; });
      var ok60 = inside >= 60 && conds && !ok183;
      list.push([T.daysYear, String(nDays)]);
      list.push([T.daysOut, String(outside)]);
      list.push([T.daysIn, "<strong>" + inside + "</strong>"]);
      list.push([T.r183, ok183 ? T.met : T.notMet]);
      if (!ok183) list.push([T.need, String(184 - inside)]);
      list.push([T.r60, (inside >= 60 && conds) ? T.met : T.notMet]);
      list.push(["", "<strong>" + (ok183 ? T.verdictYes183 : (ok60 ? T.verdictYes60 : T.verdictNo)) + "</strong>"]);
      list.push(["", T.saved]);
    } else if (kind === "schengen") {
      T.note = T.sgNote;
      var SGc = window.MyCyTaxSchengen;
      var cd = dayNum(document.getElementById("sdate").value);
      if (cd === null) { box.innerHTML = '<p class="fine">' + T.sgNeedDate + "</p>"; return; }
      var rowsIn = readStays();
      saveStays(rowsIn);
      var stays = [], bad = false;
      rowsIn.forEach(function (r) {
        var a = dayNum(r[0]), b = r[1] ? dayNum(r[1]) : null;
        if (a === null) return;
        if (r[1] && (b === null || b < a)) { bad = true; return; }
        stays.push([a, b]);
      });
      var sset = SGc.build(stays, cd);
      var usedN = SGc.used(sset, cd);
      var leftN = Math.max(0, SGc.LIMIT - usedN);
      list.push([T.sgWindow, fmtDay(cd - SGc.WINDOW + 1) + " – " + fmtDay(cd)]);
      list.push([T.sgUsed, String(usedN)]);
      list.push([T.sgLeft, "<strong>" + leftN + "</strong>"]);
      var over = SGc.overstay(sset);
      if (over) list.push(["", "<strong>" + T.sgOver.replace("{a}", fmtDay(over.first)).replace("{b}", fmtDay(over.last)).replace("{n}", String(over.max)) + "</strong>"]);
      var inside = !!sset[cd];
      var planDay = dayNum(document.getElementById("splan").value);
      if (inside) {
        var cont = SGc.maxStay(sset, cd + 1);
        list.push(["", T.sgInside]);
        if (!over || usedN <= SGc.LIMIT) {
          list.push([T.sgLatest, cont.days ? "<strong>" + fmtDay(cd + cont.days) + "</strong>" : "<strong>" + T.sgMustLeave + "</strong>"]);
        }
      }
      if (planDay !== null || !inside) {
        var entry = planDay !== null ? planDay : cd;
        var pr = SGc.maxStay(sset, entry);
        list.push([planDay !== null ? T.sgPlanned : T.sgNow, fmtDay(entry)]);
        list.push([T.sgAllowed, String(pr.days)]);
        if (pr.days) list.push([T.sgLatestPlan, "<strong>" + fmtDay(pr.last) + "</strong>"]);
        else {
          list.push([T.sgLatestPlan, T.sgNoStay]);
          var ne = SGc.nextStart(sset, entry, 1);
          if (ne !== null) list.push([T.sgEarliest, fmtDay(ne)]);
        }
      }
      var lastListed = SGc.sortedDays(sset).pop();
      var from = inside ? cd + 1 : cd;
      if (lastListed !== undefined && lastListed + 1 > from) from = lastListed + 1;
      var nf = SGc.nextStart(sset, from, SGc.LIMIT);
      list.push([T.sgFull, nf === null ? T.sgNoNext : "<strong>" + fmtDay(nf) + "</strong>"]);
      if (bad) list.push(["", T.sgBadRow]);
      list.push(["", T.sgSaved]);
    } else if (kind === "nat") {
      T.note = T.natNote;
      var sv = document.getElementById("rstart").value, av = document.getElementById("rapp").value;
      if (!sv || !av) {
        list.push(["", T.natMissing]);
      } else {
        var sd = new Date(sv + "T00:00:00Z"), ad = new Date(av + "T00:00:00Z");
        var needM = parseInt(document.getElementById("route").value, 10);
        var gapM = Math.max(0, Math.round(num("rgap")));
        var absD = Math.max(0, Math.round(num("rabs")));
        var langV = document.getElementById("rlang").value;
        var earliest = addMonths(sd, needM + gapM + 12);
        var ws = addMonths(ad, -12);
        var wFrom = addMonths(ws, -120);
        if (wFrom < sd) wFrom = sd;
        var legalM = Math.max(0, monthsBetween(wFrom, ws) - gapM);
        var okRes = legalM >= needM;
        var okAbs = absD <= 90;
        var needLang = needM === 36 ? "b1" : (needM === 48 ? "a2" : "b1");
        var okLang = langV === "b1" || (needLang === "a2" && langV === "a2");
        var okExam = document.getElementById("rexam").checked;
        var okHome = document.getElementById("rhome").checked;
        var lbl = function (ok) { return ok ? T.natMet : T.natNotMet; };
        list.push([T.natEarliest, "<strong>" + isoDate(earliest) + "</strong>"]);
        list.push([T.natEarly, ym(legalM) + " (" + T.natNeed + ": " + ym(needM) + ") — " + lbl(okRes)]);
        list.push([T.natAbsLine, absD + " — " + lbl(okAbs)]);
        list.push([T.natLangLine, lbl(okLang)]);
        list.push([T.natExamLine, lbl(okExam)]);
        list.push([T.natHomeLine, lbl(okHome)]);
        list.push(["", "<strong>" + ((okRes && okAbs && okLang && okExam && okHome) ? T.natYes : T.natNo) + "</strong>"]);
      }
    }
    var consult = root.getAttribute("data-consult");
    var consultLabel = root.getAttribute("data-consult-label") === "work" ? T.consultWork : T.consult;
    var line = consult && kind !== "schengen" ? '<p class="consult"><a href="' + consult + '">' + consultLabel + "</a></p>" : "";
    box.innerHTML = "<h2>" + T.result + "</h2>" + rows(list) + '<p class="fine">' + T.note + "</p>" + line;
  }

  root.innerHTML = '<form class="calcform" id="calcform">' + forms[kind]() +
    '<button class="go" type="submit">' + T.calc + "</button></form><div id=\"result\" class=\"result\" aria-live=\"polite\"></div>";
  if (kind === "company") {
    document.getElementById("calcform").addEventListener("change", function (e) {
      if (e.target && e.target.name === "seyear") { seRefreshCategories(); run(); }
    });
  }
  if (kind === "salary") {
    document.getElementById("calcform").addEventListener("change", function (e) {
      if (e.target && e.target.name === "salyear") run();
    });
  }
  document.getElementById("calcform").addEventListener("submit", function (e) {
    e.preventDefault();
    run();
    if (typeof gtag === "function") {
      gtag("event", "calculator_use", { calculator_name: kind || "unknown" });
    }
  });
  setupTrips();
  setupStays();
  run();
})();
