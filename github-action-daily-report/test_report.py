import unittest

import report


def trade(ticker, value):
    return {"ticker": ticker, "insider": {"name": "A B"}, "transaction": {"value": value}, "filing_url": "https://x/f"}


class ReportTest(unittest.TestCase):
    def test_largest_first_and_capped(self):
        md = report.report([trade("AAA", 10), trade("BBB", 30), trade("CCC", 20)], "2026-12-04", top=2)
        self.assertLess(md.index("BBB"), md.index("CCC"))
        self.assertNotIn("AAA", md)
        self.assertIn("3 open-market buys. Largest 2:", md)

    def test_empty_day(self):
        self.assertIn("No open-market buys were filed", report.report([], "2026-12-04"))

    def test_missing_value_counts_as_zero(self):
        self.assertIn("$0", report.report([trade("AAA", None)], "2026-12-04"))


if __name__ == "__main__":
    unittest.main()
