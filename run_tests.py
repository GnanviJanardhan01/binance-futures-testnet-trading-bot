#!/usr/bin/env python3
"""
Simple test runner to demonstrate functionality without pytest.
Run: python run_tests.py
"""

import sys
from pathlib import Path

# Add bot module to path
sys.path.insert(0, str(Path(__file__).parent))

print("=" * 70)
print("TRADING BOT - MANUAL TEST DEMONSTRATION")
print("=" * 70)
print()

# Test 1: Validators
print("TEST 1: Input Validation")
print("-" * 70)
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    ValidationError
)

test_cases = [
    ("validate_symbol('BTCUSDT')", lambda: validate_symbol('BTCUSDT'), "BTCUSDT"),
    ("validate_symbol('btcusdt')", lambda: validate_symbol('btcusdt'), "BTCUSDT"),
    ("validate_side('BUY')", lambda: validate_side('BUY'), "BUY"),
    ("validate_side('sell')", lambda: validate_side('sell'), "SELL"),
    ("validate_order_type('MARKET')", lambda: validate_order_type('MARKET'), "MARKET"),
    ("validate_order_type('limit')", lambda: validate_order_type('limit'), "LIMIT"),
    ("validate_quantity('0.001')", lambda: validate_quantity('0.001'), 0.001),
    ("validate_price('50000')", lambda: validate_price('50000'), 50000.0),
]

passed = 0
failed = 0

for test_name, test_func, expected in test_cases:
    try:
        result = test_func()
        if result == expected:
            print(f"✓ {test_name} = {result}")
            passed += 1
        else:
            print(f"✗ {test_name}: Expected {expected}, got {result}")
            failed += 1
    except Exception as e:
        print(f"✗ {test_name}: {e}")
        failed += 1

print()

# Test error cases
print("TEST 2: Validation Error Handling")
print("-" * 70)

error_cases = [
    ("validate_symbol('')", lambda: validate_symbol(''), "empty"),
    ("validate_symbol('BTCUSD')", lambda: validate_symbol('BTCUSD'), "no USDT"),
    ("validate_side('LONG')", lambda: validate_side('LONG'), "invalid side"),
    ("validate_quantity('0')", lambda: validate_quantity('0'), "zero quantity"),
    ("validate_quantity('-1')", lambda: validate_quantity('-1'), "negative"),
    ("validate_price('abc')", lambda: validate_price('abc'), "invalid format"),
]

for test_name, test_func, expected_error in error_cases:
    try:
        result = test_func()
        print(f"✗ {test_name}: Should have raised ValidationError")
        failed += 1
    except ValidationError as e:
        print(f"✓ {test_name}: Correctly raised ValidationError")
        passed += 1
    except Exception as e:
        print(f"✗ {test_name}: Wrong exception type: {type(e).__name__}")
        failed += 1

print()

# Test 3: Client initialization
print("TEST 3: Client Initialization")
print("-" * 70)

from bot.client import BinanceClient, BinanceClientError

try:
    # Should work with valid credentials
    client = BinanceClient("test_key", "test_secret")
    print(f"✓ BinanceClient initialized with valid credentials")
    print(f"  - API Key set: {bool(client.api_key)}")
    print(f"  - API Secret set: {bool(client.api_secret)}")
    print(f"  - Headers configured: {'X-MBX-APIKEY' in client.session.headers}")
    passed += 3
except Exception as e:
    print(f"✗ Client initialization failed: {e}")
    failed += 3

# Test empty credentials
try:
    client = BinanceClient("", "secret")
    print(f"✗ Should have rejected empty API key")
    failed += 1
except ValueError as e:
    print(f"✓ Correctly rejected empty API key")
    passed += 1

try:
    client = BinanceClient("key", "")
    print(f"✗ Should have rejected empty API secret")
    failed += 1
except ValueError as e:
    print(f"✓ Correctly rejected empty API secret")
    passed += 1

print()

# Test 4: Signature generation
print("TEST 4: Signature Generation")
print("-" * 70)

try:
    client = BinanceClient("test_key", "test_secret")
    params = {"symbol": "BTCUSDT", "side": "BUY"}
    signature = client._generate_signature(params)
    
    if isinstance(signature, str) and len(signature) == 64:
        print(f"✓ Signature generated correctly")
        print(f"  - Type: {type(signature).__name__}")
        print(f"  - Length: {len(signature)} (expected: 64)")
        print(f"  - Sample: {signature[:16]}...")
        passed += 1
    else:
        print(f"✗ Invalid signature format")
        failed += 1
except Exception as e:
    print(f"✗ Signature generation failed: {e}")
    failed += 1

print()

# Test 5: OrderManager
print("TEST 5: OrderManager Initialization")
print("-" * 70)

from bot.orders import OrderManager
from unittest.mock import Mock

try:
    mock_client = Mock(spec=BinanceClient)
    order_manager = OrderManager(mock_client)
    
    print(f"✓ OrderManager initialized successfully")
    print(f"  - Client attached: {order_manager.client is not None}")
    print(f"  - Logger configured: {order_manager.logger is not None}")
    passed += 2
except Exception as e:
    print(f"✗ OrderManager initialization failed: {e}")
    failed += 2

print()

# Summary
print("=" * 70)
print("TEST SUMMARY")
print("=" * 70)
print(f"Total Tests: {passed + failed}")
print(f"✓ Passed: {passed}")
print(f"✗ Failed: {failed}")
print()

if failed == 0:
    print("🎉 ALL TESTS PASSED!")
    sys.exit(0)
else:
    print(f"⚠️  {failed} test(s) failed")
    sys.exit(1)