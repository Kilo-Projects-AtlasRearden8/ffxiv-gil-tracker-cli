Problem: FFXIV players have no simple local tool to track gil income, expenses, and market-board flip profits; they use rough spreadsheets or memory, so they cannot tell whether crafting/gathering is profitable or where gil is leaking.
Who: FFXIV players who craft, gather, or flip items on the market board and want to track gil earnings and spending.
Today: Players copy prices into spreadsheets or notes by hand, which is tedious, error-prone, and never reconciled; they cannot easily see net gil change or flip ROI over time.
Alternatives: (1) Spreadsheets — flexible but manual, no structure, no validation, easy to break formulas; (2) in-game retainer sale history — only shows recent sales, no expense tracking, no profit math, no export.
Why this wins: A tiny Python CLI with local JSON storage records income/expenses/flips, computes net gil and flip ROI automatically, exports CSV, and works offline with no game assets or accounts.
VERDICT: BUILD
