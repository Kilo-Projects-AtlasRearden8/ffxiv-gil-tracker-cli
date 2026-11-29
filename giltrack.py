"""FFXIV gil tracker CLI.

Tracks gil income, expenses, and market-board flips in a local JSON file
and exports to CSV. No game assets, no accounts, fully offline.
"""

import argparse
import csv
import json
import os
import sys
from datetime import datetime, timezone

from giltrack_math import (
    add,
    flip_profit,
    flip_roi,
    format_gil,
    net_gil,
    parse_gil,
    subtract,
)

DATA_FILE = "giltrack.json"


def now_iso():
    return datetime.now(timezone.utc).isoformat()


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"entries": []}
    with open(DATA_FILE, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if "entries" not in data or not isinstance(data["entries"], list):
        data["entries"] = []
    return data


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as handle:
        json.dump(data, handle, indent=2)


def next_id(data):
    existing = [entry.get("id", 0) for entry in data["entries"]]
    return max(existing, default=0) + 1


def cmd_income(args, data):
    amount = parse_gil(args.amount)
    entry = {
        "id": next_id(data),
        "type": "income",
        "amount": amount,
        "source": args.source or "",
        "note": args.note or "",
        "timestamp": now_iso(),
    }
    data["entries"].append(entry)
    save_data(data)
    print(f"Recorded income {format_gil(amount)} (id {entry['id']}).")


def cmd_expense(args, data):
    amount = parse_gil(args.amount)
    entry = {
        "id": next_id(data),
        "type": "expense",
        "amount": amount,
        "category": args.category or "",
        "note": args.note or "",
        "timestamp": now_iso(),
    }
    data["entries"].append(entry)
    save_data(data)
    print(f"Recorded expense {format_gil(amount)} (id {entry['id']}).")


def cmd_flip(args, data):
    buy = parse_gil(args.buy)
    sell = parse_gil(args.sell)
    quantity = max(1, int(args.quantity))
    profit = flip_profit(buy, sell, quantity)
    roi = flip_roi(buy, sell, quantity)
    entry = {
        "id": next_id(data),
        "type": "flip",
        "buy_price": buy,
        "sell_price": sell,
        "quantity": quantity,
        "profit": profit,
        "roi": roi,
        "item": args.item or "",
        "note": args.note or "",
        "timestamp": now_iso(),
    }
    data["entries"].append(entry)
    save_data(data)
    roi_text = f"{roi}% ROI" if roi is not None else "N/A ROI"
    print(
        f"Recorded flip {format_gil(buy)} -> {format_gil(sell)} "
        f"x{quantity}: {format_gil(profit)} profit, {roi_text} (id {entry['id']})."
    )


def cmd_balance(args, data):
    entries = data["entries"]
    income = add([e["amount"] for e in entries if e["type"] == "income"])
    expenses = add([e["amount"] for e in entries if e["type"] == "expense"])
    flips = [e for e in entries if e["type"] == "flip"]
    flip_profit_total = add([e["profit"] for e in flips])
    net = net_gil(income + flip_profit_total, expenses)

    print("Gil tracker balance")
    print(f"  Total income:   {format_gil(income)}")
    print(f"  Flip profit:    {format_gil(flip_profit_total)}")
    print(f"  Total expenses: {format_gil(expenses)}")
    print(f"  Net gil change: {format_gil(net)}")
    print(f"  Entries tracked: {len(entries)}")


def cmd_export(args, data):
    out_path = args.out or "giltrack_export.csv"
    entries = data["entries"]
    with open(out_path, "w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            ["id", "type", "timestamp", "amount", "profit", "roi", "item", "source", "category", "note"]
        )
        for entry in entries:
            writer.writerow(
                [
                    entry.get("id", ""),
                    entry.get("type", ""),
                    entry.get("timestamp", ""),
                    entry.get("amount", ""),
                    entry.get("profit", ""),
                    entry.get("roi", ""),
                    entry.get("item", ""),
                    entry.get("source", ""),
                    entry.get("category", ""),
                    entry.get("note", ""),
                ]
            )
    print(f"Exported {len(entries)} entries to {out_path}.")


def build_parser():
    parser = argparse.ArgumentParser(
        description="Track FFXIV gil income, expenses, and market-board flips locally."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    p_income = subparsers.add_parser("income", help="Record gil income.")
    p_income.add_argument("amount", help="Gil amount (e.g. 50000 or 50,000g).")
    p_income.add_argument("--source", help="Source of income (e.g. crafting, gathering).")
    p_income.add_argument("--note", help="Free-form note.")
    p_income.set_defaults(func=cmd_income)

    p_expense = subparsers.add_parser("expense", help="Record gil expense.")
    p_expense.add_argument("amount", help="Gil amount.")
    p_expense.add_argument("--category", help="Expense category (e.g. gear, teleport).")
    p_expense.add_argument("--note", help="Free-form note.")
    p_expense.set_defaults(func=cmd_expense)

    p_flip = subparsers.add_parser("flip", help="Record a market-board flip.")
    p_flip.add_argument("buy", help="Buy price per unit.")
    p_flip.add_argument("sell", help="Sell price per unit.")
    p_flip.add_argument("--quantity", type=int, default=1, help="Units flipped (default 1).")
    p_flip.add_argument("--item", help="Item name.")
    p_flip.add_argument("--note", help="Free-form note.")
    p_flip.set_defaults(func=cmd_flip)

    subparsers.add_parser("balance", help="Show income, expenses, flip profit, and net.").set_defaults(func=cmd_balance)

    p_export = subparsers.add_parser("export", help="Export entries to CSV.")
    p_export.add_argument("--out", help="Output CSV path (default giltrack_export.csv).")
    p_export.set_defaults(func=cmd_export)

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    data = load_data()
    args.func(args, data)


if __name__ == "__main__":
    main()
