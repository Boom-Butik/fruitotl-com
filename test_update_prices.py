import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import update_prices


class RefreshTests(unittest.TestCase):
    def start_patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        (self.root / "content").mkdir()
        self.files = [self.root / "content" / name for name in ("prices-sv.json", "prices.json")]
        self.packs = {"3": 8, "5": 12, "10": 20}
        self.original = json.dumps({"checked": "2000-01-01", "products": [
            {"id": "test", "path": "/test", "price": 4, "price_xxxl": 6, "packs": self.packs}]})
        for path in self.files:
            path.write_text(self.original)
        self.start_patch(patch.object(update_prices, "ROOT", str(self.root)))
        self.fetch = self.start_patch(patch.object(update_prices, "fetch"))

    def test_incomplete_second_shop_preserves_both_files(self):
        for result in [(5, {"5": 13}, 7), (None, {}, None), (5, self.packs, None),
                       (5, dict(self.packs, **{"10": 0}), 7), TimeoutError()]:
            with self.subTest(result=result):
                self.fetch.side_effect = [(5, self.packs, 7), result]
                with self.assertRaises(SystemExit):
                    update_prices.refresh()
                for path in self.files:
                    self.assertEqual(path.read_text(), self.original)

    def test_complete_refresh_is_repeatable(self):
        self.fetch.return_value = (5, self.packs, 7)
        update_prices.refresh()
        first = [path.read_bytes() for path in self.files]
        update_prices.refresh()
        self.assertEqual(first, [path.read_bytes() for path in self.files])
        for raw in first:
            self.assertEqual(json.loads(raw)["products"][0]["price"], 5)


class CurrencyTests(unittest.TestCase):
    def fetch(self, currency, labels, large_currency=None):
        offers = [{"@type": "Offer", "priceCurrency": currency, "price": 7},
                  {"size": "XXXL", "offers": {"@type": "Offer",
                   "priceCurrency": large_currency or currency, "price": 9}}]
        page = '<script type="application/ld+json">' + json.dumps(offers) + '</script>'
        page += ''.join(f'<input role="radio" aria-checked="false" aria-label="{label}">'
                        for label in labels)
        with patch.object(update_prices._opener, "open") as opener:
            opener.return_value.read.return_value = page.encode()
            return update_prices.fetch("https://example.org", "/test", currency)

    def test_local_formats(self):
        self.assertEqual(self.fetch("EUR", ["5 items, €15.00"]), (7, {"5": 15}, 9))
        self.assertEqual(self.fetch("SEK", ["5 st., 1&nbsp;089,00&nbsp;kr"]),
                         (7, {"5": 1089}, 9))

    def test_reject_ambiguous_pack_prices(self):
        for labels in [["5 st., 175,00 kr"], ["5 items, 15"], ["5 items, €15", "5 items, €22"],
                       ["5 items, €15 kr"], ["5 items, €15.007"], ["5 items, €1234,567.00"]]:
            with self.subTest(labels=labels), self.assertRaises(ValueError):
                self.fetch("EUR", labels)

    def test_reject_euros_in_swedish_shop(self):
        with self.assertRaises(ValueError):
            self.fetch("SEK", ["5 items, €15.00"])

    def test_foreign_large_price_is_not_a_local_offer(self):
        self.assertEqual(self.fetch("EUR", ["5 items, €15"], "SEK"), (7, {"5": 15}, None))
