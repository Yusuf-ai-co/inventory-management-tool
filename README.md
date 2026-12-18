# Inventory Management Tool

A beginner-friendly Python utility that reads `inventory_data.csv` and lists products whose stock is below their reorder threshold.

## Requirements
- Python 3.8 or newer
- No third-party packages required

## Run
Open a terminal in this folder and run:

```bash
python inventory_checker.py
```

On some Windows installations, use `py inventory_checker.py`.

## Data handling
- `Out of Stock` is treated as a stock level of zero.
- Decimal reorder thresholds are supported.
- Rows with missing or invalid stock/threshold values are skipped with a message.
- `unit_price` is not used by this task.

## Git workflow required by the assignment
1. Create a public GitHub repository named `inventory-management-tool`.
2. Clone it locally, copy these project files into the cloned folder, and commit the CSV on `main` with message `initial data import`.
3. Create and switch to `feature-inventory-logic`.
4. Add `inventory_checker.py` and commit it with message `add inventory reorder logic`.
5. Push the feature branch, open a pull request into `main`, and merge it.
6. Keep the feature branch; do not delete it.

## GitHub Copilot evidence
The assignment asks you to use GitHub Copilot as your pair programmer. Open Copilot Chat in VS Code, ask it to review or explain `inventory_checker.py`, and make sure you can describe the code yourself. Do not claim Copilot generated the code unless you actually used it.
