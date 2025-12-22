# Order API Response Formatter (Fixed)

This repository contains the fixed implementation of the order API response formatter.

Key fixes:
- Filter cancelled orders
- Format amounts as two-decimal strings
- Convert ISO 8601 dates to `YYYY-MM-DD`
- Add `totalAmount` field (sum of filtered orders)
- Sort orders by `created_at` descending (newest first)
- Handle empty / None input by returning an empty list `[]`

Run tests:

```powershell
cd c:\BugBash\workSpace1\oswe-mini-prime-new\issue_project_fixed
python tests/test_order_formatter.py
```
