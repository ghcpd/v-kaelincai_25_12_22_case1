"""Simple runtime demo for the fixed order formatter

Run: python demo.py
"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))
from order_formatter import format_order_response

DATA = os.path.join(os.path.dirname(__file__), 'data', 'sample_orders.json')

if __name__ == '__main__':
    with open(DATA, 'r', encoding='utf-8') as f:
        payload = json.load(f)

    orders = payload.get('orders', [])
    out = format_order_response(orders)
    print(json.dumps(out, indent=2, ensure_ascii=False))
