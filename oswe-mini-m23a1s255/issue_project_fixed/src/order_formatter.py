"""
Fixed Order List API Response Formatter

This module contains a corrected implementation of `format_order_response()` that
addresses the six known issues in the original (filtering, formatting, sorting,
empty-input handling and total calculation).

Implementation notes:
- Returns a dict: {'orders': [...], 'totalAmount': '0.00'}
- Uses only Python standard library
- Includes type hints and comprehensive docstrings
"""
from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Optional


def _parse_date_to_ymd(date_str: str) -> str:
    """Parse an ISO-8601 date (with optional 'Z') to YYYY-MM-DD.

    Returns an empty string when input is falsy or invalid.
    """
    if not date_str:
        return ""
    try:
        # datetime.fromisoformat doesn't accept a trailing 'Z'
        date_str = date_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(date_str)
        return dt.strftime("%Y-%m-%d")
    except Exception:
        # Be permissive for malformed dates — return empty string
        return ""


def calculate_total_amount(orders: List[Dict[str, Any]]) -> str:
    """Calculate total amount for given orders.

    The function accepts orders where 'amount' may be a float or a string
    (already-formatted). It returns a string formatted to two decimal places.
    """
    total = 0.0
    for o in orders:
        amt = o.get("amount", 0)
        try:
            # If amount is already a formatted string, convert to float
            total += float(amt)
        except Exception:
            # Ignore malformed amount values (treat as 0)
            continue
    return f"{total:.2f}"


def format_order_response(
    orders: Optional[List[Dict[str, Any]]]
) -> Dict[str, Any]:
    """Format raw order list into API response that satisfies business rules.

    Business rules applied:
    - Filter out orders with status == 'cancelled'
    - Format `amount` as a string with two decimals
    - Convert `created_at` to `YYYY-MM-DD`
    - Sort orders by creation time (newest first)
    - Return a dict with `orders` list and `totalAmount` (string)
    - For empty or None input return {'orders': [], 'totalAmount': '0.00'}

    Args:
        orders: raw orders (may be None)

    Returns:
        A dict with keys:
        - 'orders': List[Dict[str, Any]] (filtered, formatted, sorted)
        - 'totalAmount': str (sum of amounts, two-decimal string)
    """
    # Handle empty input explicitly (business rule #6)
    if not orders:
        return {"orders": [], "totalAmount": "0.00"}

    # 1) Filter out cancelled orders
    filtered = [o for o in orders if o.get("status") != "cancelled"]

    # 2) Format each order
    formatted: List[Dict[str, Any]] = []
    for o in filtered:
        amt_raw = o.get("amount", 0)
        try:
            amt_float = float(amt_raw)
        except Exception:
            amt_float = 0.0

        formatted_order: Dict[str, Any] = {
            "id": o.get("id"),
            "user_id": o.get("user_id"),
            "status": o.get("status"),
            # Amount as two-decimal string (business rule #2)
            "amount": f"{amt_float:.2f}",
            # Date converted to YYYY-MM-DD (business rule #3)
            "created_at": _parse_date_to_ymd(o.get("created_at", "")),
        }
        formatted.append(formatted_order)

    # 3) Sort by creation time descending (newest first) (business rule #5)
    # Use parsed date for robust sorting; missing dates go to the end.
    def _sort_key(item: Dict[str, Any]) -> Any:
        dt = item.get("created_at") or ""
        return dt

    formatted.sort(key=_sort_key, reverse=True)

    # 4) Calculate totalAmount (business rule #4)
    # Sum must be done on numeric values to avoid rounding surprises
    total_amount = calculate_total_amount(filtered)

    return {"orders": formatted, "totalAmount": total_amount}
