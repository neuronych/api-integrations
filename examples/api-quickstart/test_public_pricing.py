"""Existing quickstart CI gate: reject a stale generated retail price list."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


class PublicPricingCI(unittest.TestCase):
    def test_generated_price_list_matches_catalog(self):
        subprocess.run(
            [sys.executable, str(ROOT / "scripts/build_prices.py"), "--check"],
            cwd=ROOT, check=True,
        )
