"""Unit tests for client module."""

import pytest
from unittest.mock import Mock, patch, MagicMock
import requests

from bot.client import BinanceClient, BinanceClientError


class TestBinanceClient:
    """Tests for BinanceClient class."""
    
    def test_init_with_valid_credentials(self):
        client = BinanceClient("test_key", "test_secret")
        assert client.api_key == "test_key"
        assert client.api_secret == "test_secret"
        assert "X-MBX-APIKEY" in client.session.headers
    
    def test_init_without_api_key(self):
        with pytest.raises(ValueError, match="API key and secret are required"):
            BinanceClient("", "test_secret")
    
    def test_init_without_api_secret(self):
        with pytest.raises(ValueError, match="API key and secret are required"):
            BinanceClient("test_key", "")
    
    def test_generate_signature(self):
        client = BinanceClient("test_key", "test_secret")
        params = {"symbol": "BTCUSDT", "side": "BUY"}
        signature = client._generate_signature(params)
        assert isinstance(signature, str)
        assert len(signature) == 64  # SHA256 hex digest length
    
    @patch('bot.client.requests.Session.get')
    def test_send_request_success(self, mock_get):
        # Mock successful response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"success": True}
        mock_get.return_value = mock_response
        
        client = BinanceClient("test_key", "test_secret")
        result = client._send_request("GET", "/fapi/v1/ping")
        
        assert result == {"success": True}
        mock_get.assert_called_once()
    
    @patch('bot.client.requests.Session.get')
    def test_send_request_api_error(self, mock_get):
        # Mock error response
        mock_response = Mock()
        mock_response.status_code = 400
        mock_response.json.return_value = {"code": -1000, "msg": "Invalid parameters"}
        mock_get.return_value = mock_response
        
        client = BinanceClient("test_key", "test_secret")
        
        with pytest.raises(BinanceClientError, match="Invalid parameters"):
            client._send_request("GET", "/fapi/v1/exchangeInfo")
    
    @patch('bot.client.requests.Session.get')
    def test_send_request_timeout(self, mock_get):
        # Mock timeout
        mock_get.side_effect = requests.exceptions.Timeout()
        
        client = BinanceClient("test_key", "test_secret")
        
        with pytest.raises(BinanceClientError, match="Request timeout"):
            client._send_request("GET", "/fapi/v1/ping")
    
    @patch('bot.client.requests.Session.get')
    def test_send_request_connection_error(self, mock_get):
        # Mock connection error
        mock_get.side_effect = requests.exceptions.ConnectionError()
        
        client = BinanceClient("test_key", "test_secret")
        
        with pytest.raises(BinanceClientError, match="Connection error"):
            client._send_request("GET", "/fapi/v1/ping")
    
    @patch('bot.client.requests.Session.post')
    def test_send_request_with_signature(self, mock_post):
        # Mock successful response
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"orderId": 12345}
        mock_post.return_value = mock_response
        
        client = BinanceClient("test_key", "test_secret")
        result = client._send_request(
            "POST",
            "/fapi/v1/order",
            params={"symbol": "BTCUSDT"},
            signed=True
        )
        
        assert result == {"orderId": 12345}
        # Verify signature was added to params
        call_args = mock_post.call_args
        assert 'signature' in call_args[1]['params']
        assert 'timestamp' in call_args[1]['params']
    
    @patch.object(BinanceClient, '_send_request')
    def test_get_exchange_info(self, mock_send):
        mock_send.return_value = {"timezone": "UTC"}
        
        client = BinanceClient("test_key", "test_secret")
        result = client.get_exchange_info()
        
        assert result == {"timezone": "UTC"}
        mock_send.assert_called_once_with("GET", "/fapi/v1/exchangeInfo", {})
    
    @patch.object(BinanceClient, '_send_request')
    def test_get_exchange_info_with_symbol(self, mock_send):
        mock_send.return_value = {"symbol": "BTCUSDT"}
        
        client = BinanceClient("test_key", "test_secret")
        result = client.get_exchange_info("BTCUSDT")
        
        assert result == {"symbol": "BTCUSDT"}
        mock_send.assert_called_once_with(
            "GET",
            "/fapi/v1/exchangeInfo",
            {"symbol": "BTCUSDT"}
        )
    
    @patch.object(BinanceClient, '_send_request')
    def test_get_account_balance(self, mock_send):
        mock_send.return_value = [{"asset": "USDT", "balance": "1000"}]
        
        client = BinanceClient("test_key", "test_secret")
        result = client.get_account_balance()
        
        assert result == [{"asset": "USDT", "balance": "1000"}]
        mock_send.assert_called_once_with(
            "GET",
            "/fapi/v2/balance",
            signed=True
        )
    
    @patch.object(BinanceClient, '_send_request')
    def test_test_connectivity_success(self, mock_send):
        mock_send.return_value = {}
        
        client = BinanceClient("test_key", "test_secret")
        result = client.test_connectivity()
        
        assert result is True
        mock_send.assert_called_once_with("GET", "/fapi/v1/ping")
    
    @patch.object(BinanceClient, '_send_request')
    def test_test_connectivity_failure(self, mock_send):
        mock_send.side_effect = BinanceClientError("Connection failed")
        
        client = BinanceClient("test_key", "test_secret")
        result = client.test_connectivity()
        
        assert result is False