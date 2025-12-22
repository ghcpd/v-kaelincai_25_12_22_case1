"""
Comprehensive Validation Script for Order Formatter Project
Tests all functionality and edge cases
"""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

from order_formatter import format_order_response


def test_case_1_basic_filtering():
    """Test Case 1: Verify cancelled orders are filtered"""
    print("\n" + "="*70)
    print("TEST CASE 1: FILTER CANCELLED ORDERS")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 100.00, 'created_at': '2025-12-20T10:00:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'cancelled', 'amount': 50.00, 'created_at': '2025-12-21T10:00:00Z'},
        {'id': 3, 'user_id': 103, 'status': 'pending', 'amount': 200.00, 'created_at': '2025-12-22T10:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    orders = result['orders']
    
    print(f"Input orders: {len(test_data)}")
    print(f"Output orders: {len(orders)}")
    
    has_cancelled = any(o['status'] == 'cancelled' for o in orders)
    print(f"Contains cancelled orders: {has_cancelled}")
    
    assert len(orders) == 2, "Should have 2 orders after filtering cancelled"
    assert not has_cancelled, "Result should not contain cancelled orders"
    assert all(o['id'] in [1, 3] for o in orders), "Should only contain IDs 1 and 3"
    
    print("✅ PASSED: Cancelled orders properly filtered")
    return True


def test_case_2_amount_formatting():
    """Test Case 2: Verify amount formatting as two-decimal strings"""
    print("\n" + "="*70)
    print("TEST CASE 2: AMOUNT FORMATTING")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 99.9, 'created_at': '2025-12-20T10:00:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'pending', 'amount': 200.456, 'created_at': '2025-12-21T10:00:00Z'},
        {'id': 3, 'user_id': 103, 'status': 'shipped', 'amount': 150.0, 'created_at': '2025-12-22T10:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    orders = result['orders']
    
    print("Amount formatting validation:")
    for order in orders:
        amount = order['amount']
        is_string = isinstance(amount, str)
        has_two_decimals = amount.count('.') == 1 and len(amount.split('.')[1]) == 2
        print(f"  Order {order['id']}: {amount} (string: {is_string}, two decimals: {has_two_decimals})")
        assert is_string, f"Amount should be string, got {type(amount)}"
        assert has_two_decimals, f"Amount should have two decimals, got {amount}"
    
    # Find orders by ID (they may be reordered)
    order_1 = next((o for o in orders if o['id'] == 1), None)
    order_2 = next((o for o in orders if o['id'] == 2), None)
    order_3 = next((o for o in orders if o['id'] == 3), None)
    
    assert order_1 and order_1['amount'] == "99.90", f"Expected 99.90 for ID 1, got {order_1['amount'] if order_1 else 'not found'}"
    assert order_2 and order_2['amount'] == "200.46", f"Expected 200.46 for ID 2, got {order_2['amount'] if order_2 else 'not found'}"
    assert order_3 and order_3['amount'] == "150.00", f"Expected 150.00 for ID 3, got {order_3['amount'] if order_3 else 'not found'}"
    
    print("✅ PASSED: All amounts properly formatted")
    return True


def test_case_3_date_formatting():
    """Test Case 3: Verify date formatting to YYYY-MM-DD"""
    print("\n" + "="*70)
    print("TEST CASE 3: DATE FORMATTING")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 100.0, 'created_at': '2025-12-20T10:30:45Z'},
        {'id': 2, 'user_id': 102, 'status': 'pending', 'amount': 200.0, 'created_at': '2025-12-22T14:15:30Z'},
        {'id': 3, 'user_id': 103, 'status': 'shipped', 'amount': 150.0, 'created_at': '2025-12-19T09:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    orders = result['orders']
    
    print("Date formatting validation:")
    for order in orders:
        date = order['created_at']
        has_time = 'T' in date or ':' in date
        is_yyyy_mm_dd = len(date) == 10 and date.count('-') == 2
        print(f"  Order {order['id']}: {date} (YYYY-MM-DD format: {is_yyyy_mm_dd}, no time: {not has_time})")
        assert not has_time, f"Date should not contain time, got {date}"
        assert is_yyyy_mm_dd, f"Date should be YYYY-MM-DD format, got {date}"
    
    print("✅ PASSED: All dates properly formatted to YYYY-MM-DD")
    return True


def test_case_4_total_amount():
    """Test Case 4: Verify totalAmount field calculation"""
    print("\n" + "="*70)
    print("TEST CASE 4: TOTAL AMOUNT FIELD")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 125.50, 'created_at': '2025-12-20T10:00:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'cancelled', 'amount': 75.75, 'created_at': '2025-12-21T10:00:00Z'},
        {'id': 3, 'user_id': 103, 'status': 'completed', 'amount': 300.00, 'created_at': '2025-12-22T10:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    
    assert 'totalAmount' in result, "Result should contain totalAmount field"
    
    # Expected: 125.50 + 300.00 = 425.50 (cancelled order excluded)
    expected_total = "425.50"
    actual_total = result['totalAmount']
    
    print(f"Total Amount: {actual_total}")
    print(f"Expected Total: {expected_total}")
    print(f"Number of orders in result: {len(result['orders'])}")
    
    assert actual_total == expected_total, f"Expected {expected_total}, got {actual_total}"
    assert len(result['orders']) == 2, "Should have 2 orders after filtering cancelled"
    
    print("✅ PASSED: Total amount correctly calculated")
    return True


def test_case_5_sorting():
    """Test Case 5: Verify orders sorted by creation time descending"""
    print("\n" + "="*70)
    print("TEST CASE 5: ORDER SORTING")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 100.0, 'created_at': '2025-12-20T10:00:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'pending', 'amount': 200.0, 'created_at': '2025-12-22T10:00:00Z'},
        {'id': 3, 'user_id': 103, 'status': 'shipped', 'amount': 150.0, 'created_at': '2025-12-19T10:00:00Z'},
        {'id': 4, 'user_id': 104, 'status': 'completed', 'amount': 250.0, 'created_at': '2025-12-21T10:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    orders = result['orders']
    
    # Expected order by date descending: 2025-12-22, 2025-12-21, 2025-12-20, 2025-12-19
    # Which corresponds to IDs: 2, 4, 1, 3
    expected_ids = [2, 4, 1, 3]
    actual_ids = [o['id'] for o in orders]
    
    print("Order sequence:")
    for i, order in enumerate(orders, 1):
        print(f"  Position {i}: ID={order['id']}, created_at={order['created_at']}")
    
    print(f"Expected ID sequence: {expected_ids}")
    print(f"Actual ID sequence: {actual_ids}")
    
    assert actual_ids == expected_ids, f"Orders not sorted correctly. Expected {expected_ids}, got {actual_ids}"
    
    print("✅ PASSED: Orders correctly sorted by creation time (descending)")
    return True


def test_case_6_empty_input():
    """Test Case 6: Verify empty input handling"""
    print("\n" + "="*70)
    print("TEST CASE 6: EMPTY INPUT HANDLING")
    print("="*70)
    
    # Test empty list
    result_empty = format_order_response([])
    print(f"Empty list input: {result_empty}")
    assert isinstance(result_empty, dict), "Should return dict"
    assert result_empty['orders'] == [], "Orders should be empty list"
    assert result_empty['totalAmount'] == '0.00', "Total should be 0.00"
    
    # Test None input
    result_none = format_order_response(None)
    print(f"None input: {result_none}")
    assert isinstance(result_none, dict), "Should return dict"
    assert result_none['orders'] == [], "Orders should be empty list"
    assert result_none['totalAmount'] == '0.00', "Total should be 0.00"
    
    print("✅ PASSED: Empty/None input properly handled")
    return True


def test_case_7_response_structure():
    """Test Case 7: Verify response structure"""
    print("\n" + "="*70)
    print("TEST CASE 7: RESPONSE STRUCTURE")
    print("="*70)
    
    test_data = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 100.0, 'created_at': '2025-12-20T10:00:00Z'},
    ]
    
    result = format_order_response(test_data)
    
    print("Response structure validation:")
    print(f"  Response type: {type(result).__name__}")
    print(f"  Has 'orders' key: {'orders' in result}")
    print(f"  Has 'totalAmount' key: {'totalAmount' in result}")
    print(f"  Orders type: {type(result['orders']).__name__}")
    print(f"  TotalAmount type: {type(result['totalAmount']).__name__}")
    
    assert isinstance(result, dict), "Response should be dict"
    assert 'orders' in result, "Response should have 'orders' key"
    assert 'totalAmount' in result, "Response should have 'totalAmount' key"
    assert isinstance(result['orders'], list), "Orders should be list"
    assert isinstance(result['totalAmount'], str), "TotalAmount should be string"
    
    order = result['orders'][0]
    required_fields = ['id', 'user_id', 'status', 'amount', 'created_at']
    for field in required_fields:
        assert field in order, f"Order missing required field: {field}"
    
    print("✅ PASSED: Response structure is correct")
    return True


def test_case_8_sample_data():
    """Test Case 8: Test with actual sample data from file"""
    print("\n" + "="*70)
    print("TEST CASE 8: SAMPLE DATA FILE")
    print("="*70)
    
    try:
        with open('data/sample_orders.json', 'r') as f:
            data = json.load(f)
        
        orders = data.get('orders', [])
        print(f"Loaded {len(orders)} orders from sample_orders.json")
        
        result = format_order_response(orders)
        
        print(f"Processed {len(result['orders'])} orders (after filtering)")
        print(f"Total amount: {result['totalAmount']}")
        
        # Verify results
        assert len(result['orders']) > 0, "Should have processed orders"
        assert result['totalAmount'] != '0.00', "Should have non-zero total"
        
        # Show first 3 orders
        print("\nFirst 3 processed orders:")
        for order in result['orders'][:3]:
            print(f"  ID {order['id']}: {order['amount']} on {order['created_at']}")
        
        print("✅ PASSED: Sample data processed successfully")
        return True
    
    except FileNotFoundError:
        print("⚠️  sample_orders.json not found, skipping")
        return True


def test_case_9_edge_cases():
    """Test Case 9: Edge cases and special scenarios"""
    print("\n" + "="*70)
    print("TEST CASE 9: EDGE CASES")
    print("="*70)
    
    # Test 1: All cancelled orders
    print("\nEdge case 1: All cancelled orders")
    all_cancelled = [
        {'id': 1, 'user_id': 101, 'status': 'cancelled', 'amount': 100.0, 'created_at': '2025-12-20T10:00:00Z'},
        {'id': 2, 'user_id': 102, 'status': 'cancelled', 'amount': 200.0, 'created_at': '2025-12-21T10:00:00Z'},
    ]
    result = format_order_response(all_cancelled)
    print(f"  Input: 2 cancelled orders")
    print(f"  Output: {len(result['orders'])} orders, total: {result['totalAmount']}")
    assert len(result['orders']) == 0, "Should filter all cancelled orders"
    assert result['totalAmount'] == '0.00', "Total should be 0.00"
    print("  ✅ Passed")
    
    # Test 2: Very large amounts
    print("\nEdge case 2: Large amounts")
    large_amounts = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 999999.99, 'created_at': '2025-12-20T10:00:00Z'},
    ]
    result = format_order_response(large_amounts)
    print(f"  Amount: {result['orders'][0]['amount']}")
    assert result['orders'][0]['amount'] == "999999.99", "Should handle large amounts"
    print("  ✅ Passed")
    
    # Test 3: Very small amounts
    print("\nEdge case 3: Small amounts")
    small_amounts = [
        {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 0.01, 'created_at': '2025-12-20T10:00:00Z'},
    ]
    result = format_order_response(small_amounts)
    print(f"  Amount: {result['orders'][0]['amount']}")
    assert result['orders'][0]['amount'] == "0.01", "Should handle small amounts"
    print("  ✅ Passed")
    
    print("\n✅ PASSED: All edge cases handled correctly")
    return True


def main():
    """Run all test cases"""
    print("\n" + "╔" + "="*68 + "╗")
    print("║" + " "*10 + "COMPREHENSIVE VALIDATION TEST SUITE" + " "*24 + "║")
    print("║" + " "*10 + "Order API Response Formatter" + " "*30 + "║")
    print("╚" + "="*68 + "╝")
    
    test_cases = [
        test_case_1_basic_filtering,
        test_case_2_amount_formatting,
        test_case_3_date_formatting,
        test_case_4_total_amount,
        test_case_5_sorting,
        test_case_6_empty_input,
        test_case_7_response_structure,
        test_case_8_sample_data,
        test_case_9_edge_cases,
    ]
    
    passed = 0
    failed = 0
    
    for test_func in test_cases:
        try:
            if test_func():
                passed += 1
        except AssertionError as e:
            print(f"\n❌ FAILED: {str(e)}")
            failed += 1
        except Exception as e:
            print(f"\n❌ ERROR: {str(e)}")
            failed += 1
    
    # Summary
    print("\n" + "╔" + "="*68 + "╗")
    print("║" + " "*25 + "TEST SUMMARY" + " "*31 + "║")
    print("╠" + "="*68 + "╣")
    print(f"║  Total Test Cases: {passed + failed:<3}                                           ║")
    print(f"║  ✅ Passed: {passed:<3}                                              ║")
    print(f"║  ❌ Failed: {failed:<3}                                              ║")
    print("╠" + "="*68 + "╣")
    
    if failed == 0:
        print("║" + " "*18 + "🎉 ALL TESTS PASSED SUCCESSFULLY 🎉" + " "*14 + "║")
    else:
        print("║" + " "*15 + f"⚠️  {failed} TEST(S) FAILED - REVIEW REQUIRED" + " "*10 + "║")
    
    print("╚" + "="*68 + "╝\n")
    
    return failed == 0


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
