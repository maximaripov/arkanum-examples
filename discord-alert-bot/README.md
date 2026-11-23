# Insider trading alert bot for Discord

Posts large open-market insider purchases (SEC Form 4) to a Discord channel, each with a link to the filing. Python, one file, works on Arkanum's Free plan.

```
**DKNG**: Example Director (director) bought $1,002,100
https://www.sec.gov/Archives/edgar/data/...
```

## Run it
```bash
pip install -r requirements.txt
export ARKANUM_KEY=ark_...            # free key: arkanumdata.com/developers
export DISCORD_WEBHOOK=https://discord.com/api/webhooks/...
python bot.py
```
On Windows PowerShell use `$env:ARKANUM_KEY = "ark_..."` instead of `export`.

| Setting | Default | Meaning |
|---|---|---|
| `MIN_VALUE` | `500000` | Smallest purchase to post, in dollars |
| `STATE_FILE` | `.last_run` | Where the bot remembers its last run date |

The first run posts purchases filed since yesterday; later runs pick up from the last run. On the Free plan the API updates once a day, so a daily schedule is enough; Hobby and Pro update hourly.

## Schedule it
- **cron:** `0 13 * * 1-5 cd /path/to/discord-alert-bot && python bot.py`
- **GitHub Actions:** a workflow with `on: schedule: - cron: "0 13 * * 1-5"`, the two values as repository secrets, and the state file kept with `actions/cache` or committed back.

## Test it without a key
```bash
python test_bot.py
```

Alerts, not advice: copying insider purchases did not beat the S&P 500 in 2023 to 2025 ([arkanumdata.com/research](https://arkanumdata.com/research)).
