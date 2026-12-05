"""Send new SEC red flags for your watchlist to Telegram. Needs the Hobby or Pro plan.

Uses /watchlist/warnings (new red-flag 8-Ks for the tickers on your Arkanum watchlist) and remembers
the time of the last check, so each warning is sent once. Run it every hour or so.

    python alerts.py --test     # sends one test message
    python alerts.py
"""
import datetime as dt
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

API = "https://arkanumdata.com/api/v1"
STATE = pathlib.Path(os.environ.get("STATE_FILE", ".since"))


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def message(w: dict) -> str:
    return f"{w['ticker']}: {w['title']} ({w['kind']}), filed {w['filed']}\n{w['filing_url']}"


def send(text: str) -> None:
    token, chat = os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"]
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "true"}).encode()
    urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=data, timeout=30).read()


def main() -> None:
    if "--test" in sys.argv:
        send("Arkanum warnings bot is connected.")
        return
    since = STATE.read_text().strip() if STATE.exists() else (dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1)).isoformat()
    body = api("/watchlist/warnings", since=since)
    for w in body["data"]:
        send(message(w))
    STATE.write_text(body["now"])  # saved only after every message went out


if __name__ == "__main__":
    main()
