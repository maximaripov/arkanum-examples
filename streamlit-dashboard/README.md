# Streamlit dashboard

One page: type a ticker, get its company record, recent insider trades (table and chart) and risk flags.

```powershell
pip install -r requirements.txt
$env:ARKANUM_KEY = "..."      # free key: arkanumdata.com/developers
streamlit run app.py
```

Trades and the company record work on the Free plan (last 30 days). Risk flags need Hobby or Pro; on Free the panel says so. Never put your key in the code you deploy; use Streamlit's secrets or an environment variable.
