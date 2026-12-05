# Red-flag alerts to Telegram

Sends new SEC red flags (serious 8-Ks) for the tickers on your Arkanum watchlist to Telegram. Python, no dependencies. Needs the **Hobby or Pro** plan. Pairs with [telegram-alert-bot](../telegram-alert-bot/), which has the Telegram setup steps.

1. Set your watchlist (replaces the old one):

```powershell
curl.exe -X PUT https://arkanumdata.com/api/v1/watchlist -H "Authorization: Bearer $env:ARKANUM_KEY" -H "Content-Type: application/json" -d '{\"tickers\":[\"AAPL\",\"NVDA\"]}'
```

2. Run it:

```powershell
$env:ARKANUM_KEY = "..."
$env:TELEGRAM_BOT_TOKEN = "..."
$env:TELEGRAM_CHAT_ID = "..."
python alerts.py --test
python alerts.py
```

The time of the last check is kept in `.since`, so each warning is sent once. Run it hourly from cron or Task Scheduler. Tests: `python -m unittest`. The `PUT /watchlist` body shape is taken from the API's reply shape (`tickers`); if the call errors, check the OpenAPI spec.
