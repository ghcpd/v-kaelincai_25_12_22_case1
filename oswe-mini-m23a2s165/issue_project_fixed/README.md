Issue Project (Fixed)

This repository contains the fixed implementation for the Order API Response Formatter kata.

What was fixed
- Filter out cancelled orders
- Format amounts as two-decimal strings
- Convert ISO dates to YYYY-MM-DD
- Calculate and return totalAmount
- Sort orders by created_at descending (newest first)
- Handle empty/None input gracefully

Structure
- src/order_formatter.py  -> fixed implementation
- tests/test_order_formatter.py  -> copied tests (should pass)
- data/sample_orders.json -> sample data

Run tests
python -m unittest tests/test_order_formatter.py
