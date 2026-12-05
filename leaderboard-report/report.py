"""Markdown report: insiders ranked by their buying record, and insiders adding to a stake. Hobby or Pro plan.

    python report.py > leaderboard.md
"""
import json
import os
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode(params)
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def pct(x) -> str:
    return "n/a" if x is None else f"{x:+.1f}%"


def leaderboard_table(rows: list[dict]) -> str:
    lines = ["| Rank | Insider | Latest company | Score | Purchases | Median 12-month return vs S&P 500 |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['rank']} | {r['insider']['name']} | {r['latest_company']['name']} | {r['score']} | {r['purchases']} | {pct(r['median_vs_sp500_12m_pct'])} |")
    return "\n".join(lines)


def accumulation_table(rows: list[dict]) -> str:
    lines = ["| Insider | Company | Purchases | Total | Holding growth | Last purchase |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['insider']['name']} | {r['company']['name']} | {r['purchases']} | ${r['total_usd']:,.0f} | {pct(r['holding_growth_pct'])} | {r['last_purchase']} |")
    return "\n".join(lines)


def main() -> None:
    lb, acc = api("/leaderboard", limit=25), api("/accumulation", limit=25)
    print("# Insider leaderboard\n")
    print(leaderboard_table(lb["data"]))
    print(f"\nMethod: {lb.get('method', 'see the API docs')} Rebuilt monthly, updated {lb.get('updated')}. Not a forecast.\n")
    print("# Insiders adding to a stake\n")
    print(accumulation_table(acc["data"]))
    print(f"\nMethod: {acc.get('method', 'see the API docs')}\n")
    print("Past results do not predict future returns. Context, not buy signals; not investment advice.")


if __name__ == "__main__":
    main()
