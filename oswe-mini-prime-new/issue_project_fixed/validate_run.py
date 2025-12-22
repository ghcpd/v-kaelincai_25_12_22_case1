import sys, os
sys.path.insert(0, os.path.join(os.getcwd(), 'src'))
from order_formatter import format_order_response

orders = [
    {'id':1,'user_id':101,'status':'completed','amount':99.9,'created_at':'2025-12-20T10:30:00Z'},
    {'id':2,'user_id':102,'status':'cancelled','amount':50.0,'created_at':'2025-12-21T14:20:00Z'},
    {'id':3,'user_id':103,'status':'pending','amount':200.456,'created_at':'2025-12-22T09:15:00Z'}
]
print('Sample input:')
for o in orders: print(' ', o)

res = format_order_response(orders)
print('\nResult type:', type(res))
print('As dict keys:', list(res.keys()) if isinstance(res, dict) else 'N/A')
print('\nOrders returned:')
for o in res: print(' ', o)

print('\nTotalAmount:', res.get('totalAmount'))

print('\nEmpty input ->', format_order_response([]))
print('None input ->', format_order_response(None))
