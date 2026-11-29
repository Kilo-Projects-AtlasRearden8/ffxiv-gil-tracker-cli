# FFXIV Gil Tracker CLI

A small, local-first Python command-line tool for FFXIV players who want to keep
track of their gil income, expenses, and market-board flip profits in one place.

If you craft, gather, or flip items on the market board, this CLI helps you
answer questions like "Am I actually making gil?" and "Where is my gil going?"
without leaving your computer or handing your data to anyone.

Built as a fan project by Asdale Dynamics, LLC.

## Who this is for

FFXIV players who want a simple, private way to track gil:

- Crafters who want to know if a recipe is profitable after material costs
- Gatherers tracking sales versus teleport and repair expenses
- Market-board flippers tracking buy price, sell price, quantity, and ROI

No Square Enix account, no game assets, no network connection, and nothing ever
leaves your machine. Your data stays in a JSON file on your computer.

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

| Command | What it does | Useful options |
|---------|--------------|----------------|
| `income AMOUNT` | Record gil coming in | `--source`, `--note` |
| `expense AMOUNT` | Record gil going out | `--category`, `--note` |
| `flip BUY SELL` | Record a market-board flip | `--quantity`, `--item`, `--note` |
| `balance` | Show totals and net gil change | — |
| `export` | Write all entries to a CSV file | `--out` |

Amounts accept commas and an optional `g` suffix, so `50000`, `50,000`, and
`50,000g` all work the same way.

## Data and storage

Entries are saved to `giltrack.json` in the folder where you run the CLI.
Delete or move that file to reset your data. Use `export` to back up your
records as CSV at any time. Nothing is uploaded, synced, or shared.

## Tests

The money math is covered by an offline test suite:

```bash
python3 -m pytest
```

7 tests pass, covering addition, subtraction, net gil, flip profit, flip ROI,
gil formatting, and gil parsing.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

This is a fan project. It is not affiliated with or endorsed by Square Enix,
and it contains no game assets.
