"""
Test Suite for Order Formatter (copied from original project)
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
        result = format_order_response(self.sample_orders)
        
        # Should return a dict with 'orders' key
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        orders = result.get('orders', [])
        self.assertEqual(len(orders), 3, "Should filter out cancelled orders, returning only 3 orders")
        cancelled_orders = [o for o in orders if o['status'] == 'cancelled']
        self.assertEqual(len(cancelled_orders), 0, "Result should not contain cancelled orders")
    
    def test_amount_format(self):
        result = format_order_response(self.sample_orders)
        self.assertIsNotNone(result)
        orders = result.get('orders', [])
        for order in orders:
            self.assertIsInstance(order['amount'], str)
        order_1 = next((o for o in orders if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['amount'], "99.90")
        order_3 = next((o for o in orders if o['id'] == 3), None)
        self.assertIsNotNone(order_3)
        self.assertEqual(order_3['amount'], "200.46")
    
    def test_date_format(self):
        result = format_order_response(self.sample_orders)
        self.assertIsNotNone(result)
        orders = result.get('orders', [])
        order_1 = next((o for o in orders if o['id'] == 1), None)
        self.assertIsNotNone(order_1)
        self.assertEqual(order_1['created_at'], '2025-12-20')
        for order in orders:
            date_str = order['created_at']
            self.assertNotIn('T', date_str)
            self.assertNotIn(':', date_str)
    
    def test_total_amount_field(self):
        result = format_order_response(self.sample_orders)
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        self.assertIn('totalAmount', result)
        self.assertEqual(result['totalAmount'], "450.36")
    
    def test_order_sorting(self):
        result = format_order_response(self.sample_orders)
        self.assertIsNotNone(result)
        orders = result.get('orders', [])
        result_ids = [o['id'] for o in orders]
        expected_order = [3, 1, 4]
        self.assertEqual(result_ids, expected_order)
    
    def test_empty_list_returns_empty_array(self):
        result = format_order_response([])
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        self.assertIn('orders', result)
        self.assertEqual(result['orders'], [])
        self.assertEqual(result['totalAmount'], "0.00")
    
    def test_none_input_returns_empty_array(self):
        result = format_order_response(None)
        self.assertIsNotNone(result)
        self.assertIsInstance(result, dict)
        self.assertEqual(result['orders'], [])
        self.assertEqual(result['totalAmount'], "0.00")


class TestOrderFormatterIntegration(unittest.TestCase):
    def test_complete_workflow(self):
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
                'status': 'cancelled',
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
        self.assertIsNotNone(result)
        order_list = result.get('orders', [])
        self.assertEqual(len(order_list), 2)
        self.assertEqual(order_list[0]['id'], 12)
        self.assertEqual(order_list[0]['amount'], "300.00")
        self.assertEqual(order_list[0]['created_at'], "2025-12-21")
        self.assertEqual(result['totalAmount'], "425.50")


if __name__ == '__main__':
    unittest.main(verbosity=2)
