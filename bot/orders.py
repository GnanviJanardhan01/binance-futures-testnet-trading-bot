"""Order placement logic for Binance Futures."""

from typing import Dict, Any, Optional

from .client import BinanceClient, BinanceClientError
from .logging_config import setup_logger


class OrderManager:
    """Manages order placement on Binance Futures."""
    
    def __init__(self, client: BinanceClient):
        """
        Initialize OrderManager.
        
        Args:
            client: BinanceClient instance
        """
        self.client = client
        self.logger = setup_logger()
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
        
        Returns:
            Order response from API
        
        Raises:
            BinanceClientError: If order placement fails
        """
        params = {
            'symbol': symbol,
            'side': side,
            'type': 'MARKET',
            'quantity': str(quantity)
        }
        
        self.logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
        self.logger.debug(f"Order parameters: {params}")
        
        try:
            response = self.client._send_request(
                "POST",
                "/fapi/v1/order",
                params=params,
                signed=True
            )
            
            self.logger.info(
                f"Market order placed successfully. Order ID: {response.get('orderId')}"
            )
            return response
            
        except BinanceClientError as e:
            self.logger.error(f"Failed to place market order: {e}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            quantity: Order quantity
            price: Limit price
            time_in_force: Time in force (GTC, IOC, FOK). Default: GTC
        
        Returns:
            Order response from API
        
        Raises:
            BinanceClientError: If order placement fails
        """
        params = {
            'symbol': symbol,
            'side': side,
            'type': 'LIMIT',
            'quantity': str(quantity),
            'price': str(price),
            'timeInForce': time_in_force
        }
        
        self.logger.info(
            f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}"
        )
        self.logger.debug(f"Order parameters: {params}")
        
        try:
            response = self.client._send_request(
                "POST",
                "/fapi/v1/order",
                params=params,
                signed=True
            )
            
            self.logger.info(
                f"Limit order placed successfully. Order ID: {response.get('orderId')}"
            )
            return response
            
        except BinanceClientError as e:
            self.logger.error(f"Failed to place limit order: {e}")
            raise
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None
    ) -> Dict[str, Any]:
        """
        Place an order (market or limit).
        
        Args:
            symbol: Trading pair symbol (e.g., BTCUSDT)
            side: Order side (BUY or SELL)
            order_type: Order type (MARKET or LIMIT)
            quantity: Order quantity
            price: Limit price (required for LIMIT orders)
        
        Returns:
            Order response from API
        
        Raises:
            ValueError: If invalid parameters
            BinanceClientError: If order placement fails
        """
        if order_type == "MARKET":
            return self.place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            return self.place_limit_order(symbol, side, quantity, price)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")
    
    def get_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Get order information.
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID
        
        Returns:
            Order information
        """
        params = {
            'symbol': symbol,
            'orderId': order_id
        }
        
        self.logger.info(f"Fetching order {order_id} for {symbol}")
        return self.client._send_request(
            "GET",
            "/fapi/v1/order",
            params=params,
            signed=True
        )
    
    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        """
        Cancel an order.
        
        Args:
            symbol: Trading pair symbol
            order_id: Order ID to cancel
        
        Returns:
            Cancellation response
        """
        params = {
            'symbol': symbol,
            'orderId': order_id
        }
        
        self.logger.info(f"Cancelling order {order_id} for {symbol}")
        return self.client._send_request(
            "DELETE",
            "/fapi/v1/order",
            params=params,
            signed=True
        )