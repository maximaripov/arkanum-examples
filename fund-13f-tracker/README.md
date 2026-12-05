# Fund 13F tracker

Prints what a tracked fund bought, added to, reduced and sold out of since the quarter before, from its latest 13F. Node 18 or newer, no dependencies. Needs the **Hobby or Pro** plan.

```powershell
$env:ARKANUM_KEY = "..."
node tracker.mjs                 # list tracked funds
node tracker.mjs "berkshire"     # first fund whose name or manager contains the text
```

13F filings arrive up to 45 days after a quarter ends, so the data is old by design. Tests: `node --test`.
