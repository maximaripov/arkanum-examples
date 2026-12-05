import unittest

import bot

TRADE = {
    "accession": "0001-26-000001", "ticker": "ABC", "filing_url": "https://example.com/f",
    "insider": {"name": "Jane Doe", "roles": ["ceo"]},
    "transaction": {"shares": 100, "price": 12.5, "value": 1250},
}


class BotTest(unittest.TestCase):
    def test_message(self):
        self.assertEqual(bot.message(TRADE), "*ABC*: Jane Doe (ceo) bought $1,250\n<https://example.com/f|Read the filing>")

    def test_trade_id(self):
        self.assertEqual(bot.trade_id(TRADE), "0001-26-000001:ABC:100:12.5")


if __name__ == "__main__":
    unittest.main()
