# Red-flag alerts to Telegram

Sends new SEC red flags (serious 8-Ks) for the tickers on your Arkanum watchlist to Telegram. Python, no dependencies. Needs a Hobby or Pro key. The [Telegram alert bot](../telegram-alert-bot/) README has the Telegram setup steps.

1. Set your watchlist (replaces the old one):

```bash
curl -X PUT https://arkanumdata.com/api/v1/watchlist \
  -H "Authorization: Bearer your_key" \
  -H "Content-Type: application/json" \
  -d '{"tickers": ["AAPL", "NVDA"]}'
```

2. Run it:

```bash
export ARKANUM_KEY=your_key
export TELEGRAM_BOT_TOKEN=your_bot_token
export TELEGRAM_CHAT_ID=your_chat_id
python alerts.py --test
python alerts.py
```

The time of the last check is kept in `.since` (override with `STATE_FILE`), so each warning is sent once. Run it hourly from cron or Task Scheduler. Tests: `python -m unittest`.
