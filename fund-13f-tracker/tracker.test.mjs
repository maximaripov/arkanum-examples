import { test } from "node:test";
import assert from "node:assert/strict";
import { summarize } from "./tracker.mjs";

const fund = {
  name: "Example Fund", manager: "Pat Example", period: "2026-09-30", previous_period: "2026-06-30",
  total_value: 1000000, filing_url: "https://example.com/13f",
  holdings: [
    { ticker: "AAA", name: "AAA Inc", value: 500000, pct_of_portfolio: 50, change: "new", change_pct: null },
    { ticker: null, name: "BBB Corp", value: 300000, pct_of_portfolio: 30, change: "added", change_pct: 12.5 },
    { ticker: "CCC", name: "CCC", value: 200000, pct_of_portfolio: 20, change: "held", change_pct: 0 },
  ],
  sold_out: [{ ticker: "DDD", name: "DDD" }],
};

test("summarize groups by change and skips held positions", () => {
  const text = summarize(fund);
  assert.match(text, /New positions \(1\):\n {2}AAA: \$500,000, 50% of fund/);
  assert.match(text, /Added to \(1\):\n {2}BBB Corp: \$300,000, 30% of fund, shares \+12.5%/);
  assert.match(text, /Sold out of \(1\):\n {2}DDD/);
  assert.doesNotMatch(text, /CCC/);
});
