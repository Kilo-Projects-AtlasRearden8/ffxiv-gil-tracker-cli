# FFXIV Gil Tracker CLI

A small, local-first Python CLI for FFXIV players to track gil income, expenses,
and market-board flips. Data lives in a JSON file on your machine, and you can
export everything to CSV. No game assets, no game account required, no network
calls, and nothing leaves your computer.

Credit: Built by Asdale Dynamics, LLC.

## Usage

Record gil income:

```bash
python3 giltrack.py income 50000 --source crafting --note "Sold crafted gear"
```

Record an expense:

```bash
python3 giltrack.py expense 2500 --category teleport --note "Weekly travel"
```

Record a market-board flip:

```bash
python3 giltrack.py flip 1000 1500 --item "Grade 4 Carbonized Matter" --quantity 10
```

Show your balance (income, flip profit, expenses, net gil change):

```bash
python3 giltrack.py balance
```

Export all entries to CSV:

```bash
python3 giltrack.py export --out gil_history.csv
```

## Commands

| Command | Purpose |
|---------|---------|
| `income AMOUNT` | Record gil income (`--source`, `--note`) |
| `expense AMOUNT` | Record gil expense (`--category`, `--note`) |
| `flip BUY SELL` | Record a market-board flip (`--quantity`, `--item`, `--note`) |
| `balance` | Show totals and net gil change |
| `export` | Write all entries to a CSV file |

Amounts accept commas and an optional `g` suffix (e.g. `50,000g`).

## Data

Entries are stored in `giltrack.json` in the folder where you run the CLI.
Delete or move that file to reset your data. Exports write to CSV via
`export --out <file.csv>`.

## Tests

Run the offline test suite for the money math:

```bash
python3 -m pytest
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

This is a fan project. It is not affiliated with or endorsed by Square Enix,
and it contains no game assets.
