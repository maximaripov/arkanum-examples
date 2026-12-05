import { test } from "node:test";
import assert from "node:assert/strict";
import { esc, feed } from "./feed.mjs";

const trade = {
  accession: "0001-26-000001", ticker: "AB&C", filed: "2026-12-04", filing_url: "https://example.com/f?a=1&b=2",
  insider: { name: "Jane <Doe>", roles: ["chief_executive_officer"] },
  transaction: { shares: 100, price: 12.5, value: 1250 },
  reading: { summary: "CEO bought $1K." },
};

test("esc escapes XML characters", () => assert.equal(esc(`<&">`), "&lt;&amp;&quot;&gt;"));

test("feed holds one escaped item per trade", () => {
  const xml = feed([trade]);
  assert.match(xml, /<title>AB&amp;C: Jane &lt;Doe&gt; \(chief executive officer\) bought \$1,250<\/title>/);
  assert.match(xml, /<link>https:\/\/example.com\/f\?a=1&amp;b=2<\/link>/);
  assert.equal(xml.match(/<item>/g).length, 1);
});
