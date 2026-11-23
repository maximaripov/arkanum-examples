# Insider trading data in AI apps (MCP)

Arkanum's MCP server lets an AI app look up SEC insider trades while it answers you. Address:

```
https://arkanumdata.com/api/v1/mcp
```

## Chat apps
- **Claude** (claude.ai or the desktop app): Settings, Connectors, Add custom connector. Paste the address, press Add, then Connect.
- **ChatGPT**: Add custom MCP server, paste the address.
- **Gemini**: Add custom connector, paste the address.
- **Grok**: grok.com/connectors, New Connector, Custom. Paste the address and add the header `Authorization: Bearer ark_...`.

Claude, ChatGPT and Gemini then open a sign-in page on arkanumdata.com: paste your key, or get a free one there with your email.

## Coding tools
**Claude Code:**
```bash
claude mcp add --transport http arkanum https://arkanumdata.com/api/v1/mcp --header "Authorization: Bearer $ARKANUM_KEY"
```

**Cursor** (`.cursor/mcp.json`) and other tools that read an `mcpServers` file:
```json
{
  "mcpServers": {
    "arkanum": {
      "url": "https://arkanumdata.com/api/v1/mcp",
      "headers": { "Authorization": "Bearer ${env:ARKANUM_KEY}" }
    }
  }
}
```
Keep the key in an environment variable, not in a file you commit.

## Prompts to try
- "Has anyone at NVIDIA bought or sold shares recently? Explain each trade." (any plan)
- "What are the risk flags for Tesla based on its SEC filings?" (Hobby and Pro)
- "Which insider buys this week were the most unusual, and why?" (Hobby and Pro)
- "What were the most unusual CEO buys from 2008 to 2016, and why did each score high?" (Pro)

## Build an app with an AI coding tool
Paste this into Claude Code, Cursor or a similar tool:

> Build a Next.js app with the Arkanum API (OpenAPI spec: https://arkanumdata.com/api/v1/openapi.json). Keep my API key on the server in ARKANUM_KEY and call the API only from server routes. Let me add tickers to a watchlist. For each ticker show recent insider trades from /insider-trades (who, buy or sell, value, the SEC filing link), the activity score and reading for each trade, and the company's red flags from /companies/{ticker}/risk-flags.

Scores, readings and red flags need Hobby or Pro; the Free plan returns the trades themselves. More: [arkanumdata.com/insider-trading-mcp-server](https://arkanumdata.com/insider-trading-mcp-server).
