"""Post large insider purchases to a Slack channel.

Reads open-market insider buys from the Arkanum Data API (SEC Form 4 filings) and posts each one at
or above MIN_VALUE to a Slack incoming webhook. Each trade is posted once.
Run it on a schedule (cron, Task Scheduler, GitHub Actions). Works on the Free plan.
"""
import datetime as dt
import json
import os
import pathlib
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"
MIN_VALUE = int(os.environ.get("MIN_VALUE", "500000"))
STATE = pathlib.Path(os.environ.get("STATE_FILE", ".seen.json"))
KEEP = 2000


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def new_buys(filed_from: str) -> list[dict]:
    trades, cursor = [], None
    while True:
        body = api("/insider-trades", side="buy", filed_from=filed_from, limit=100, cursor=cursor)
        trades += body["data"]
        cursor = body.get("next_cursor")
        if not cursor:
            return trades


def trade_id(t: dict) -> str:
    x = t["transaction"]
    return f"{t['accession']}:{t['ticker']}:{x['shares']}:{x['price']}"


def message(t: dict) -> str:
    role = (t["insider"]["roles"] or ["insider"])[0].replace("_", " ")
    value = t["transaction"]["value"] or 0
    return f"*{t['ticker']}*: {t['insider']['name']} ({role}) bought ${value:,.0f}\n<{t['filing_url']}|Read the filing>"


def post(text: str) -> None:
    req = urllib.request.Request(
        os.environ["SLACK_WEBHOOK"], data=json.dumps({"text": text}).encode(),
        headers={"Content-Type": "application/json"},
    )
    urllib.request.urlopen(req, timeout=30).read()


def main() -> None:
    seen = json.loads(STATE.read_text()) if STATE.exists() else []
    yesterday = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    for t in new_buys(yesterday):
        if (t["transaction"]["value"] or 0) >= MIN_VALUE and trade_id(t) not in seen:
            post(message(t))
            seen.append(trade_id(t))
            STATE.write_text(json.dumps(seen[-KEEP:]))


if __name__ == "__main__":
    main()
