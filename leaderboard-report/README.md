# Leaderboard report

A markdown report with two tables: insiders ranked by their buying record (`/leaderboard`) and insiders adding to a stake purchase after purchase (`/accumulation`). Python, no dependencies. Needs the **Hobby or Pro** plan.

```powershell
$env:ARKANUM_KEY = "..."
python report.py > leaderboard.md
```

Both lists are rebuilt monthly and are track records, not forecasts. The report prints the API's own method text under each table so readers see how the score is built. Tests: `python -m unittest`.
