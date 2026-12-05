# Slack alert bot

Posts large insider purchases to a Slack channel. Python, no dependencies, Free plan.

## Set up
1. Slack: create an app at api.slack.com/apps, turn on **Incoming Webhooks**, add one to a channel, copy the URL.
2. Run:

```powershell
$env:ARKANUM_KEY = "..."          # free key: arkanumdata.com/developers
$env:SLACK_WEBHOOK = "https://hooks.slack.com/services/..."
python bot.py
```

`MIN_VALUE` (default 500000) sets the smallest buy to post. Posted trades are remembered in `.seen.json`. Tests: `python -m unittest`.
