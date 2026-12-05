// Show what a tracked fund bought, added to, trimmed and sold out of last quarter (13F). Hobby or Pro plan.
// Usage: ARKANUM_KEY=... node tracker.mjs "berkshire"      (no argument lists the tracked funds)
import { pathToFileURL } from "node:url";

const API = "https://arkanumdata.com/api/v1";
const get = async (path) => {
  const res = await fetch(API + path, { headers: { Authorization: `Bearer ${process.env.ARKANUM_KEY}`, "User-Agent": "arkanum-examples/1.0" } });
  if (!res.ok) throw new Error(`API ${res.status}: ${await res.text()}`);
  return res.json();
};

const usd = (n) => `$${Math.round(n).toLocaleString("en-US")}`;
const label = { new: "New positions", added: "Added to", reduced: "Reduced" };

/** Groups a /funds/{cik}/holdings reply into readable lines. */
export function summarize(h) {
  const out = [`${h.name} (${h.manager}), period ${h.period} vs ${h.previous_period}, total ${usd(h.total_value)}`];
  for (const kind of ["new", "added", "reduced"]) {
    const rows = h.holdings.filter((x) => x.change === kind);
    if (!rows.length) continue;
    out.push("", `${label[kind]} (${rows.length}):`);
    for (const x of rows) {
      const pct = x.change_pct == null ? "" : `, shares ${x.change_pct > 0 ? "+" : ""}${x.change_pct}%`;
      out.push(`  ${x.ticker ?? x.name}: ${usd(x.value)}, ${x.pct_of_portfolio}% of fund${pct}`);
    }
  }
  if (h.sold_out?.length) {
    out.push("", `Sold out of (${h.sold_out.length}):`);
    for (const x of h.sold_out) out.push(`  ${x.ticker ?? x.name}`);
  }
  out.push("", `Filing: ${h.filing_url}`);
  return out.join("\n");
}

async function main() {
  const query = (process.argv[2] ?? "").toLowerCase();
  const { data } = await get("/funds");
  if (!query) return console.log(data.map((f) => `${f.name} (cik ${f.cik})`).join("\n"));
  const fund = data.find((f) => `${f.name} ${f.manager}`.toLowerCase().includes(query));
  if (!fund) throw new Error(`No tracked fund matches "${query}". Run without an argument to list them.`);
  console.log(summarize(await get(`/funds/${fund.cik}/holdings`)));
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main().catch((e) => { console.error(e.message); process.exit(1); });
