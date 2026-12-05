# Streamlit dashboard

One page: type a ticker and see its company record, recent insider trades (table and chart) and risk flags.

```bash
pip install -r requirements.txt
export ARKANUM_KEY=your_key      # free key: arkanumdata.com/developers
streamlit run app.py
```

Trades and the company record work on the Free plan (last 30 days). Risk flags need Hobby or Pro; on Free the panel says so. When you deploy, keep the key in Streamlit's secrets or an environment variable, never in the code.
