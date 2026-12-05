# Insider trading data in AI apps (MCP)

Arkanum's MCP server lets an AI app look up SEC insider trades while it answers you. Address:

```
https://arkanumdata.com/api/v1/mcp
```

## Chat apps
- **Claude** (claude.ai or the desktop app): Settings, Connectors, Add custom connector. Paste the address, press Add, then Connect.
- **ChatGPT**: Add custom MCP server, paste the address.
- **Gemini**: Add custom connector, paste the address.
- **Grok**: grok.com/connectors, New Connector, Custom. Paste the address and add the header `Authorization: Bearer your_key`.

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

Scores, readings and red flags need Hobby or Pro; the Free plan returns the trades themselves. The full tool list and more detail: [arkanumdata.com/insider-trading-mcp-server](https://arkanumdata.com/insider-trading-mcp-server). The REST API is described by the [OpenAPI spec](https://arkanumdata.com/api/v1/openapi.json).
