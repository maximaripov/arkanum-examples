import unittest

import bot

TRADE = {
    "accession": "0002120865-26-000009", "ticker": "CIA", "filing_url": "https://example.com/f",
    "insider": {"name": "Hoxworth Seth Alan", "cik": "2120865", "roles": ["chief_actuary_&_risk_officer"]},
    "transaction": {"shares": 5899, "price": 3.327, "value": 19626},
}


class BotTest(unittest.TestCase):
    def test_message(self):
        self.assertEqual(
            bot.message(TRADE),
            '<a href="https://arkanumdata.com/insider/2120865">CIA: Hoxworth Seth Alan (chief actuary &amp; risk officer) bought $19,626</a>',
        )

    def test_message_without_role(self):
        t = {**TRADE, "insider": {"name": "A B", "cik": "1", "roles": []}}
        self.assertIn("(insider)", bot.message(t))

    def test_trade_id_is_stable(self):
        self.assertEqual(bot.trade_id(TRADE), "0002120865-26-000009:CIA:5899:3.327")


if __name__ == "__main__":
    unittest.main()
