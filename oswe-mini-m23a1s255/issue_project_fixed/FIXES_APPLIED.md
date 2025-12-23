# FIXES_APPLIED

This document summarizes the six fixes applied to `src/order_formatter.py`.

1) Issue: Cancelled orders not filtered
- Location: `format_order_response()`
- Root cause: function used the input list directly
- Fix: applied list comprehension to exclude `status == 'cancelled'`
- Verification: unit test `test_filter_cancelled_orders`

2) Issue: Amount not formatted as two-decimal string
- Root cause: amounts were returned as raw floats
- Fix: convert to float then format with `f"{amt:.2f}"`
- Verification: `test_amount_format`

3) Issue: Date not converted to YYYY-MM-DD
- Root cause: returned ISO-8601 string unchanged
- Fix: parse with `datetime.fromisoformat` (handle trailing 'Z') and `strftime('%Y-%m-%d')`
- Verification: `test_date_format`

4) Issue: Missing `totalAmount` field
- Root cause: main function never calculated or returned total
- Fix: implemented `calculate_total_amount()` usage and return dict with `totalAmount`
- Verification: `test_total_amount_field`, integration test

5) Issue: Wrong order sorting
- Root cause: sorted by `id` ascending
- Fix: sort by parsed `created_at` descending (newest first)
- Verification: `test_order_sorting`

6) Issue: Empty input returned `None`
- Root cause: function returned `None` for falsy inputs
- Fix: return `{'orders': [], 'totalAmount': '0.00'}` for `None` or `[]`
- Verification: `test_empty_list_returns_empty_array`, `test_none_input_returns_empty_array`

Notes
- All fixes are implemented in `src/order_formatter.py` with unit tests in `tests/`.
- Original project files are left unchanged — this is a fixed copy in `issue_project_fixed/`.
