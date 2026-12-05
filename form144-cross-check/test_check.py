import unittest

import check


def notice(ticker, seller):
    return {"ticker": ticker, "seller": seller}


def sale(ticker, name):
    return {"ticker": ticker, "insider": {"name": name}}


class CheckTest(unittest.TestCase):
    def test_name_order_and_punctuation_ignored(self):
        self.assertEqual(check.name_key("Smith, John A."), check.name_key("John A Smith"))

    def test_split(self):
        matched, open_ = check.split(
            [notice("ABC", "John A Smith"), notice("ABC", "Jane Doe"), notice("XYZ", "John A Smith")],
            [sale("ABC", "Smith John A")],
        )
        self.assertEqual([n["seller"] for n in matched], ["John A Smith"])
        self.assertEqual(len(open_), 2)  # other person, and same person in another stock


class LineTest(unittest.TestCase):
    def test_relationship_list_is_joined(self):
        n = {"ticker": "ABC", "seller": "A B", "relationship": ["Officer", "Director"], "filed": "2026-12-04", "filing_url": "u"}
        self.assertEqual(check.line(n), "  ABC: A B (Officer, Director), filed 2026-12-04  u")


if __name__ == "__main__":
    unittest.main()
