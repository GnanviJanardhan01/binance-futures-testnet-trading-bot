# Binance Futures Trading Bot

A professional Python trading bot for Binance Futures Testnet (USDT-M) with clean architecture, comprehensive logging, and robust error handling.

## Features

- ✅ Place **Market** and **Limit** orders on Binance Futures Testnet
- ✅ Support for both **BUY** and **SELL** sides
- ✅ Clean CLI interface with colored output and confirmations
- ✅ Structured code with separation of concerns
- ✅ Comprehensive input validation
- ✅ Detailed logging to file
- ✅ Robust error handling for API and network failures
- ✅ Direct REST API calls (no external trading libraries)
- ✅ Full unit test coverage

## Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py          # Package initialization
│   ├── client.py            # Binance API client wrapper
│   ├── orders.py            # Order placement logic
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging configuration
├── tests/
│   ├── __init__.py
│   ├── test_client.py       # Client tests
│   ├── test_orders.py       # Order management tests
│   └── test_validators.py  # Validation tests
├── logs/                     # Log files (auto-created)
├── cli.py                    # CLI entry point
├── requirements.txt          # Python dependencies
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore file
├── pytest.ini               # Pytest configuration
└── README.md                # This file
```

## Prerequisites

- Python 3.8 or higher
- Binance Futures Testnet account with API credentials

## Setup

### 1. Clone or Download the Repository

```bash
# If using git
git clone <repository-url>
cd trading_bot

# Or extract the zip file and navigate to the folder
```

### 2. Create Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Binance Futures Testnet API Credentials

1. Visit [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Register/Login with your email
3. Generate API Key and Secret from the dashboard
4. Copy your API Key and Secret

### 5. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your credentials
# Use your favorite text editor:
nano .env
# or
vim .env
# or open with any text editor
```

**.env file should look like:**

```
BINANCE_API_KEY=your_actual_api_key_here
BINANCE_API_SECRET=your_actual_api_secret_here
```

⚠️ **Important:** Never commit your `.env` file to version control!

## Usage

### Test Connection

Before placing orders, test your API credentials:

```bash
python cli.py test
```

Expected output:

```
Testing Binance Futures Testnet connection...

✓ API credentials loaded
✓ Client initialized

Testing API endpoint... OK
Fetching exchange info... OK
Fetching account balance... OK

============================================================
CONNECTION TEST SUCCESSFUL
============================================================

Exchange: UTC
Account Balance Retrieved: X assets
```

### Place Orders

#### Market Order Examples

**Buy Order:**

```bash
python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001
```

**Sell Order:**

```bash
python cli.py place -s ETHUSDT -d SELL -t MARKET -q 0.01
```

#### Limit Order Examples

**Buy Limit Order:**

```bash
python cli.py place -s BTCUSDT -d BUY -t LIMIT -q 0.001 -p 45000
```

**Sell Limit Order:**

```bash
python cli.py place -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2500
```

#### Skip Confirmation Prompt

Use `--no-confirm` flag to skip the confirmation:

```bash
python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001 --no-confirm
```

### Command Reference

```bash
# Show help
python cli.py --help
python cli.py place --help

# Test connection
python cli.py test

# Show version
python cli.py version

# Place order with options:
python cli.py place \
  --symbol BTCUSDT \      # or -s (required)
  --side BUY \            # or -d (required, BUY/SELL)
  --type MARKET \         # or -t (required, MARKET/LIMIT)
  --quantity 0.001 \      # or -q (required)
  --price 50000           # or -p (required for LIMIT orders only)
```

## Understanding the Output

### Order Summary

Shows your order details before submission:

```
============================================================
ORDER REQUEST SUMMARY
============================================================
Symbol:      BTCUSDT
Side:        BUY
Type:        MARKET
Quantity:    0.001
============================================================
```

### Order Response

Shows the result from Binance API:

```
============================================================
ORDER RESPONSE
============================================================
Order ID:        123456789
Status:          FILLED
Executed Qty:    0.001
Average Price:   50000.0
Update Time:     1706745600000
============================================================

✓ Order placed successfully!
```

## Logs

All operations are logged to `logs/trading_bot.log` with:

- Timestamp
- Log level (DEBUG, INFO, WARNING, ERROR)
- Detailed API requests and responses
- Error messages and stack traces

**View logs:**

```bash
# View recent logs
tail -f logs/trading_bot.log

# View all logs
cat logs/trading_bot.log

# Search for specific order
grep "Order ID" logs/trading_bot.log
```

## Running Tests

The project includes comprehensive unit tests.

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_validators.py

# Run with coverage report
pytest --cov=bot --cov-report=html
```

Expected output:

```
============================= test session starts ==============================
collected 40 items

tests/test_client.py ............                                         [ 30%]
tests/test_orders.py ..........                                           [ 55%]
tests/test_validators.py ..................                               [100%]

============================== 40 passed in 0.50s ===============================
```

## Error Handling

The bot handles various error scenarios:

### Validation Errors

```
✗ Validation Error: Symbol must end with USDT for USDT-M futures
```

### API Errors

```
✗ API Error (Code: -1021): Timestamp for this request was 1000ms ahead of the server's time
```

### Network Errors

```
✗ Connection error. Please check your internet connection.
```

### Missing Credentials

```
ERROR: API credentials not found!

Please set your credentials in a .env file:
  BINANCE_API_KEY=your_api_key
  BINANCE_API_SECRET=your_api_secret
```

## Common Issues & Solutions

### Issue: "API credentials not found"

**Solution:** Make sure you have created a `.env` file with your credentials. The file should be in the same directory as `cli.py`.

### Issue: "Signature verification failed"

**Solution:**

- Check that your API key and secret are correct
- Ensure there are no extra spaces in your `.env` file
- Verify your system time is synchronized (important for signature generation)

### Issue: "Symbol is not supported"

**Solution:** Make sure you're using a valid USDT-M futures symbol. Check available symbols on the Binance Futures Testnet.

### Issue: Import errors when running tests

**Solution:** Make sure you've activated the virtual environment and installed all dependencies.

## Assumptions

1. **Testnet Environment:** The bot is configured for Binance Futures Testnet only. Do not use production API credentials.

2. **USDT-M Futures:** The bot only supports USDT-margined futures contracts (symbols must end with "USDT").

3. **Time in Force:** Limit orders default to GTC (Good Till Cancel). This can be modified in the code if needed.

4. **Position Mode:** The bot assumes the default position mode configured in your Binance account (One-way or Hedge mode).

5. **Internet Connection:** Stable internet connection required for API calls.

6. **System Time:** System clock should be synchronized for signature generation.

## Security Best Practices

1. ✅ Never commit `.env` file to version control
2. ✅ Use testnet credentials only - never production keys
3. ✅ Restrict API key permissions to trading only (no withdrawal)
4. ✅ Regularly rotate API keys
5. ✅ Keep dependencies updated: `pip install --upgrade -r requirements.txt`

## API Rate Limits

Binance API has rate limits:

- Order placement: 1200 requests per minute
- API weight limits per endpoint

The bot logs all requests, helping you monitor usage.

## Development

### Adding New Features

The modular structure makes it easy to extend:

1. **New order types:** Add methods to `bot/orders.py`
2. **New validations:** Add functions to `bot/validators.py`
3. **New CLI commands:** Add commands in `cli.py`
4. **Tests:** Add corresponding tests in `tests/`

### Code Style

The project follows:

- PEP 8 style guide
- Type hints for better code clarity
- Comprehensive docstrings
- Descriptive variable names

## Support

For issues or questions:

1. Check the logs in `logs/trading_bot.log`
2. Review error messages carefully
3. Ensure API credentials are correct
4. Verify internet connectivity

## Disclaimer

⚠️ **Important:** This bot is for educational and testing purposes only. Use at your own risk. The authors are not responsible for any financial losses incurred while using this software.

- Only use with Binance Futures **Testnet**
- Never use production API credentials
- Understand the risks of automated trading
- Test thoroughly before any real usage

## License

This project is open source and available for educational purposes.

---

**Happy Trading! 🚀**

For questions or contributions, please open an issue or submit a pull request.
