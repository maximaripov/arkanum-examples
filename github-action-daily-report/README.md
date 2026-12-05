# Daily report with GitHub Actions

A scheduled GitHub Action that writes a markdown report of the day's largest insider purchases into your own repo. No server. Works on the Free plan.

1. Put `report.py` at the root of a repo and `daily-report.yml` in `.github/workflows/`.
2. Add a repository secret named `ARKANUM_KEY` (Settings > Secrets and variables > Actions).
3. Run it once from the Actions tab (**Run workflow**); after that it runs each weekday.

Local run: `python report.py` writes `reports/YYYY-MM-DD.md`. Tests: `python -m unittest`. GitHub's scheduler can start jobs late; the report always covers the last day.
