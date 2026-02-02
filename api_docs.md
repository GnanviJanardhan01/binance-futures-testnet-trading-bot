# API Documentation

## Overview

This document provides detailed information about the trading bot's internal API and modules.

## Modules

### bot.client

The `client` module provides a wrapper around the Binance Futures API.

#### BinanceClient

Main client class for interacting with Binance Futures Testnet.

**Initialization:**

```python
from bot.client import BinanceClient

client = BinanceClient(api_key="your_key", api_secret="your_secret")
```

**Methods:**

- `test_connectivity() -> bool`
  - Tests API connectivity
  - Returns: True if successful, False otherwise

- `get_exchange_info(symbol: Optional[str] = None) -> Dict`
  - Gets exchange information
  - Parameters:
    - `symbol`: Optional specific symbol
  - Returns: Exchange info dictionary

- `get_account_balance() -> Dict`
  - Gets account balance
  - Returns: Balance information

- `_send_request(method: str, endpoint: str, params: Optional[Dict] = None, signed: bool = False) -> Dict`
  - Internal method to send HTTP requests
  - Parameters:
    - `method`: HTTP method (GET, POST, DELETE)
    - `endpoint`: API endpoint
    - `params`: Request parameters
    - `signed`: Whether to sign the request
  - Returns: API response

**Exceptions:**

- `BinanceClientError`: Raised when API requests fail

### bot.orders

The `orders` module handles order placement logic.

#### OrderManager

Manages order placement on Binance Futures.

**Initialization:**

```python
from bot.orders import OrderManager

order_manager = OrderManager(client)
```

**Methods:**

- `place_market_order(symbol: str, side: str, quantity: float) -> Dict`
  - Places a market order
  - Parameters:
    - `symbol`: Trading pair (e.g., "BTCUSDT")
    - `side`: "BUY" or "SELL"
    - `quantity`: Order quantity
  - Returns: Order response

- `place_limit_order(symbol: str, side: str, quantity: float, price: float, time_in_force: str = "GTC") -> Dict`
  - Places a limit order
  - Parameters:
    - `symbol`: Trading pair
    - `side`: "BUY" or "SELL"
    - `quantity`: Order quantity
    - `price`: Limit price
    - `time_in_force`: Time in force (GTC, IOC, FOK)
  - Returns: Order response

- `place_order(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None) -> Dict`
  - Places an order (market or limit)
  - Parameters:
    - `symbol`: Trading pair
    - `side`: "BUY" or "SELL"
    - `order_type`: "MARKET" or "LIMIT"
    - `quantity`: Order quantity
    - `price`: Limit price (required for LIMIT)
  - Returns: Order response

- `get_order(symbol: str, order_id: int) -> Dict`
  - Gets order information
  - Parameters:
    - `symbol`: Trading pair
    - `order_id`: Order ID
  - Returns: Order information

- `cancel_order(symbol: str, order_id: int) -> Dict`
  - Cancels an order
  - Parameters:
    - `symbol`: Trading pair
    - `order_id`: Order ID
  - Returns: Cancellation response

### bot.validators

The `validators` module provides input validation functions.

**Functions:**

- `validate_symbol(symbol: str) -> str`
  - Validates trading symbol
  - Raises: `ValidationError` if invalid

- `validate_side(side: str) -> str`
  - Validates order side
  - Raises: `ValidationError` if invalid

- `validate_order_type(order_type: str) -> str`
  - Validates order type
  - Raises: `ValidationError` if invalid

- `validate_quantity(quantity: str) -> float`
  - Validates order quantity
  - Raises: `ValidationError` if invalid

- `validate_price(price: str) -> float`
  - Validates order price
  - Raises: `ValidationError` if invalid

- `validate_order_params(symbol: str, side: str, order_type: str, quantity: str, price: str = None) -> Tuple`
  - Validates all order parameters
  - Returns: Tuple of validated parameters
  - Raises: `ValidationError` if any parameter is invalid

**Exceptions:**

- `ValidationError`: Raised when validation fails

### bot.logging_config

The `logging_config` module provides logging configuration.

**Functions:**

- `setup_logger(name: str = "trading_bot", log_level: str = "INFO") -> logging.Logger`
  - Configures and returns a logger
  - Parameters:
    - `name`: Logger name
    - `log_level`: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
  - Returns: Configured logger instance

## Usage Examples

### Example 1: Basic Order Placement

```python
from bot import BinanceClient, OrderManager

# Initialize client
client = BinanceClient("api_key", "api_secret")

# Test connection
if client.test_connectivity():
    print("Connected!")

# Create order manager
order_manager = OrderManager(client)

# Place market order
response = order_manager.place_market_order(
    symbol="BTCUSDT",
    side="BUY",
    quantity=0.001
)

print(f"Order ID: {response['orderId']}")
print(f"Status: {response['status']}")
```

### Example 2: With Validation

```python
from bot import validate_order_params, BinanceClient, OrderManager, ValidationError

try:
    # Validate inputs
    symbol, side, order_type, quantity, price = validate_order_params(
        symbol="BTCUSDT",
        side="BUY",
        order_type="LIMIT",
        quantity="0.001",
        price="50000"
    )

    # Initialize and place order
    client = BinanceClient("api_key", "api_secret")
    order_manager = OrderManager(client)

    response = order_manager.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

except ValidationError as e:
    print(f"Validation error: {e}")
except BinanceClientError as e:
    print(f"API error: {e}")
```

### Example 3: Custom Logging

```python
from bot import setup_logger

# Setup logger with DEBUG level
logger = setup_logger("my_bot", "DEBUG")

# Use logger
logger.info("Bot started")
logger.debug("Debug information")
logger.error("Error occurred")
```

## Error Handling

### Common Errors

1. **ValidationError**
   - Cause: Invalid input parameters
   - Solution: Check parameter format and values

2. **BinanceClientError**
   - Cause: API request failed
   - Solution: Check error message, API credentials, and network

3. **ValueError**
   - Cause: Missing required parameters
   - Solution: Provide all required parameters

### Error Response Format

API errors follow this format:

```json
{
  "code": -1000,
  "msg": "Error message description"
}
```

## Rate Limits

Binance API rate limits:

- Order endpoints: Weight-based limits
- Request frequency: 1200 requests/minute
- Order placement: Up to 300 orders per 10 seconds

The client automatically handles timestamp and signature generation.

## Best Practices

1. **Always validate inputs** before placing orders
2. **Handle exceptions** properly in production code
3. **Log all operations** for debugging
4. **Test on testnet** before real trading
5. **Monitor rate limits** to avoid bans
6. **Use environment variables** for credentials

## Additional Resources

- [Binance Futures API Documentation](https://binance-docs.github.io/apidocs/futures/en/)
- [REST API Endpoints](https://testnet.binancefuture.com/fapi/v1/exchangeInfo)
- Project README.md
- QUICKSTART.md
