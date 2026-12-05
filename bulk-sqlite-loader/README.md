# Bulk files to SQLite

Downloads the yearly bulk CSV files and loads them into one local SQLite table, so you can query years of insider trades with SQL. Python, no dependencies. Needs a Hobby key (2023 on) or Pro key (2006 on).

```bash
export ARKANUM_KEY=your_key
python load.py 2024 2025
sqlite3 insiders.db "select count(*) from trades"
```

Run it once per year you want, soon after listing (download links expire after one hour). Loading the same year twice adds its rows twice; delete `insiders.db` to start over. Columns are stored as text, so use `CAST(value AS REAL)` in queries. Column names come from the files; the `/bulk` reply lists them. The API also offers Parquet files; this example loads CSV only. Tests: `python -m unittest`.
