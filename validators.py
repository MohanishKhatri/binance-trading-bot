import re


def validate_order_input(symbol, side, order_type, quantity, price):
    """Validate input values required by Binance Futures order placement."""
    if not symbol:
        return False, "Symbol is required."

    normalized_symbol = symbol.upper()
    if not re.match(r"^[A-Z0-9]{5,20}$", normalized_symbol):
        return False, "Symbol must contain only letters/numbers, for example BTCUSDT."

    if side not in {"BUY", "SELL"}:
        return False, "Side must be BUY or SELL."

    if order_type not in {"MARKET", "LIMIT", "STOP_MARKET"}:
        return False, "Order type must be MARKET, LIMIT, or STOP_MARKET."

    if quantity is None or quantity <= 0:
        return False, "Quantity must be greater than 0."

    if order_type in {"LIMIT", "STOP_MARKET"} and (price is None or price <= 0):
        return False, "Price is required and must be greater than 0 for LIMIT and STOP_MARKET orders."

    if order_type == "MARKET" and price is not None:
        return False, "Do not provide --price for MARKET orders."

    return True, None