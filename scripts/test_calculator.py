"""Automated unit tests for calculator math and JSON data integrity."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from lib.calculator_math import calc_stack_savings, calc_tool_monthly_usd, format_currency  # noqa: E402


class TestCalculatorAndData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tools = json.loads((ROOT / "data" / "tools.json").read_text(encoding="utf-8"))
        cls.comparisons = json.loads((ROOT / "data" / "comparisons.json").read_text(encoding="utf-8"))
        cls.affiliates = json.loads((ROOT / "data" / "affiliates.json").read_text(encoding="utf-8"))
        cls.by_slug = {t["slug"]: t for t in cls.tools}

    def test_zero_usage(self):
        res = calc_stack_savings(self.tools, 0, 0, 0)
        self.assertGreaterEqual(res["monthly_savings_usd"], 0.0)
        self.assertEqual(res["yearly_savings_usd"], round(res["monthly_savings_usd"] * 12, 2))

    def test_solo_usage_savings(self):
        res = calc_stack_savings(self.tools, 10, 10000, 30)
        self.assertGreater(res["baseline_monthly_usd"], res["optimized_monthly_usd"])
        self.assertGreater(res["yearly_savings_usd"], 1000.0)

    def test_heavy_agency_usage(self):
        zapier_cost = calc_tool_monthly_usd(self.by_slug["zapier"], 50, 50000, 100)
        n8n_self_cost = calc_tool_monthly_usd(self.by_slug["n8n-selfhosted"], 50, 50000, 100)
        self.assertGreater(zapier_cost, n8n_self_cost * 20)

    def test_currency_formatting(self):
        self.assertEqual(format_currency(10, "USD"), "$10.00")
        self.assertEqual(format_currency(10, "HKD"), "HK$78.00")
        self.assertEqual(format_currency(10, "TWD"), "NT$325")

    def test_data_integrity(self):
        self.assertGreaterEqual(len(self.tools), 16)
        self.assertGreaterEqual(len(self.comparisons), 32)
        for t in self.tools:
            self.assertIn(t["slug"], self.affiliates, f"Missing affiliate entry for {t['slug']}")
            for alt in t["alternatives"]:
                self.assertIn(alt, self.by_slug, f"Unknown alternative slug: {alt}")
        for c in self.comparisons:
            self.assertIn(c["toolA"], self.by_slug, f"Unknown toolA: {c['toolA']}")
            self.assertIn(c["toolB"], self.by_slug, f"Unknown toolB: {c['toolB']}")


if __name__ == "__main__":
    unittest.main(verbosity=2)
