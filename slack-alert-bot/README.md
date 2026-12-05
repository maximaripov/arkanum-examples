# Slack alert bot

Posts large insider purchases to a Slack channel. Python, no dependencies, works on the Free plan.

## Set up
1. Create an app at api.slack.com/apps, turn on **Incoming Webhooks**, add one to a channel and copy the URL.
2. Run:

```bash
export ARKANUM_KEY=your_key            # free key: arkanumdata.com/developers
export SLACK_WEBHOOK=your_webhook_url
python bot.py
```

| Setting | Default | Meaning |
|---|---|---|
| `MIN_VALUE` | `500000` | Smallest purchase to post, in dollars |
| `STATE_FILE` | `.seen.json` | Where posted trades are remembered |

Tests: `python -m unittest`.
