"""Trading bot package for Binance Futures Testnet."""

from .client import BinanceClient, BinanceClientError
from .orders import OrderManager
from .validators import validate_order_params, ValidationError
from .logging_config import setup_logger

__all__ = [
    'BinanceClient',
    'BinanceClientError',
    'OrderManager',
    'validate_order_params',
    'ValidationError',
    'setup_logger'
]