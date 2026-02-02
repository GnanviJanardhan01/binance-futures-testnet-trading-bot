# Quick Start Guide

Get up and running with the Binance Futures Trading Bot in 5 minutes!

## Step 1: Prerequisites

Make sure you have:

- ✅ Python 3.8 or higher installed
- ✅ Git installed (optional, for cloning)
- ✅ Binance Futures Testnet account

## Step 2: Get API Credentials

1. Go to [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Sign up or log in
3. Click on "API Keys" in the dashboard
4. Generate a new API key
5. Save both the **API Key** and **Secret Key** (you'll need these!)

⚠️ **Important:** These are TESTNET credentials. Never use real trading credentials!

## Step 3: Install the Bot

### Option A: Clone from GitHub

```bash
git clone <repository-url>
cd trading_bot
```

### Option B: Download ZIP

1. Download the ZIP file
2. Extract it
3. Open terminal/command prompt in the extracted folder

## Step 4: Set Up Environment

```bash
# Create virtual environment (recommended)
python -m venv venv

# Activate it
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Step 5: Configure Credentials

```bash
# Copy the example file
cp .env.example .env

# Edit .env and add your credentials
# Use any text editor
```

Your `.env` should look like:

```
BINANCE_API_KEY=your_actual_api_key_here
BINANCE_API_SECRET=your_actual_secret_here
```

## Step 6: Test Connection

```bash
python cli.py test
```

If you see ✓ marks, you're all set!

## Step 7: Place Your First Order

### Market Order (executes immediately)

```bash
python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001
```

### Limit Order (executes at specific price)

```bash
python cli.py place -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000
```

## Common Commands

```bash
# Help
python cli.py --help
python cli.py place --help

# Test connection
python cli.py test

# Market buy
python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001

# Limit sell
python cli.py place -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000

# Skip confirmation
python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001 --no-confirm
```

## Troubleshooting

### "API credentials not found"

- Make sure you created `.env` file (not `.env.example`)
- Check that API key and secret are correct
- No extra spaces or quotes in `.env`

### "Connection error"

- Check your internet connection
- Verify testnet is accessible: https://testnet.binancefuture.com
- Try again in a few seconds

### "Signature verification failed"

- Check your API secret is correct
- Make sure your system time is synchronized
- Regenerate API credentials if needed

### "Symbol not found"

- Use USDT-margined symbols (ends with USDT)
- Try BTCUSDT, ETHUSDT, BNBUSDT
- Check symbol exists on testnet

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- View logs in `logs/trading_bot.log`
- Run tests with `python run_tests.py`

## Need Help?

- Check the logs: `cat logs/trading_bot.log`
- Review error messages carefully
- Open an issue on GitHub
- Read the full README

---

Happy Trading! 🚀
