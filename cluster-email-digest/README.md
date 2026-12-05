# Cluster-buy email digest

One email listing stocks where several officers or directors bought in the same window. Python, no dependencies. Needs the **Hobby or Pro** plan (`/clusters`).

```powershell
$env:ARKANUM_KEY = "..."
$env:SMTP_HOST = "smtp.gmail.com"      # any SMTP server that allows STARTTLS on port 587
$env:SMTP_USER = "you@example.com"
$env:SMTP_PASS = "..."                 # for Gmail, an app password
$env:MAIL_TO   = "you@example.com"
python digest.py --print               # preview
python digest.py                       # send
```

`DAYS` (default 7, max 30) and `MIN_INSIDERS` (default 2) shape the digest. Run it daily or weekly from cron, Task Scheduler or GitHub Actions. Tests: `python -m unittest`.
