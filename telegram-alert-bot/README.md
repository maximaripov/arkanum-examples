# Telegram alert bot

Sends large insider purchases to a Telegram chat. Python, no dependencies, works on the Free plan.

## Set up
1. In Telegram, message `@BotFather`, send `/newbot` and pick a name. Copy the token it returns.
2. Open a chat with the new bot and send it any message (a bot cannot message you first).
3. Find your chat id: open `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and read `message.chat.id`.
4. Set the variables and test:

```bash
export ARKANUM_KEY=your_key            # free key: arkanumdata.com/developers
export TELEGRAM_BOT_TOKEN=your_bot_token
export TELEGRAM_CHAT_ID=your_chat_id
python bot.py --test
python bot.py
```

| Setting | Default | Meaning |
|---|---|---|
| `MIN_VALUE` | `500000` | Smallest purchase to send, in dollars |
| `TICKERS` | empty (all) | Only alert for these tickers, separated by spaces or commas, for example `NET PLTR KO` |
| `STATE_FILE` | `.seen.json` | Where sent trades are remembered, so a trade is never sent twice |

Each alert is one clickable line that opens the insider's page on Arkanum Data, which lists the trade and the SEC filing.

Run it on a schedule (cron, Task Scheduler, GitHub Actions). Tests: `python -m unittest`.

Keep the token and key in environment variables or a secret store, never in code you commit.
