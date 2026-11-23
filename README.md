# Arkanum Data examples

Small, working starter projects for the [Arkanum Data](https://arkanumdata.com) insider trading API and MCP server. Arkanum turns SEC Form 4 filings into clean insider trades, each linked to its filing, with an activity score, a plain-English reading and company risk flags.

| Example | What it does | Plan |
|---|---|---|
| [discord-alert-bot](discord-alert-bot/) | Posts large insider purchases to a Discord channel (Python, about 40 lines) | Free |
| [risk-flags-watchlist](risk-flags-watchlist/) | Prints SEC red flags for a list of tickers (Node.js, no dependencies) | Hobby or Pro |
| [ai-apps](ai-apps/) | Connects insider trading data to Claude, ChatGPT, Gemini, Grok, Claude Code or Cursor, with prompts to try | Free |

## Get a key
Free key at [arkanumdata.com/developers](https://arkanumdata.com/developers). Free covers the last 30 days of insider trades at 100 requests a day; Hobby ($19 a month) adds the analysis, hourly updates and risk flags; Pro ($49 a month) adds history back to 2006, webhooks and commercial use.

- API base: `https://arkanumdata.com/api/v1`, key in the `Authorization: Bearer` header
- OpenAPI spec: [arkanumdata.com/api/v1/openapi.json](https://arkanumdata.com/api/v1/openapi.json)
- MCP server: `https://arkanumdata.com/api/v1/mcp`

Keep your key in an environment variable or your platform's secret store, never in code you commit.

## A note on what this data is
These examples alert and report; they don't trade. Arkanum's own research found that copying insider purchases did not beat the S&P 500 in 2023 to 2025 ([arkanumdata.com/research](https://arkanumdata.com/research)). Treat insider trades as context, not buy signals. Nothing here is investment advice.

## License
MIT. See [LICENSE](LICENSE). The data itself comes from the Arkanum API under its [terms](https://arkanumdata.com/terms).
