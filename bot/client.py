import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv
from bot.logging_config import logger

# Load environment variables from the .env file
load_dotenv()

def get_binance_client() -> Client:
    """Initializes and returns the Binance client for the Futures Testnet."""
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")

    if not api_key or not api_secret:
        logger.error("API credentials missing in environment variables.")
        raise ValueError("BINANCE_API_KEY and BINANCE_API_SECRET must be set in the .env file.")

    try:
        # testnet=True automatically routes to https://testnet.binancefuture.com
        client = Client(api_key, api_secret, testnet=True)
        
        # Ping the futures API to verify the connection is active
        client.futures_ping()
        logger.info("Successfully connected to Binance Futures Testnet.")
        return client
        
    except BinanceAPIException as e:
        logger.error(f"Binance API Error during initialization: {e}")
        raise
    except BinanceRequestException as e:
        logger.error(f"Network error during initialization: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during client initialization: {e}")
        raise