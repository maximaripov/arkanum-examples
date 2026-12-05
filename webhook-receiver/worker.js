// Cloudflare Worker webhook receiver. Deploy: npx wrangler deploy worker.js --name arkanum-hook --compatibility-date 2025-01-01
// Then: npx wrangler secret put ARKANUM_WEBHOOK_SECRET   and register the worker's URL with POST /webhooks.
const hex = (buf) => [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");

async function verify(secret, header, raw, tolerance = 300) {
  const parts = Object.fromEntries(
    String(header ?? "").split(",").map((p) => [p.slice(0, p.indexOf("=")).trim(), p.slice(p.indexOf("=") + 1).trim()]),
  );
  const t = Number(parts.t);
  if (!parts.v1 || !Number.isFinite(t) || Math.abs(Date.now() / 1000 - t) > tolerance) return false;
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const expected = hex(await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(`${t}.${raw}`)));
  if (expected.length !== parts.v1.length) return false;
  let diff = 0; // constant-time compare
  for (let i = 0; i < expected.length; i++) diff |= expected.charCodeAt(i) ^ parts.v1.charCodeAt(i);
  return diff === 0;
}

export default {
  async fetch(request, env, ctx) {
    const raw = await request.text();
    if (request.method !== "POST" || !(await verify(env.ARKANUM_WEBHOOK_SECRET, request.headers.get("X-Arkanum-Signature"), raw))) {
      return new Response("bad signature", { status: 401 });
    }
    const { event, data } = JSON.parse(raw);
    ctx.waitUntil(Promise.resolve(data.forEach((t) => console.log(event, t.ticker, t.transaction?.value)))); // slow work goes here
    return new Response("ok");
  },
};
