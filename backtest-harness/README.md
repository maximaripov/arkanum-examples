# Backtest harness

Measures what a stock did after insider purchases, against a benchmark (default SPY). Python plus `yfinance`. Hobby reaches back to 2023; Pro reaches back to 2006.

```bash
pip install yfinance
export ARKANUM_KEY=your_key
python backtest.py --from-year 2018 --to-year 2022 --min-value 250000 --horizon 365
```

It prints how many trades it could measure, the mean and median return above the benchmark, and how often the stock beat it. `MAX_TRADES` (default 300) caps the number of trades pulled.

## Caveats
- **No prices in the API.** Prices come from yfinance (unofficial Yahoo data). Delisted stocks usually have no data and are dropped, which flatters results (survivorship bias).
- **Entry is the first close on or after the filing date**, not the trade date, so the test does not use information the public did not yet have.
- Returns ignore costs, taxes and slippage, and a few hundred large buys are not the whole market.
- Arkanum's own research found that copying insider purchases did not beat the S&P 500 in 2023 to 2025. Use this tool to check claims, not to generate trades. Nothing here is investment advice.

Tests (maths only, no network): `python -m unittest`.
