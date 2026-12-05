// Verify an Arkanum webhook: header "X-Arkanum-Signature: t=<unix>,v1=<hex HMAC-SHA256 of '<t>.<raw body>'>".
import { createHmac, timingSafeEqual } from "node:crypto";

/** True if the signature matches the raw body and is no older than `tolerance` seconds. */
export function verify(secret, header, rawBody, now = Date.now() / 1000, tolerance = 300) {
  const parts = Object.fromEntries(
    String(header ?? "").split(",").map((p) => [p.slice(0, p.indexOf("=")).trim(), p.slice(p.indexOf("=") + 1).trim()]),
  );
  const t = Number(parts.t);
  if (!parts.v1 || !Number.isFinite(t) || Math.abs(now - t) > tolerance) return false;
  const expected = createHmac("sha256", secret).update(`${t}.${rawBody}`).digest("hex");
  const a = Buffer.from(expected), b = Buffer.from(parts.v1);
  return a.length === b.length && timingSafeEqual(a, b);
}
