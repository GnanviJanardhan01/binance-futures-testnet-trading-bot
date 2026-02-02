"""Unit tests for orders module."""

import pytest
from unittest.mock import Mock, patch

from bot.orders import OrderManager
from bot.client import BinanceClient, BinanceClientError


@pytest.fixture
def mock_client():
    """Create a mock BinanceClient."""
    client = Mock(spec=BinanceClient)
    return client


@pytest.fixture
def order_manager(mock_client):
    """Create OrderManager with mock client."""
    return OrderManager(mock_client)


class TestOrderManager:
    """Tests for OrderManager class."""
    
    def test_init(self, mock_client):
        manager = OrderManager(mock_client)
        assert manager.client == mock_client
    
    def test_place_market_order_success(self, order_manager, mock_client):
        # Mock successful order response
        mock_response = {
            "orderId": 12345,
            "symbol": "BTCUSDT",
            "status": "FILLED",
            "executedQty": "0.001",
            "avgPrice": "50000"
        }
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.place_market_order("BTCUSDT", "BUY", 0.001)
        
        assert result == mock_response
        mock_client._send_request.assert_called_once()
        call_args = mock_client._send_request.call_args
        assert call_args[0][0] == "POST"
        assert call_args[0][1] == "/fapi/v1/order"
        assert call_args[1]["params"]["symbol"] == "BTCUSDT"
        assert call_args[1]["params"]["side"] == "BUY"
        assert call_args[1]["params"]["type"] == "MARKET"
        assert call_args[1]["signed"] is True
    
    def test_place_market_order_failure(self, order_manager, mock_client):
        # Mock API error
        mock_client._send_request.side_effect = BinanceClientError("Insufficient balance")
        
        with pytest.raises(BinanceClientError, match="Insufficient balance"):
            order_manager.place_market_order("BTCUSDT", "BUY", 0.001)
    
    def test_place_limit_order_success(self, order_manager, mock_client):
        # Mock successful order response
        mock_response = {
            "orderId": 67890,
            "symbol": "ETHUSDT",
            "status": "NEW",
            "executedQty": "0",
            "price": "2000"
        }
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.place_limit_order("ETHUSDT", "SELL", 0.1, 2000.0)
        
        assert result == mock_response
        mock_client._send_request.assert_called_once()
        call_args = mock_client._send_request.call_args
        assert call_args[1]["params"]["symbol"] == "ETHUSDT"
        assert call_args[1]["params"]["side"] == "SELL"
        assert call_args[1]["params"]["type"] == "LIMIT"
        assert call_args[1]["params"]["price"] == "2000.0"
        assert call_args[1]["params"]["timeInForce"] == "GTC"
    
    def test_place_limit_order_with_custom_tif(self, order_manager, mock_client):
        mock_response = {"orderId": 111}
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.place_limit_order(
            "BTCUSDT", "BUY", 0.001, 50000.0, time_in_force="IOC"
        )
        
        call_args = mock_client._send_request.call_args
        assert call_args[1]["params"]["timeInForce"] == "IOC"
    
    def test_place_order_market(self, order_manager, mock_client):
        mock_response = {"orderId": 123}
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.place_order("BTCUSDT", "BUY", "MARKET", 0.001)
        
        assert result == mock_response
    
    def test_place_order_limit(self, order_manager, mock_client):
        mock_response = {"orderId": 456}
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.place_order("ETHUSDT", "SELL", "LIMIT", 0.1, 2000.0)
        
        assert result == mock_response
    
    def test_place_order_limit_without_price(self, order_manager):
        with pytest.raises(ValueError, match="Price is required for LIMIT orders"):
            order_manager.place_order("BTCUSDT", "BUY", "LIMIT", 0.001)
    
    def test_place_order_invalid_type(self, order_manager):
        with pytest.raises(ValueError, match="Unsupported order type"):
            order_manager.place_order("BTCUSDT", "BUY", "STOP", 0.001)
    
    def test_get_order(self, order_manager, mock_client):
        mock_response = {
            "orderId": 12345,
            "symbol": "BTCUSDT",
            "status": "FILLED"
        }
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.get_order("BTCUSDT", 12345)
        
        assert result == mock_response
        mock_client._send_request.assert_called_once()
        call_args = mock_client._send_request.call_args
        assert call_args[0][0] == "GET"
        assert call_args[0][1] == "/fapi/v1/order"
        assert call_args[1]["params"]["symbol"] == "BTCUSDT"
        assert call_args[1]["params"]["orderId"] == 12345
    
    def test_cancel_order(self, order_manager, mock_client):
        mock_response = {
            "orderId": 12345,
            "status": "CANCELED"
        }
        mock_client._send_request.return_value = mock_response
        
        result = order_manager.cancel_order("BTCUSDT", 12345)
        
        assert result == mock_response
        mock_client._send_request.assert_called_once()
        call_args = mock_client._send_request.call_args
        assert call_args[0][0] == "DELETE"
        assert call_args[0][1] == "/fapi/v1/order"