"""Write a markdown report of the biggest insider purchases filed in the last day. Free plan.

    python report.py            # writes reports/YYYY-MM-DD.md
"""
import datetime as dt
import json
import os
import pathlib
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"


def fetch_buys(since: str) -> list[dict]:
    trades, cursor = [], None
    while True:
        query = urllib.parse.urlencode({k: v for k, v in
                                        {"side": "buy", "filed_from": since, "limit": 100, "cursor": cursor}.items() if v})
        req = urllib.request.Request(
            f"{API}/insider-trades?{query}",
            headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            body = json.load(r)
        trades += body["data"]
        cursor = body.get("next_cursor")
        if not cursor:
            return trades


def report(trades: list[dict], day: str, top: int = 10) -> str:
    if not trades:
        return f"# Insider purchases filed since {day}\n\nNo open-market buys were filed in this window (weekends and holidays have none).\n"
    ranked = sorted(trades, key=lambda t: t["transaction"]["value"] or 0, reverse=True)[:top]
    lines = [f"# Insider purchases filed since {day}", "", f"{len(trades)} open-market buys. Largest {len(ranked)}:", "",
             "| Ticker | Insider | Value | Filing |", "|---|---|---|---|"]
    for t in ranked:
        lines.append(f"| {t['ticker']} | {t['insider']['name']} | ${(t['transaction']['value'] or 0):,.0f} | [filing]({t['filing_url']}) |")
    lines += ["", "Source: SEC Form 4 filings via the Arkanum Data API. Context, not buy signals; not investment advice."]
    return "\n".join(lines) + "\n"


def main() -> None:
    today = dt.date.today()
    since = (today - dt.timedelta(days=1)).isoformat()
    out = pathlib.Path("reports")
    out.mkdir(exist_ok=True)
    (out / f"{today.isoformat()}.md").write_text(report(fetch_buys(since), since), encoding="utf-8")


if __name__ == "__main__":
    main()
