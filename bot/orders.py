from binance.exceptions import BinanceAPIException
from bot.client import get_binance_client
from bot.validators import validate_order_inputs
from bot.logging_config import logger

def place_order(symbol: str, side: str, order_type: str, quantity: float, price: float = None) -> dict:
    """Places an order on Binance Futures Testnet."""
    
    # 1. Validate Inputs
    validate_order_inputs(symbol, side, order_type, quantity, price)
    
    # 2. Initialize the Client
    client = get_binance_client()
    
    symbol = symbol.upper()
    side = side.upper()
    order_type = order_type.upper()
    
    logger.info(f"Attempting to place {order_type} {side} order for {quantity} {symbol}.")
    
    try:
        # Base parameters required for all orders
        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }
        
        # Additional parameters required for LIMIT orders
        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"  # 'Good Till Canceled' is strictly required for limit orders

        # Execute Futures Order
        response = client.futures_create_order(**params)
        
        logger.info(f"Order successful. OrderID: {response.get('orderId')}")
        return response
        
    except BinanceAPIException as e:
        logger.error(f"Failed to place order. API Error: {e.message} (Code: {e.code})")
        raise
    except Exception as e:
        logger.error(f"An unexpected error occurred: {str(e)}")
        raise