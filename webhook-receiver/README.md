# Webhook receiver

Three small receivers for Arkanum webhooks. New trades matching your filter are POSTed after each hourly update as `{ "event": "insider_trades.new", "sent_at": ..., "data": [trade, ...] }`. Webhooks need the **Hobby plan (1 webhook) or Pro (up to 10)**.

| File | Runs on |
|---|---|
| `worker.js` | Cloudflare Workers (no server to keep) |
| `server.mjs` + `verify.mjs` | Node 18 or newer, no dependencies |
| `app.py` | Python, FastAPI |

## Register one
```powershell
curl.exe -X POST https://arkanumdata.com/api/v1/webhooks -H "Authorization: Bearer $env:ARKANUM_KEY" -H "Content-Type: application/json" -d '{\"url\":\"https://your-address\",\"sides\":[\"buy\"],\"min_value\":500000}'
```
The reply holds the signing secret **once**. Store it as `ARKANUM_WEBHOOK_SECRET`. Test delivery with `POST /webhooks/{id}/test`.

## How the signature works
Header `X-Arkanum-Signature: t=<unix>,v1=<hex>`, where `v1` is HMAC-SHA256 of `"<t>.<raw body>"` with your secret. All three receivers check it against the raw bytes, compare in constant time, and reject anything older than 5 minutes. Answer fast with a 200 and do slow work after.

Tests: `node --test` (Node) and `python -m unittest` (needs `pip install fastapi`). The Cloudflare Worker was not deployed here; its verify code follows the same steps with WebCrypto.
