"""FastAPI webhook receiver.

    pip install fastapi uvicorn
    ARKANUM_WEBHOOK_SECRET=... uvicorn app:app --port 8787
"""
import hashlib
import hmac
import json
import os
import time

from fastapi import FastAPI, HTTPException, Request


def verify(secret: str, header: str | None, raw: bytes, now: float | None = None, tolerance: int = 300) -> bool:
    """True if the X-Arkanum-Signature header matches the raw body and is recent."""
    parts = dict(p.strip().split("=", 1) for p in (header or "").split(",") if "=" in p)
    try:
        t = int(parts["t"])
        sent = parts["v1"]
    except (KeyError, ValueError):
        return False
    if abs((now if now is not None else time.time()) - t) > tolerance:
        return False
    expected = hmac.new(secret.encode(), f"{t}.".encode() + raw, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, sent)


app = FastAPI()


@app.post("/")
async def receive(request: Request):
    raw = await request.body()  # verify the exact bytes, not re-serialized JSON
    if not verify(os.environ["ARKANUM_WEBHOOK_SECRET"], request.headers.get("x-arkanum-signature"), raw):
        raise HTTPException(status_code=401, detail="bad signature")
    body = json.loads(raw)
    for t in body["data"]:
        print(body["event"], t["ticker"], t["insider"]["name"], t["transaction"]["value"])
    return {"ok": True}
