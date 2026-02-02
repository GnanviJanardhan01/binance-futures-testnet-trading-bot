"""Input validation for trading bot parameters."""

from typing import Tuple


class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol.
    
    Args:
        symbol: Trading pair symbol (e.g., BTCUSDT)
    
    Returns:
        Uppercase symbol
    
    Raises:
        ValidationError: If symbol is invalid
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    symbol = symbol.upper().strip()
    
    if not symbol.endswith("USDT"):
        raise ValidationError("Symbol must end with USDT for USDT-M futures")
    
    if len(symbol) < 5:
        raise ValidationError("Symbol is too short")
    
    if not symbol.isalnum():
        raise ValidationError("Symbol must contain only alphanumeric characters")
    
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY or SELL)
    
    Returns:
        Uppercase side
    
    Raises:
        ValidationError: If side is invalid
    """
    side = side.upper().strip()
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be either BUY or SELL")
    
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET or LIMIT)
    
    Returns:
        Uppercase order type
    
    Raises:
        ValidationError: If order type is invalid
    """
    order_type = order_type.upper().strip()
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError("Order type must be either MARKET or LIMIT")
    
    return order_type


def validate_quantity(quantity: str) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity as string
    
    Returns:
        Quantity as float
    
    Raises:
        ValidationError: If quantity is invalid
    """
    try:
        qty = float(quantity)
    except ValueError:
        raise ValidationError(f"Invalid quantity: {quantity}. Must be a number")
    
    if qty <= 0:
        raise ValidationError("Quantity must be greater than 0")
    
    return qty


def validate_price(price: str) -> float:
    """
    Validate order price.
    
    Args:
        price: Order price as string
    
    Returns:
        Price as float
    
    Raises:
        ValidationError: If price is invalid
    """
    try:
        prc = float(price)
    except ValueError:
        raise ValidationError(f"Invalid price: {price}. Must be a number")
    
    if prc <= 0:
        raise ValidationError("Price must be greater than 0")
    
    return prc


def validate_order_params(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: str = None
) -> Tuple[str, str, str, float, float]:
    """
    Validate all order parameters.
    
    Args:
        symbol: Trading pair symbol
        side: Order side (BUY/SELL)
        order_type: Order type (MARKET/LIMIT)
        quantity: Order quantity
        price: Order price (required for LIMIT orders)
    
    Returns:
        Tuple of validated parameters (symbol, side, order_type, quantity, price)
    
    Raises:
        ValidationError: If any parameter is invalid
    """
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    
    validated_price = None
    if validated_order_type == "LIMIT":
        if price is None:
            raise ValidationError("Price is required for LIMIT orders")
        validated_price = validate_price(price)
    
    return validated_symbol, validated_side, validated_order_type, validated_quantity, validated_price