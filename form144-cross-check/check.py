"""Cross-check planned insider sales (Form 144) against sales already filed on Form 4.

A Form 144 says "I plan to sell". A Form 4 says "I sold" and is due two business days after the trade.
For each recent notice this script looks for a filed sale by the same person in the same stock and
splits the notices into: sale already filed, and no sale filed yet. "No sale filed yet" does not mean
the sale did not happen; the Form 4 may simply not be due. Needs the Hobby or Pro plan.
"""
import datetime as dt
import json
import os
import re
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def name_key(name: str) -> frozenset:
    """Order-free name: 'Smith, John A.' and 'John A Smith' give the same key."""
    return frozenset(re.sub(r"[^a-z ]", " ", name.lower()).split())


def split(notices: list[dict], sales: list[dict]) -> tuple[list, list]:
    """Returns (notices with a matching filed sale, notices without one)."""
    filed = {(s["ticker"], name_key(s["insider"]["name"])) for s in sales}
    matched, open_ = [], []
    for n in notices:
        (matched if (n["ticker"], name_key(n["seller"])) in filed else open_).append(n)
    return matched, open_


def recent_sales(days: int = 10) -> list[dict]:
    start = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    sales, cursor = [], None
    while True:
        body = api("/insider-trades", side="sale", filed_from=start, limit=100, cursor=cursor)
        sales += body["data"]
        cursor = body.get("next_cursor")
        if not cursor:
            return sales


def line(n: dict) -> str:
    rel = n["relationship"] if isinstance(n["relationship"], str) else ", ".join(n["relationship"])
    return f"  {n['ticker']}: {n['seller']} ({rel}), filed {n['filed']}  {n['filing_url']}"


def main() -> None:
    notices = api("/form-144", limit=50)["data"]
    matched, open_ = split(notices, recent_sales())
    print(f"Sale already filed on Form 4 ({len(matched)}):")
    print("\n".join(map(line, matched)) or "  none")
    print(f"\nNo sale filed yet ({len(open_)}):")
    print("\n".join(map(line, open_)) or "  none")


if __name__ == "__main__":
    main()
