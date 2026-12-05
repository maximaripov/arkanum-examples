# Form 144 cross-check

Matches planned sales (Form 144, last 7 days) to sales already reported on Form 4, by ticker and person. Python, no dependencies. Needs the **Hobby or Pro** plan.

```powershell
$env:ARKANUM_KEY = "..."
python check.py
```

Output has two lists: notices whose sale is already filed, and notices with no sale filed yet. The second list is not proof that nothing was sold: a Form 4 is due two business days after the trade, and names are matched by words (a nickname will not match). Tests: `python -m unittest`.
