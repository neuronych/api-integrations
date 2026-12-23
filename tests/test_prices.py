import csv
from decimal import Decimal
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FX = json.loads((ROOT / "data/pricing-fx.json").read_text())


class PriceListTests(unittest.TestCase):
    def test_csv_has_every_public_rate_and_accurate_usd(self):
        self.assertTrue((ROOT / "data/prices.csv").is_file(), "missing public prices CSV")
        with (ROOT / "data/prices.csv").open(encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        catalog = json.loads((ROOT / "data/models.json").read_text())
        public_rows = {
            (model["id"], model["category"], rate["mode"], rate["resolution"], rate["billing_unit"], rate["price_rub"])
            for model in catalog["models"] for rate in model["rates"]
        }
        csv_rows = {
            (r["model_id"], r["category"], r["mode"], r["resolution"], r["billing_unit"], r["price_rub"])
            for r in rows
        }
        self.assertEqual(len(rows), len(csv_rows))
        self.assertEqual(csv_rows, public_rows)
        for row in rows:
            actual = Decimal(row["price_rub"]) / Decimal(row["rub_per_usd"])
            shown = Decimal(row["price_usd_estimate"])
            self.assertLessEqual(abs(actual - shown), Decimal("0.0000005"))
            if actual > 0:
                self.assertGreater(shown, 0)
            self.assertEqual(row["fx_date"], FX["date"])
            self.assertEqual(row["rub_per_usd"], FX["rub_per_usd"])

    def test_readable_pages_and_site_discoverable(self):
        for title in ("README.md", "README.ru.md", "PRICES.md", "PRICES.ru.md"):
            with self.subTest(path=title):
                path = ROOT / title
                self.assertTrue(path.is_file())
                page = path.read_text()
                self.assertIn("https://xn--e1aikcel5c5a.online/", page)
                self.assertIn("https://api.xn--e1aikcel5c5a.online/prices", page)
                self.assertIn("data/prices.csv", page)
        for title, target in (("README.md", "PRICES.md"), ("README.ru.md", "PRICES.ru.md")):
            self.assertIn(f"]({target})", (ROOT / title).read_text().splitlines()[2])
        for title in ("PRICES.md", "PRICES.ru.md"):
            page = (ROOT / title).read_text()
            self.assertIn(FX["rub_per_usd"], page)
            self.assertIn(FX["date"], page)
            self.assertIn("cbr.ru", page)
            catalog = json.loads((ROOT / "data/models.json").read_text())
            for model in catalog["models"]:
                self.assertIn(f"`{model['id']}`", page)

    def test_decimal_conversion_handles_tiny_positive_rates(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_prices import usd_equivalent
        self.assertEqual(usd_equivalent("1.50", Decimal("82.7624")), "0.018124")
        self.assertGreater(Decimal(usd_equivalent("0.00000000001", Decimal("82.7624"))), 0)
        self.assertEqual(usd_equivalent("0", Decimal("82.7624")), "0.000000")

    def test_stale_price_list_fails_offline_check(self):
        import sys
        import tempfile
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_prices import check_or_write
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)
            (path / "data").mkdir()
            (path / "data/models.json").write_bytes((ROOT / "data/models.json").read_bytes())
            (path / "data/pricing-fx.json").write_bytes((ROOT / "data/pricing-fx.json").read_bytes())
            check_or_write(path, check=False)
            check_or_write(path, check=True)
            data = json.loads((path / "data/models.json").read_text())
            data["models"][0]["rates"][0]["price_rub"] = "0.01"
            (path / "data/models.json").write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError, "stale public pricing artifacts"):
                check_or_write(path, check=True)

    def test_pricing_artifacts_match_generator(self):
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        from build_prices import artifacts
        for path, expected in artifacts(ROOT).items():
            self.assertEqual(path.read_bytes(), expected, path.name)
