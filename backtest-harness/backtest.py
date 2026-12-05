"""Measure what happened after insider purchases, against the S&P 500. Needs the Pro plan and yfinance.

    pip install yfinance
    python backtest.py --from-year 2018 --to-year 2022 --min-value 250000 --horizon 365

The Arkanum API has filings only, no prices, so prices come from yfinance (unofficial Yahoo data;
swap `closes` for any price source). Each trade is entered at the first close ON OR AFTER the filing
date, because that is when the public could first know. Entering on the trade date would look ahead.

This is a measuring stick, not a strategy. Arkanum's own research found that copying insider
purchases did not beat the S&P 500 in 2023 to 2025. Read the caveats in the README.
"""
import argparse
import bisect
import datetime as dt
import json
import os
import statistics
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"


def history(**params) -> list[dict]:
    trades, cursor = [], None
    while True:
        query = urllib.parse.urlencode({**params, "side": "buy", "limit": 100, **({"cursor": cursor} if cursor else {})})
        req = urllib.request.Request(
            f"{API}/insider-trades/history?{query}",
            headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
        )
        with urllib.request.urlopen(req, timeout=60) as r:
            body = json.load(r)
        trades += body["data"]
        cursor = body.get("next_cursor")
        cap = int(os.environ.get("MAX_TRADES", "300"))
        if not cursor or len(trades) >= cap:
            return trades[:cap]


def price_on_or_after(series: list[tuple[str, float]], day: str):
    """series is [(YYYY-MM-DD, close)] sorted by date. Returns the first close on or after day."""
    i = bisect.bisect_left([d for d, _ in series], day)
    return series[i][1] if i < len(series) else None


def excess_return(stock, bench, filed: str, horizon: int):
    """Stock return minus benchmark return from the filing date to filing date + horizon days, or None."""
    end = (dt.date.fromisoformat(filed) + dt.timedelta(days=horizon)).isoformat()
    s0, s1 = price_on_or_after(stock, filed), price_on_or_after(stock, end)
    b0, b1 = price_on_or_after(bench, filed), price_on_or_after(bench, end)
    if None in (s0, s1, b0, b1) or end > dt.date.today().isoformat():
        return None
    return (s1 / s0 - 1) - (b1 / b0 - 1)


def summarize(results: list[float]) -> str:
    if not results:
        return "No trades had enough price history."
    wins = sum(r > 0 for r in results)
    return (f"{len(results)} trades measured. Mean excess return {statistics.mean(results):+.1%}, "
            f"median {statistics.median(results):+.1%}, beat the benchmark {wins / len(results):.0%} of the time.")


def closes(ticker: str, start: str, end: str) -> list[tuple[str, float]]:
    import yfinance as yf  # imported here so the maths above runs and tests without it
    df = yf.Ticker(ticker).history(start=start, end=end, auto_adjust=True)
    return [(d.strftime("%Y-%m-%d"), float(c)) for d, c in df["Close"].items()]


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--from-year", type=int, required=True)
    p.add_argument("--to-year", type=int, required=True)
    p.add_argument("--min-value", type=float, default=250000)
    p.add_argument("--horizon", type=int, default=365, help="days to hold")
    p.add_argument("--benchmark", default="SPY")
    a = p.parse_args()

    trades = history(from_year=a.from_year, to_year=a.to_year, min_value=a.min_value)
    start = f"{a.from_year}-01-01"
    end = (dt.date(a.to_year, 12, 31) + dt.timedelta(days=a.horizon + 10)).isoformat()
    bench = closes(a.benchmark, start, end)
    cache: dict[str, list] = {}
    results = []
    for t in trades:
        try:
            cache.setdefault(t["ticker"], closes(t["ticker"], start, end))
        except Exception:
            cache[t["ticker"]] = []  # delisted or unknown tickers are skipped
        r = excess_return(cache[t["ticker"]], bench, t["filed"], a.horizon) if cache[t["ticker"]] else None
        if r is not None:
            results.append(r)
    print(summarize(results))


if __name__ == "__main__":
    main()
