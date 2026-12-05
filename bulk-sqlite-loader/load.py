"""Download the yearly bulk files and load them into a local SQLite database. Hobby (2023 on) or Pro (2006 on).

    python load.py 2024 2025        # loads those years into insiders.db, table trades
    python load.py                  # loads the newest year

Standard library only. Every column is stored as text (SQLite converts when you CAST), because the
column list comes from the files themselves. Download links expire after one hour, so run it soon after.
"""
import csv
import gzip
import io
import json
import os
import sqlite3
import sys
import urllib.request

API = "https://arkanumdata.com/api/v1"


def get_json(url: str) -> dict:
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def load_csv_gz(raw: bytes, db: sqlite3.Connection, table: str = "trades") -> int:
    """Loads one gzipped CSV into the table (created on first use). Returns rows added."""
    reader = csv.reader(io.TextIOWrapper(io.BytesIO(gzip.decompress(raw)), encoding="utf-8", newline=""))
    header = next(reader)
    cols = ", ".join(f'"{c}"' for c in header)
    db.execute(f"CREATE TABLE IF NOT EXISTS {table} ({', '.join(f'{chr(34)}{c}{chr(34)} TEXT' for c in header)})")
    marks = ", ".join("?" for _ in header)
    cur = db.executemany(f"INSERT INTO {table} ({cols}) VALUES ({marks})", reader)
    db.commit()
    return cur.rowcount


def main() -> None:
    files = [f for f in get_json(f"{API}/bulk")["data"] if "csv" in f["format"].lower()]
    years = [int(y) for y in sys.argv[1:]] or [max(f["year"] for f in files)]
    db = sqlite3.connect("insiders.db")
    for f in files:
        if f["year"] in years:
            with urllib.request.urlopen(f["url"], timeout=300) as r:  # the link is pre-signed: no key header
                n = load_csv_gz(r.read(), db)
            print(f"{f['name']}: {n:,} rows")
    print("Done. Try: sqlite3 insiders.db \"select count(*) from trades\"")


if __name__ == "__main__":
    main()
