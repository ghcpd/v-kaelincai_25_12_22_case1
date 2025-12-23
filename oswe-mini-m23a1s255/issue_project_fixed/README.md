# Issue Project — Fixed

This repository contains a fixed implementation of the Order API response formatter.
It addresses the six intentional bugs present in the original kata project and
adds documentation and tests.

Quick summary of behavior:
- Filters out `status == 'cancelled'` orders
- Formats `amount` as a two-decimal string (e.g. "99.90")
- Converts `created_at` to `YYYY-MM-DD`
- Sorts orders by creation time (newest first)
- Returns a dict: `{ 'orders': [...], 'totalAmount': '0.00' }`
- Empty or None input -> `{ 'orders': [], 'totalAmount': '0.00' }`

How to run tests (Windows PowerShell):

```powershell
cd C:\BugBash\workSpace1\oswe-mini-m23a1s255\issue_project_fixed
python -m unittest tests.test_order_formatter -v
```

Files of interest:
- `src/order_formatter.py` — fixed implementation
- `tests/test_order_formatter.py` — unit & integration tests
- `data/sample_orders.json` — sample dataset used during development
- `FIXES_APPLIED.md` — detailed list of fixes and verification steps

Design notes:
- No external dependencies (standard library only)
- Clear, small functions with type hints and docstrings
