"""Unit tests for validators module."""

import pytest
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_order_params,
    ValidationError
)


class TestValidateSymbol:
    """Tests for validate_symbol function."""
    
    def test_valid_symbol(self):
        assert validate_symbol("BTCUSDT") == "BTCUSDT"
        assert validate_symbol("btcusdt") == "BTCUSDT"
        assert validate_symbol("ethusdt") == "ETHUSDT"
    
    def test_symbol_with_whitespace(self):
        assert validate_symbol("  BTCUSDT  ") == "BTCUSDT"
    
    def test_empty_symbol(self):
        with pytest.raises(ValidationError, match="Symbol cannot be empty"):
            validate_symbol("")
    
    def test_symbol_without_usdt(self):
        with pytest.raises(ValidationError, match="Symbol must end with USDT"):
            validate_symbol("BTCUSD")
    
    def test_short_symbol(self):
        with pytest.raises(ValidationError, match="Symbol is too short"):
            validate_symbol("USDT")
    
    def test_symbol_with_special_chars(self):
        with pytest.raises(ValidationError, match="alphanumeric"):
            validate_symbol("BTC-USDT")


class TestValidateSide:
    """Tests for validate_side function."""
    
    def test_valid_buy(self):
        assert validate_side("BUY") == "BUY"
        assert validate_side("buy") == "BUY"
    
    def test_valid_sell(self):
        assert validate_side("SELL") == "SELL"
        assert validate_side("sell") == "SELL"
    
    def test_side_with_whitespace(self):
        assert validate_side("  BUY  ") == "BUY"
    
    def test_invalid_side(self):
        with pytest.raises(ValidationError, match="Side must be either BUY or SELL"):
            validate_side("LONG")


class TestValidateOrderType:
    """Tests for validate_order_type function."""
    
    def test_valid_market(self):
        assert validate_order_type("MARKET") == "MARKET"
        assert validate_order_type("market") == "MARKET"
    
    def test_valid_limit(self):
        assert validate_order_type("LIMIT") == "LIMIT"
        assert validate_order_type("limit") == "LIMIT"
    
    def test_invalid_order_type(self):
        with pytest.raises(ValidationError, match="Order type must be either MARKET or LIMIT"):
            validate_order_type("STOP")


class TestValidateQuantity:
    """Tests for validate_quantity function."""
    
    def test_valid_quantity(self):
        assert validate_quantity("1.5") == 1.5
        assert validate_quantity("0.001") == 0.001
        assert validate_quantity("100") == 100.0
    
    def test_zero_quantity(self):
        with pytest.raises(ValidationError, match="Quantity must be greater than 0"):
            validate_quantity("0")
    
    def test_negative_quantity(self):
        with pytest.raises(ValidationError, match="Quantity must be greater than 0"):
            validate_quantity("-1")
    
    def test_invalid_quantity_format(self):
        with pytest.raises(ValidationError, match="Invalid quantity"):
            validate_quantity("abc")


class TestValidatePrice:
    """Tests for validate_price function."""
    
    def test_valid_price(self):
        assert validate_price("50000") == 50000.0
        assert validate_price("0.01") == 0.01
    
    def test_zero_price(self):
        with pytest.raises(ValidationError, match="Price must be greater than 0"):
            validate_price("0")
    
    def test_negative_price(self):
        with pytest.raises(ValidationError, match="Price must be greater than 0"):
            validate_price("-100")
    
    def test_invalid_price_format(self):
        with pytest.raises(ValidationError, match="Invalid price"):
            validate_price("not_a_number")


class TestValidateOrderParams:
    """Tests for validate_order_params function."""
    
    def test_valid_market_order(self):
        symbol, side, order_type, qty, price = validate_order_params(
            "BTCUSDT", "BUY", "MARKET", "0.001"
        )
        assert symbol == "BTCUSDT"
        assert side == "BUY"
        assert order_type == "MARKET"
        assert qty == 0.001
        assert price is None
    
    def test_valid_limit_order(self):
        symbol, side, order_type, qty, price = validate_order_params(
            "ethusdt", "sell", "limit", "0.1", "2000"
        )
        assert symbol == "ETHUSDT"
        assert side == "SELL"
        assert order_type == "LIMIT"
        assert qty == 0.1
        assert price == 2000.0
    
    def test_limit_order_without_price(self):
        with pytest.raises(ValidationError, match="Price is required for LIMIT orders"):
            validate_order_params("BTCUSDT", "BUY", "LIMIT", "0.001")
    
    def test_market_order_with_price(self):
        # Price should be ignored for market orders
        symbol, side, order_type, qty, price = validate_order_params(
            "BTCUSDT", "BUY", "MARKET", "0.001", "50000"
        )
        assert price is None