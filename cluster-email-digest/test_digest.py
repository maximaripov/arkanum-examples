import unittest

import digest

CLUSTER = {
    "ticker": "ABC", "company": "ABC Corp", "insider_count": 3, "total_value": 1500000.0,
    "first_trade": "2026-12-01", "last_trade": "2026-12-03", "insiders": ["Jane Doe", {"name": "John Roe"}],
}


class DigestTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(digest.build([], 7), "No cluster buys in the last 7 days.")

    def test_build_lists_each_cluster(self):
        body = digest.build([CLUSTER], 7)
        self.assertIn("ABC (ABC Corp): 3 insiders, $1,500,000 total, 2026-12-01 to 2026-12-03", body)
        self.assertIn("  Jane Doe, John Roe", body)

    def test_names_accepts_strings_and_objects(self):
        self.assertEqual(digest.names(["A", {"name": "B"}]), "A, B")


if __name__ == "__main__":
    unittest.main()
