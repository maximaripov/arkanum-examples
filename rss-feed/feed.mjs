// Build an RSS 2.0 feed of recent insider purchases from the Arkanum Data API (Free plan).
// Usage: ARKANUM_KEY=... node feed.mjs > feed.xml      (MIN_VALUE and DAYS are optional)
import { pathToFileURL } from "node:url";

const API = "https://arkanumdata.com/api/v1";

export const esc = (s) =>
  String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");

export function item(t) {
  const role = (t.insider.roles?.[0] ?? "insider").replaceAll("_", " ");
  const value = Math.round(t.transaction.value ?? 0).toLocaleString("en-US");
  const x = t.transaction;
  return `<item>
<title>${esc(`${t.ticker}: ${t.insider.name} (${role}) bought $${value}`)}</title>
<link>${esc(t.filing_url)}</link>
<guid isPermaLink="false">${esc(`${t.accession}:${t.ticker}:${x.shares}:${x.price}`)}</guid>
<pubDate>${new Date(`${t.filed}T12:00:00Z`).toUTCString()}</pubDate>
<description>${esc(t.reading?.summary ?? "")}</description>
</item>`;
}

export function feed(trades) {
  return `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Insider purchases (Arkanum Data)</title>
<link>https://arkanumdata.com</link>
<description>Open-market insider buys from SEC Form 4 filings. Not investment advice.</description>
${trades.map(item).join("\n")}
</channel></rss>
`;
}

async function main() {
  const days = Number(process.env.DAYS ?? 7);
  const min = Number(process.env.MIN_VALUE ?? 100000);
  const from = new Date(Date.now() - days * 86400000).toISOString().slice(0, 10);
  const url = `${API}/insider-trades?side=buy&filed_from=${from}&min_value=${min}&limit=100`;
  const res = await fetch(url, { headers: { Authorization: `Bearer ${process.env.ARKANUM_KEY}`, "User-Agent": "arkanum-examples/1.0" } });
  if (!res.ok) throw new Error(`API ${res.status}: ${await res.text()}`);
  const { data } = await res.json();
  process.stdout.write(feed(data));
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main().catch((e) => { console.error(e.message); process.exit(1); });
