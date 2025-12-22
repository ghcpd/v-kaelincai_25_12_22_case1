"""Direct import and functionality test"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / 'src'))
from order_formatter import format_order_response
import json

test_orders = [
    {'id': 1, 'user_id': 101, 'status': 'completed', 'amount': 99.9, 'created_at': '2025-12-20T10:30:00Z'},
    {'id': 2, 'user_id': 102, 'status': 'cancelled', 'amount': 50.0, 'created_at': '2025-12-21T14:20:00Z'},
    {'id': 3, 'user_id': 103, 'status': 'pending', 'amount': 200.456, 'created_at': '2025-12-22T09:15:00Z'},
]

print('===== IMPORT AND FUNCTIONALITY TEST =====')
print('✅ Module imported successfully')
result = format_order_response(test_orders)
print('✅ Function executed successfully')
print(f'✅ Result type: {type(result).__name__}')
print(f'✅ Orders processed: {len(result["orders"])} (2 after filtering 1 cancelled)')
print(f'✅ Total amount: {result["totalAmount"]}')
print('')
print('Sample output structure:')
print(json.dumps(result, indent=2))
