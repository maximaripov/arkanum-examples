# Google Sheets and CSV

Two ways to get recent insider purchases into a spreadsheet. Works on the Free plan.

- **`Code.gs`**: a Google Apps Script. In a sheet, open Extensions > Apps Script, paste the file, add `ARKANUM_KEY` under Project Settings > Script properties, reload, then use the **Arkanum** menu > Pull recent buys. Add a time-driven trigger to refresh it daily.
- **`to_csv.py`**: writes `trades.csv` for Excel or Numbers. Python, no dependencies.

```bash
export ARKANUM_KEY=your_key      # free key: arkanumdata.com/developers
python to_csv.py
```

`DAYS` (default 7) and `MIN_VALUE` (default 100000) shape the pull. Tests: `python -m unittest`.
