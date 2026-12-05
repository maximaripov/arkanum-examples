# Webhook receiver

Three small receivers for Arkanum webhooks. New trades matching your filter are POSTed after each hourly update as `{ "event": "insider_trades.new", "sent_at": ..., "data": [trade, ...] }`. Webhooks need a Hobby key (1 webhook) or Pro key (up to 10).

| File | Runs on |
|---|---|
| `worker.js` | Cloudflare Workers (no server to keep) |
| `server.mjs` + `verify.mjs` | Node.js 18 or later, no dependencies |
| `app.py` | Python, FastAPI |

## Register a webhook
```bash
curl -X POST https://arkanumdata.com/api/v1/webhooks \
  -H "Authorization: Bearer your_key" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://your-address", "sides": ["buy"], "min_value": 500000}'
```
The reply holds the signing secret once. Store it as `ARKANUM_WEBHOOK_SECRET`. Send a test delivery with `POST /webhooks/{id}/test`.

## How the signature works
The header is `X-Arkanum-Signature: t=<unix>,v1=<hex>`, where `v1` is the HMAC-SHA256 of `"<t>.<raw body>"` with your secret. All three receivers check it against the raw bytes, compare in constant time and reject anything older than 5 minutes. Answer with a 200 quickly and do slow work afterwards.

Tests: `node --test` (Node) and `python -m unittest` (needs `pip install fastapi`).
