import unittest

import backtest

STOCK = [("2020-01-02", 10.0), ("2020-01-03", 11.0), ("2021-01-04", 15.0)]
BENCH = [("2020-01-02", 100.0), ("2020-01-03", 100.0), ("2021-01-04", 110.0)]


class BacktestTest(unittest.TestCase):
    def test_price_on_or_after_skips_to_next_trading_day(self):
        self.assertEqual(backtest.price_on_or_after(STOCK, "2020-01-03"), 11.0)
        self.assertEqual(backtest.price_on_or_after(STOCK, "2020-01-01"), 10.0)
        self.assertIsNone(backtest.price_on_or_after(STOCK, "2022-01-01"))

    def test_excess_return(self):
        # filed 2020-01-03: stock 11 -> 15 (+36.4%), benchmark 100 -> 110 (+10%)
        r = backtest.excess_return(STOCK, BENCH, "2020-01-03", 366)
        self.assertAlmostEqual(r, (15 / 11 - 1) - 0.10)

    def test_no_data_returns_none(self):
        self.assertIsNone(backtest.excess_return(STOCK, BENCH, "2020-01-03", 3000))

    def test_summarize(self):
        self.assertEqual(backtest.summarize([0.1, -0.1, 0.3]),
                         "3 trades measured. Mean excess return +10.0%, median +10.0%, beat the benchmark 67% of the time.")
        self.assertEqual(backtest.summarize([]), "No trades had enough price history.")


if __name__ == "__main__":
    unittest.main()
