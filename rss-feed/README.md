# RSS feed of insider purchases

Turns recent open-market buys into an RSS file any feed reader can subscribe to. Node.js 18 or later, no dependencies, works on the Free plan.

```bash
export ARKANUM_KEY=your_key      # free key: arkanumdata.com/developers
node feed.mjs > feed.xml
```

`DAYS` (default 7) and `MIN_VALUE` (default 100000) shape the feed. Host `feed.xml` anywhere (GitHub Pages, S3, a Cloudflare Worker) and rebuild it on a schedule. Tests: `node --test`.
