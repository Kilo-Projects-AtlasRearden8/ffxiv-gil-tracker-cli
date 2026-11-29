"""Money math for the FFXIV gil tracker.

Gil is a whole-number currency, so all amounts are integers. These helpers
keep the arithmetic in one place so the CLI and any importers share one
source of truth for addition, subtraction, flip profit, and ROI.
"""


def add(amounts):
    """Return the sum of a list of integer gil amounts."""
    total = 0
    for amount in amounts:
        total += int(amount)
    return total


def subtract(amounts):
    """Subtract every amount after the first from the first amount."""
    amounts = [int(amount) for amount in amounts]
    if not amounts:
        return 0
    result = amounts[0]
    for amount in amounts[1:]:
        result -= amount
    return result


def net_gil(income, expenses):
    """Return income minus expenses."""
    return int(income) - int(expenses)


def flip_profit(buy_price, sell_price, quantity=1):
    """Return profit per flip (sell - buy) times quantity."""
    return (int(sell_price) - int(buy_price)) * int(quantity)


def flip_roi(buy_price, sell_price, quantity=1):
    """Return return on investment percent for a flip, rounded to 2 decimals.

    Returns None when buy_price is zero to avoid division by zero.
    """
    buy = int(buy_price)
    sell = int(sell_price)
    qty = int(quantity)
    if buy == 0:
        return None
    profit = (sell - buy) * qty
    return round((profit / (buy * qty)) * 100, 2)


def format_gil(amount):
    """Format an integer gil amount with commas and a 'g' suffix."""
    return f"{int(amount):,}g"


def parse_gil(text):
    """Parse a gil amount string, accepting commas and an optional 'g' suffix."""
    cleaned = str(text).replace(",", "").replace("g", "").replace("G", "").strip()
    if cleaned == "":
        raise ValueError("empty gil amount")
    return int(cleaned)
