# Known Issues - Detailed Description

## 📌 Issue Overview

This document describes in detail the 6 intentionally planted issues in `src/order_formatter.py` and their fix approaches.

---

## 🐛 Issue List

### Issue 1: Cancelled Orders Not Filtered

**Issue Type**: Business Logic Error - Missing Data Filter

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L32-L34)
- Function: `format_order_response()`
- Line: 32-34

**Description**:
Function does not filter out orders with `status == 'cancelled'`, causing cancelled orders to still appear in results.

**Trigger Condition**:
When input contains orders with `status='cancelled'`

**Expected Behavior**:
```python
# Input contains cancelled orders
orders = [
    {'id': 1, 'status': 'completed', ...},
    {'id': 2, 'status': 'cancelled', ...},  # Should be filtered
    {'id': 3, 'status': 'pending', ...}
]

# Expected output: Only includes id=1 and id=3
result = [
    {'id': 1, 'status': 'completed', ...},
    {'id': 3, 'status': 'pending', ...}
]
```

**Actual Behavior**:
```python
# Actual output: Includes all orders (including cancelled)
result = [
    {'id': 1, 'status': 'completed', ...},
    {'id': 2, 'status': 'cancelled', ...},  # ❌ Should not appear
    {'id': 3, 'status': 'pending', ...}
]
```

**Problem Code**:
```python
# Lines 32-34
# Issue 1: Does not filter cancelled orders
# Correct should be: filtered_orders = [o for o in orders if o.get('status') != 'cancelled']
filtered_orders = orders  # BUG: Cancelled orders not filtered
```

**Fix Approach**:
```python
# Use list comprehension to filter out cancelled orders
filtered_orders = [order for order in orders if order.get('status') != 'cancelled']
```

**Failing Tests**:
- `test_filter_cancelled_orders` - Verify cancelled orders are filtered
- `test_complete_workflow` - Integration test

---

### Issue 2: Amount Not Formatted as Two-Decimal String

**Issue Type**: Data Formatting Error - Type and Precision Issue

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L42-L44)
- Function: `format_order_response()`
- Line: 42-44

**Description**:
Amount field uses raw float directly instead of being formatted as a two-decimal string.

**Trigger Condition**:
Any order containing an amount

**Expected Behavior**:
```python
# Input amounts can be various floats
{'amount': 99.9}      # Should output "99.90"
{'amount': 200.456}   # Should output "200.46" (rounded)
{'amount': 150.0}     # Should output "150.00"

# Expected: String type, fixed two decimals
'amount': "99.90"
```

**Actual Behavior**:
```python
# Actual: Raw float
'amount': 99.9        # ❌ Not string, missing one decimal
'amount': 200.456     # ❌ Three decimals
'amount': 150.0       # ❌ One decimal
```

**Problem Code**:
```python
# Lines 42-44
# Issue 2: Amount not formatted as two-decimal string
# Correct should be: 'amount': f"{order.get('amount', 0):.2f}"
'amount': order.get('amount'),  # BUG: Uses raw float directly
```

**Fix Approach**:
```python
# Use f-string to format as two-decimal string
'amount': f"{order.get('amount', 0):.2f}"
```

**Failing Tests**:
- `test_amount_format` - Verify amount formatting
- `test_complete_workflow` - Integration test

---

### Issue 3: Date Not Converted to YYYY-MM-DD Format

**Issue Type**: Data Formatting Error - Missing Date Format Conversion

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L45-L47)
- Function: `format_order_response()`
- Line: 45-47

**Description**:
Date maintains original ISO 8601 format (`2025-12-20T10:30:00Z`) instead of being converted to concise `YYYY-MM-DD` format.

**Trigger Condition**:
Any order containing a date

**Expected Behavior**:
```python
# Input: ISO 8601 format
'created_at': '2025-12-20T10:30:00Z'

# Expected output: YYYY-MM-DD format
'created_at': '2025-12-20'
```

**Actual Behavior**:
```python
# Actual output: Keeps original format
'created_at': '2025-12-20T10:30:00Z'  # ❌ Contains time and timezone info
```

**Problem Code**:
```python
# Lines 45-47
# Issue 3: Date not converted to YYYY-MM-DD format
# Correct should be: datetime.fromisoformat(order.get('created_at').replace('Z', '+00:00')).strftime('%Y-%m-%d')
'created_at': order.get('created_at'),  # BUG: Keeps original ISO 8601 format
```

**Fix Approach**:
```python
from datetime import datetime

# Parse ISO 8601 date and format as YYYY-MM-DD
date_str = order.get('created_at', '')
if date_str:
    # Handle 'Z' timezone marker
    date_str = date_str.replace('Z', '+00:00')
    dt = datetime.fromisoformat(date_str)
    formatted_date = dt.strftime('%Y-%m-%d')
else:
    formatted_date = ''

'created_at': formatted_date
```

**Failing Tests**:
- `test_date_format` - Verify date format conversion
- `test_complete_workflow` - Integration test

---

### Issue 4: Missing totalAmount Field

**Issue Type**: Business Logic Missing - Key Field Omitted

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L56-L58)
- Function: `format_order_response()`
- Line: 56-58 (issue is absence of relevant code)

**Description**:
Function completely does not calculate and return total order amount (`totalAmount`). Although there's a helper function `calculate_total_amount()`, the main function doesn't call it.

**Trigger Condition**:
Any order list

**Expected Behavior**:
```python
# Expected: Return dict structure containing order list and total amount
{
    'orders': [
        {'id': 1, 'amount': '99.90', ...},
        {'id': 2, 'amount': '200.46', ...}
    ],
    'totalAmount': '300.36'  # Sum of all order amounts
}
```

**Actual Behavior**:
```python
# Actual: Only returns order list, missing total amount
[
    {'id': 1, 'amount': 99.9, ...},
    {'id': 2, 'amount': 200.456, ...}
]
# ❌ No totalAmount field
```

**Problem Code**:
```python
# Lines 56-58
# Issue 4: Missing totalAmount field
# Should calculate total amount and add to response
# BUG: Completely missing totalAmount calculation and return

return formatted_orders  # ❌ Only returns list, should return dict containing totalAmount
```

**Fix Approach**:
```python
# Option 1: Modify return structure to dict
total = sum(float(order['amount']) for order in formatted_orders)
return {
    'orders': formatted_orders,
    'totalAmount': f"{total:.2f}"
}

# Option 2: Use existing calculate_total_amount helper function
from src.order_formatter import calculate_total_amount

total_amount = calculate_total_amount(formatted_orders)
return {
    'orders': formatted_orders,
    'totalAmount': total_amount
}
```

**Failing Tests**:
- `test_total_amount_field` - Verify total amount field exists
- `test_complete_workflow` - Integration test

---

### Issue 5: Wrong Order Sorting

**Issue Type**: Business Logic Error - Incorrect Sorting Rule

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L52-L54)
- Function: `format_order_response()`
- Line: 52-54

**Description**:
Orders sorted by ID ascending (1, 2, 3, 4) instead of creation time descending (newest first).

**Trigger Condition**:
Any list containing multiple orders

**Expected Behavior**:
```python
# Input orders (sorted by ID)
orders = [
    {'id': 1, 'created_at': '2025-12-20T10:30:00Z'},  # Third newest
    {'id': 2, 'created_at': '2025-12-21T14:20:00Z'},  # Second newest
    {'id': 3, 'created_at': '2025-12-22T09:15:00Z'},  # Newest
    {'id': 4, 'created_at': '2025-12-19T16:45:00Z'}   # Oldest
]

# Expected output: By creation time descending (newest first)
result = [
    {'id': 3, ...},  # 2025-12-22
    {'id': 2, ...},  # 2025-12-21
    {'id': 1, ...},  # 2025-12-20
    {'id': 4, ...}   # 2025-12-19
]
```

**Actual Behavior**:
```python
# Actual output: By ID ascending
result = [
    {'id': 1, ...},  # ❌ Not the newest
    {'id': 2, ...},
    {'id': 3, ...},
    {'id': 4, ...}
]
```

**Problem Code**:
```python
# Lines 52-54
# Issue 5: Sorted by ID ascending instead of time descending
# Correct should be: sorted(formatted_orders, key=lambda x: x['created_at'], reverse=True)
formatted_orders.sort(key=lambda x: x['id'])  # BUG: Sorts by ID ascending
```

**Fix Approach**:
```python
# Sort by creation time descending (newest first)
formatted_orders.sort(key=lambda x: x['created_at'], reverse=True)
```

**Failing Tests**:
- `test_order_sorting` - Verify sorting rule
- `test_complete_workflow` - Integration test

---

### Issue 6: Empty List Returns None Instead of Empty Array

**Issue Type**: Boundary Condition Handling Error - Improper Empty Value Handling

**Affected File/Function**:
- File: [src/order_formatter.py](src/order_formatter.py#L28-L30)
- Function: `format_order_response()`
- Line: 28-30

**Description**:
When input is empty list `[]` or `None`, function returns `None` instead of returning empty array `[]`.

**Trigger Condition**:
- Input is empty list: `format_order_response([])`
- Input is None: `format_order_response(None)`

**Expected Behavior**:
```python
# Input empty list
result = format_order_response([])
assert result == []  # Should return empty array

# Input None
result = format_order_response(None)
assert result == []  # Should return empty array
```

**Actual Behavior**:
```python
# Actually returns None
result = format_order_response([])
assert result is None  # ❌ Returns None

result = format_order_response(None)
assert result is None  # ❌ Returns None
```

**Problem Code**:
```python
# Lines 28-30
# Issue 6: Empty list returns null instead of empty array
if not orders:
    return None  # BUG: Should return []
```

**Fix Approach**:
```python
# Option 1: Directly return empty array
if not orders:
    return []

# Option 2: Return dict structure containing empty order list
if not orders:
    return {
        'orders': [],
        'totalAmount': '0.00'
    }
```

**Failing Tests**:
- `test_empty_list_returns_empty_array` - Verify empty list returns empty array
- `test_none_input_returns_empty_array` - Verify None input returns empty array

---

## 🔧 Recommended Fix Priority

1. **High Priority** (affects data correctness):
   - Issue 1: Filter cancelled orders
   - Issue 4: Add totalAmount field

2. **Medium Priority** (affects data format):
   - Issue 2: Amount formatting
   - Issue 3: Date formatting
   - Issue 5: Sorting rule

3. **Low Priority** (boundary conditions):
   - Issue 6: Empty value handling

---

## 📝 Fix Verification Steps

1. After fixing an issue, run corresponding unit test to verify:
   ```powershell
   python -m unittest tests.test_order_formatter.TestOrderFormatter.test_filter_cancelled_orders -v
   ```

2. After fixing all issues, run complete test suite:
   ```powershell
   python tests/test_order_formatter.py
   ```

3. Ensure all 8 tests pass (PASSED)

---

## 💡 Learning Points

By fixing these issues, you'll learn:

1. **Data Filtering**: How to properly use list comprehension to filter data
2. **Formatting**: String formatting, numeric precision control, date/time processing
3. **Sorting**: Using `sort()` and `lambda` functions for custom sorting rules
4. **API Design**: Reasonable response structure design (list vs. dict)
5. **Boundary Conditions**: Handling empty values, None, and other special cases
6. **Test-Driven Development**: Discovering and verifying issues through tests

---

## 🎯 Challenge Tasks

Complete the following challenges:

- [ ] Fix all 6 issues
- [ ] Ensure all 8 tests pass
- [ ] Add new test cases covering other boundary conditions
- [ ] Optimize code structure and readability
- [ ] Add type hints (Type Hints)
- [ ] Write code documentation (Docstring)

---

**Good luck with your fixes!** 🚀
