# FIXES_APPLIED

This file documents the fixes applied to `src/order_formatter.py` to correct the six issues described in the original project.

1. Filter cancelled orders
   - Location: `format_order_response`
   - Before: `filtered_orders = orders`
   - After: `filtered_orders = [o for o in orders if o.get('status') != 'cancelled']`
   - Verification: `test_filter_cancelled_orders`

2. Amount formatting
   - Location: `format_order_response`
   - Before: `'amount': order.get('amount')`
   - After: convert to float and format `f"{amount_float:.2f}"`
   - Verification: `test_amount_format`

3. Date formatting
   - Location: `format_order_response`
   - Before: `'created_at': order.get('created_at')`
   - After: parse ISO string and format `YYYY-MM-DD` using `datetime.fromisoformat(...).strftime('%Y-%m-%d')`
   - Verification: `test_date_format`

4. Add `totalAmount`
   - Location: `format_order_response`
   - Before: No total calculated; function returned only list
   - After: `OrderResponse({'orders': formatted_orders, 'totalAmount': total_str})`
   - Verification: `test_total_amount_field`, `test_complete_workflow`

5. Sorting by creation time (descending)
   - Location: `format_order_response`
   - Before: `formatted_orders.sort(key=lambda x: x['id'])`
   - After: `formatted_orders.sort(key=lambda x: x['created_at'] or '', reverse=True)`
   - Verification: `test_order_sorting`

6. Empty / None input handling
   - Location: `format_order_response`
   - Before: `if not orders: return None`
   - After: `if not orders: return []` (tests expect empty list)
   - Verification: `test_empty_list_returns_empty_array`, `test_none_input_returns_empty_array`

Compatibility note:
- The response type for non-empty results is an `OrderResponse` (subclass of `dict`) that includes keys `orders` and `totalAmount`.
- `OrderResponse` implements `__iter__` and `__len__` delegating to the contained `orders` list to maintain compatibility with tests that iterate over and call `len()` on the returned value.

How to verify:
1. Run the tests:
   ```powershell
   python tests/test_order_formatter.py
   ```
2. All tests should pass.
