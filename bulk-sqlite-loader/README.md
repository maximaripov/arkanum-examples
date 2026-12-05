# Bulk files to SQLite

Downloads the yearly bulk CSV files and loads them into one local SQLite table, so you can query years of insider trades with SQL. Python, no dependencies. Needs **Hobby (2023 on) or Pro (2006 on)**.

```powershell
$env:ARKANUM_KEY = "..."
python load.py 2024 2025
sqlite3 insiders.db "select count(*) from trades"
```

Run it once per year you want, soon after (download links expire after one hour). Running the same year twice adds the rows twice; delete `insiders.db` to start over. Columns are text; use `CAST(value AS REAL)` in queries. Column names come from the files (the `/bulk` reply lists them). Tests: `python -m unittest`. Parquet files are also offered by the API; this example loads CSV only, and the live download was not run here.
