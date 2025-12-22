"""
Order List API Response Formatter Module

This module formats raw order data into a response format that complies with business rules.
"""

from datetime import datetime
from typing import List, Dict, Any, Optional, Union


def format_order_response(orders: Optional[List[Dict[str, Any]]]) -> Dict[str, Union[List[Dict[str, Any]], str]]:
    """
    Format order list API response

    Business Requirements:
    1. Filter out cancelled orders (status != 'cancelled')
    2. Amount must be formatted as a two-decimal string (e.g., "99.99")
    3. Date must be converted to 'YYYY-MM-DD' format
    4. Must add a totalAmount field, calculating the total amount of all orders
    5. Orders sorted by creation time in descending order (newest first)
    6. Empty order list returns empty array, not null

    Args:
        orders: Raw order list

    Returns:
        Formatted order response with orders list and total amount
    """
    # Issue 6: Handle empty/None input
    if not orders:
        return {
            'orders': [],
            'totalAmount': '0.00'
        }

    # Issue 1: Filter cancelled orders
    filtered_orders = [order for order in orders if order.get('status') != 'cancelled']

    formatted_orders = []

    for order in filtered_orders:
        # Issue 3: Convert date to YYYY-MM-DD format
        date_str = order.get('created_at', '')
        if date_str:
            # Handle 'Z' timezone marker
            date_str = date_str.replace('Z', '+00:00')
            dt = datetime.fromisoformat(date_str)
            formatted_date = dt.strftime('%Y-%m-%d')
        else:
            formatted_date = ''

        formatted_order = {
            'id': order.get('id'),
            'user_id': order.get('user_id'),
            'status': order.get('status'),
            # Issue 2: Format amount as two-decimal string
            'amount': f"{order.get('amount', 0):.2f}",
            'created_at': formatted_date,
        }
        formatted_orders.append(formatted_order)

    # Issue 5: Sort by creation time descending (newest first)
    # Parse dates for sorting
    def get_sort_key(order):
        date_str = order.get('created_at', '')
        if date_str:
            date_str = date_str.replace('Z', '+00:00')
            return datetime.fromisoformat(date_str)
        return datetime.min  # Oldest if no date

    formatted_orders.sort(key=get_sort_key, reverse=True)

    # Issue 4: Calculate total amount
    total = sum(float(order['amount']) for order in formatted_orders)
    total_amount = f"{total:.2f}"

    return {
        'orders': formatted_orders,
        'totalAmount': total_amount
    }


def calculate_total_amount(orders: List[Dict[str, Any]]) -> str:
    """
    Calculate total order amount (helper function)

    Args:
        orders: Order list

    Returns:
        Formatted total amount string
    """
    total = sum(order.get('amount', 0) for order in orders)
    return f"{total:.2f}"