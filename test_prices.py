"""Price examples in copy must follow the same pack data as the calculator."""
import re
import shutil
import subprocess
import unittest
from unittest.mock import patch

import build


class PriceExamples(unittest.TestCase):
    def test_build_rejects_packs_beaten_by_smaller_orders(self):
        for product, size, price in (("sweatpants", "10", 100.95), ("sweatpants", "5", 56.95),
                                     ("hoodie", "3", 64), ("zip-hoodie", "3", 83.85)):
            with self.subTest(product=product, size=size), patch.dict(build._PRICES, clear=True):
                prices = build.read_json(build.CONTENT + "/prices.json")
                row = next(p for p in prices["products"] if p["id"] == product)
                row["packs"][size] = price
                with patch.object(build, "read_json", return_value=prices):
                    with self.assertRaisesRegex(ValueError, product):
                        build.load_prices("en")
                    self.assertFalse(build._PRICES)

    def test_finnish_joggers_follow_hoodie_pack_and_pickup_threshold(self):
        prices = build.read_json(build.CONTENT + "/prices.json")
        next(p for p in prices["products"] if p["id"] == "hoodie")["packs"]["3"] = 49.95
        prices["free_shipping_from"] = 85
        with patch.object(build, "load_prices", return_value=prices):
            html = build.read_page(build.CONTENT + "/fi/articles/sweatpants.json", "fi")["body_html"]
        self.assertIn("kolme hupparia 49,95 €", html)
        self.assertIn("vähintään 85 €", html)

    def test_local_pack_examples_follow_repricing(self):
        for lang, file, changes, articles in [
            ("sv", "prices-sv.json", {"sweatshirt": ("10", 1049), "hoodie": ("10", 1299),
                                     "polo": ("10", 709)},
             {"deals": ("1 049 kr", "1 299 kr", "709 kr"),
              "cheapest": ("1 049 kr",), "where-to-buy": ("129,90 kr",)}),
            ("de", "prices.json", {"sweatshirt": ("5", 56.95)}, {"sweatshirts": ("11,39 €",)}),
        ]:
            prices = build.read_json(build.CONTENT + "/" + file)
            for row in prices["products"]:
                if row["id"] in changes:
                    size, value = changes[row["id"]]
                    row["packs"][size] = value
            with patch.object(build, "load_prices", return_value=prices):
                for key, amounts in articles.items():
                    path = f"{build.CONTENT}/{lang}/articles/{key}.json"
                    page = build.read_page(path, lang)
                    for amount in amounts:
                        self.assertIn(amount, str(page))

    def test_january_copy_in_real_articles(self):
        import json
        from pathlib import Path

        languages = build.read_json(Path(build.CONTENT) / "languages.json")
        config = patch.dict(build.LANG_CFG, {entry["lang"]: entry for entry in languages})
        config.start()
        self.addCleanup(config.stop)
        for lang in build.PRICE_L10N:
            prices = build.load_prices(lang)
            note = build.joggers_note(lang, prices, prices["products"])
            for key in ("deals", "sweatpants", "tracksuit", "cheapest", "sweatshirts", "where-to-buy", "kids"):
                path = Path(build.CONTENT) / lang / "articles" / (key + ".json")
                if not path.exists():
                    continue
                with self.subTest(lang=lang, key=key):
                    raw = path.read_text(encoding="utf-8")
                    self.assertNotIn("31 gennaio 2027", raw)
                    self.assertNotIn("31 de enero de 2027", raw)
                    page = build.read_page(path, lang)
                    self.assertNotIn("{{TEE:joggers}}", json.loads(raw)["description"])
                    self.assertNotIn("{{JOGGERS_NOTE}}", page["body_html"])
                    if not note:
                        continue
                    src = json.loads(raw)
                    quoted = re.search(r"{{TEE:joggers(?:Hood|Crew|Zip|PLN|ThreeSingles)?}}", src["quick_answer"])
                    self.assertEqual(note in page["quick_answer"], bool(quoted))
                    blocks = r"<(table|li|p)\b[^>]*>(.*?)</\1>"
                    before = re.findall(blocks, src["body_html"], re.S)
                    after = re.findall(blocks, page["body_html"], re.S)
                    for (tag, original), (_, rendered) in zip(before, after, strict=True):
                        if re.search(r"{{TEE:(?:joggers(?:Hood|Crew|Zip|ThreeSingles)?|sweatpants:pack:1)}}", original):
                            if tag == "table":
                                rendered = rendered.split("</caption>")[0]
                            self.assertEqual(rendered.count(note), 1)
                    with patch.dict(prices, checked="2027-02-01"):
                        later = build.read_page(path, lang)
                        self.assertNotIn(note, json.dumps(later, ensure_ascii=False))
                        self.assertNotIn("{{JOGGERS_NOTE}}", later["body_html"])
                    for src, dst in zip(json.loads(raw)["faq"], page["faq"], strict=True):
                        if "{{TEE:joggers}}" in src["a"] or "{{TEE:joggersCrew}}" in src["a"]:
                            self.assertIn(note, dst["a"])

    def test_joggers_deadline_survives_price_expansion(self):
        prices = {"currency": "EUR", "checked": "2027-01-01", "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}},
            {"id": "sweatpants", "price": 11.95},
        ]}
        article = {"quick_answer": "Classic", "body_html": "{{TEE:joggers}} €{{JOGGERS_NOTE}}"}
        with patch.object(build, "load_prices", return_value=prices), patch.object(build, "read_json", return_value=article):
            page = build.read_page("example.json", "fr")
            self.assertEqual(page["quick_answer"], "Classic")
            self.assertIn("11,95 €", page["body_html"])
            self.assertIn("31 janvier 2027", page["body_html"])

    def test_joggers_note_matches_price_period_and_model(self):
        item = {"id": "sweatpants", "price": 11.95, "path": "/test"}
        prices = {"currency": "EUR", "checked": "2027-01-31", "products": [item, {"id": "t-shirt", "price": 7, "path": "/tee"}], "quantities": [1]}
        deadlines = {
            "de": "31. Januar", "nl": "31 januari", "fr": "31 janvier",
            "en": "31 January", "es": "31 de enero", "fi": "31.1.2027",
            "it": "31 gennaio", "pl": "31 stycznia", "pt": "31 de janeiro", "sv": "31 januari",
        }
        for lang, deadline in deadlines.items():
            prices["currency"], item["price"] = ("SEK", 125) if lang == "sv" else ("EUR", 11.95)
            with self.subTest(lang=lang), patch.object(build, "load_prices", return_value=prices):
                self.assertIn(deadline, build.calculator_html(lang, {}))
                self.assertIn(deadline, build.price_table_html(lang))
                self.assertNotIn(deadline, build.price_table_html(lang, ["t-shirt"]))
                with patch.dict(prices, checked="2027-02-01"):
                    self.assertNotIn(deadline, build.calculator_html(lang, {}))
                with patch.dict(item, price=16.95):
                    self.assertNotIn(deadline, build.price_table_html(lang))

    def test_table_and_calculator_explain_single_item_size_prices(self):
        item = {"id": "t-shirt", "price": 7, "path": "/test"}
        for lang in build.PRICE_L10N:
            prices = {"currency": "SEK" if lang == "sv" else "EUR", "products": [item], "quantities": [1]}
            with self.subTest(lang=lang), patch.object(build, "load_prices", return_value=prices):
                self.assertNotIn("XXXL", build.calculator_html(lang, {}))
                item["price_xxxl"] = 91
                for html in (build.calculator_html(lang, {}), build.price_table_html(lang)):
                    self.assertIn(build.esc(build.CALC_LIMIT[lang]), html)
                    self.assertIn("XXXL", html)
                    self.assertIn(build.fmt_money(prices, lang, 91), html)
                del item["price_xxxl"]

    def test_table_uses_same_price_snapshot_for_date_and_amounts(self):
        polo = {"id": "polo", "price": 11, "packs": {"10": 63.95}}
        prices = {"currency": "EUR", "checked": "2027-01-01", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}}, polo]}
        text = ("December 2026 | {{TEE:checked}} {{TEE:polo:pack:1}} {{TEE:polo:pack:10}} "
                "{{TEE:polo:unit:10}} {{TEE:polo:save:10}}")
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "en")["body_html"],
                             "December 2026 | 2027-01-01 11.00 63.95 6.40 46.05")
            prices.update(currency="SEK", checked="2027-02-01")
            polo["packs"]["10"] = 65
            self.assertEqual(build.read_page("test.json", "sv")["body_html"],
                             "December 2026 | 2027-02-01 11 65 6,50 45")
            polo["packs"]["10"] = 110
            with self.assertRaisesRegex(ValueError, "No saving"):
                build.read_page("test.json", "sv")
            del polo["packs"]["10"]
            with self.assertRaises(KeyError):
                build.read_page("test.json", "sv")

    def test_swedish_examples_require_free_pickup_and_cheaper_sweatshirt(self):
        prices = {"currency": "SEK", "shipping": 49, "free_shipping_from": 610, "products": [
            {"id": "t-shirt", "price": 69, "packs": {"3": 149, "5": 229, "10": 409}},
            {"id": "polo", "packs": {"10": 719}},
            {"id": "hoodie", "price": 225, "packs": {"10": 1289}},
            {"id": "sweatshirt", "price": 179}]}
        text = "{{TEE:team}} {{TEE:hoodieExtra}} {{TEE:hoodie:pack:10}}"
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "sv")["body_html"], "2826 46 1 289")
            prices["free_shipping_from"] = 3000
            with self.assertRaisesRegex(ValueError, "free pickup"):
                build.read_page("test.json", "sv")
            prices["free_shipping_from"] = 610
            prices["products"][-1]["price"] = 225
            with self.assertRaisesRegex(ValueError, "no longer cheaper"):
                build.read_page("test.json", "sv")

    def test_separate_packs_cross_pickup_threshold(self):
        prices = {"currency": "EUR", "shipping": 6, "free_shipping_from": 80, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}},
            {"id": "sweatpants", "packs": {"3": 32}},
            {"id": "hoodie", "packs": {"3": 47.99}},
            {"id": "sweatshirt", "packs": {"3": 31}},
            {"id": "zip-hoodie", "packs": {"3": 62}}]}
        text = "{{TEE:hoodThree}} {{TEE:hoodThreeDelivered}} {{TEE:crewThree}} {{TEE:zipThree}}"
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "en")["body_html"],
                             "79.99 85.99 63.00 94.00")
            prices["products"][1]["packs"]["3"] = 32.01
            self.assertEqual(build.read_page("test.json", "en")["body_html"],
                             "80.00 80.00 63.01 94.01")

    def test_jogger_packs_and_unit_prices(self):
        prices = {"currency": "EUR", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}},
            {"id": "sweatpants", "price": 15, "packs": {"3": 32, "5": 48, "10": 91.95}}]}
        text = "{{TEE:joggersPack3}} {{TEE:joggersEach3}} {{TEE:joggersEach5}} {{TEE:joggersEach10}}"
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "fr")["body_html"],
                             "32,00 10,67 9,60 9,20")
            del prices["products"][1]["packs"]["3"]
            with self.assertRaises(KeyError):
                build.read_page("test.json", "fr")

    def test_jogger_savings_use_pack_total_before_rounding(self):
        joggers = {"id": "sweatpants", "price": 12, "packs": {"5": 48, "10": 91.95}}
        prices = {"currency": "EUR", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}}, joggers]}
        text = "{{TEE:joggersSave5}} {{TEE:joggersSave10}} {{TEE:joggersEach10}}"
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "de")["body_html"], "12,00 28,05 9,20")
            for price in (9.60, 9):
                joggers["price"] = price
                with self.assertRaisesRegex(ValueError, "No saving"):
                    build.read_page("test.json", "de")

    def test_joggers_and_tops_sold_separately(self):
        prices = {"currency": "EUR", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}},
            {"id": "sweatpants", "price": 13.95}, {"id": "hoodie", "price": 22.95},
            {"id": "sweatshirt", "price": 17.95}, {"id": "zip-hoodie", "price": 29.95}]}
        text = "{{TEE:joggers}} {{TEE:joggersHood}} {{TEE:joggersCrew}} {{TEE:joggersZip}}"
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "pt")["body_html"],
                             "13,95 36,90 31,90 43,90")
            with patch.object(build, "read_json", return_value={"body_html": "{{TEE:joggersPLN:compact}}"}):
                self.assertEqual(build.read_page("test.json", "pl")["body_html"], "60")
            prices["currency"] = "SEK"
            for item, amount in zip(prices["products"][1:], [130, 210, 170, 300]):
                item["price"] = amount
            self.assertEqual(build.read_page("test.json", "sv")["body_html"],
                             "130 340 300 430")

    def test_print_quote_and_pickup_are_separate(self):
        text = "{{TEE:twenty}} {{TEE:freeFrom}} {{TEE:hundred+246}} {{TEE:each100+246}}"
        self.assertEqual(self.render(text, "pt", ten=30), "60,00 80,00 546 5,46")
        self.assertEqual(self.render(text, "pl", shipping=9), "81,90 80,00 655,50 6,56")

    def test_workwear_single_and_pack_prices(self):
        prices = {"currency": "EUR", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 20, "10": 36}},
            {"id": "polo", "price": 11, "packs": {"10": 70}},
            {"id": "hoodie", "price": 22, "packs": {"10": 130}},
            {"id": "long-sleeve", "price": 10, "packs": {"10": 59.95}},
            {"id": "zip-hoodie", "price": 29, "packs": {"10": 164.95}}]}
        text = ("{{TEE:outfitSingle}} {{TEE:employee}} {{TEE:longSleeveEach}} "
                "{{TEE:zipHoodieSingle}} {{TEE:zipHoodieEach}} {{TEE:zipExtra}}")
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": text}):
            self.assertEqual(build.read_page("test.json", "pl")["body_html"],
                             "47,00 27,20 6,00 29,00 16,50 7,00")

    def test_festival_pack_and_delivery(self):
        prices = {"currency": "EUR", "shipping": 6, "home_delivery": 7,
                  "free_shipping_from": 80, "products": [
                      {"id": "t-shirt", "price": 7, "packs": {"3": 14.95, "5": 20, "10": 35}},
                      {"id": "tank-top", "price": 5.95}, {"id": "shorts", "price": 10.95},
                      {"id": "hoodie", "price": 20.95}]}
        text = ("{{TEE:festivalExact}} {{TEE:festival:compact}} "
                "{{TEE:festivalPickup:compact}} {{TEE:festivalHome:compact}} "
                "{{TEE:festivalFee:compact}} {{TEE:pickupRate:compact}} "
                "{{TEE:homeRate:compact}} {{TEE:freeFrom:compact}} {{TEE:three}}")
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"quick_answer": text}):
            self.assertEqual(build.read_page("test.json", "fi")["quick_answer"], "52,80 53 59 60 6 6 7 80 14,95")
            prices["products"][0]["packs"]["3"] = 42.15
            self.assertEqual(build.read_page("test.json", "fi")["quick_answer"], "80,00 80 80 87 0 6 7 80 42,15")
            prices.update(shipping=8.50, home_delivery=10, free_shipping_from=81)
            self.assertEqual(build.read_page("test.json", "fi")["quick_answer"],
                             "80,00 80 89 90 8,50 8,50 10 81 42,15")

    def render(self, text, lang="en", ten=40.95, currency="EUR", polo=60, hoodie=120,
               three=14.95, shipping=6, free=80):
        prices = {"currency": currency, "shipping": shipping, "free_shipping_from": free,
                  "products": [
                      {"id": "t-shirt", "price": 7, "packs": {"3": three, "5": 20, "10": ten}},
                      {"id": "v-neck", "packs": {"5": 21, "10": 36}},
                      {"id": "sweatshirt", "packs": {"10": 1039}},
                      {"id": "polo", "packs": {"10": polo}},
                      {"id": "hoodie", "packs": {"10": hoodie}}]}
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"faq": [{"a": text}]}):
            return build.read_page("example.json", lang)["faq"][0]["a"]

    def test_hoodie_print_totals(self):
        text = "{{TEE:hoodie50}} {{TEE:hoodie100}} {{TEE:hoodie100+200}} {{TEE:hoodieEach100+200}}"
        self.assertEqual(self.render(text, "pt", hoodie=121.95), "609,75 1219,50 1419,50 14,20")
        self.assertEqual(self.render(text, "pl", hoodie=110), "550,00 1100,00 1300,00 13,00")

    def test_hoodie_print_before_rounding(self):
        text = "{{TEE:hoodie20}} {{TEE:hoodieEach100+251}}"
        self.assertEqual(self.render(text, "fi", hoodie=121.95), "243,90 14,71")

    def test_class_difference_uses_three_ten_packs(self):
        prices = {"currency": "EUR", "shipping": 6, "free_shipping_from": 80,
                  "products": [{"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 23, "10": 41}},
                               {"id": "hoodie", "packs": {"10": 121.95}},
                               {"id": "sweatshirt", "packs": {"10": 98.95}}]}
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value={"body_html": "{{TEE:classDifference:compact}}"}):
            self.assertEqual(build.read_page("example.json", "fi")["body_html"], "69")
            prices["products"][1]["packs"]["10"] = 122.45
            self.assertEqual(build.read_page("example.json", "fi")["body_html"], "70,50")

    def test_round_only_after_calculating_totals(self):
        text = "{{TEE:each10}} {{TEE:hundred}} {{TEE:hundred+200}} {{TEE:each100+200}}"
        self.assertEqual(self.render(text), "4.10 409.50 609.50 6.10")
        self.assertEqual(self.render(text, "de", 30), "3,00 300 500 5,00")

    def test_bulk_table_requires_free_pickup_from_fifty(self):
        prices = {"currency": "EUR", "shipping": 6, "free_shipping_from": 150,
                  "products": [{"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 18, "10": 30}}]}
        page = {"key": "price-per-100", "body_html": "{{TEE:twenty}} / {{TEE:fifty}}"}
        with patch.object(build, "load_prices", return_value=prices), \
             patch.object(build, "read_json", return_value=page):
            self.assertEqual(build.read_page("test.json", "it")["body_html"], "60,00 / 150")
            prices["free_shipping_from"] = 150.01
            with self.assertRaisesRegex(ValueError, "50 shirts"):
                build.read_page("test.json", "it")

    def test_single_and_three_pack_delivery(self):
        text = ("{{TEE:single}} {{TEE:pickup1}} {{TEE:ship1}} {{TEE:three}} "
                "{{TEE:each3}} {{TEE:pickup3}} {{TEE:ship3}} {{TEE:shipEach3}}")
        self.assertEqual(self.render(text), "7.00 6.00 13.00 14.95 4.98 6.00 20.95 6.98")
        self.assertEqual(self.render(text, "sv", currency="SEK"), "7 6 13 14,95 4,98 6 20,95 6,98")

        self.assertEqual(self.render(text, three=18, shipping=9, free=18),
                         "7.00 9.00 16.00 18.00 6.00 0.00 18.00 6.00")

    def test_free_pickup_claims_include_exact_threshold(self):
        prices = {"currency": "EUR", "shipping": 6, "products": [
            {"id": "t-shirt", "price": 7, "packs": {"3": 15, "5": 18, "10": 30}},
            {"id": "sweatpants", "packs": {"10": 105}},
            {"id": "hoodie", "packs": {"10": 120}}]}
        for key, token, amount in (("bulk-tshirts", "fifty", 150),
                                   ("blank-t-shirts", "hundred", 300),
                                   ("wholesale", "hundred", 300),
                                   ("event-t-shirts", "hundred", 300),
                                   ("tracksuit", "hoodTen", 225)):
            page = {"key": key, "body_html": "{{TEE:" + token + "}}"}
            with self.subTest(key=key), patch.object(build, "load_prices", return_value=prices), \
                 patch.object(build, "read_json", return_value=page):
                prices["free_shipping_from"] = amount
                build.read_page("test.json", "en")
                prices["free_shipping_from"] += 0.01
                with self.assertRaisesRegex(ValueError, "free pickup"):
                    build.read_page("test.json", "en")

    def test_decimal_shipping_in_table_and_calculator(self):
        prices = {"currency": "EUR", "shipping": 6.10, "free_shipping_from": 79.95,
                  "quantities": [10], "products": [
                      {"id": "t-shirt", "path": "/shirt", "price": 1, "packs": {"10": 1.05}}]}
        with patch.object(build, "load_prices", return_value=prices):
            for lang, sep in (("en", "."), ("fi", ","), ("nl", ",")):
                table = build.price_table_html(lang)
                self.assertIn("0" + sep + "72", table)
                for html in (table, build.calculator_html(lang, {})):
                    self.assertIn("6" + sep + "10", html)
                    self.assertIn("79" + sep + "95", html)

    def test_decimal_pickup_threshold(self):
        text = "{{TEE:ship10}}"
        self.assertEqual(self.render(text, ten=79.95, free=79.95), "79.95")
        self.assertEqual(self.render(text, ten=79.94, free=79.95), "85.94")

    def test_two_ten_packs_ship_together(self):
        text = "{{TEE:twenty}} / {{TEE:ship20}}"
        self.assertEqual(self.render(text, "es", ten=30, free=80), "60,00 / 66,00")
        self.assertEqual(self.render(text, "es", ten=40, free=80), "80,00 / 80,00")

    def test_french_ten_single_shirts(self):
        text = "{{TEE:ten}} / {{TEE:tenSingles}} / {{TEE:save10}}"
        self.assertEqual(self.render(text, "fr", ten=48), "48,00 / 70,00 / 22,00")

    def test_separate_orders_apply_threshold_per_parcel(self):
        text = ("{{TEE:twoSingles}} {{TEE:twoFees:compact}} {{TEE:twoOrders}} "
                "{{TEE:pickup5:compact}} {{TEE:ship5}} {{TEE:freeFrom:compact}}")
        self.assertEqual(self.render(text, shipping=8.5, free=20), "14.00 17 31.00 0 20.00 20")
        self.assertEqual(self.render(text, shipping=8.5, free=7), "14.00 0 14.00 0 20.00 7")

    def test_shipping_and_budget(self):
        text = "{{TEE:ship5}} {{TEE:ship10}} {{TEE:shipEach10}} {{TEE:budget80}}"
        self.assertEqual(self.render(text), "26.00 46.95 4.70 33.05")
        self.assertEqual(self.render(text, ten=80), "26.00 80.00 8.00 0.00")

    def test_workwear_and_savings(self):
        text = "{{TEE:twenty}} {{TEE:team}} {{TEE:employee}} {{TEE:save5}} {{TEE:save10}}"
        self.assertEqual(self.render(text, ten=30), "60.00 240.00 24.00 15.00 40.00")
        with self.assertRaisesRegex(ValueError, "free pickup"):
            self.render(text, ten=30, free=241)

    def test_workwear_rows_use_exact_packs_before_rounding(self):
        text = "{{TEE:poloEach}} {{TEE:polo}} {{TEE:hoodieEach}} {{TEE:hoodie}} {{TEE:team}}"
        self.assertEqual(self.render(text, "fi", 30, "EUR", 61.85, 123.95),
                         "6,19 61,85 12,40 123,95 245,80")
        self.assertEqual(self.render(text, "sv", 300, "SEK", 699, 1299),
                         "69,90 699 129,90 1 299 2598")

    def test_summer_and_printing(self):
        for lang in ("fi", "es"):
            self.assertEqual(self.render("{{TEE:three}} {{TEE:five}}", lang), "14,95 20,00")
        self.assertEqual(self.render("{{TEE:sweatshirtEach}} {{TEE:hoodieEach}}",
                                     "sv", 350, "SEK", hoodie=1289), "103,90 128,90")

    def test_swedish_shipping_threshold(self):
        text = "{{TEE:ten}} {{TEE:each10}} {{TEE:ship10}} {{TEE:shipEach10}}"
        self.assertEqual(self.render(text, "sv", 79, "SEK"), "79 7,90 85 8,50")
        self.assertEqual(self.render(text, "sv", 80, "SEK"), "80 8 80 8")
        with self.assertRaises(ValueError):
            self.render(text, "sv")

    def test_swedish_examples_follow_pack_prices(self):
        text = ("{{TEE:pickup5}} {{TEE:shipEach5}} {{TEE:pickup10}} "
                "{{TEE:hundred+2895}} {{TEE:each100+2895}} {{TEE:employee}}")
        self.assertEqual(self.render(text, "sv", 79, "SEK"), "6 5,20 6 3685 36,85 33,80")
        self.assertEqual(self.render(text, "sv", 80, "SEK"), "6 5,20 0 3695 36,95 34")

    def test_printing_examples(self):
        text = ("{{TEE:ten:compact}} {{TEE:pickup10:compact}} {{TEE:ship10:compact}} "
                "{{TEE:budget100:compact}} {{TEE:budget100Each}} "
                "{{TEE:budget120:compact}} {{TEE:budget120Each}}")
        self.assertEqual(self.render(text, ten=30), "30 6 36 64 6.40 84 8.40")
        self.assertEqual(self.render(text, "nl"), "40,95 6 46,95 53,05 5,30 73,05 7,30")
        self.assertEqual(self.render(text, ten=80), "80 0 80 20 2.00 40 4.00")
        with self.assertRaises(ValueError):
            self.render(text, ten=101)
        with self.assertRaises(ValueError):
            self.render("{{TEE:budget80}}", ten=75)

    def test_unknown_amount_stops_build(self):
        with self.assertRaises(KeyError):
            self.render("{{TEE:missing}}")

    @unittest.skipUnless(shutil.which("node"), "JavaScript requires Node")
    def test_quantity_and_product_link(self):
        setup = """
const assert = require('node:assert/strict');
const events = {}, bind = (name, fn) => events[name] = fn;
const options = ['/a', '/b'].map(path => ({dataset: {path, packs:'{"1":12,"3":30}'}}));
const product = {options, selectedIndex:0, addEventListener:bind};
const qty = {value:'3', max:'10000', addEventListener:bind};
const t = {}, u = {}, go = {};
const fields = {'.calc-p':product, '.calc-q':qty, '.calc-t':t, '.calc-u':u, '.calc-go':go};
const dataset = {base:'https://example.org/__PATH__', lang:'en', ship:'0'};
const document = {querySelectorAll:() => [{dataset, querySelector:k=>fields[k]}]};
"""
        checks = """
assert.equal(t.textContent, '€30.00');
options[0].dataset.packs = JSON.stringify({1:7, 10:40.95});
qty.value = '20';
events.input();
assert.equal(t.textContent, '€81.90');
assert.equal(u.textContent, '€4.10');
product.selectedIndex = 1;
for(const value of ['1.000', '1e2', '1.5', '', '0', '-1', '10001']){
  qty.value = value;
  events.change();
  assert.equal(t.textContent, '-');
  assert.equal(u.textContent, '-');
  assert.equal(go.href, 'https://example.org/b');
}
qty.value = '1';
events.input();
assert.match(t.textContent, /12/);
"""
        script = build.CALC_JS.removeprefix("<script>").removesuffix("</script>")
        subprocess.run(["node", "-"], input=setup + script + checks, text=True, check=True)
        portuguese = setup.replace("lang:'en'", "lang:'pt'")
        subprocess.run(["node", "-"], input=portuguese + script + """
assert.equal(t.textContent.replaceAll(String.fromCharCode(160), ' '), '30,00 €');
""", text=True, check=True)

    def test_invalid_or_inverted_pack_prices_never_reach_the_calculator(self):
        for changes in ({"3": 12}, {"1": 99}, {"0": 5}, {"-3": 5}, {"10": 0}, {"10": -5}, {"5": None}):
            with self.subTest(changes=changes), patch.dict(build._PRICES, clear=True):
                prices = build.read_json(build.CONTENT + "/prices.json")
                tee = next(p for p in prices["products"] if p["id"] == "t-shirt")
                tee["packs"].update(changes)
                with patch.object(build, "read_json", return_value=prices):
                    with self.assertRaisesRegex(ValueError, "t-shirt"):
                        build.load_prices()
                    self.assertFalse(build._PRICES)

    def test_shipping_and_current_prices_in_local_copy(self):
        prices = build.read_json(build.CONTENT + "/prices.json")
        prices.update(shipping=8, home_delivery=9, free_shipping_from=85)
        for p in prices["products"]:
            p["price"] = {"sweatshirt": 18.95, "hoodie": 23.95, "zip-hoodie": 29.95}.get(p["id"], p["price"])
        with patch.object(build, "load_prices", return_value=prices):
            fi = str(build.read_page(build.CONTENT + "/fi/articles/sweatpants.json", "fi"))
            self.assertEqual(fi.count("8 € (ilmainen 85 eurosta"), 4)
            self.assertEqual(fi.count("kotiinkuljetus 9 €"), 2)
            de = str(build.read_page(build.CONTENT + "/de/articles/sweatshirts.json", "de"))
            self.assertIn("5 € Unterschied", de)
            self.assertIn("Zip-Hoodie: 29,95 €", de)
            self.assertNotIn("ab 80 €", de)
        prices = build.read_json(build.CONTENT + "/prices-sv.json")
        prices["free_shipping_from"] = 620
        next(p for p in prices["products"] if p["id"] == "sweatshirt")["price"] = 185
        with patch.object(build, "load_prices", return_value=prices):
            deals = str(build.read_page(build.CONTENT + "/sv/articles/deals.json", "sv"))
            self.assertIn("sweatshirts 185 kr", deals)
            self.assertIn("kostar 185 kr", deals)
            self.assertIn("sweatshirt <strong>179 kr", deals)
            where = str(build.read_page(build.CONTENT + "/sv/articles/where-to-buy.json", "sv"))
            self.assertNotIn("599 kr", where)
            self.assertIn("sweatshirt 185 kr", where)
