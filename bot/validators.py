from bot.logging_config import logger

def validate_order_inputs(symbol: str, side: str, order_type: str, quantity: float, price: float = None):
    """Validates trade inputs to ensure they meet Binance requirements before sending to the API."""
    
    if side.upper() not in ["BUY", "SELL"]:
        logger.warning(f"Invalid side entered: {side}")
        raise ValueError("Side must be exactly 'BUY' or 'SELL'.")
        
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        logger.warning(f"Invalid order type entered: {order_type}")
        raise ValueError("Order type must be exactly 'MARKET' or 'LIMIT'.")
        
    if quantity <= 0:
        logger.warning(f"Invalid quantity entered: {quantity}")
        raise ValueError("Quantity must be a positive number greater than 0.")
        
    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            logger.warning(f"Invalid price entered for LIMIT order: {price}")
            raise ValueError("A valid price (>0) is strictly required for LIMIT orders.")
            
    return True