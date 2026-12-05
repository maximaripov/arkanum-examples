import unittest

import alerts


class AlertsTest(unittest.TestCase):
    def test_message(self):
        w = {"ticker": "ABC", "title": "Auditor change", "kind": "8-K", "filed": "2026-12-04", "filing_url": "https://x/f"}
        self.assertEqual(alerts.message(w), "ABC: Auditor change (8-K), filed 2026-12-04\nhttps://x/f")


if __name__ == "__main__":
    unittest.main()
