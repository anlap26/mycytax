# -*- coding: utf-8 -*-
"""Deeper original text for the core calculators (English). Numbers use English formatting;
deep_calc.localize() converts them for ru and el. Figures are the 2026 figures already
sourced on each calculator page, plus arithmetic on those figures. Illustrative inputs are labelled."""

LINKS = {
 "tax_residency": ("Tax Department: tax residency and domicile", "https://www.gov.cy/mof-tax/en/documents/tax-residency-domicility/"),
 "dls_fees": ("Gov.cy: calculation of real estate transfer fees", "https://www.gov.cy/en/service/calculation-of-real-estates-transfer-fees/"),
 "moi_buy": ("Ministry of Interior: purchasing property", "https://www.gov.cy/moi/en/purchasing-property/"),
 "vat5": ("Tax Department: VAT 5% calculation tool for a house", "https://www.gov.cy/mof-tfa/en/documents/vat-5-calculation-tool-for-the-purchase-building-of-a-house/"),
 "sdc": ("Tax Department: special defence contribution", "https://www.gov.cy/mof-tax/documents/ektakti-amyntiki-eisfora-eae/"),
 "pwc": ("PwC Cyprus: Tax Facts & Figures 2026", "https://www.pwc.com.cy/en/publications/assets/tff-eng-2026.pdf"),
 "kpmg_stamp": ("KPMG: Cyprus repeal of the stamp duty laws", "https://kpmg.com/us/en/taxnewsflash/news/2026/01/tnf-cyprus-repeal-of-stamp-duty-laws.html"),
 "return": ("Tax Department: individual income tax return", "https://www.gov.cy/mof-tax/en/documents/forologiki-dilosi-eisodimatos-atomoy/"),
 "bic": ("Business in Cyprus: income tax and VAT", "https://www.businessincyprus.gov.cy/doing-business-in-cyprus/start-your-business/registering-for-income-tax-and-value-added-tax/"),
 "gesy": ("GESY (General Healthcare System)", "https://www.gesy.org.cy/"),
 "taxforall": ("TFA: Tax Department online portal", "https://taxforall.mof.gov.cy/"),
}

DEEP = {
"net-salary": {
 "who": "Anyone employed in Cyprus who wants to know what a gross salary leaves after deductions: a new arrival comparing job offers, an employee checking a payslip, or an employer pricing a hire. It assumes an ordinary employee on a payroll with 12 or 13 salaries a year. It does not cover the self-employed, who pay Social Insurance on a different base, or directors paid mainly in dividends.",
 "ex": [
  ("A second example: €2,000 a month, 13 salaries", "Gross is €26,000 a year. Social Insurance is 8.8%, €2,288, and GeSY is 2.65%, €689. Together that is €2,977, well under one fifth of gross, so all of it is deducted from income. Taxable income is €23,023. The first €22,000 is at 0%, and the remaining €1,023 is at 20%, so income tax is €204.60. Net pay is €22,818.40 a year, about €1,901.53 for each of 12 months or €1,755.26 over 13 payments. The employer's cost is about €30,004."),
  ("A third example: €8,000 a month, 12 salaries, above the Social Insurance ceiling", "Gross is €96,000. In 2026 Social Insurance stops at the ceiling of €68,904 of insurable earnings, so it is €6,063.55, not 8.8% of the whole. GeSY runs to €180,000, so it is the full €2,544. Taxable income is €87,392.45. Tax is €0 on the first €22,000, €2,000 on the next €10,000 at 20%, €2,500 on the next €10,000 at 25%, €9,000 on the next €30,000 at 30%, and €5,387.36 on the last €15,392.45 at 35%, in total €18,887.36. Net pay is €68,505.09 a year, about €5,708.76 a month. In 2027 the ceiling is €73,008, so Social Insurance is €6,424.70, income tax €18,760.96 and net pay €68,270.34 a year, about €5,689.20 a month."),
 ],
 "mistakes": [
  "Applying Social Insurance to the whole salary. It is capped at €5,742 a month, €68,904 a year in 2026, and at €6,084 a month, €73,008 a year in 2027, so the percentage falls on high salaries.",
  "Forgetting that the bands apply to taxable income, after Social Insurance and GeSY are deducted, not to gross pay.",
  "Reading the employer's cost as a deduction from your pay. Employer contributions are paid on top of the gross salary and never appear as a line you lose.",
  "Comparing a 13-salary offer with a 12-salary one by the monthly figure alone. Compare the annual net, which this page gives for both.",
  "Ticking the 50% exemption without checking that Article 8(23A) applies to you, including the €55,000 pay level and your residence history before you started work.",
 ],
 "next": [
  "Check the payslip PAYE against the annual figure: monthly withholding can differ from one twelfth of the year.",
  "Look at the 2026 deductions for children, rent, mortgage interest and green upgrades on the Tax Department's pages, because they depend on family income limits and are not in this result.",
  "Keep provident fund and life insurance in mind: they share the same one-fifth cap with Social Insurance and GeSY.",
 ],
 "faq": [
  ("Is a 13th salary taxed at a higher rate in Cyprus?", "There is no separate rate. The 13th salary is added to the year's income, and the same bands apply to the total. That is why the annual net is the right figure to compare."),
  ("Do I pay Social Insurance on pay above the ceiling?", "No. Insurable earnings are capped at €5,742 a month, €68,904 a year, from January 2026, and at €6,084 a month, €73,008 a year, from January 2027. GeSY continues up to €180,000 a year."),
  ("Who pays employer contributions?", "The employer pays them on top of your gross salary. For 2026 the page counts Social Insurance 8.8%, GeSY 2.90%, the Social Cohesion Fund 2%, the Redundancy Fund 1.2% and the Human Resource Development levy 0.5%. The holiday fund is not included."),
  ("Are the 2026 tax bands the same for everyone?", "For an employee they are the same: 0% to €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000 and 35% above. Family deductions and the Article 8(23A) exemption can change the taxable income they apply to."),
 ],
 "src": ["bic", "pwc", "gesy"],
 "src_text": "Social Insurance Services announcement of 22 December 2025 for the 2026 ceiling.",
},
"transfer-fees": {
 "who": "Buyers of Cyprus property on the secondary (resale) market, and anyone budgeting a purchase before the Land Registry transfer. It also helps a seller or agent explain the cost to a buyer. It is not for a new build where VAT is charged on the transfer, because then the fee is €0.",
 "ex": [
  ("A second example: a €500,000 resale, one buyer", "The first €85,000 is at 3%, €2,550. The next €85,000 is at 5%, €4,250. The remaining €330,000 is at 8%, €26,400. The full scale is €33,200. After the 50% reduction the fee is €16,600."),
  ("A third example: the same €500,000 bought by two equal buyers", "The scale runs on each buyer's €250,000 share. Per buyer: €2,550 on the first €85,000, €4,250 on the next €85,000 and €6,400 on the last €80,000 at 8%, which is €13,200. For both buyers the scale is €26,400 and, after the 50% reduction, €13,200 instead of €16,600. Splitting the property between buyers changes the total because the higher bands start later for each share."),
 ],
 "mistakes": [
  "Adding transfer fees to a VAT purchase. When the transfer is a VAT transaction the Land Registry fee is €0.",
  "Assuming the 50% reduction always applies. It is refused when the seller took the property in a forced sale under Parts VI and VIA of Law 9/1965.",
  "Using the contract price when the Director does not accept it. The scale can be applied to the market value instead.",
  "Not depositing the sale contract at the Land Registry within six months. A late deposit can add 10% to the fee at transfer.",
  "Entering unequal shares as one buyer. Run each share separately.",
 ],
 "next": [
  "Ask your lawyer whether the transfer will be a VAT transaction, since that decides whether this fee exists.",
  "Deposit the contract promptly and keep the deposit receipt.",
  "Use the Department's own fee tool on Gov.cy for the final figure before you sign.",
 ],
 "faq": [
  ("When are transfer fees not paid in Cyprus?", "When the transfer is a transaction subject to VAT, Gov.cy states a total exemption from the Land Registry transfer fee."),
  ("Is the 50% reduction automatic?", "It applies where VAT is not charged, unless the seller acquired the property in a forced sale under Parts VI and VIA of Law 9/1965."),
  ("Are fees calculated on the price in the contract?", "On the contract price, or on the market value if the Director of Lands and Surveys does not accept the price."),
  ("Does the number of buyers matter?", "Yes. The scale is applied to the value each buyer takes, so two equal buyers pay less in total than one buyer on the same price."),
 ],
 "src": ["dls_fees", "moi_buy"],
},
"capital-gains": {
 "who": "Anyone selling immovable property in Cyprus, a Cypriot or foreign owner, an individual or a company. It also fits an owner who wants to know whether keeping a home as a main residence changes the result. It does not decide whether a sale is a taxable disposal at all. Gifts, inheritances and certain reorganisations are outside the tax on conditions the Tax Department sets out.",
 "ex": [
  ("A second example: a main residence", "Illustrative inputs: sale €450,000, original cost €250,000, an indexation ratio of 1.10 and disposal costs of €9,000. The ratio and the costs are examples. Take the real ratio from the Tax Department's inflation table. Indexed cost is €275,000. The gain is €450,000 − €275,000 − €9,000 = €166,000. If the €150,000 main-residence exemption applies, the taxable gain is €16,000 and the tax at 20% is €3,200."),
  ("The same sale without the main-residence exemption", "If only the general €30,000 exemption is available, the taxable gain is €166,000 − €30,000 = €136,000 and the tax is €27,200. The difference of €24,000 is why the conditions of the €150,000 exemption matter: use by the owner for at least five years (ten if it is not the first such disposal) on land of up to 1.5 decares. The general and the residence exemption are not added together."),
 ],
 "mistakes": [
  "Adding the €30,000 and €150,000 exemptions together. A person gets one of them, and anything already used comes off the amount.",
  "Indexing disposal costs. Only the acquisition and improvement cost is indexed.",
  "Using a ratio of the wrong year or from a commentary instead of the Tax Department's inflation table.",
  "Claiming a company exemption. Companies do not get the lifetime exemptions.",
  "Treating a gift or an inheritance as a sale. Those are outside the tax on the Department's conditions.",
 ],
 "next": [
  "Collect the purchase contract, proof of improvements and sale costs before you compute.",
  "Get the indexation ratio from the Department's table for your acquisition and sale years.",
  "Ask the Land Registry what clearance it expects before a transfer, as set out in the selling guide.",
 ],
 "faq": [
  ("What is the capital gains tax rate in Cyprus?", "20% of the gain on a disposal of immovable property in Cyprus, after inflation indexation of the cost and after disposal costs."),
  ("What are the lifetime exemptions?", "€30,000 generally, €50,000 where a farmer sells agricultural land, and €150,000 for a qualifying main residence. A person does not get both the general and the residence exemption."),
  ("Do companies get an exemption?", "No. The lifetime exemptions are for individuals."),
  ("Is the cost indexed?", "Yes, with the official retail price index ratio from the Tax Department's table. Disposal costs are not indexed."),
 ],
 "src": ["pwc", "taxforall"],
 "src_text": "Capital Gains Tax Law, consolidated on CyLaw.",
},
"rental-yield": {
 "who": "Owners and prospective buyers of Cyprus property to let: a landlord checking what is left after tax, an investor comparing a flat with another yield, or a tax resident who must add the rent to a salary. It models long-term rent as taxable rental income. Short-stay income can fall under a different route.",
 "ex": [
  ("A second example: €250,000 flat, €18,000 gross rent, €30,000 other income", "Gross yield is €18,000 ÷ €250,000 = 7.2%. The 20% deduction is €3,600, so €14,400 of rent is added to the other income, taxable total €44,400. Income tax on €44,400 is €2,000 at 20% on €10,000, €2,500 at 25% on €10,000 and €720 at 30% on €2,400, which is €5,220. Tax on the other income alone (€30,000) is €1,600, so the extra tax caused by the rent is €3,620. GHS at 2.65% of the gross rent is €477. Defence contribution is nil. Tax and GHS on the rent are €4,097, so €13,903 remains, a net yield of about 5.6% before other costs."),
 ],
 "mistakes": [
  "Taxing the rent in a fresh set of bands. It is added to your other income, so it can sit in a higher band.",
  "Typing the 20% deduction again in the extra-costs box. It is already applied.",
  "Forgetting GHS (2.65% of gross rent), which is charged on the gross figure, not on the figure after the deduction.",
  "Expecting defence contribution on rent. It was abolished for 2026.",
  "Treating loan interest as automatic. Interest on a loan used to buy the building can be an extra deduction, but you must enter it.",
 ],
 "next": [
  "Gather the rental contract and proof of costs for the return.",
  "Check whether an annual GHS ceiling applies to you. The calculator does not model it.",
  "If you let on a short-stay basis, check the Tax Department's circular on business income.",
 ],
 "faq": [
  ("How is rental income taxed in Cyprus in 2026?", "Gross rent less the 20% statutory deduction is added to your other income and taxed on the 2026 bands: 0% to €22,000, 20% to €32,000, 25% to €42,000, 30% to €72,000, 35% above. GHS at 2.65% of gross rent is charged separately."),
  ("Is there defence contribution on rent?", "Not for 2026. It was abolished from the 2026 tax year for domiciled residents as well."),
  ("Can I deduct mortgage interest?", "Interest on a loan used to buy the building can be an extra deduction. Enter it in the extra-costs box."),
  ("What yield does the page show?", "Gross yield is annual rent divided by the price paid. The net result after tax and GHS is shown separately."),
 ],
 "src": ["pwc", "return", "taxforall"],
},
"vat": {
 "who": "Buyers of a new house or apartment from a developer, where VAT is charged on the sale, and anyone checking whether the 5% reduced rate is available. It is not for resales, which do not carry VAT. The reduced rate is for a primary and permanent residence only, not a holiday home or a buy-to-let.",
 "ex": [
  ("A second example: €200,000 apartment of 90 m²", "Inside both limits and claimed as a primary residence, VAT is 5%, €10,000. Without a residence claim it is 19%, €38,000. The difference is €28,000."),
  ("A third example: €500,000 house of 200 m²", "The total value is above €475,000 and the area above 190 m², so the reduced rate is not available at all. VAT is 19% of the whole price, €95,000. The reduced rate does not apply partly above the outer limits."),
 ],
 "mistakes": [
  "Claiming 5% on a holiday home or a flat that will be let from the start. Those pay 19%.",
  "Using the price including VAT. Enter the price before VAT.",
  "Assuming the 5% covers the whole home. Between the inner limits (130 m² and €350,000) and the outer limits (190 m² and €475,000) only the qualifying portion is at 5%.",
  "Relying on the old 200 m² route. The transitional application date of 15 June 2026 has passed.",
  "Adding transfer fees to a VAT purchase. They are €0 when VAT is charged on the transfer.",
 ],
 "next": [
  "Confirm with the developer in writing whether VAT is charged and at what rate.",
  "Use the Tax Department's own 5% tool before you file.",
  "Check your eligibility conditions, including primary-residence use, with your lawyer.",
 ],
 "faq": [
  ("What is the VAT rate on a new house in Cyprus?", "19% as standard. A reduced 5% applies to part of a primary and permanent residence within the area and value limits."),
  ("What are the limits for the 5% rate?", "The first 130 m² and up to €350,000 of value, provided total buildable area is no more than 190 m² and total value no more than €475,000."),
  ("Can a person with a disability claim more?", "A person with a disability may claim 5% on the first 190 m² irrespective of total area. This calculator still applies the value limits and says so."),
  ("Is VAT charged on a resale?", "No. A resale pays Land Registry transfer fees instead."),
 ],
 "src": ["vat5", "moi_buy"],
},
"purchase-costs": {
 "who": "Anyone planning a Cyprus purchase who wants the government charges in one place. It combines transfer fees or VAT with stamp duty, so you see which purchase taxes you will pay on a resale and on a new build. It does not include a lawyer, an agent, a surveyor or local charges.",
 "ex": [
  ("A second example: a €350,000 resale", "Transfer fee on the scale: €2,550 on the first €85,000, €4,250 on the next €85,000 and €14,400 on the remaining €180,000 at 8%, in total €21,200. After the 50% reduction it is €10,600. Stamp duty is €0 for a contract signed from 1 January 2026. Total government charges on this purchase: €10,600."),
  ("A new build at the same €350,000", "On a VAT transaction the transfer fee is €0. If the home qualifies for the 5% rate in full (inside the area and value limits, primary residence), VAT is €17,500. Without the reduced rate it is 19%, €66,500. This is why a resale and a new build at the same headline price cost very different amounts in tax."),
 ],
 "mistakes": [
  "Adding both transfer fees and VAT. A VAT transfer carries no Land Registry fee.",
  "Assuming stamp duty is still charged. It is €0 when at least one party signs on or after 1 January 2026.",
  "Treating capital gains tax as a purchase cost. It is a tax on a later sale.",
  "Forgetting lawyer, agent and local charges, which are not in this total.",
 ],
 "next": [
  "Ask for a written breakdown of the taxes from your lawyer.",
  "Run the VAT and transfer-fee calculators separately if you need the detail of each line.",
  "Budget for the costs that are not taxes: legal fees, the agent, utilities connection and local charges.",
 ],
 "faq": [
  ("What taxes do I pay when buying property in Cyprus?", "On a resale, Land Registry transfer fees on the 3%, 5% and 8% scale with a usual 50% reduction. On a new build, VAT instead, 19% or 5% on the qualifying portion. Stamp duty is €0 from 2026."),
  ("Is stamp duty still charged?", "Not on a contract at least one party signs on or after 1 January 2026, under Law 239(I)/2025."),
  ("Are legal fees included?", "No. Legal fees, the agent's commission and local charges are outside this total."),
  ("Do I pay transfer fees on a new build?", "Not when the transfer is a VAT transaction."),
 ],
 "src": ["dls_fees", "kpmg_stamp", "moi_buy"],
},
"tax-residency": {
 "who": "People who split the year between Cyprus and another country: remote workers, retirees, owners of a home in Cyprus, and anyone asked by an employer, bank or foreign tax office whether they are Cypriot tax resident. It counts days. It does not decide non-dom status, a residence permit or a tax residency certificate, which are separate questions.",
 "ex": [
  ("A second example: two trips abroad", "In 2026 you are in Cyprus on 1 January, leave on 20 March and return on 5 April, then leave on 1 June and return on 1 September. The departure day counts as outside Cyprus and the arrival day counts as inside. Trip 1 gives 16 days outside (12 days from 20 to 31 March and 4 from 1 to 4 April). Trip 2 gives 92 days outside (30 in June, 31 in July, 31 in August). That is 108 days outside, so 365 − 108 = 257 days in Cyprus. The 183-day rule is met."),
  ("A third example: fewer than 183 days, the 60-day rule", "With 108 days in Cyprus the 183-day rule is not met. The 60-day rule can still make you resident if all conditions hold: you do not stay more than 183 days in any other single state, you are not tax resident elsewhere, you spend at least 60 days in Cyprus, you work or run a business or hold an office with a Cyprus tax resident company during the year, and you keep a permanent residence in Cyprus, owned or rented. One missing condition means the rule is not met."),
 ],
 "mistakes": [
  "Counting the day you leave as a day in Cyprus. The day of departure is outside, the day of arrival is inside.",
  "Treating a same-day departure and return as inside Cyprus. Leaving and returning the same day counts as outside; arriving and leaving on the same day counts as inside.",
  "Forgetting that the 60-day rule needs all conditions, including a permanent residence and Cyprus work, business or office.",
  "Mixing up tax years. Residence is tested per calendar year.",
  "Assuming residence in Cyprus ends residence elsewhere. Check the other country and the treaty.",
 ],
 "next": [
  "Keep boarding passes, passport stamps and other proof of travel dates.",
  "If you need a certificate for another country, see the tax residency certificate guide.",
  "Read the non-dom guide if you became resident and want to know how dividends and interest are treated.",
 ],
 "faq": [
  ("How many days make me a Cyprus tax resident?", "More than 183 days in Cyprus in the tax year. The 60-day rule is an alternative if five conditions are all met."),
  ("How are arrival and departure days counted?", "The day of departure counts as outside Cyprus and the day of arrival as inside. Arriving and leaving the same day counts as inside; leaving and returning the same day counts as outside."),
  ("Does the 60-day rule need a Cyprus home?", "Yes. A permanent residence in Cyprus, owned or rented, is one of the conditions."),
  ("Is this a ruling?", "No. It is a planning estimate. The Tax Department decides and may ask for proof of your travel."),
 ],
 "src": ["tax_residency", "bic"],
},
"non-dom": {
 "who": "Tax residents who receive dividends or interest and are not sure what defence contribution they owe: people who recently moved to Cyprus, company owners paying themselves a dividend, and savers. It compares non-dom and domiciled treatment. It does not decide whether you are domiciled and it does not include rent, social insurance or GHS.",
 "ex": [
  ("A second example: a €50,000 dividend", "As a non-dom, defence contribution on the dividend is €0. As a domiciled resident, a dividend out of 2026 profits is charged 5%, €2,500. A dividend received by 31 December 2031 from a Cyprus company out of profits up to the 2025 tax year stays at 17%, €8,500."),
  ("A third example: €10,000 of interest", "A non-domiciled person is outside the contribution on interest, so it is €0. A domiciled resident pays 17% on interest, €1,700, or 3% where total income is under €12,000."),
 ],
 "mistakes": [
  "Thinking non-dom changes the income-tax bands. The 2026 bands are the same either way.",
  "Mixing dividends from 2026 profits with the grandfathered pool: they carry 5% and 17%.",
  "Assuming you are non-dom because you are a foreigner. Domicile is a separate test.",
  "Putting rent in this calculator. Defence contribution on rent is abolished for 2026.",
 ],
 "next": [
  "Read the non-dom guide to see how domicile is tested.",
  "Check the Tax Department's defence-contribution page for the rule that applies to your income.",
  "Pair this with the company-or-self-employed calculator if the dividend comes from your own company.",
 ],
 "faq": [
  ("Does non-dom status reduce income tax in Cyprus?", "No. The 2026 income-tax bands are the same. The difference is defence contribution on dividends and interest."),
  ("What is the defence contribution on dividends in 2026?", "A domiciled resident pays 5% on dividends from 2026 profits, and 17% on dividends received from a Cyprus company by 31 December 2031 out of profits up to the 2025 tax year. A non-domiciled person is outside the contribution."),
  ("What is the rate on interest?", "17% for a domiciled individual, or 3% where total income is under €12,000. A non-domiciled person is outside it."),
  ("Is rent affected?", "The contribution on rent was abolished for 2026."),
 ],
 "src": ["sdc", "bic", "tax_residency"],
},
"stamp-duty": {
 "who": "Buyers and sellers who signed or will sign a Cyprus property contract and want to know whether stamp duty is due. It is mostly about the date: from 1 January 2026 the duty is repealed. The old scale still matters for a contract at least one party signed by 31 December 2025.",
 "ex": [
  ("A second example: the old scale on €300,000", "For a document signed by a party on or before 31 December 2025: nil up to €5,000; then €1.50 per €1,000 or part from €5,001 to €170,000, which is 165 units, €247.50; then €2 per €1,000 or part above €170,000, which is 130 units, €260. In total €507.50, below the €20,000 cap."),
  ("A third example: a €1,000,000 contract signed in 2025", "€247.50 on the band to €170,000, plus €2 for each of the 830 units above it, €1,660, in total €1,907.50. A contract signed from 1 January 2026 on the same price has stamp duty of €0."),
 ],
 "mistakes": [
  "Using the date of the transfer instead of the date a party signed the contract.",
  "Charging old duty on a 2026 contract. Law 239(I)/2025 repealed the Stamp Duty Laws from 1 January 2026.",
  "Rounding per €1,000 down. The wording is 'or part thereof', so each band rounds up.",
 ],
 "next": [
  "Check the signature date on the contract.",
  "Ask your lawyer whether a particular document is a fixed-sum contract.",
 ],
 "faq": [
  ("Is stamp duty abolished in Cyprus?", "Law 239(I)/2025 repealed the Stamp Duty Laws from 1 January 2026."),
  ("What if I signed in December 2025?", "A document signed by at least one party on or before 31 December 2025 still pays the old scale, capped at €20,000."),
  ("What was the old scale?", "Nil up to €5,000, €1.50 per €1,000 or part from €5,001 to €170,000 and €2 per €1,000 or part above that, capped at €20,000."),
  ("Does this affect transfer fees?", "No. Transfer fees are a separate Land Registry charge."),
 ],
 "src": ["kpmg_stamp", "pwc"],
},
"mortgage": {
 "who": "Anyone comparing a loan before speaking to a bank: a buyer working out an affordable price, a borrower comparing 25 and 30 years, or an owner wondering what a rate change would do. It uses the standard fixed-rate annuity. It is not an offer, and it does not know your bank's fees.",
 "ex": [
  ("A second example: €250,000 at 4%, 25 years against 30 years", "At 4% over 25 years the monthly payment is about €1,319.59 and you pay about €395,878 in total, of which about €145,878 is interest. Over 30 years it falls to about €1,193.54 a month, but the total is about €429,674 and interest about €179,674. The longer loan costs about €126 less a month and about €33,800 more over its life. The 4% is an example, not a bank offer."),
 ],
 "mistakes": [
  "Typing the purchase price as the loan. Enter only what you borrow.",
  "Using an advertised rate that is not your offer. Banks quote different rates by profile.",
  "Forgetting fees, a life policy and early-repayment charges, which are outside the result.",
  "Assuming a variable rate stays put. This page models a fixed rate.",
 ],
 "next": [
  "Ask each bank for a written offer showing the rate, fees and insurance.",
  "Compare the total paid, not just the monthly payment.",
  "Read the mortgage comparison guide before choosing between fixed and variable.",
 ],
 "faq": [
  ("How is a mortgage payment calculated?", "With the standard annuity: the loan, the monthly interest rate and the number of months, at a fixed rate."),
  ("Does the payment include fees?", "No. Bank fees, a life policy and early-repayment charges are not included."),
  ("Is this a mortgage offer?", "No. Your bank's rate is the one that counts."),
  ("Why is the total higher on a longer loan?", "More months of interest accumulate on the balance, even though each payment is smaller."),
 ],
 "src": ["moi_buy"],
},
}
