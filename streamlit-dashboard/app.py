"""A small insider-trading dashboard: type a ticker, see its company profile, recent insider trades and risk flags.

    pip install -r requirements.txt
    ARKANUM_KEY=... streamlit run app.py

Trades and the company profile work on the Free plan. Risk flags need Hobby or Pro; on Free that
panel says so instead of failing.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

import pandas as pd
import streamlit as st

API = "https://arkanumdata.com/api/v1"


def api(path: str, **params) -> dict:
    query = urllib.parse.urlencode({k: v for k, v in params.items() if v})
    req = urllib.request.Request(
        f"{API}{path}?{query}",
        headers={"Authorization": f"Bearer {os.environ['ARKANUM_KEY']}", "User-Agent": "arkanum-examples/1.0"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def trades_frame(trades: list[dict]) -> pd.DataFrame:
    return pd.DataFrame([{
        "filed": t["filed"], "insider": t["insider"]["name"], "role": ", ".join(t["insider"]["roles"] or []),
        "type": t["transaction"]["type"], "shares": t["transaction"]["shares"], "value": t["transaction"]["value"],
        "score": (t.get("activity_score") or {}).get("score"), "filing": t["filing_url"],
    } for t in trades])


st.title("Insider trades")
ticker = st.text_input("Ticker", "NVDA").strip().upper()

if ticker:
    try:
        company = api(f"/companies/{ticker}")
        st.subheader(company.get("name") or company.get("company") or ticker)
        with st.expander("Company record"):
            st.json(company)

        trades = api("/insider-trades", ticker=ticker, limit=100)["data"]
        if trades:
            df = trades_frame(trades)
            st.dataframe(df, column_config={"filing": st.column_config.LinkColumn("filing")}, hide_index=True)
            st.bar_chart(df.groupby("type")["value"].sum())
        else:
            st.info("No insider trades in the last 30 days (the Free plan's window).")

        st.subheader("Risk flags")
        try:
            for f in api(f"/companies/{ticker}/risk-flags")["flags"] or []:
                st.write(f"**{f['severity']}**: {f['text']} ([filing]({f['filing_url']}))")
        except urllib.error.HTTPError as e:
            st.info("Risk flags need the Hobby or Pro plan." if e.code == 403 else f"Risk flags unavailable ({e.code}).")
    except urllib.error.HTTPError as e:
        st.error(f"The API answered {e.code}. Check the ticker and your key.")
