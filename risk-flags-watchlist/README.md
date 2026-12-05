# SEC red flags for a watchlist

Prints the red flags in each company's SEC filings for a list of tickers: serious 8-Ks, going-concern and late-filing notices, repeated leadership changes, finances turning to losses and more, each with a link to the filing. Node.js 18 or later, no dependencies. Needs a Hobby or Pro key.

```bash
export ARKANUM_KEY=your_key
node watchlist.mjs AAPL TSLA NVDA
```

```
TSLA (Tesla, Inc.): 0 red flags, 2 worth knowing
  info  ...
```

Exit codes: 2 when any ticker has a red flag (so a scheduled job can alert only then), 1 when a lookup failed (for example a bad key), 0 otherwise.

Prefer email? The API can also keep a watchlist for you (`PUT /watchlist`) and send a morning email when a new red flag appears. See [arkanumdata.com/developers](https://arkanumdata.com/developers).

From SEC filings only, with no stock prices: no flags means none of the checks found anything, not that a stock is safe.
