"""Email a digest of insider cluster buys: several officers or directors buying the same stock.

Uses /clusters (Hobby or Pro plan) and the standard library's smtplib, so there is nothing to install.

    python digest.py --print     # show the digest, send nothing
    python digest.py             # send it
"""
import json
import os
import smtplib
import sys
import urllib.parse
import urllib.request
from email.message import EmailMessage

API = "https://arkanumdata.com/api/v1"


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def names(insiders) -> str:
    """The insiders field may hold plain names or objects with a name."""
    return ", ".join(i["name"] if isinstance(i, dict) else str(i) for i in insiders)


def build(clusters: list[dict], days: int) -> str:
    if not clusters:
        return f"No cluster buys in the last {days} days."
    lines = [f"Cluster buys, last {days} days (several insiders buying the same stock):", ""]
    for c in clusters:
        lines.append(
            f"{c['ticker']} ({c['company']}): {c['insider_count']} insiders, ${c['total_value']:,.0f} total, "
            f"{c['first_trade']} to {c['last_trade']}"
        )
        lines.append(f"  {names(c['insiders'])}")
    lines += ["", "Insider trades are context, not buy signals. Nothing here is investment advice."]
    return "\n".join(lines)


def send(subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["Subject"], msg["From"], msg["To"] = subject, os.environ["SMTP_USER"], os.environ["MAIL_TO"]
    msg.set_content(body)
    with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.environ.get("SMTP_PORT", "587"))) as s:
        s.starttls()
        s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"])
        s.send_message(msg)


def main() -> None:
    days = int(os.environ.get("DAYS", "7"))
    clusters = api("/clusters", side="buy", days=days, min_insiders=int(os.environ.get("MIN_INSIDERS", "2")))["data"]
    body = build(clusters, days)
    if "--print" in sys.argv:
        print(body)
    else:
        send(f"Insider cluster buys ({len(clusters)})", body)


if __name__ == "__main__":
    main()
