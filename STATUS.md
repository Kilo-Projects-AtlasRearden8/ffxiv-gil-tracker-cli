# STATUS

## What was built

A local-first Python CLI for FFXIV players to track gil income, expenses, and
market-board flips. Data lives in a local JSON file and can be exported to CSV.
No game assets, no accounts, no network, no secrets.

Files:
- `giltrack_math.py` — money math: add, subtract, net gil, flip profit, flip ROI,
  gil formatting/parsing (integers only, since gil is whole-number currency)
- `giltrack.py` — CLI with `income`, `expense`, `flip`, `balance`, `export`
  commands; stores entries in `giltrack.json`; exports CSV
- `test_giltrack_math.py` — pytest suite covering all money math functions
- `README.md` — usage with copy-paste commands, command reference, credits,
  license, fan-project disclaimer
- `LICENSE` — MIT, Copyright (c) 2026 Asdale Dynamics, LLC
- `idea.md` — quality-gate step 0 verdict: BUILD
- `.gitignore` — ignores runtime artifacts (`giltrack.json`, exports, caches)
- `STATUS.md` — this file

Credit: Asdale Dynamics, LLC. Fan project; not affiliated with Square Enix.

## How to run

```bash
python3 giltrack.py income 50000 --source crafting --note "Sold crafted gear"
python3 giltrack.py expense 2500 --category teleport --note "Weekly travel"
python3 giltrack.py flip 1000 1500 --item "Grade 4 Carbonized Matter" --quantity 10
python3 giltrack.py balance
python3 giltrack.py export --out gil_history.csv
```

Run tests:

```bash
python3 -m pytest
```

## Verification results

- `python3 -m pytest`: 7 passed
- CLI smoke test: income, expense, flip, balance, and export all ran successfully
  and produced correct totals (50,000g income, 2,500g expense, 5,000g flip
  profit, 52,500g net)
- No stubs, TODOs, or placeholder content in any file
- Runtime test artifacts (`giltrack.json`, `gil_history.csv`) removed and
  git-ignored
- No .github/workflows, no remote repos, no push

## Known gaps

- Data path is the current working directory (`giltrack.json`); no configurable
  data directory
- No entry editing or deletion commands
- ROI stored as a float rounded to 2 decimals; buy price of zero yields `None`
  ROI (handled gracefully in balance and export)
