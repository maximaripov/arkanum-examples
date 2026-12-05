# MCP prompt cookbook

Prompts to paste into Claude, ChatGPT, Gemini, Grok, Claude Code or Cursor once the Arkanum MCP server is connected (`https://arkanumdata.com/api/v1/mcp`; setup in [ai-apps](../ai-apps/)). Each shows the tool the AI should reach for. Results change daily, so the prompts say what to check rather than what you will see.

Plans: Free covers the last 30 days; the tools marked (Hobby) or (Pro) need that plan.

## Recent trades
| Prompt | Tool |
|---|---|
| "Show insider buys over $500K filed this week. For each, give the insider's role and a link to the filing." | `search_insider_trades` |
| "What was filed in the last few hours?" (Hobby) | `latest_insider_trades` |
| "Which insider buys scored highest this month, and why did they score that way?" (Hobby) | `unusual_insider_buys` |
| "List large insider sales not made under a 10b5-1 plan." (Hobby) | `large_insider_sales` |
| "Show me the full filing for accession 0002120865-26-000009." | `get_filing` |

## Patterns across insiders
| Prompt | Tool |
|---|---|
| "Which stocks had three or more insiders buying in the last 30 days?" (Hobby) | `insider_clusters` |
| "Who keeps adding to their stake purchase after purchase?" (Hobby) | `insider_accumulation` |
| "Rank insiders by their buying track record. Say how the score is built." (Hobby) | `insider_leaderboard` |
| "Find insiders named Novogratz and summarise their recent trades." | `search_insiders`, `get_insider` |

## History and context
| Prompt | Tool |
|---|---|
| "The biggest CEO purchases of 2008, with links to the filings." (Pro) | `search_insider_history` |
| "Before I look at NVDA insider sales, show me its company profile and any red flags." | `get_company`, `company_risk_flags` (Hobby) |
| "What planned insider sales (Form 144) were filed this week?" (Pro) | `form_144_notices` |
| "Any red-flag 8-Ks in the last few days? Explain each in plain English." (Hobby) | `market_warnings` |

## Funds and big holders
| Prompt | Tool |
|---|---|
| "Which funds do you track? Pick one and show what it bought, added to and sold out of last quarter." (Hobby) | `list_funds`, `fund_holdings` |
| "Who filed 5%+ stakes in the last month?" (Hobby) | `big_stakes` |

## Watchlist
| Prompt | Tool |
|---|---|
| "Set my watchlist to AAPL, MSFT and NVDA, then check it for new red flags." (Hobby) | `set_watchlist`, `watchlist_warnings` |

## Good habits to include
- Ask for the **filing link** every time, so you can check the source.
- Ask the AI to **separate what the filing says from its own reading**.
- Remember the data is filings only: no prices or returns. Arkanum's own research found that copying insider purchases did not beat the S&P 500 in 2023 to 2025, so treat results as context, not buy signals.
