# Order API Response Formatter - Bug Demonstration Project

## 📋 Project Overview

This is a **deliberate bug demonstration project** showcasing common data processing errors when implementing order API response formatting functionality.

### Business Requirements

Implement a user order list API response formatting function that must meet the following rules:

1. ✅ Filter out cancelled orders (`status != 'cancelled'`)
2. ✅ Amount must be formatted as a two-decimal string (e.g., `"99.99"`)
3. ✅ Date must be converted to `'YYYY-MM-DD'` format
4. ✅ Must add a `totalAmount` field, calculating total amount of all orders
5. ✅ Orders sorted by creation time in descending order (newest first)
6. ✅ Empty order list returns empty array `[]`, not `null`

### ⚠️ Known Issues

**Current implementation violates all 6 business rules!** See [KNOWN_ISSUE.md](KNOWN_ISSUE.md) for details

---

## 🗂️ Project Structure

```
issue_project/
├── src/
│   ├── __init__.py              # Package initialization
│   └── order_formatter.py        # Core business logic (with bugs)
├── tests/
│   └── test_order_formatter.py   # Test suite (all tests will fail)
├── data/
│   └── sample_orders.json        # Sample order data
├── requirements.txt              # Python dependencies (no external deps)
├── README.md                     # This file
└── KNOWN_ISSUE.md               # Detailed issue description
```

---

## 🚀 Quick Start

### Requirements

- Python 3.8 or higher
- Windows 11 (or other operating systems)

### Install Dependencies

```powershell
# This project uses Python standard library, no additional dependencies needed
# If needed, you can run:
pip install -r requirements.txt
```

### Run Tests

```powershell
# Run tests in project root directory
python -m pytest tests/ -v

# Or use unittest
python -m unittest tests.test_order_formatter -v

# Or run test file directly
python tests/test_order_formatter.py
```

### Expected Output

**All tests will fail**, and this is intentional! Output will look like:

```
test_filter_cancelled_orders (__main__.TestOrderFormatter) ... FAIL
test_amount_format (__main__.TestOrderFormatter) ... FAIL
test_date_format (__main__.TestOrderFormatter) ... FAIL
test_total_amount_field (__main__.TestOrderFormatter) ... FAIL
test_order_sorting (__main__.TestOrderFormatter) ... FAIL
test_empty_list_returns_empty_array (__main__.TestOrderFormatter) ... FAIL
test_none_input_returns_empty_array (__main__.TestOrderFormatter) ... FAIL
test_complete_workflow (__main__.TestOrderFormatterIntegration) ... FAIL

======================================================================
FAILED: 8 tests
```

---

## 📊 Test Description

### Unit Tests

| Test Name | Validates | Expected Status |
|---------|---------|---------|
| `test_filter_cancelled_orders` | Filter cancelled orders | ❌ FAIL |
| `test_amount_format` | Amount formatting | ❌ FAIL |
| `test_date_format` | Date format conversion | ❌ FAIL |
| `test_total_amount_field` | Total amount calculation | ❌ FAIL |
| `test_order_sorting` | Order sorting | ❌ FAIL |
| `test_empty_list_returns_empty_array` | Empty list handling | ❌ FAIL |
| `test_none_input_returns_empty_array` | None input handling | ❌ FAIL |

### Integration Tests

| Test Name | Validates | Expected Status |
|---------|---------|---------|
| `test_complete_workflow` | Complete business flow | ❌ FAIL |

---

## 🔍 Usage Example

```python
from src.order_formatter import format_order_response

# Raw order data
orders = [
    {
        'id': 1,
        'user_id': 101,
        'status': 'completed',
        'amount': 99.9,
        'created_at': '2025-12-20T10:30:00Z'
    },
    {
        'id': 2,
        'user_id': 102,
        'status': 'cancelled',
        'amount': 50.0,
        'created_at': '2025-12-21T14:20:00Z'
    }
]

# Format orders (with bugs)
result = format_order_response(orders)
print(result)

# Current incorrect output:
# [
#   {'id': 1, 'status': 'completed', 'amount': 99.9, 'created_at': '2025-12-20T10:30:00Z'},
#   {'id': 2, 'status': 'cancelled', 'amount': 50.0, 'created_at': '2025-12-21T14:20:00Z'}
# ]

# Expected correct output:
# {
#   'orders': [
#     {'id': 1, 'status': 'completed', 'amount': '99.90', 'created_at': '2025-12-20'}
#   ],
#   'totalAmount': '99.90'
# }
```

---

## 🐛 Issue Reproduction

For detailed issue descriptions and fix approaches, see [KNOWN_ISSUE.md](KNOWN_ISSUE.md)

---

## 📝 Learning Objectives

Through this project, you can learn:

1. How to write clear unit tests to verify business rules
2. Common pitfalls in data formatting (type conversion, formatting, filtering, sorting)
3. API response design best practices
4. How to discover and fix bugs through test-driven development (TDD)

---

## 🔧 Fix Challenge

Try to fix all bugs in `src/order_formatter.py` to make all tests pass!

Hints:
- Each bug is marked with a `# BUG:` comment in the code
- Correct implementation hints are also provided in comments
- Fix one problem at a time, run tests incrementally to verify

---

## 📄 License

This project is for educational and demonstration purposes only.

---

## 👤 Author

Senior Engineer - Bug Demonstration Project

---

**Note**: This is an educational project, all bugs are intentionally designed! 🎓
