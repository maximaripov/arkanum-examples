# Google Sheets and CSV

Two ways to get recent insider purchases into a spreadsheet. Free plan.

- **`Code.gs`**: a Google Apps Script. In a sheet, open Extensions > Apps Script, paste it, add `ARKANUM_KEY` under Project Settings > Script properties, reload, then use the new **Arkanum** menu > Pull recent buys. Add a time-driven trigger to refresh it daily.
- **`to_csv.py`**: writes `trades.csv` for Excel or Numbers. Python, no dependencies.

```powershell
$env:ARKANUM_KEY = "..."      # free key: arkanumdata.com/developers
python to_csv.py
```

`DAYS` (default 7) and `MIN_VALUE` (default 100000) shape the pull. Tests: `python -m unittest`. The Apps Script was not run against a live sheet here; test it once before relying on it.
