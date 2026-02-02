"""Binance Futures Testnet API client using direct REST calls."""

import hashlib
import hmac
import time
from typing import Dict, Any, Optional
from urllib.parse import urlencode

import requests

from .logging_config import setup_logger


class BinanceClientError(Exception):
    """Custom exception for Binance API errors."""
    pass


class BinanceClient:
    """
    Binance Futures Testnet API client.
    
    Uses direct REST API calls with proper authentication.
    """
    
    BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize Binance client.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
        """
        if not api_key or not api_secret:
            raise ValueError("API key and secret are required")
        
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            'X-MBX-APIKEY': self.api_key,
            'Content-Type': 'application/json'
        })
        self.logger = setup_logger()
        self.time_offset = 0 
        try:
            server_time = self._get_server_time()
            local_time = int(time.time() * 1000)
            self.time_offset = server_time - local_time
        except Exception:
            pass

    
    def _generate_signature(self, params: Dict[str, Any]) -> str:
        """
        Generate HMAC SHA256 signature for API request.
        
        Args:
            params: Request parameters
        
        Returns:
            Hex signature string
        """
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        return signature
    
    def _send_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False
    ) -> Dict[str, Any]:
        """
        Send HTTP request to Binance API.
        
        Args:
            method: HTTP method (GET, POST, DELETE)
            endpoint: API endpoint
            params: Request parameters
            signed: Whether to sign the request
        
        Returns:
            API response as dictionary
        
        Raises:
            BinanceClientError: If API request fails
        """
        url = f"{self.BASE_URL}{endpoint}"
        params = params or {}
        
        if signed:
            params['timestamp'] = int(time.time() * 1000 + self.time_offset)
            params['signature'] = self._generate_signature(params)
        
        self.logger.debug(f"Sending {method} request to {endpoint}")
        self.logger.debug(f"Parameters: {params}")
        
        try:
            if method == "GET":
                response = self.session.get(url, params=params, timeout=30)
            elif method == "POST":
                response = self.session.post(url, params=params, timeout=30)
            elif method == "DELETE":
                response = self.session.delete(url, params=params, timeout=30)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
            
            self.logger.debug(f"Response status: {response.status_code}")
            self.logger.debug(f"Response body: {response.text}")
            
            # Parse response
            data = response.json()
            
            # Check for errors
            if response.status_code != 200:
                error_msg = data.get('msg', 'Unknown error')
                error_code = data.get('code', 'N/A')
                raise BinanceClientError(
                    f"API Error (Code: {error_code}): {error_msg}"
                )
            
            return data
            
        except requests.exceptions.Timeout:
            self.logger.error("Request timeout")
            raise BinanceClientError("Request timeout. Please try again.")
        except requests.exceptions.ConnectionError:
            self.logger.error("Connection error")
            raise BinanceClientError(
                "Connection error. Please check your internet connection."
            )
        except requests.exceptions.RequestException as e:
            self.logger.error(f"Request failed: {e}")
            raise BinanceClientError(f"Request failed: {str(e)}")
        except ValueError as e:
            self.logger.error(f"Failed to parse JSON response: {e}")
            raise BinanceClientError("Invalid response from server")
    
    def get_exchange_info(self, symbol: Optional[str] = None) -> Dict[str, Any]:
        """
        Get exchange information.
        
        Args:
            symbol: Optional specific symbol to get info for
        
        Returns:
            Exchange information
        """
        params = {}
        if symbol:
            params['symbol'] = symbol
        
        self.logger.info(f"Fetching exchange info for {symbol or 'all symbols'}")
        return self._send_request("GET", "/fapi/v1/exchangeInfo", params)
    
    def get_account_balance(self) -> Dict[str, Any]:
        """
        Get account balance.
        
        Returns:
            Account balance information
        """
        self.logger.info("Fetching account balance")
        return self._send_request("GET", "/fapi/v2/balance", signed=True)
    
    def test_connectivity(self) -> bool:
        """
        Test API connectivity.
        
        Returns:
            True if connection successful
        """
        try:
            self._send_request("GET", "/fapi/v1/ping")
            self.logger.info("API connectivity test successful")
            return True
        except Exception as e:
            self.logger.error(f"API connectivity test failed: {e}")
            return False
    
    def _get_server_time(self):
        res = self._send_request("GET", "/fapi/v1/time", signed=False)
        return res["serverTime"]
