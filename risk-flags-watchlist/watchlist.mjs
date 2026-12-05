#!/usr/bin/env node
// Prints the SEC red flags for a list of tickers, from the Arkanum Data API
// (GET /companies/{ticker}/risk-flags). Node 18+, no dependencies. Needs a Hobby or Pro key.
//
//   ARKANUM_KEY=your_key node watchlist.mjs AAPL TSLA NVDA
//
// Flags come from SEC filings only (serious 8-Ks, going-concern and late-filing notices, leadership
// changes, finances turning to losses and more), each with a link to the filing.
const API = "https://arkanumdata.com/api/v1";
const KEY = process.env.ARKANUM_KEY;
const tickers = process.argv.slice(2).map((t) => t.toUpperCase());

if (!KEY || !tickers.length) {
  console.error("Usage: ARKANUM_KEY=your_key node watchlist.mjs TICKER [TICKER ...]");
  process.exit(1);
}

async function riskFlags(ticker) {
  const r = await fetch(`${API}/companies/${encodeURIComponent(ticker)}/risk-flags`, { headers: { Authorization: `Bearer ${KEY}` } });
  if (!r.ok) throw new Error(`${ticker}: HTTP ${r.status} ${(await r.text()).slice(0, 200)}`);
  return r.json();
}

let anyRed = false, failed = false;
for (const t of tickers) {
  try {
    const d = await riskFlags(t);
    const red = d.flags.filter((f) => f.severity === "red_flag");
    const worth = d.flags.filter((f) => f.severity !== "red_flag");
    anyRed ||= red.length > 0;
    console.log(`\n${d.ticker}${d.company ? ` (${d.company})` : ""}: ${red.length} red flag${red.length === 1 ? "" : "s"}, ${worth.length} worth knowing`);
    for (const f of [...red, ...worth]) {
      console.log(`  ${f.severity === "red_flag" ? "RED " : "info"}  ${f.text}${f.filing_url ? `\n        ${f.filing_url}` : ""}`);
    }
    if (d.not_checked?.length) console.log(`  (not checked: ${d.not_checked.join(", ")})`);
  } catch (e) {
    console.error(`\n${e.message}`);
    failed = true;
  }
}
console.log("\nFrom SEC filings only. No flags means none of the checks found anything, not that a stock is safe.");
// Exit code 2 when any ticker has a red flag, so a scheduler or CI job can react to it;
// 1 when a lookup failed (bad key, network); 0 otherwise.
process.exit(failed ? 1 : anyRed ? 2 : 0);
