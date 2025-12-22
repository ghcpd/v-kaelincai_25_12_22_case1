"""
Order List API Response Formatter Module

This module formats raw order data into a response format that complies with business rules.

Fixed version: All 6 bugs have been corrected.
"""

from datetime import datetime
from typing import List, Dict, Any, Optional


def format_order_response(orders: Optional[List[Dict[str, Any]]]) -> Dict[str, Any]:
    """
    Format order list API response
    
    Business Requirements (ALL FIXED):
    1. Filter out cancelled orders (status != 'cancelled')
    2. Amount must be formatted as a two-decimal string (e.g., "99.99")
    3. Date must be converted to 'YYYY-MM-DD' format
    4. Must add a totalAmount field, calculating the total amount of all orders
    5. Orders sorted by creation time in descending order (newest first)
    6. Empty order list returns empty array, not null
    
    Args:
        orders: Raw order list
        
    Returns:
        Dict containing 'orders' list and 'totalAmount' string
        
    Example:
        >>> result = format_order_response([...])
        >>> result['orders']  # Filtered, formatted orders list
        >>> result['totalAmount']  # Sum of all order amounts
    """
    # FIX 6: Handle empty/null input - return dict with empty orders and zero total
    if not orders:
        return {'orders': [], 'totalAmount': '0.00'}
    
    # FIX 1: Filter out cancelled orders
    filtered_orders = [order for order in orders if order.get('status') != 'cancelled']
    
    formatted_orders = []
    total_amount = 0.0
    
    for order in filtered_orders:
        # FIX 2: Format amount as two-decimal string
        amount = float(order.get('amount', 0))
        formatted_amount = f"{amount:.2f}"
        total_amount += amount
        
        # FIX 3: Convert date from ISO 8601 to YYYY-MM-DD format
        created_at_str = order.get('created_at', '')
        try:
            # Parse ISO 8601 format: "2025-12-20T10:30:00Z"
            dt = datetime.fromisoformat(created_at_str.replace('Z', '+00:00'))
            formatted_date = dt.strftime('%Y-%m-%d')
        except (ValueError, AttributeError):
            # Fallback if date parsing fails
            formatted_date = created_at_str
        
        formatted_order = {
            'id': order.get('id'),
            'user_id': order.get('user_id'),
            'status': order.get('status'),
            'amount': formatted_amount,
            'created_at': formatted_date,
        }
        formatted_orders.append(formatted_order)
    
    # FIX 5: Sort by creation time descending (newest first)
    # Need to parse dates for sorting, but keep formatted dates in output
    def get_sort_key(order):
        date_str = order['created_at']
        # Convert back to datetime for sorting
        try:
            return datetime.strptime(date_str, '%Y-%m-%d')
        except ValueError:
            return datetime.min
    
    formatted_orders.sort(key=get_sort_key, reverse=True)
    
    # FIX 4: Add totalAmount field with proper formatting
    formatted_total_amount = f"{total_amount:.2f}"
    
    return {
        'orders': formatted_orders,
        'totalAmount': formatted_total_amount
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
