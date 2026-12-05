# Arkanum Data examples

Small, working starter projects for the [Arkanum Data](https://arkanumdata.com) insider trading API and MCP server. Arkanum turns SEC Form 4 filings into clean insider trades, each linked to its filing, with an activity score, a plain-English reading and company risk flags.

| Example | What it does | Plan |
|---|---|---|
| [discord-alert-bot](discord-alert-bot/) | Posts large insider purchases to a Discord channel (Python, about 40 lines) | Free |
| [risk-flags-watchlist](risk-flags-watchlist/) | Prints SEC red flags for a list of tickers (Node.js, no dependencies) | Hobby or Pro |
| [ai-apps](ai-apps/) | Connects insider trading data to Claude, ChatGPT, Gemini, Grok, Claude Code or Cursor, with prompts to try | Free |
| [mcp-prompt-cookbook](mcp-prompt-cookbook/) | Prompts for every MCP tool, with the tool each should call | Free and up |
| [telegram-alert-bot](telegram-alert-bot/) | Sends large insider purchases to Telegram (Python, no dependencies) | Free |
| [slack-alert-bot](slack-alert-bot/) | Posts large insider purchases to Slack (Python, no dependencies) | Free |
| [rss-feed](rss-feed/) | Builds an RSS feed of recent insider purchases (Node.js) | Free |
| [sheets-and-csv](sheets-and-csv/) | Pulls recent buys into Google Sheets (Apps Script) or a CSV file (Python) | Free |
| [github-action-daily-report](github-action-daily-report/) | A scheduled GitHub Action that commits a daily markdown report | Free |
| [streamlit-dashboard](streamlit-dashboard/) | Ticker search page: company, trades, chart, risk flags (Streamlit) | Free, flags need Hobby |
| [cluster-email-digest](cluster-email-digest/) | Emails a digest of cluster buys (Python, smtplib) | Hobby or Pro |
| [warnings-telegram-alerts](warnings-telegram-alerts/) | Sends new red flags for your watchlist to Telegram (Python) | Hobby or Pro |
| [form144-cross-check](form144-cross-check/) | Matches planned sales (Form 144) to sales already filed on Form 4 (Python) | Hobby or Pro |
| [fund-13f-tracker](fund-13f-tracker/) | Shows what a fund bought, added to and sold out of last quarter (Node.js) | Hobby or Pro |
| [leaderboard-report](leaderboard-report/) | Markdown report of the insider leaderboard and stake builders (Python) | Hobby or Pro |
| [webhook-receiver](webhook-receiver/) | Signed-webhook receivers for Cloudflare Workers, Node and FastAPI | Hobby (1) or Pro (10) |
| [bulk-sqlite-loader](bulk-sqlite-loader/) | Loads the yearly bulk CSV files into SQLite (Python) | Hobby or Pro |
| [backtest-harness](backtest-harness/) | Measures returns after insider buys against the S&P 500 (Python, yfinance) | Pro for pre-2023 |

## Get a key
Free key at [arkanumdata.com/developers](https://arkanumdata.com/developers). Free covers the last 30 days of insider trades at 100 requests a day; Hobby ($19 a month) adds the analysis, hourly updates and risk flags; Pro ($49 a month) adds history back to 2006, more webhooks (10, Hobby has 1) and commercial use.

- API base: `https://arkanumdata.com/api/v1`, key in the `Authorization: Bearer` header
- OpenAPI spec: [arkanumdata.com/api/v1/openapi.json](https://arkanumdata.com/api/v1/openapi.json)
- MCP server: `https://arkanumdata.com/api/v1/mcp`

Keep your key in an environment variable or your platform's secret store, never in code you commit.

## A note on what this data is
These examples alert and report; they don't trade. Arkanum's own research found that copying insider purchases did not beat the S&P 500 in 2023 to 2025 ([arkanumdata.com/research](https://arkanumdata.com/research)). Treat insider trades as context, not buy signals. Nothing here is investment advice.

## License
MIT. See [LICENSE](LICENSE). The data itself comes from the Arkanum API under its [terms](https://arkanumdata.com/terms).
