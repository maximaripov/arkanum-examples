"""Post large insider purchases to a Discord channel.

Reads open-market insider buys from the Arkanum Data API (SEC Form 4 filings) filed since the
last run, and posts each one at or above MIN_VALUE to a Discord webhook with a link to the filing.
Run it on a schedule (cron, Task Scheduler, GitHub Actions). Works on the Free plan.
"""
import datetime as dt
import os
import pathlib

import requests

API = "https://arkanumdata.com/api/v1"
KEY = os.environ["ARKANUM_KEY"]            # free key: arkanumdata.com/developers
HOOK = os.environ["DISCORD_WEBHOOK"]       # Discord: channel settings > Integrations > Webhooks
MIN_VALUE = int(os.environ.get("MIN_VALUE", "500000"))
STATE = pathlib.Path(os.environ.get("STATE_FILE", ".last_run"))


def since() -> str:
    """The date of the last run, or yesterday the first time."""
    if STATE.exists():
        return STATE.read_text().strip()
    return (dt.date.today() - dt.timedelta(days=1)).isoformat()


def new_buys(filed_from: str) -> list[dict]:
    """Every open-market purchase filed since filed_from, following next_cursor across pages."""
    trades, cursor = [], None
    while True:
        params = {"side": "buy", "filed_from": filed_from, "limit": 100}
        if cursor:
            params["cursor"] = cursor
        r = requests.get(f"{API}/insider-trades", params=params,
                         headers={"Authorization": f"Bearer {KEY}"}, timeout=30)
        r.raise_for_status()
        body = r.json()
        trades += body["data"]
        cursor = body.get("next_cursor")
        if not cursor:
            return trades


def alert(t: dict) -> None:
    role = (t["insider"]["roles"] or ["insider"])[0].replace("_", " ")
    value = t["transaction"]["value"] or 0
    text = f"**{t['ticker']}**: {t['insider']['name']} ({role}) bought ${value:,.0f}\n{t['filing_url']}"
    requests.post(HOOK, json={"content": text}, timeout=30).raise_for_status()


def main() -> None:
    start = since()
    for t in new_buys(start):
        if (t["transaction"]["value"] or 0) >= MIN_VALUE:
            alert(t)
    STATE.write_text(dt.date.today().isoformat())


if __name__ == "__main__":
    main()
