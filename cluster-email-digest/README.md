# Cluster-buy email digest

One email listing stocks where several officers or directors bought in the same window. Python, no dependencies. Needs a Hobby or Pro key (`/clusters`).

```bash
export ARKANUM_KEY=your_key
export SMTP_HOST=smtp.example.com      # any SMTP server that allows STARTTLS on port 587
export SMTP_USER=you@example.com
export SMTP_PASS=your_password         # for Gmail, an app password
export MAIL_TO=you@example.com
python digest.py --print               # preview
python digest.py                       # send
```

`DAYS` (default 7, max 30) and `MIN_INSIDERS` (default 2) shape the digest. Run it daily or weekly from cron, Task Scheduler or GitHub Actions. Tests: `python -m unittest`.
