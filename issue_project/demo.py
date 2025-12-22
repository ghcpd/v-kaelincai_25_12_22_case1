"""
Quick Demo Script - Demonstrates Current Implementation Issues

Run this script to quickly view the actual output of the formatter function
"""

import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from order_formatter import format_order_response


def print_separator(title):
    print("\n" + "=" * 60)
    print(f" {title}")
    print("=" * 60 + "\n")


def demo_basic_usage():
    """Demonstrate basic usage"""
    print_separator("Demo 1: Basic Usage")
    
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
            'status': 'cancelled',  # Should be filtered
            'amount': 50.0,
            'created_at': '2025-12-21T14:20:00Z'
        },
        {
            'id': 3,
            'user_id': 103,
            'status': 'pending',
            'amount': 200.456,
            'created_at': '2025-12-22T09:15:00Z'
        }
    ]
    
    print("Input orders:")
    for order in orders:
        print(f"  ID={order['id']}, Status={order['status']}, Amount={order['amount']}")
    
    result = format_order_response(orders)
    
    print("\nCurrent output (with issues):")
    if result:
        for order in result:
            print(f"  ID={order['id']}, Status={order['status']}, " +
                  f"Amount={order['amount']}, Date={order['created_at']}")
    else:
        print("  None")
    
    print("\n❌ Issues:")
    print("  1. Cancelled order ID=2 is not filtered")
    print("  2. Amount is float not string (99.9 should be '99.90')")
    print("  3. Date contains time info (should only be '2025-12-20')")
    print("  4. Missing totalAmount field")
    print("  5. Sorted by ID instead of time")


def demo_empty_list():
    """Demonstrate empty list handling"""
    print_separator("Demo 2: Empty List Handling")
    
    result = format_order_response([])
    
    print("Input: []")
    print(f"Output: {result}")
    print(f"\n❌ Issue: Returns None instead of empty array []")


def demo_amount_formatting():
    """Demonstrate amount formatting issue"""
    print_separator("Demo 3: Amount Formatting Issues")
    
    orders = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 99.9, 
         'created_at': '2025-12-20T10:30:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'completed', 'amount': 200.456, 
         'created_at': '2025-12-21T10:30:00Z'},
        {'id': 3, 'user_id': 103, 'status': 'completed', 'amount': 150.0, 
         'created_at': '2025-12-22T10:30:00Z'},
    ]
    
    result = format_order_response(orders)
    
    print("Amount formatting issues:")
    for i, order in enumerate(orders):
        output_amount = result[i]['amount'] if result else None
        print(f"  Input: {order['amount']:8} -> Output: {output_amount:12} " +
              f"(should be: {order['amount']:.2f})")
    
    print("\n❌ Issue: All amounts should be formatted as two-decimal strings")


def demo_sorting():
    """Demonstrate sorting issue"""
    print_separator("Demo 4: Sorting Issues")
    
    orders = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 100.0, 
         'created_at': '2025-12-20T10:30:00Z'},  # Third newest
        {'id': 4, 'user_id': 104, 'status': 'completed', 'amount': 100.0, 
         'created_at': '2025-12-19T10:30:00Z'},  # Oldest
        {'id': 3, 'user_id': 103, 'status': 'completed', 'amount': 100.0, 
         'created_at': '2025-12-22T10:30:00Z'},  # Newest
        {'id': 2, 'user_id': 102, 'status': 'completed', 'amount': 100.0, 
         'created_at': '2025-12-21T10:30:00Z'},  # Second newest
    ]
    
    result = format_order_response(orders)
    
    print("Sorting results:")
    print(f"  Current order (by ID): {[o['id'] for o in result]}")
    print(f"  Expected order (by time): [3, 2, 1, 4]")
    print("\n❌ Issue: Should be sorted by creation time descending, not by ID")


def main():
    print("\n" + "🐛 " * 20)
    print("Order API Response Formatter - Issue Demonstration")
    print("🐛 " * 20)
    
    demo_basic_usage()
    demo_empty_list()
    demo_amount_formatting()
    demo_sorting()
    
    print_separator("Summary")
    print("This demo shows 6 main issues in the code:")
    print("  1. ❌ Cancelled orders not filtered")
    print("  2. ❌ Amount not formatted as two-decimal string")
    print("  3. ❌ Date not converted to YYYY-MM-DD format")
    print("  4. ❌ Missing totalAmount field")
    print("  5. ❌ Wrong sorting rule (by ID instead of time)")
    print("  6. ❌ Empty list returns None instead of empty array")
    print("\nSee KNOWN_ISSUE.md for detailed information")
    print("Run tests to see specific failures: python tests/test_order_formatter.py")
    print()


if __name__ == '__main__':
    main()
