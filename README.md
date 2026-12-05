# MyCyTax

Trilingual (English, Russian, Greek) calculators and guides for Cyprus property taxes. English is the primary language. The publisher is Anna, based in Cyprus. Contact: info@mycytax.com.

The site is published from `anlap26/mycytax` on GitHub Pages. The public origin is https://mycytax.com/.

## Как править сайт

Откройте https://mycytax.com/admin/ . На странице входа выберите вход по токену GitHub (отдельного сайта для входа нет).

Токен создаётся на GitHub: Settings → Developer settings → Personal access tokens → Fine-grained tokens. В нём должно быть:

- доступ **только к репозиторию anlap26/mycytax** (не к другим репозиториям и не «все репозитории», если можно выбрать один);
- разрешение **Contents: Read and write**.

Без записи в `anlap26/mycytax` панель откроется, но не сможет сохранить текст. Токен показывается один раз — сохраните его. Никому его не отправляйте. Если токен потерялся, удалите его на GitHub и создайте новый.

В панели можно править справочники и страницы «О сайте», «Конфиденциальность», «Файлы cookie» и «Условия». Обязателен русский текст. Английский и греческий можно не заполнять: на этих языках покажется русский текст, а страница не попадёт в поиск, пока перевод не будет добавлен. Адрес новой страницы можно оставить пустым — он соберётся из русского заголовка латинскими буквами. Уже опубликованный адрес лучше не менять.

Калькуляторы из панели не меняются. После сохранения страница на сайте обновляется сама, обычно через несколько минут.

Заголовок справочника пишите ясным и интересным: из него должно быть понятно, о чём страница. Не используйте кликбейт. У каждого справочника нужна картинка шириной не меньше 1200 пикселей; лучше пропорция 16:9, например 1200×675. В JSON это поле `image`: `src` — имя файла в `source/static/guides/` (без папок), плюс `width`, `height` и `alt` на каждом языке. Берите только изображение, которое можно публиковать. Если такой картинки нет, сборка рисует карточку 1200×675 в цветах сайта с заголовком страницы и ставит её главной картинкой, картинкой Open Graph и картинкой Article.

## Editing

- **In the browser:** https://mycytax.com/admin/ (Sveltia CMS, `admin/config.yml`). Sign in with a GitHub fine-grained token that has *Contents: Read and write* on `anlap26/mycytax`. Token login only; there is no OAuth server.
- **By hand:** one JSON file per guide in `source/content/guides/` and one per page in `source/content/pages/` (`about`, `privacy`, `cookies`, `terms`). Russian (`ru`) is required; `en` and `el` are optional. A missing translation falls back to the Russian text and that language page is marked `noindex`.
- The page address is the `slug` field, otherwise the file name, otherwise the Russian title in Latin letters. `seq` sets the order on the home page (empty goes last).

Guide fields: `title`, `description`, `body` (paragraphs separated by a blank line, `## ` headings, optional `- ` lists and `[text](https://…)` links), `faq` (`q`, `a`), `sources` (`name`, `url`).

Write a clear, interesting headline that says what the page is about. Do not use clickbait. Every guide needs an image at least 1200 pixels wide; 16:9 (for example 1200×675) is the size to aim for. Set `image` in the guide JSON: `src` is a file name in `source/static/guides/` (no folders), plus `width`, `height` and `alt` in each language. Use only a picture you have the right to publish. If the guide has no image that wide, the build draws a 1200×675 card in the site colours with the page title, and uses it as the lead image, the Open Graph image and the Article image.

## Build

From the repository root:

```bash
BASE=https://mycytax.com python3 source/build.py
```

The build needs Pillow (`pip install pillow`) to draw the 1200×675 title card for a guide that has no image at least 1200 pixels wide.

`BASE` is the site origin with no trailing slash. The path inside it becomes the link prefix.

When the domain **mycytax.com** is connected, rebuild and redeploy with:

```bash
BASE=https://mycytax.com python3 source/build.py
```

Point the domain at the host that serves this site root, then set `BASE` to `https://mycytax.com` so canonical URLs, the sitemap and hreflang use the new origin. No calculator logic changes.

## Ads

Advertising boxes in the HTML stay empty until an ad unit is approved. The pages load the AdSense script. A cookie banner on every page sets Google Consent Mode v2 (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`) to denied until the visitor presses Accept. Reject keeps the four signals denied. The choice is stored in this browser as `mycytax-consent` (localStorage). Cookie settings in the footer opens the banner again. The consent default is in the page before the AdSense script and before gtag.

`source/site.json` has an empty `ga4_measurement_id`. When it is a `G-…` id, the build adds the gtag snippet after that consent default. `bing_msvalidate` is empty and is not rendered; paste a Bing code there to add `<meta name="msvalidate.01">`. Bing can also import the site from Google Search Console.

When an AdSense publisher ID exists, add a file named `ads.txt` at the site root (the same folder as `index.html`) with one line:

```text
google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0
```

Replace `pub-XXXXXXXXXXXXXXXX` with the real publisher ID. Do not publish a placeholder ID. Then put the ad unit code inside the elements marked `data-ad`. The consent banner for visitors in the EEA is already on every page.

## Партнёрские ссылки

Блок «Полезные сервисы» берётся из `source/partners.json`. Его нет в панели сайта. Пока поле `affiliate_url` пустое, ссылка ведёт на обычный адрес из `url` (сейчас это главная страница Currencies Direct).

Когда придёт партнёрская ссылка, вставьте её в `affiliate_url` нужного сервиса. Адрес должен начинаться с `https://`. Поле `url` не стирайте: если `affiliate_url` снова очистить, сайт вернётся на обычную страницу. Неверная вставка, не на `https://`, не подменяет ссылку.

```json
"url": "https://www.currenciesdirect.com/",
"affiliate_url": "https://www.currenciesdirect.com/your-affiliate-link"
```

Список `applies_to` — это страницы, на которых сервис показан: `guides/<адрес>` и `calculators/<адрес>`. Сейчас это покупка, оплата из-за рубежа, аренда, ипотека и переезд или резидентство. На остальных страницах блока нет. После сохранения файла в `main` сайт пересобирается сам.

## Partner links

The “Useful services” box is read from `source/partners.json`. It is not edited in the CMS. While `affiliate_url` is empty, the link is the public homepage in `url`.

When an affiliate link arrives, paste it into that partner’s `affiliate_url`. It must start with `https://`. Keep `url` as the public homepage so clearing `affiliate_url` restores it. A value that is not an `https://` link does not replace the homepage.

`applies_to` lists the guides and calculators that show the partner (`guides/<slug>`, `calculators/<slug>`): buying property, paying from abroad, rent, mortgage, and moving or residency. Other pages do not show the box. A push of this file to `main` rebuilds the site.

## Партнёрские кнопки (один файл)

Кнопки Ledger, Trezor, Binance, Bybit, Interactive Brokers, NordVPN, Surfshark и Proton VPN читают адреса из `source/static/affiliates.js`. На сайте тот же файл лежит как `assets/js/affiliates.js`. Пока значение выглядит как `#AFFILIATE_LEDGER`, подставьте вместо него ссылку `https://…`, когда она будет. Ключ не переименовывайте. Адрес с пробелом или не на `https://` сборку останавливает. В текст страницы ссылку не вставляют.

В справочнике кнопка — это отдельная строка `!!ledger|Текст кнопки` или `!!ledger|Текст кнопки|Короткая подпись`. Калькуляторы берут ключ из сборщика и тот же файл. На страницах с кнопками есть короткое раскрытие и ссылка на страницу «Партнёрские ссылки».

Ключи `genki` и `semrush` в файле зарезервированы. Пока ни одна страница их не показывает.

## Partner buttons (one file)

The Ledger, Trezor, Binance, Bybit, Interactive Brokers, NordVPN, Surfshark and Proton VPN buttons read their addresses from `source/static/affiliates.js`. The site serves the same file at `assets/js/affiliates.js`. While a value looks like `#AFFILIATE_LEDGER`, replace it with the `https://…` link when you have it. Do not rename the key. A value with a space, or one that is not `https://`, stops the build. Do not paste the link into the page text.

In a guide, a button is its own line: `!!ledger|Button label` or `!!ledger|Button label|Short note`. Calculators take their key from the build and the same file. Pages with buttons carry a short disclosure and a link to the Affiliate links page.

The keys `genki` and `semrush` are reserved in the file. No page shows them yet.

## Publishing

A push to `main` that touches `source/` starts the **Build site** workflow (`.github/workflows/build.yml`). It runs `python3 source/build.py` with `BASE=https://mycytax.com` and, when the generated pages changed, commits them back to `main`. Pages keeps serving `main` / root. `CNAME` is `mycytax.com` and is rewritten on every build. A normal push already starts a Pages deployment. A commit this workflow pushes does not, so the workflow requests a Pages build only after its own commit, and also on a manual run. Pull requests run the build as a check. The workflow does not run for an `admin/`-only push; GitHub Pages still publishes that push, which is how the editor itself is served. A commit that only changes `source/content/telegram-posted.json` does not rebuild the site.

The same workflow also runs at 12:00 and 20:00 UTC. The build reads the five latest headlines per language from `https://cynews24.net/news-sitemap.xml` (a short timeout) and places them on each language home page and at the end of each guide. If that fetch fails, those blocks link to `https://cynews24.net/ru/`, `/en/` or `/el/` and the build still succeeds. The footer on every page links to the same language home under “Our projects”. A scheduled run still starts **Post to Telegram** when the build succeeds. Guides already recorded in `source/content/telegram-posted.json` are not sent again, and the rebuild does not commit that file.

## IndexNow

`source/site.json` holds `indexnow_key`, a random 32-character hex key. Every build writes that key to `/<key>.txt` at the site root (`https://mycytax.com/<key>.txt`). Do not edit the generated text file; change the key in `source/site.json` if you ever rotate it.

A push to `main` that changes `source/` is submitted by **Build site** after GitHub Pages publishes the new sitemap. The payload goes to `https://api.indexnow.org/indexnow` with `host` `mycytax.com` and `keyLocation` pointing at the key file. The URL list is the sitemap. A push that does not rebuild the site is handled by **IndexNow** (`.github/workflows/indexnow.yml`): changed sitemap URLs when the diff maps to pages, otherwise every URL in the sitemap. A README-only push sends nothing.

## Telegram

After **Build site** succeeds on `main`, **Post to Telegram** (`.github/workflows/telegram.yml`) posts each new guide once to `@mycytax` and `@mycytaxen`. The Russian message is the Russian title, the short description and a link to `https://mycytax.com/ru/guides/<slug>/` (the default-language URL is used only when that Russian page is not in the build). The English message is the English title, the short description and a link to `https://mycytax.com/guides/<slug>/`. If a new guide has no English title, description and text yet, the English channel is skipped until that text exists. `source/content/telegram-posted.json` records Russian and English separately. Guides that already existed are marked for both languages and are not posted. Editing a guide does not post it again.

The bot token is the repository secret `TELEGRAM_BOT_TOKEN`. If that secret is missing, the job logs a notice and exits successfully without changing the state file. Run the workflow manually with **dry run** to print the message without sending it.

## Form

The contact form posts to FormSubmit at info@mycytax.com. The first submission sends a confirmation email to that address. Messages are not delivered until that link is opened.


## Related pages

Every guide and calculator ends with a same-language «Читайте также» / Related guides / Διαβάστε επίσης block (4–6 links). It is built automatically by `source/build.py` (`related_pages_html`). After a daily batch, the **Build site** workflow refreshes the blocks. Locally: `python3 source/build.py`.
