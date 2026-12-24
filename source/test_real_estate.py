# -*- coding: utf-8 -*-
"""Real Estate section and the unpublished sample listing."""
import unittest

import build


# Three developer listings were removed from the site on 24 December 2026.
# These copies keep testing how a published listing is shown; they are not on the site.
REMOVED_LISTINGS = [{'id': 'sample-villa-a',
  'published': True,
  'title': {'en': 'Sample listing', 'ru': 'Пример объявления', 'el': 'Δείγμα αγγελίας'},
  'type': 'villa',
  'city': 'Paphos',
  'area': 'Chloraka',
  'price_eur': 955600,
  'price_from': False,
  'bedrooms': 3,
  'area_m2': 209.5,
  'status': 'available',
  'description': {'en': 'Sample description +VAT.', 'ru': 'Пример описания без НДС.', 'el': 'Δείγμα περιγραφής πλέον ΦΠΑ.'},
  'photos': ['images/properties/sample-villa-a/01.jpg',
             'images/properties/sample-villa-a/01.jpg',
             'images/properties/sample-villa-a/01.jpg',
             'images/properties/sample-villa-a/01.jpg',
             'images/properties/sample-villa-a/01.jpg',
             'images/properties/sample-villa-a/01.jpg']},
 {'id': 'sample-villa-b',
  'published': True,
  'title': {'en': 'Sample listing', 'ru': 'Пример объявления', 'el': 'Δείγμα αγγελίας'},
  'type': 'villa',
  'city': 'Paphos',
  'area': 'Tala',
  'price_eur': None,
  'price_from': False,
  'bedrooms': 6,
  'area_m2': 286,
  'status': 'available',
  'description': {'en': 'Sample description +VAT.', 'ru': 'Пример описания без НДС.', 'el': 'Δείγμα περιγραφής πλέον ΦΠΑ.'},
  'photos': ['images/properties/sample-villa-b/01.jpg',
             'images/properties/sample-villa-b/01.jpg',
             'images/properties/sample-villa-b/01.jpg',
             'images/properties/sample-villa-b/01.jpg',
             'images/properties/sample-villa-b/01.jpg',
             'images/properties/sample-villa-b/01.jpg']},
 {'id': 'sample-project-c',
  'published': True,
  'title': {'en': 'Sample listing', 'ru': 'Пример объявления', 'el': 'Δείγμα αγγελίας'},
  'type': 'project',
  'city': 'Paphos',
  'area': 'Geroskipou',
  'price_eur': 715000,
  'price_from': True,
  'bedrooms': 3,
  'area_m2': 148,
  'status': 'available',
  'description': {'en': 'Sample description +VAT.', 'ru': 'Пример описания без НДС.', 'el': 'Δείγμα περιγραφής πλέον ΦΠΑ.'},
  'photos': ['images/properties/sample-project-c/01.jpg',
             'images/properties/sample-project-c/01.jpg',
             'images/properties/sample-project-c/01.jpg',
             'images/properties/sample-project-c/01.jpg',
             'images/properties/sample-project-c/01.jpg',
             'images/properties/sample-project-c/01.jpg']}]
REMOVED_IDS = ("bellissimo", "olivia", "the-city-home-2")


SAMPLE_IDS = {"bellissimo": "sample-villa-a", "olivia": "sample-villa-b", "the-city-home-2": "sample-project-c"}


def removed(ident):
    return next(row for row in REMOVED_LISTINGS if row["id"] == SAMPLE_IDS[ident])


class RealEstateTests(unittest.TestCase):
    def test_navigation_and_section_list_the_property_guides(self):
        for lang, name in (("en", "Real Estate"), ("ru", "Недвижимость"), ("el", "Ακίνητα")):
            header = build.header(lang, lambda l: "/")
            self.assertIn(f'href="{build.href(build.loc(lang, "/real-estate/"))}"', header)
            self.assertIn(name, header)
            page = build.real_estate_page(lang)
            self.assertIn(name, page)
            self.assertNotIn("example-limassol-apartment", page)
            for ident in REMOVED_IDS:
                self.assertNotIn(f"/real-estate/{ident}/", page)
            self.assertIn(build.PROPERTY_LABELS[lang]["empty"], page)
            self.assertIn("water-tariff-proposal", page)
            self.assertIn(build.href(build.loc(lang, "/calculators/vat/")), page)
            self.assertIn(build.href(build.loc(lang, "/calculators/transfer-fees/")), page)

    def test_sample_listing_is_hidden_and_a_published_one_links_the_price(self):
        published = [row["id"] for row in build.published_listings()]
        self.assertEqual(published, [])
        ids = [row["id"] for row in build.PROPERTIES]
        for ident in REMOVED_IDS:
            self.assertNotIn(ident, ids)
        xml = build.sitemap()
        self.assertIn("https://mycytax.com/real-estate/", xml)
        self.assertIn("https://mycytax.com/ru/real-estate/", xml)
        self.assertIn("https://mycytax.com/el/real-estate/", xml)
        self.assertNotIn("example-limassol-apartment", xml)
        for ident in published:
            # Detail pages are noindex (thin copies of the Real Estate page), so not in the sitemap.
            self.assertNotIn(f"https://mycytax.com/real-estate/{ident}/", xml)
            self.assertNotIn(f"https://mycytax.com/ru/real-estate/{ident}/", xml)
            self.assertNotIn(f"https://mycytax.com/el/real-estate/{ident}/", xml)
        olivia = build.listing_detail("en", removed("olivia"))
        self.assertIn("Price on request", olivia)
        self.assertNotIn("?value=", olivia)
        self.assertNotIn("?price=", olivia)
        self.assertNotIn("?principal=", olivia)
        sample = dict(build.PROPERTIES[0])
        sample["published"] = True
        sample["photos"] = []
        page = build.listing_detail("en", sample)
        self.assertIn("EXAMPLE", page)
        self.assertIn("/calculators/transfer-fees/?value=350000", page)
        self.assertIn("/calculators/vat/?price=350000&amp;area=85", page)
        self.assertIn("/calculators/stamp-duty/?value=350000", page)
        self.assertIn("/calculators/mortgage/?principal=350000", page)
        self.assertIn('class="cta"', page)
        block = build.listings_block("ru", [sample])
        self.assertIn("ПРИМЕР", block)
        self.assertNotIn(build.PROPERTY_LABELS["ru"]["empty"], block)
        self.assertIn(build.PROPERTY_LABELS["en"]["empty"], build.listings_block("en", []))

    def test_water_guide_uses_the_dam_photograph_and_its_sources(self):
        page = build.guide_page("en", "water-tariff-proposal", [])
        self.assertIn("/assets/guides/kouris-dam.jpg", page)
        self.assertIn("Kouris Dam", page)
        self.assertIn("https://commons.wikimedia.org/wiki/File:Kouris_Dam,_Cyprus.jpg", page)
        self.assertIn("https://en.philenews.com/insider/cyprus-uniform-water-charges-cabinet-live/", page)
        self.assertIn("1.2 per cent", page)
        self.assertLess(page.index('class="guide-fig"'), page.index('class="cta"'))
        self.assertIn("€10", build.guide_page("el", "water-tariff-proposal", []))
        self.assertIn("17 ноября 2026", build.guide_page("ru", "water-tariff-proposal", []))

    def test_listing_pages_post_a_request_to_the_contact_form_address(self):
        labels = {"en": "Request info", "ru": "Оставить заявку", "el": "Ζητήστε πληροφορίες"}
        interests = {
            "en": "I'm interested in ",
            "ru": "Меня интересует ",
            "el": "Ενδιαφέρομαι για ",
        }
        xml = build.sitemap()
        self.assertNotIn("/real-estate/thanks/", xml)
        self.assertNotIn("wa.me", build.real_estate_page("en"))
        for lang, label in labels.items():
            section = build.real_estate_page(lang)
            thanks = build.listing_thanks(lang)
            self.assertIn('name="robots" content="noindex,follow"', thanks)
            self.assertIn(build.LISTING_LEAD[lang]["thanks_d"], thanks)
            self.assertNotIn("/real-estate/thanks/", section)
            sample = dict(build.PROPERTIES[0])
            sample["published"] = True
            sample["photos"] = []
            shown = build.published_listings() or [sample]
            section_rows = build.published_listings()
            for item in shown:
                page = build.listing_detail(lang, item)
                title = item["title"][lang]
                detail = build.href(build.loc(lang, f"/real-estate/{item['id']}/"))
                form_at = page.index('id="listing-lead"')
                top = page.index('class="listing-request"')
                self.assertLess(page.index("<h1>"), top)
                self.assertLess(top, page.index('class="gallery"') if 'class="gallery"' in page else form_at)
                self.assertIn(f'<a class="request" href="#listing-lead">{label}</a>', page)
                if section_rows:
                    self.assertIn(f'<a class="request" href="{detail}#listing-lead">{label}</a>', section)
                    self.assertLess(
                        section.index(f'href="{detail}#listing-lead"'),
                        section.index(item["description"][lang][:80]),
                    )
                form = page[form_at:page.index("</form>", form_at)]
                self.assertIn(f'action="https://formsubmit.co/{build.LEADS_EMAIL}"', form)
                self.assertIn('method="POST"', form)
                self.assertIn(f'name="_subject" value="MyCyTax lead: {build.e(title)}"', form)
                self.assertIn('name="_template" value="table"', form)
                self.assertIn('name="_captcha" value="false"', form)
                self.assertIn('name="_honey"', form)
                self.assertIn(
                    f'name="_next" value="{build.absu(build.loc(lang, "/real-estate/thanks/"))}"',
                    form,
                )
                self.assertIn(f'name="listing" value="{build.e(title)}"', form)
                self.assertIn(
                    f'name="page url" value="{build.absu(build.loc(lang, f"/real-estate/{item["id"]}/"))}"',
                    form,
                )
                self.assertIn('<input name="name" required', form)
                self.assertIn('<input name="phone" required', form)
                email = form[form.index('type="email"'):form.index('type="email"') + 80]
                self.assertNotIn("required", email)
                self.assertIn(
                    "<textarea name=\"message\">" + build.e(interests[lang] + title) + "</textarea>",
                    form,
                )
                self.assertIn('name="consent" value="yes" required', form)
                self.assertNotIn("<script", form)
                self.assertNotIn("wa.me", page)
                self.assertNotIn("youtube.com", page)


class CatalogueCardTests(unittest.TestCase):
    def test_vat_status_on_request_and_local_area_units(self):
        expected = {
            "en": ("€955,600 + VAT", "From €715,000 + VAT", "Price on request", "209.5 m²", "286 m²", "148 m²"),
            "ru": ("€955 600 без НДС", "От €715 000 без НДС", "Цена по запросу", "209.5 м²", "286 м²", "148 м²"),
            "el": ("€955.600 πλέον ΦΠΑ", "Από €715.000 πλέον ΦΠΑ", "Τιμή κατόπιν αιτήματος", "209.5 τ.μ.", "286 τ.μ.", "148 τ.μ."),
        }
        for lang, bits in expected.items():
            page = build.listings_block(lang, REMOVED_LISTINGS)
            for bit in bits:
                self.assertIn(bit, page)
            bellissimo = build.listing_detail(lang, removed("bellissimo"))
            self.assertIn(bits[0], bellissimo)
        sample = dict(build.PROPERTIES[0])
        sample["published"] = True
        sample["photos"] = []
        hidden = build.listings_block("en", [sample])
        self.assertIn("€350,000", hidden)
        self.assertNotIn("+ VAT", hidden)
        self.assertIn("85 m²", hidden)
        self.assertIn("85 м²", build.listings_block("ru", [sample]))
        self.assertIn("85 τ.μ.", build.listings_block("el", [sample]))

    def test_notes_on_other_projects_are_not_listings(self):
        labels = {
            "en": ("Notes on other new projects", "Get independent advice"),
            "ru": ("Заметки о других новых проектах", "Независимая консультация"),
            "el": ("Σημειώσεις για άλλα νέα έργα", "Ανεξάρτητη συμβουλή"),
        }
        for lang, (heading, button) in labels.items():
            page = build.real_estate_page(lang)
            guides = 'class="sec">' + build.PROPERTY_LABELS[lang]["guides"]
            self.assertLess(page.index(heading), page.index(guides))
            notes = page[page.index(heading):page.index(guides)]
            self.assertIn(":eden coast", notes)
            self.assertIn(":dream tower", notes)
            self.assertIn(">KEAN<", notes)
            self.assertIn(button, notes)
            self.assertEqual(notes.count(f'href="{build.contact_href(lang, "buy")}"'), 3)
            self.assertNotIn("<img", notes)
            self.assertNotIn("http://", notes)
            self.assertNotIn("https://", notes)
            self.assertNotIn("+ VAT", notes)
            self.assertNotIn("πλέον ΦΠΑ", notes)
            self.assertNotIn("без НДС", notes)
            detail = build.listing_detail(lang, removed("bellissimo"))
            self.assertNotIn(heading, detail)
        en = build.real_estate_page("en")
        notes = en[en.index("Notes on other new projects"):en.index('class="sec">Guides')]
        self.assertIn("From €940,000 on the developer page", notes)
        self.assertIn("From €890,000 on the developer page", notes)
        self.assertIn("BBF sales portfolio", notes)
        self.assertIn("Price on request", notes)
        self.assertIn("Geroskipou, Paphos", notes)
        self.assertIn("Agios Tychonas, Limassol", notes)


if __name__ == "__main__":
    unittest.main()
