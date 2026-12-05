# Telegram alert bot

Sends large insider purchases to your own Telegram chat. Python, no dependencies, Free plan.

## Set up
1. In Telegram, message `@BotFather`, send `/newbot`, pick a name. Copy the token it gives you.
2. Open a chat with your new bot and send it any message (a bot cannot message you first).
3. Find your chat id: open `https://api.telegram.org/bot<TOKEN>/getUpdates` in a browser and read `message.chat.id`.
4. Set the variables and test:

```powershell
$env:ARKANUM_KEY = "..."          # free key: arkanumdata.com/developers
$env:TELEGRAM_BOT_TOKEN = "..."
$env:TELEGRAM_CHAT_ID = "..."
python bot.py --test
python bot.py
```

`MIN_VALUE` (default 500000) sets the smallest buy to send. Sent trades are remembered in `.seen.json`, so running it every hour never repeats an alert. Run the tests with `python -m unittest`.

Keep the token in an environment variable or secret store, never in code you commit.
