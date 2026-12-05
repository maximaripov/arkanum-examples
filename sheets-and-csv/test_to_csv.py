import unittest

import to_csv

TRADE = {
    "filed": "2026-12-04", "traded": "2026-12-03", "ticker": "ABC", "company": "ABC Corp",
    "insider": {"name": "Jane Doe", "roles": ["ceo", "director"]},
    "transaction": {"shares": 100, "price": 12.5, "value": 1250},
    "activity_score": {"score": 50}, "filing_url": "https://example.com/f",
}


class CsvTest(unittest.TestCase):
    def test_row_matches_header(self):
        self.assertEqual(len(to_csv.row(TRADE)), len(to_csv.HEADER))
        self.assertEqual(to_csv.row(TRADE)[5], "ceo, director")

    def test_row_without_score(self):
        t = {k: v for k, v in TRADE.items() if k != "activity_score"}
        self.assertEqual(to_csv.row(t)[9], "")


if __name__ == "__main__":
    unittest.main()
