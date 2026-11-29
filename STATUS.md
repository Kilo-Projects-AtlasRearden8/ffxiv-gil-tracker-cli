# STATUS

## What was built

A local-first Python CLI for FFXIV players to track gil income, expenses, and
market-board flips.

Files:
- `giltrack_math.py` — money math: add, subtract, net gil, flip profit, flip ROI, gil formatting/parsing
- `giltrack.py` — CLI with `income`, `expense`, `flip`, `balance`, `export` commands; stores entries in `giltrack.json`; exports CSV
- `test_giltrack_math.py` — pytest suite covering all money math functions (7 tests)
- `README.md` — usage with copy-paste commands, command reference, credits, license
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — quality-gate step 0 verdict: BUILD
- `.gitignore` — ignores runtime artifacts (`giltrack.json`, exports, caches)

Credit: Asdale Dynamics, LLC. Fan project; no game assets, no network, no secrets.

## How to run

```bash
python3 giltrack.py income 50000 --source crafting --note "Sold crafted gear"
python3 giltrack.py expense 2500 --category teleport --note "Weekly travel"
python3 giltrack.py flip 1000 1500 --item "Grade 4 Carbonized Matter" --quantity 10
python3 giltrack.py balance
python3 giltrack.py export --out gil_history.csv
```

## Verification results

- `python3 -m pytest`: 7 passed
- CLI smoke test: income, expense, flip, balance, and export all ran successfully and produced correct totals (50,000g income, 2,500g expense, 5,000g flip profit, 52,500g net)
- Runtime test artifacts (`giltrack.json`, `gil_history.csv`) were removed and are git-ignored

## Known gaps

- Data is stored in the current working directory (`giltrack.json`); no configurable data path
- No entry editing or deletion commands
- ROI stored as a float rounded to 2 decimals
