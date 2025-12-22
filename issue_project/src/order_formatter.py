"""
Order List API Response Formatter Module

This module formats raw order data into a response format that complies with business rules.

Note: This code intentionally contains multiple bugs to demonstrate common data formatting errors.
"""

from datetime import datetime
from typing import List, Dict, Any, Optional


def format_order_response(orders: Optional[List[Dict[str, Any]]]) -> Optional[List[Dict[str, Any]]]:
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
        Formatted order list
    """
    # Issue 6: Empty list returns null instead of empty array
    if not orders:
        return None
    
    # Issue 1: Does not filter cancelled orders
    filtered_orders = orders  # BUG: Cancelled orders not filtered
    
    formatted_orders = []
    
    for order in filtered_orders:
        formatted_order = {
            'id': order.get('id'),
            'user_id': order.get('user_id'),
            'status': order.get('status'),
            # Issue 2: Amount not formatted as two-decimal string
            'amount': order.get('amount'),  # BUG: Uses raw float directly
            # Issue 3: Date not converted to YYYY-MM-DD format
            'created_at': order.get('created_at'),  # BUG: Keeps original ISO 8601 format
        }
        formatted_orders.append(formatted_order)
    
    # Issue 5: Sorted by ID ascending instead of time descending
    formatted_orders.sort(key=lambda x: x['id'])  # BUG: Sorts by ID ascending
    
    # Issue 4: Missing totalAmount field
    # BUG: Completely missing totalAmount calculation and return
    
    return formatted_orders


def calculate_total_amount(orders: List[Dict[str, Any]]) -> str:
    """
    Calculate total order amount (helper function, but not used by main function)
    
    Args:
        orders: Order list
        
    Returns:
        Formatted total amount string
    """
    total = sum(order.get('amount', 0) for order in orders)
    return f"{total:.2f}"
