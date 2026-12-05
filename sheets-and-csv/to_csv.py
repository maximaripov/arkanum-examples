"""Save recent insider purchases to trades.csv (opens in Excel, Numbers or Google Sheets). Free plan.

    python to_csv.py            # last 7 days, buys of $100K or more
"""
import csv
import datetime as dt
import json
import os
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"
HEADER = ["filed", "traded", "ticker", "company", "insider", "roles", "shares", "price", "value", "score", "filing_url"]


def row(t: dict) -> list:
    x = t["transaction"]
    return [
        t["filed"], t["traded"], t["ticker"], t["company"], t["insider"]["name"], ", ".join(t["insider"]["roles"] or []),
        x["shares"], x["price"], x["value"], (t.get("activity_score") or {}).get("score", ""), t["filing_url"],
    ]


def fetch(days: int, min_value: int) -> list[dict]:
    start = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    query = urllib.parse.urlencode({"side": "buy", "filed_from": start, "min_value": min_value, "limit": 100})
    req = urllib.request.Request(
        f"{API}/insider-trades?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)["data"]


def main() -> None:
    trades = fetch(int(os.environ.get("DAYS", "7")), int(os.environ.get("MIN_VALUE", "100000")))
    with open("trades.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(HEADER)
        w.writerows(row(t) for t in trades)
    print(f"Wrote {len(trades)} trades to trades.csv")


if __name__ == "__main__":
    main()
