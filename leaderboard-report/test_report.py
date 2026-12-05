import unittest

import report

LB = {"rank": 1, "insider": {"name": "Jane Doe"}, "latest_company": {"name": "ABC"}, "score": 91, "purchases": 12, "median_vs_sp500_12m_pct": 4.25}
ACC = {"insider": {"name": "John Roe"}, "company": {"name": "XYZ"}, "purchases": 4, "total_usd": 2500000, "holding_growth_pct": 31.0, "last_purchase": "2026-11-01"}


class ReportTest(unittest.TestCase):
    def test_leaderboard_row(self):
        self.assertIn("| 1 | Jane Doe | ABC | 91 | 12 | +4.2% |", report.leaderboard_table([LB]))

    def test_missing_return_is_na(self):
        self.assertIn("n/a", report.leaderboard_table([{**LB, "median_vs_sp500_12m_pct": None}]))

    def test_accumulation_row(self):
        self.assertIn("| John Roe | XYZ | 4 | $2,500,000 | +31.0% | 2026-11-01 |", report.accumulation_table([ACC]))


if __name__ == "__main__":
    unittest.main()
