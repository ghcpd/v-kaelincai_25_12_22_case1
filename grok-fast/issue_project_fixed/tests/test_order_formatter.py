"""
Test Suite for Order Formatter

This test suite validates all business rules for order API response formatting.
All tests are expected to fail due to known issues in the core code.
"""

import unittest
import sys
import os

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from order_formatter import format_order_response


class TestOrderFormatter(unittest.TestCase):
    """Order formatter functionality test class"""
    
    def setUp(self):
        """Test setup: Initialize test data"""
        self.sample_orders = [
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
                'status': 'cancelled',  # Should be filtered out
                'amount': 50.0,
                'created_at': '2025-12-21T14:20:00Z'
            },
            {
                'id': 3,
                'user_id': 103,
                'status': 'pending',
                'amount': 200.456,  # Should be formatted as "200.46"
                'created_at': '2025-12-22T09:15:00Z'
            },
            {
                'id': 4,
                'user_id': 104,
                'status': 'completed',
                'amount': 150.0,
                'created_at': '2025-12-19T16:45:00Z'
            }
        ]
    
    def test_filter_cancelled_orders(self):
        """
        Test 1: Verify cancelled orders are properly filtered
        
        Issue: Current implementation does not filter status='cancelled' orders
        Expected: Return 3 orders (excluding ID=2 cancelled order)
        Actual: Returns 4 orders (including cancelled orders)
        """
        result = format_order_response(self.sample_orders)
        
        # Assert: Should not contain cancelled orders
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        orders = result['orders']
        self.assertEqual(len(orders), 3, "Should filter out cancelled orders, returning only 3 orders")
        
        # Verify no cancelled status orders in result
        cancelled_orders = [o for o in orders if o['status'] == 'cancelled']
        self.assertEqual(len(cancelled_orders), 0, "Result should not contain cancelled orders")
    
    def test_amount_format(self):
        """
        Test 2: Verify amount is formatted as two-decimal string
        
        Issue: Current implementation returns raw float instead of string
        Expected: Amounts should be "99.90", "200.46", "150.00" format
        Actual: Amounts are 99.9, 200.456, 150.0 etc. as floats
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        orders = result['orders']
        
        # Check if all amounts are string type
        for order in orders:
            self.assertIsInstance(order['amount'], str, 
                                f"Order {order['id']} amount should be string type")
        
        # Verify specific amount formats
        order_1 = next((o for o in orders if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['amount'], "99.90", 
                        "Amount 99.9 should be formatted as '99.90'")
        
        order_3 = next((o for o in orders if o['id'] == 3), None)
        self.assertIsNotNone(order_3)
        self.assertEqual(order_3['amount'], "200.46", 
                        "Amount 200.456 should be rounded and formatted as '200.46'")
    
    def test_date_format(self):
        """
        Test 3: Verify date is converted to YYYY-MM-DD format
        
        Issue: Current implementation keeps ISO 8601 format
        Expected: Dates should be '2025-12-20', '2025-12-22' etc. format
        Actual: Dates are '2025-12-20T10:30:00Z' etc. ISO format
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        orders = result['orders']
        
        # Verify specific order date format
        order_1 = next((o for o in orders if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['created_at'], '2025-12-20', 
                        "Date should be converted to 'YYYY-MM-DD' format")
        
        # Ensure date does not contain time part
        for order in orders:
            date_str = order['created_at']
            self.assertNotIn('T', date_str, 
                           f"Order {order['id']} date should not contain time part")
            self.assertNotIn(':', date_str, 
                           f"Order {order['id']} date should not contain time separator")
    
    def test_total_amount_field(self):
        """
        Test 4: Verify response contains totalAmount field
        
        Issue: Current implementation completely lacks totalAmount field
        Expected: Response should be a dict containing 'orders' and 'totalAmount' fields
        Actual: Response is just an order list, no total amount
        
        Note: This test assumes return format should be {'orders': [...], 'totalAmount': '449.90'}
        or return total at order level
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        
        # Based on requirements, assume should return a structure containing totalAmount
        # Option A: If expecting {'orders': [...], 'totalAmount': '...' }
        # Option B: If expecting total somewhere in the list
        
        # Using simplified version of Option B: Should have some way to get total amount
        # Since requirement says "must add totalAmount field", we assume it should be in response object
        
        # Actually, more reasonable design is returning a dict instead of list
        # But for test simplicity, check if total amount can be accessed somehow
        
        # Calculate expected total (excluding cancelled orders): 99.9 + 200.456 + 150.0 = 450.356 -> "450.36"
        # Note: Since current implementation doesn't filter, will actually include all orders
        
        # This test will fail because return is list not object containing totalAmount
        self.assertIsInstance(result, dict, 
                            "Response should be a dict containing orders and totalAmount")
        self.assertIn('totalAmount', result, 
                     "Response must contain totalAmount field")
        self.assertEqual(result['totalAmount'], "450.36", 
                        "Total amount should be sum of filtered orders' amounts (formatted as two decimals)")
    
    def test_order_sorting(self):
        """
        Test 5: Verify orders are sorted by creation time descending
        
        Issue: Current implementation sorts by ID ascending
        Expected: Order sequence should be ID=3, 2, 1, 4 (by creation time newest to oldest)
        Actual: Order sequence is ID=1, 2, 3, 4 (by ID ascending)
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        orders = result['orders']
        self.assertGreater(len(orders), 0)
        
        # Get order ID sequence in result
        result_ids = [o['id'] for o in orders]
        
        # Expected order (by creation time descending):
        # ID=3: 2025-12-22 (newest)
        # ID=1: 2025-12-20
        # ID=4: 2025-12-19 (oldest)
        # Cancelled ID=2 filtered out
        expected_order = [3, 1, 4]
        
        self.assertEqual(result_ids, expected_order, 
                        f"Orders should be sorted by creation time descending, expected {expected_order}, actual {result_ids}")
    
    def test_empty_list_returns_empty_array(self):
        """
        Test 6: Verify empty order list returns empty array not null
        
        Issue: Current implementation returns None (null)
        Expected: Return {'orders': [], 'totalAmount': '0.00'}
        Actual: Returns None
        """
        result = format_order_response([])
        
        # Assert: Should return dict with empty orders and zero total
        self.assertIsNotNone(result, "Empty order list should return dict, not None")
        self.assertIsInstance(result, dict)
        self.assertEqual(result['orders'], [], "Orders should be empty list")
        self.assertEqual(result['totalAmount'], '0.00', "Total amount should be '0.00'")
    
    def test_none_input_returns_empty_array(self):
        """
        Test 7: Verify None input also returns empty array
        
        Issue: Current implementation returns None for None input
        Expected: Return {'orders': [], 'totalAmount': '0.00'}
        Actual: Returns None
        """
        result = format_order_response(None)
        
        self.assertIsNotNone(result, "None input should return dict, not None")
        self.assertIsInstance(result, dict)
        self.assertEqual(result['orders'], [], "Orders should be empty list")
        self.assertEqual(result['totalAmount'], '0.00', "Total amount should be '0.00'")


class TestOrderFormatterIntegration(unittest.TestCase):
    """Integration tests: Test complete business flow"""
    
    def test_complete_workflow(self):
        """
        Integration test: Verify complete flow with all rules applied simultaneously
        
        This test simulates real API call scenario, validating all business rules
        """
        # Construct test data
        orders = [
            {
                'id': 10,
                'user_id': 201,
                'status': 'completed',
                'amount': 125.5,
                'created_at': '2025-12-18T08:00:00Z'
            },
            {
                'id': 11,
                'user_id': 202,
                'status': 'cancelled',  # Should be filtered
                'amount': 75.75,
                'created_at': '2025-12-20T12:00:00Z'
            },
            {
                'id': 12,
                'user_id': 203,
                'status': 'completed',
                'amount': 300.0,
                'created_at': '2025-12-21T15:30:00Z'
            }
        ]
        
        result = format_order_response(orders)
        
        # Verify basic structure
        self.assertIsNotNone(result)
        
        # Verify filtering (should have only 2 orders)
        if isinstance(result, list):
            order_list = result
        else:
            order_list = result.get('orders', [])
        
        self.assertEqual(len(order_list), 2, 
                        "Should filter out cancelled orders, keeping only 2")
        
        # Verify sorting (ID=12 should be first, as it's newer)
        self.assertEqual(order_list[0]['id'], 12, 
                        "Newest order should be in first position")
        
        # Verify amount format
        self.assertEqual(order_list[0]['amount'], "300.00", 
                        "Amount should be formatted as two-decimal string")
        
        # Verify date format
        self.assertEqual(order_list[0]['created_at'], "2025-12-21", 
                        "Date should be YYYY-MM-DD format")
        
        # Verify total amount (if dict structure returned)
        if isinstance(result, dict):
            self.assertEqual(result['totalAmount'], "425.50", 
                           "Total amount should be 125.50 + 300.00 = 425.50")


if __name__ == '__main__':
    # Run tests and generate detailed report
    unittest.main(verbosity=2)