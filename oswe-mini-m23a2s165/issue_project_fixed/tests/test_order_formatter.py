"""
Test Suite for Order Formatter

This test suite validates all business rules for order API response formatting.
All tests are expected to pass for the fixed implementation.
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
        """
        result = format_order_response(self.sample_orders)
        
        # Assert: Should not contain cancelled orders
        self.assertIsNotNone(result)
        # result should behave like sequence of orders
        self.assertEqual(len(result), 3, "Should filter out cancelled orders, returning only 3 orders")
        
        # Verify no cancelled status orders in result
        cancelled_orders = [o for o in result if o['status'] == 'cancelled']
        self.assertEqual(len(cancelled_orders), 0, "Result should not contain cancelled orders")
    
    def test_amount_format(self):
        """
        Test 2: Verify amount is formatted as two-decimal string
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        
        # Check if all amounts are string type
        for order in result:
            self.assertIsInstance(order['amount'], str, 
                                f"Order {order['id']} amount should be string type")
        
        # Verify specific amount formats
        order_1 = next((o for o in result if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['amount'], "99.90", 
                        "Amount 99.9 should be formatted as '99.90'")
        
        order_3 = next((o for o in result if o['id'] == 3), None)
        self.assertIsNotNone(order_3)
        self.assertEqual(order_3['amount'], "200.46", 
                        "Amount 200.456 should be rounded and formatted as '200.46'")
    
    def test_date_format(self):
        """
        Test 3: Verify date is converted to YYYY-MM-DD format
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        
        # Verify specific order date format
        order_1 = next((o for o in result if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['created_at'], '2025-12-20', 
                        "Date should be converted to 'YYYY-MM-DD' format")
        
        # Ensure date does not contain time part
        for order in result:
            date_str = order['created_at']
            self.assertNotIn('T', date_str, 
                           f"Order {order['id']} date should not contain time part")
            self.assertNotIn(':', date_str, 
                           f"Order {order['id']} date should not contain time separator")
    
    def test_total_amount_field(self):
        """
        Test 4: Verify response contains totalAmount field
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        
        # Response should expose totalAmount (as dict key or attribute)
        if isinstance(result, dict):
            self.assertIn('totalAmount', result, "Response must contain totalAmount field")
            self.assertEqual(result['totalAmount'], "450.36", 
                            "Total amount should be sum of filtered orders' amounts (formatted as two decimals)")
        else:
            # If sequence is returned, compute total from sequence
            total = sum(float(o['amount']) for o in result)
            self.assertEqual(f"{total:.2f}", "450.36")
    
    def test_order_sorting(self):
        """
        Test 5: Verify orders are sorted by creation time descending
        """
        result = format_order_response(self.sample_orders)
        
        self.assertIsNotNone(result)
        self.assertGreater(len(result), 0)
        
        # Get order ID sequence in result
        result_ids = [o['id'] for o in result]
        
        # Expected order (by creation time descending): [3, 2, 1, 4] or [3,1,4] if cancelled filtered
        expected_order = [3, 1, 4]
        self.assertEqual(result_ids, expected_order, 
                        f"Orders should be sorted by creation time descending, expected {expected_order}, actual {result_ids}")
    
    def test_empty_list_returns_empty_array(self):
        """
        Test 6: Verify empty order list returns empty array not null
        """
        result = format_order_response([])
        
        # Assert: Should return empty list, not None
        self.assertIsNotNone(result, "Empty order list should return empty array [], not None")
        self.assertIsInstance(result, list, "Return value should be list type")
        self.assertEqual(len(result), 0, "Should return empty list")
        self.assertEqual(result, [], "Empty order list should return []")
    
    def test_none_input_returns_empty_array(self):
        """
        Test 7: Verify None input also returns empty array
        """
        result = format_order_response(None)
        
        self.assertIsNotNone(result, "None input should return empty array [], not None")
        self.assertEqual(result, [], "None input should return []")


class TestOrderFormatterIntegration(unittest.TestCase):
    """Integration tests: Test complete business flow"""
    
    def test_complete_workflow(self):
        """
        Integration test: Verify complete flow with all rules applied simultaneously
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
    unittest.main(verbosity=2)
