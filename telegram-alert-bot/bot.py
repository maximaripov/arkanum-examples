"""Send large insider purchases to Telegram.

Reads open-market insider buys from the Arkanum Data API (SEC Form 4 filings), and sends each one at
or above MIN_VALUE to your Telegram chat with a link to the filing. Each trade is sent once.
Run it on a schedule (cron, Task Scheduler, GitHub Actions). Works on the Free plan.

    python bot.py --test     # sends one test message, no API call
    python bot.py            # sends new buys
"""
import datetime as dt
import html
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

SITE = "https://arkanumdata.com"
API = f"{SITE}/api/v1"
MIN_VALUE = int(os.environ.get("MIN_VALUE", "500000"))
STATE = pathlib.Path(os.environ.get("STATE_FILE", ".seen.json"))
TICKERS = {x.strip().upper() for x in os.environ.get("TICKERS", "").replace(",", " ").split()}  # empty = every ticker
KEEP = 2000  # how many sent trades to remember


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def new_buys(filed_from: str) -> list[dict]:
    """Every open-market purchase filed since filed_from, following next_cursor across pages."""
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
    text = html.escape(f"{t['ticker']}: {t['insider']['name']} ({role}) bought ${value:,.0f}")
    return f'<a href="{SITE}/insider/{t["insider"]["cik"]}">{text}</a>'  # the whole line links to the insider's page on Arkanum, which lists the trade


def send(text: str) -> None:
    token, chat = os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"]
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "parse_mode": "HTML", "disable_web_page_preview": "true"}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=data, timeout=30).read()


def load_seen() -> list[str]:
    return json.loads(STATE.read_text()) if STATE.exists() else []


def main() -> None:
    if "--test" in sys.argv:
        send("Arkanum alert bot is connected.")
        return
    seen = load_seen()
    yesterday = (dt.date.today() - dt.timedelta(days=1)).isoformat()
    for t in new_buys(yesterday):
        if (t["transaction"]["value"] or 0) >= MIN_VALUE and (not TICKERS or t["ticker"].upper() in TICKERS) and trade_id(t) not in seen:
            send(message(t))
            seen.append(trade_id(t))
            STATE.write_text(json.dumps(seen[-KEEP:]))  # saved after each send, so a crash never repeats alerts


if __name__ == "__main__":
    main()
