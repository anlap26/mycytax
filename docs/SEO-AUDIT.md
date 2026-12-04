# MyCyTax SEO audit

Canonical host: **https://mycytax.com** (`CNAME` is `mycytax.com`). English is the root. Russian is `/ru/`. Greek is `/el/`. GitHub Pages also serves the same files at `https://anlap26.github.io/mycytax/`; that host should not be a second index. The user-site sitemap index at `anlap26/anlap26.github.io` does not list this project. If a Search Console property exists for the subfolder, add `https://anlap26.github.io/mycytax/sitemap.xml` there. Do not point that index at `https://mycytax.com/sitemap.xml` (different host). Prefer the `mycytax.com` property as the one that gets indexed.

This file is the plan. The generator in `source/build.py` and `source/seo_blocks.py` is what the site actually ships.

## 1. Prioritised action plan

### Done in this change (quick wins)

1. Each calculator now has one query-shaped `<title>`, the existing short H1, a single meta description, and an “in 30 seconds” answer directly under the H1.
2. Under the form: how the calculation works, a worked example that uses the 2026 figures already in the page notes, and an explicit list of what is not included.
3. Visible FAQ on every calculator, with matching `FAQPage` JSON-LD. Calculators are `WebApplication` and `SoftwareApplication`. `BreadcrumbList` matches a visible breadcrumb trail.
4. Related-calculation and “what to check next” links. Guides that own a rule point at the calculator. The calculator does not grow a second long article.
5. Sitemap `lastmod` kept, and `hreflang` alternates (en, ru, el, x-default) added on each URL. HTML hreflang was already present.
6. `robots.txt` disallows feeds, `/embed/` (the frames are `noindex`) and `/*?` so campaign parameters are not treated as extra URLs. Canonicals stay on the clean path.
7. Lead images keep width, height and high fetch priority. Extra guide photos are lazy-loaded. Calculator script stays `defer`.
8. Trezor stays the existing box on the crypto guide, and the existing button on the storage guide. Both are marked `<!-- TREZOR_AFFILIATE_SLOT -->`, with the disclosure already on the page. No pop-up.

### Next, after launch

1. In Search Console, inspect the ten calculator URLs and the `for-foreigners` hub. Request indexing only for URLs whose live HTML shows the new answer block.
2. Watch queries that mix “calculator” and “guide”. If a country guide and `compare-countries` start sharing the same query, keep the guide as the treaty page and the calculator as the number. Do not add another “Cyprus vs Portugal” URL.
3. The Tax Department’s older “individuals” page still shows pre-2026 bands. Keep citing the 2026 reform pages. If that old page is updated, re-read the bands before editing `source/seo_blocks.py`.
4. Core Web Vitals: the pages are static. The remaining risk is the AdSense script in `<head>`. It is third-party and consent-gated. Do not add more tags to `<head>`.

### Do not do

- Do not merge the country guides into the comparison calculator. The calculator is one number. The guide is the treaty.
- Do not invent a salary or crypto calculator on top of pages that already explain those rules without a worked official scale this site has pinned down.
- Do not noindex Greek or Russian. They are real translations with their own hreflang.

## 2. Cluster architecture

| Cluster | Intent | Owns the query | Does not also rank for |
| --- | --- | --- | --- |
| Purchase taxes | “how to calculate” transfer fees, VAT, stamp duty, total purchase cost | `/calculators/transfer-fees/`, `/vat/`, `/stamp-duty/`, `/purchase-costs/` | A second article that repeats the scale |
| Sale and rent | capital gains, rental income tax, yield | `/calculators/capital-gains/`, `/calculators/rental-yield/` | Crypto gains (different statute; the CGT page says so) |
| Borrowing | mortgage payment | `/calculators/mortgage/` | A published market rate (the page refuses one) |
| Residence and non-dom | what non-dom changes, dividends, interest | `/calculators/non-dom/` plus guides `/guides/non-dom/` and `/guides/tax-residency/` | A claim that non-dom removes income tax |
| Business | company at 15% versus personal bands | `/calculators/company-or-self-employed/` and `/guides/for-foreigners/companies/` | Social insurance (named as excluded) |
| Proof of residence | “Cyprus tax residency certificate”, “how to apply”, form T.F. 126 | `/guides/for-foreigners/tax-residency-certificate/` | The 60-day / 183-day test itself (that stays on `/guides/tax-residency/`) |
| Cross-border | Cyprus versus another country, treaties, moving | `/guides/for-foreigners/` and `/guides/for-foreigners/cyprus-vs-…/` | The comparison calculator repeating the treaty text |
| One-number comparison | the same income through two scales | `/calculators/compare-countries/` | A full country guide |
| How-to / deadlines | TIN, return, GESY, first 90 days | resident handbook and relocation guides | Calculator maths |
| Custody | where a coin sits, not the tax rate | `/guides/store-savings-and-crypto/` | A second hardware-wallet landing page |

### Title, description and H1

- `<title>`: the query, then ` | MyCyTax`. Example: `Cyprus property transfer fees calculator | MyCyTax`.
- Meta description: the existing calculator sentence (what the tool does and the 2026 limit). One sentence, no keyword list.
- H1: the short name already in `CALCS` (`Property transfer fees`). One H1.
- H2s, in order: In 30 seconds; How the calculation works; A worked example; What this does not include; Sources; Related calculations; What to check next; Popular tax questions.
- Guides keep their article title as the H1 and add “In 30 seconds” from the meta description, so the description and the answer do not diverge.

### Internal links

- Under every calculator: the next calculators in the same cluster, then the guide that states the rule.
- Under a guide that has a calculator: “Related calculations” with the anchor equal to the calculator’s H1.
- Country pages stay children of `/guides/for-foreigners/`. The comparison calculator links the Portugal and UAE guides instead of copying them.
- Commercial paths (`/services/`, `/property-consultation/`, `/real-estate/`) already sit in the header, the consultation card and the property pages. They were not given new doorway URLs.

### Inheritance tax guide (4 December 2026)

- Query gap: autocomplete and related searches centre on “does Cyprus have inheritance tax”, “is there inheritance tax in Cyprus”, “Cyprus inheritance tax rate”, and the Russian and Greek equivalents («налог на наследство на Кипре», «φόρος κληρονομιάς κύπρος»). The site had no page on it.
- The guide has a keyword-first title (under 60 characters with the brand), a 149–151 character description, a 30-second answer, FAQ, HowTo and Breadcrumb JSON-LD, and no Sources block.
- Inbound links: selling and taxes, taxes overview, title deeds, buying as a foreigner, and the foreigners hub. The capital-gains calculator also points here.

### Tax residency certificate guide (3 December 2026)

- Query gap: autocomplete offers “cyprus tax residency certificate”, “… for individuals”, “… form”, “application for …” and, in Russian, “сертификат налогового резидента кипр”; Greek offers “πιστοποιητικό φορολογικής κατοικίας κύπρος”. The site had no page on it.
- The guide has a keyword-first title (under 60 characters with the brand), a 155-character description, a longer “In 30 seconds” answer (the optional `answer` field in the guide JSON), FAQ, HowTo and Breadcrumb JSON-LD, and no Sources block (the page shows no outbound citations).
- Inbound links: tax residency, relocating, treaties, foreigners hub, tax-code handbook, cost and tax, digital nomad.

### Trezor central value

`window.TREZOR_AFFILIATE_URL` in `source/static/affiliates.js` is the only place for the Trezor partner link. Every slot (`<!-- TREZOR_AFFILIATE_SLOT -->`: crypto guide box, storage guide button, certificate guide button) reads it, carries `rel="sponsored nofollow noopener"` and the affiliate disclosure. If the value is `#TREZOR_AFFILIATE_URL` the slots are rendered with `hidden` and the page script keeps them hidden.

## 3. Search Console checklist after launch

1. Property: URL-prefix `https://mycytax.com/`. Submit `https://mycytax.com/sitemap.xml`. Confirm the fetched sitemap shows `lastmod` and hreflang.
2. URL inspection on `/`, `/calculators/transfer-fees/`, `/calculators/non-dom/`, `/guides/for-foreigners/crypto/`. Live HTML should show one H1, the answer block, and canonical `https://mycytax.com/...`.
3. Page indexing: ignore `/embed/` (robots disallow and `noindex` on the frames) and the three feeds.
4. Enhancements: FAQ and software-app rich results. Open any “parsing error” and compare it with the JSON-LD on that URL. Breadcrumbs should list Home → Calculators → the page.
5. Performance → Core Web Vitals, mobile first. These pages have no layout shift from the answer block (it is in the HTML). A poor LCP is the lead image or AdSense, not the calculator script (`defer`).
6. Queries and CTR after a few weeks: filter “calculator”, “transfer fee”, “non-dom”, “stamp duty 2026”. If CTR is weak, edit the `<title>` in `source/seo_blocks.py` only. Do not add a second page.
7. Do not delete `google62249645dc64d12b.html`. The build rewrites that verification file on purpose so a rebuild cannot drop it.
8. The github.io subfolder is a mirror. If it is a separate property, expect “duplicate, Google chose different canonical”. That is the `mycytax.com` canonical working. Do not remove the canonical to “help” the mirror.

## Local check (2 December 2026)

Lighthouse, headless Chrome, against the built files on localhost:

| Page | Performance | Accessibility | Best practices | SEO |
| --- | --- | --- | --- | --- |
| Homepage | 99 | 100 | 100 | 100 |
| Transfer-fees calculator | 100 | 100 | 100 | 100 |

A structural pass on the homepage, both calculators above, the crypto guide and the storage guide found one H1, a canonical with no query string, four hreflang alternates, and JSON-LD that parses. The storage guide’s `<title>` is the existing article title and is longer than 70 characters. It was not shortened, so the URL that already ranks keeps its heading.

The embed code box was missing a label. It now has an `aria-label`, which is what moved the calculator accessibility score to 100.

## Sources for the numbers in the new blocks

The worked examples use only figures already stated in the calculator notes: Land Registry bands and the 50% reduction, VAT 19% / 5% limits, stamp duty €0 from 1 January 2026 (Law 239(I)/2025), CGT 20% and the €30,000 / €50,000 / €150,000 exemptions, income-tax bands nil to €22,000 then 20 / 25 / 30 / 35, defence contribution 5% or 17% or nil, corporate tax 15%, GHS 2.65% of gross rent, Portugal / Malta / Greece / UAE headlines as already cited on the comparison calculator. They are illustrations, not assessments.
