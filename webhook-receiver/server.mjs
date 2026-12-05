// Node webhook receiver, no dependencies. Run: ARKANUM_WEBHOOK_SECRET=... node server.mjs
// Expose it on a public https address (a tunnel such as cloudflared works) and register that address with POST /webhooks.
import { createServer } from "node:http";
import { verify } from "./verify.mjs";

const SECRET = process.env.ARKANUM_WEBHOOK_SECRET;

createServer((req, res) => {
  const chunks = [];
  req.on("data", (c) => chunks.push(c));
  req.on("end", () => {
    const raw = Buffer.concat(chunks).toString("utf8"); // verify the exact bytes, not re-serialized JSON
    if (req.method !== "POST" || !verify(SECRET, req.headers["x-arkanum-signature"], raw)) {
      res.writeHead(401).end("bad signature");
      return;
    }
    const { event, data } = JSON.parse(raw);
    for (const t of data) console.log(event, t.ticker, t.insider?.name, t.transaction?.value);
    res.writeHead(200).end("ok"); // answer quickly; do slow work after responding
  });
}).listen(process.env.PORT ?? 8787, () => console.log("listening"));
