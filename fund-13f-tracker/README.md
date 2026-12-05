# Fund 13F tracker

Prints what a tracked fund bought, added to, reduced and sold out of since the previous quarter, from its latest 13F. Node.js 18 or later, no dependencies. Needs a Hobby or Pro key.

```bash
export ARKANUM_KEY=your_key
node tracker.mjs                 # list tracked funds
node tracker.mjs berkshire       # first fund whose name or manager contains the text
```

13F filings arrive up to 45 days after a quarter ends, so the data lags by design. Tests: `node --test`.
