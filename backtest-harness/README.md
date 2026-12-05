# Backtest harness

Measures what the stock did after insider purchases, against a benchmark (default SPY). Python plus `yfinance`. Needs the **Pro plan** for history before 2023 (Hobby reaches back to 2023).

```powershell
pip install yfinance
$env:ARKANUM_KEY = "..."
python backtest.py --from-year 2018 --to-year 2022 --min-value 250000 --horizon 365
```

It prints how many trades it could measure, the mean and median return above the benchmark, and how often the stock beat it. `MAX_TRADES` (default 300) caps the pull.

## Read this before trusting a number
- **No prices in the API.** Prices come from yfinance (unofficial Yahoo data). Delisted stocks usually have no data and are dropped, which flatters results (survivorship bias).
- **Entry is at the first close on or after the filing date**, not the trade date, so the test does not use information the public did not have.
- Returns ignore costs, taxes and slippage, and a sample of 300 large buys is not the whole market.
- Arkanum's own research found that copying insider purchases did not beat the S&P 500 in 2023 to 2025. This tool is for checking claims, not for generating trades. Nothing here is investment advice.

Tests (maths only, no network): `python -m unittest`. The live run with yfinance was not executed here.
