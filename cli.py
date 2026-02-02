"""Command-line interface for the trading bot."""

import os
import sys
from pathlib import Path

import click
from dotenv import load_dotenv

from bot import (
    BinanceClient,
    BinanceClientError,
    OrderManager,
    validate_order_params,
    ValidationError,
    setup_logger
)


# Load environment variables
load_dotenv(Path(__file__).parent / ".env")

# Setup logger
logger = setup_logger()


def get_api_credentials():
    """
    Get API credentials from environment variables.
    
    Returns:
        Tuple of (api_key, api_secret)
    
    Raises:
        SystemExit: If credentials are not found
    """
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        click.echo(
            click.style("ERROR: API credentials not found!", fg='red', bold=True)
        )
        click.echo("\nPlease set your credentials in a .env file:")
        click.echo("  BINANCE_API_KEY=your_api_key")
        click.echo("  BINANCE_API_SECRET=your_api_secret")
        click.echo("\nSee .env.example for reference.")
        sys.exit(1)
    
    return api_key, api_secret


def print_order_summary(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
):
    """Print order request summary."""
    click.echo("\n" + "=" * 60)
    click.echo(click.style("ORDER REQUEST SUMMARY", fg='cyan', bold=True))
    click.echo("=" * 60)
    click.echo(f"Symbol:      {click.style(symbol, fg='yellow')}")
    click.echo(f"Side:        {click.style(side, fg='green' if side == 'BUY' else 'red')}")
    click.echo(f"Type:        {click.style(order_type, fg='blue')}")
    click.echo(f"Quantity:    {click.style(str(quantity), fg='white')}")
    if price:
        click.echo(f"Price:       {click.style(str(price), fg='white')}")
    click.echo("=" * 60 + "\n")


def print_order_response(response: dict):
    """Print order response details."""
    click.echo("\n" + "=" * 60)
    click.echo(click.style("ORDER RESPONSE", fg='green', bold=True))
    click.echo("=" * 60)
    
    # Extract key fields
    order_id = response.get('orderId', 'N/A')
    status = response.get('status', 'N/A')
    executed_qty = response.get('executedQty', 'N/A')
    avg_price = response.get('avgPrice', 'N/A')
    
    click.echo(f"Order ID:        {click.style(str(order_id), fg='yellow')}")
    click.echo(f"Status:          {click.style(status, fg='green')}")
    click.echo(f"Executed Qty:    {click.style(str(executed_qty), fg='white')}")
    click.echo(f"Average Price:   {click.style(str(avg_price), fg='white')}")
    
    # Additional details
    if response.get('updateTime'):
        click.echo(f"Update Time:     {response.get('updateTime')}")
    
    click.echo("=" * 60 + "\n")


@click.group()
def cli():
    """Binance Futures Testnet Trading Bot - Place and manage orders easily."""
    pass


@cli.command()
@click.option('--symbol', '-s', required=True, help='Trading pair symbol (e.g., BTCUSDT)')
@click.option('--side', '-d', required=True, type=click.Choice(['BUY', 'SELL'], case_sensitive=False), help='Order side')
@click.option('--type', '-t', 'order_type', required=True, type=click.Choice(['MARKET', 'LIMIT'], case_sensitive=False), help='Order type')
@click.option('--quantity', '-q', required=True, help='Order quantity')
@click.option('--price', '-p', help='Limit price (required for LIMIT orders)')
@click.option('--confirm/--no-confirm', default=True, help='Ask for confirmation before placing order')
def place(symbol, side, order_type, quantity, price, confirm):
    """
    Place a new order on Binance Futures Testnet.
    
    Examples:
    
      # Place a market buy order
      python cli.py place -s BTCUSDT -d BUY -t MARKET -q 0.001
    
      # Place a limit sell order
      python cli.py place -s ETHUSDT -d SELL -t LIMIT -q 0.01 -p 2000
    """
    try:
        # Validate inputs
        logger.info("Validating order parameters")
        symbol, side, order_type, quantity, price = validate_order_params(
            symbol, side, order_type, quantity, price
        )
        
        # Print summary
        print_order_summary(symbol, side, order_type, quantity, price)
        
        # Confirmation
        if confirm:
            if not click.confirm(click.style("Do you want to proceed?", fg='yellow', bold=True)):
                click.echo(click.style("Order cancelled by user.", fg='red'))
                logger.info("Order cancelled by user")
                return
        
        # Get credentials and initialize client
        api_key, api_secret = get_api_credentials()
        client = BinanceClient(api_key, api_secret)
        
        # Test connectivity
        click.echo("Testing API connectivity...", nl=False)
        if not client.test_connectivity():
            click.echo(click.style(" FAILED", fg='red', bold=True))
            raise BinanceClientError("Failed to connect to Binance API")
        click.echo(click.style(" OK", fg='green', bold=True))
        
        # Place order
        order_manager = OrderManager(client)
        click.echo("\nPlacing order...", nl=False)
        response = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )
        click.echo(click.style(" SUCCESS", fg='green', bold=True))
        
        # Print response
        print_order_response(response)
        
        # Success message
        click.echo(click.style("✓ Order placed successfully!", fg='green', bold=True))
        click.echo(f"\nCheck logs at: {Path('logs/trading_bot.log').absolute()}")
        
    except ValidationError as e:
        click.echo(click.style(f"\n✗ Validation Error: {e}", fg='red', bold=True))
        logger.error(f"Validation error: {e}")
        sys.exit(1)
    except BinanceClientError as e:
        click.echo(click.style(f"\n✗ API Error: {e}", fg='red', bold=True))
        logger.error(f"API error: {e}")
        sys.exit(1)
    except Exception as e:
        click.echo(click.style(f"\n✗ Unexpected Error: {e}", fg='red', bold=True))
        logger.exception("Unexpected error occurred")
        sys.exit(1)


@cli.command()
def test():
    """Test API connectivity and credentials."""
    try:
        click.echo("Testing Binance Futures Testnet connection...\n")
        
        # Get credentials
        api_key, api_secret = get_api_credentials()
        click.echo(click.style("✓ API credentials loaded", fg='green'))
        
        # Initialize client
        client = BinanceClient(api_key, api_secret)
        click.echo(click.style("✓ Client initialized", fg='green'))
        
        # Test connectivity
        click.echo("\nTesting API endpoint...", nl=False)
        if not client.test_connectivity():
            click.echo(click.style(" FAILED", fg='red', bold=True))
            raise BinanceClientError("Failed to connect to Binance API")
        click.echo(click.style(" OK", fg='green', bold=True))
        
        # Get exchange info
        click.echo("Fetching exchange info...", nl=False)
        info = client.get_exchange_info()
        click.echo(click.style(" OK", fg='green', bold=True))
        
        # Get account balance
        click.echo("Fetching account balance...", nl=False)
        balance = client.get_account_balance()
        click.echo(click.style(" OK", fg='green', bold=True))
        
        click.echo("\n" + "=" * 60)
        click.echo(click.style("CONNECTION TEST SUCCESSFUL", fg='green', bold=True))
        click.echo("=" * 60)
        click.echo(f"\nExchange: {info.get('timezone', 'N/A')}")
        click.echo(f"Account Balance Retrieved: {len(balance)} assets")
        
    except Exception as e:
        click.echo(click.style(f"\n✗ Test Failed: {e}", fg='red', bold=True))
        logger.exception("Connection test failed")
        sys.exit(1)


@cli.command()
def version():
    """Show version information."""
    click.echo("Binance Futures Trading Bot")
    click.echo("Version: 1.0.0")
    click.echo("Python: " + sys.version.split()[0])


if __name__ == '__main__':
    cli()