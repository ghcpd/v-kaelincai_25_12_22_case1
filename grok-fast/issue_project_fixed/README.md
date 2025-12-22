# Order API Response Formatter - Fixed Version

This project provides a fixed implementation of the order API response formatter that addresses all known issues from the original buggy version.

## Overview

The order formatter processes raw order data and returns a properly formatted response that meets all business requirements:

- Filters cancelled orders
- Formats amounts as two-decimal strings
- Converts dates to YYYY-MM-DD format
- Calculates and includes total amount
- Sorts orders by creation time (newest first)
- Handles empty/null inputs gracefully

## Project Structure

```
issue_project_fixed/
├── src/
│   ├── __init__.py
│   └── order_formatter.py       # Fixed implementation
├── tests/
│   └── test_order_formatter.py  # Comprehensive test suite
├── data/
│   └── sample_orders.json       # Sample data for testing
├── requirements.txt              # Dependencies (none required)
├── .gitignore                   # Python .gitignore
├── README.md                     # This file
└── FIXES_APPLIED.md             # Detailed fix documentation
```

## Installation

No external dependencies required - uses only Python standard library.

```bash
cd issue_project_fixed
python -m pip install -r requirements.txt  # No-op, standard library only
```

## Usage

```python
from src.order_formatter import format_order_response

# Example usage
orders = [
    {
        'id': 1,
        'status': 'completed',
        'amount': 99.9,
        'created_at': '2025-12-20T10:30:00Z'
    }
]

result = format_order_response(orders)
# Returns:
# {
#     'orders': [
#         {
#             'id': 1,
#             'status': 'completed',
#             'amount': '99.90',
#             'created_at': '2025-12-20'
#         }
#     ],
#     'totalAmount': '99.90'
# }
```

## Running Tests

```bash
python tests/test_order_formatter.py
```

Expected output: All 8 tests pass.

## Key Features

- **Robust Filtering**: Removes cancelled orders from results
- **Precise Formatting**: Amounts formatted to exactly two decimal places
- **Date Conversion**: ISO 8601 dates converted to clean YYYY-MM-DD format
- **Total Calculation**: Automatic sum of all order amounts
- **Proper Sorting**: Orders sorted by creation time, newest first
- **Error Handling**: Graceful handling of empty or null inputs

## API Reference

### `format_order_response(orders)`

Formats a list of order dictionaries according to business rules.

**Parameters:**
- `orders` (Optional[List[Dict[str, Any]]]): List of raw order data

**Returns:**
- `Dict[str, Union[List[Dict[str, Any]], str]]`: Formatted response with 'orders' and 'totalAmount' keys

**Response Format:**
```python
{
    'orders': [
        {
            'id': int,
            'user_id': int,
            'status': str,
            'amount': str,  # Two-decimal format
            'created_at': str  # YYYY-MM-DD format
        }
    ],
    'totalAmount': str  # Two-decimal format
}
```

## Business Requirements Compliance

✅ **Filter cancelled orders** - Orders with `status == 'cancelled'` are excluded  
✅ **Format amounts** - All amounts converted to two-decimal strings (e.g., `"99.90"`)  
✅ **Format dates** - ISO 8601 dates converted to `YYYY-MM-DD` format  
✅ **Calculate total** - `totalAmount` field contains sum of all order amounts  
✅ **Sort correctly** - Orders sorted by `created_at` in descending order  
✅ **Handle empty input** - Returns `{'orders': [], 'totalAmount': '0.00'}` for empty/null input  

## Development

This is a production-ready implementation with:
- Comprehensive type hints
- Detailed docstrings
- Clean, readable code
- Full test coverage
- No external dependencies

## License

This project is provided as-is for educational and demonstration purposes.